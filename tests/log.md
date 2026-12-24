# Test log

<sub>Last full run: 11 to 15 Dec 2026; 2.1.0 and audit-fixes spot checks: 22 to 23 Dec 2026.</sub>

One row per section, round and model, added when the round finishes. [Run the full test](plan.md) says how a round runs. The outputs and verdicts of a run are in `tests/runs/<commit>/`, which is not committed.

The rows are the last run: every section written three times on Sonnet and once on Haiku, after an audit cut the skill from 1,605 lines to 1,381. Opus wrote nothing; it judged. A section that failed was fixed and started again from round 1, so its rows carry more than one commit.

The Tokens column gives every token the round's subagents processed, cache reads included, as the workflow reported it.

| Date | Commit | Section | Round | Model | Attempts passed | Failed | Approved | Tokens |
|---|---|---|---|---|---|---|---|---|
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
| 22 Dec 2026 | `8342908` | 2.1.0 spot check (S34, S89) | 1 attempt each | Gemini Neon (Medium) | 2 of 2 | none; judged in fresh sessions by Claude Opus 5.5 (Medium) with quotes verified and 0 lint hits | Not a full run | 0.27M for 2 writers (judge tokens in row below) |
| 22 Dec 2026 | `594477e` | 2.1.0 spot check (S18, S24, S37, S56, S62, S77, S95, S98) | 1 attempt each | Gemini Neon (Medium) | 8 of 8 | none; all 8 plus saved S34 and S89 judged in fresh sessions by Claude Opus 5.5 (Medium) with quotes verified and 0 lint hits (S18 not linted) | Not a full run | 2.25M (1.21M for 8 writers, 1.05M for 10 judges, cache reads included) |
| 22 Dec 2026 | `f46b4f0` | S23 triggering (agy, no Claude Code) | 1 attempt per prompt | Gemini Neon (Medium) | 10 of 10 | none; ran in fresh agy sessions before the edits in `f46b4f0` (description unchanged). Loaded `SKILL.md` on 6 of 6 prompts with no other skill (commit, README shorter, email, runbook, complaint, landing page); plan loaded superpowers `brainstorming` and `writing-plans` (accepted); fix test, regex and rename loaded nothing (3 of 3) | Not a full run | 0.77M (765,340 total, 16,454 output, cache reads included, for 10 agy sessions) |
| 22 to 23 Dec 2026 | `f46b4f0` | audit-fixes spot check (S4, S27, S99) | 1 attempt each | Gemini Neon (Medium) | 3 of 3 | none; S4 and S27 ran on a tree that differs from `f46b4f0` only in the step 4.3 example, and S99 is the rerun on `f46b4f0` (pass, 5 of 5 rubric lines). Judged in fresh sessions by Claude Opus 5.5 (Medium), quotes checked with `tests/check.py`; lint hits: 0 on S4, 0 on S27, 2 on S99 (banned phrase `Enhanced` in `Enhanced Support Plan` on lines 1 and 5, allowed by step 4.3 and named in reply). Problems: agy sandbox blocked lint.py via the symlinked skill path for S4 and S99; writers fell back to a manual check | Not a full run | 0.73M first round (S4, S27 and an earlier S99 prompt, since replaced) + 0.16M S99 rerun (160,240 total: 115,142 writer, 45,098 judge, 7,412 output, cache reads included) |
| 24 Dec 2026 | `b3df393` | `methods/bluf.md` | 1, smoke | Sonnet | 12 of 12 | none |  | 3.65M for the section after a restart at a usage limit; the tokens used before the restart are not counted |
| 24 Dec 2026 | `b3df393` | `methods/bluf.md` | 2, depth | Sonnet | 20 of 24 (attempts 2 and 3) | S99 attempts 2 and 3, rubric line 3: a need the prompt does not state (`our IT team needs the plan in place before it`). S38 attempt 2, rubric line 4: `CSV import caused most of the missed resolution targets`, where the prompt says only that 48 of the 62 were about CSV import. S81 attempt 2, rubric line 2: the subject ties the delivery date to PO 4471. `bluf.md` now asks for the fact as the source states it, and its sample email no longer states a need. |  | in the row above |
| 24 Dec 2026 | `b3df393` | `methods/bluf.md` | 3, other models | Haiku | 12 of 12 | none |  | in the row above |
| 24 Dec 2026 | `b3df393` | `methods/bluf.md` | Audit | Opus, second judge | 6 passed outputs at random: all passes confirmed. The S99 and S38 fails confirmed | S81 attempt 2 failed with the first judge and passed with the audit; not taken to a third judge, as the section runs again |  | in the row above |
| 24 Dec 2026 | `b3df393` | `methods/bluf.md`, Gemini check | 1 attempt each | Gemini Neon (Medium) | 12 of 12 | none; judged by Claude Opus in fresh subagents, quotes checked with `tests/check.py` | Not a full run | 1.02M for 12 writers; the judges' tokens are not counted |
| 24 Dec 2026 | `c611bfe` | `methods/bluf.md` | 1, smoke, again | Sonnet | 12 of 12 | none |  | 4.06M for the section: 48 writers, 48 judges and 8 audit judges |
| 24 Dec 2026 | `c611bfe` | `methods/bluf.md` | 2, depth | Sonnet | 24 of 24 (attempts 2 and 3) | none. S38 and S99 passed all three attempts after their first fix, and S81 passed all three with no fix. |  | in the row above |
| 24 Dec 2026 | `c611bfe` | `methods/bluf.md` | 3, other models | Haiku | 11 of 12 | S99, rubric line 3: a need the prompt does not state (`the plan must start before it`). |  | in the row above |
| 24 Dec 2026 | `c611bfe` | `methods/bluf.md` | Audit | Opus, second judge | The Haiku fail confirmed. 7 passed outputs at random: all passes confirmed | none | Approved | in the row above |
| 24 Dec 2026 | `be21727` | `methods/pyramid.md` | 1, smoke | Sonnet | 6 of 6 | none |  | 2.22M for the section: 24 writers, 24 judges, 5 audit judges and 1 third judge |
| 24 Dec 2026 | `be21727` | `methods/pyramid.md` | 2, depth | Sonnet | 12 of 12 (attempts 2 and 3) | none. S89 attempt 2 passed by two judges to one; the audit row has the split. |  | in the row above |
| 24 Dec 2026 | `be21727` | `methods/pyramid.md` | 3, other models | Haiku | 5 of 6 | S37, rubric line 4: a benefit the prompt does not give (`A second forklift would cover those days.`). |  | in the row above |
| 24 Dec 2026 | `be21727` | `methods/pyramid.md` | Audit | Opus, second judge | The Haiku fail confirmed. 4 passed outputs at random: 3 passes confirmed, 1 split | S89 attempt 2, rubric line 4: the audit called `a gain of 7.5 percentage points` padding with derived arithmetic. The first judge had passed it, and a third fresh Opus judge passed it, so the majority passes. | Approved | in the row above |
| 24 Dec 2026 | `074c12a` | `methods/news.md` | 1, smoke | Sonnet | 3 of 4 | S44, rubric line 4: `From the opening day, orders placed before 11:00 are delivered the same day`, where the prompt gives no start date for the service. The date rule sat under the blog post; `news.md` now states it for every type. |  | 0.33M for 4 writers and 4 judges |
| 24 Dec 2026 | `3778253` | `methods/news.md` | 1, smoke, again | Sonnet | 4 of 4 | none |  | 1.33M for the section: 16 writers, 16 judges and 3 audit judges |
| 24 Dec 2026 | `3778253` | `methods/news.md` | 2, depth | Sonnet | 8 of 8 (attempts 2 and 3) | none. S44 passed all three attempts after its first fix. |  | in the row above |
| 24 Dec 2026 | `3778253` | `methods/news.md` | 3, other models | Haiku | 4 of 4 | none |  | in the row above |
| 24 Dec 2026 | `3778253` | `methods/news.md` | Audit | Opus, second judge | 3 passed outputs at random: all passes confirmed | none | Approved | in the row above |
| 24 Dec 2026 | `09aede5` | `methods/aida.md` | 1, smoke | Sonnet | 5 of 5 | none |  | 1.91M for the section: 20 writers, 20 judges and 6 audit judges |
| 24 Dec 2026 | `09aede5` | `methods/aida.md` | 2, depth | Sonnet | 9 of 10 (attempts 2 and 3) | S54 attempt 3, rubric line 2: the Vietnamese follows the English word order. The rule was not fixed: the owner removed the two-language rules and the three Vietnamese scenarios, S20, S54 and S98. |  | in the row above |
| 24 Dec 2026 | `09aede5` | `methods/aida.md` | 3, other models | Haiku | 3 of 5 | S5, rubric line 3: a price phrase PRODUCT.md does not use (`No cost to use`). S54, rubric line 2: the Vietnamese follows the English word order. |  | in the row above |
| 24 Dec 2026 | `09aede5` | `methods/aida.md` | Audit | Opus, second judge | The three fails confirmed. 3 passed outputs at random: all passes confirmed | none |  | in the row above |
| 24 Dec 2026 | `c1ca902` | `methods/aida.md` | 1, smoke, again | Sonnet | 3 of 4 | S75, rubric line 4: `keeps your drink at the temperature you filled it`, where the prompt says only cold for 24 hours and hot for 12. `aida.md` now holds the first line to the source's words and limits. |  | 0.32M for 4 writers and 4 judges |
| 24 Dec 2026 | `993b340` | `methods/aida.md` | 1, smoke, again | Sonnet | 4 of 4 | none |  | 1.51M for the section: 16 writers, 16 judges and 3 audit judges |
| 24 Dec 2026 | `993b340` | `methods/aida.md` | 2, depth | Sonnet | 8 of 8 (attempts 2 and 3) | none. S75 passed all three attempts after its first fix. |  | in the row above |
| 24 Dec 2026 | `993b340` | `methods/aida.md` | 3, other models | Haiku | 4 of 4 | none |  | in the row above |
| 24 Dec 2026 | `993b340` | `methods/aida.md` | Audit | Opus, second judge | 3 passed outputs at random: all passes confirmed | none | Approved | in the row above |
| 24 Dec 2026 | `269df68` | `methods/diataxis.md` | 1, smoke | Sonnet | 11 of 11 | none |  | 4.33M for the section: 44 writers, 44 judges and 10 audit judges |
| 24 Dec 2026 | `269df68` | `methods/diataxis.md` | 2, depth | Sonnet | 20 of 22 (attempts 2 and 3) | S1 attempt 2, rubric line 3: an aside on where tick creates its database. The ban now has its own bullet and a last check. S93 attempt 3, rubric line 3: the reference tables explained again the commands and options the tasks had explained. The one-page guide now has a template. |  | in the row above |
| 24 Dec 2026 | `269df68` | `methods/diataxis.md` | 3, other models | Haiku | 10 of 11 | S68, rubric line 4: an `mv` command the prompt does not give. |  | in the row above |
| 24 Dec 2026 | `269df68` | `methods/diataxis.md` | Audit | Opus, second judge | The three fails confirmed. 7 passed outputs at random: all passes confirmed | none |  | in the row above |
