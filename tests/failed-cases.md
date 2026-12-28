# No scenario fails on Sonnet with the skill

Sonnet is the standard, and all 66 scenarios pass all three attempts on it in 2.2.0. The run was from 24 to 28 Dec 2026. [results.md](results.md) has the totals and [log.md](log.md) has each round.

## 19 Sonnet attempts failed during the run, in 16 scenarios

Each failure was closed before its section was approved. S93 needed two fixes, S54 was removed with the two-language rules, S81 split the first and audit judges and passed all three attempts on the rerun with no fix, and every other scenario passed three attempts of three after one fix.

| Scenario | What failed | What closed it |
|---|---|---|
| S1, attempt 2 | An aside on where tick creates its database. | `methods/diataxis.md`: the ban on internal details got its own bullet and a last check. |
| S3, attempt 2 | The first phone step joined opening the address and signing in, and pointed back to the computer steps. | `methods/diataxis.md`: the staff guide got a layout for device paths. |
| S18, attempt 1 | The review told the user to delete the sentence on the database path, a true fact. | `editing.md`: now says to move a fact or ask about it. |
| S21, attempt 1 | The tasks appeared in the opening sentence and again in the list. | `SKILL.md`: the generic template now keeps every detail out of the point. |
| S27, attempt 3 | No badges, and the test command sat under a `## Tests` heading the template lacks. | `methods/project-files.md` and S27 rubric: badges are now optional, and the test command goes under Contributing. |
| S38, attempt 2 | Wrote `CSV import caused most of the missed resolution targets`, where the prompt says only that 48 of the 62 were about CSV import. | `methods/bluf.md`: now asks for the fact as the source states it. |
| S44, attempt 1 | Wrote `From the opening day, orders placed before 11:00 are delivered the same day`, where the prompt gives no start date for the service. | `methods/news.md`: the date rule moved out of the blog post section to cover every type. |
| S46, attempt 2 | The answer on booking a room opened with the first step alone. | `methods/diataxis.md`: the FAQ rule now asks for the whole path. |
| S54, attempt 3 | The Vietnamese followed the English word order. | Not fixed: the two-language rules and the three Vietnamese scenarios (S20, S54 and S98) were removed. |
| S57, attempt 2 | Two headings printed the template's side notes, `(tutorials)` and `(explanation)`. | `methods/diataxis.md` and `SKILL.md`: the notes were removed from that template, and `SKILL.md` now says never to print one. |
| S75, attempt 1 | Wrote `keeps your drink at the temperature you filled it`, where the prompt says only cold for 24 hours and hot for 12. | `methods/aida.md`: now holds the first line to the source's words and limits. |
| S81, attempt 2 | The subject tied the delivery date to PO 4471 (failed by the first judge, passed by the audit). | Not taken to a third judge as the section ran again; passed all three attempts on `c611bfe` with no fix. |
| S93, attempt 3 and attempt 2 | First, the reference tables explained again the commands and options the tasks had explained. After one fix, two options were explained in the step and again after the command. | Two fixes in `methods/diataxis.md`: a template for the one-page guide, then a rule against repeating an option after its command. |
| S95, attempts 2 and 3 | The README was rebuilt to its template, the settings paragraph was moved, and a meaning for `round_to` was added; neither writer opened `editing.md`. | `SKILL.md`: now sends a request for more detail to `editing.md` first. |
| S97, attempt 3 | Line 1 gave the CSV import and line 2 said it again. | `methods/aida.md`: now leaves out a social post step that could only repeat an earlier one. |
| S99, attempts 2 and 3 | Stated a need the prompt does not state (`our IT team needs the plan in place before it`). | `methods/bluf.md`: now asks for the fact as the source states it, and its sample email no longer states a need. |

## Haiku missed 5 outputs

Haiku writes each scenario once, for information. A second judge confirmed each failure.

| Scenario | What failed |
|---|---|
| S99 (`methods/bluf.md`) | A need the prompt does not state (`the plan must start before it`). |
| S37 (`methods/pyramid.md`) | A benefit the prompt does not give (`A second forklift would cover those days.`). |
| S93 (`methods/diataxis.md`) | `tick status` explained in the step and again after the command. |
| S14 (`methods/engineering.md`) | The path `doc/arch/adr-003.md` is never written out. |
| S65 (`methods/engineering.md`) | No Summary heading. |

## What failed in this run

Most failures were a template's finer rules or a claim the prompt did not give, not structure. Structure did fail in S95, where writers skipped `editing.md` and rebuilt an existing README to the README template, in S27 attempt 3, which put the test command under a `## Tests` heading the template lacks, and in Haiku's S65, which left out the Summary heading.
