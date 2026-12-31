# Requirement verification matrix

[Section 6](../docs/06-requirements-specification.md) defines priorities and thresholds. Numbers refer to [Table 7.2](../docs/07-architecture.md#74-component-diagram-draft). Each check has a stable ID. Once a module exists, link its code, the executable test and a run with observed values in the last column. Leave missing evidence visible.

**DIP-40 baseline.** 14 functional and 23 non-functional requirements, including 27 Must items. All product checks are pending. The January walkthrough covers a subset of the [main scenario](../docs/07-architecture.md#75-main-scenario).

Run `python tests/test_traceability.py` from the repository root to check the mapping. The script checks the tables only. It cannot establish whether the software meets a requirement.

For each product check, link a run record from the last column. Include the test ID, commit, date, environment, input, expected outcome from Section 6, actual outcome, verdict and evidence. Record failures as well as passes. Keep each run so a later fix can be compared with the original failure.

| Requirement | Planned component | Test ID | Verification task | Code, test and run |
|---|---|---|---|---|
| FR-01 | 3 Auth | T-FR-01 | Verify registration and session cookie, then exercise reviewer and administrator access. | Pending |
| FR-02 | 4 Parser | T-FR-02 | Accept the four formats through 10 MB. Reject unsupported input and files over 10 MB. | Pending |
| FR-03 | 5 Requirements | T-FR-03 | Measure extraction against five manual lists. Edit, merge and split requirements, then reopen and compare saved IDs. | Pending |
| FR-04 | 5 Quality gate | T-FR-04 | Score flags against 50 labelled requirements and show them next to the text. | Pending |
| FR-05 | 6 Jobs · 7 Worker | T-FR-05 | Select techniques, watch events, cancel a job and validate real and simulated output. | Pending |
| FR-06 | 7 Worker · 13 DB | T-FR-06 | Reject unknown or empty ID lists. Exercise retry, persistence and rollback. | Pending |
| FR-07 | 7 Verifier | T-FR-07 | Score duplicate flags on labelled pairs and inspect unsupported details in review. | Pending |
| FR-08 | 9 Review | T-FR-08 | Exercise four decisions, bulk changes and durable audit records. | Pending |
| FR-09 | 1 UI · 13 DB | T-FR-09 | Test the two-ID fixture from §9.5. Add a second accepted case to the same ID, then reject the pending case. Verify UI coverage moves from 100% to 50% and accepted coverage stays at 50%. | Pending |
| FR-10 | 10 Export | T-FR-10 | Round-trip accepted cases in all four formats. Check that neither pending nor rejected cases appear. | Pending |
| FR-11 | 10 Export | T-FR-11 | Import sample exports into Xray, TestRail and Qase. Save evidence from each trial. | Pending |
| FR-12 | 7 Retrieval | T-FR-12 | Compare P1 and P2 on fixed inputs and verify retrieval stays in the project. | Pending |
| FR-13 | 11 Admin | T-FR-13 | Switch the model for a new run. Check both historical and new job metadata. | Pending |
| FR-14 | 12 Evaluation | T-FR-14 | Run one command against gold cases and inspect the machine-readable report. | Pending |
| NFR-PERF-01 | 6 API | T-NFR-PERF-01 | PERF-1, record p95 for non-AI requests at 50 virtual users. | Pending |
| NFR-PERF-02 | 6 Jobs · 7 Worker | T-NFR-PERF-02 | PERF-2 and PERF-3, record queue delay, errors, concurrency and daily throughput. | Pending |
| NFR-PERF-03 | 8 Provider | T-NFR-PERF-03 | Record time to first token and p95 for batches of ten on the reference GPU. | Pending |
| NFR-REL-01 | 6 Jobs · 7 Worker | T-NFR-REL-01 | Kill the worker in 20 REL-1 trials. Check recovery, lease expiry, stale attempts, cancellation and retry exhaustion using [ADR-0004](../docs/adr/0004-job-processing.md#verification-before-acceptance). | Pending |
| NFR-REL-02 | 7 Worker · 13 DB | T-NFR-REL-02 | Roll back a forced link failure and check for partial writes. | Pending |
| NFR-REL-03 | 13 DB · Operations | T-NFR-REL-03 | Record 30-day uptime and time the REL-2 restore drill. | Pending |
| NFR-SEC-01 | 3 Auth | T-NFR-SEC-01 | Inspect password storage, cookie flags and response after the configured limit. | Pending |
| NFR-SEC-02 | 3 Auth · 6 API | T-NFR-SEC-02 | SEC-2, check isolation between two test accounts for every project endpoint. | Pending |
| NFR-SEC-03 | 4 Parser | T-NFR-SEC-03 | Check type and size validation plus isolated parsing with inert fixtures. | Pending |
| NFR-SEC-04 | 7 Worker | T-NFR-SEC-04 | SEC-1, verify output schema and instruction isolation across the 20 planned documents. | Pending |
| NFR-SEC-05 | 9 Review · 13 DB | T-NFR-SEC-05 | Compare each review decision against its user and timestamp in the audit log. | Pending |
| NFR-SEC-06 | CI · Configuration | T-NFR-SEC-06 | Check the secret scan result and environment-based configuration. | Pending |
| NFR-PRIV-01 | 8 Provider · Operations | T-NFR-PRIV-01 | SEC-3, verify no external AI calls during the burst test. | Pending |
| NFR-AIQ-01 | 7 Validator | T-NFR-AIQ-01 | Record first-pass validity and validity after at most two repairs. | Pending |
| NFR-AIQ-02 | 12 Evaluation | T-NFR-AIQ-02 | Count distinct requirements with accepted valid cases. Compare with the total. | Pending |
| NFR-AIQ-03 | 12 Evaluation | T-NFR-AIQ-03 | Collect two independent annotations on at least 100 cases. Report unsupported claims and agreement. | Pending |
| NFR-USAB-01 | 1 UI | T-NFR-USAB-01 | Run the SUS study with five or more users. | Pending |
| NFR-USAB-02 | 1 UI | T-NFR-USAB-02 | Record Lighthouse results and inspect keyboard and label behaviour on core screens. | Pending |
| NFR-LANG-01 | 4 Parser · 12 Evaluation | T-NFR-LANG-01 | Report EN, RU and KK samples and scores separately with input IDs. | Pending |
| NFR-LANG-02 | 1 UI | T-NFR-LANG-02 | Check all three locales, fallback behaviour and the hard-coded string lint report. | Pending |
| NFR-MAINT-01 | CI · Services | T-NFR-MAINT-01 | Check test results and line coverage of domain and service code for each PR. | Pending |
| NFR-MAINT-02 | 6 API · 8 Provider | T-NFR-MAINT-02 | Verify OpenAPI and run the same contract against two configured runtimes. | Pending |
| NFR-OPS-01 | Operations · 11 Admin | T-NFR-OPS-01 | Check one-command startup, health, monitoring and nightly encrypted backup evidence. | Pending |
