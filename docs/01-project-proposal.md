# 1. Project proposal

| Field | Value |
|---|---|
| Title (EN) | Development of an AI-Based System for Automated Generation of Software Test Cases from Requirements Documents Using a Local Language Model |
| Type | Diploma project (group, 3 students), educational programme Software Engineering |
| Team | Nuraly Abat (Role A), Sultan Muratbek (Role B), Kaisar Yessenov (Role C) |
| Supervisor | Almas Ospanov, Senior Lecturer, School of Software Engineering |
| Repository | [GitHub](https://github.com/yssnov/ai-testcase-generation) · [Notion task board](https://app.notion.com/p/3fe7cd9b361e801fa81cf78258ea88b9?v=f33259171f464d609c45bbcfd45932df) |

## 1.1 Problem statement

In their answers to Q3, [P1](02-relevance-evidence/notes/P1.md), [P2](02-relevance-evidence/notes/P2.md) and [P3](02-relevance-evidence/notes/P3.md) all described missed scenarios or late discoveries. Only P3 singled out writing test cases as the most annoying task in Q1. The project therefore focuses on helping reviewers find gaps, inspect generated cases against the source and retain a record of their decisions. The time saved is an outcome to measure against manual work (B0).

Two participants reported restrictions on sharing confidential documents with external models. The third used cloud tools with exclusions for sensitive data. Running a model locally addresses the first setting. Its usefulness still depends on measured coverage, correctness, latency and the cost of review [L7, L9, L10].

## 1.2 Target users

- **QA engineers / test analysts** — primary users; prepare test suites.
- **Business analysts** — check requirement testability.
- **Team leads** — need traceability and coverage.
- Context: IT teams in Kazakhstan/CIS organisations with restrictions on external AI services.

## 1.3 Aim

To develop and evaluate a web-based system that automatically generates traceable software test cases from requirements documents using a locally hosted language model, with mandatory human review.

## 1.4 Objectives

1. Analyse research and existing tools for requirements-based and LLM-based test generation (03, 04).
2. Collect evidence from 3–5 potential users on how test cases are written today and what blocks AI use (02).
3. Specify functional and non-functional requirements with acceptance criteria (06).
4. Design the architecture, data model and user interface (07, 08).
5. Implement the MVP: upload → extraction → generation → review → export, with traceability.
6. Build a requirements dataset with gold test cases and benchmark 3–4 local models and prompting strategies (09).
7. Verify the system with unit, integration, end-to-end, load and security tests, and a user study (09).

## 1.5 Expected outcomes (measurable)

| Outcome | Measure |
|---|---|
| Working system deployed in production mode | Full flow demonstrated on a public requirements document |
| Generation quality | Requirement coverage, schema-valid rate, duplicate rate, hallucination rate, expert acceptance rate vs baselines (09) |
| Performance | Load test at the target of ~1,000 users/day; p95 latency targets (06, NFR) |
| Usability and effort | SUS score; time to produce an accepted test suite vs manual baseline |
| Reproducibility | Dataset, prompts, scripts and raw results in the repository |

## 1.6 Scope

| In scope (Must, by end of January 2027) | Should (by March) | Won't (this project) |
|---|---|---|
| Auth with roles; projects; requirement quality gate (ISO/IEC/IEEE 29148 checks) before generation | — | Executable test script generation |
| Upload PDF/DOCX/MD/TXT; requirement extraction with IDs | RAG context from project documents | Test execution |
| Generation with a local LLM, JSON-schema validated | Verifier step (dedupe, grounding) | Billing, SSO, mobile apps |
| Review workspace: accept / edit / reject / regenerate | EN/RU/KK user interface | Multi-tenant SaaS |
| Traceability matrix and coverage | Evaluation dashboard | |
| Export CSV, XLSX, Gherkin, JSON | Jira/TestRail/Xray CSV formats (Could) | |

## 1.7 Engineering complexity (why this is a diploma project, not a CRUD app)

- **Requirements engineering and test design:** requirement segmentation, ISO/IEC/IEEE 29148 quality checks, ISO/IEC/IEEE 29119-4 test techniques (equivalence partitioning, boundary values, decision tables, state transitions).
- **LLM engineering:** schema-constrained generation, retrieval-augmented context, hallucination control, prompt-injection defence for uploaded documents, local model serving and capacity planning.
- **Full-stack system:** web UI, REST API with streaming progress, PostgreSQL with vector search, job queue, CI/CD, containerised deployment, monitoring.
- **Empirical evaluation:** dataset with gold cases, multiple models and baselines, inter-rater agreement, statistical tests, load and security testing.

## 1.8 Constraints and assumptions

- Budget for infrastructure: up to USD 50 for the whole project.
- [C-05 at the DIP-39 baseline](https://github.com/yssnov/ai-testcase-generation/blob/92b4318b53a279fe2ae3262acaf484cdf93209a3/docs/06-requirements-specification.md#L78) requires a GPU with at least 12 GB of VRAM for all inference. DIP-40 proposes limiting this requirement to the reference benchmark. Until that change is approved, a demo on a smaller GPU is exploratory and does not satisfy C-05. The 31 October confirmation deadline passed without a hardware record in Git. See [D-01](10-project-management.md#105-dependencies).
- Use public, synthetic or explicitly permitted requirements (C-03). Exclude personal and confidential data. Keep interview transcripts outside the repository.
