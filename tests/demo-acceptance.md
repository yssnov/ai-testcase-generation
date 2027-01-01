# January acceptance walkthrough

Use [two synthetic requirements](demo-requirements.txt), an empty project, a reviewer account and a local model. Never upload interview transcripts. Run against a clean checkout. Record the commit, OS, installation commands, model revision, runtime, hardware, quantisation, prompt revision, seed, date and reviewer alongside the results. The current repository lacks a runnable implementation.

Run D1–D6 with the local model. Use a fresh copy of the table for each run and enter the actual observation, a verdict (Pass, Fail or Blocked) and a link to the evidence. Keep D7 in a separate harness run. The threshold in REQ-012 belongs to the sample document and is unrelated to the application's own login configuration.

| Step | Requirement | Action | Expected observation | Actual result |
|---|---|---|---|---|
| D1 | FR-02/03 | Upload the TXT fixture and reopen the document. | Two distinct requirements with stable IDs. Note any mapping from source labels to assigned IDs. | Not run |
| D2 | FR-04 | Inspect the second requirement. | The reviewer can see why “fast” lacks a value and unit. | Not run |
| D3 | FR-05/06 | Select only the first requirement and request up to six cases including boundary values. | Progress is visible. A schema-valid result references only the selected ID. Check the fourth and fifth failed attempts within the window. Record any missing boundary or invented behaviour. | Not run |
| D4 | FR-08 | Append “(reviewed)” to one title, accept it, reject another case and reload. Leave any other drafts pending. | The edited title, decisions, reviewer and time persist. | Not run |
| D5 | FR-09 | Open coverage. | One distinct requirement has an accepted case. Both UI coverage and accepted coverage are 50%. REQ-013 is uncovered, even if several drafts refer to REQ-012. | Not run |
| D6 | FR-10 | Export accepted cases to CSV and open the file. | Only the accepted case appears, with the edit, steps, expected results and correct source ID. | Not run |
| D7 | FR-06 | In a separate run, change the first draft's only ID in the [example response](../docs/08-ux-prototype.md#83-interaction-with-external-systems-api-and-data-examples) to REQ-999. Return the original response on retry. | The harness records a regeneration request. No invalid link or partial result from the first attempt is stored. | Not run |

If D3 returns fewer than two drafts, record the count. Mark any dependent steps that cannot run as Blocked. To exercise D4–D6 separately, use the [two controlled drafts](../docs/08-ux-prototype.md#83-interaction-with-external-systems-api-and-data-examples) in an isolated copy of the project with the corresponding source ID. Label this run simulated. Keep the original model results even if the simulation passes.

Attach the CSV, job log and failure notes to a dated report. Passing these steps alone does not verify all formats, full coverage targets or service reliability.
