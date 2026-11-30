# AIDA: attention, interest, desire, action

Source: E. K. Strong, *The Psychology of Selling and Advertising* (1925), crediting E. St. Elmo Lewis. The copy wins attention, holds interest with the reader's own situation, builds desire with what the product gives them, and ends on one action.

## Contents

- Before writing
- Rules for every type
- A section of a page
- Landing page
- Social post
- Product description

## Before writing

Read the project's `PRODUCT.md`, plus `docs/products.md` and `terminology.md` when they exist. Every claim comes from those files or the brief. When they list the claims you may make and the ones you must never make, follow the lists and use approved phrases word for word (for example "Free for teams of up to five.").

A claim list is the whole of what the copy may say about the product. Take no command, option, file format or requirement from a README or a docs page to fill a section out (`tick today lists the day's tasks`, `needs Python 3.11`). The call to action's own command is the one exception.

With no source file and no facts in the brief, write every product claim as a marker, `_[…]_`, as "Missing details" in `SKILL.md` says.

## Rules for every type

- Every claim, figure and proof line comes from the source. Never invent metrics, clients or testimonials. Leave out a hero metric and any label line above a heading.
- The number of bullets comes from the product, never padded to three.
- Each fact is said once. When the source gives one fact, it fills one slot, and a slot that could only say it again in other words is left out (`It adds CSV import.` then `You can now import a CSV file.`).
- Proof comes only from the evidence PRODUCT.md lists. When it lists none, leave the proof line out.
- Keep the tone confident. Leave out exclamation marks, superlatives and price words unless PRODUCT.md approves them.
- Two languages, when the brief asks for them: write the second block from the facts, not from the first block, so its sentence breaks and word order are its own. Then read it alone: rewrite any sentence that reads as a rendering of the first block (`Giờ làm của bạn ở lại trên máy của bạn`). Write each block natively, with `---` between them. Keep the same structure; the wording may differ. Use PRODUCT.md's own wording for an approved phrase in each language.

## A section of a page

```
## <Product name>                       <!-- official name; add lint-ok if Title Case -->
### <Attention: the headline, the outcome in ≤ 8 words>
<Interest: one sentence on the reader's situation, in their trade's words.>
<Desire: what they can do now. Up to 3 bullets, each "**Capability.** What it gives the reader." Then the proof line, e.g. "Built with working accountants.">
<Action: one call to action that already exists on the site, e.g. a "Request a demo" form. None: _[call to action]_.>
```

- Write the reader's situation as it is ("Before you send a quote, you need to know…"), never as fear ("Don't risk a fine!").

## Landing page

```
# <Attention: the headline, the outcome in ≤ 8 words>
<Interest: one line on what it is, for whom.>
<The call to action.>

## <A capability>            (Desire: one section per capability the source gives)
<What it gives the reader. The proof line, when the source has evidence for this capability.>

<Action: the same call to action, in the same words.>
```

- One call to action on the whole page. No footer links, repository or licence link the source does not give.
- Price words stay in PRODUCT.md's wording (`Free`, never `at no cost`, `costs nothing` or `no charge`). Another way to say the price is a price word.

## Social post (LinkedIn)

```
<Attention: line 1, a plain statement of the news or of the moment the story starts. The feed cuts after about two lines.>

<Interest: what happened, in order, in two or three short paragraphs. No headings, no bold, no bullets unless the items are steps.>

<Desire: what the reader can now do or have. The proof line, when the brief or PRODUCT.md gives evidence.>
<Action: one link or one place to go.>

<Up to 3 hashtags, only if the brief asks for them.>
```

- Two languages means two separate posts, each written natively. A brief that names one language or asks for one post gets one post.
- No question in the first or last line (`Agree?`, `How do you…?`). No moral closer.
- A hashtag names the product or a thing the brief names, such as its feature. It makes no claim the brief lacks (`#OpenSource`, `#Productivity`), and neither does a line written to carry an emoji.
- With no source facts, write about the trade problem only, and leave every product claim as a marker, `_[…]_`. Use no number and no quantity or time claim (`most`, `in minutes`, `three weeks`).

## Product description

```
<Attention: the name, what it is and its main benefit, in one line.>
<Interest: who it is for or where it is used, when the source says.>

- <Desire: one specification per line, in the source's words>

<Limits and care, as the source gives them.>
<Action: the price. How to buy it, only when the source says how. Warranty.>
```

- A specification stays as the source words it: `fits a car cup holder`, never `fits most cup holders`. Add no care tip, material claim or comparison.
- A line the source gives nothing for is left out. The price is never guessed. Where the description will appear is not a way to buy: a request for `our online shop` gives no `Buy it in our online shop` line.
