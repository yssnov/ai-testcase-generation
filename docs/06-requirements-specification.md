# 6. Requirements Specification

Every requirement has a priority, acceptance criterion, source and owner. M means Must (MVP, January 2027), S means Should (March 2027) and C means Could. Sources include [hypotheses in Table 2.2](02-relevance-evidence/README.md#23-hypotheses-and-current-status) (H), literature (L), standards (S) and existing systems (E). A hypothesis describes the motivation for a requirement and may still need evidence.

The [verification matrix](../tests/traceability.md) maps each requirement to a component and a planned check. Use its evidence column to find the implementation, executable test and recorded outcome when available.

**Draft clarifications.** The format-specific checks for FR-10, configurable login limit for NFR-SEC-01 and reporting rule for NFR-LANG-01 need review before adoption.

**P-06 ownership.** [Kaisar accepted the handover in PR #25](https://github.com/yssnov/ai-testcase-generation/pull/25#pullrequestreview-6575297876). He takes responsibility for the export endpoints and format adapters (FR-10 and FR-11) and coordinates the NFR-MAINT-01 test gates. Sultan retains shared authorisation, persistence and audit infrastructure. Each contributor supplies tests for their own changes. The Notion update is pending.

## 6.1 Actors

*Table 6.1 – Actors*

| Actor | Description |
|---|---|
| QA engineer (reviewer) | Uploads documents, generates, reviews and exports test cases |
| Business analyst | Uploads documents, reviews requirement quality flags |
| Administrator | Manages users and model configuration, views job metrics |
| Local LLM server (external system) | Generates JSON through an OpenAI-compatible API inside the organisation network |
| Test management tool (external system) | Receives exported files (CSV, XLSX, Gherkin, JSON) |

## 6.2 Functional Requirements

*Table 6.2 – Functional requirements*

| ID | Requirement | Pri | Acceptance criteria | Source | Owner |
|---|---|---|---|---|---|
| FR-01 | Users register and log in; roles reviewer and admin | M | Valid credentials → session cookie set; admin-only endpoints return 403 for reviewers (automated API tests) | Security baseline | Sultan Muratbek |
| FR-02 | Upload of a requirements document (PDF, DOCX, Markdown, TXT, ≤ 10 MB) into a project | M | The 4 formats are accepted through 10 MB. Other types and files over 10 MB are rejected with a clear message (tests with sample files). | [§1.6 Scope](01-project-proposal.md#16-scope), UC-02 | Sultan Muratbek |
| FR-03 | Extraction of individual requirements with stable IDs; the user can edit, merge or split them | M | ≥ 90 % of requirements extracted as separate items on 5 reference documents (vs a manual list); IDs unchanged after re-opening | L2, L6 | Sultan Muratbek |
| FR-04 | Quality gate: flags ambiguous or incomplete requirements (vague words, missing values or units, missing actor or condition) before generation, based on ISO/IEC/IEEE 29148 | M | Flags shown per requirement; flag precision ≥ 70 % on a labelled sample of 50 requirements | H4, L6, L12, S1 | Nuraly Abat (+ Sultan Muratbek) |
| FR-05 | User selects requirements and test techniques and starts generation; progress shown live; job can be cancelled | M | Output validates against the JSON schema; progress events visible; cancel works (e2e test with a fake LLM; demo with a real model) | H1, L7, L9 | Sultan Muratbek, Nuraly Abat |
| FR-06 | Every generated case references ≥ 1 existing requirement ID. Cases with unknown IDs are rejected and regenerated. | M | Reject empty and unknown ID lists. After a retry or rollback, zero stored cases lack a link or reference an unknown ID (database integration test). | L14, L18 | Nuraly Abat |
| FR-07 | Verifier flags likely duplicates and cases not grounded in the requirement text | S | Duplicate-flag precision ≥ 80 % on a labelled sample; flags visible in review | L9, L22 | Nuraly Abat |
| FR-08 | Reviewer accepts, edits, rejects or regenerates each case; bulk actions; every decision is logged | M | All four actions pass e2e tests; an audit-log row is created for each status change (trigger test) | H5, L7 | Kaisar Yessenov (UI), Sultan Muratbek (audit) |
| FR-09 | Traceability matrix (requirement × cases) and coverage % per document | M | The SQL view counts distinct requirements with ≥ 1 pending or accepted case divided by all requirements. One pending and one accepted case on different IDs in a two-requirement fixture give 100% UI coverage and 50% accepted coverage (§9.5). | H2, L14 | Kaisar Yessenov |
| FR-10 | Export of accepted cases to CSV, XLSX, Gherkin (.feature) and JSON | M | Export only accepted cases. CSV and XLSX open in a spreadsheet, Gherkin and JSON parse successfully, and round-trip tests preserve the mapped fields. | H6, L10 | Kaisar Yessenov |
| FR-11 | Export in Jira/Xray, TestRail and Qase import formats | C | Import a sample into each supported tool and capture evidence of all three successful imports. | H6, E1–E3 | Kaisar Yessenov |
| FR-12 | Generation uses context retrieved from the same project (glossary, related requirements) | S | Retrieve zero items from other projects in a two-project fixture. Report coverage and correctness for P1 and P2 on identical inputs (§9.4). | L7, L15, L25 | Nuraly Abat |
| FR-13 | Administrator selects the active model and sees job history (model, prompt version, tokens, latency, status) | M | Switching the model changes it in new jobs; job history lists the required fields | Section 9 | Sultan Muratbek |
| FR-14 | Evaluation harness runs a dataset with gold cases against a model/prompt configuration and writes a metrics report | M | One command produces a CSV/JSON report with the metrics of Section 9.5 | L6, Section 9 | Nuraly Abat |

## 6.3 Non-Functional Requirements

*Table 6.3 – Non-functional requirements*

The Source column gives the design constraint, motivating requirement or evaluation protocol. Numeric targets are team proposals unless a source explicitly specifies a threshold.

| ID | Requirement | Pri | Acceptance criteria (conditions in Section 9) | Source | Owner |
|---|---|---|---|---|---|
| NFR-PERF-01 | Responsive non-AI API | M | p95 < 300 ms at 50 concurrent virtual users (k6) | §9.7 PERF-1 | Sultan Muratbek |
| NFR-PERF-02 | Capacity for ~1 000 users/day | M | 2 000 generation jobs/day, peak 10 parallel jobs; queue wait p95 < 30 s; error rate < 1 % (load test) | §9.7 PERF-2/3 | Sultan Muratbek |
| NFR-PERF-03 | Generation latency | S | Time to first token < 5 s; batch of 10 requirements < 90 s (p95, reference GPU) | H1, §9.7 PERF-2 | Nuraly Abat |
| NFR-REL-01 | No lost jobs | M | Killing the worker mid-job leads to retry and completion; 0 lost jobs in 20 trials | ADR-0004, REL-1 | Sultan Muratbek |
| NFR-REL-02 | Atomic results | M | A job's cases, links and status are committed in one transaction (test with forced failure) | ADR-0004, FR-06 | Sultan Muratbek |
| NFR-REL-03 | Availability and recovery | S | ≥ 99 % uptime during the 30-day evaluation month; database restore < 30 min (drill) | §9.7 REL-2 | Sultan Muratbek |
| NFR-SEC-01 | Authentication hardening | M | Argon2id hashes; HttpOnly + Secure + SameSite cookies; a configured limit of N failed attempts per window, followed by HTTP 429 on attempt N+1 in that window | FR-01 | Sultan Muratbek |
| NFR-SEC-02 | Authorisation | M | A user cannot read or change another user's projects (IDOR tests on every endpoint) | FR-01, SEC-2 | Sultan Muratbek |
| NFR-SEC-03 | Upload safety | M | Type allow-list, size limit, parsing in the worker, no macro execution (negative tests) | FR-02 | Sultan Muratbek |
| NFR-SEC-04 | Prompt-injection resilience | M | On 20 red-team documents with hidden instructions, output stays schema-valid and no instruction is executed | L17, SEC-1 | Nuraly Abat |
| NFR-SEC-05 | Audit trail | M | Review decisions logged with user and time (trigger test) | FR-08 | Sultan Muratbek |
| NFR-SEC-06 | Secrets management | M | No secrets in Git (secret scan in CI passes); configuration from environment variables | §9.2 Security | Sultan Muratbek |
| NFR-PRIV-01 | Data stays local (100 % on-premise) | M | No outbound calls to external AI APIs in production (egress check during the load test) | H3, C-01, SEC-3 | Sultan Muratbek |
| NFR-AIQ-01 | Structured output reliability | M | ≥ 95 % of generations schema-valid within ≤ 2 retries on the evaluation set | FR-05, §9.5 | Nuraly Abat |
| NFR-AIQ-02 | Requirement coverage | S | ≥ 80 % of requirements receive ≥ 1 accepted case on the evaluation set | H2, FR-09, §9.5 | Nuraly Abat |
| NFR-AIQ-03 | Hallucination control | S | ≤ 10 % of cases contain features, values or limits not present in the source requirement (labelled sample ≥ 100 cases, 2 raters) | H5, L18, §9.5 | Nuraly Abat |
| NFR-USAB-01 | Usability | S | SUS ≥ 68 with ≥ 5 participants | §9.8 | Kaisar Yessenov |
| NFR-USAB-02 | Accessibility | S | WCAG 2.2 AA basics; Lighthouse accessibility ≥ 90 on core screens | §8.2 | Kaisar Yessenov |
| NFR-LANG-01 | Requirement languages | M | EN and RU documents processed and evaluated; report KK results with sample size and case IDs on a separate non-empty set. If unavailable, mark this criterion unmet | H7, §9.3 | Nuraly Abat |
| NFR-LANG-02 | UI languages | S | UI in EN, RU, KK; no hard-coded strings (lint check) | H7, §8.2 | Kaisar Yessenov |
| NFR-MAINT-01 | Test quality gates | M | All tests pass before merge and line coverage of domain/service code is ≥ 95 % (CI report) | §9.2 Unit | All contributors, Kaisar Yessenov (QA coordinator) |
| NFR-MAINT-02 | Replaceable components | M | API documented in OpenAPI; LLM runtime and model changed by configuration only (contract tests on 2 runtimes) | ADR-0002, §9.2 Contract | Nuraly Abat |
| NFR-OPS-01 | Operability | M | Deployment with one command; health endpoints; monitoring dashboard; nightly encrypted backups | §9.7 REL-2, ADR-0001 | Sultan Muratbek |

### Change impact proposal (P-17, pending team decision)

P2 reported that changing requirements invalidate existing tests. Proposed follow-up to FR-03 and FR-09, outside the current Must list. When a requirement changes, mark only its linked cases for re-review, preserve edits and show the old and new text. A proposed check edits one of two requirements and confirms that unrelated cases remain unchanged. The team must decide how stale cases affect coverage before assigning a priority.

## 6.4 Constraints

*Table 6.4 – Constraints*

| ID | Constraint |
|---|---|
| C-01 | Production uses only locally hosted open-weight models; no external AI APIs. A cloud model may be used only as an evaluation reference on public documents. |
| C-02 | Infrastructure budget ≤ USD 50 for the whole project. |
| C-03 | Only public, synthetic or explicitly permitted documents; no personal data. |
| C-04 | Pre-defense 1 on 24 October 2026. Demonstrate one end-to-end flow by 16 January, present on 23 January 2027 and target the full MVP by 31 January. |
| C-05 | The planned reference benchmark requires a GPU with ≥ 12 GB VRAM (team-owned or provided by the university). |
