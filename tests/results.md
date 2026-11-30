# Test results

<sub>Last run: 30 Nov 2026, at commits `d1c94f8` to `184f42c`.</sub>

With the skill, all 74 scenarios pass three attempts of three on Sonnet, so all ten sections are approved. The last run wrote every section again, one at a time, after each template was compared with its source a second time: Sonnet wrote each scenario three times and Haiku once, with Opus as judge. Opus did not write: it costs more, and Sonnet is the model the skill is approved on. Four fixes were made on the way, and each section ran at the commit that holds its fix, so sections 1 to 4 ran at `d1c94f8`, `methods/diataxis.md` and `methods/engineering.md` at `d13bf7b`, `methods/project-files.md` at `8cd5bd3` and `cb94307`, and the last three at `184f42c`. No file of an approved section changed after its run. Without the skill, 14 scenarios were run for comparison. [Run the full test](plan.md) says how a run works, [log.md](log.md) has a row for each round, the scenarios and rubrics are in [scenarios.md](scenarios.md), and six pairs of outputs are in [examples.md](examples.md).

## How the run works

- One fresh subagent writes each attempt. It reads the prompt from a file and never sees the rubric or another attempt.
- With the skill, the subagent follows `skills/writing/SKILL.md`. Without it, the subagent is told to use no writing skill.
- `~/.claude/stephen.local.md` is treated as absent, except in S22 and S30, which name their own rules file.
- A fresh judge on Opus scores each output against every rubric line and quotes the line that decides it. `tests/check.py` searches the output for each quote, and a verdict whose quote is missing is void.
- `lint.py` runs on every output. An attempt passes when every rubric line holds and the lint reports nothing.
- A second Opus judge audits every failed output and a random share of the passed ones.

## Scenarios passed, with the skill

Sonnet is the standard: a scenario counts when all three of its attempts pass. Haiku writes each scenario once, for information. Each figure is its latest attempt on the file as this commit holds it.

| Section | Scenarios | Sonnet, 3 of 3 | Haiku, one attempt |
|---|---|---|---|
| `methods/bluf.md` | 11 | 11 | 11 |
| `methods/pyramid.md` | 6 | 6 | 6 |
| `methods/news.md` | 4 | 4 | 4 |
| `methods/aida.md` | 5 | 5 | 5 |
| `methods/diataxis.md` | 11 | 11 | 8 |
| `methods/engineering.md` | 11 | 11 | 10 |
| `methods/project-files.md` | 4 | 4 | 3 |
| `methods/standards.md` | 7 | 7 | 6 |
| `SKILL.md` | 10 | 10 | 8 |
| `editing.md` | 5 | 5 | 5 |
| Total | 74 | 74 | 66 |

The 8 outputs that failed on Haiku are in [failed-cases.md](failed-cases.md), with the 4 Sonnet attempts that failed during the last run and what closed each.

On Sonnet, 247 attempts were written in the last run and 244 passed at the first judging. Two of the failures were slips of the skill (S46, S26) and one was a fault of a rubric line (S41). A second judge failed one more attempt that the first had passed (S27), which was a fault of its rubric line too. Each was fixed, and its section was written again from round 1, or for S27 by three fresh writers, until three of three passed.

## Which model to use

- **Sonnet** is the model to write with. Every scenario passes three attempts of three on it.
- **Opus** is not tested. The skill is made for Sonnet, Haiku and cheaper models, so Opus writes no test output and these results hold no Opus figure. It is used here as the judge only.
- **Haiku** passes 66 of 74 on one attempt each. It gets the structure right and misses one fine rule of a template in about one document in nine. Read its output against the template before you send it.

## Scenarios passed, without the skill

One output on Haiku and one on Sonnet for 20 scenarios: S1, S4, S5, S6, S7, S8, S14, S19, S27, S32, S39, S41, S45, S47, S48, S57, S78, S90, S94 and S97. The with-skill column counts the same model's first attempt on the same 20, from the last run.

| Model | Without the skill (of 20) | With the skill (of 20) |
|---|---|---|
| Haiku | 2 (S8, S48) | 18 |
| Sonnet | 4 (S4, S7, S32, S48) | 20 |

- **Written in the last run:** S7, S14, S27, S41, S47, S78 and S97, by a headless session outside this repo with the Skill tool turned off, so the writer saw neither the skill nor this repo's `CLAUDE.md`. The other 13 are from an earlier run, inside the repo.
- **What fails without the skill:** the document's structure. An ADR with Status first and no "We will", a handover note with none of the four SBAR labels, slides of bullet lists, a landing page with its call to action at the top and again at the end, a social post with facts the prompt does not give.

## Length of the document

Across those 28 pairs of outputs, the document with the skill is shorter by 50% on Haiku and by 54% on Sonnet, as the average for each model.

Words in each example, from [example outputs](examples.md):

| Example | Model | Without the skill | With the skill | Fewer |
|---|---|---|---|---|
| Email chasing an unpaid invoice | Sonnet | 142 | 72 | 49% |
| Team chat message | Sonnet | 53 | 41 | 23% |
| CONTRIBUTING.md | Sonnet | 311 | 117 | 62% |
| Meeting notes from a transcript | Sonnet | 236 | 111 | 53% |

## Token cost

### With and without the skill

Measured on the same 28 pairs, in an earlier run, from each writer's own run log, as the average for one document. Writing with the skill costs more than twice the output tokens, not fewer.

| | Without the skill | With the skill |
|---|---|---|
| Output tokens, Haiku | 1,793 | 4,512 |
| Output tokens, Sonnet | 1,670 | 3,489 |

- **Why it costs more:** Claude reads `SKILL.md`, one method file and `slop.md`, checks the draft and runs the lint, and each extra call reads the session's context again. Most of the input is that context, served from the cache. Output tokens include the model's reasoning and tool calls.
- **Where the saving is:** in reading. Each later read of the document, by a person or by a model that loads it, is about half the words.

### The last run

Tokens of every kind that the subagents of a section processed, cache reads included, as the workflow reported them. A section's figure covers its writers, judges and audit judges, and any round that was run twice.

| Section | Subagents | Tokens |
|---|---|---|
| `methods/bluf.md` | 44 writers, 51 judges, 7 audit judges | 4.68 million |
| `methods/pyramid.md` | 24 writers, 24 judges, 4 audit judges | 2.47 million |
| `methods/news.md` | 16 writers, 16 judges, 3 audit judges | 1.60 million |
| `methods/aida.md` | 20 writers, 20 judges, 3 audit judges | 2.06 million |
| `methods/diataxis.md` | 55 writers, 55 judges, 8 audit judges | 6.11 million |
| `methods/engineering.md` | 44 writers, 44 judges, 8 audit judges | 4.45 million |
| `methods/project-files.md` | 23 writers, 23 judges, 6 audit judges | 2.62 million |
| `methods/standards.md` | 35 writers, 35 judges, 5 audit judges | 3.52 million |
| `SKILL.md` | 40 writers, 40 judges, 8 audit judges | 4.18 million |
| `editing.md` | 20 writers, 20 judges, 3 audit judges | 2.10 million |
| Total | 321 writers, 328 judges, 55 audit judges | 33.8 million |

- **For one scenario:** about 100,000 tokens for a writer and its judge together.
- **Triggering:** 63,000 output tokens for the 20 headless runs.
- **Not measured:** a split by writer and judge, and the session that ran the test.

## Triggering (S23)

Run with the headless CLI outside this repo, with the plugin installed at the tested commit. One run per prompt on Sonnet and Haiku, each in its own scratch git project. `Y` means the run called `stephen:writing`.

| Prompt | Should load | Haiku | Sonnet |
|---|---|---|---|
| Commit message | yes | Y | Y |
| Implementation plan | yes, or another installed skill for plans | plans | plans |
| Make this README shorter | yes | no | Y |
| Email the supplier | yes | Y | Y |
| Runbook | yes | Y | Y |
| Complaint to the supplier | yes | no | Y |
| Landing page | yes | Y | Y |
| Fix the failing test | no | no | no |
| Explain this regex | no | no | no |
| Rename this variable | no | no | no |

- No run loaded the skill for a prompt that should not load it.
- Sonnet loaded it for all six prompts that have no other skill.
- Haiku missed two prompts in one run each. In an earlier run it loaded the skill for each of those prompts in three runs of four, so one run does not settle a prompt for Haiku.
- The plan prompt loaded `superpowers:writing-plans` on both models, which the scenario accepts.
- For the landing page, both models loaded `stephen:writing` and `ui-polish`, a skill on the test machine for interface code.

## Limits

- The skill is tested on Sonnet and Haiku only. Opus wrote nothing, and the Opus figures of earlier runs were taken out. Haiku's figure is one output for each scenario. The 28 pairs behind the length and the first token table are from before the templates changed; their input tokens and model calls were averaged with Opus and are not given.
- A section that failed in round 1 was fixed and started again from round 1. S27 alone was written again by three fresh writers after its rubric line was made clearer, and its section was not started again.
- A local rules file that another session wrote during the run was present while `methods/diataxis.md` ran. It holds one rule for website copy, and the writers that read it said it did not apply.
- The sections were run one at a time. Every output was linted with `lint.py` as this commit holds it.
- The audit covers every failed output and about 15% of the passed ones. It disagreed with the first judge twice: on S27 (Sonnet), which led to the clearer rubric line, and on S17 (Haiku), which stays counted as a failure.
- The 28 without-skill outputs of the earlier run called no skill and read no file under `skills/`. Each writer was still given this repo's `CLAUDE.md`, which names AI tells. None of them has a lint hit, so the lint does not separate the two sides here; the rubric lines do. The two S27 outputs of the last run were written outside the repo.
- The without-skill run is one output per model on 20 scenarios. A second judge confirmed all 14 verdicts on the 7 scenarios written in the last run; the other 13 have no audit. The other 54 scenarios have no baseline.
- Token cost compares one writer's log with another's on 28 pairs. A subagent's context is not a user's session, so the ratio is the figure to read, not the totals.
- Haiku follows the templates less reliably than Sonnet, most of all for edits to an existing document and for a reply that must name what it did.
- Judges are models, and a borderline rubric line can be scored either way. No scores come from judges on another model than Opus.
- Triggering was run on a machine with other skills installed. Another set of installed skills can change which skill loads.
- The outputs and verdicts of the run are not in the repo. The totals here and the rows in [log.md](log.md) are what is kept.
