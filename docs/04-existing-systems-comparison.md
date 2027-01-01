# 4. Existing System Comparison (Benchmarking)

The comparison applies nine questions to five alternatives. E1–E4 use public vendor documentation reviewed through 1 January 2027. E5 describes a manual workflow with a hosted chat tool. “Not stated” means the cited pages leave a question open. The team has yet to run hands-on trials.

## 4.1 Systems Selected

*Table 4.1 – Compared systems*

| ID | System | Why it is relevant |
|---|---|---|
| E1 | Xray Cloud | Generates tests from requirements in Jira [x2] |
| E2 | TestRail – AI Test Case Generation | Turns product requirements into editable test cases [t1] |
| E3 | Qase AI Test Designer | Generates cases from text, connected work items and additional files [q1] |
| E4 | Tricentis qTest – Copilot | Generates and refines tests from an existing requirement [c1] |
| E5 | General-purpose LLM chat (e.g. ChatGPT) used manually | What QA engineers do today without a dedicated tool (practical baseline) |

## 4.2 Comparison

*Table 4.2 – Comparison, part 1 (E1–E3)*

| Criterion | E1 Xray AI | E2 TestRail AI | E3 Qase AI |
|---|---|---|---|
| C1. Input | Requirements and supporting documentation [x2] | Product requirements entered as text [t1] | Text or a Jira, GitHub, Notion or Confluence item, plus optional file context [q1] |
| C2. Output | Manual or Cucumber tests [x2] | Suggested titles and descriptions followed by case details [t1] | Cases with steps and expected results [q1] |
| C3. Traceability | Uses a requirement as context [x2]. Persistence of its link needs a trial | Automatic linking after save is not stated [t1] | Can start from a connected issue [q1]. Link retention after export needs a trial |
| C4. Review | Review, edit or discard before creation [x2] | Edit and select suggestions [t1] | Discard, save to a suite or send to review [q1] |
| C5. Deployment | Xray Cloud feature [x1]. Inference location not established here | TestRail Cloud only [t1] | OpenAI enterprise service [q1, q2] |
| C6. Data handling | Retention and training terms require confirmation for the selected edition | Vendor advises excluding secrets and sensitive data [t2]. Retention needs confirmation | Vendor reports no model training on inputs and deletion of context attachments after generation [q1, q2] |
| C7. Techniques | User-selectable techniques not stated [x1] | User-selectable techniques not stated [t1] | Includes boundary and negative cases. Selection by technique needs a trial [q1] |
| C8. RU / KK | Not stated [x1] | Output follows input language [t1]. RU / KK quality unmeasured | Not stated [q1] |
| C9. Access | Depends on product edition [x2] | Cloud feature subject to settings [t1] | Plan-based credits and workspace controls [q2] |

*Table 4.3 – Comparison, part 2 (E4, E5 and the proposed system)*

| Criterion | E4 qTest Copilot | E5 LLM chat (manual) | Proposed system |
|---|---|---|---|
| C1. Input | Existing qTest requirement [c1] | Pasted text or uploaded file | SRS/PRD documents (PDF, DOCX, MD, TXT) with automatic requirement extraction |
| C2. Output | Ten drafts with names, descriptions and steps [c1] | Response structure depends on the prompt | Schema-validated cases with steps, expected results, data, technique and priority. Export to Gherkin, CSV, XLSX and JSON |
| C3. Traceability to requirements | Generation starts from a requirement [c1]. Check links after export | User maintains IDs manually | Each case cites an existing requirement ID. The matrix shows coverage |
| C4. Human review before saving | Edit steps, request a revision and choose cases to save [c1] | Manual copy-paste | Accept, edit, reject or regenerate a case and log the decision |
| C5. Where the model runs | Not stated [c1] | Vendor cloud | Organisation's own server (local open-weight model) |
| C6. Data handling statement | Not stated [c1] | Depends on plan and settings; data leaves the organisation | Documents never leave the organisation's infrastructure |
| C7. Explicit test design techniques | Not stated | User can specify techniques in the prompt | Technique selected and recorded per case (ISO/IEC/IEEE 29119-4) |
| C8. Russian / Kazakh requirements | Not stated | Depends on the model. No language trial yet | Planned EN/RU evaluation and a smaller KK sample |
| C9. Availability / cost | Confirm licence and usage limits before a trial | Depends on provider and plan | Self-hosted with hardware and operating costs |

## 4.3 Evidence

**Vendor pages checked on 28 December 2026**

- [x1] [Xray Cloud 6.9.0 release notes](https://docs.getxray.app/space/XRAYCLOUD/392921651/Xray%20Cloud%206.9.0%20Release%20Notes)
- [x2] [Xray AI capabilities and data use](https://www.getxray.app/xrays-ai-capabilities/)
- [t1] [TestRail generation workflow](https://support.testrail.com/hc/en-us/articles/37119835854484-Quick-Start-Generate-Test-Cases-with-AI)
- [t2] [TestRail responsible AI guide](https://support.testrail.com/hc/en-us/articles/41088265893652-Responsible-AI-Use-Guide)
- [q1] [Qase AI Test Designer](https://docs.qase.io/en/articles/9653096-ai-test-designer)
- [q2] [Qase providers, credits and controls](https://docs.qase.io/en/articles/14442830-ai-in-qase)

**qTest workflow checked on 1 January 2027**

- [c1] [Tricentis qTest SaaS guide to generating and editing cases from requirements](https://docs.tricentis.com/qtest-saas/content/manager/requirements_and_test_design/test_cases/create_and_delete_test_cases.htm)

## 4.4 Conclusion

E1–E3 already offer generation and human review. Qase also accepts files for context and includes boundary cases. The proposed contribution is a workflow that keeps inference local, extracts individually addressable requirements and measures both coverage and unsupported claims after review.

The cited pages do not establish whether every edition supports self-hosted inference or preserves links after export. A fair follow-up is to use the same synthetic RU and KK requirements, export the generated cases, inspect the saved IDs and record the edition, date and outcome. Until trials are available, claims about language quality or unsupported features remain open. Import formats for commercial tools are optional (FR-11).
