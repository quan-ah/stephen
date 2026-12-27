---
name: writing
description: Use before writing, rewriting, shortening or reviewing any document or message, however short, a commit message or quick email included. Sets the structure by a named method (Diátaxis, BLUF, Pyramid) and the depth and tone, and lints the draft for AI tells. Covers: commit message, PR description, changelog, release notes; email, chat message, letter, support reply, meeting invitation, meeting notes; README, CLAUDE.md, AGENTS.md or other project .md file; guide, FAQ, docs page, API reference; staff guide, SOP, handover note; spec, PRD, design doc, RFC, ADR, user story, test cases, docstring, code comments, code review comment; audit, bug report, status notice, postmortem, runbook, upgrade guide; memo, report, white paper, status report, announcement, project brief; proposal, business case, executive summary, feedback, performance review; website copy, landing page, product description, social post, blog post, article, press release, newsletter, case study, slides; UI microcopy (the text of an interface).
---

# Writing

The method sets the structure and the depth sets how much each part holds. The depth never changes the structure.

Before step 1, see which of these the request asks for:

- **Write, rewrite or restructure a document:** follow steps 1 to 4.
- **Change an existing document** (shorter, longer, more detailed, another tone, or the edits the user names): read `editing.md` before any method file. Its rules hold through steps 1 to 4. The document keeps its own structure: do not fill in the type's template, and skip step 4.1.
- **Review an existing document, or fix it against a source:** do step 1, then follow "Review an existing document" in `editing.md` in place of steps 2 to 4.

When another skill in the session has already set this document's structure (an implementation plan, a design file, the text of an interface), keep that structure and apply steps 3 and 4 to the prose, without step 4.1.

Every path in this skill is relative to this skill's folder.

## 1. Pick the method

Find the type in the table: its row names the method it follows. Read that method file and fill in the type's template. A note in round brackets after a template heading (`(optional)`, `(one per person)`) is for you: follow it, and print the heading without it. A type the table does not list uses the generic template; never stretch a method to cover it. The method file belongs to this skill, so read it even when the request says not to read the project. When the type has a golden example in the list under the table, read that too.

| Method | Types | Method file | Default depth |
|---|---|---|---|
| Diátaxis | Quick guide, user guide, `docs/` page, FAQ, API reference, staff guide, runbook, upgrade guide | `methods/diataxis.md` | quick guide, runbook, upgrade guide: concise; the rest: detailed |
| BLUF | Email, executive summary, staff announcement, status report, chat message, status page notice, complaint letter, meeting invitation, customer-support reply, meeting notes | `methods/bluf.md` | status page notice: ultra-concise; the rest: concise |
| Minto Pyramid | Memo, report, white paper, proposal, business case, audit or review report, project brief, PRD | `methods/pyramid.md` | audit report: ultra-concise; PRD: detailed; the rest: concise |
| Inverted pyramid | Blog post, article, press release, newsletter, case study | `methods/news.md` | concise |
| AIDA | Website copy, landing page, social post, product description | `methods/aida.md` | concise |
| Engineering documents | Spec, design doc, RFC, ADR, user story, test cases, docstring, code comments, code review comment, CHANGELOG, release notes, commit, PR | `methods/engineering.md` | spec, design doc, RFC: detailed; the rest: ultra-concise |
| README and project docs | README, CLAUDE.md, AGENTS.md | `methods/project-files.md`; a README also uses "Quick guide" in `methods/diataxis.md` | concise |
| Single-type standards | SOP, postmortem, bug report, slides, feedback or performance review, handover note, UI microcopy | `methods/standards.md` | SOP: detailed; slides, feedback, handover note, postmortem: concise; the rest: ultra-concise |
| None | Anything else | the generic template below; say that you used it | concise |

Generic template, for a type the table does not list:

```
# <What it is, for whom>
<The point: what the reader should know or do, in one or two sentences, with no detail the list gives.>

<The facts, as a short list.>

<The action: one way to respond, with its date.>
```

Each fact appears once in the body. The point names the thing and gives none of its details: `We are inviting bids to clean the office.`, with the floors, the hours and the contract length in the list. A deadline goes in the action only.

When the user asks for something this skill cuts (emoji, hashtags, an exclamation mark), do it as asked and without comment. Every other rule still holds.

Golden examples:

- Quick guide (tutorial): `examples/tutorial-quick-guide.md`. One path, each step with its real output.
- How-to: `examples/how-to-back-up-links.md`. Numbered steps, one action each, and one `If …:` line per variation.
- Reference page: `examples/reference-commands.md`. The "You type | What it does" table.
- Audit or review report: `examples/audit-report.md`.

## 2. Set the depth

The depth is how much each slot of the template holds:

- **ultra-concise**: one line per slot; a list slot keeps one short line per item, and never joins several items on one line to save lines. Leave out every slot the template marks optional, every figure or date you would have to work out (a due date from an issue date), and every line that fills no slot (a thanks line).
- **concise**: a few lines or one short paragraph per slot.
- **detailed**: context, steps, one example per step, edge cases.

A higher depth adds only what the source gives. An example uses the source's own figures and cases; a step with no source example gets none.

A `style:` line in the request (`style: detailed, warm`) overrides the default. Its tone word (neutral, warm, confident) changes only the wording of what the document already says, and adds no sentence. Otherwise the tone is neutral, unless the method file sets another.

## 3. Write

- Facts, figures, asks, claims, links and severities come from the request or a source file. Arithmetic is fine when the reader needs the result. A missing one follows "Missing details" below.
- Active voice, positive form, specific words: real commands, paths, numbers and names.
- One topic per paragraph, topic sentence first.
- Sentence-case headings. Mark an official name in Title Case with `<!-- lint-ok -->`.
- Bold only UI labels, list-item lead-ins and the labels a template bolds. No emoji, no closing summary, no em dash in prose.
- End at the fact: no `-ing` analysis tails (`…, pointing to…`) and no vague links (`in connection with`, `associated with`). Use plain "is" and "has" (`The tool has a cache`, not `features a cache`).
- Use the real item count (no reflex rule of three) and name actual members (no false range `from X to Y`).
- State what a thing is; keep a contrast (`not X, but Y`) only when the source makes one.
- No intro repeating the heading (`This section explains…`), no word-definition opener (`X refers to…`), and no challenges-and-outlook closer (`Despite these challenges…`).
- Write connected points as paragraphs rather than inline-header bullets, and keep Markdown (`**bold**`, `##`, `---`, backticks) out of plain text (emails, chat, commit bodies), except `_[what belongs there]_` markers, plain `- ` lists and backticks around a command in an email.
- No engagement questions (`Agree?`), offer menus (`Would you like me to…?`), moral closers, clerk tone (`I have carefully reviewed…`), or edit-summary assurances (`refined for clarity`).
- Replace clusters of overused words (`key`, `valuable`, `landscape`, `steady`, `matters`, `practical`) with the fact they stand for.
- Trade terms the trade uses in English stay English. When the source has two names for one thing (`member id`, `account id`), pick one and use it everywhere. A term keeps one sense through the whole document: `receipt` is money received or a slip of paper, never both. Write each language natively, not as a translation of another.

### Missing details

When the document needs a detail that neither the request nor a source gives, take the first of these that fits:

1. **Leave it out.** A slot the template marks optional, or one the document reads whole without (a proof line, a phone number under a name), gets no line and no marker.
2. **Ask.** For a date, address, URL or other fact only the user knows and the document cannot go out without, ask before you write: one message that lists every such detail. Ask once. A sender's missing name, title or company goes straight to 3, without a question first. When there is no user to ask (a subagent, an unattended run) or the user does not answer, go to 3.
3. **Mark it.** Write `_[what belongs there]_`: italic, in square brackets, in the document's language. The marker names the thing and never guesses a value: `_[payment date]_`, never a date. Wording that states no fact (a sign-off) is written in full with no marker. List every marker in your reply, as a question to the user.

## 4. Check

1. Compare the draft with the template, slot by slot. Add every slot the draft lacks, unless the template marks it optional. Cut every section the template lacks.
2. Check every fact, figure, name and cause in the draft against the request and the source files. Cut what neither gives, or mark it as "Missing details" says. That includes a quantity or time word (`most`, `in minutes`, `three weeks`) and a cause the source only implies.
3. Run `python3 <this skill's folder>/lint.py FILE` and fix every hit. A hit in text the source fixes word for word (a quote, an approved phrase, a UI label, copied output), or in an official name or a trade term (`Robust Regression`), is not fixed: keep the text, and in a Markdown file mark its line `<!-- lint-ok -->`. In a draft with no Markdown (an email, a commit message), keep the term and name the hit in your reply. A draft with no file (an email, a commit message) goes in on stdin: `python3 <this skill's folder>/lint.py -`. The lint needs Python 3 and no packages. When you cannot run code, check the draft by reading it against the lists at the top of `lint.py`, and say in your reply that the lint did not run.
4. When the request or the template gives a length, the lint counts the words: `python3 <this skill's folder>/lint.py --words MIN-MAX FILE`. For a stated word count, MIN-MAX is 75% to 125% of it. Never estimate the count. Never pad with arithmetic, filler definitions or repetition to reach MIN: if the source's facts run out short of MIN, stop short and say why in your reply.
5. Run the lint again after each fix. The check is done when it prints nothing, or only hits you may not fix: text the source fixes word for word, an official name or a trade term, a tell the user asked for, an under-MIN word count when the source's facts have run out and your reply says so, or, on a change to an existing document, text you were not asked to change. Name that last kind in your reply.

