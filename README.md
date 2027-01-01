# AI-Based Test Case Generator (Local LLM)

> **Diploma project (group), Astana IT University, 2026–2027**
> **EN:** Development of an AI-Based System for Automated Generation of Software Test Cases from Requirements Documents Using a Local Language Model
> **KZ:** Жергілікті тілдік модельді қолдана отырып, талаптар құжаттары бойынша бағдарламалық қамтамасыздандыруды тестілеу сценарийлерін (test cases) автоматты генерациялауға арналған жасанды интеллект негізіндегі жүйені әзірлеу
> **RU:** Разработка системы на основе искусственного интеллекта для автоматической генерации тестовых сценариев (test cases) по документам требований с использованием локальной языковой модели

This project aims to turn a requirements document into a reviewable set of test cases using a locally hosted language model. Reviewers should be able to trace each case to its requirement, edit it and export accepted cases. **The application is still at the design stage in this repository.**

## Problem statement

All three interviewees reported missed scenarios or late discoveries. Their biggest sources of effort varied, and two described restrictions on sharing documents with cloud services. The team plans to measure whether local generation, requirement links and human review improve coverage and reduce the time required to prepare an accepted suite.

## Target users

| User | Need |
|---|---|
| QA engineer / test analyst (primary) | Produce a reviewable test suite for a requirements document in minutes, not days |
| Business analyst | See which requirements are ambiguous or untestable before development |
| Team lead | See requirement → test traceability and coverage |

Evidence for these needs: see [docs/02-relevance-evidence](docs/02-relevance-evidence/README.md) (interviews, verified findings vs assumptions).

## Expected outcomes

1. A deployed web system covering the full flow: requirements document → extracted requirements → generated test cases → human review → export, with traceability.
2. A reproducible benchmark of 3–4 open-weight local models and prompting strategies on a requirements dataset with gold test cases.
3. Test, load and security reports, and a user study (SUS, time to prepare a test suite vs manual work).

## Team and responsibilities

| Member | Role | Owns |
|---|---|---|
| Nuraly Abat (`@wickylinn`) | **A — AI pipeline & evaluation** | LLM provider layer, prompts, generation/verification pipeline, traceability, dataset, model benchmark |
| Sultan Muratbek (`@mvxyqfxt`) | **B — Backend, data & DevOps** | Document parser, API, database, queue/worker, security, CI/CD, deployment, load tests |
| Kaisar Yessenov (`@yssnov`) | **C — Frontend, UX & QA** | UX research, prototype, web app, review flow, export endpoints and adapters, QA coordination, e2e tests, user study |
| Almas Ospanov | **Supervisor** | Review of key deliverables and decisions ([feedback log](docs/11-supervisor-feedback-log.md)) |

## Scope

- **Must.** Import PDF, DOCX, Markdown or TXT, extract stable requirement IDs, flag unclear requirements, generate schema-validated drafts locally, review them, measure coverage and export accepted cases to CSV, XLSX, Gherkin and JSON. NFR-LANG-01 requires English and Russian evaluation plus a separate non-empty Kazakh sample with its size and case IDs.
- **Should (March 2027).** Add retrieval over project documents, a duplicate and grounding verifier, and an English, Russian and Kazakh interface.
- **Could.** Add Xray, TestRail and Qase import formats and investigate LoRA fine-tuning.
- **Out of scope.** Automated script generation, test execution, billing and SSO.

See [the project proposal](docs/01-project-proposal.md) and [the full requirements](docs/06-requirements-specification.md).

## Current status

**1 January 2027** · [January checkpoints](docs/10-project-management.md#january-delivery-checkpoints) · [Open items and owners](docs/11-supervisor-feedback-log.md#114-december-follow-up)

The next demonstration is on **23 January 2027 at 12:30, committee 10**. The room is pending. The team has ten minutes including questions. The interim goal for 16 January is to import a document, generate cases locally, review them and export an accepted case to CSV. The original full MVP target is 31 January.

| Area | Evidence available | Outstanding work |
|---|---|---|
| Interviews | [Three records and synthesis](docs/02-relevance-evidence/README.md). H2 and the review aspect of H5 have support across the sample. H3 and H4 have partial support. H8 has conflicting evidence. | Discuss scope and seek two further perspectives. |
| Research | [27 works and three standards](docs/03-literature-review.md), [five alternatives](docs/04-existing-systems-comparison.md) | Personal source checks, remaining vendor trials and institutional database search |
| Design | [14 FR and 23 NFR](docs/06-requirements-specification.md), [three diagrams](diagrams/), [four proposed ADRs](docs/adr/) | Review ownership and technology versions. Add ER and sequence diagrams once the interfaces exist. |
| UX | [Four prototype screens](docs/08-ux-prototype.md) | Three user tests planned. Screen values are illustrative. |
| Verification | [37 planned product checks](tests/traceability.md), [matrix tests](tests/test_traceability.py) and a [demo walkthrough](tests/demo-acceptance.md) | Application tests, actual results, CI and independent setup check |
| Application and evaluation | [Proposed module boundaries](src/README.md) and [evaluation protocol](docs/09-verification-evaluation-plan.md) | Application code, local inference, gold data and first benchmark results are absent from this snapshot. |

## Selected technologies (proposed — see [technology comparison](docs/05-technology-comparison.md))

| Layer | Choice |
|---|---|
| Frontend | Next.js + React + TypeScript, Tailwind CSS |
| Backend | Python, FastAPI, SQLAlchemy, Alembic |
| Data | PostgreSQL + pgvector |
| Local LLM serving | Ollama (development), vLLM (production), OpenAI-compatible API |
| Models (to benchmark) | Qwen3, Gemma, Mistral Small families (final choice by measurement) |
| CI/CD and deployment | GitHub Actions, Docker Compose, Caddy |
| Testing | pytest, Vitest, Playwright, k6 |

Exact versions are pinned in dependency files once code exists.

## Links

- **Repository:** https://github.com/yssnov/ai-testcase-generation
- **Task board (Notion, approved by the supervisor instead of YouTrack):** https://app.notion.com/p/3fe7cd9b361e801fa81cf78258ea88b9?v=f33259171f464d609c45bbcfd45932df&source=copy_link
- **Prototype (Figma, clickable):** https://www.figma.com/design/m2NAfVfFTXCA4SMN7yZp5F
- **Documentation index:** [docs/README.md](docs/README.md)
- **Diagrams:** [diagrams/](diagrams/)

## Repository structure

```
.
├── docs/            proposal, evidence, reviews, comparisons, requirements, architecture, plans, feedback log
├── diagrams/        src/ (editable PlantUML) and export/ (SVG/PNG)
├── prototype/       wireframes (HTML sources + PNG exports) and UX notes
├── src/             planned backend, frontend and AI modules
├── tests/           verification matrix, walkthrough and synthetic input
├── config/          configuration examples (no secrets)
└── .github/         pull request template
```

## Setup, run, test

The repository currently provides static screens, sample inputs and Python checks for the requirements matrix. To check a clean copy with Git and Python 3, run the following commands. The checks use only the standard library.

```bash
git clone https://github.com/yssnov/ai-testcase-generation.git
cd ai-testcase-generation
python -m unittest discover -s tests -v
```

On Windows with the Python launcher, use `py -3 -m unittest discover -s tests -v`. On systems where Python 3 is named `python3`, use that command in place of `python`. Expect seven tests and an `OK` result. They check the requirement counts, test IDs, component references and demo examples.

Open [the first wireframe](prototype/wireframes/w1-upload-requirements.html) locally in a browser. Compare [the sample document](tests/demo-requirements.txt) with the [acceptance steps](tests/demo-acceptance.md). The application and local model integration are still pending. The static screens cannot process uploads or generate cases.

## Workflow

The agreed workflow for new changes is a Notion task (ID `DIP-<n>`) → branch `feature/DIP-<id>-short-name` → pull request reviewed by another team member → merge to `main`. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Pre-defense submissions

| Tag | Date | Summary | Known limitations |
|---|---|---|---|
| [pre-defense-1](https://github.com/yssnov/ai-testcase-generation/tree/pre-defense-1) | 23 Oct 2026, snapshot 0bb12f1 | Design and planning package for 24 October | Predates the interview notes, updated log and slides. |
| [prob-period-1](https://github.com/yssnov/ai-testcase-generation/tree/prob-period-1) | 24 Oct 2026, snapshot 92b4318 | Notes merged by b34d00b, then log, interview dates and slides | No working application, measured results or completed UX tests. |

Both tags remain unchanged. The [December review register](docs/11-supervisor-feedback-log.md#114-december-follow-up) tracks all 17 observations with proposed owners and dates.
