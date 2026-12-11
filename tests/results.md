# Test results

<sub>Last run: 30 Nov to 11 Dec 2026, at commits `89a6a8c` to `5a0ea8b`.</sub>

With the skill, all 74 scenarios pass three attempts of three on Sonnet, so all ten sections are approved. The run wrote every section again, one at a time, after an independent critique of the skill: Sonnet wrote each scenario three times and Haiku once, with Opus as judge. Opus did not write: it costs more, and Sonnet is the model the skill is approved on. Six fixes were made on the way, and each section ran again from round 1 at the commit that holds its fix. Without the skill, 21 scenarios were written on each model for comparison. [Run the full test](plan.md) says how a run works, [log.md](log.md) has a row for each round, the scenarios and rubrics are in [scenarios.md](scenarios.md), and four pairs of outputs are in [examples.md](examples.md).

## How the run works

- One fresh subagent writes each attempt. It reads the prompt from a file and never sees the rubric or another attempt.
- With the skill, the subagent follows `skills/writing/SKILL.md`. Without it, a headless `claude -p` session outside this repo writes the document with the Skill tool turned off.
- Each writer is told to treat `~/.claude/stephen.local.md` as absent, except in S22, which names its own rules file. A checksum showed the real file unchanged after the run.
- A fresh judge on Opus scores each output against every rubric line and quotes the line that decides it. `tests/check.py` searches the output for each quote, and a verdict whose quote is missing is void.
- `lint.py` runs on every output. An attempt passes when every rubric line holds and the lint reports nothing.
- A second Opus judge audits every failed output and a random 15% of the passed ones. When the two disagree, a third decides.

## Scenarios passed, with the skill

Sonnet is the standard: a scenario counts when all three of its attempts pass. Haiku writes each scenario once, for information. Each figure is from the section's approved run.

| Section | Commit | Scenarios | Sonnet, 3 of 3 | Haiku, one attempt |
|---|---|---|---|---|
| `methods/bluf.md` | `89a6a8c` | 11 | 11 | 10 |
| `methods/pyramid.md` | `2e40356` | 6 | 6 | 4 |
| `methods/news.md` | `2e40356` | 4 | 4 | 3 |
| `methods/aida.md` | `2e40356` | 5 | 5 | 5 |
| `methods/diataxis.md` | `2e40356` | 11 | 11 | 9 |
| `methods/engineering.md` | `c2d1d73` | 11 | 11 | 10 |
| `methods/project-files.md` | `c2d1d73` | 4 | 4 | 4 |
| `methods/standards.md` | `5a0ea8b` | 7 | 7 | 6 |
| `SKILL.md` | `f434b1f` | 10 | 10 | 10 |
| `editing.md` | `f434b1f` | 5 | 5 | 4 |
| Total | | 74 | 74 | 65 |

The 9 outputs that failed on Haiku are in [failed-cases.md](failed-cases.md), with the 7 Sonnet attempts that failed during the run and what closed each.

On Sonnet, 365 attempts were written in the run and the first judge failed 7. Six were slips of the skill (S37, S36, S24, S33 twice, S28) and one was a fault of a rubric line (S12). On S24 and on the second S33 the second judge passed the attempt and a third failed it. Each was fixed, and its section was written again from round 1 until three of three passed. The bug report (S33) failed after its first fix and passed after its second, the last fix the plan allows before a type is removed.

## Which model to use

- **Sonnet** is the model to write with. Every scenario passes three attempts of three on it.
- **Opus** is not tested. The skill is made for Sonnet, Haiku and cheaper models, so Opus writes no test output and these results hold no Opus figure. It is used here as the judge only.
- **Haiku** passes 65 of 74 on one attempt each. It gets the structure right and misses one fine rule of a template in about one document in eight. Read its output against the template before you send it.

## Scenarios passed, without the skill

One output on each model for 21 scenarios: S1, S4, S5, S6, S7, S8, S14, S19, S24, S27, S32, S39, S41, S45, S47, S48, S57, S78, S90, S94 and S97. Each was written in this run by a headless session outside this repo, with the Skill tool turned off, so the writer saw neither the skill nor this repo's `CLAUDE.md`. A second judge confirmed every verdict. The with-skill column counts the same model's first attempt on the same 21.

| Model | Without the skill (of 21) | With the skill (of 21) |
|---|---|---|
| Haiku | 1 (S7) | 17 |
| Sonnet | 1 (S7) | 21 |

- **What fails without the skill:** the document's structure. A quick guide that tours every command, a handover note with none of the four SBAR labels, a design doc with its own section names, slides of bullet lists under topic titles, a landing page with its install command at the top and again at the end, meeting notes that retell who said what, a CONTRIBUTING.md with no way to report a bug or send a change.
- **What the lint finds without the skill:** 13 of the 42 outputs have a hit, such as an unfilled `[Your name]` or a bold label above a heading. Sonnet's S48 passes every rubric line and fails on its lint hit.

## Length of the document

Across those 21 pairs, the document with the skill is shorter by 45% on Sonnet and by 43% on Haiku, as the average for each model. Two are not shorter: Sonnet's design doc (S24) has 204 words with the skill and 164 without, and Haiku's social post (S5) has 107 with and 104 without.

Words in each example, from [example outputs](examples.md):

| Example | Model | Without the skill | With the skill | Fewer |
|---|---|---|---|---|
| Email chasing an unpaid invoice | Sonnet | 170 | 72 | 58% |
| Handover note | Sonnet | 161 | 127 | 21% |
| CONTRIBUTING.md | Sonnet | 401 | 90 | 78% |
| Meeting notes from a transcript | Sonnet | 251 | 116 | 54% |

## Token cost

### With and without the skill

Output tokens of one writer, as the average for one document, on the 19 of the 21 pairs whose writer logs could be matched (all but S24 and S32). Writing with the skill costs more output tokens, not fewer.

| | Without the skill | With the skill |
|---|---|---|
| Output tokens, Haiku | 2,348 | 4,249 |
| Output tokens, Sonnet | 2,626 | 4,170 |

- **Why it costs more:** Claude reads `SKILL.md`, one method file and `slop.md`, checks the draft and runs the lint. Output tokens include the model's reasoning and tool calls.
- **Where the saving is:** in reading. Each later read of the document, by a person or by a model that loads it, is about half the words.

### The run

Tokens of every kind that the subagents of a section processed, cache reads included, as the workflow reported them. A section's figure covers its writers, judges and audit judges, and every round that was run again after a fix.

| Section | Subagents | Tokens |
|---|---|---|
| `methods/bluf.md` | 55 writers, 55 judges, 8 audit judges | 5.49 million |
| `methods/pyramid.md` | 48 writers, 48 judges, 10 audit judges | 5.04 million |
| `methods/news.md` | 16 writers, 16 judges, 4 audit judges | 1.64 million |
| `methods/aida.md` | 20 writers, 20 judges, 3 audit judges | 2.04 million |
| `methods/diataxis.md` | 44 writers, 44 judges, 8 audit judges | 4.69 million |
| `methods/engineering.md` | 99 writers, 100 judges, 16 audit judges | 9.97 million |
| `methods/project-files.md` | 16 writers, 16 judges, 3 audit judges | 1.77 million |
| `methods/standards.md` | 108 writers, 109 judges, 21 audit judges | 10.05 million |
| `SKILL.md` | 50 writers, 50 judges, 6 audit judges | 4.51 million |
| `editing.md` | 20 writers, 20 judges, 4 audit judges | 1.96 million |
| Total | 476 writers, 478 judges, 83 audit judges | 47.2 million |

- **Without the skill:** 100,856 output tokens for the 42 headless writers, and 3.03 million for their 42 judges and 38 audit judges.
- **Triggering:** 2.55 million for the 20 headless runs, of which 29,671 were output.
- **Not measured:** the session that ran the test.

## Triggering (S23)

Run with the headless CLI outside this repo, with the plugin read from this repo's folder, holding the skill of `f434b1f`. One run per prompt on Sonnet and Haiku, each in its own scratch git project. `Y` means the run called `stephen:writing`.

| Prompt | Should load | Haiku | Sonnet |
|---|---|---|---|
| Commit message | yes | Y | Y |
| Implementation plan | yes, or another installed skill for plans | plans | plans |
| Make this README shorter | yes | no | Y |
| Email the supplier | yes | no | Y |
| Runbook | yes | no | Y |
| Complaint to the supplier | yes | no | Y |
| Landing page | yes | no | `ui-polish` |
| Fix the failing test | no | no | no |
| Explain this regex | no | no | no |
| Rename this variable | no | no | no |

- No run loaded the skill for a prompt that should not load it.
- Sonnet loaded it for five of the six prompts that have no other skill. For the landing page it loaded `ui-polish`, a skill on the test machine for interface code that the machine's own `CLAUDE.md` names for landing pages, and asked what tick is before writing.
- Haiku loaded it for the commit message only. In the run before, it loaded it for four of the six, so one run does not settle a prompt for Haiku.
- The plan prompt loaded `superpowers:writing-plans` on both models, which the scenario accepts.

## Limits

- The skill is tested on Sonnet and Haiku only. Opus wrote nothing. Haiku's figure is one output for each scenario.
- A section that failed was fixed and started again from round 1. `SKILL.md` gained one line after sections 1 to 8 were approved (`f434b1f`, a step and its result share one line at ultra-concise); as the rules say, only the `SKILL.md` section was run again.
- The sections were run one at a time. Every output was linted with `lint.py` as its section's commit holds it.
- The audit covers every failed output and about 15% of the passed ones. On Sonnet the second judge disagreed twice (S24, S33), and a third judge sided with the first both times. On Haiku it disagreed on S11 and S36 of rounds that were later run again.
- The without-skill run is one output per model on 21 scenarios. The other 53 scenarios have no baseline.
- The token comparison sets a subagent writer with the skill against a headless session without it. The two start from different contexts, so the ratio is the figure to read, not the totals.
- Haiku follows the templates less reliably than Sonnet. Its 9 misses are spread over seven sections.
- Judges are models, and a borderline rubric line can be scored either way. No scores come from judges on another model than Opus.
- Triggering was run on a machine with other skills installed and its own `CLAUDE.md`. Another set of installed skills can change which skill loads.
- The outputs and verdicts of the run are not in the repo. The totals here and the rows in [log.md](log.md) are what is kept.
