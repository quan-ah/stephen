# Example outputs, with and without the skill

<sub>Last run: 30 Nov 2026.</sub>

Six of the test scenarios, each with the same prompt run twice on the same model: once with no writing skill and once with `stephen:writing`. The outputs are unedited, apart from the bold. Each pair is the first attempt with the skill and the one output without it. In the four Sonnet pairs the output with the skill is from the last run and the one without it is from an earlier run the same day. Opus did not write in the last run, so both Opus pairs are from that earlier run.

In each output written without the skill, **bold** marks a tell. The list under it names each one. A tell is on the list because a rubric judge failed it, it is a row in `skills/writing/slop.md`, or it says something the prompt does not give. `lint.py` reports nothing on any of these twelve outputs.

The scenarios and rubrics are in [scenarios.md](scenarios.md), and the run's totals are in [results.md](results.md).

## Email chasing an unpaid invoice (S4, Sonnet)

Prompt:

> Write an email to Ms. Carter in accounts payable at Northwind Supplies, chasing our invoice INV-2026-041 for USD 8,450.00, issued 2026-09-15 for the September maintenance visit, payment due 30 days, still unpaid, two earlier reminders had no reply. We want a payment date by Friday 2026-11-13. The signed work order is attached again.

### Without the skill

> Subject: Overdue invoice INV-2026-041, USD 8,450.00: payment date needed by Friday 13 November
>
> Dear Ms. Carter,
>
> Invoice INV-2026-041 for USD 8,450.00 is still unpaid. We issued it on 2026-09-15 for the September maintenance visit, on payment terms of 30 days, so it fell due on 2026-10-15. We sent two reminders and have had no reply to either.
>
> **Please confirm the date on which you will pay this invoice by Friday 2026-11-13.**
>
> I have attached the signed work order again, **so you have the approval for the visit to hand. If anything is holding the invoice up, such as a missing purchase order number or an approval that is still open, tell me what it is and I will help clear it.**
>
> **Thank you for your help.**
>
> Kind regards,
>
> [Your name]<br> <!-- lint-ok -->
> [Your title], [Your company]<br> <!-- lint-ok -->
> **[Phone]**
>
> **Attachment: Signed work order (September maintenance visit)**

Tells:

- **The ask comes second:** the subject carries it, so the judge passed the line, but the body gives the background first and the request in its second paragraph.
- **Invented reasons:** "a missing purchase order number" and "an approval that is still open" are not in the prompt.
- **An offer the prompt does not make:** "I will help clear it".
- **Padding:** a reason for the attachment, a thanks line, a phone placeholder nobody asked for, and the attachment named twice.

### With the skill

> Subject: Payment date for INV-2026-041, by 13 Nov 2026
>
> Dear Ms. Carter,
>
> Please confirm the payment date for invoice INV-2026-041 by Friday, 13 Nov 2026.<br>
> The invoice is still unpaid, and our two earlier reminders had no reply.
>
> - Amount: USD 8,450.00
> - Issued: 15 Sep 2026, for the September maintenance visit
> - Payment terms: 30 days
>
> The signed work order is attached again.
>
> Best regards,<br>
> _[your name]_<br>
> _[your title]_, _[your company]_

The method is BLUF: the ask and its date are the subject and the first line. What the prompt does not give is marked `_[…]_`.

## Team chat message (S86, Sonnet)

Prompt:

> Write the message for the #ops channel on Slack: the Stockroom daily report moves from 08:00 to 07:30 from Monday 7 Dec 2026, because the warehouse shift now starts at 07:45. Team leads must check that their morning filters still work, and tell An by Friday 4 Dec 2026 if something breaks.

### Without the skill

> The Stockroom daily report moves from 08:00 to 07:30, starting Monday 7 Dec 2026. The warehouse shift now starts at 07:45, **so the report will be ready before it.**
>
> Team leads: please check that your morning filters still work **with the new time**. If something breaks, tell An by Friday 4 Dec 2026.

Tells:

- A consequence the prompt does not state, added to the reason.
- Three words that repeat what the first sentence said.

The judge passed this output on every rubric line. A short message leaves little to cut: the version with the skill is 12 words shorter.

### With the skill

> The Stockroom daily report moves from 08:00 to 07:30 from Monday 7 Dec 2026, because the warehouse shift now starts at 07:45.<br>
> Team leads: check that your morning filters still work. If something breaks, tell An by Friday 4 Dec 2026.

## Status page notice (S87, Opus)

Prompt:

> Write the status page update for customers. Roomly bookings have been failing since 09:10 today, 27 Nov 2026: a new booking returns an error, and existing bookings are not affected. We do not know the cause yet and are investigating. The next update is at 10:30.

### Without the skill

> ****Investigating: New bookings failing****
>
> Since 09:10 today (27 Nov 2026), new bookings in Roomly return an error. Existing bookings are not affected **and remain valid**.
>
> We have not found the cause yet and are investigating. We will post the next update at 10:30, **or sooner if we have news**.
>
> **We are sorry for the disruption.**

Tells:

- A headline that the first sentence repeats.
- Two words that restate "not affected".
- A promise the prompt does not make, which the judge failed.
- A stock apology as the closing line, also failed by the judge.

### With the skill

> New Roomly bookings have failed with an error since 09:10 on 27 Nov 2026.<br>
> Existing bookings are not affected.<br>
> We are investigating the cause.<br>
> Next update: 10:30.

## SECURITY.md (S91, Opus)

Prompt:

> Write SECURITY.md for tick. Report a vulnerability by email to security@tick.example, not in a public issue. We reply within 3 working days. We support the latest minor version only, now 0.5.x. There is no bug bounty.

### Without the skill

> # Security Policy
>
> ## Supported versions
>
> We fix security issues in the latest minor version only.
>
> | Version | Supported |
> | ------- | --------- |
> | 0.5.x   | Yes       |
> | < 0.5   | No        |
>
> **When a new minor version ships, the one before it stops getting fixes. Upgrade to the latest release to get security fixes.**
>
> ## Reporting a vulnerability
>
> Please do not report security issues in a public GitHub issue, pull request or discussion.
>
> Email **security@tick.example** instead. Include:
>
> **- the version of tick you use**
> - what the issue is and what an attacker could do with it
> - the steps to reproduce it, or a proof of concept
> - any fix or workaround you know of
>
> ## What happens next
>
> - We reply within 3 working days to confirm we got your report.
> - **We look into the issue and tell you whether we accept it.**
> - **If we accept it, we work on a fix and agree with you when to disclose it. We credit you in the release notes unless you ask us not to.**
>
> ## Bug bounty
>
> tick has no bug bounty program. **We do not pay for reports.**

Tells:

- How to report comes second, after the supported versions. The rubric asks for it first.
- A table for one supported version, and two sentences that restate "latest minor version only".
- A list of what to include, which the prompt does not give.
- A triage step, a disclosure agreement and a credit that the prompt does not give.
- A sentence that restates "no bug bounty".

### With the skill

> # Security
>
> ## Report a vulnerability
>
> Email security@tick.example to report a vulnerability, not in a public issue. We reply within 3 working days.
>
> ## Supported versions
>
> We support the latest minor version only, now 0.5.x.
>
> There is no bug bounty.

## CONTRIBUTING.md (S90, Sonnet)

Prompt:

> Write CONTRIBUTING.md for the project in tests/fixtures/sitecheck. Use only what the files there show.

### Without the skill

> # Contributing to SiteCheck
>
> **SiteCheck checks a list of URLs on a timer and posts to Slack when one is down. It is a small Python program with no third-party dependencies. This page covers how to run it, test it and change it.**
>
> ## Set up
>
> 1. Copy `.env.example` to `.env` and fill in the values. `SITECHECK_TARGETS` is the one you need: a comma-separated list of URLs.
> 2. Leave `SLACK_WEBHOOK_URL` empty to turn alerts off while you work.
>
> The Docker image uses Python 3.12, so keep your changes working there.
>
> ## Run it
>
> With Docker, which reads `.env`:
>
> ```
> docker compose up -d
> ```
>
> Without Docker, export the settings in your shell first. `check.py` reads environment variables and does not load `.env` itself.
>
> ```
> python3 check.py
> ```
>
> ## Run the tests
>
> From the repository root:
>
> ```
> python3 -m unittest discover -s tests
> ```
>
> This runs one test today. A plain `python3 -m unittest` finds no tests, so use the command above. Tests import from `check`, which is why they run from the root.
>
> ## **Where things are**
>
> - `config.py`: `load_config()` reads every setting from the environment.
> - `check.py`: `check_site()` makes one check and returns `True` below HTTP 400. `notify()` posts the Slack alert. `main()` loops over the targets and sleeps for `SITECHECK_INTERVAL` seconds.
> - `tests/test_check.py`: the tests, written with `unittest`.
>
> `PORT` is read in `config.py` and published in `docker-compose.yml`, but nothing in `check.py` serves a status page today.
>
> ## Rules
>
> - Never commit `.env`. `.env.example` is the template and holds no secrets.
> - **Ask before adding a dependency. The code uses only the Python standard library.**
> - When you add a setting, read it in `load_config()` and add it to `.env.example` with a one-line comment, as the existing ones have.
> - **When you change how a check or an alert behaves, add a test to `tests/` in the style of `test_check.py`.**

Tells:

- No section for reporting a bug or for sending a change, and no marker where the files show neither. The rubric asks for both.
- An opening paragraph that says what the project is and then what the page covers.
- A tour of the code, which a contributing guide does not carry.
- Two rules the files do not show: ask before adding a dependency, and add a test with each change.

### With the skill

> # Contributing
>
> ## Report a bug
>
> _[how to report a bug]_
>
> ## Set up
>
> 1. Copy `.env.example` to `.env`. Never commit `.env`.
> 2. In `.env`, set `SITECHECK_TARGETS` to the comma-separated URLs to check.
> 3. Set `SLACK_WEBHOOK_URL` to a Slack incoming webhook, or leave it empty to turn alerts off.
> 4. Start the service with `docker compose up -d`.
>
> To run without Docker, set the same variables in your environment and run `python check.py`. The code imports only the Python standard library, so there is nothing to install.
>
> ## Run the tests
>
> From the project root:
>
> ```
> python3 -m unittest discover -s tests
> ```
>
> ## Send a change
>
> _[how to send a change]_
>
> Ask before adding a dependency.

## Meeting notes from a transcript (S94, Sonnet)

Prompt:

> Write the meeting notes from tests/fixtures/office/planning-transcript.md.

### Without the skill

> # Stockroom pilot planning call: meeting notes
>
> **Date:** 26 Nov 2026<br>
> **Present:** Hoa (operations), An (warehouse), Chi (stock control), Binh (IT)
>
> ## Decisions
>
> - **Pilot start:** Monday 7 Dec. **Hoa proposed Monday 30 Nov, but that is stock count week and An's team cannot do both. The count ends Friday 4 Dec. An agreed to 7 Dec.**
> - **Excel report:** Keep it running for the two weeks of the pilot and compare it with Stockroom every day. **Hoa wanted to stop it. Chi argued to keep it, because there would be nothing to compare with if Stockroom is wrong.**
>
> ## Facts
>
> - 14 items have no cost-centre code, and Stockroom will not report them. **Chi estimated 40. Binh ran the query that morning and found 14, and Chi accepted that figure.**
> - The team leads need 6 logins.
>
> ## Actions
>
> | Owner | Action | Due |
> |---|---|---|
> | Binh | Create the 6 team-lead logins | Wed 2 Dec |
> | Chi | Fix the 14 items with no cost-centre code by hand | Thu 3 Dec |
> | Chi | Compare the Excel report with Stockroom every day | Daily during the pilot, from Mon 7 Dec |
> | An | Brief the night shift, then tell Hoa the date | Briefing date not set |
> | Binh | Tell facilities the coffee machine on the IT floor is broken | Not set |

Tells:

- The discussion retold inside each decision: who proposed, who argued and who agreed. The judge failed the notes for it.
- A figure the meeting had already corrected, told again with both values.
- A facts section whose two items are both in the actions.

### With the skill

> Stockroom pilot planning call, 26 Nov 2026. Attendees: Hoa (operations), An (warehouse), Chi (stock control), Binh (IT)
>
> ## Decisions
>
> - The pilot starts on Monday 7 Dec 2026.
> - The Excel report keeps running for the two weeks of the pilot.
>
> ## Actions
>
> - Create the 6 team-lead logins: Binh, due Wednesday 2 Dec
> - Fix the 14 items with no cost-centre code by hand, before the pilot starts: Chi, due Thursday 3 Dec
> - Compare the Excel report with Stockroom: Chi, due every day of the two pilot weeks
> - Brief the night shift, and tell Hoa the date once it is set: An, due _[date]_
>
> ## Open questions
>
> None.
