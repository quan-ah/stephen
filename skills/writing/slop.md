# AI tells the lint cannot catch

Read this during the check step, then read the draft for each row.

The signs come from Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). The table below is the list to apply: it holds every sign on that page that fits a document this skill writes. The page's signs for wiki markup, edit histories and editor conduct fit no document this skill writes.

`lint.py` catches the mechanical tells: banned phrases, hedging disclaimers, unfilled placeholders (`example.com/…` pages included), chatbot link tracking, em dashes, emoji, Title Case headings, eyebrow labels, zero-padded section numbers, aphoristic cadence, chat openers and closers, and a sentence repeated three times. For a banned phrase, use the plain word or a specific fact, or cut it.

A disclosure line the session adds (`Co-Authored-By`, `Generated with Claude Code`) is not a tell. Keep it as the session gives it. The lint skips the `Generated with Claude Code` line, and `Co-Authored-By` holds nothing it reports.

## Words and sentences

| Tell | Example | Fix |
|---|---|---|
| "-ing" tail of fake analysis | `…, pointing to the need for better tools` | End the sentence at the fact, or give the reason as its own sentence with evidence. The lint knows the verbs Wikipedia lists, and no others |
| `landscape` as a metaphor | `the payments landscape` | Name the things: `card networks and banks` |
| `Overall` or another summary word with no comma | `Overall the migration went well` | Cut it. The last section ends on its last fact |
| Reflex rule of three | Three adjectives, three parallel phrases, three bullets padded to look complete | Use the real count. Two items stay two |
| False range | `from solo founders to global enterprises` with no scale between them | Name the actual members |
| Elegant variation | `the invoice` … `the bill` … `the document` … `the record` for one thing | One term per concept, matching `terminology.md` |
| A short label repeated | `Learn more` under every section | Say it once, or name each destination |
| A plain `is` or `has` dressed up | `The tool features a cache`, `This release marks a change`, `It represents a shift` | `The tool has a cache`. Say `is` and `has` |
| Contrast with a view nobody held | `It is a platform rather than a tool`, `not X, but Y` | State what it is. Keep a contrast only when the source makes it |
| Vague link between two things | `in connection with`, `associated with`, `linked to` | Say what the link is: `paid by`, `caused`, `a part of` |
| A cluster of the words models overuse | `key`, `valuable`, `highlight` (as a verb), `landscape`, `quietly`, `steady`, `matters`, `practical`, `clearer`, `dependable`, `prioritize` | One is ordinary. Three in a paragraph is the tell: replace each with the fact it stands for |
| Challenges-and-outlook ending | `Despite these challenges, the project continues to grow` | Cut it. A real problem goes where the document covers it, with its figure |
| Importance claimed through coverage or influence | `featured in several publications`, `has shaped the discussion of`, `is listed in` | Name the publication and what it said, as the source gives it, or cut the claim |
| Intro repeating the heading | `## Export` then `This section explains how to export.` | Delete the intro, or make it add new information |

## Formatting

| Tell | Example | Fix |
|---|---|---|
| Bold scattered through prose | Bold on every key phrase | Bold only UI labels and list-item lead-ins |
| Inline-header bullets as reflex | Every paragraph turned into `- **Topic:** text` | Write a paragraph when the points connect |
| Decorative section numbers | `## 1 Search`, `## 2 Filter` | Plain headings, unless the order is information (then `1.`) |
| Curly quotes in a document that uses straight ones | `“Save”` beside `"Open"` | Use the quote style the document already has |
| A sentence in capitals | `PLEASE READ BEFORE YOU START` | Sentence case |

## Claims and states

| Tell | Fix |
|---|---|
| Hero metric: a big invented number with supporting stats | Only numbers from a source. None? No metric |
| Card trio: content padded or cut to three parallel items | The count comes from the product |
| A promised cause the system can't know (`due to high demand`) | Say what failed and how to recover |
| Invented progress or certainty (`almost done`, `100% accurate`) | Say only what is measured |
| Link text that doesn't stand alone (`click here`, `learn more`) | Name the destination: `Command reference` |
| A sentence assembled from fragments, which breaks in translation | Write complete sentences; keep numbers and names as values |
| An internal code as the message (`Error 0x8004`) | Say what failed and what to do next; the code goes last |
| A disclaimer about what the sources lack (`While specific details are limited`, `not publicly available`, `it likely …`) | Leave the detail out or mark it, as "Missing details" in `SKILL.md` says. Never guess |
| A link, DOI, ISBN, page number or quote the source does not give: a citation written from memory | Cut it, or mark it. Keep only a link the source gives or one you opened |
| A commit message or PR description that assures instead of telling (`Refined for clarity and flow`, `ensured it adheres to the style guide`, `preserved the existing behaviour`) | Say what changed and why |
| Alt text that names the file or starts `Image of` | Say what the image shows. A decorative image gets empty alt text |

## Chat-reply tells (emails, reports and docs too)

| Tell | Example | Fix |
|---|---|---|
| Offer menu | `Would you like me to…? I can also…` | One concrete next step, only if needed |
| Engagement question, as opener or closer | `How does your team track invoices today?`, `Agree?`, `Before you sign, do you know…?` | Open with the point; close on the last fact or the action |
| Moral closer | `Those who wait learn it the hard way.` | Cut it. The last fact is the ending |

## Trade terms (outsider tells)

A generic writer reads trade words in their everyday sense. Check every trade term against `terminology.md` when the project has one, and against the local rules file when it exists.

| Tell | Fix |
|---|---|
| A trade word read in its everyday sense | Use the trade's meaning |
| A trade term translated when the trade keeps it in English | Keep it in English |
| A second-language block translated sentence by sentence from the first | Write each language from the facts |
