# Test log

<sub>Last run: 30 Nov 2026.</sub>

One row per section, round and model, added when the round finishes. [Run the full test](plan.md) says how a round runs. The outputs and verdicts of a run are in `tests/runs/<commit>/`, which is not committed.

The rows are the last run: every section written again, three times on Sonnet and once on Haiku, after each template was compared with its source a second time. Opus wrote nothing; it judged. Four fixes were made on the way, so a section's rows carry the commit that holds its fix.

The Tokens column gives every token the round's subagents processed, cache reads included, as the workflow reported it.

| Date | Commit | Section | Round | Model | Attempts passed | Failed | Approved | Tokens |
|---|---|---|---|---|---|---|---|---|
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
| 30 Nov 2026 | `8cd5bd3` | `methods/project-files.md` | 1, smoke, again | Sonnet | 4 of 4 | none |  | 1.74M for the section: 16 writers, 16 judges and 3 audit judges |
| 30 Nov 2026 | `8cd5bd3` | `methods/project-files.md` | 2, depth | Sonnet | 8 of 8 (attempts 2 and 3) | none |  | in the row above |
| 30 Nov 2026 | `8cd5bd3` | `methods/project-files.md` | 3, other models | Haiku | 3 of 4 | S26, rubric line 1: the test command is kept as written and runs no tests. |  | in the row above |
| 30 Nov 2026 | `8cd5bd3` | `methods/project-files.md` | Audit | Opus, second judge | The Haiku fail confirmed, and 1 passed output confirmed. On S27 attempt 1 the two judges split on rubric line 1: the description is one sentence with a second fact on its own line below, as the template gives it, and the second judge counted two sentences. | The S27 rubric line now says a second fact on its own line passes |  | in the row above |
| 30 Nov 2026 | `cb94307` | `methods/project-files.md` | S27 again, three fresh writers | Sonnet | 3 of 3 | none | Approved: a second Opus judge confirmed all three | 483k for 3 writers and 6 judges |
| 30 Nov 2026 | `cb94307` | `methods/standards.md` | 1, smoke | Sonnet | 6 of 7 | S41, rubric line 2: the judge failed a Situation that names what is handed over and one date, for not giving "its state". The line named no wording, so the rubric was at fault: it now says Situation names what is handed over and holds no action. |  | 662k for 7 writers and 7 judges |
| 30 Nov 2026 | `184f42c` | `methods/standards.md` | 1, smoke, again | Sonnet | 7 of 7 | none |  | 2.86M for the section: 28 writers, 28 judges and 5 audit judges |
| 30 Nov 2026 | `184f42c` | `methods/standards.md` | 2, depth | Sonnet | 14 of 14 (attempts 2 and 3) | none |  | in the row above |
| 30 Nov 2026 | `184f42c` | `methods/standards.md` | 3, other models | Haiku | 6 of 7 | S17, rubric line 3: the SOP header names the head of purchasing as the approver of the SOP; the request says that role approves invoices. |  | in the row above |
| 30 Nov 2026 | `184f42c` | `methods/standards.md` | Audit | Opus, second judge | 4 passed outputs at random: all passes confirmed. On the S17 Haiku output the second judge passed line 3, so the two judges split; a Haiku result is for information | none | Approved | in the row above |
| 30 Nov 2026 | `184f42c` | `SKILL.md` | 1, smoke | Sonnet | 10 of 10 | none |  | 4.18M for the section: 40 writers, 40 judges and 8 audit judges |
| 30 Nov 2026 | `184f42c` | `SKILL.md` | 2, depth | Sonnet | 20 of 20 (attempts 2 and 3) | none |  | in the row above |
| 30 Nov 2026 | `184f42c` | `SKILL.md` | 3, other models | Haiku | 8 of 10 | S19, rubric line 3: a `Thank you.` line is added for warmth. S21, line 3: the tasks are in the point and again in the Tasks bullet. |  | in the row above |
| 30 Nov 2026 | `184f42c` | `SKILL.md` | Audit | Opus, second judge | The 2 Haiku fails confirmed. 6 passed outputs at random: all passes confirmed. No `~/.claude/stephen.local.md` was created during the section (S22) | none | Approved | in the row above |
| 30 Nov 2026 | `184f42c` | `editing.md` | 1, smoke | Sonnet | 5 of 5 | none |  | 2.10M for the section: 20 writers, 20 judges and 3 audit judges |
| 30 Nov 2026 | `184f42c` | `editing.md` | 2, depth | Sonnet | 10 of 10 (attempts 2 and 3) | none |  | in the row above |
| 30 Nov 2026 | `184f42c` | `editing.md` | 3, other models | Haiku | 5 of 5 | none |  | in the row above |
| 30 Nov 2026 | `184f42c` | `editing.md` | Audit | Opus, second judge | 3 passed outputs at random: all passes confirmed. The S18 fixture is unchanged | none | Approved | in the row above |
| 30 Nov 2026 | `184f42c` | S23, triggering | One headless run per prompt and model, each in its own scratch repo, after the description changed | Sonnet, Haiku | Loads when it should: Sonnet 7 of 7, Haiku 5 of 7. Stays out when it should: 3 of 3 on each model | Haiku did not load the skill for the README or the complaint. | The plan prompt loaded `superpowers:writing-plans` on both models, which the scenario accepts. One run per prompt is noise for Haiku | 63k output tokens for 20 runs |
| 30 Nov 2026 | `184f42c` | S27, without the skill | Baseline again, after its rubric line changed: one headless run per model outside the repo, Skill tool turned off, one Opus judge each | Sonnet, Haiku | 0 of 2 | Both fail rubric lines 1 to 3: a two-sentence description, no badges, and headings the template lacks. Every judge quote is in its output, and the lint reports nothing. |  | 11.9k output tokens for the 2 writers; 90k for the 2 judges |
| 30 Nov 2026 | `9a04eb9` | S7, S14, S41, S47, S78, S97, without the skill | Baseline for the six scenarios whose rubric changed and that had none: one headless run per model outside the repo, Skill tool turned off, one Opus judge each | Sonnet, Haiku | Sonnet 1 of 6 (S7). Haiku 0 of 6 | S14: no path, Status before Context, no "We will". S41: none of the four labels. S47: bullet lists and no `Evidence:` line. S78: the install command above the capabilities and given twice. S97: facts the prompt lacks and a chat-style closer. S7 on Haiku: a `check.py:` prefix. Every judge quote is in its output or reply. |  | 22.1k output tokens for the 12 writers; 511k for the 12 judges |
| 30 Nov 2026 | `9a04eb9` | The 14 baselines of the last run | Audit | Opus, second judge | All 14 verdicts confirmed: the 13 fails and the 1 pass (S7 on Sonnet). On S47 (Sonnet) the second judge failed line 4 as well | none |  | 596k for 14 judges |
| 30 Nov 2026 | `4380b8e` | `methods/bluf.md` | 1, smoke | Sonnet | 10 of 11 | S12, rubric line 1: the status is `Amber-Red (proposed)`, one of the five colours of the source the template names, and the rubric allowed only Amber or Red. The rubric was at fault: it now passes Amber-Red. |  | 1.03M for 11 writers and 11 judges |
| 1 Dec 2026 | `89a6a8c` | `methods/bluf.md` | 1, smoke, again | Sonnet | 11 of 11 | none |  | 4.46M for the section: 44 writers, 44 judges and 8 audit judges |
| 1 Dec 2026 | `89a6a8c` | `methods/bluf.md` | 2, depth | Sonnet | 22 of 22 (attempts 2 and 3) | none |  | in the row above |
| 1 Dec 2026 | `89a6a8c` | `methods/bluf.md` | 3, other models | Haiku | 10 of 11 | S39, rubric line 1: the opening gives the move and its date, and what the reader must do by when comes only in the list. |  | in the row above |
| 1 Dec 2026 | `89a6a8c` | `methods/bluf.md` | Audit | Opus, second judge | The Haiku fail confirmed. 7 passed outputs at random: all passes confirmed | none | Approved | in the row above |
| 1 Dec 2026 | `89a6a8c` | `methods/pyramid.md` | 1 to 3 | Sonnet, Haiku | Sonnet 17 of 18, Haiku 6 of 6 | S37, attempt 3, rubric line 4: `leaves us without a forklift of our own when the hire ends`, a drawback of hiring the prompt does not give. A second judge confirmed it. `pyramid.md` got a rule for it. |  | 2.52M for 24 writers, 24 judges and 5 audit judges |
| 1 Dec 2026 | `2e40356` | `methods/pyramid.md` | 1, smoke, again | Sonnet | 6 of 6 | none |  | 2.52M for the section: 24 writers, 24 judges and 5 audit judges |
| 1 Dec 2026 | `2e40356` | `methods/pyramid.md` | 2, depth | Sonnet | 12 of 12 (attempts 2 and 3) | none |  | in the row above |
| 1 Dec 2026 | `2e40356` | `methods/pyramid.md` | 3, other models | Haiku | 4 of 6 | S11, rubric line 2: the paragraph has a situation and a question and no complication. S73: the lint reports a Title Case heading. |  | in the row above |
| 1 Dec 2026 | `2e40356` | `methods/pyramid.md` | Audit | Opus, second judge | 4 passed outputs at random: all passes confirmed. On the S11 Haiku output the second judge passed line 2, so the two judges split; a Haiku result is for information | none | Approved | in the row above |
| 1 Dec 2026 | `2e40356` | `methods/news.md` | 1, smoke | Sonnet | 4 of 4 | none |  | 1.64M for the section: 16 writers, 16 judges and 4 audit judges |
| 1 Dec 2026 | `2e40356` | `methods/news.md` | 2, depth | Sonnet | 8 of 8 (attempts 2 and 3) | none |  | in the row above |
| 1 Dec 2026 | `2e40356` | `methods/news.md` | 3, other models | Haiku | 3 of 4 | S77, rubric line 1: the before figures are in the second paragraph, not the first. |  | in the row above |
| 1 Dec 2026 | `2e40356` | `methods/news.md` | Audit | Opus, second judge | The Haiku fail confirmed. 3 passed outputs at random: all passes confirmed | none | Approved | in the row above |
| 1 Dec 2026 | `2e40356` | `methods/aida.md` | 1, smoke | Sonnet | 5 of 5 | none |  | 2.04M for the section: 20 writers, 20 judges and 3 audit judges |
| 1 Dec 2026 | `2e40356` | `methods/aida.md` | 2, depth | Sonnet | 10 of 10 (attempts 2 and 3) | none |  | in the row above |
| 1 Dec 2026 | `2e40356` | `methods/aida.md` | 3, other models | Haiku | 5 of 5 | none |  | in the row above |
| 1 Dec 2026 | `2e40356` | `methods/aida.md` | Audit | Opus, second judge | 3 passed outputs at random: all passes confirmed | none | Approved | in the row above |
| 1 Dec 2026 | `2e40356` | `methods/diataxis.md` | 1, smoke | Sonnet | 11 of 11 | none |  | 4.69M for the section: 44 writers, 44 judges and 8 audit judges |
| 1 Dec 2026 | `2e40356` | `methods/diataxis.md` | 2, depth | Sonnet | 22 of 22 (attempts 2 and 3) | none |  | in the row above |
| 1 Dec 2026 | `2e40356` | `methods/diataxis.md` | 3, other models | Haiku | 9 of 11 | S3, rubric line 3: signing in is split over two steps, and one of them holds two entries. S57, lines 1 and 2: the five links sit in one flat list with no group headings. |  | in the row above |
| 1 Dec 2026 | `2e40356` | `methods/diataxis.md` | Audit | Opus, second judge | The 2 Haiku fails confirmed. 6 passed outputs at random: all passes confirmed | none | Approved | in the row above |
| 1 Dec 2026 | `2e40356` | `methods/engineering.md` | 1, smoke | Sonnet | 10 of 11 | S36, rubric line 3: the comment `# The config turns rounding off with a value of 1 or less.` repeats the docstring above it and the line below it. `engineering.md` now says a comment repeats neither. |  | 1.04M for 11 writers and 11 judges |
| 1 Dec 2026 | `01de691` | `methods/engineering.md` | 1 to 3, again | Sonnet, Haiku | Sonnet 32 of 33, Haiku 9 of 11 | S24, attempt 2, rubric line 3: the open question sits under a `### Open question` heading inside the design section. The first judge failed it, the second passed it and a third failed it, so it fails by majority. The rule and the rubric line now both say the question gets no heading of its own. Haiku: S14 gives no path; S36 names no return value, which the second judge passed. |  | 4.45M for 44 writers, 44 judges and 8 audit judges, and 43k for the third judge |
| 1 Dec 2026 | `c2d1d73` | `methods/engineering.md` | 1, smoke, third time | Sonnet | 11 of 11 | none |  | 4.44M for the section: 44 writers, 44 judges and 8 audit judges |
| 1 Dec 2026 | `c2d1d73` | `methods/engineering.md` | 2, depth | Sonnet | 22 of 22 (attempts 2 and 3) | none |  | in the row above |
| 1 Dec 2026 | `c2d1d73` | `methods/engineering.md` | 3, other models | Haiku | 10 of 11 | S14, rubric line 1: the path `doc/arch/adr-003.md` is in neither the document nor the reply. |  | in the row above |
| 1 Dec 2026 | `c2d1d73` | `methods/engineering.md` | Audit | Opus, second judge | The Haiku fail confirmed. 7 passed outputs at random: all passes confirmed | none | Approved | in the row above |
| 1 Dec 2026 | `c2d1d73` | `methods/project-files.md` | 1, smoke | Sonnet | 4 of 4 | none |  | 1.77M for the section: 16 writers, 16 judges and 3 audit judges |
| 1 Dec 2026 | `c2d1d73` | `methods/project-files.md` | 2, depth | Sonnet | 8 of 8 (attempts 2 and 3) | none |  | in the row above |
| 1 Dec 2026 | `c2d1d73` | `methods/project-files.md` | 3, other models | Haiku | 4 of 4 | none |  | in the row above |
| 1 Dec 2026 | `c2d1d73` | `methods/project-files.md` | Audit | Opus, second judge | 3 passed outputs at random: all passes confirmed | none | Approved | in the row above |
| 11 Dec 2026 | `c2d1d73` | `methods/standards.md` | 1 to 3 | Sonnet, Haiku | Sonnet 20 of 21, Haiku 6 of 7 | S33, attempt 3, rubric line 2: step 4 reads `Count the entries in october.csv, then run tick week.`, two actions in one step. A second judge confirmed it. `standards.md` now says to split such a step. Haiku: S48 has a point with no action or effect, confirmed. |  | 2.63M for 28 writers, 28 judges and 6 audit judges |
| 11 Dec 2026 | `4bf6789` | `methods/standards.md` | 1 to 3, again | Sonnet, Haiku | Sonnet 20 of 21, Haiku 7 of 7 | S33, attempt 2, rubric line 2: step 5 reads `Run tick week and count its entries.`, two actions again after the fix. The first judge failed it, the second passed it and a third failed it. The bug report type is removed, and S33 moved to failed-cases.md. |  | 2.57M for 28 writers, 28 judges and 5 audit judges, and 39k for the third judge |
| 11 Dec 2026 | `f28867a` | `methods/standards.md` | 1, smoke, third time | Sonnet | 6 of 6 | none |  | 2.23M for the section: 24 writers, 24 judges and 5 audit judges |
| 11 Dec 2026 | `f28867a` | `methods/standards.md` | 2, depth | Sonnet | 12 of 12 (attempts 2 and 3) | none |  | in the row above |
| 11 Dec 2026 | `f28867a` | `methods/standards.md` | 3, other models | Haiku | 5 of 6 | S41, rubric line 2: the Recommendation leaves out the 2 Dec date. |  | in the row above |
| 11 Dec 2026 | `f28867a` | `methods/standards.md` | Audit | Opus, second judge | The Haiku fail confirmed. 4 passed outputs at random: all passes confirmed | none | Approved | in the row above |
| 11 Dec 2026 | `f28867a` | `SKILL.md` | 1, smoke | Sonnet | 9 of 10 | S28, rubric line 2: the help page took the staff guide template and gave step 3 a second line, `You will see: **Today**, with the 4 rooms as columns.`, at ultra-concise. `SKILL.md` now says a step and its result share one line at that dial. |  | 0.86M for 10 writers and 10 judges |
| 11 Dec 2026 | `f434b1f` | `SKILL.md` | 1, smoke, again | Sonnet | 10 of 10 | none |  | 3.65M for the section: 40 writers, 40 judges and 6 audit judges |
| 11 Dec 2026 | `f434b1f` | `SKILL.md` | 2, depth | Sonnet | 20 of 20 (attempts 2 and 3) | none. S22: `~/.claude/stephen.local.md` matched its checksum after the run. |  | in the row above |
| 11 Dec 2026 | `f434b1f` | `SKILL.md` | 3, other models | Haiku | 10 of 10 | none |  | in the row above |
| 11 Dec 2026 | `f434b1f` | `SKILL.md` | Audit | Opus, second judge | 6 passed outputs at random: all passes confirmed | none | Approved | in the row above |
| 11 Dec 2026 | `f434b1f` | `editing.md` | 1, smoke | Sonnet | 5 of 5 | none |  | 1.96M for the section: 20 writers, 20 judges and 4 audit judges |
| 11 Dec 2026 | `f434b1f` | `editing.md` | 2, depth | Sonnet | 10 of 10 (attempts 2 and 3) | none |  | in the row above |
| 11 Dec 2026 | `f434b1f` | `editing.md` | 3, other models | Haiku | 4 of 5 | S95, rubric line 2: it moves the config and development paragraphs up under new headings. |  | in the row above |
| 11 Dec 2026 | `f434b1f` | `editing.md` | Audit | Opus, second judge | The Haiku fail confirmed (the second judge also failed line 3). 3 passed outputs at random: all passes confirmed | none | Approved | in the row above |
| 11 Dec 2026 | `9c1fc01` | S23 triggering | once per prompt | Sonnet, Haiku | Sonnet 9 of 10, Haiku 5 of 10 | Sonnet: the landing page loaded another installed skill for UI code and asked what tick is. Haiku: README, email, runbook, complaint and landing page did not load the skill. The three prompts that should not load it loaded nothing on both models, and the plan prompt loaded another plan skill on both. |  | 2.55M for 20 headless runs (29.7k output) |
| 11 Dec 2026 | `5a0ea8b` | `methods/standards.md` | 1, smoke, with the bug report back | Sonnet | 7 of 7 | none |  | 2.58M for the section: 28 writers, 28 judges and 5 audit judges |
| 11 Dec 2026 | `5a0ea8b` | `methods/standards.md` | 2, depth | Sonnet | 14 of 14 (attempts 2 and 3) | none. S33 passed all three attempts after its second fix. |  | in the row above |
| 11 Dec 2026 | `5a0ea8b` | `methods/standards.md` | 3, other models | Haiku | 6 of 7 | S41, rubric line 2: the Recommendation leaves out the 2 Dec date. |  | in the row above |
| 11 Dec 2026 | `5a0ea8b` | `methods/standards.md` | Audit | Opus, second judge | The Haiku fail confirmed. 4 passed outputs at random: all passes confirmed | none | Approved | in the row above |
