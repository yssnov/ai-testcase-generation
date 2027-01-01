# 10. Project management and risks

**Committee question:** are project activities traceable, and are the next steps clearly defined?

- **Task tracker.** [Notion Tasks](https://app.notion.com/p/3fe7cd9b361e801fa81cf78258ea88b9?v=f33259171f464d609c45bbcfd45932df) was approved in place of YouTrack on 19 October 2026. Use the actual DIP ID from the board for each work item.
- **Board workflow.** Open → In Progress → In Review → Done. Each item needs an owner, deadline, acceptance criteria and evidence such as a merged PR or dated run.
- **Repository.** [GitHub](https://github.com/yssnov/ai-testcase-generation). [CONTRIBUTING](../CONTRIBUTING.md) requires one independent approval. The current protection settings and administrator bypass rules still need owner verification.
- **Traceability rule:** task `DIP-n` → branch `feature/DIP-n-<name>` → commits `DIP-n: ...` → pull request reviewed by another member → merge into `main`.

## 10.1 Allocation of responsibilities

R = responsible (does the work), A = accountable (approves), C = consulted (reviews).

| Deliverable / area | Nuraly (A-role, AI) | Sultan (B-role, backend) | Kaisar (C-role, frontend/QA) | Supervisor |
|---|---|---|---|---|
| Repository skeleton, README | C | C | R (DIP-1, DIP-3) | — |
| Notion task board | C | C | R (DIP-2) | A |
| 01 Proposal & scope | R (DIP-5) | C | C | A |
| 02 Interview materials | C | R (DIP-4) | C | A |
| 02 Interviews | R (P2) | R (P3, planned P5) | R (P1, planned P4) | C |
| 02 Evidence synthesis | C | C | R (DIP-22) | A |
| 03 Literature review | R (lead, DIP-8) | R (source checks) | R (source checks) | A |
| 04 Existing systems | C | C | R (DIP-9) | A |
| 05 Technology comparison, ADRs | R (ADR-0002, DIP-13) | R (D2–D4, ADR-0001/3/4, DIP-6) | R (D5) | A |
| 06 Requirements | R (AI requirements) | R (lead, DIP-26; NFR perf/rel/sec) | R (UX and usability) | A |
| 07 Architecture and diagrams | R (AI part) | R (context, component, DIP-24) | R (use case, DIP-17) | A |
| 08 UX prototype (Figma) | C | C | R (DIP-27) | A |
| 09 Verification & evaluation plan | R (lead, DIP-28) | R (9.7) | R (9.2, 9.8) | A |
| 10 Project management, risks | R (planning and updates) | R (risks, GPU plan, DIP-31) | R (initial DIP-32, PR #16) | A |
| 11 Feedback log | C | R (October update, PR #21) | R (log owner, DIP-10) | A |
| Tag and submission summary | C | R (DIP-37 assignee) | R (README update, PR #20) | — |
| Pre-defense slides | R (own part) | R (own part) | R (own part) | C |

Planned reviewer rotation (reviewer → author) is Nuraly → Kaisar, Sultan → Nuraly, Kaisar → Sultan. Reviewers should record what they checked and any changes requested.

**Ownership at the DIP-39 baseline.** Nuraly owns generation and evaluation. Sultan owns import, data, jobs, authorisation and operations. Kaisar owns the review and coverage interfaces. [Section 6 at this baseline](https://github.com/yssnov/ai-testcase-generation/blob/92b4318b53a279fe2ae3262acaf484cdf93209a3/docs/06-requirements-specification.md#L32-L33) assigns both export requirements (FR-10 and FR-11) to Sultan.

**P-06 follow-up.** In [PR #25](https://github.com/yssnov/ai-testcase-generation/pull/25#pullrequestreview-6575297876), Kaisar agreed to take over export endpoints and formats and coordinate the NFR-MAINT-01 test gates. [Section 6](06-requirements-specification.md) reflects this assignment. Each contributor writes tests for their own changes. The board still needs an update.

## 10.2 Contribution record through 28 December 2026

The [PR history](https://github.com/yssnov/ai-testcase-generation/pulls?q=is%3Apr+is%3Aclosed) shows 22 merged PRs. [#15](https://github.com/yssnov/ai-testcase-generation/pull/15) was closed without merging. Counts refer to authors of pull requests. They cannot establish how much work each person contributed.

| Author | Merged PRs | With another member's approval | PR numbers |
|---|---|---|---|
| Kaisar Yessenov | 9 | 9 | 1, 2, 9, 10, 11, 12, 16, 20, 23 |
| Nuraly Abat | 7 | 7 | 3, 5, 6, 8, 17, 18, 19 |
| Sultan Muratbek | 6 | 5 | 4, 7, 13, 14, 21, 22 |

Kaisar interviewed P1, Nuraly P2 and Sultan P3. Nuraly submitted the three sets of notes. Sultan added dates in [#22](https://github.com/yssnov/ai-testcase-generation/pull/22), which has no visible approval. Two README edits (`feb27c3`, `1c03c10`) appear outside the PR sequence. The last merge was [#23](https://github.com/yssnov/ai-testcase-generation/pull/23) on 24 October. Preserve the existing history and record new work under the actual contributor's account.

## 10.3 Milestones

| ID | Original target | Evidence at the December review |
|---|---|---|
| M0 | 10 Oct 2026 | Notion approved 19 Oct. Recheck branch settings and board access. |
| M1 | 15 Oct | Proposal and comparison PRs merged on 21 Oct. |
| M2 | 20 Oct | Requirements, diagrams, prototype and test strategy merged on 21 Oct. Three interviews held 22 Oct. |
| M3 | 22 Oct | Supervisor review recorded in [entry 7](11-supervisor-feedback-log.md). |
| M4 / PD1 | 23–24 Oct | The first tag predates the interview notes and slides. See [submission history](../README.md#pre-defense-submissions). |
| M5 | Dec 2026 | First end-to-end run, gold dataset and first benchmark still lack repository evidence. |
| PD2 | 23 Jan 2027 | Committee 10, 12:30. The room is pending. Ten minutes including questions. |
| M6 | 31 Jan 2027 | Original target for the full Must scope on staging. Review feasibility after the demo. |
| M7 | Mar 2027 | Full experiments, load and security checks, deployment. |
| FPD / D | Pending / May–Jun 2027 | Final pre-defense and defense dates require department confirmation. |

### January delivery checkpoints

The dates below follow the supervisor's December instructions. The owner split and pilot scope are proposed. Track acceptance and links in Notion.

| Due | Lead | Evidence to supply |
|---|---|---|
| 30 Dec 2026 | Kaisar and all | Check committee and supervisor access, confirm each assigned task and agree on [the JSON examples](08-ux-prototype.md#83-interaction-with-external-systems-api-and-data-examples). |
| 9 Jan 2027 | Each contributor | Reviewed code PR per person. Nuraly demonstrates local generation, Sultan import and persistence, Kaisar review and export. |
| 15 Jan | Team | Send one message before 16 Jan with the repository URL, capabilities actually demonstrated and blockers. |
| 16 Jan | All | Run the [main scenario](07-architecture.md#75-main-scenario) with a local model and inspect the exported CSV. |
| 20 Jan | Nuraly, Sultan, Kaisar | Record the B1/P1 pilot, align ER and sequence diagrams with code, complete an independent README installation and keep test results. Freeze features. |
| 21–22 Jan | All | Rehearse within the ten-minute slot including questions and save a backup video. |

## 10.4 Risks

| ID | Risk | Probability | Impact | Mitigation | Owner | Trigger |
|---|---|---|---|---|---|---|
| R1 | No GPU confirmed in Git | Medium | High | Verify hardware, then record memory usage and speed on one synthetic input. If needed seek university capacity within C-02. | Sultan, Nuraly | No measured run by 9 Jan |
| R2 | Narrow sample | Medium | Medium | Three completed. Seek two additional perspectives on export, languages and scope. | All | Missing evidence for H6–H8 |
| R3 | Local models produce low-quality cases | Medium | High | Quality gate, verifier, RAG, few-shot; compare 3–4 models; report results honestly | Nuraly | Coverage < 60% in round 1 |
| R4 | Scope creep (integrations, fine-tuning) | High | Medium | MoSCoW in 06; supervisor approves new scope | Nuraly | New feature request |
| R5 | Uneven contribution / last-minute commits | Medium | High (assessment) | Tasks per person in Notion; small PRs; weekly check of the contribution graph | All | A member with no merged PR in a week |
| R6 | Literature summarised without reading | Medium | Medium | Each owner rewrites the appraisal of own sources in own words (DIP-11, DIP-12, DIP-23) | Nuraly | Appraisal not revised by owner |
| R7 | Secrets or personal data committed | Low | High | `.gitignore`, anonymised interview notes only, chat logs kept outside Git | Sultan | Secret or name found in a PR |
| R8 | Dataset licence or permission problems | Low | Medium | Public documents with known licence only | Nuraly | Unknown licence |
| R9 | Competitor features misreported | Medium | Medium | "Not stated" cells confirmed from vendor documentation or trials before pre-defense 2 | Kaisar | Committee question without evidence |

## 10.5 Dependencies

| ID | Dependency | Needed for | Needed by | Status |
|---|---|---|---|---|
| D-01 | Reference GPU with ≥12 GB VRAM | Benchmark | Nov 2026 | Open. Record hardware and smoke test by proposed 9 Jan checkpoint. |
| D-02 | Interviewees | Component 2 | 23 Oct 2026 | Three completed on 22 Oct. Two planned. |
| D-03 | Notion access | Component 10 | 30 Dec 2026 | Notion approved on 19 Oct. Verify current reader access separately. |
| D-04 | Public requirements documents with licences | Dataset (09) | Nov 2026 | Open |
| D-05 | Supervisor review | Component 11 | 22 Oct 2026 | Done |
| D-06 | Department dates | Planning | Before rehearsal | PD2 confirmed for 23 January. Room and final pre-defense date pending. |

## 10.6 Evidence for each task

Record the actual contributor, reviewer, date, commit or PR, expected result and observed result. For experiments, add a link to the run configuration and raw output. Keep unresolved items in the [feedback log](11-supervisor-feedback-log.md).
