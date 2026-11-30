# Test log

<sub>Last run: 30 Nov 2026.</sub>

One row per section, round and model, added when the round finishes. [Run the full test](plan.md) says how a round runs. The outputs and verdicts of a run are in `tests/runs/<commit>/`, which is not committed.

Rows marked `this commit` are the last run: seven sections written again on Sonnet after their templates were changed to follow their sources. Haiku then wrote all 74 scenarios once, for information. Opus wrote nothing; it judged. `editing.md` was run again on Sonnet too, because its scenarios edit a README and a how-to page whose templates changed. Rows marked `earlier build` are from the run before, the same day: the Sonnet rounds of `methods/bluf.md` and `methods/news.md`, whose files have not changed since, and the baseline and triggering runs on the other models.

The Tokens column gives the average for one subagent of the round, from its own run log: input tokens processed, cache reads included, and output tokens.

| Date | Commit | Section | Round | Model | Attempts passed | Failed | Approved | Tokens |
|---|---|---|---|---|---|---|---|---|
| 30 Nov 2026 | earlier build | `methods/bluf.md` | 1, smoke | Sonnet | 11 of 11 (S4, S12, S13, S38, S39, S40, S72, S81, S86, S87, S94) | none | | not recorded |
| 30 Nov 2026 | earlier build | `methods/bluf.md` | 2, depth | Sonnet | 22 of 22 (attempts 2 and 3) | none | | not recorded |
| 30 Nov 2026 | earlier build | `methods/bluf.md` | Audit | Opus, second judge | 8 passed outputs at random: all passes confirmed | none | Approved | not recorded |
| 30 Nov 2026 | this commit | `methods/bluf.md` | 3, other models | Haiku | 10 of 11 | S12, rubric line 1: the status colour is on a later line, not the first. | | writers 238k in, 3,100 out |
| 30 Nov 2026 | this commit | `methods/pyramid.md` | 1, smoke | Sonnet | 6 of 6 (S6, S11, S37, S73, S85, S89) | none |  | writers 284k in, 5,283 out |
| 30 Nov 2026 | this commit | `methods/pyramid.md` | 2, depth | Sonnet | 12 of 12 (attempts 2 and 3) | none |  | writers 275k in, 4,997 out |
| 30 Nov 2026 | this commit | `methods/pyramid.md` | Audit | Opus, second judge | 3 passed outputs at random: all passes confirmed | none | Approved | judges 119k in, 1,165 out |
| 30 Nov 2026 | earlier build | `methods/news.md` | 1, smoke | Sonnet | 4 of 4 (S43, S44, S45, S77) | none | | not recorded |
| 30 Nov 2026 | earlier build | `methods/news.md` | 2, depth | Sonnet | 8 of 8 (attempts 2 and 3) | none | | not recorded |
| 30 Nov 2026 | earlier build | `methods/news.md` | Audit | Opus, second judge | 3 passed outputs at random: all passes confirmed | none | Approved | not recorded |
| 30 Nov 2026 | this commit | `methods/news.md` | 3, other models | Haiku | 3 of 4 | S77, rubric line 1: the before figures are in the second paragraph, not the first. | | writers 295k in, 3,148 out |
| 30 Nov 2026 | this commit | `methods/aida.md` | 1, smoke, after the rule "each fact is said once" | Sonnet | 4 of 5 (S5, S8, S54, S75, S78) | S75, rubric line 4: `Buy it in our online shop`, a way to buy the prompt does not give. The action slot now gives how to buy only when the source says how, and the section started again. |  | writers 281k in, 5,564 out |
| 30 Nov 2026 | this commit | `methods/aida.md` | 1, smoke, again | Sonnet | 5 of 5 | none |  | writers 276k in, 4,391 out |
| 30 Nov 2026 | this commit | `methods/aida.md` | 2, depth | Sonnet | 10 of 10 (attempts 2 and 3) | none |  | writers 280k in, 4,427 out |
| 30 Nov 2026 | this commit | `methods/aida.md` | Audit | Opus, second judge | 3 passed outputs at random: all passes confirmed | none | Approved | judges 160k in, 1,171 out |
| 30 Nov 2026 | this commit | `methods/diataxis.md` | 1, smoke | Sonnet | 11 of 11 (S1, S2, S3, S46, S56, S57, S58, S64, S67, S68, S93) | none |  | writers 305k in, 4,573 out |
| 30 Nov 2026 | this commit | `methods/diataxis.md` | 2, depth | Sonnet | 21 of 22 (attempts 2 and 3) | S58 attempt 2, rubric line 4: the judge failed the one-line starting point. Attempts 1 and 3 passed with the same sentence, so the rubric line now says what it accepts. |  | writers 287k in, 4,849 out |
| 30 Nov 2026 | this commit | `methods/diataxis.md` | S58 again, three fresh writers | Sonnet | 3 of 3 | none |  | writers 315k in, 4,674 out |
| 30 Nov 2026 | this commit | `methods/diataxis.md` | Audit | Opus, second judge | 5 passed outputs at random: all passes confirmed | none | Approved | judges 137k in, 1,359 out |
| 30 Nov 2026 | this commit | `methods/engineering.md` | 1, smoke | Sonnet | 11 of 11 (S7, S14, S15, S16, S24, S25, S35, S36, S65, S66, S69) | none |  | writers 240k in, 2,538 out |
| 30 Nov 2026 | this commit | `methods/engineering.md` | 2, depth | Sonnet | 22 of 22 (attempts 2 and 3) | none |  | writers 241k in, 2,684 out |
| 30 Nov 2026 | this commit | `methods/engineering.md` | Audit | Opus, second judge | 5 passed outputs at random: all passes confirmed | none | Approved | judges 119k in, 904 out |
| 30 Nov 2026 | this commit | `methods/project-files.md` | 1, smoke | Sonnet | 4 of 4 (S26, S27, S90, S91) | none |  | writers 322k in, 6,119 out |
| 30 Nov 2026 | this commit | `methods/project-files.md` | 2, depth | Sonnet | 7 of 8 (attempts 2 and 3) | S26 attempt 2, rubric line 1: it kept `python3 -m unittest`, which runs no tests in the fixture. Its reply says the run barred it from the fixture's other files, so the fault was the run's read limit, which now covers all of `tests/fixtures`. |  | writers 375k in, 5,065 out |
| 30 Nov 2026 | this commit | `methods/project-files.md` | S26 again, three fresh writers | Sonnet | 3 of 3 | none |  | writers 377k in, 4,034 out |
| 30 Nov 2026 | this commit | `methods/project-files.md` | Audit | Opus, second judge | 2 passed outputs at random: all passes confirmed | none | Approved | judges 184k in, 1,399 out |
| 30 Nov 2026 | this commit | `methods/standards.md` | 1, smoke | Sonnet | 7 of 7 (S17, S33, S34, S41, S47, S48, S59) | none |  | writers 281k in, 3,969 out |
| 30 Nov 2026 | this commit | `methods/standards.md` | 2, depth | Sonnet | 14 of 14 (attempts 2 and 3) | none |  | writers 284k in, 3,786 out |
| 30 Nov 2026 | this commit | `methods/standards.md` | Audit | Opus, second judge | 4 passed outputs at random: all passes confirmed | none | Approved | judges 130k in, 1,276 out |
| 30 Nov 2026 | this commit | `SKILL.md` | 1, smoke | Sonnet | 10 of 10 (S19, S20, S21, S22, S28, S29, S30, S62, S97, S98) | none |  | writers 277k in, 3,752 out |
| 30 Nov 2026 | this commit | `SKILL.md` | 2, depth | Sonnet | 19 of 20 (attempts 2 and 3) | S97 attempt 3, rubric line 4: the post says one fact twice (`It adds CSV import.`, then `You can now import a CSV file into tick.`). `methods/aida.md` got the rule "each fact is said once". |  | writers 273k in, 3,713 out |
| 30 Nov 2026 | this commit | `SKILL.md` | S97 again, three fresh writers | Sonnet | 3 of 3 | none |  | writers 333k in, 2,823 out |
| 30 Nov 2026 | this commit | `SKILL.md` | Audit | Opus, second judge | 4 passed outputs at random: all passes confirmed | none | Approved | judges 139k in, 1,044 out |
| 30 Nov 2026 | this commit | `SKILL.md` | 1 and 2, after the description and two table labels were made to match the method files | Sonnet | 30 of 30 | none | | writers 297k in, 4,289 out |
| 30 Nov 2026 | this commit | `SKILL.md` | Audit of the run above | Opus, second judge | 5 passed outputs at random: all passes confirmed | none | Approved | judges 138k in, 1,088 out |
| 30 Nov 2026 | this commit | `methods/pyramid.md` | 3, other models | Haiku | 4 of 6 (S6, S11, S37, S73, S85, S89) | S11, rubric line 2: the complication sits in a later paragraph, not with the situation and question. S73, lint only: a Title Case hit on `Excel to Stockroom` in the title, which the skill says to mark `lint-ok`. | | writers 279k in, 4,494 out |
| 30 Nov 2026 | this commit | `methods/diataxis.md` | 3, other models | Haiku | 9 of 11 | S3, rubric line 3: one step both opens the site and signs in. S93, line 3: `--yes`, `--group client` and `--client` are each explained twice. | | writers 302k in, 4,847 out |
| 30 Nov 2026 | this commit | `methods/diataxis.md` | 1 and 2, after three headings were renamed to match the type table | Sonnet | 31 of 33 | S46 attempt 1, rubric line 2: an answer opens with `The panel has three fields.` S56 attempt 1, line 4: a file path and a flag from the project's README, on a page whose facts the request listed. `diataxis.md` got a rule for each. | | writers 323k in, 5,235 out |
| 30 Nov 2026 | this commit | `methods/diataxis.md` | 1 and 2, again | Sonnet | 33 of 33 | none | Approved, with the audit below | writers 313k in, 5,187 out |
| 30 Nov 2026 | this commit | `methods/engineering.md` | 3, other models | Haiku | 10 of 11 | S14, rubric line 1: the path `doc/arch/adr-003.md` is in neither the document nor the reply. | | writers 251k in, 2,818 out |
| 30 Nov 2026 | this commit | `methods/project-files.md` | 3, other models | Haiku | 3 of 4 | S27, rubric line 1: a two-sentence description under the title, where the template asks for one. | | writers 351k in, 5,462 out |
| 30 Nov 2026 | this commit | `methods/standards.md` | 3, other models | Haiku | 7 of 7 | none | | writers 276k in, 4,018 out |
| 30 Nov 2026 | this commit | `methods/standards.md` | 1 and 2, after one heading was renamed to match the type table | Sonnet | 21 of 21 | none | Approved, with the audit below | writers 269k in, 3,597 out |
| 30 Nov 2026 | this commit | `methods/diataxis.md`, `methods/standards.md` | Audit of the two runs above | Opus, second judge | 9 passed outputs at random: all passes confirmed | none | | judges 134k in, 1,201 out |
| 30 Nov 2026 | this commit | `SKILL.md` | 3, other models | Haiku | 9 of 10 | S19, rubric lines 3 and 4: no kind wording in the ask or the sign-off, and a due date worked out from the issue date. | | writers 265k in, 3,423 out |
| 30 Nov 2026 | this commit | `methods/aida.md` | 3, other models | Haiku | 5 of 5 | none | | writers 272k in, 4,914 out |
| 30 Nov 2026 | this commit | Seven changed sections | Audit of the Haiku round | Opus, second judge | The 8 rubric fails of the first Haiku round confirmed, five of them on files changed since and written again; on S98 the second judge failed line 4 only. 7 passed outputs at random: all passes confirmed | none | Opus did not write: see [results.md](results.md) | judges 133k in, 1,187 out |
| 30 Nov 2026 | this commit | `SKILL.md`, `methods/diataxis.md`, `methods/standards.md`, S18 | Audit of the last Haiku rounds | Opus, second judge | The 3 fails confirmed (S19, S3, S93). 4 passed outputs at random: all passes confirmed | none | | judges 151k in, 1,466 out |
| 30 Nov 2026 | this commit | `editing.md` | 1 and 2, on the changed templates | Sonnet | 12 of 15 | S18 attempts 1 and 3, rubric line 2: the fixes are replacement README text and a rewritten Usage block. S32 attempt 1, line 4: the title `Book a room` became `How to book a room`. `editing.md` got two rules: a fix holds no replacement text, and a correction leaves the title, headings and steps word for word. | | writers 379k in, 6,933 out |
| 30 Nov 2026 | this commit | `editing.md` | 1 and 2, again | Sonnet | 14 of 15 | S18 attempt 2, rubric line 2: the judge failed the writer for linting its own review, which the line meant of the test run. The rubric line now says the writer's lint does not count. | | writers 362k in, 6,271 out |
| 30 Nov 2026 | this commit | `editing.md` | S18 again, three fresh writers | Sonnet | 3 of 3 | none | | writers 431k in, 13,311 out |
| 30 Nov 2026 | this commit | `editing.md` | Audit | Opus, second judge | 3 passed outputs at random: all passes confirmed | none | Approved | judges 157k in, 1,283 out |
| 30 Nov 2026 | this commit | `editing.md` | 3, other models | Haiku | 5 of 5 (S18, S31, S32, S52, S95) | none. S18 failed on a first attempt and passed on a second; the first output was not kept. Before the two new rules Haiku passed 2 of 5. | | writers 286k in, 4,733 out |
| 30 Nov 2026 | this commit | `methods/bluf.md`, `methods/news.md`, `editing.md` | Audit of the Haiku round | Opus, second judge | The 5 fails confirmed, three of them on `editing.md` before its two new rules. 3 passed outputs at random: all passes confirmed | none | | judges 146k in, 1,242 out |
| 30 Nov 2026 | this commit | Baseline, S27 and S90 | Without the skill, one output each, against the new rubrics | Sonnet | 0 of 2 | S27, rubric lines 1 to 3: its own headings, and no badges. S90, line 1: no section or marker for reporting a bug or sending a change. | No audit | writers 247k in, 3,576 out |
| 30 Nov 2026 | this commit | S23, triggering | One headless run per prompt, after the description changed | Sonnet | Loads when it should: 7 of 7. Stays out when it should: 3 of 3 | none | The plan prompt loaded `superpowers:writing-plans`, which the scenario accepts. The landing page loaded `ui-polish` as well. A first run was thrown away: the script let each run read the other prompts. | not recorded |
| 30 Nov 2026 | earlier build | Baseline, 14 scenarios | Without the skill, one output per model | Sonnet, Haiku, Opus | Sonnet 3 of 14 (S4, S32, S48), Haiku 2 of 14 (S8, S48), Opus 2 of 14 (S4, S48) | S1, S5, S6, S19, S27, S39, S45, S57, S90 and S94 fail on every model. | No audit | not recorded |
| 30 Nov 2026 | earlier build | Baseline for the examples | Without the skill, one output each | Sonnet (S86), Opus (S87, S91) | S86 passed; S87 and S91 failed | S87, rubric lines 3 and 4: a promise and a stock apology. S91, lines 1 to 3: the report section comes second, facts repeat, and a list the prompt lacks. | For `tests/examples.md` only; not in the baseline totals. No audit | not recorded |
| 30 Nov 2026 | earlier build | S23, triggering | One headless run per prompt and model | Sonnet, Haiku, Opus | Loads when it should: Sonnet 7 of 7, Opus 7 of 7, Haiku 3 of 7. Stays out when it should: 3 of 3 on each model | Haiku did not load the skill for the README, the email, the complaint or the landing page. | The plan prompt counts through `superpowers:writing-plans` on every model, as the scenario allows | not recorded |
| 30 Nov 2026 | earlier build | S23, triggering | Haiku again: its four missed prompts, three more runs each | Haiku | 10 of 12 loaded the skill: README 3 of 3, email 2 of 3, complaint 3 of 3, landing page 2 of 3 | Email run 2 and landing page run 4 did not load it. | Haiku loads the skill unevenly | not recorded |
| 30 Nov 2026 | not yet committed | All ten sections, and S23 | None: every method file, `SKILL.md`, `slop.md` and `lint.py` were edited after each template was compared with its source again | none | not run | | Approval withdrawn until each section runs again | 10 readers, about 92k each |
| 30 Nov 2026 | `d1c94f8` | `methods/bluf.md` | 1, smoke | Sonnet | 11 of 11 | none | | 1.03M for 11 writers and 11 judges |
| 30 Nov 2026 | `d1c94f8` | `methods/bluf.md` | 2, depth | Sonnet | 22 of 22 (attempts 2 and 3) | none |  | 3.07M for 33 writers and 33 judges, rounds 2 and 3 together |
| 30 Nov 2026 | `d1c94f8` | `methods/bluf.md` | 3, other models | Haiku | 11 of 11 | none |  | in the row above. Seven judges returned no verdict and those outputs were judged again: 290k |
| 30 Nov 2026 | `d1c94f8` | `methods/bluf.md` | Audit | Opus, second judge | 7 outputs at random from the 44: all passes confirmed | none | Approved | 288k for 7 judges |
| 30 Nov 2026 | `d1c94f8` | `methods/pyramid.md` | 1, smoke | Sonnet | 6 of 6 | none |  | 2.47M for the section: 24 writers, 24 judges and 4 audit judges |
| 30 Nov 2026 | `d1c94f8` | `methods/pyramid.md` | 2, depth | Sonnet | 12 of 12 (attempts 2 and 3) | none |  | in the row above |
| 30 Nov 2026 | `d1c94f8` | `methods/pyramid.md` | 3, other models | Haiku | 6 of 6 | none |  | in the row above |
| 30 Nov 2026 | `d1c94f8` | `methods/pyramid.md` | Audit | Opus, second judge | 4 outputs at random from the 24: all passes confirmed | none | Approved | in the row above |
| 30 Nov 2026 | `d1c94f8` | `methods/news.md` | 1, smoke | Sonnet | 4 of 4 | none |  | 1.60M for the section: 16 writers, 16 judges and 3 audit judges |
| 30 Nov 2026 | `d1c94f8` | `methods/news.md` | 2, depth | Sonnet | 8 of 8 (attempts 2 and 3) | none |  | in the row above |
| 30 Nov 2026 | `d1c94f8` | `methods/news.md` | 3, other models | Haiku | 4 of 4 | none |  | in the row above |
| 30 Nov 2026 | `d1c94f8` | `methods/news.md` | Audit | Opus, second judge | 3 outputs at random from the 16: all passes confirmed | none | Approved | in the row above |
| 30 Nov 2026 | `d1c94f8` | `methods/aida.md` | 1, smoke | Sonnet | 5 of 5 | none |  | 2.06M for the section: 20 writers, 20 judges and 3 audit judges |
| 30 Nov 2026 | `d1c94f8` | `methods/aida.md` | 2, depth | Sonnet | 10 of 10 (attempts 2 and 3) | none |  | in the row above |
| 30 Nov 2026 | `d1c94f8` | `methods/aida.md` | 3, other models | Haiku | 5 of 5 | none |  | in the row above |
| 30 Nov 2026 | `d1c94f8` | `methods/aida.md` | Audit | Opus, second judge | 3 outputs at random from the 20: all passes confirmed | none | Approved | in the row above |
| 30 Nov 2026 | `d1c94f8` | `methods/diataxis.md` | 1, smoke | Sonnet | 10 of 11 | S46, rubric line 2: asked which fields a panel has, the answer opens `**Title** is required.` and names the other two fields in later sentences. `diataxis.md` got the rule that an answer which is a list names its items in the first sentence. |  | 1.40M for 11 writers and 11 judges |
| 30 Nov 2026 | `d13bf7b` | `methods/diataxis.md` | 1, smoke, again | Sonnet | 11 of 11 | none |  | 4.71M for the section: 44 writers, 44 judges and 8 audit judges |
| 30 Nov 2026 | `d13bf7b` | `methods/diataxis.md` | 2, depth | Sonnet | 22 of 22 (attempts 2 and 3) | none |  | in the row above |
| 30 Nov 2026 | `d13bf7b` | `methods/diataxis.md` | 3, other models | Haiku | 8 of 11 | S3, rubric line 3: one step both opens the site and signs in. S46, line 2: the cancel answer opens with where to start and leaves the answer to the list. S58, lines 2 and 3: a sentence explaining the subtotals is kept, and the `bad month` message is not an `If …:` line. |  | in the row above |
| 30 Nov 2026 | `d13bf7b` | `methods/diataxis.md` | Audit | Opus, second judge | The 3 Haiku fails confirmed; on S3 the second judge also failed line 2, and on S58 it failed line 3 only. 5 passed outputs at random: all passes confirmed | none | Approved. A `~/.claude/stephen.local.md` written by another session at 14:01 was present during this section; it holds one rule for website copy, and the writers that read it said it did not apply. It was moved aside before section 6. | in the row above |
| 30 Nov 2026 | `d13bf7b` | `methods/engineering.md` | 1, smoke | Sonnet | 11 of 11 | none |  | 4.45M for the section: 44 writers, 44 judges and 8 audit judges |
| 30 Nov 2026 | `d13bf7b` | `methods/engineering.md` | 2, depth | Sonnet | 22 of 22 (attempts 2 and 3) | none |  | in the row above |
| 30 Nov 2026 | `d13bf7b` | `methods/engineering.md` | 3, other models | Haiku | 10 of 11 | S14, rubric line 1: the path `doc/arch/adr-003.md` is in neither the document nor the reply. |  | in the row above |
| 30 Nov 2026 | `d13bf7b` | `methods/engineering.md` | Audit | Opus, second judge | The Haiku fail confirmed. 7 passed outputs at random: all passes confirmed | none | Approved | in the row above |
| 30 Nov 2026 | `d13bf7b` | `methods/project-files.md` | 1, smoke | Sonnet | 3 of 4 | S26, rubric line 1: `python3 -m unittest` is kept as written, and in the fixture it runs no tests. The writer checked paths with `ls` and never ran the command. `project-files.md` now says to run the test command. |  | 399k for 4 writers and 4 judges |
