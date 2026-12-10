# Failed cases, with the skill

<sub>Last run: 30 Nov 2026.</sub>

No scenario fails on Sonnet, the standard: all 74 pass all three attempts. [results.md](results.md) has the totals and [log.md](log.md) has each round.

## Sonnet attempts that failed during the last run

Three of 247 attempts failed at the first judging, and a second judge failed one more. Each was closed before its section was approved.

| Scenario | What failed | Whose fault | What closed it |
|---|---|---|---|
| S46 FAQ, attempt 1 | Asked which fields a panel has, the answer opened with one field and named the other two in later sentences. | The skill | `methods/diataxis.md`: an answer that is a list names every item in its first sentence. The section ran again, 33 of 33. |
| S26 CLAUDE.md cleanup, attempt 1 | It kept `python3 -m unittest`, which runs no tests in the fixture. The writer checked paths and never ran the command. | The skill | `methods/project-files.md`: run the test command; one that errors or runs no tests has failed. The section ran again, 12 of 12. |
| S27 README, attempt 1 | A second judge counted the description as two sentences. It is one sentence with a second fact on the line below, as the template gives it, and the first judge had passed it. | The rubric | Line 1 now says a second fact on its own line passes. Three fresh attempts passed, and a second judge confirmed each. |
| S41 handover note, attempt 1 | The judge failed a Situation that names what is handed over and one date, for not giving "its state". | The rubric, which named no wording | Line 2 now says Situation names what is handed over and holds no action. The section ran again, 21 of 21. |

## Haiku

Haiku writes each scenario once, for information. These 8 outputs failed, and a second judge confirmed each, except S17, which it passed.

| Scenario | Model | What failed | The line that decides it |
|---|---|---|---|
| S3 quick guide | Haiku | One step holds two actions. | `1. Open rooms.example.com in your browser and sign in with your work email and password.` |
| S14 ADR | Haiku | It gives no path for the ADR file. | `Its path and file name need to be set by you.` |
| S17 SOP | Haiku | The header names the head of purchasing as the approver of the SOP; the request says that role approves invoices. | `Head of purchasing` |
| S19 dial override | Haiku | A thanks line is added for warmth. | `Thank you.` |
| S21 generic template | Haiku | The tasks are in the point and again in the list. | `We are hiring a part-time warehouse assistant for picking, packing and the daily stock count.` |
| S26 CLAUDE.md cleanup | Haiku | The test command is kept as written and runs no tests. | ``- Tests: `python3 -m unittest` `` |
| S46 FAQ | Haiku | The cancel answer opens with where to start and leaves the answer to the list. | `You cancel a booking from its blue slot.` |
| S58 how-to guide | Haiku | A sentence explaining the subtotals is kept, and the `bad month` message is not an `If …:` line. | `The subtotal for each client is the sum of that client's durations.` |

S3 and S14 have failed on every Haiku attempt so far. S11, S12, S27, S73, S77 and S93 failed in the run before this one and passed in this one, so one attempt does not settle a scenario for Haiku.

## What the cases show

- **A template's finer rules:** S3, S14, S19, S21, S46 and S58. The structure is right and one rule of the template is missed.
- **A command kept without running it:** S26. The skill says to run the test command, and Haiku kept it as written.
- **A role read into a slot:** S17. The two judges split on whether the approver of invoices is also the approver of the SOP.

## Removed types

A type that fails again after its rule is fixed is taken out of the skill, and the generic template covers it.

### Bug report (Mozilla bug writing guidelines)

At c2d1d73, attempt 3 put two actions in one step (`Count the entries in october.csv, then run tick week.`). The rule then said to split such a step. At 4bf6789, attempt 2 failed the same way (`Run tick week and count its entries.`): two of three judges failed it.

#### S33 Bug report

Prompt: "Write the bug report for tick: `tick export 2026-10 --out october.csv` leaves out entries that end after midnight. Seen on tick 0.4.0, macOS 15, Python 3.12. To reproduce: `tick start \"Late task\" --at 23:50` on 31 Oct, `tick stop --at 00:20`, then the export. The CSV has 41 entries; `tick week` shows 42. The entry started in October, so it belongs in October's export. It happens every time."

Rubric:
- The title names the fault and the command.
- Numbered steps to reproduce, one command or action each.
- Expected and actual results are separate, labelled parts. The version, the OS and the Python version are stated.
- No cause is guessed and no fix is proposed.
