#!/usr/bin/env python3
"""Turn the codebook in source/ into the pages that Zensical builds.

    python3 make_pages.py        write docs/en and docs/bn, and both navigation menus

Edit the Markdown in source/, never the files in docs/: they are written again on every run.
The wording is not changed here. This script only decides which page a section appears on.
"""

import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
IDS = ["LL", "NC", "SM", "FP", "EM", "FW", "DO", "TE", "OTHER", "NONE"]
# What comes first beside each label. Only an order for the reader: it adds no rule.
TIES = {
    "LL": ["4.1", "4.3"], "NC": ["4.1", "4.7", "4.9"], "SM": ["4.1", "4.4"],
    "FP": ["4.2", "4.3", "4.4"], "EM": ["4.3"], "FW": ["4.2", "4.5", "4.7"],
    "DO": ["4.4", "4.8", "4.1"], "TE": ["4.5"], "OTHER": ["4.6", "4.8", "4.9"],
    "NONE": ["4.6"],
}
RULES = {
    "LL": ["2.8", "2.9", "2.11"], "NC": ["2.2", "2.8", "2.9", "2.10", "2.11"],
    "SM": ["2.8"], "FP": [], "EM": [], "FW": [], "DO": ["2.9"], "TE": ["2.1"],
    "OTHER": ["2.10", "2.11"], "NONE": ["2.8", "2.10", "2.11"],
}
GROUPS = [["2.1", "2.2"], ["2.8", "2.9"], ["2.5", "2.6", "2.10", "2.11"],
          ["2.3", "2.4", "2.7"], ["2.13"], ["2.12"]]
# Fields annotators never use: shown under About, not beside the label.
HIDDEN = ("ID:", "SemEval parent", "One-sentence definition", "Parents of the 13", "১৩টা নামের parent")
EXCLUDES = ("Excludes", "কখন এই label দেবেন না")
TOGETHER = ("Often co-occurs", "যেসব label-এর সঙ্গে প্রায়ই আসে")
DIGITS = str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789")
VERSION = re.compile(r" \(v0\.\d\)$")
# The page that holds each main section. Sections 2.x and 4.x also open beside a label.
PLACE = {"1": "learn.md#s1", "2": "learn.md", "3": "label/index.md#labels", "4": "tie-breakers.md",
         "5": "cues.md", "6": "image-text.md", "7": "label/index.md#s7",
         "A": "about/glossary.md", "B": "about/references.md"}

T = {
    "en": {
        "name": "CampNet codebook", "home": "Home", "start": "What are you unsure about?",
        "title": "How does a post try to persuade?",
        "lead": "This codebook is the guide for labelling propaganda techniques in Bangla social media posts, in both text and images. It explains when each label applies and what counts as evidence.",
        "sub": "We label how a post persuades. We do not judge whether its claims are true or its stance is right.",
        "note": "Version 1, draft. Supervisor review is pending. Based on SemEval-2024 Task 4.",
        "learn": ("Learn", "Start here. The purpose and the general rules, read once."),
        "label": ("Label a post", "Keep open while working. Each technique, with its tie-breakers and rules beside it."),
        "fix": ("Fix image text", "How to correct the machine-read text of an image before labelling."),
        "about": ("About", "Paper definitions, glossary and references."),
        "join": ("Join us", "We are looking for annotators. See who can apply and how."),
        "labels": "The labels", "compare": "Compare two labels", "ties": "Tie-breakers", "cues": "Cue list",
        "glossary": "Glossary", "references": "References",
        "doubts": [
            ("I am torn between two labels", "Pick the two and see what separates them.", "compare/index.md"),
            ("I have a label in mind", "Open it and check your evidence against it.", "#labels"),
            ("I don't know where to start", "Follow the decision flow.", "#s7"),
            ("They are someone else's words", "Quotes, news cards and reported speech.", "learn.md#s2-8"),
            ("It is a joke or sarcasm", "Label what the irony serves.", "learn.md#s2-9"),
            ("It is a threat or an insult", "When to tick abuse/threat, and when it is also a technique.", "learn.md#s2-10"),
            ("The evidence is in the image", "What counts, what does not, and where to draw the box.", "learn.md#s2-13"),
            ("It needs the text and the image together", "The cover test for cross-modal.", "learn.md#s2-1"),
            ("Nothing fits", "OTHER or NONE?", "compare/OTHER-NONE.md"),
        ],
        "torn": "Torn between {a} and", "for": "For {a}", "others": "Other tie-breakers", "or": "{a} or {b}?",
        "groups": ["What do I mark, and how much?", "Whose words are these, and what do they mean?",
                   "Does this count at all?", "Which boxes do I tick for the post?",
                   "How do I read and mark an image?", "AI tools and web search"],
        "says": "What the codebook says",
        "own": "The codebook has a tie-breaker for this pair.",
        "lines": "No tie-breaker of its own. What the \"Excludes\" lists say:",
        "near": "Not made for this pair, but these tests mention both labels:",
        "none": "The codebook has no rule for this pair. Compare the two definitions; if you still cannot decide, tick Unsure and add a note.",
        "both": "{a} and {b} each list the other under \"Often co-occurs with\".",
        "one": "{a} lists {b} under \"Often co-occurs with\".",
        "pick": "Choose the two labels you are torn between.", "full": "Open {a}",
        "divider": "Move the divider", "rules": "Rules", "search": "Search", "close": "Close",
        "facts": ["Facts for the paper", "ID", "SemEval parent", "One-sentence definition"],
        "strip": "Labels", "stuck": "Stuck?",
    },
    "bn": {
        "name": "CampNet codebook", "home": "Home", "start": "কোথায় আটকে গেছেন?",
        "title": "একটা post কীভাবে persuade করে?",
        "lead": "বাংলা social media post-এর text আর ছবিতে propaganda technique চিনে label করার guide এটা। কোন label কখন দেবেন আর কোনটা evidence, সব এখানে পাবেন।",
        "sub": "Post-টা কীভাবে persuade করছে, আমরা শুধু সেটাই label করি। Claim সত্য কি না বা stance ঠিক কি না, তা judge করি না।",
        "note": "Version 1, draft। Supervisor review বাকি। SemEval-2024 Task 4-এর ওপর ভিত্তি করে তৈরি।",
        "learn": ("আগে শিখুন", "এখান থেকে শুরু করুন। উদ্দেশ্য আর general rules, একবার পুরোটা পড়ুন।"),
        "label": ("Post label করুন", "কাজের সময় খোলা রাখুন। প্রতিটি technique-এর পাশেই তার tie-breaker আর rules।"),
        "fix": ("ছবির text ঠিক করুন", "Label করার আগে ছবির OCR text কীভাবে ঠিক করবেন।"),
        "about": ("About", "Paper-এর জন্য তথ্য, glossary আর reference।"),
        "join": ("যোগ দিন", "আমরা annotator খুঁজছি। কারা apply করতে পারবেন আর কীভাবে, দেখে নিন।"),
        "labels": "Label-গুলো", "compare": "দুটো label মিলিয়ে দেখুন", "ties": "Tie-breaker", "cues": "Cue list",
        "glossary": "Glossary", "references": "References",
        "doubts": [
            ("দুটো label-এর মধ্যে দ্বিধায় আছি", "দুটো বেছে নিন, পার্থক্যটা পাশাপাশি দেখুন।", "compare/index.md"),
            ("একটা label মাথায় আছে", "Label-টা খুলে evidence মিলিয়ে নিন।", "#labels"),
            ("কোথা থেকে শুরু করব বুঝতে পারছি না", "Decision flow ধরে এগোন।", "#s7"),
            ("কথাটা অন্য কারো", "Quote, news card আর report করা কথা।", "learn.md#s2-8"),
            ("কথাটা ঠাট্টা বা sarcasm", "Irony যে technique-এর কাজ করছে, সেটা label করুন।", "learn.md#s2-9"),
            ("এটা threat বা গালাগাল", "কখন abuse/threat tick দেবেন, আর কখন এটা technique-ও।", "learn.md#s2-10"),
            ("Evidence ছবিতে", "কোনটা ধরা হবে, কোনটা হবে না, আর box কোথায় আঁকবেন।", "learn.md#s2-13"),
            ("Text আর ছবি একসঙ্গে না দেখলে বোঝা যায় না", "Cross-modal কি না, ঢেকে দেখার test।", "learn.md#s2-1"),
            ("কোনো label মেলে না", "OTHER, নাকি NONE?", "compare/OTHER-NONE.md"),
        ],
        "torn": "{a}, নাকি", "for": "এই label-এর জন্য: {a}", "others": "বাকি tie-breaker", "or": "{a}, নাকি {b}?",
        "groups": ["কী mark করবেন, কতটুকু?", "কথাটা কার, আর আসলে কী বোঝাচ্ছে?", "এটা কি আদৌ ধরা হবে?",
                   "Post-এর জন্য কোন কোন tick দেবেন?", "ছবি কীভাবে পড়বেন আর mark করবেন?", "AI tool ও web search"],
        "says": "Codebook যা বলে",
        "own": "এই দুটোর জন্য codebook-এ tie-breaker আছে।",
        "lines": "এই দুটোর জন্য আলাদা tie-breaker নেই। \"কখন এই label দেবেন না\" অংশে যা আছে:",
        "near": "এই test-গুলো ঠিক এই দুটোর জন্য নয়, তবে দুটো label-এর কথাই আছে:",
        "none": "এই দুটো label নিয়ে codebook-এ আলাদা rule নেই। দুটোর definition মিলিয়ে দেখুন। তারপরও ঠিক করতে না পারলে Unsure tick দিয়ে একটা note লিখুন।",
        "both": "{a} আর {b}, দুটোর page-এই \"যেসব label-এর সঙ্গে প্রায়ই আসে\" অংশে অন্যটার নাম আছে।",
        "one": "{a}-এর page-এ \"যেসব label-এর সঙ্গে প্রায়ই আসে\" অংশে {b}-এর নাম আছে।",
        "pick": "যে দুটো label নিয়ে দ্বিধা, সে দুটো বেছে নিন।", "full": "{a} খুলুন",
        "divider": "মাঝের দাগটা সরান", "rules": "Rules", "search": "খুঁজুন", "close": "বন্ধ করুন",
        "facts": ["Paper-এর জন্য তথ্য", "ID", "SemEval parent"],
        "strip": "Label", "stuck": "আটকে গেছেন?",
    },
}


def slug(num: str) -> str:
    return "s" + num.translate(DIGITS).replace(".", "-")


def number(head: str) -> str:
    m = re.match(r"(?:Appendix )?([0-9]+(?:\.[0-9]+)?|[AB])\b", head.translate(DIGITS))
    return m[1] if m else ""


class Page:
    """Converts source lines for one page: list indents, heading anchors and "Section" links."""

    def __init__(self, path: str, beside: bool = False):
        self.path, self.up = path, "../" * path.count("/")
        self.beside = beside  # beside a label, link only to what opens there

    def link(self, m: re.Match[str]) -> str:
        num = m[2].translate(DIGITS)
        main = num.split(".")[0]
        if "." in num:
            if self.beside and main in "24":
                return f"[{m[0]}](#{slug(num)})"
            target = {"2": "learn.md", "4": "tie-breakers.md"}[main] + "#" + slug(num)
        else:
            target = PLACE[main]
        if self.beside and main not in "245":
            return m[0]
        page, _, anchor = target.partition("#")
        if page == self.path:
            return f"[{m[0]}](#{anchor or slug(num)})"
        return f"[{m[0]}]({self.up}{target})"

    def text(self, line: str) -> str:
        parts = re.split(r"(`[^`]+`)", line)
        for i in range(0, len(parts), 2):
            part = parts[i].replace("<", "&lt;")
            part = re.sub(r"(Sections? )([0-9০-৯]+(?:\.[0-9০-৯]+)?)", self.link, part)
            parts[i] = re.sub(r"(Appendix )([AB])\b", self.link, part)
        return "".join(parts)

    def md(self, lines: list[str], shift: int = 0, ids: bool = True) -> str:
        out: list[str] = []
        stack: list[int] = []
        kinds: dict[int, bool] = {}  # indent -> is the list there numbered?
        table = False
        for line in lines:
            if not line.strip():
                table = False
                continue
            item = re.match(r"^( *)(-|\d+\.) +(.*)$", line)
            if line.startswith("|"):
                if not table:
                    out.append("")
                    stack, table = [], True
                out.append(self.text(line))
                continue
            table = False
            if item:
                depth = len(item[1])
                if stack and stack[-1] > depth:
                    out.append("")  # back from an inner list
                while stack and stack[-1] > depth:
                    stack.pop()
                numbers = item[2] != "-"
                if not stack or (stack[-1] == depth and kinds[depth] != numbers):
                    out.append("")  # a bullet list right after a numbered one is a new list
                if not stack or stack[-1] < depth:
                    stack.append(depth)
                kinds[depth] = numbers
                pad = "    " * (len(stack) - 1)
                out.append(f"{pad}{item[2]:<3} {self.text(item[3])}")
            elif stack and line.startswith("  "):
                out += ["", "    " * len(stack) + self.text(line.strip()), ""]
            else:
                stack = []
                head = re.match(r"^(#+) (.*)$", line)
                if head:
                    num, title = number(head[2]), VERSION.sub("", head[2])
                    anchor = f" {{ #{slug(num)} }}" if num and ids else ""
                    out += ["", "#" * min(6, len(head[1]) + shift) + f" {title}{anchor}", ""]
                else:
                    out += ["", self.text(line), ""]
        return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip() + "\n"


def sections(path: Path) -> tuple[list[str], list[tuple[str, list[str]]]]:
    """Text before the first ### heading, then (heading, lines) for each one."""
    intro: list[str] = []
    found: list[tuple[str, list[str]]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("### "):
            found.append((line[4:], []))
        elif found:
            found[-1][1].append(line)
        elif not line.startswith("#"):
            intro.append(line)
    return intro, found


def numbered(path: Path) -> dict[str, tuple[str, list[str]]]:
    return {number(h): (VERSION.sub("", h), lines) for h, lines in sections(path)[1]}


def fields(lines: list[str]) -> list[tuple[str, str, list[str]]]:
    """One label block as (field name, text beside the name, lines under it)."""
    found: list[list[str]] = []
    for line in lines:
        if line.startswith("- "):
            found.append([line])
        elif found and line.strip():
            found[-1].append(line)
    result = []
    for field in found:
        m = re.match(r"- \*\*(.+?)\*\*:? *(.*)$", field[0])
        if not m:
            sys.exit(f"Field without a bold name: {field[0][:60]}")
        result.append((m[1], m[2], [ln[2:] if ln.startswith("  ") else ln for ln in field[1:]]))
    return result


def has(text: str, tid: str) -> bool:
    return re.search(rf"(?<![A-Za-z]){tid}(?![A-Za-z])", text) is not None


def pair(a: str, b: str) -> str:
    return "-".join(sorted((a, b), key=IDS.index))


def language(lang: str) -> list[str]:
    t, src, docs = T[lang], HERE / "source" / lang, HERE / "docs" / lang
    shutil.rmtree(docs, ignore_errors=True)
    shutil.copytree(HERE / "web" / "assets", docs / "assets")
    ties, rules = numbered(src / "4-tie-breakers.md"), numbered(src / "2-rules.md")
    if sorted(n for g in GROUPS for n in g) != sorted(rules):
        sys.exit("GROUPS does not cover every rule in Section 2")
    label_intro, blocks = sections(src / "3-labels.md")
    labels = {h.split(" ")[0]: (h.split("(", 1)[1].rstrip(")"), fields(ln))
              for h, ln in blocks if h.split(" ")[0] in IDS}
    if list(labels) != IDS:
        sys.exit(f"{lang}: labels found: {list(labels)}")
    short = {i: labels[i][0].split(";")[0] for i in IDS}

    def write(path: str, title: str, body: str, hide: str = "") -> None:
        meta = f'---\ntitle: "{title}"\n' + (f"hide: [{hide}]\n" if hide else "") + "---\n\n"
        file = docs / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(meta + body.strip() + "\n", encoding="utf-8")

    def lines_of(name: str, base: Path = src) -> list[str]:
        return [ln for ln in (base / f"{name}.md").read_text(encoding="utf-8").splitlines()
                if not ln.startswith("# ")]

    def go(rows: list[tuple[str, str, str]]) -> str:
        """A plain list of choices: what it is, and what you get."""
        items = "\n".join(f"-   [**{a}** <span>{b}</span>]({c})" for a, b, c in rows)
        return f'<div class="cb-go" markdown>\n\n{items}\n\n</div>\n'

    def label_list(prefix: str) -> str:
        items = "\n".join(f"-   [**{i}** {short[i]}]({prefix}{i}.md)" for i in IDS)
        return f'<div class="cb-labels" markdown>\n\n{items}\n\n</div>\n'

    def chips(cls: str, name: str, links: list[tuple[str, str, bool]]) -> str:
        items = " ".join(f"[{i}]({url})" + ('{ aria-current="true" }' if on else "") for i, url, on in links)
        return f'<div class="{cls}" role="navigation" aria-label="{name}" markdown>\n\n{items}\n\n</div>\n'

    def torn(a: str, b: str = "") -> str:
        name = t["torn"].format(a=a)
        links = [(i, f"../compare/{pair(a, i)}.md", i == b) for i in IDS if i != a]
        return f'<p class="cb-torn">{name}</p>\n' + chips("cb-chips", name, links)

    def fold(page: Page, num: str, is_open: bool = False) -> str:
        head, lines = {**ties, **rules}[num]
        return (f'<details id="{slug(num)}"{" open" if is_open else ""} markdown>\n'
                f"<summary>{head}</summary>\n\n{page.md(lines, 1)}\n</details>\n")

    def bench(kind: str, main: str, side: str, current: str = "") -> str:
        """Two panes that share the window. The stylesheet arranges them for the space there is."""
        strip = [(i, f"../label/{i}.md", i in current.split("-")) for i in IDS]
        return (
            f'<div class="cb-bench cb-{kind}" markdown>\n'
            f'<div class="cb-strip" markdown>\n{chips("cb-chips", t["strip"], strip)}\n'
            f'[{t["stuck"]}](../label/index.md){{ .cb-stuck }}\n\n</div>\n'
            f'<div class="cb-main" tabindex="-1" markdown>\n\n{main}\n</div>\n'
            f'<div class="cb-divider" role="separator" tabindex="0" aria-label="{t["divider"]}"></div>\n'
            f'<div class="cb-side" id="beside" tabindex="-1" data-search-exclude markdown>\n'
            f'<div class="cb-close"><button type="button">{t["close"]}</button></div>\n\n{side}\n</div>\n'
            f'<div class="cb-bar" markdown>\n\n[{t["strip"]}](../label/index.md#labels) [{t["rules"]}](#beside){{ .cb-open }} '
            f'<button type="button" class="cb-find">{t["search"]}</button>\n\n</div>\n'
            "</div>\n")

    # Home
    write("index.md", t["name"],
          f'# {t["title"]}\n\n<p class="cb-lead">{t["lead"]}</p>\n\n{t["sub"]}\n\n'
          + go([(*t["learn"], "learn.md"), (*t["label"], "label/index.md"), (*t["fix"], "image-text.md"),
                (*t["about"], "about/index.md"), (*t["join"], "join.md")])
          + f'\n## {t["labels"]}\n\n{label_list("label/")}\n<p class="cb-note">{t["note"]}</p>\n', "toc")

    # Label a post: start from the doubt
    page = Page("label/index.md")
    doubts = [(a, b, c if c[0] == "#" else "../" + c) for a, b, c in t["doubts"]]
    write("label/index.md", t["label"][0],
          f'# {t["start"]}\n\n{go(doubts)}\n{page.md(lines_of("7-decision-flow"))}\n'
          f'## {t["labels"]} {{ #labels }}\n\n{label_list("")}', "toc")

    # One page per label, with its tie-breakers and rules beside it
    for i in IDS:
        page = Page(f"label/{i}.md", beside=True)
        main = f"# {i} <small>{labels[i][0]}</small>\n\n"
        for name, first, rest in labels[i][1]:
            if not name.startswith(HIDDEN):
                main += f"## {name.rstrip(':')}\n\n{page.md([first, '', *rest])}\n"
        side = torn(i) + f'\n### {t["for"].format(a=i)}\n\n'
        side += page.md(sections(src / "4-tie-breakers.md")[0])
        first_shown = TIES[i] + RULES[i]
        side += "\n".join(fold(page, n, k == 0) for k, n in enumerate(first_shown))
        side += f'\n### {t["others"]}\n\n' + "\n".join(fold(page, n) for n in ties if n not in first_shown)
        for head, group in zip(t["groups"], GROUPS):
            if left := [n for n in group if n not in first_shown]:
                side += f"\n### {head}\n\n" + "\n".join(fold(page, n) for n in left)
        write(f"label/{i}.md", f"{i} {short[i]}", bench("label", main, side, i), "toc")

    # One page per pair of labels
    def lists(x: str, y: str) -> bool:
        text = next((f for n, f, _ in labels[x][1] if n.startswith(TOGETHER)), "")
        return has(text.split("→")[0], y)

    def excluded(x: str, y: str, page: Page) -> str:
        rest = next((r for n, _, r in labels[x][1] if n.startswith(EXCLUDES)), [])
        found = [re.sub(r"^ *(-|\d+\.) +", "", ln) for ln in rest if has(ln, y)]
        return "".join(f"-   **{x}:** {page.text(ln)}\n" for ln in found)

    for k, a in enumerate(IDS):
        for b in IDS[k + 1:]:
            page = Page(f"compare/{a}-{b}.md")
            both = [n for n, (h, _) in ties.items() if has(h, a) and has(h, b)]
            near = [n for n, (_, ln) in ties.items() if has("\n".join(ln), a) and has("\n".join(ln), b)]
            lines = excluded(a, b, page) + excluded(b, a, page)
            side = f'## {t["says"]}\n\n'
            if lists(a, b) and lists(b, a):
                side += f'<p class="cb-together">{t["both"].format(a=a, b=b)}</p>\n\n'
            elif lists(a, b) or lists(b, a):
                x, y = (a, b) if lists(a, b) else (b, a)
                side += f'<p class="cb-together">{t["one"].format(a=x, b=y)}</p>\n\n'
            if both:
                side += f'{t["own"]}\n\n' + "\n".join(fold(page, n, True) for n in both)
            else:
                if lines:
                    side += f'{t["lines"]}\n\n{lines}\n'
                if near:
                    side += f'{t["near"]}\n\n' + "\n".join(fold(page, n) for n in near)
                if not lines and not near:
                    side += t["none"] + "\n"
            side += "\n" + torn(a, b) + torn(b, a)
            main = f'# {t["or"].format(a=a, b=b)}\n\n'
            for i in (a, b):
                definition = next(f for n, f, _ in labels[i][1] if n.startswith("Definition"))
                main += (f"## {i} <small>{labels[i][0]}</small>\n\n{page.text(definition)}\n\n"
                         f'[{t["full"].format(a=i)}](../label/{i}.md)\n\n')
            body = bench("pair", main, side, f"{a}-{b}")
            write(f"compare/{a}-{b}.md", t["or"].format(a=a, b=b), body, "toc")
    write("compare/index.md", t["compare"], f'# {t["compare"]}\n\n{t["pick"]}\n\n' + "".join(
        '<div class="cb-row" markdown>\n' + torn(i).replace("../compare/", "") + "</div>\n" for i in IDS), "toc")

    # Reading pages
    page = Page("learn.md")
    write("learn.md", t["learn"][0], f'# {t["learn"][0]}\n\n'
          + page.md(lines_of("1-purpose") + [""] + lines_of("2-rules")))
    write("tie-breakers.md", t["ties"], Page("tie-breakers.md").md(lines_of("4-tie-breakers"), 0).replace("## ", "# ", 1))
    write("image-text.md", t["fix"][0], Page("image-text.md").md(lines_of("6-image-text")).replace("## ", "# ", 1), "toc")
    write("join.md", t["join"][0], Page("join.md").md(lines_of("join")).replace("## ", "# ", 1))

    # Cues: one section each, so that search finds a cue together with its caution
    page = Page("cues.md")
    source = lines_of("5-cues")
    rows = [[c.strip() for c in re.split(r"(?<!\\)\|", ln)[1:-1]] for ln in source if ln.startswith("|")]
    body = page.md([ln for ln in source if not ln.startswith("|")]).replace("## ", "# ", 1)
    for k, row in enumerate(rows[2:], 1):
        body += f"\n### {row[0]} {{ #cue-{k} }}\n\n"
        body += "\n".join(f"-   **{h}:** {page.text(c)}" for h, c in zip(rows[0][1:], row[1:]) if c) + "\n"
    write("cues.md", t["cues"], body)

    # About
    page = Page("about/index.md")
    body = f'# {t["about"][0]}\n\n' + page.md(lines_of("0-about"))
    body += f'\n## {t["facts"][0]}\n\n{page.md(label_intro)}\n| ' + " | ".join(t["facts"][1:]) + " |\n"
    body += "|---" * len(t["facts"][1:]) + "|\n"
    for i in IDS:
        cells = {n: (f, r) for n, f, r in labels[i][1]}
        name = next(n for n in cells if n.startswith("SemEval parent"))
        row = [f"**{i}**", page.text(cells[name][0] or name.partition(":")[2].strip())]
        if len(t["facts"]) > 3:
            row.append(page.text(next(cells[n][0] for n in cells if n.startswith("One-"))))
        body += "| " + " | ".join(row) + " |\n"
    for name, first, rest in labels["OTHER"][1]:
        if name.startswith(HIDDEN[3:]):
            body += f"\n### {name}\n\n{page.md([first, '', *rest])}\n"
    for head, lines in blocks:
        if head.split(" ")[0] not in IDS:
            body += f"\n### {head}\n\n{page.md(lines)}\n"
    write("about/index.md", t["about"][0], body)
    write("about/glossary.md", t["glossary"],
          Page("about/glossary.md").md(lines_of("A-glossary")).replace("## ", "# ", 1), "toc")
    page = Page("about/references.md")  # the references are kept in English only
    body = page.md(lines_of("B-references", HERE / "source" / "en"), 0, ids=False)
    if lang == "en":
        body = body.replace("## ", "# ", 1)
    else:
        body = re.sub(r"^(## .*)", r"\1 (English)", body, flags=re.M)
        body = f'# {t["references"]}\n\n<div lang="en" markdown>\n\n{body}\n</div>\n'
    write("about/references.md", t["references"], body, "toc")

    # Navigation menu
    def nav(items: list[tuple[str, object]], depth: int = 1) -> str:
        pad = "  " * depth
        return "".join(
            f'{pad}{{ "{n}" = "{v}" }},\n' if isinstance(v, str)
            else f'{pad}{{ "{n}" = [\n{nav(v, depth + 1)}{pad}] }},\n' for n, v in items)
    menu = nav([
        (t["home"], "index.md"), (t["learn"][0], "learn.md"),
        (t["label"][0], [(t["start"], "label/index.md"), *((f"{i} {short[i]}", f"label/{i}.md") for i in IDS),
                         (t["compare"], "compare/index.md"), (t["ties"], "tie-breakers.md"), (t["cues"], "cues.md")]),
        (t["fix"][0], "image-text.md"),
        (t["about"][0], [(t["about"][0], "about/index.md"), (t["glossary"], "about/glossary.md"), (t["references"], "about/references.md")]),
        (t["join"][0], "join.md")])
    config = (HERE / "web" / "zensical.toml").read_text(encoding="utf-8")
    config = (config.replace("{lang}", lang).replace("{site}", "site" if lang == "en" else "site/bn")
              .replace("{url}", "" if lang == "en" else "bn/").replace("{nav}", menu))
    (HERE / f"zensical.{lang}.toml").write_text(config, encoding="utf-8")
    return [*ties, *rules]


if __name__ == "__main__":
    if language("en") != language("bn"):
        sys.exit("The two languages have different sections")
    print(f"Wrote {len(list((HERE / 'docs').rglob('*.md')))} pages to docs/")
