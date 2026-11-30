# AIDA: attention, interest, desire, action

Source: E. K. Strong, *The Psychology of Selling and Advertising* (1925), crediting E. St. Elmo Lewis. The copy wins attention, holds interest with the reader's own situation, builds desire with what the product gives them, and ends on one action.

## Contents

- Before writing
- Rules for every type
- A section of a page
- Landing page
- Social post (LinkedIn)
- Product description

## Before writing

Read the project's product facts, when it has them: `PRODUCT.md`, `docs/products.md` and `terminology.md`. Every claim comes from those files or the request. When they list the claims you may make and the ones you must never make, follow the lists and use approved phrases word for word (for example "Free for teams of up to five.").

A claim list is the whole of what the copy may say about the product. Take no command, option, file format or requirement from a README or a docs page to fill a section out (`tick today lists the day's tasks`, `needs Python 3.11`). The call to action's own command is the one exception.

With no source file and no facts in the request, write every product claim as a marker, `_[…]_`, as "Missing details" in `SKILL.md` says.

## Rules for every type

- Every claim, figure and proof line comes from the source. Never invent metrics, clients or testimonials. Leave out a hero metric and any label line above a heading.
- The number of bullets comes from the product, never padded to three.
- All four steps appear, in the order attention, interest, desire, action. Each fact is said once: a step that could only say an earlier fact again in other words (`It adds CSV import.` then `You can now import a CSV file.`) is written as a marker, `_[…]_`, as "Missing details" in `SKILL.md` says. A step is never dropped and never filled by repetition.
- Proof comes only from the evidence the source lists. When it lists none, leave the proof line out.
- Keep the tone confident. Leave out exclamation marks, superlatives, and any price word the source does not give.
- Two languages, when the request asks for them: write the second block from the facts, not from the first block, so its sentence breaks and word order are its own. Then read it alone: rewrite any sentence that reads as a rendering of the first block (`Giờ làm của bạn ở lại trên máy của bạn`). Write each block natively, with `---` between them. Keep the same structure; the wording may differ. Use PRODUCT.md's own wording for an approved phrase in each language.

## A section of a page

```
## <Product name>                       <!-- official name; add lint-ok if Title Case -->
### <Attention: the headline, which is the outcome>
<Interest: one sentence on the reader's situation, in their trade's words.>
<Desire: what they can do now. One bullet per capability the source gives, each "**Capability.** What it gives the reader." Then the proof line, e.g. "Built with working accountants.">
<Action: one call to action that already exists on the site, e.g. a "Request a demo" form. None: _[call to action]_.>
```

- Write the reader's situation as it is ("Before you send a quote, you need to know…"), never as fear ("Don't risk a fine!").

## Landing page

```
# <Attention: the headline, which is the outcome>
<Interest: one line on what it is, for whom.>

## <A capability>            (Desire: one section per capability the source gives)
<What it gives the reader. The proof line, when the source has evidence for this capability.>

<Action: one call to action.>
```

- One call to action on the whole page, after the last capability. No footer links, repository or licence link the source does not give.
- Price words stay in PRODUCT.md's wording (`Free`, never `at no cost`, `costs nothing` or `no charge`). Another way to say the price is a price word.

## Social post (LinkedIn)

```
<Attention: line 1, a plain statement of the news or of the moment the story starts.>

<Interest: what happened, in order, in short paragraphs. No headings, no bold, no bullets unless the items are steps.>

<Desire: what the reader can now do or have. The proof line, when the request or PRODUCT.md gives evidence.>
<Action: one link or one place to go.>

<Hashtags, only if the request asks for them.>
```

- Two languages means two separate posts, each written natively. A request that names one language or asks for one post gets one post.
- No question in the first or last line (`Agree?`, `How do you…?`). No moral closer.
- A hashtag names the product or a thing the request names, such as its feature. It makes no claim the request lacks (`#OpenSource`, `#Productivity`), and neither does a line written to carry an emoji.
- With no source facts, write about the trade problem only, and leave every product claim as a marker, `_[…]_`. Use no number and no quantity or time claim (`most`, `in minutes`, `three weeks`).

## Product description

```
<Attention and interest: the name, what it is and its main benefit, in one line. Who it is for or where it is used, on a second line when the source says.>

- <Desire: one specification per line, in the source's words>

<Limits and care, as the source gives them.>
<Action: the price. How to buy it, only when the source says how. Warranty.>
```

- A specification stays as the source words it: `fits a car cup holder`, never `fits most cup holders`. Add no care tip, material claim or comparison.
- A specification, limit, care or warranty line the source gives nothing for is left out. The price is never guessed: with none in the source, write `_[price]_`, so the action step stays. Where the description will appear is not a way to buy: a request for `our online shop` gives no `Buy it in our online shop` line.
