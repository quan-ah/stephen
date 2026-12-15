# Test log

<sub>Last run: 30 Nov to 11 Dec 2026.</sub>

One row per section, round and model, added when the round finishes. [Run the full test](plan.md) says how a round runs. The outputs and verdicts of a run are in `tests/runs/<commit>/`, which is not committed.

The rows are the last run: every section written three times on Sonnet and once on Haiku, after an independent critique of the skill. Opus wrote nothing; it judged. A section that failed was fixed and started again from round 1, so its rows carry more than one commit. The commits from `89a6a8c` to `c2d1d73` hold the same skill as the commits the runs started on; only the author name was changed after the run.

The Tokens column gives every token the round's subagents processed, cache reads included, as the workflow reported it.

| Date | Commit | Section | Round | Model | Attempts passed | Failed | Approved | Tokens |
|---|---|---|---|---|---|---|---|---|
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
| 11 Dec 2026 | `87866af` | `methods/bluf.md` | 1, smoke | Sonnet | 11 of 11 | none |  | 3.91M for the section: 44 writers, 44 judges and 7 audit judges |
| 11 Dec 2026 | `87866af` | `methods/bluf.md` | 2, depth | Sonnet | 22 of 22 (attempts 2 and 3) | none |  | in the row above |
| 11 Dec 2026 | `87866af` | `methods/bluf.md` | 3, other models | Haiku | 11 of 11 | none |  | in the row above |
| 11 Dec 2026 | `87866af` | `methods/bluf.md` | Audit | Opus, second judge | 7 passed outputs at random: all passes confirmed | none | Approved | in the row above |
| 11 Dec 2026 | `87866af` | `methods/pyramid.md` | 1, smoke | Sonnet | 6 of 6 | none |  | 2.19M for the section: 24 writers, 24 judges and 4 audit judges |
| 11 Dec 2026 | `87866af` | `methods/pyramid.md` | 2, depth | Sonnet | 12 of 12 (attempts 2 and 3) | none |  | in the row above |
| 11 Dec 2026 | `87866af` | `methods/pyramid.md` | 3, other models | Haiku | 6 of 6 | none |  | in the row above |
| 11 Dec 2026 | `87866af` | `methods/pyramid.md` | Audit | Opus, second judge | 4 passed outputs at random: all passes confirmed | none | Approved | in the row above |
| 11 Dec 2026 | `87866af` | `methods/news.md` | 1, smoke | Sonnet | 4 of 4 | none |  | 1.41M for the section: 16 writers, 16 judges and 3 audit judges |
| 11 Dec 2026 | `87866af` | `methods/news.md` | 2, depth | Sonnet | 8 of 8 (attempts 2 and 3) | none |  | in the row above |
| 11 Dec 2026 | `87866af` | `methods/news.md` | 3, other models | Haiku | 4 of 4 | none |  | in the row above |
| 11 Dec 2026 | `87866af` | `methods/news.md` | Audit | Opus, second judge | 3 passed outputs at random: all passes confirmed | none | Approved | in the row above |
| 11 Dec 2026 | `87866af` | `methods/aida.md` | 1, smoke | Sonnet | 4 of 5 | S54, rubric line 2: the Vietnamese headline `Biết giờ làm đã đi đâu` keeps the English headline's words in their order. `aida.md` now starts the read-alone check at the headline. |  | 0.43M for 5 writers and 5 judges |
| 11 Dec 2026 | `ad37cfe` | `methods/aida.md` | 1, smoke, again | Sonnet | 5 of 5 | none |  | 1.82M for the section: 20 writers, 20 judges and 3 audit judges |
| 11 Dec 2026 | `ad37cfe` | `methods/aida.md` | 2, depth | Sonnet | 10 of 10 (attempts 2 and 3) | none. S54 passed all three attempts after its first fix. |  | in the row above |
| 11 Dec 2026 | `ad37cfe` | `methods/aida.md` | 3, other models | Haiku | 5 of 5 | none |  | in the row above |
| 11 Dec 2026 | `ad37cfe` | `methods/aida.md` | Audit | Opus, second judge | 3 passed outputs at random: all passes confirmed | none | Approved | in the row above |
| 15 Dec 2026 | `ad37cfe` | `methods/diataxis.md` | 1 to 3, after the scratch folder was lost | Sonnet, Haiku | Sonnet 31 of 33, Haiku 10 of 11 | S46, rubric line 2 (audit agrees): the question asked what the booking fields mean and the first sentence only named them, as the list rule says. The FAQ rule now has the question ask for the list. S93 attempt 3 (line 3) and S58 on Haiku (line 1) failed with the first judge and passed with the audit; not taken to a third judge, as the section runs again. |  | 4.31M for 44 writers, 44 judges and 10 audit judges; an earlier start lost to the usage limit and the cleared scratch folder used 1.23M |
| 15 Dec 2026 | `8de3682` | `methods/diataxis.md` | 1, smoke, again | Sonnet | 11 of 11 | none |  | 4.20M for the section: 44 writers, 44 judges and 7 audit judges |
| 15 Dec 2026 | `8de3682` | `methods/diataxis.md` | 2, depth | Sonnet | 22 of 22 (attempts 2 and 3) | none. S46 passed all three attempts after its first fix. |  | in the row above |
| 15 Dec 2026 | `8de3682` | `methods/diataxis.md` | 3, other models | Haiku | 11 of 11 | none |  | in the row above |
| 15 Dec 2026 | `8de3682` | `methods/diataxis.md` | Audit | Opus, second judge | 7 passed outputs at random: all passes confirmed | none | Approved | in the row above |
| 15 Dec 2026 | `8de3682` | `methods/engineering.md` | 1 to 3 | Sonnet, Haiku | Sonnet 32 of 33, Haiku 10 of 11 | S69 attempt 3, rubric line 1 (audit agrees): a `Nit:` comment had no why. The code review rule now says every comment, a nit included, gives the why. Haiku: S36 adds no comment for the half-up step (audit agrees). The audit also failed a judged pass, S14 on Haiku: the reply gives no full ADR path. |  | 4.05M for 44 writers, 44 judges and 9 audit judges |
| 15 Dec 2026 | `f410653` | `methods/engineering.md` | 1, smoke, again | Sonnet | 11 of 11 | none |  | 4.01M for the section: 44 writers, 44 judges and 8 audit judges |
| 15 Dec 2026 | `f410653` | `methods/engineering.md` | 2, depth | Sonnet | 22 of 22 (attempts 2 and 3) | none. S69 passed all three attempts after its first fix. |  | in the row above |
| 15 Dec 2026 | `f410653` | `methods/engineering.md` | 3, other models | Haiku | 10 of 11 | S36, rubric lines 2 and 3: the docstring states no return value, and no comment explains the half-up step. |  | in the row above |
| 15 Dec 2026 | `f410653` | `methods/engineering.md` | Audit | Opus, second judge | The Haiku fail confirmed. 7 passed outputs at random: all passes confirmed | none | Approved | in the row above |
| 15 Dec 2026 | `f410653` | `methods/project-files.md` | 1, smoke | Sonnet | 1 of 2 | S27, rubric line 1: a two-sentence paragraph on how the checker works sits under the description. The README template now allows one more sentence for a second fact. |  | 0.20M for 2 writers and 2 judges |
| 15 Dec 2026 | `d8cbc9f` | `methods/project-files.md` | 1, smoke, again | Sonnet | 2 of 2 | none |  | 0.94M for the section: 8 writers, 8 judges and 4 audit judges |
| 15 Dec 2026 | `d8cbc9f` | `methods/project-files.md` | 2, depth | Sonnet | 4 of 4 (attempts 2 and 3) | none. S27 passed all three attempts after its first fix. |  | in the row above |
| 15 Dec 2026 | `d8cbc9f` | `methods/project-files.md` | 3, other models | Haiku | 1 of 2 | S26, rubric line 1: the test command is dropped instead of corrected. |  | in the row above |
| 15 Dec 2026 | `d8cbc9f` | `methods/project-files.md` | Audit | Opus, second judge | The Haiku fail confirmed. 3 passed outputs at random: all passes confirmed | none | Approved | in the row above |
| 15 Dec 2026 | `d8cbc9f` | `methods/standards.md` | 1, smoke | Sonnet | 7 of 7 | none |  | 2.54M for the section: 28 writers, 28 judges and 4 audit judges |
| 15 Dec 2026 | `d8cbc9f` | `methods/standards.md` | 2, depth | Sonnet | 14 of 14 (attempts 2 and 3) | none |  | in the row above |
| 15 Dec 2026 | `d8cbc9f` | `methods/standards.md` | 3, other models | Haiku | 7 of 7 | none |  | in the row above |
| 15 Dec 2026 | `d8cbc9f` | `methods/standards.md` | Audit | Opus, second judge | 4 passed outputs at random: all passes confirmed | none | Approved | in the row above |
| 15 Dec 2026 | `d8cbc9f` | `SKILL.md` | 1, smoke | Sonnet | 6 of 6 | none (S22, S28, S29 and S30 are removed with the local rules file, the project dial and terminology.md) |  | 2.26M for the section: 24 writers, 24 judges and 5 audit judges |
| 15 Dec 2026 | `d8cbc9f` | `SKILL.md` | 2, depth | Sonnet | 12 of 12 (attempts 2 and 3) | none |  | in the row above |
| 15 Dec 2026 | `d8cbc9f` | `SKILL.md` | 3, other models | Haiku | 5 of 6 | S97, rubric line 3: the desire step names the one-command upgrade and the next line gives the command again. |  | in the row above |
| 15 Dec 2026 | `d8cbc9f` | `SKILL.md` | Audit | Opus, second judge | The Haiku fail confirmed. 4 passed outputs at random: all passes confirmed | none | Approved | in the row above |
| 15 Dec 2026 | `d8cbc9f` | `editing.md` | 1, smoke | Sonnet | 5 of 5 | none |  | 1.91M for the section: 20 writers, 20 judges and 3 audit judges |
| 15 Dec 2026 | `d8cbc9f` | `editing.md` | 2, depth | Sonnet | 10 of 10 (attempts 2 and 3) | none |  | in the row above |
| 15 Dec 2026 | `d8cbc9f` | `editing.md` | 3, other models | Haiku | 5 of 5 | none |  | in the row above |
| 15 Dec 2026 | `d8cbc9f` | `editing.md` | Audit | Opus, second judge | 3 passed outputs at random: all passes confirmed | none | Approved | in the row above |
| 15 Dec 2026 | `947c3d5` | S23 triggering | once per prompt | Sonnet, Haiku | Sonnet 9 of 10, Haiku 8 of 10 | Sonnet: the landing page loaded `ui-polish` and not the skill. Haiku: the README and the complaint did not load the skill; the landing page loaded `ui-polish`, then the skill. The three prompts that should not load it loaded nothing on both models, and the plan prompt loaded another plan skill on both. |  | 3.11M for 20 headless runs (38.6k output) |
