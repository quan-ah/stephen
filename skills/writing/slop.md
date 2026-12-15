# AI tells the lint cannot catch

Read this during the check step, then read the draft for each row.

The signs come from Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). The table below is the list to apply: it holds every sign on that page that fits a document this skill writes. The page's signs for wiki markup, edit histories and editor conduct fit no document this skill writes.

`lint.py` catches the tells a script can match; its docstring lists them. For a banned phrase, use the plain word or a specific fact, or cut it.

## Words and sentences

| Tell | Example | Fix |
|---|---|---|
| "-ing" tail of fake analysis | `…, pointing to the need for better tools` | End the sentence at the fact, or give the reason as its own sentence with evidence. The lint knows the verbs Wikipedia lists, and no others |
| `landscape` as a metaphor | `the payments landscape` | Name the things: `card networks and banks` |
| `Overall` or another summary word with no comma | `Overall the migration went well` | Cut it. The last section ends on its last fact |
| Reflex rule of three | Three adjectives, three parallel phrases, three bullets or cards padded or cut to look complete | Use the real count. Two items stay two |
| False range | `from solo founders to global enterprises` with no scale between them | Name the actual members |
| Elegant variation | `the invoice` … `the bill` … `the document` … `the record` for one thing | One term per concept |
| A short label repeated, or link text that does not stand alone | `Learn more` under every section, `click here` | Name each destination: `Command reference` |
| A plain `is` or `has` dressed up | `The tool features a cache`, `This release marks a change`, `It represents a shift` | `The tool has a cache`. Say `is` and `has` |
| Contrast with a view nobody held | `It is a platform rather than a tool`, `not X, but Y` | State what it is. Keep a contrast only when the source makes it |
| Vague link between two things | `in connection with`, `associated with`, `linked to` | Say what the link is: `paid by`, `caused`, `a part of` |
| A cluster of the words models overuse | `key`, `valuable`, `highlight` (as a verb), `landscape`, `quietly`, `steady`, `matters`, `practical`, `clearer`, `dependable`, `prioritize`, `echoed`, `universally` | One is ordinary. Three in a paragraph is the tell: replace each with the fact it stands for |
| Challenges-and-outlook ending | `Despite these challenges, the project continues to grow` | Cut it. A real problem goes where the document covers it, with its figure |
| Importance claimed through coverage or influence | `featured in several publications`, `has shaped the discussion of`, `is listed in` | Name the publication and what it said, as the source gives it, or cut the claim |
| Intro repeating the heading | `## Export` then `This section explains how to export.` | Delete the intro, or make it add new information |
| A first sentence that defines a word instead of the thing | `Time tracking refers to …` | Say what the thing is or does |

## Formatting

| Tell | Example | Fix |
|---|---|---|
| Inline-header bullets as reflex | Every paragraph turned into `- **Topic:** text` | Write a paragraph when the points connect |
| Curly quotes | `“Save”` | Straight quotes, unless the document or its language already uses curly ones |
| Markdown in plain text | `**bold**`, `## Heading`, `---` or backticks in an email, chat message or commit body | Plain sentences and plain lists. Markdown only in a Markdown file |
| A sentence in capitals | `PLEASE READ BEFORE YOU START` | Sentence case |

## Claims and states

| Tell | Fix |
|---|---|
| Hero metric: a big invented number with supporting stats | Only numbers from a source. None? No metric |
| A promised cause the system can't know (`due to high demand`) | Say what failed and how to recover |
| Invented progress or certainty (`almost done`, `100% accurate`) | Say only what is measured |
| A sentence assembled from fragments, which breaks in translation | Write complete sentences; keep numbers and names as values |
| An internal code as the message (`Error 0x8004`) | Say what failed and what to do next; the code goes last |
| A disclaimer about what the sources lack (`While specific details are limited`, `not publicly available`, `it likely …`) | Leave the detail out or mark it, as "Missing details" in `SKILL.md` says. Never guess |
| A commit message or PR description that assures instead of telling (`Refined for clarity and flow`, `ensured it adheres to the style guide`, `preserved the existing behaviour`) | Say what changed and why |
| Alt text that names the file or starts `Image of` | Say what the image shows. A decorative image gets empty alt text |

## Chat-reply tells (emails, reports and docs too)

| Tell | Example | Fix |
|---|---|---|
| Offer menu | `Would you like me to…? I can also…` | One concrete next step, only if needed |
| Engagement question, as opener or closer | `How does your team track invoices today?`, `Agree?`, `Before you sign, do you know…?` | Open with the point; close on the last fact or the action |
| Moral closer | `Those who wait learn it the hard way.` | Cut it. The last fact is the ending |
| Clerk tone | `I have carefully reviewed …`, `If there are specific issues, please point them out` | State the facts and the next step |

