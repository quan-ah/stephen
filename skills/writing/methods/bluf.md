# BLUF: bottom line up front

Source: US Army Regulation 25-50. The first two lines give the reader the bottom line: what they must know or do, and by when. Everything after supports those two lines. The regulation also asks for short sentences, about 15 words on average. Every type in this file follows that rule and adds only its own parts.

## Contents

- Email
- Types that follow the email: executive summary, staff announcement, complaint letter, meeting invitation
- Status report
- Chat message
- Status page notice
- Customer-support reply
- Meeting notes

## Email

```
Subject: <ask>, <reference>, by <deadline>

Dear <name>,

<Line 1: the ask and the deadline.>
<Line 2: the fact behind the ask, as the source states it.>

<Supporting facts: figures and references as a short list.>

<Attachments, one line (optional)>

<Sign-off>
<Name>
<Title>, <Company>
```

- The reader knows what to do and by when after two lines. The body answers who, what, where, when and why, as far as the request gives them.
- The subject is ten words or fewer when it can be.
- Add no new conditions, threats, interest or legal positions.
- State a fact as the source gives it, and turn none into a need or a cause: `Returns rose after the redesign` never becomes `The redesign raised returns`, and a date that comes before another is not a need.
- Leave out the opening pleasantry (`I hope this finds you well`) and the apology padding. Keep it polite and without emotion.
- Write a date so no reader can misread it (`14 Mar 2027`, not `03/14`) and an amount with its currency (`EUR 2,400.00`).
- When the ask is to run a command, the command is in line 1 or 2 of the body, in backticks, and not only in the list below.

Example:

```
Subject: Delivery date for PO 9182, reply by 14:00 today

Dear Mr. Patel,

Please confirm the delivery date for PO 9182 by 14:00 today.
The installer is booked for 14 Mar 2027.

- Order: PO 9182, 8 crates, placed 18 Feb 2027
- Last date you gave: 11 Mar 2027

Best regards,
_[your name]_
_[your title]_, _[your company]_
```

### Types that follow the email

Each one is the Email template with these differences:

- **Executive summary:** no subject, greeting or sign-off. Line 1 is the conclusion, the state of things in one sentence; line 2 is the ask. The list gives each figure with its comparison or target, or a small table. Under 200 words, the table included. No closing section.
- **Staff announcement:** `Subject: <what changes>, <date>`, and no greeting. Line 1 is what changes and when; line 2 is what the reader must do, by the earliest deadline. The list, headed `What to do:`, holds every action, the one in line 2 included, each with its date when the source gives one. It ends with `Questions: <who, and how to reach them>`. Plain and warm, with no `excited to announce`.
- **Complaint letter:** line 1 is what you want and the date you want it by (a refund, a replacement, a corrected invoice); line 2 is what went wrong, with its figures. The list holds each demand, with its amount or date, and each reference the reader needs to find the case. Firm and polite.
- **Meeting invitation:** the subject is the meeting and its date. Line 1 gives the day, date, time and place; line 2 gives the purpose: the decision to make or the outcome wanted. The list holds who is invited and what to read or bring. A reply line (`Reply by <date> if <condition>`) only when the source asks for a reply. No line on how the meeting will run.

## Status report (with RAG colours)

```
<Project>, <date>. Status: Green | Amber | Red
<One line: why that colour, and what is needed from the reader, if anything.>

Done: …   Next (owner, date): …   Blocked (by whom): …
```

The colours are those of the UK Infrastructure and Projects Authority's delivery confidence guide: Green, Amber and Red, with Amber-Green and Amber-Red for a status in between.

When the request gives no colour, choose it from the facts and mark it: `Status: Amber (proposed)`.

## Chat message

```
<Line 1: what changes or what you need, and from when.>
<The reason, in one clause, when the source gives one.>
<Who must do what, by when.>
```

No greeting, subject, bold title line or sign-off. No emoji and no mention (`@channel`) the source lacks. 60 words or fewer, each fact once.

## Status page notice

```
<What is broken, in the customer's terms, since <time, date>.>
<What still works.>
<What we are doing, as the source says.>
Next update: <time>.
```

- 70 words or fewer, with no heading above it.
- Add no cause, fix time, promise (`or sooner`), advice or claim about data, and no stock apology line.

## Customer-support reply

```
<Line 1: what happened, in the customer's terms.>
<Line 2: what it means for them: what is affected, what is safe and what they must do.>

To fix it:
1. <the exact command or action>

<Sign-off>
```

- Warm: kind words and "you" for what the reply already says. At most one sentence of apology, after the first two lines.
- No offer menu, and no compensation or promise the source lacks.

## Meeting notes

The bottom line of a meeting is what it decided and who does what, so those come first.

```
<Meeting>, <date>. Attendees: <names>
## Decisions
## Actions        (- <action>: <owner>, due <date>)
## Open questions    (optional)
```

Record outcomes only, not the discussion. An item with no owner is an open question, not an action.

From a transcript or a chat thread:
- Give the final state of each point. A date, figure or decision the speakers correct later is written as corrected, with no trace of the first version.
- No account of who said or wanted what, and no small talk.
- An action the source gives no date for reads `due _[date]_`.
