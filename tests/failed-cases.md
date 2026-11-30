# Failed cases, with the skill

<sub>Last run: 30 Nov 2026.</sub>

No scenario fails on Sonnet, the standard: all 74 pass all three attempts. [results.md](results.md) has the totals and [log.md](log.md) has each round.

## Sonnet attempts that failed during the last run

Ten of 296 attempts failed at the first judging. Each was closed before its section was approved.

| Scenario | What failed | Whose fault | What closed it |
|---|---|---|---|
| S58 how-to guide, attempt 2 | The judge failed the one-line starting point, which two other judges passed in the same words. | The rubric | Line 4 now says the starting point passes. Three fresh attempts passed. |
| S26 CLAUDE.md cleanup, attempt 2 | It kept `python3 -m unittest`, which runs no tests in the fixture. | The run: the writer was barred from the fixture's other files | The read limit now covers all of `tests/fixtures`. Three fresh attempts passed. |
| S97 social post, attempt 3 | It said its one fact twice: `It adds CSV import.`, then `You can now import a CSV file into tick.` | The skill | `methods/aida.md`: each fact is said once. Three fresh attempts passed. |
| S32 review corrects a fact, attempt 1 | It renamed the page from `Book a room` to `How to book a room`. | The skill: the how-to title rule reached a page it was only asked to correct | `editing.md`: a correction leaves the title, headings and steps word for word. The section ran again. |
| S18 review, attempts 1 and 3 | The fixes were replacement README text and a rewritten Usage block. | The skill: the review rule did not say how far a fix goes | `editing.md`: a fix says in a sentence what to change and holds no replacement text. The section ran again. |
| S18 review, attempt 2 of the second run | The judge failed the writer for linting its own review. | The rubric, which meant the test run | The line now says the writer's lint does not count. Three fresh attempts passed. |
| S46 FAQ, attempt 1 | An answer opened with `The panel has three fields.` | The skill | `methods/diataxis.md`: the first sentence is the answer, never a count or a lead-in. The section ran again, 33 of 33. |
| S56 explanation, attempt 1 | It added a file path and a flag from the project's README. | The skill | `methods/diataxis.md`: when the request lists its facts, the page says only those. The section ran again, 33 of 33. |
| S75 product description, attempt 1 | `Buy it in our online shop`, a way to buy the prompt does not give. | The skill | `methods/aida.md`: how to buy only when the source says how. The section started again and passed 15 of 15. |

## Haiku

Haiku writes each scenario once, for information. These 9 outputs failed on its latest attempt, and a second judge confirmed each rubric failure. Opus did not write in this run.

| Scenario | Model | What failed | The line that decides it |
|---|---|---|---|
| S3 quick guide | Haiku | One step holds two actions. | `1. Open rooms.example.com on your phone and sign in with your work email and password.` |
| S11 memo | Haiku | The complication is in a later paragraph, not with the situation and the question. | `The question is whether Stockroom, our in-house system, should produce the report instead.` |
| S12 status report | Haiku | The status colour is on a later line, not the first. | `# Stockroom rollout, 26 Nov 2026` |
| S14 ADR | Haiku | It gives no path for the ADR file. | `# ADR 3: HTTP checks use stdlib urllib, not requests` |
| S19 dial override | Haiku | No kind wording in the ask or the sign-off, and a due date worked out from the issue date. | `- Payment due: 15 Oct 2026 (30 days)` |
| S27 README | Haiku | Two sentences of description under the title, where the template asks for one. | `It reads its settings from environment variables.` |
| S73 project brief | Haiku | The lint reports the title as Title Case; two product names stand together and the heading is not marked `lint-ok`. | `# Project brief: Move the daily stock report from Excel to Stockroom` |
| S93 long document | Haiku | `--yes`, `--group client` and `--client` are each explained twice. | `--yes` skips the question. |
| S77 case study | Haiku | The before figures are in the second paragraph, not the first. | `In its first month, the report had 2 errors.` |

S3 and S14 failed on every Haiku attempt today. S21, S57, S58 and S98 failed on an earlier attempt and passed on the latest, so one attempt does not settle a scenario for Haiku.

## What the cases show

- **A template's finer rules:** S3, S11, S12, S14, S19, S27, S77 and S93. The structure is right and one rule of the template is missed.
- **The lint's way out:** S73. The skill says to mark a heading that holds official names, and Haiku left the lint hit standing.
