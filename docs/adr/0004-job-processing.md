# ADR-0004: Postgres-backed job queue with Server-Sent Events for progress

- **Status:** Proposed
- **First committed:** 2026-10-21
- **Revised:** 2026-12-31 (DIP-40)
- **Owners:** Sultan Muratbek, Nuraly Abat

## Context
Generating test cases for a document can take minutes. The API should return a job ID immediately. The UI needs progress updates and the queue must recover after a worker crash.

## Options
[Table 5.4](../05-technology-comparison.md#54-d4-component-interaction-for-long-running-generation-owners-sultan-muratbek-nuraly-abat) compares a PostgreSQL queue with SSE, Redis/Celery with WebSocket and synchronous REST.

## Proposed protocol

The API inserts a queued job and returns HTTP 202 with its ID. The database holds the authoritative state. A browser can reconnect to the SSE endpoint and retrieve the latest status without starting another job.

| Transition | Rule |
|---|---|
| queued → running | In a short transaction, select one eligible row with `FOR UPDATE SKIP LOCKED`, set `locked_by`, increment `attempt`, set `heartbeat_at` and `lease_until` using database time, then commit. |
| running → running | Run inference outside the transaction. Renew the lease in a separate heartbeat only while the same worker, attempt and unexpired lease still own the job. Stop on a failed renewal. |
| running → queued or failed | A recovery task locks expired rows, rechecks state and expiry, and clears ownership. Requeue below the configured attempt limit. Otherwise record a terminal failure with the reason. |
| queued or running → cancelled | An authorised cancellation invalidates the claim. No subsequent heartbeat, retry or late result may reopen the job. |
| running → completed | Lock the row and verify the current worker, attempt, state and lease. In the same transaction write the cases, requirement links and completion state. A failed check discards stale output. Any write failure rolls back the entire transaction. |

The pair `(job_id, attempt)` identifies a claim even if the same worker reclaims the job. Start at attempt zero and count the first claim towards the attempt limit. Record the lease duration, shorter heartbeat interval, recovery scan interval and attempt limit in the run configuration. A model call may repeat after a crash. Only one attempt may publish a completed result set. Schema repair retries within a call have a separate budget from worker recovery.

For renewal and completion, take the job lock before checking the database clock. A lease is valid only while `lease_until` is strictly later than that time. At equality, only recovery or cancellation may proceed. A cancellation and a completion must both lock the same job row and recheck the state. The first committed terminal state wins.

## Why a lease is needed

PostgreSQL releases a [row lock](https://www.postgresql.org/docs/current/explicit-locking.html#LOCKING-ROWS) at the end of the claim transaction. [SKIP LOCKED](https://www.postgresql.org/docs/current/sql-select.html#SQL-FOR-UPDATE-SHARE) helps workers select different queued rows. Once the transaction commits, recovery depends on recorded expiry and a running recovery task. Monitor expired jobs and alert on a stalled recovery task.

## Verification before acceptance

1. Kill a worker after claim. Across 20 REL-1 trials, each job must complete after recovery with one result set and no partial rows.
2. Pause worker A through the expiry boundary. Verify renewal and completion fail at expiry, even before recovery runs. Reclaim with worker B, then resume A. Verify that A cannot overwrite B's result. Repeat with the same worker ID and a newer attempt.
3. Inject a failure between writing cases and links. The transaction must leave neither cases nor links visible.
4. Cancel a running job, then submit a late completion. The terminal status must remain cancelled. Exhaust a separate job's retry budget and verify a visible failure.

These checks are planned. Acceptance requires a reviewed implementation and recorded results.
