---
name: writing
description: Use before writing, rewriting, shortening or reviewing any document or message, however short, a one-line commit message or a quick email included. Sets the structure by a named method (Diátaxis, BLUF, Pyramid) and the depth and tone, and lints the draft for AI tells. Covers: commit message, PR description, changelog, release notes; email, chat message, letter, support reply, meeting invitation, meeting notes; README, CLAUDE.md, AGENTS.md or other project .md file; guide, FAQ, docs page, API reference; staff guide, SOP, handover note; spec, PRD, design doc, RFC, ADR, user story, test cases, docstring, code review comment; audit, status notice, postmortem, runbook, upgrade guide; memo, report, white paper, status report, announcement, project brief; proposal, business case, executive summary, feedback, performance review; website copy, landing page, product description, social post, blog post, article, press release, newsletter, case study, slides; UI microcopy (the text of an interface).
---

# Writing

The method sets the structure and the dial sets the depth and tone. The dial never changes the structure.

If the local rules file exists, read it before you write. It holds the user's own trade terms and corrections, and it wins over this skill. The file is `~/.claude/stephen.local.md`. An agent with no such folder, or Claude on the web, uses a `stephen.local.md` in the project or among the files the user gave.

To write or rewrite a document, follow steps 1 to 4.

To change an existing document (shorter, longer, another tone, or the edits the user names), read `editing.md` first; its rules hold through steps 1 to 4. On such a change, step 4.1 does not apply, and a lint hit in text you were not asked to change is named in your reply and left as it is. To review one, do step 1, then follow "Review an existing document" in `editing.md` in place of steps 2 to 4.

This skill needs no other skill. When another skill in the session has already set this document's structure (an implementation plan, a design file, the text of an interface), keep that structure and apply steps 3 and 4 to the prose, without step 4.1.

Every path in this skill is relative to this skill's folder.

## 1. Pick the method

Find the type in the table: its row names the method it follows. Read that method file and fill in the type's template. A type the table does not list uses the generic template; never stretch a method to cover it. The method file belongs to this skill, so read it even when the request says not to read the project. When the type has a golden example in the list under the table, read that too.

| Method | Types | Method file | Default dial |
|---|---|---|---|
| Diátaxis | Quick guide, user guide, `docs/` page, FAQ, API reference, staff guide, runbook, upgrade guide | `methods/diataxis.md` | quick guide: concise, warm; staff guide: detailed, warm; runbook, upgrade guide: concise, neutral; the rest: detailed, neutral |
| BLUF | Email, executive summary, staff announcement, status report, chat message, status page notice, complaint letter, meeting invitation, customer-support reply, meeting notes | `methods/bluf.md` | support reply, staff announcement: concise, warm; status page notice: ultra-concise, neutral; the rest: concise, neutral |
| Minto Pyramid | Memo, report, white paper, proposal, business case, audit or review report, project brief, PRD | `methods/pyramid.md` | audit report: ultra-concise; PRD: detailed; the rest: concise; neutral |
| Inverted pyramid | Blog post, article, press release, newsletter, case study | `methods/news.md` | concise, confident |
| AIDA | Website copy, landing page, social post, product description | `methods/aida.md` | concise, confident |
| Engineering documents | Spec, design doc, RFC, ADR, user story, test cases, docstring, code review comment, CHANGELOG, release notes, commit, PR | `methods/engineering.md` | spec, design doc, RFC: detailed; the rest: ultra-concise; neutral |
| README and project docs | README, CLAUDE.md, AGENTS.md, CONTRIBUTING.md, SECURITY.md | `methods/project-files.md` | concise, neutral |
| Single-type standards | SOP, postmortem, slides, feedback or performance review, handover note, UI microcopy | `methods/standards.md` | SOP: detailed, neutral; slides: concise, confident; feedback, handover note, postmortem: concise, neutral; the rest: ultra-concise, neutral |
| None | Anything else | the generic template below; say that you used it | concise, neutral |

Generic template, for a type the table does not list:

```
# <What it is, for whom>
<The point: what the reader should know or do, in one or two sentences.>

<The facts, as a short list.>

<The action: one way to respond, with its date.>
```

Each fact appears once in the body. The point names the thing, the list carries its details, and a deadline goes in the action only.

When the user asks for something this skill cuts (emoji, hashtags, an exclamation mark), do it as asked and without comment, and disregard the lint lines that report it. Every other rule still holds.

Golden examples:

- Quick guide (tutorial): `examples/tutorial-quick-guide.md`. One path, each step with its real output.
- How-to: `examples/how-to-export-month.md`. Numbered steps, one action each, and one `If …:` line per variation.
- Reference page: `examples/reference-commands.md`. The "You type | What it does" table.
- Audit or review report: `examples/audit-report.md`.

Write in the language of the request or its source, unless the local rules or the project's CLAUDE.md or AGENTS.md name another.

## 2. Set the dial

The depth is how much each slot of the template holds:

- **ultra-concise**: one line per slot; a list slot keeps one short line per item, and never joins several items on one line to save lines. A numbered step and its result share one line (`3. Sign in. You will see **Today**.`). Leave out every slot the template marks optional, every figure or date you would have to work out (a due date from an issue date), and every line that fills no slot (a thanks line).
- **concise**: a few lines or one short paragraph per slot.
- **detailed**: context, steps, one example per step, edge cases.

A higher dial adds only what the source gives. An example uses the source's own figures and cases; a step with no source example gets none.

The tone is the adjective in the table:

- **neutral**: states the facts and the ask politely, with no feeling words.
- **warm**: kind words and "you" for what the document already says. It adds no sentence.
- **confident**: states each claim once, with no hedge and no hype.

Override order: a `style:` line in the request (`style: detailed, warm`), then the local rules file, then the `## Writing` section of the project's CLAUDE.md or AGENTS.md, then the default.

## 3. Write

- Facts, figures, asks, claims, links and severities come from the request or a source file. Arithmetic on them is fine. A missing one follows "Missing details" below.
- Active voice, positive form, specific words: real commands, paths, numbers and names.
- One topic per paragraph, topic sentence first.
- Sentence-case headings. Mark an official name in Title Case with `<!-- lint-ok -->`.
- Bold only UI labels, list-item lead-ins and the labels a template bolds. No emoji, no closing summary, no em dash in prose.
- Trade terms the trade uses in English stay English; a project `terminology.md` decides. When the source has two names for one thing (`task id`, `entry id`), pick one and use it everywhere. A term keeps one sense through the whole document: `receipt` is money received or a slip of paper, never both. Write each language natively, not as a translation of another.

### Missing details

When the document needs a detail that neither the request nor a source gives, take the first of these that fits:

1. **Leave it out.** A slot the template marks optional, or one the document reads whole without (a proof line, a phone number under a name), gets no line and no marker.
2. **Ask.** For a detail only the user knows and the document cannot go out without (their name and company on a letter, a date, an address, a URL), ask before you write: one message that lists every such detail. Ask once. When there is no user to ask (a subagent, an unattended run) or the user does not answer, go to 3.
3. **Mark it.** Write `_[what belongs there]_`: italic, in square brackets, in the document's language (`_[tên người gửi]_`). The marker names the thing and never guesses a value: `_[payment date]_`, never a date. Wording that states no fact (a sign-off) is written in full with no marker. List every marker in your reply, as a question to the user.

## 4. Check

1. Compare the draft with the template, slot by slot. Add every slot the draft lacks, unless the template marks it optional. Cut every section the template lacks.
2. Check every fact, figure, name and cause in the draft against the request and the source files. Cut what neither gives, or mark it as "Missing details" says. That includes a quantity or time word (`most`, `in minutes`, `three weeks`) and a cause the source only implies.
3. Read `slop.md` and check the draft against each row in turn, the last sentence and every list of three first. Fix every tell the lint can't catch.
4. Run `python3 <this skill's folder>/lint.py FILE` and fix every hit. A hit in text the source fixes word for word (a quote, an approved phrase, a UI label, copied output) is not fixed: keep the text, and in a Markdown file mark its line `<!-- lint-ok -->`. A draft with no file (an email, a commit message) goes in on stdin: `python3 <this skill's folder>/lint.py -`. The lint needs Python 3 and no packages. When you cannot run code, check the draft by reading it against the lists at the top of `lint.py`, and say in your reply that the lint did not run.
5. When the request or the template gives a length, the lint counts the words: `python3 <this skill's folder>/lint.py --words MIN-MAX FILE`. For a stated word count, MIN-MAX is 75% to 125% of it. Never estimate the count. A draft under MIN is not finished: give each fact from the source its own sentence, and say what each figure measures, until the lint passes. Add no fact to reach the length.
6. Run the lint again after each fix. The check is done when it prints nothing, or only the hits that the user's own request and the word-for-word rule above let stand.

## Learning

When the user corrects a draft, record the correction in the local rules file so the next draft follows it: a word or term as a table row (tell, fix), a structure or tone correction as one line under a heading that is the type's name as the table gives it (`## Status report`, not `## Correspondence` or `## Structure`). Create the file when it does not exist. When you cannot write a file that lasts (Claude on the web), give the user the line to add to their own copy. The installed skill is a copy, so an edit to it is lost at the next update.
