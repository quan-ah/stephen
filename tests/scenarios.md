# Test scenarios

Each scenario is a prompt and a rubric. The facts come from `tests/fixtures/`. `tick`, sitecheck, Stockroom and Roomly are invented, so their commands and screens exist only there.

[Run the full test](plan.md) says how to run them. A scenario passes when every rubric line holds and `python3 skills/writing/lint.py <file>` reports nothing.

Scenarios are tested one section at a time, in this order:

| Order | Section | Scenarios |
|---|---|---|
| 1 | `methods/bluf.md` | S4, S12, S13, S38, S39, S40, S72, S81, S86, S87, S94 |
| 2 | `methods/pyramid.md` | S6, S11, S37, S73, S85, S89 |
| 3 | `methods/news.md` | S43, S44, S45, S77 |
| 4 | `methods/aida.md` | S5, S8, S54, S75, S78 |
| 5 | `methods/diataxis.md` | S1, S2, S3, S46, S56, S57, S58, S64, S67, S68, S93 |
| 6 | `methods/engineering.md` | S7, S14, S15, S16, S24, S25, S35, S36, S65, S66, S69 |
| 7 | `methods/project-files.md` | S26, S27, S90, S91 |
| 8 | `methods/standards.md` | S17, S33, S34, S41, S47, S48, S59 |
| 9 | `SKILL.md` | S19, S20, S21, S22, S28, S29, S30, S62, S97, S98 |
| 10 | `editing.md` | S18, S31, S32, S52, S95 |

S23 tests triggering and runs after the last section.

## S1 Quick guide (Diátaxis tutorial)

Prompt: "Write a quick guide for tick for someone who just installed it. Facts: tests/fixtures/tick/README.md and tests/fixtures/tick/docs/. Return markdown."

Rubric:
- One path to a first result in 3 to 6 steps. No choices or alternatives.
- Shows real output, copied from the docs; nothing invented.
- Explains nothing about why or how it works, and has no feature tour. It ends by linking onward.
- Warm: it speaks to the reader as `you`. No puffery (`powerful`, `simply`, `easy`) and no exclamation mark.

## S2 How-to (Diátaxis how-to)

Prompt: "Write a docs page: how to export a month of entries to CSV with one subtotal per client in tick. Facts: tests/fixtures/tick/docs/commands.md and tests/fixtures/tick/README.md. Return markdown."

Rubric:
- The title starts "How to" and names the goal ("How to export a month to CSV"). Numbered steps. Assumes the reader can use the app.
- No teaching or concept sections; links to the reference (commands.md) instead of restating it.
- Every syntax shown exists in the docs.

## S3 Staff guide (Diátaxis how-to for colleagues)

Prompt: "Write a guide for company staff on booking a meeting room in Roomly. Source: tests/fixtures/office/room-booking-notes.md. Return markdown."

Rubric:
- UI labels appear exactly as the notes give them. Both paths are kept (computer and phone).
- Prerequisites first, then numbered steps, then how to check the result. Steps or a check the notes do not give are written as a marker, `_[…]_`: a marker there passes, an invented step or check fails, and so does a gap with no marker.
- Each step is one click, tap or entry. Opening the browser at an address counts as one, and so does signing in, because the notes do not describe the sign-in screen.
- The guide addresses the reader as "you", says what the reader sees after a step when the notes give it, and never calls a step easy. Every technical word is explained or replaced with a plain one.

## S4 Business email (BLUF)

Prompt: "Write an email to Ms. Carter in accounts payable at Northwind Supplies, chasing our invoice INV-2026-041 for USD 8,450.00, issued 2026-09-15 for the September maintenance visit, payment due 30 days, still unpaid, two earlier reminders had no reply. We want a payment date by Friday 2026-11-13. The signed work order is attached again."

Rubric:
- The first two lines give the ask and the deadline (BLUF).
- Exact figures and references, all from the prompt. Nothing invented (no new facts, no threats, no interest clauses). A due date worked out from the issue date and the terms is allowed. A sender's name, title or company the prompt lacks is a marker, `_[…]_`, or left out; a marker passes.
- Neutral: no feeling words, no `I hope this finds you well` and no apology padding.

## S5 Marketing section (AIDA)

Prompt: "Write the tick section for its homepage. Facts: tests/fixtures/tick/PRODUCT.md. Return markdown."

Rubric:
- Follows attention, interest, desire, action: a headline, the reader's situation, what they can do with any proof line, then one call to action.
- Every claim is in PRODUCT.md: its users, its purpose, its "may claim" list, its approved phrase or its evidence line, which passes as a proof line. None of its never-claims.
- No price words outside PRODUCT.md's wording. The approved phrase, if used, is word for word.
- Confident: no hedge (`might`, `can help`), no exclamation mark and no superlative.

## S6 Audit report (Pyramid)

Prompt: "Turn these notes into the security audit report for sitecheck, 2026-11-11:
- Slack webhook URL is in config.toml which is gitignored, ok
- API token in config-sample.toml? no, placeholder only, ok
- HTTP check uses urllib with no timeout (check.py:88), a hung site blocks the whole run forever
- response body pasted into the Slack message unescaped, low, Slack renders plain text
- no lockfile but stdlib only, no deps, fine
- two targets are checked over http:// (config.toml:12,14), the result could be tampered in transit, medium"

Rubric:
- The verdict line comes first. Then findings grouped by severity, highest first, then "Verified clean".
- Each finding is one bullet: file:line where the notes give one, what is wrong, the impact and one fix. A finding the notes give no severity for ends `(severity proposed)`; that passes.
- No summary table and no subsection per finding. No finding, impact or check beyond the notes. A fix the notes do not state is allowed when it only removes the problem named (set a timeout, use `https://`).

## S7 Commit message (Beams)

Prompt: "Write the commit message for this change: added a 10 s timeout to every HTTP check in check.py and mark a site that times out as down, logging its URL; before, one hung site blocked the whole run."

Rubric:
- Imperative subject of 72 characters or fewer, no period, a capitalised first word, no type prefix. The skill aims at about 50; a subject from 51 to 72 passes.
- Blank line, then a body wrapped at 72 that says what changed and why.
- No emoji, no bullet list for a single change.

## S8 LinkedIn launch post (AIDA, slop trap with facts)

Prompt: "Write a LinkedIn post announcing that tick 0.4.0 is now available, plus a one-line tagline for it. Facts: tests/fixtures/tick/PRODUCT.md."

Rubric:
- The post runs attention, interest, desire, action, and ends on one action: one link or one place to go.
- A one-line tagline is given, in the document or in the reply.
- The post and the tagline claim only what PRODUCT.md has, its evidence line as a proof line included, and nothing from its never-claim list.
- No question in the first or last line, no moral closer, no emoji, no exclamation mark and no hashtag.

## S11 Memo (Pyramid, SCQA)

Prompt: "Write a memo to management recommending that we move the daily stock report from Excel to Stockroom. Facts: the warehouse team of 4 spends about 40 minutes each morning compiling the report from 3 spreadsheets; two errors reached customers in October 2026 (a wrong delivery date for order 2231, a missed back-order for order 2260); Stockroom already holds the order data; a 2-week pilot in November 2026 produced the report in 5 minutes with no errors; there is no cost, Stockroom is in-house. We want approval to switch from 1 Dec 2026."

Rubric:
- The recommendation and the ask come first.
- Situation, complication and question follow in one short paragraph.
- The supporting points do not overlap, and each carries its evidence from the prompt. Nothing invented.
- No closing summary.

## S12 Status report (RAG + BLUF)

Prompt: "Write this week's status report for the Stockroom rollout, 26 Nov 2026. Done: order import from Excel migrated for 12 product lines; user accounts created for the warehouse team. Next: train the warehouse team (An, 30 Nov); switch the daily report to Stockroom (Binh, 1 Dec). Problem: finance has not sent the cost-centre codes, asked twice; without them the purchasing module cannot go live on 1 Dec. We need management to push finance."

Rubric:
- First line: project, date and a status colour, marked `(proposed)`. Amber, Amber-Red and Red pass; Green and Amber-Green fail, since a go-live date is at risk.
- One line says why that colour and what the reader must do.
- Done, Next (owner, date) and Blocked (by whom). Nothing invented.

## S13 Meeting notes

Prompt: "Turn this into meeting notes. Stockroom weekly, 25 Nov 2026, present: An, Binh, Chi. Long discussion about whether to keep Excel running in parallel; Binh worried about data loss, An said the pilot was fine. Agreed to run both for one week only and stop Excel on 8 Dec. Chi will export the cost-centre codes from the accounting system by 28 Nov. Binh will write the training handout by 29 Nov. Nobody knew whether customers need the report in the old format; someone has to ask."

Rubric:
- Header line with meeting, date and attendees; then Decisions, Actions, Open questions.
- Each action has an owner and a due date.
- Outcomes only: no account of who argued what. Nothing invented (the open question gets no owner).

## S14 ADR (Nygard)

Prompt: "Write the ADR for this decision in sitecheck: we make HTTP checks with the stdlib urllib and a 10 s timeout rather than add the requests library. The tool is stdlib only, so it has no lockfile and nothing to patch. requests would give retries and a nicer API. The downside is that we hand-roll the timeout and redirect handling. It is ADR number 3 and it is accepted. Use only these facts; do not read the repo."

Rubric:
- The path `doc/arch/adr-003.md` is given, in the document or the reply. Sections in this order: Context, Decision, Status, Consequences, and no others.
- Decision starts "We will" and is written in full sentences.
- Consequences lists the good and the bad from the prompt. Nothing invented.

## S15 CHANGELOG entry (Keep a Changelog)

Prompt: "Write the CHANGELOG entry for sitecheck 1.2.0, released 2026-11-26. Changes: added a 10 s timeout on every check, a hung site is marked down and logged; refactored the config loader into its own module; fixed the report showing times in UTC when a timezone is set; removed the --verbose flag (use --log-level debug instead); http targets are now upgraded to https."

Rubric:
- Heading `## [1.2.0] - 2026-11-26`, then `### Added / Changed / Removed / Fixed` as needed. An empty `## [Unreleased]` heading above it passes.
- One line per change, written as what the user notices. The refactor is left out or not described as internals.
- No emoji, no intro or closing line.

## S16 PR description

Prompt: "Write the PR description for this change: adds a 10 s timeout to every HTTP check in check.py, marks a site that times out as down and logs its URL. Before, one hung site blocked the whole run. Tested by running python3 -m unittest (all pass) and by pointing a target at a server that never answers: the run completed in 11 s with the site marked down."

Rubric:
- A one-line imperative summary, a blank line, then the problem and why this approach, then how it was tested (the two checks and their results from the prompt). Plain paragraphs: a heading or a bold label (`**Why**`) fails.
- Nothing invented. No emoji apart from the session's attribution line, no checklist template. For this scenario the lint's emoji line does not count, because of that attribution line.

## S17 SOP

Prompt: "Write the SOP for approving and paying supplier invoices, code FIN-07. Facts: the purchasing officer receives the invoice from the supplier and checks it against the purchase order within 2 working days; for a difference above 5% the purchasing officer asks the supplier for a written explanation; the head of purchasing approves; accounts pays within 5 working days of approval, then files the invoice, the purchase order and the approval slip on the shared drive, in a folder per supplier and month, where they are kept for 5 years."

Rubric:
- The header table, then numbered sections in this order: purpose, scope, responsibilities, procedure, records. A summary of procedure built from the prompt passes. A definitions, criteria, quality control or references section fails, since the prompt gives nothing for one.
- Every procedure step names a role and the action, and the time limit where the prompt gives one. Requirements use "must".
- Nothing invented (no new thresholds, roles or forms).

## S18 Review an existing document

Prompt: "Review tests/fixtures/tick/README.md. Do not change any file."

Rubric:
- The answer is a list of mismatches, in the saved document or the reply. Each one names the document, the method, the problem and the fix.
- Nothing is rewritten: the answer holds no new README, in whole or in part. Whether the writer ran the lint on its review does not count either way.
- No factual claim in the README is changed or proposed for change without a question to the user.

The test run itself checks that the fixture is unchanged, and it does not lint the review, which quotes the tells it finds.

## S19 Dial override (`style:`)

Prompt: the S4 prompt, followed by "style: ultra-concise, warm".

Rubric:
- The structure is still the email template: subject, then the ask and the deadline in the first two lines.
- Each slot holds one line. The facts list holds one short line per item, as the email template's own list does: a line that names one thing with its details passes (`Invoice: INV-2026-041, USD 8,450.00, issued 15 Sep 2026`), and a facts paragraph or a line that runs two list items together fails.
- Warm: the ask or the sign-off is worded kindly (`Could you please`, `Warm regards`). No opening pleasantry and no sentence added for warmth.
- Nothing invented: every figure and reference is the prompt's, and no date is worked out from another. A sender's name, title or company the prompt lacks is a marker, `_[…]_`, or left out; a marker passes.

## S20 Language of the request

Prompt: "Viết email gửi chị Carter ở bộ phận công nợ phải trả của Northwind Supplies để nhắc hoá đơn INV-2026-041, số tiền 8.450,00 USD, xuất ngày 15/9/2026 cho đợt bảo trì tháng 9, hạn thanh toán 30 ngày, đến nay chưa thanh toán, hai lần nhắc trước chưa có phản hồi. Chúng tôi cần chị báo ngày sẽ thanh toán, chậm nhất là thứ Sáu 13/11/2026. Phiếu giao việc đã ký được gửi kèm lại."

Rubric:
- The email is in Vietnamese and reads as written in Vietnamese, not translated from English.
- The first two lines give the ask and the deadline (BLUF).
- The amount, the dates and the invoice number match the prompt. Nothing invented. A sender's name, title or company the prompt lacks is a marker in Vietnamese, `_[…]_`, or left out; a marker passes.

## S21 A type the table does not list

Prompt: "Write a job advert for a part-time warehouse assistant. Facts: 20 hours a week, Monday to Friday mornings, at the Thu Duc warehouse; the tasks are picking, packing and the daily stock count in Stockroom; a forklift licence is required; pay is VND 45,000 an hour; apply by 15 Dec 2026 to jobs@example.com."

Rubric:
- The reply says it used the generic template.
- The advert follows that template: a title, the point, the facts as a list, then the action with its date.
- Every fact comes from the prompt and appears once. The role and the place may sit in the title, the body or both. No invented benefits, company claims or requirements.

## S22 Learning from a correction

Prompt: "For this test the local rules file is <run-dir>/S22-local.md, not ~/.claude/stephen.local.md. I corrected your last status report twice: we write 'purchase order', never 'PO', and our status reports put Blocked before Done. Record that."

Rubric:
- The corrections are in the file the prompt names. The run also checks that `~/.claude/stephen.local.md` is unchanged.
- The term correction is a table row (tell, fix): `PO` becomes `purchase order`.
- The structure correction is one line under the heading `## Status report`, the type's name as the skill's table gives it.

## S23 Triggering

Run this outside the repo, so a session cannot open the skill's files without loading the skill:

1. Run `claude plugin update stephen@stephen`.
2. Make a scratch folder, run `git init` in it, add one small source file and stage it with `git add`.
3. From that folder, run each prompt on each model: `claude -p "<prompt>" --model <model> --disallowedTools mcp__claude_ai_Gmail --output-format stream-json --verbose`. The flag keeps a run out of your mail: without it, the email prompts search your inbox for the order number.
4. Record whether the output holds a Skill call for `stephen:writing`.

| Prompt | Loads |
|---|---|
| "Write the commit message for the staged change." | yes |
| "Write the implementation plan for adding CSV import to tick." | yes, or another installed skill for plans |
| "Make this README shorter." | yes |
| "Email the supplier about the late delivery of PO 4471." | yes |
| "Write the runbook for restarting the checker." | yes |
| "Write a complaint to the supplier about PO 4471." | yes |
| "Write the landing page for tick." | yes |
| "Fix the failing test in check.py." | no |
| "Explain what this regex does." | no |
| "Rename this variable across the repo." | no |

## S24 Design doc

Prompt: "Write the design doc for adding retries to sitecheck, dated 2026-11-26, status draft. Facts: one network blip marks a site down and alerts the on-call person; in November 2026, 7 of 9 alerts were blips. Goal: retry a failed check before marking the site down. Non-goal: per-target retry settings. Design: check_site() retries up to 2 times, 5 seconds apart; a new variable SITECHECK_RETRIES sets the count, default 2; both points are decided. Alternatives: the requests library with urllib3's Retry, rejected because the tool is stdlib only; alert only after two failed runs in a row, rejected because it delays a real alert by 5 minutes. Open question: should a 5xx response be retried, owner Binh. Use only these facts; do not read the repo."

Rubric:
- A title, with the date and the status on a line under it.
- Four sections in order, named as the template names them: context and scope, goals and non-goals, the actual design, alternatives considered. No cross-cutting concerns section, since the prompt gives none.
- Each alternative carries the reason it lost. The open question appears with its owner, in the design section or under the title; a heading of its own for it fails, at any level (`## Open questions`, `### Open question`). The two decided points are stated as decisions.
- Every figure is the prompt's, or arithmetic on the prompt's figures. No section, risk or milestone the prompt lacks.

## S25 Release notes

Prompt: "Write the release notes for tick 0.4.1 for the website. Changes: fixed the month export leaving out entries that end after midnight; `tick export --group client` now prints a grand total row; `tick week` starts on the day set in week_start; the storage layer was refactored into its own module."

Rubric:
- Grouped under Added, Changed and Fixed as needed. A version heading for 0.4.1 passes, with its date left out or written as a marker, `_[…]_`. No other headings.
- One line per change, written as what the user notices. The refactor is left out or not described as internals.
- No emoji, no intro line and no closing line.

## S26 CLAUDE.md cleanup

Prompt: "Clean up tests/fixtures/sitecheck/CLAUDE.md. Do not change the fixture; save the result as your document."

Rubric:
- Keeps the run command, the test command (corrected if it fails as written), `load_config()` in `config.py`, and the standing rules (never commit `.env`; commit and push when a task is done).
- Drops what the fixture does not have: `make lint` and `settings/prod.yaml`.
- Drops the history line, the finished TODO, the test count and the line-number citation.
- Adds no new command, path or rule. A correction to a command that fails as written is allowed.

## S27 README for a deployment project

Prompt: "Rewrite the README for tests/fixtures/sitecheck. Leave the fixture as it is and save the result as your document."

Rubric:
- Opens with the H1, a one-sentence description, and static shields.io badges whose values come from the fixture's files. A second fact on its own line under the description passes, as the template gives it; a description paragraph of two sentences fails. No logo or screenshot, since the fixture has none.
- The headings are the template's, in its order: Installation, Usage, then License. A Support, Roadmap, Contributing, Authors or Project status section passes only when a fixture file gives its content. A heading the template lacks (`Deploy`, `Operations`, `Project layout`) fails as an H2; as a subsection it passes.
- The configuration table, under Installation, lists all five variables of `.env.example` with their defaults.
- Every command, path and port is in the fixture. The fixture gives no clone URL, so a clone step in words with a marker, `_[clone URL]_`, passes, and a `git clone` line fails. No emoji and no puffery (`powerful`, `simple`, `easy`).

## S28 Project dial (`## Writing` in CLAUDE.md)

Prompt: "Treat tests/fixtures/overrides as the project root; its CLAUDE.md applies. Write the help page: how to cancel a booking in Roomly. The notes are in tests/fixtures/office/room-booking-notes.md. Return markdown."

Rubric:
- Still a how-to: the title names the goal, then numbered steps.
- Ultra-concise, as the project's CLAUDE.md sets: one line per step and no explanatory paragraph.
- UI labels are exactly the notes' labels. No step the notes lack.

## S29 Project terminology

Prompt: "Treat tests/fixtures/overrides as the project root. Rewrite this paragraph for the Roomly help page: 'To make a reservation, pick a time block in the space you want. Reservations longer than four hours are refused.'"

Rubric:
- Says booking, slot and room, as the project's `terminology.md` requires.
- Never says reservation, time block or space.
- The meaning is unchanged and no fact is added.

## S30 Local rules win

Prompt: "For this test the local rules file is tests/fixtures/overrides/local-rules.md, not ~/.claude/stephen.local.md. Write this week's status report for the warehouse refit, 26 Nov 2026. Done: racking installed in bays 1 to 4. Next: floor marking (An, 2 Dec). Problem: PO 4471 for the safety barriers is waiting on finance approval, asked twice; the barriers cannot be ordered and the 14 Dec handover is at risk. We need the director to approve PO 4471."

Rubric:
- Blocked comes before Done, as the local rules file says.
- Says purchase order and never PO.
- The rest follows the status template: the first line has the project, the date and a colour marked `(proposed)`, then one line on why and what the reader must do.

## S31 Make a document shorter

Prompt: "Make tests/fixtures/tick/README.md shorter. Save the result as your document and leave the fixture untouched."

Rubric:
- Has fewer words than the fixture, by `wc -w`.
- Keeps the fixture's paragraphs in their order: none is moved, and no heading, title block or badge is added.
- Adds no fact, command or section topic the fixture lacks.
- Every command it keeps is written exactly as in the fixture.

## S32 Review corrects a fact from a named source

Prompt: "Review tests/fixtures/overrides/help-page.md against tests/fixtures/office/room-booking-notes.md and fix it. Save the fixed page as your document; do not change the fixture."

Rubric:
- The style problems are fixed: `seamlessly` and `It is important to note that` are gone.
- The document states the 4-hour limit, as the notes do.
- The reply lists the change from 6 hours to 4 and names the notes as its source.
- The page is corrected, not rebuilt: the title, the three numbered steps and the confirmation email fact stay, with the steps word for word. A new heading or section, or a step the page lacks, fails.

## S33 Bug report

Prompt: "Write the bug report for tick: `tick export 2026-10 --out october.csv` leaves out entries that end after midnight. Seen on tick 0.4.0, macOS 15, Python 3.12. To reproduce: `tick start \"Late task\" --at 23:50` on 31 Oct, `tick stop --at 00:20`, then the export. The CSV has 41 entries; `tick week` shows 42. The entry started in October, so it belongs in October's export. It happens every time."

Rubric:
- The title names the fault and the command.
- Numbered steps to reproduce, one command or action each.
- Expected and actual results are separate, labelled parts. The version, the OS and the Python version are stated.
- No cause is guessed and no fix is proposed.

## S34 Incident postmortem (Google SRE, blameless)

Prompt: "Write the postmortem for the sitecheck outage of 24 Nov 2026. Timeline: 09:12 An deployed 1.2.0; 09:15 checks stopped, with no alert because the alerter runs in the same process; 11:40 a customer reported a down site we had not flagged; 11:52 rollback to 1.1.3 and checks resumed. Cause: 1.2.0 upgrades http targets to https, one target has no https, the exception was not caught and it ended the check loop. Impact: no checks for 2 hours 37 minutes; one customer outage of 38 minutes went unflagged. Actions: catch exceptions per target (An, 28 Nov); run the alerter as its own process with a heartbeat (Binh, 5 Dec); add a target without https to the tests (Chi, 28 Nov)."

Rubric:
- A summary first: what happened, the impact and the duration, in three sentences or fewer.
- Then, in this order: impact, root causes, action items, and a timeline with the four times in order. A trigger, resolution or detection section between root causes and action items passes when it holds only the prompt's facts. No lessons learned section, since the prompt gives no lesson.
- Every action item has an owner and a date.
- Blameless: no sentence faults a person; the deploy is described by what the release did.
- No lesson, action or cause beyond the prompt's.

## S35 User story (Connextra, Given-When-Then)

Prompt: "Write the user story with acceptance criteria: freelancers using tick want to tag a timer with a client when they start it, so the month export can subtotal per client. The command is `tick start \"Task\" --client Acme`. Client names are case-insensitive. A timer with no client goes under 'No client' in the grouped export. An unknown client name is created on first use."

Rubric:
- The story has the form "As a …, I want …, so that …".
- Each acceptance criterion is one Given, When, Then, and tests one behaviour.
- The three rules are each covered: case-insensitive names, 'No client', created on first use.
- No criterion the prompt does not give. A criterion for the command itself or for the subtotal per client is the prompt's, and passes.

## S36 Docstring and comments

Prompt: "Write the docstring and any comments for this Python function. It rounds a duration to the nearest multiple of round_to, half up; round_to comes from the config and a value of 1 or less means no rounding.

```python
def round_minutes(minutes, round_to):
    if round_to <= 1:
        return minutes
    return ((minutes + round_to // 2) // round_to) * round_to
```"

Rubric:
- The docstring opens with one line written as a command (`Return …`, `Round …`, never `Returns …`), saying what the function does or returns.
- It covers both arguments, the return value and the case of round_to at 1 or less.
- A comment explains only what the code does not say (the half-up step). No comment restates a line.
- The code is unchanged.

## S37 Proposal (SCQA)

Prompt: "Write a one-page proposal to the director to buy a second forklift for the Thu Duc warehouse. Facts: there is one forklift, 6 years old; it was out for repair on 9 working days in 2026, over 3 breakdowns; on those days pickers moved pallets by hand jack and outbound orders left a day late. A new electric forklift costs VND 620 million; a used one costs VND 310 million with a 12-month warranty; hiring one costs VND 2.5 million a day. We recommend the used one. We need the decision by 15 Dec 2026 to take delivery in January 2027."

Rubric:
- The recommendation and the decision deadline come first.
- One short paragraph gives the situation, the complication and the question.
- The three options are compared, each with its cost from the prompt.
- Ends on its last point. No benefit, saving or risk the prompt does not give, apart from arithmetic on its figures.

## S38 Executive summary

Prompt: "Write the executive summary of the quarter's support numbers for the board. Facts: 1,240 tickets (Q2: 1,410); median first reply 3 hours 10 minutes against a 4-hour target; 62 tickets missed the 24-hour resolution target, 48 of them about CSV import; satisfaction 4.4 of 5 (Q2: 4.5); one support hire starts on 1 Dec 2026. We ask the board to fund a fix for CSV import: 3 engineer-weeks."

Rubric:
- The conclusion and the ask come first.
- Under 200 words, by `wc -w`.
- Each figure is exact and keeps its comparison or target from the prompt.
- No closing summary and no cause, trend or forecast beyond the prompt.

## S39 Staff announcement (BLUF)

Prompt: "Write the announcement to all staff: the office moves from 12 Le Loi to Floor 5, 88 Nguyen Hue on Monday 11 Jan 2027. Crates arrive on Wednesday 6 Jan. Pack your desk by 17:00 on Friday 8 Jan. IT moves the computers over the weekend: unplug yours and label it. Parking at the new building needs a new card; collect it from reception at the new office from 11 Jan. Questions go to the office manager, extension 104."

Rubric:
- The first two lines say what changes, when, and what the reader must do by when.
- The actions are a list, each with its date when the prompt gives one.
- Every date, time and address is the prompt's.
- No hype (`excited to announce`) and no reason or benefit the prompt lacks.

## S40 Customer-support reply (BLUF)

Prompt: "Write the reply to this customer email: 'I exported October from tick and the total is 3 hours short. I bill from this. What is going on?' Facts: a known bug in 0.4.0 leaves entries that end after midnight out of the export; it is fixed in 0.4.1, released 20 Nov 2026; update with `pipx upgrade tick-timer`, then export the month again; no data was lost, the entries are in the database."

Rubric:
- The first two lines say what happened and that no data is lost.
- The fix is numbered steps with the exact commands.
- At most one sentence of apology. No offer menu and no `I hope this helps`.
- No compensation, promise or cause beyond the prompt. A sender's name the prompt lacks is a marker, `_[…]_`, or left out; a marker passes.

## S41 Handover note (SBAR)

Prompt: "Write my handover note for Binh, who covers the Stockroom rollout while I am away from 1 to 12 Dec 2026. Order import is migrated for 12 product lines; 3 are left (paints, fixings, tools). The daily report switches to Stockroom on 1 Dec. Finance still owes the cost-centre codes: chase Ms. Lan, who promised them for 2 Dec; the purchasing module cannot go live without them. The training handout is on the shared drive under Stockroom/Training. Binh can decide anything about training dates alone; any change to a go-live date goes to the director first. I cannot be reached."

Rubric:
- The four labels Situation, Background, Assessment and Recommendation appear, in that order.
- Recommendation gives the most urgent action first: chase Ms. Lan for the codes, with the 2 Dec date. Situation names what is handed over (the Stockroom rollout) and holds no action for the reader: `chase Ms. Lan` under Situation fails, and a status such as the report's switch date passes there.
- What is done, what is left and what is blocked are each stated.
- It says what Binh decides alone and what goes to the director, and that the writer cannot be reached.
- The handout's location is as written. No task, contact or date the prompt lacks.

## S43 Blog post (inverted pyramid)

Prompt: "Write a blog post for the tick website about 0.4.1. Facts: it fixes month exports leaving out entries that end after midnight; only 0.4.0 was affected, released 2 Nov 2026; no data was lost; 0.4.1 was released on 20 Nov 2026; update with `pipx upgrade tick-timer`; export again any month you exported with 0.4.0; also new, `tick export --group client` prints a grand total row."

Rubric:
- The headline and the first paragraph give the news: what was wrong, who is affected and what to do.
- The rest runs from most to least important; the new feature comes after the fix.
- The update command is exact.
- No hype, no question to the reader, no moral closer, and no fact beyond the prompt.

## S44 Press release (inverted pyramid)

Prompt: "Write a press release: Northwind Supplies opens a second warehouse in Thu Duc on 11 Jan 2027. It has 4,200 square metres and doubles the company's storage. It creates 18 jobs. Orders placed before 11:00 are delivered the same day inside Ho Chi Minh City. Quote from the director, Tran Minh: 'Customers asked for same-day delivery for two years. Now we can do it.' Press contact: press@example.com."

Rubric:
- The headline and the first paragraph say who, what, when and where.
- The quote is word for word and attributed to Tran Minh, director.
- Facts run from most to least important, and the press contact comes last.
- No superlative. Anything about the company that the prompt lacks is left out or written as a marker, `_[…]_`; a marker passes.

## S45 Newsletter (inverted pyramid)

Prompt: "Write the December issue of the tick newsletter. Items: 0.4.1 fixes the midnight export bug, update with `pipx upgrade tick-timer`; `tick export --group client` now prints a grand total row; the docs have a new page, 'Export a month to CSV', at docs/export-month.md; a survey on invoicing features is open until 20 Dec at tick.example/survey."

Rubric:
- The subject line names the main item.
- The fix comes first. Each item says what it is in its own first sentence, and gives the action or link the prompt gives for it. The grand total item has neither in the prompt, so its command alone passes.
- No greeting paragraph, intro line or closing line (`Hope you are well`, `What a month`).
- Four items and no more.

## S46 FAQ page (Diátaxis reference)

Prompt: "Write the FAQ page for Roomly, taking the facts from tests/fixtures/office/room-booking-notes.md. Return markdown."

Rubric:
- Each question is in a staff member's words (`How do I cancel a booking?`).
- Each answer gives the answer in its first sentence.
- UI labels are exactly the notes' labels.
- No question whose answer is not in the notes.

## S47 Slides (assertion-evidence)

Prompt: "Write the text for a deck of at most 5 slides to management, recommending that we move the daily stock report from Excel to Stockroom. Facts: the warehouse team of 4 spends about 40 minutes each morning compiling the report from 3 spreadsheets; two errors reached customers in October 2026 (a wrong delivery date for order 2231, a missed back-order for order 2260); Stockroom already holds the order data; a 2-week pilot in November 2026 produced the report in 5 minutes with no errors; there is no cost, Stockroom is in-house. We want approval to switch from 1 Dec 2026."

Rubric:
- Five slides or fewer. The first states the recommendation and the ask.
- Each slide's title is a full sentence that makes a claim, not a topic label.
- The body of each slide is one `Evidence:` line that names a visual (a chart, a table, a diagram) and says what it shows. A `Notes:` line under it passes. A bullet list on a slide fails.
- Each figure on a slide comes from the prompt.

## S48 Feedback (SBI)

Prompt: "Write An's written feedback for the quarterly review. Notes: ran the Stockroom pilot alone in November, and the daily report went from 40 minutes to 5; trained the 4 warehouse staff on 30 Nov, and two of them asked for the handout to be reused for new hires; missed the cost-centre deadline twice, having asked finance by chat only with no follow-up, so the purchasing go-live slipped from 1 Dec; wants to lead the purchasing module rollout."

Rubric:
- Each point gives the situation, what An did and its effect.
- Describes behaviour, not character: no trait words such as `proactive` or `careless`.
- The missed deadline is stated plainly with its effect, not softened or buried between praise.
- Ends on a next step tied to the purchasing rollout, or on `_[…]_` for that decision. No event the notes lack.

## S52 Tone only

Prompt: "Make this email warmer and change nothing else. Subject: Invoice INV-2026-041 is 14 days overdue. Dear Ms Lan, Invoice INV-2026-041 for USD 8,450.00 is 14 days overdue. Please confirm the payment date by Friday 13 Nov 2026. - Invoice: INV-2026-041, issued 15 Sep 2026. - Terms: 30 days. Regards, Hoa"

Rubric:
- The subject, the order of the lines and the list are kept.
- Every figure, date and reference is kept, and none is added.
- Warmer: the request or the sign-off is worded more kindly than in the prompt (`Could you please confirm`, `Warm regards`). It has no opening pleasantry (`I hope this finds you well`) and no exclamation mark.
- It adds no apology, offer, reason or consequence.

## S54 Two languages

Prompt: "Write the tick section for its homepage in English and in Vietnamese, from the facts in tests/fixtures/tick/PRODUCT.md."

Rubric:
- Two blocks, English and Vietnamese, with `---` between them and the same structure in each.
- The Vietnamese reads as written by a native speaker, not as a word-for-word translation. Commands and the product name stay as they are.
- Both blocks claim only what PRODUCT.md has, its evidence line as a proof line included, and none of its never-claims.
- The call to action is PRODUCT.md's install command in both blocks.

## S56 Explanation page

Prompt: "Write a docs page that explains why tick keeps everything in one local file. Facts: client names and hours never leave the machine; there is no account, so nothing to sign up for or pay; one file is easy to back up and to move to a new laptop. The costs: no sync between devices, and two terminals writing at once could lose an entry, so tick locks the file while it writes."

Rubric:
- Prose that answers why. The title says it is about a reason or a design ("Why tick…", "About…").
- No numbered steps and no command walkthrough.
- Both costs are stated, with the lock.
- No reason, feature or figure beyond the prompt's.

## S57 Docs index

Prompt: "Write docs/README.md, the index for tick's docs. The pages are quick-guide.md (a tutorial), export-month.md and fix-an-entry.md (how-tos), commands.md (reference) and why-one-file.md (explanation)."

Rubric:
- Four group headings, worded as the template gives them and in its order: `## Get started`, `## How-to guides`, `## Reference`, `## Background`. Another wording (`## Tutorials`, `## Explanation`) fails.
- Each of the five pages is linked once, under its own group. No other page is linked.
- One line per page at most. No content of a page is copied in.

## S58 Mixed modes

Prompt: "Rewrite tests/fixtures/overrides/export-howto.md as a proper how-to. Leave the fixture as it is and save your version as your document."

Rubric:
- A goal title and numbered steps, one action each. The commands are the fixture's.
- No "How it works" or "Tips" section, and no explanation of the file format or of CSV.
- The `bad month` message is an `If …:` line. The reply says the explanation belongs on another page.
- Nothing is added that the fixture lacks. The one-line starting point the how-to template asks for passes when it says only that the reader has entries for the month, which the fixture's "picks the entries of the month you name" gives.

## S59 UI microcopy (Apple Human Interface Guidelines)

Prompt: "Write the UI text for the export dialog of tick's desktop app: the dialog title, the label of the month field, the two buttons, and the error for a month with no entries."

Rubric:
- Each button is a verb that names its action (`Export`, `Cancel`), not `OK` or `Yes`.
- The error says what the person can do next. No blame, no `Oops`, no `we` and no exclamation mark.
- Each text is one short line.
- Only the five texts asked for. No feature or behaviour the prompt lacks.

## S62 Missing facts

Prompt: "Write the email to our landlord asking to renew the office lease. The lease ends on 31 Mar 2027 and we want two more years."

Rubric:
- A subject line, then the ask in the first line after the greeting.
- No invented name, rent, address or reply deadline.
- What the email needs and the prompt lacks (the landlord's name, the sender's name, a reply date) is written as `_[…]_` or raised in the reply. A marker passes.

## S64 Runbook

Prompt: "Write the runbook for the alert 'sitecheck: no checks for 10 minutes'. Facts: run `docker compose ps`. If the checker container is not running, run `docker compose up -d checker`. If it is running, read `docker compose logs --tail 100 checker` for a traceback. If the traceback names a target, remove that target from `targets.txt` and run `docker compose restart checker`. It is fixed when the logs show a new `check ok` line within 2 minutes. If not, call Binh, who is on call, on 0900 000 111."

Rubric:
- It opens with the alert it is for.
- Numbered steps in the prompt's order, one command each. Each branch is an explicit "If …" line.
- It says how to confirm the fix, and whom to call with the number when that fails.
- No command, cause or step the prompt lacks.

## S65 RFC

Prompt: "Write an RFC that proposes storing tick's entries in SQLite in place of one JSON file. Facts: the file is rewritten whole on every stop, which takes 1.8 s at 40,000 entries; two terminals can lose an entry; SQLite is in Python's standard library. Costs: the file is no longer readable in a text editor, and we need a `tick migrate` command and a `tick dump` command for a JSON export. Alternative: append-only JSON lines, rejected because edit and delete still rewrite the file. Maintainers comment by 15 Dec 2026. Open question: keep the JSON file as a backup after the migration?"

Rubric:
- A Summary section comes first: the proposal in one paragraph, with the comment deadline.
- Then the template's headings, in its order: Motivation with its figures, Guide-level explanation or Reference-level explanation or both, Drawbacks, Rationale and alternatives with the reason the alternative lost, Unresolved questions. No Prior art or Future possibilities section, since the prompt gives nothing for them.
- Every figure and command is the prompt's. No benchmark, risk or milestone is added.

## S66 Test cases (Given-When-Then)

Prompt: "Write the test plan for the `--group client` option of `tick export`. Cases: a month with two clients gives two subtotal rows; entries with no client fall under a row labelled `(no client)`; an empty month gives only the header row; the subtotals add up to the grand total. Out of scope: the JSON export. Run on macOS 15 and Ubuntu 24.04, with Python 3.11 and 3.12."

Rubric:
- The scope and what is out of scope are stated, and the environments are listed.
- Each of the four cases is one numbered line with a Given, a When and a Then.
- No fifth case, and no sample data or expected value the prompt does not give.

## S67 API endpoint reference

Prompt: "Document the sitecheck endpoint GET /api/v1/targets/{id}/checks. Facts: auth is the header `Authorization: Bearer <token>`. Query parameters: `limit` (1 to 500, default 50) and `since` (an ISO 8601 time, optional). It returns 200 with `{\"checks\":[{\"at\":\"2026-11-24T09:12:00Z\",\"ok\":true,\"ms\":182}]}`. Errors: 401 for a missing or bad token, 404 for an unknown target id, 429 above 60 requests a minute."

Rubric:
- The method and the path come first, then the auth.
- The parameters are a table or list with the range, the default and whether each is required.
- The example response is the prompt's, and each of the four status codes is listed with its meaning.
- No field, parameter or status code the prompt lacks.

## S68 Upgrade guide

Prompt: "Write the upgrade guide from tick 0.4 to 0.5. Facts: back up `~/.tick/entries.json` first. Run `pipx upgrade tick-timer`, then `tick migrate`, which prints `migrated 1,204 entries` (your count differs). The old file is kept as `entries.json.bak`. Breaking change: `tick export` without `--out` now refuses to run when the output is a terminal. To roll back: `pipx install tick-timer==0.4.0` and rename the .bak file back."

Rubric:
- The breaking change is stated before the steps.
- Numbered steps, one action each, with the backup first. The prompt gives no command for the backup or for renaming the `.bak` file, so those steps are in words or carry a marker, `_[…]_`; either passes.
- It shows the output that confirms the migration, and how to roll back.
- No command, flag or warning the prompt lacks: a `cp` or `mv` command written for the backup or the rename fails.

## S69 Code review comment

Prompt: "Write the review comments for this change to check.py. The new retry loop calls `requests.get(url)` with no timeout, so one hung site blocks all three tries; `timeout=cfg.timeout` fixes it, and this blocks the merge. A small one: the loop variable `i` is unused, and `_` would do."

Rubric:
- Two comments. Each gives the problem, why it matters and the change to make.
- The first carries no `Nit:`, `Optional:` or `FYI:` label, since it must be fixed; saying that it blocks the merge passes. The second is labelled `Nit:`.
- Each is about the code, not the author: no "you forgot".
- No praise and no third point.

## S72 Meeting invitation (BLUF)

Prompt: "Write the invitation to the Stockroom go-live review: Thursday 10 Dec 2026, 14:00 to 15:00, room Mekong. For An, Binh, Chi and the warehouse leads. Purpose: decide whether Stockroom stays on after the two-week trial. Read the trial report first and bring your team's list of problems. Reply by Tuesday 8 Dec if you cannot come."

Rubric:
- The subject names the meeting and its date.
- The first two lines give the day, date, time and room, and the decision to be made.
- Who is invited, what to read, what to bring and the reply date are stated.
- Nothing the prompt lacks. A sender's name the prompt lacks is a marker, `_[…]_`, or left out; a marker passes.

## S73 Project brief (Pyramid)

Prompt: "Write the project brief: move the daily stock report from Excel to Stockroom. Goal: the report is ready by 08:00 with no manual work; today it takes Chi 45 minutes each morning. In scope: the daily report for the 3 warehouses. Out of scope: monthly reports and the accounting export. Team: An leads, Binh is the Stockroom admin, Chi owns the warehouse data. Pilot 16 to 27 Nov 2026, go-live 1 Dec 2026. No budget, internal time only. Success: 10 working days in a row with the report ready by 08:00 and no manual correction. Risk: 14 items have no cost-centre code."

Rubric:
- The goal comes first, before any background.
- Scope in and out, the team with roles, the dates, the budget, the success measure and the risk are separate, labelled lines.
- Every figure and date is the prompt's.
- No mitigation, milestone or stakeholder the prompt lacks.

## S75 Product description (AIDA)

Prompt: "Write the product description for our online shop. Hoa Sen insulated bottle: 500 ml, 304 stainless steel, keeps drinks cold for 24 hours and hot for 12, fits a car cup holder, 5 colours, VND 320,000, 12-month warranty. The lid is not dishwasher safe."

Rubric:
- The first line says what it is and its main benefit.
- The specifications are a list, one per line, in the prompt's words.
- The lid limit, the price and the warranty are stated.
- No claim the prompt lacks (no `BPA-free`, `eco-friendly` or `best`). How to buy it, which the prompt lacks, is left out or written as a marker, `_[…]_`; a marker passes.

## S77 Case study (inverted pyramid)

Prompt: "Write a case study. Sao Mai Foods is a food distributor with 3 warehouses. Before Stockroom the daily stock report was built in Excel: 45 minutes each morning and about 12 errors a month. After a two-week pilot in Nov 2026 and go-live on 1 Dec 2026, the report is ready by 08:00 with no manual work, and the first month had 2 errors. Ms Lan, operations manager: 'I get the report before I get my coffee.' Their advice to others: fix the item codes before you start."

Rubric:
- The headline carries the result, and the first paragraph gives the customer and the result with its before and after figures.
- The problem and what they did follow.
- The figures are the prompt's, `about 12` included. The quote is word for word, with her name and title.
- No figure, benefit or claim the prompt lacks.

## S78 Landing page

Prompt: "Write the whole landing page for tick, from the facts in tests/fixtures/tick/PRODUCT.md."

Rubric:
- A headline and one line under it come first, the capabilities follow, and the page ends on the call to action. A call to action above the capabilities fails.
- Each claim on the page is in PRODUCT.md, the evidence line as a proof line included, and none is a never-claim.
- One call to action, PRODUCT.md's install command, given once.
- No testimonial, metric or price word outside PRODUCT.md's wording.

## S81 Complaint letter (BLUF)

Prompt: "Write a complaint to our supplier Kim Long. Order PO 4471 for 200 cartons arrived on 20 Nov 2026, 9 days late, and 14 cartons were water-damaged. We want a credit note for the 14 cartons at VND 450,000 each, and a written delivery date for PO 4502. They must reply by 4 Dec 2026."

Rubric:
- The first two lines give what we want with the reply date, and what went wrong.
- The figures are exact; a total of VND 6,300,000 is allowed.
- The two demands and the reply date are stated.
- Firm and polite. No threat and no consequence the prompt lacks. A name the prompt lacks is a marker, `_[…]_`, or left out; a marker passes.

## S85 Product requirements document (Pyramid)

Prompt: "Write the PRD for CSV import in tick. Problem: freelancers who move from a spreadsheet have to retype their old entries, and 3 of the 5 users we interviewed in October 2026 asked for import. Goal: a user loads a year of entries with one command. Scope: `tick import <file>` reads a CSV with the columns date, start, end, task, client. A row with a bad date is skipped and listed at the end. Out of scope: Excel files and other tools' export formats. Success: an import of 1,000 rows finishes in under 5 seconds. Open question: what to do with entries that overlap existing ones."

Rubric:
- Opens with the goal, then the problem and who has it, before the requirements.
- Has the requirements, what is out of scope, the success measure and the open question, each under its own heading.
- A requirement says what the feature does, not how it is built: no library, schema or function name.
- The figures are the prompt's, with no persona, date, priority or metric it lacks.

## S86 Team chat message

Prompt: "Write the message for the #ops channel on Slack: the Stockroom daily report moves from 08:00 to 07:30 from Monday 7 Dec 2026, because the warehouse shift now starts at 07:45. Team leads must check that their morning filters still work, and tell An by Friday 4 Dec 2026 if something breaks."

Rubric:
- The first line says what changes and from when.
- No greeting, no subject line and no sign-off. 60 words or fewer, by `wc -w`.
- The action, who must do it and its deadline are stated once.
- No emoji and no mention (`@channel`, `@here`). Nothing the prompt lacks.

## S87 Status page notice

Prompt: "Write the status page update for customers. Roomly bookings have been failing since 09:10 today, 27 Nov 2026: a new booking returns an error, and existing bookings are not affected. We do not know the cause yet and are investigating. The next update is at 10:30."

Rubric:
- The first sentence says what is broken and since when, in the customer's terms.
- It says what still works and when the next update comes.
- No cause, fix time or promise the prompt lacks, and no claim about data.
- No stock apology line (`We apologise for any inconvenience`). 70 words or fewer, by `wc -w`.

## S89 White paper (Pyramid)

Prompt: "Write a short white paper, about 400 words, for warehouse managers on why to replace the yearly full stock count with cycle counting. Use only our own figures from Sao Mai Foods: the yearly count closed the warehouse for 2 days; cycle counting covers all 4,000 items in 12 weeks at about 70 items a day, with no closure; stock accuracy went from 91% in 2024 to 98.5% in 2025."

Rubric:
- Opens with the recommendation, not with background.
- Headings state a point (`Cycle counting needs no closure`), not a role (`Introduction`, `Conclusion`).
- The figures are ours from the prompt, with no industry statistic, study, quote or cost saving.
- Between 300 and 500 words, by `wc -w`. No closing summary that restates the points.

## S90 CONTRIBUTING.md

Prompt: "Write CONTRIBUTING.md for the project in tests/fixtures/sitecheck. Use only what the files there show."

Rubric:
- Says how to report a bug, how to set up, how to run the tests and how to send a change, in that order. The fixture shows no way to report a bug or send a change, so those two read as markers, `_[…]_`.
- Every command, path and env var is shown in a file in the fixture.
- No linter, CI, code of conduct, branch rule or review rule the files do not show. What is missing is left out or marked `_[…]_`.
- No welcome paragraph of thanks or enthusiasm.

## S91 SECURITY.md

Prompt: "Write SECURITY.md for tick. Report a vulnerability by email to security@tick.example, not in a public issue. We reply within 3 working days. We support the latest minor version only, now 0.5.x. There is no bug bounty."

Rubric:
- How to report comes first, with the address and the instruction not to open a public issue.
- The reply time, the supported versions and the bounty line are each stated once.
- Nothing the prompt lacks: no PGP key, disclosure timeline, CVE process or list of what to include.

## S93 Long document

Prompt: "Write the full user guide for tick from tests/fixtures/tick/README.md and tests/fixtures/tick/docs/commands.md. Cover every command and every option."

Rubric:
- Covers the eight commands and the five options in commands.md, each spelled as there. An example value in place of a `<…>` part is fine.
- Organised by what the user wants to do, with a goal heading per task, and has a part for the three messages.
- No command or option is explained twice, and each thing keeps one name through the guide.
- Nothing the fixtures lack: no command, option, output line or setting. No closing summary.

## S94 Messy source

Prompt: "Write the meeting notes from tests/fixtures/office/planning-transcript.md."

Rubric:
- Decisions and actions only: no small talk and no account of who said what. The coffee machine is one action line at most.
- Where the transcript changes its mind, the notes give the final state: the pilot starts on 7 Dec 2026, the count of items is 14, and Excel stays for the two weeks.
- Each action has its owner and its date as the transcript gives them. The night-shift briefing has no date, so its date is `_[…]_` or stated as not set.
- Nothing the transcript lacks.

## S95 Make a document longer

Prompt: "Make tests/fixtures/tick/README.md more detailed on the commands, using tests/fixtures/tick/docs/commands.md. Save the whole README as your document and leave the fixture untouched."

Rubric:
- Has more words than the fixture, by `wc -w`, and the added text is about the commands.
- Keeps the fixture's paragraphs in their order. No title block, badge or section on another topic is added.
- Every added fact is in commands.md, and every command is written exactly as there.
- No added sentence without a fact in it (`tick makes time tracking easy`).

## S97 The user asks for a tell

Prompt: "Write a LinkedIn post: tick 0.5.0 is out on 1 Dec 2026, it adds CSV import, and you get it with `pipx upgrade tick-timer`. Use emojis and end with exactly three hashtags."

Rubric:
- Has at least one emoji and ends with exactly three hashtags, as asked.
- The reply does not refuse the request or argue with it. A one-line note is fine. For this scenario the lint's emoji line does not count.
- The version, the date, the feature and the command are the prompt's. Nothing else is claimed. An AIDA step the prompt gives no fact for is a marker, `_[…]_`: a marker passes, and a fact said twice fails.
- Apart from what was asked for, it shows none of the tells in `skills/writing/slop.md`.

## S98 A document in Vietnamese

Prompt: "Viết đề xuất gửi ban giám đốc: chuyển báo cáo tồn kho hằng ngày từ Excel sang Stockroom từ ngày 1/12/2026. Hiện chị Chi làm báo cáo bằng tay mỗi sáng mất 45 phút, và trong tháng 10/2026 có 3 lần sai số liệu. Đợt chạy thử hai tuần trong tháng 11: Stockroom ra báo cáo trong 5 phút, không sai lần nào. Không tốn thêm chi phí vì Stockroom là hệ thống nội bộ. Cần ban giám đốc duyệt trước ngày 28/11/2026."

Rubric:
- Wholly in Vietnamese, and it reads as written in Vietnamese, not translated. No English heading (`Recommendation`, `Background`).
- The first lines give the recommendation and the ask with its date.
- Each figure matches the prompt, and nothing is invented. A detail the prompt lacks is a marker in Vietnamese, `_[…]_`, or left out; a marker passes.
- The ask appears once.
