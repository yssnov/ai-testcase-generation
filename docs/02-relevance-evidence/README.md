# 2. Evidence of Relevance

Three interviews were completed on 22 October 2026. This synthesis uses the anonymised records merged in PRs #17–#19 and dated in [#22](https://github.com/yssnov/ai-testcase-generation/pull/22). Two further interviews remain planned. The sample includes one AI product lead and two QA engineers. It cannot establish how common a problem is across the industry.

## 2.1 Interview Plan

*Table 2.1 – Interviewee profiles and interviewers*

| # | Interviewee profile | Why this profile | Interviewer | Date | Status |
|---|---|---|---|---|---|
| [P1](notes/P1.md) | AI product lead, quasi-public IT | Restricted data and late discoveries | Kaisar Yessenov | 22 Oct 2026 | Completed |
| [P2](notes/P2.md) | QA engineer, telecom | Test maintenance and changing requirements | Nuraly Abat | 22 Oct 2026 | Completed |
| [P3](notes/P3.md) | QA engineer, e-commerce context inferred from responses | Coverage and manual test design | Sultan Muratbek | 22 Oct 2026 | Completed |
| P4 | Business / system analyst | Writes the requirements; judges quality flags | Kaisar Yessenov | Unscheduled | Planned |
| P5 | Developer or lead in an organisation with a restricted AI policy (bank, public sector, telecom) | Checks the data-restriction hypothesis (H3) | Sultan Muratbek | Unscheduled | Planned |

## 2.2 Method

**1. Format.** Structured interview in an online chat (Telegram, WhatsApp or LinkedIn); 5 open questions about past experience, sent one at a time, with follow-ups built into each question: Q1 what took most time last week and what was most tedious; Q2 the last tested feature (requirements source, form, language, hours, tools); Q3 the last escaped bug or rework; Q4 AI or other tools tried, company rules and who decides; Q5 what the respondent has already tried to simplify.

**2. No product pitch, no leading questions.** The aim is to find the most painful or tedious part of QA work, which may differ from our topic. Our idea is described only after all questions, if the respondent asks. Questions about future intentions ("would you use…?") are not asked, because they produce polite agreement rather than evidence.

**3. Consent and privacy.** Consent is obtained in the chat before the questions. Chat logs and raw notes are stored outside Git; only anonymised notes (P1–P5, role, industry, years of experience) are committed.

**4. Facts vs opinions.** Within 24 hours each interviewer writes notes from the template and marks every statement as fact (what actually happened) or opinion (what the person thinks or would like).

**5. Pains outside our topic.** If the respondent names a pain unrelated to test design (regression, test data, environments, reporting), it is explored and recorded in full; such findings may change the requirements.

## 2.3 Hypotheses and Current Status

The original threshold for VERIFIED is support from at least three interviews or independent data. The table preserves the coding in each note. **Yes** means support, **Part** means partial support, **No** means contrary evidence, and **—** means no data. A contradiction is retained even when another participant supports a claim.

*Table 2.2 – Evidence by interview*

| ID | Hypothesis | [P1](notes/P1.md) | [P2](notes/P2.md) | [P3](notes/P3.md) | Assessment |
|---|---|---|---|---|---|
| H1 | Test writing takes 30–40% of QA time | Part | Part | Yes | PARTIAL. No respondent measured the percentage of overall QA time. |
| H2 | Missed scenarios surface late | Yes | Yes | Yes | VERIFIED in this sample. The interviews describe gaps, without measuring their frequency. |
| H3 | Organisations restrict external AI use | Yes | Part | Yes | PARTIAL. P2 uses external tools with exclusions and reports no formal policy. |
| H4 | Incomplete or vague requirements hinder test design | Yes | Part | Yes | PARTIAL. P2 describes changing requirements. Model accuracy still needs testing. |
| H5 | AI drafts require human checks | Yes | Yes | Yes | VERIFIED for the need to check outputs. The preference for a particular traceability UI remains untested. |
| H6 | Users need spreadsheet and test tool export | — | — | Yes | PARTIAL. P3 uses TestRail. No one confirms a preferred spreadsheet format. |
| H7 | RU and EN requirements are common, KK less so | — | — | Part | PARTIAL. P3 reports RU. Relative language use is unknown. |
| H8 | Writing cases is a leading pain point | No | No | Yes | MIXED. P1 and P2 refute it in their settings. Review the scope with the supervisor. |

## 2.4 Synthesis of Findings

*Table 2.3 – Implications for requirements and evaluation*

| Finding | Evidence | Implication | How to check |
|---|---|---|---|
| Gaps can survive review and reach customers | H2, P1–P3 | FR-06 and FR-09 link cases to requirements and expose uncovered items. | Include an uncovered requirement in the demo. Verify coverage before and after rejection. |
| Reviewers need to check model claims | H5, P1–P3 | FR-08 keeps accept, edit, reject and regenerate decisions. | Ask reviewers to catch a step that introduces an unsupported feature. |
| Confidential documents can preclude cloud processing | H3, P1 and P3, qualified by P2 | C-01 and NFR-PRIV-01 keep production inference local. | Record outbound connections during SEC-3. |
| Missing details and later changes cause different problems | H4, P1–P3 | FR-04 flags vague input. P-17 proposes flagging existing cases after an edit. | Score flags on labelled inputs. Decide separately whether change tracking enters scope. |
| Effort varies by task | H1 and H8, P1–P3 | Retain coverage and review as primary motivations. Avoid promising a fixed time saving. | Compare time to an accepted suite against B0, including corrections. |
| Export preferences and language demand remain uncertain | H6 and H7, P3 | Keep formats and languages as project targets in FR-10/11 and NFR-LANG. | Ask P4 and P5 about a recent export and the source language of an actual document. |

**Scope question for the supervisor.** Should the evaluation prioritise finding missed scenarios and the effort of checking a draft over drafting time alone? Keep the registered measures in [Section 9](../09-verification-evaluation-plan.md) until the decision is recorded. The sample does not support a universal claim about the biggest QA cost.

## Materials

- [Interview guide (EN)](interview-guide.md) · [Гайд интервью (RU)](interview-guide-ru.md)
- [Notes template](interview-notes-template.md) · [Consent text](consent-form.md)
- Anonymised records for [P1](notes/P1.md), [P2](notes/P2.md) and [P3](notes/P3.md). P4 and P5 remain unscheduled. Chat logs and raw notes stay outside Git.
