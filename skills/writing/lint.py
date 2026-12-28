"""Flag mechanical AI tells: banned phrases (AI vocabulary, hedges, chat openers and closers),
unfilled placeholders, chatbot link tracking, em dashes, emoji, Title Case headings, a second
level-1 heading, eyebrow labels, zero-padded section numbers, aphoristic cadence and a sentence
repeated three times. The tells this cannot catch are in SKILL.md.

Usage: python3 lint.py FILE...   (exit 1 if anything is flagged; "-" reads a draft from stdin;
                                  exit 2 if no file is given or a file cannot be read)
       A file that is not .md/.txt (.ts, .astro, .html, ...) is linted on its visible
       text only: quoted strings and text between tags that read as prose.
       python3 lint.py --words MIN-MAX FILE   (also flag a word count outside the range)
       python3 lint.py --self-check
Skipped: code fences, `inline code`, and lines marked <!-- lint-ok --> or {/* lint-ok */}.
Table rows skip only the em-dash check (a dash is a valid empty-cell value).
"""
import re
import sys
from collections import defaultdict

# Literal phrases, matched case-insensitively on word boundaries.
BANNED = [
    # puffery and AI vocabulary (Wikipedia's "Signs of AI writing")
    "pivotal", "crucial", "robust", "seamless", "seamlessly", "powerful", "comprehensive",
    "leverage", "leveraging", "delve", "delves", "delving", "tapestry", "testament",
    "foster", "fosters", "fostering", "intricate", "intricacies", "multifaceted", "nuanced",
    "realm", "interplay", "garner", "garnered", "garnering", "underscore",
    "underscores", "underscored", "vibrant", "nestled", "in the heart of", "groundbreaking",
    "indelible mark", "enduring legacy", "lasting legacy", "deeply rooted", "shed light on",
    "is a reminder", "reflects broader", "distinction matters", "resonate with", "resonates with",
    "has shaped", "have shaped", "media outlets", "profiled in",
    "effortless", "effortlessly", "elevate", "unlock the potential", "unlock your", "unlock new",
    "empower", "empowering", "streamline", "streamlined", "showcasing",
    "additionally", "align with", "aligns with", "bolstered", "deep dive", "meticulous",
    "meticulously", "enhance", "enhances", "enhanced", "enhancing", "showcase", "showcases",
    "valuable insights", "renowned", "diverse array", "exemplifies", "profound", "commitment to excellence", "commitment to quality",
    "natural beauty", "setting the stage", "evolving landscape", "focal point", "turning point",
    "despite these challenges", "faces several challenges",
    "digital presence", "social media presence", "independent coverage", "trade publications",
    # hedging disclaimers (Wikipedia, "Communication intended for the user")
    "based on available information", "specific details are limited", "specific details are scarce",
    "not widely documented", "not widely available", "in the provided sources",
    "more detailed breakdown", "not widely disclosed", "should be presented as",
    "does not by itself establish", "should not be confused with",
    # marketing buzzwords: this skill's own list, stricter than Wikipedia
    "unleash", "harness the power", "leverage the power", "built for the modern",
    "trusted by leading", "trusted by the world", "best-in-class", "world-class",
    "best of breed", "next-generation", "cutting-edge", "industry-leading", "enterprise-grade",
    "mission-critical", "future-proof", "future proof", "world class", "cutting edge", "best in class", "seamless experience", "drive growth", "drive results",
    "drive engagement", "transform your business", "revolutionize", "revolutionizing", "revolutionary",
    "game-changer", "game changer", "game-changing", "game changing", "supercharge",
    # vague attribution, didactic asides, closers, hedges
    "experts say", "experts agree", "experts argue", "industry reports", "observers note", "observers have",
    "some critics argue", "it is important to note", "it's important to note",
    "it is worth noting", "it's worth noting", "it is important to remember", "it's important to remember", "it is worth remembering", "it's worth remembering",
    "in summary", "in conclusion", "to summarize",
    "future outlook", "may potentially", "could potentially", "might potentially",
    "could possibly", "it could be argued",
    # chat-reply tells
    "great question", "i hope this helps", "i hope this email finds you well",
    "i hope this finds you well", "please do not hesitate", "please don't hesitate",
    "feel free to reach out", "let me know if you have any", "happy to help",
    "is there anything else", "as of my last", "as an ai", "as a large language model",
    "you're absolutely right", "would you like me to", "apologies for any inconvenience",
    "carefully reviewed", "please point them out",
    # edit-summary assurances in a commit or PR (Wikipedia, "Edit summaries")
    "clarity and flow", "improved clarity", "improve clarity", "improves clarity",
]
BANNED_RE = re.compile(r"(?<![\w-])(" + "|".join(re.escape(w) for w in BANNED) + r")(?![\w-])", re.I)

# Regex tells: (label, pattern)
PATTERNS = [
    ("puffed significance", re.compile(r"\bplays? an? (vital|crucial|pivotal|significant|key|central) role\b", re.I)),
    ("'serves as' / 'stands as' for 'is'", re.compile(r"\b(serves?|stands?|functions?|operates?) as (an?|the)\b", re.I)),
    ("'-ing' analysis tail", re.compile(r", (highlighting|underscoring|showcasing|ensuring|emphasizing|reflecting|symbolizing|contributing to|cultivating|fostering|encompassing|enhancing)\b", re.I)),
    ("chatbot link tracking", re.compile(r"utm_source=(openai|chatgpt\.com|copilot\.com)|referrer=grok\.com|oaicite", re.I)),
    ("unfilled placeholder", re.compile(r"\bINSERT_\w+|\b20\d\d-xx-xx\b|\bexample\.com/\w", re.I)),
    # case-sensitive, so this skill's own marker `_[your name]_` passes; a link `[Your account](…)` passes too
    ("unfilled placeholder", re.compile(r"\[(?:Your|Insert|Add your) [^\]]+\](?!\()|\bPASTE_\w+_HERE\b|\((?:Add|Insert|Paste) [^)]*\bhere\)|Evidence to be supplied")),
    ("check-before-publishing note", re.compile(r"\b(check|verify|confirm)\b[^.]{0,40}\bbefore publishing\b", re.I)),
    ("footnote return mark", re.compile("↩")),
    ("'theater' framing", re.compile(r"\b(compliance|security|safety|privacy|innovation|productivity|hygiene) theat(er|re)\b", re.I)),
    ("'boasts a'", re.compile(r"\bboasts an?\b", re.I)),
    ("chat opener", re.compile(r"^\s*(certainly|absolutely|of course)!", re.I)),
    ("summary closer 'Overall,'", re.compile(r"(^|[.!?]\s+)Overall,")),
]
CADENCE = [
    re.compile(r"\bNot (?:just |only |merely )?(?:a |an |the )?[\w' -]{1,30}\. (?:It's |It is )?[A-Z][\w' -]{0,30}\."),
    re.compile(r"(?:^|[.!?] )(?:No|Just|Only|Zero) \S+(?: \S+)?\."),
    re.compile(r"\bnot only\b[^.]{1,80}\bbut\b", re.I),
    re.compile(r"\b(?:it's|it is|this is) not (?:just |only )?[^.,;]{1,40}[,;] (?:it's|it is)\b", re.I),
]
EMDASH_RE = re.compile(r"—|\s--\s")
EMOJI_RE = re.compile("[\U0001F1E6-\U0001F1FF\U0001F300-\U0001FAFF\u2139\u20E3\u231A-\u23FF\u25B6\u25C0\u2600-\u2712\u2714-\u2716\u2718-\u27BF\u2B05-\u2B07\u2B1B\u2B1C\u2B50\u2B55]")  # not the plain marks \u2713 and \u2717
HEADING_RE = re.compile(r"^#{1,6}\s+(.*)")
ATTRIBUTION = "🤖 Generated with [Claude Code]"  # the PR attribution line the session prescribes
EYEBROW_RE = re.compile(r"^(\*\*[^*]{1,40}\*\*|[A-Z][A-Z0-9 &/-]{1,40})$")


# shortcut: a list, because one capitalised word cannot be told from a proper name ("Configure Docker")
STOCK_TITLE_RE = re.compile(
    r"(Quick Start|Getting Started|How It Works|Key Features|Project (Layout|Structure)|"
    r"Table of Contents|Next Steps|Installation Guide|User Guide|"
    r"Release Notes|Known Issues|Action Items|Root Causes|Error Handling)$"
)


def title_case(heading):
    """Flag when at least two words after the first pass the length filter and all are capitalised:
    `Export the Month to File` is Title Case, `Migrate from Excel to Stockroom` has a lowercase long word.
    Two-name headings such as `Configure Claude Code` still need `lint-ok`.
    Skips (parenthesised names), "quoted UI text", IDs with digits, short words, ACRONYMS and BrandCaps."""
    heading = re.sub(r"\([^)]*\)|\"[^\"]*\"|“[^”]*”", "", heading)
    words = [w for w in re.findall(r"[^\W\d_][\w'’-]*", heading) if not re.search(r"\d", w)][1:]
    # Words of 3 letters or fewer are skipped: Title Case leaves `the`, `to`, `for` lowercase too.
    cased = [w[0].isupper() for w in words if len(w) > 3 and w[1:] == w[1:].lower()]
    return (len(cased) >= 2 and all(cased)) or bool(STOCK_TITLE_RE.match(heading.strip()))


STRING_RE = re.compile(r"(\"|'|`)((?:\\.|(?!\1).)*?)\1")
TAGTEXT_RE = re.compile(r"(?<!=)>((?:[^<>{}]|\{[^{}<>]*\})+)<(?=[/!A-Za-z])")
WORD_RE = re.compile(r"^[^\W\d_][\w'’]*[,.;:!?)]?$")


def is_prose(s):
    """At least 3 tokens, mostly plain words: keeps copy, drops class lists and code."""
    toks = s.split()
    words = [t for t in toks if WORD_RE.match(t.lstrip("(\"“"))]
    # 0.6: a sentence with a path or a flag in it still counts; a class list or a code line does not.
    return len(words) >= 3 and len(words) >= 0.6 * len(toks)


MARKUP = (".html", ".htm", ".astro", ".vue", ".svelte", ".jsx", ".tsx")
# Source files: only their visible strings are linted. Every other file (.md, .mdx, .rst, .txt,
# COMMIT_EDITMSG, a README with no extension) is a document and is linted whole.
SOURCE = MARKUP + (".py", ".js", ".mjs", ".cjs", ".ts", ".css", ".scss", ".json", ".yaml", ".yml", ".toml",
                   ".go", ".rs", ".rb", ".php", ".java", ".kt", ".swift", ".c", ".h", ".cpp", ".cs", ".sh", ".sql", ".xml")


def visible_text(src, markup=False):
    """Keep each line's prose strings (and tag text in markup), same line numbers, nothing else.
    shortcut: regex, not a parser; copy built from fragments at runtime slips through."""
    # Blank any line carrying lint-ok before comments are removed, keeping line numbers intact.
    src = "\n".join("" if ("<!-- lint-ok -->" in l or "{/* lint-ok */}" in l) else l for l in src.splitlines())
    blank = lambda m: "\n" * m.group(0).count("\n")  # keep line numbers
    src = re.sub(r"/\*.*?\*/|<!--.*?-->", blank, src, flags=re.S)
    lines = src.splitlines()
    cleaned, parts = [], [[] for _ in lines]
    for i, line in enumerate(lines):
        if line.lstrip().startswith(("//", "*", "#")):
            cleaned.append("")
            continue
        line = re.sub(r"\s//\s.*$", "", line)  # trailing comment; '://' in URLs has no space before
        cleaned.append(line)
        parts[i].extend(m.group(2) for m in STRING_RE.finditer(line))
    if markup:
        whole = "\n".join(cleaned)
        for m in TAGTEXT_RE.finditer(whole):
            raw = m.group(1)
            text = " ".join(re.sub(r"\{[^{}<>]*\}", " ", raw).split())
            if text:
                raw_no_expr = re.sub(r"\{[^{}<>]*\}", lambda x: re.sub(r"[^\n]", " ", x.group(0)), raw)
                start = m.start(1) + (len(raw_no_expr) - len(raw_no_expr.lstrip()))
                parts[whole.count("\n", 0, start)].append(text)
    return "\n".join("  ".join(p.strip() for p in row if is_prose(p)) for row in parts)


def word_check(text, lo, hi):
    """One problem line when the draft's word count is outside lo..hi, else nothing."""
    # count prose only: fences, comments, table rules, list and heading markers are not words
    text = re.sub(r"(?ms)^\s*(```|~~~).*?^\s*\1\s*$|<!--.*?-->", " ", text)
    n = len([w for w in text.split() if re.search(r"\w", w) and not re.fullmatch(r"\d+\.|[|:-]+", w)])
    return [] if lo <= n <= hi else [f"{n} words, the request needs {lo} to {hi}"]


def lint(text, document=True):
    """document=False (source copy): skip the repetition check; i18n keys repeat by design."""
    problems, fenced = [], False
    cadence_hits, sentences = [], defaultdict(list)
    prose_lines = []  # (line number, prose) for every checked line
    h1 = 0
    for n, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
            prose_lines.append((n, "`"))  # a fence stands between a bold line and a heading: no eyebrow
            continue
        if fenced or "<!-- lint-ok -->" in line or "{/* lint-ok */}" in line or line.startswith(ATTRIBUTION):
            continue
        prose = re.sub(r"`[^`]*`|<!--.*?-->", "", line)  # code and comments are not prose
        prose_lines.append((n, prose))
        no_urls = re.sub(r"\]\([^)]*\)|https?://\S+", " ", prose)
        for m in BANNED_RE.finditer(no_urls):
            problems.append(f"{n}: banned phrase '{m.group(1)}'")
        for label, rx in PATTERNS:
            if rx.search(prose):
                problems.append(f"{n}: {label}")
        table = prose.lstrip().startswith("|")
        if not table and EMDASH_RE.search(prose):
            problems.append(f"{n}: em dash in prose, use a comma, colon, period or parentheses")
        if EMOJI_RE.search(prose):
            problems.append(f"{n}: emoji")
        h = HEADING_RE.match(prose)
        if h and prose.startswith("# "):
            h1 += 1
            if h1 == 2:
                problems.append(f"{n}: second level-1 heading, use one title and ## below it")
        if h:
            if title_case(h.group(1)):
                problems.append(f"{n}: Title Case heading, use sentence case")
            if re.match(r"0\d\b", h.group(1)):
                problems.append(f"{n}: numbered section label, use a plain heading")
            continue
        if table:
            continue
        cadence_hits += [n for rx in CADENCE for _ in rx.finditer(prose)]
        if re.match(r"\s*\d+\.\s", prose):
            continue  # parallel numbered steps may repeat (one per platform)
        for s in re.split(r"(?<=[.!?])\s+", prose.strip(" -*>")):
            key = re.sub(r"\W+", " ", s).strip().lower()
            if len(key.split()) >= 6:  # under 6 words ("Click Save.", "You see the list.") a line repeats by design
                sentences[key].append(n)
    # eyebrow: a short bold or CAPS line directly above a heading.
    # 40 characters and 4 words bound a label; anything longer is a sentence.
    for i, (n, prose) in enumerate(prose_lines[:-1]):
        nxt = next((p for _, p in prose_lines[i + 1:] if p.strip()), "")
        if EYEBROW_RE.match(prose.strip()) and len(prose.split()) <= 4 and HEADING_RE.match(nxt):
            problems.append(f"{n}: eyebrow label above a heading, delete it")
    # Three is this skill's own threshold for cadence and repetition: one or two
    # occur in ordinary prose, three is the pattern.
    if len(cadence_hits) >= 3:
        problems.append(f"{cadence_hits[0]}: aphoristic cadence on lines {cadence_hits}, write ordinary sentences")
    for ns in sentences.values():
        if document and len(ns) >= 3:
            problems.append(f"{ns[0]}: same sentence {len(ns)} times (lines {ns}), say it once")
    return sorted(dict.fromkeys(problems), key=lambda p: int(p.split(":")[0]))


def self_check():
    ok = lambda t: lint(t) == []
    hit = lambda t, word: any(word.lower() in p.lower() for p in lint(t))
    assert lint("We leverage a robust stack.") == ["1: banned phrase 'leverage'", "1: banned phrase 'robust'"]
    assert ok("Run `simply --robust` now.") and ok("```\nrobust\n```") and ok("A non-robust word")
    assert lint("Done ✅") == ["1: emoji"] and ok("press ✓ to save")
    assert ok("🤖 Generated with [Claude Code](https://claude.com/claude-code)") and hit("🤖 Done", "emoji")
    assert lint("## Quick Start Guide") == ["1: Title Case heading, use sentence case"]
    assert ok("## Quick start with Tick") and ok("## Use the API key")
    assert ok("# Set up the Gmail signature (NorthStar)") and ok("## S1 Quick guide (Diátaxis tutorial)")
    assert ok("### Team & Project Status Report <!-- lint-ok -->")
    # Wikipedia's signs: vocabulary, copula, -ing tail, disclaimers, placeholders, link tracking
    assert hit("Additionally, it aligns with the plan.", "additionally") and hit("It aligns with the plan.", "aligns with")
    assert hit("The cache functions as a buffer.", "serves as") and ok("The cache functions as designed.")
    assert hit("Sales rose, contributing to growth.", "-ing") and ok("He is contributing to the repo.")
    assert hit("Based on available information, it works.", "based on available information")
    assert hit("See https://a.org/x?utm_source=chatgpt.com", "link tracking") and ok("See https://a.org/x?utm_source=news")
    assert hit("Retrieved 2026-xx-xx.", "placeholder") and hit("Go to INSERT_URL_HERE.", "placeholder") and hit("See example.com/source1.", "placeholder") and ok("See example.com.")
    # buzzwords, chat tells
    assert hit("Dear [Your Name],", "placeholder") and hit("See PASTE_URL_HERE.", "placeholder")
    assert ok("Regards, _[your name]_") and ok("Open [Your account](https://a.org/me).")
    assert hit("Experts argue it works.", "experts argue") and hit("It has a social media presence.", "social media presence")
    assert hit("It's important to remember the date.", "important to remember") and hit("It got independent coverage.", "independent coverage")
    assert ok("~~~\nrobust\n~~~") and ok("Done. <!-- robust -->")
    assert hit("Harness the power of data.", "harness the power") and hit("A world-class tool", "world-class")
    assert ok("Save it to Google Drive.") and hit("It will drive growth.", "drive growth")
    assert hit("This plays a vital role.", "puffed significance") and hit("The PDF serves as a record.", "serves as")
    assert hit("It ran, highlighting the gap.", "-ing") and hit("It is compliance theater.", "theater")
    assert hit("Certainly! Here it is.", "chat opener") and hit("I hope this helps.", "i hope this helps")
    # em dash: prose fails, table cell value passes
    assert hit("The fix is simple — add a timeout.", "em dash") and hit("# Audit — repo", "em dash")
    assert ok("| Manager | — |") and ok("Pages 1–2.")
    # cadence: the pattern (3+) is the tell, one is fine
    assert ok("Not a feature. A platform.")
    assert hit("Not a feature. A platform.\nOne click. No setup.\nJust results.", "cadence")
    assert ok("No data is saved. Only the unsaved Search covers a name. Just run it now please.")
    # eyebrow, numbered labels, repetition
    assert hit("**WHY NOW**\n## Check before you send", "eyebrow") and ok("You need:\n## Step 1")
    assert hit("## 01 Search", "numbered") and ok("## 1. Context")
    # source files: visible copy only
    assert hit(visible_text("const t = 'Save the file — then close.';"), "em dash")
    assert ok(visible_text('<div className="rounded-md border px-3 py-2 text-sm">'))
    assert hit(visible_text("<p>We harness the power of data</p>", markup=True), "harness")
    assert ok(visible_text('proof: null, // TODO: "Built by real teams and operators."'))
    assert ok(visible_text(" * <script> in the shell, the CSP — no inline code", markup=True))
    assert ok(visible_text("/*\n  <script> where the site's own CSP — script-src 'self'\n*/\nx = 1"))
    assert lint(visible_text("/*\n*/\nt = 'One — two three four';")) == ["3: em dash in prose, use a comma, colon, period or parentheses"]
    assert ok(visible_text("import { x } from 'astro:content'; // robust"))
    rep = "The signed contract is attached again here.\n"
    assert hit(rep * 3, "same sentence") and ok(rep * 2)
    assert ok("3. Open a new terminal and try it:\n" * 3)
    assert ok("| `reset_locks` | Unlock every locked-out sign-in. |") and hit("Unlock your potential.", "unlock your")
    assert ok('## macOS says "Tick.app" Not Opened')
    assert hit("## Getting Started", "Title Case") and ok("## Getting started") and ok("## Configure Docker")
    assert ok("# Handover: Stockroom rollout, cover 1 to 12 Dec 2026, for Binh") and hit("## Export the Month to File", "Title Case")
    assert hit("Shipped ✔", "emoji") and hit("Flag 🇺🇸", "emoji") and ok("Problem → Outcome · done…")
    assert hit("The table serves as the register.", "serves as") and ok("We went to the movie theater.")
    assert hit("A future proof design", "future proof") and ok("The npm ecosystem is large.")
    assert hit("Would you like me to add a table?", "would you like me to") and hit("Wake up ⏰", "emoji") and hit("Step 1️⃣", "emoji")
    assert ok("**Example**\n```\nx\n```\n## Next step") and hit("**WHY NOW**\n\n## Check it", "eyebrow")
    assert word_check("- a\n- b\n\n| x | y |\n|---|---|\n```\ncode here\n```\n", 4, 4) == []
    assert not "COMMIT_EDITMSG".lower().endswith(SOURCE) and "a.PY".lower().endswith(SOURCE) and not "page.mdx".endswith(SOURCE)
    # gap signs added from Wikipedia: hedges, clerk tone, edit-summary words, placeholders, headings
    assert hit("It should not be confused with X.", "confused") and hit("This does not by itself establish it.", "establish")
    assert hit("Apologies for any inconvenience.", "inconvenience") and hit("Refined for clarity and flow.", "clarity and flow")
    assert hit("Link: (Add your channel URL here)", "placeholder") and ok("Run it (add `--yes` to skip).")
    assert ok("Check the totals before submitting the form.") and ok("Passwords should be treated as secrets.")
    assert ok("Click Notes (Add a note for the driver).")
    assert hit("Verify the dates before publishing.", "check-before") and hit("Its enduring legacy", "enduring legacy")
    assert ok("After enduring two outages, we moved hosts.") and ok("Thank you for your commitment to the 3 Dec date.")
    assert hit("Our commitment to excellence.", "commitment to excellence")
    assert hit("# One\n# Two", "level-1") and ok("# One\n## Two\n```\n# comment\n```")
    assert ok("Run it in order to test.") and ok("Notably, it ran.")
    assert word_check("one two three", 2, 4) == [] and word_check("one", 2, 4) == ["1 words, the request needs 2 to 4"]
    # multiline/JSX tag text, dedup, link targets, MDX lint-ok, Title Case refinement
    assert lint(visible_text("<p>\n  We harness the power of data\n</p>", markup=True)) == ["2: banned phrase 'harness the power'"]
    assert lint(visible_text("<p>We leverage {n} robust tools</p>", markup=True)) == ["1: banned phrase 'leverage'", "1: banned phrase 'robust'"]
    assert lint(visible_text("<p>It's a robust tool that's fast</p>", markup=True)) == ["1: banned phrase 'robust'"]
    assert ok(visible_text("const f = (a) =>\n  a robust thing that is here;\nreturn <p>Hi</p>", markup=True))
    assert ok(visible_text("if (a > b) {\n return the robust value now\n}\nx < y", markup=True))
    assert ok("[the docs](https://docs.acme.io/enhanced/setup)") and ok("See https://docs.acme.io/enhanced/setup")
    assert hit("[x](https://a.org/?utm_source=chatgpt.com)", "link tracking")
    assert hit("## Error Handling", "Title Case") and ok("## Migrate from Excel to Stockroom")
    assert ok("robust {/* lint-ok */}") and "Page.TSX".lower().endswith(MARKUP)
    assert ok(visible_text("<p>Our robust tool is here</p> <!-- lint-ok -->", markup=True))
    assert ok(visible_text("<p>Our robust tool is here</p> {/* lint-ok */}", markup=True))
    assert lint(visible_text("<p>Our robust tool is here</p> <!-- lint-ok -->\n<p>Our robust tool is here</p>", markup=True)) == ["2: banned phrase 'robust'"]
    assert lint(visible_text("<p>Our robust tool is here</p> {/* lint-ok */}\n<p>Our robust tool is here</p>", markup=True)) == ["2: banned phrase 'robust'"]
    print("self-check ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-check"]:
        self_check()
        sys.exit(0)
    if not sys.argv[1:]:
        print("usage: python3 lint.py FILE...   (- reads stdin)", file=sys.stderr)
        sys.exit(2)
    bad, args, words = 0, sys.argv[1:], None
    if args[0] == "--words":
        try:
            words = tuple(int(x) for x in args[1].split("-"))
            assert len(words) == 2 and words[0] <= words[1] and args[2:]
        except (IndexError, ValueError, AssertionError):
            print("usage: python3 lint.py --words MIN-MAX FILE...", file=sys.stderr)
            sys.exit(2)
        args = args[2:]
    for path in args:
        try:
            text = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
        except (OSError, UnicodeDecodeError) as e:
            print(f"{path}: cannot read: {getattr(e, 'strerror', None) or 'not UTF-8 text'}", file=sys.stderr)
            sys.exit(2)
        document = path == "-" or not path.lower().endswith(SOURCE)
        if not document:
            text = visible_text(text, markup=path.lower().endswith(MARKUP))
        for p in lint(text, document) + (word_check(text, *words) if words else []):
            print(f"{path}:{p}")
            bad += 1
    sys.exit(1 if bad else 0)
