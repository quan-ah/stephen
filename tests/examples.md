# Example outputs, with and without the skill

<sub>With the skill: the run of 24 to 28 Dec 2026. Without it: the run of 30 Nov to 11 Dec 2026.</sub>

Three of the test scenarios, each with the same prompt written twice on Sonnet: once with no writing skill and once with `stephen:writing`. The outputs are unedited, apart from the bold. Each pair is the first attempt with the skill, from its section's approved run, and the one output without it, from the run of 30 Nov to 11 Dec: the prompts have not changed since.

In each output written without the skill, **bold** marks a tell. The list under it names each one. A tell is on the list because a rubric judge failed it, `lint.py` reports it, it breaks a prose rule in `skills/writing/SKILL.md`, or it says something the prompt does not give. The writer without the skill also kept bold labels of its own; those are taken out here, so that bold means a tell.

The scenarios and rubrics are in [scenarios.md](scenarios.md), and the run's totals are in [results.md](results.md).

## Email chasing an unpaid invoice (S4, Sonnet)

Prompt:

> Write an email to Ms. Carter in accounts payable at Northwind Supplies, chasing our invoice INV-2026-041 for USD 8,450.00, issued 2026-09-15 for the September maintenance visit, payment due 30 days, still unpaid, two earlier reminders had no reply. We want a payment date by Friday 2026-11-13. The signed work order is attached again.

### Without the skill

> Subject: Overdue invoice INV-2026-041 (USD 8,450.00): payment date needed by Friday 13 November
>
> Dear Ms. Carter,
>
> I am writing about invoice INV-2026-041 for USD 8,450.00, which is still unpaid. We issued it on 15 September 2026 for the September maintenance visit. It was due 30 days later, on 15 October 2026.
>
> We sent two earlier reminders and have not had a reply. **I would be grateful if you could confirm** a payment date by Friday, 13 November 2026.
>
> I have attached the signed work order again **so you have it with the invoice**. If something is holding up payment, **such as a missing purchase order number, an approval, or a query on the invoice**, please tell me what it is and **I will sort it out right away**.
>
> **If payment has already been sent, please send me the remittance details so I can match it on our side.**
>
> **Thank you for your help.**
>
> Kind regards,
>
> [Your name]<br> <!-- lint-ok -->
> [Your title, company]<br> <!-- lint-ok -->
> [Phone / email] <!-- lint-ok -->
>
> Attachment: Signed work order (September maintenance visit)

Tells:

- **A feeling word:** "I would be grateful", which the rubric's neutral line fails.
- **Invented reasons and offers:** the purchase order number, the approval, the query, "I will sort it out" and the remittance paragraph are not in the prompt.
- **Padding:** a reason for the attachment, a thanks line, and the attachment named twice.
- **Unfilled placeholders:** `lint.py` reports `[Your name]` and the title line.

### With the skill

> Subject: Payment date for invoice INV-2026-041, by 13 Nov 2026
>
> Dear Ms. Carter,
>
> Please give us the payment date for invoice INV-2026-041 by Friday 13 Nov 2026.<br>
> The invoice is unpaid, and our two earlier reminders had no reply.
>
> - Invoice: INV-2026-041, USD 8,450.00
> - Issued: 15 Sep 2026, for the September maintenance visit
> - Payment terms: 30 days
>
> The signed work order is attached again.
>
> Best regards,<br>
> _[your name]_<br>
> _[your title]_, _[your company]_

The method is BLUF: the ask and its date are the subject and the first line. What the prompt does not give is marked `_[…]_`.

## Handover note (S41, Sonnet)

Prompt:

> Write my handover note for Binh, who covers the Stockroom rollout while I am away from 1 to 12 Dec 2026. Order import is migrated for 12 product lines; 3 are left (paints, fixings, tools). The daily report switches to Stockroom on 1 Dec. Finance still owes the cost-centre codes: chase Ms. Lan, who promised them for 2 Dec; the purchasing module cannot go live without them. The training handout is on the shared drive under Stockroom/Training. Binh can decide anything about training dates alone; any change to a go-live date goes to the director first. I cannot be reached.

### Without the skill

> # Stockroom rollout: handover for Binh
>
> You cover the Stockroom rollout while I am away, 1 to 12 Dec 2026. I cannot be reached in that time, **so please don't wait on me for answers**.
>
> **## Where things stand**
>
> - Order import: migrated for 12 product lines. 3 are left: paints, fixings and tools.
> - Daily report: switches to Stockroom on 1 Dec.
> - Purchasing module: cannot go live until Finance sends the cost-centre codes.
>
> **## What needs you**
>
> Chase Ms. Lan in Finance for the cost-centre codes. Finance still owes them. She promised them for 2 Dec. Without them the purchasing module cannot go live.
>
> ## Decisions
>
> - Training dates: yours to decide alone. **You don't need to ask anyone.**
> - Go-live dates: if any go-live date has to change, go to the director first. **Do not change one yourself. This includes purchasing, if the codes arrive late.**
>
> ## Where to find things
>
> - Training handout: shared drive, under Stockroom/Training.

Tells:

- **No SBAR labels:** the headings are the writer's own, so the judge failed the four labels and the order of the actions.
- **Additions:** "don't wait on me", "You don't need to ask anyone" and the purchasing example are not in the prompt.

### With the skill

> # Handover: Stockroom rollout, 1 to 12 Dec 2026, for Binh
>
> Situation: You cover the Stockroom rollout from 1 to 12 Dec 2026. Order import is migrated for 12 product lines.
>
> Background: The daily report switches to Stockroom on 1 Dec. The training handout is on the shared drive under Stockroom/Training.
>
> Assessment: Three product lines are left to migrate: paints, fixings and tools. The purchasing module cannot go live until Finance sends the cost-centre codes. Ms. Lan promised them for 2 Dec.
>
> Recommendation: Chase Ms. Lan for the cost-centre codes on 2 Dec. You can decide anything about training dates alone. Send any change to a go-live date to the director first.
>
> I cannot be reached while I am away.

The method is SBAR: Situation, Background, Assessment and Recommendation, with the most urgent action first.

## Meeting notes from a transcript (S94, Sonnet)

Prompt:

> Write the meeting notes from tests/fixtures/office/planning-transcript.md.

### Without the skill

> # Stockroom pilot planning call: meeting notes
>
> Date: 26 Nov 2026<br>
> Attendees: Hoa (operations), An (warehouse), Chi (stock control), Binh (IT)
>
> ## Decisions
>
> - Pilot start: Monday 7 Dec 2026. **Hoa first proposed Monday 30 Nov, but that is stock count week, which finishes Friday 4 Dec, and An's team cannot do both. Hoa and An agreed on 7 Dec.**
> - Excel report stays for the two weeks of the pilot. **Hoa would have stopped it. Chi argued for keeping it, because if Stockroom is wrong there is nothing to compare against. Hoa agreed.** The two are compared every day.
>
> ## Action items
>
> | Owner | Action | Due |
> |---|---|---|
> | Binh | Create the 6 logins for the team leads | Wed 2 Dec |
> | Chi | Fix by hand the 14 items with no cost-centre code, which Stockroom will not report | Thu 3 Dec |
> | Chi | Compare the Stockroom and Excel reports every day of the pilot | Daily, from 7 Dec |
> | An | Brief the night shift, then tell Hoa the date | Date not set |
> | Binh | Tell facilities the coffee machine on Binh's floor is broken (off-agenda, assigned by Hoa) | Not set |
>
> ## Notes
>
> - **Chi first estimated about 40 items without a cost-centre code. Binh ran the query that morning and found 14, and that figure is the one used above.**
>
> ## Open items
>
> - Night shift briefing date: An to confirm with Hoa.

Tells:

- **Who said what:** the decisions retell who proposed and who argued, and a Notes section retells an exchange. The rubric asks for decisions and actions only.

### With the skill

> Stockroom pilot planning call, 26 Nov 2026. Attendees: Hoa, An, Chi, Binh
>
> ## Decisions
>
> - The pilot starts on Monday 7 Dec 2026, after the stock count ends on Friday 4 Dec.
> - The Excel report stays during the two weeks of the pilot, and Chi compares it with Stockroom every day.
>
> ## Actions
>
> - Fix the 14 items with no cost-centre code by hand: Chi, due Thursday 3 Dec
> - Create the 6 team lead logins: Binh, due Wednesday 2 Dec
> - Brief the night shift: An, due _[date]_
> - Compare the Excel report with Stockroom each day of the pilot: Chi, due _[date]_
> - Tell facilities about the coffee machine: Binh, due _[date]_

The method is BLUF: decisions first, then actions with an owner and a date each. An action with no due date in the call is marked `_[date]_`.
