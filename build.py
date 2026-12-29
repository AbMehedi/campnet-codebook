#!/usr/bin/env python3
"""Build the two-pane codebook page from the Markdown in source/ (no other packages needed).

    python3 build.py --only SM,DO      sample page: codebook-sample.html
    python3 build.py                   every technique: index.html

The page is one file and works offline. Edit the Markdown, never the HTML.
"""

import argparse
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
IDS = ["LL", "NC", "SM", "FP", "EM", "FW", "DO", "TE", "OTHER", "NONE"]
# What opens first beside each technique. Only an order for the reader: it adds no rule.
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
          ["2.3", "2.4", "2.7"], ["2.12"]]
IMAGES = "2.13"
FACTS = {"en": ["Facts for the paper", "ID", "SemEval parent", "One-sentence definition"],
         "bn": ["Paper-এর জন্য তথ্য", "ID", "SemEval parent"]}
# Fields annotators never use: shown in the About tab, not beside the label.
HIDDEN = ("ID:", "SemEval parent", "One-sentence definition", "Parents of the 13", "১৩টা নামের parent")
EXCLUDES = ("Excludes", "কখন এই label দেবেন না")
DIGITS = str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789")


def inline(text: str) -> str:
    codes: list[str] = []

    def keep(m: re.Match[str]) -> str:
        codes.append("<code>" + html.escape(m[1]) + "</code>")
        return f"\x00{len(codes) - 1}\x00"

    text = re.sub(r"`([^`]+)`", keep, text)
    text = html.escape(text.replace("\\|", "|").replace("\\*", "\x01"))
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"\*(.+?)\*", r"<i>\1</i>", text)
    text = re.sub(r"\[([^\]]+)\]\(((?:https?://|mailto:)[^)\s]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(
        r"(Sections? )([0-9০-৯]+(?:\.[0-9০-৯]+)?)",
        lambda m: link(m[1] + m[2], m[2].translate(DIGITS)), text)
    text = re.sub(r"Appendix ([AB])\b", lambda m: link(m[0], m[1]), text)
    text = re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m[1])], text)
    return text.replace("\x01", "*")


def link(label: str, num: str) -> str:
    if num:
        return f'<button class="ref" data-ref="{num}">{label}</button>'
    return label


def pane(page: str) -> str:
    """Beside a label, link only what opens there; other links would lose the reader's place."""
    return re.sub(r'<button class="ref" data-ref="(?!2\.|4|5)[^"]+">(.*?)</button>', r"\1", page)


def render(lines: list[str]) -> str:
    out: list[str] = []
    stack: list[tuple[int, str]] = []

    def close(indent: int) -> None:
        while stack and stack[-1][0] >= indent:
            out.append(f"</li></{stack.pop()[1]}>")

    i = 0
    while i < len(lines):
        line = lines[i]
        item = re.match(r"^( *)(-|(\d+)\.) +(.*)$", line)
        if not line.strip():
            pass
        elif item:
            depth, tag = len(item[1]), "ol" if item[3] else "ul"
            while stack and stack[-1][0] > depth:
                out.append(f"</li></{stack.pop()[1]}>")
            if stack and stack[-1] == (depth, tag):
                out.append("</li>")
            else:
                close(depth)
                out.append(f"<{tag}>")
                stack.append((depth, tag))
            out.append("<li>" + inline(item[4]))
        elif stack and line.startswith("  "):
            out.append("<p>" + inline(line.strip()) + "</p>")
        else:
            close(0)
            head = re.match(r"^(#+) (.*)$", line)
            if head:
                level = max(2, len(head[1]))
                num = re.match(r"(?:Appendix )?([0-9]+(?:\.[0-9]+)?|[AB])\b",
                               head[2].translate(DIGITS))
                anchor = f' data-n="{num[1]}"' if num else ""
                title = html.escape(re.sub(r" \(v0\.\d\)$", "", head[2]))
                out.append(f"<h{level}{anchor}>{title}</h{level}>")
            elif line.startswith("|"):
                rows = []
                while i < len(lines) and lines[i].startswith("|"):
                    rows.append([c.strip() for c in re.split(r"(?<!\\)\|", lines[i])[1:-1]])
                    i += 1
                th = "".join(f"<th>{inline(c)}</th>" for c in rows[0])
                body = "".join(
                    "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>"
                    for r in rows[2:])
                out.append(f'<div class="wide"><table><thead><tr>{th}</tr></thead>'
                           f"<tbody>{body}</tbody></table></div>")
                continue
            elif line.startswith("> "):
                out.append(f"<blockquote>{inline(line[2:])}</blockquote>")
            else:
                out.append("<p>" + inline(line) + "</p>")
        i += 1
    close(0)
    return "".join(out)


def sections(path: Path) -> tuple[list[str], list[tuple[str, list[str]]]]:
    """Text before the first ### heading, then (heading, lines) for each one."""
    intro: list[str] = []
    found: list[tuple[str, list[str]]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("### "):
            found.append((line[4:], []))
        elif found:
            found[-1][1].append(line)
        elif not line.startswith("## "):
            intro.append(line)
    return intro, found


def numbered(path: Path) -> dict[str, dict[str, str]]:
    result = {}
    for head, lines in sections(path)[1]:
        num, title = head.split(" ", 1)
        title = re.sub(r" \(v0\.\d\)$", "", title)
        result[num.translate(DIGITS)] = {"num": num, "title": title, "html": pane(render(lines)),
                                         "text": "\n".join(lines)}
    return result


def technique(lines: list[str]) -> dict[str, object]:
    fields: list[list[str]] = []
    for line in lines:
        if line.startswith("- "):
            fields.append([line])
        elif fields and line.strip():
            fields[-1].append(line)
    shown, excludes = "", []
    facts = {}
    for field in fields:
        m = re.match(r"- \*\*(.+?)\*\*:? *(.*)$", field[0])
        if not m:
            sys.exit(f"Field without a bold name: {field[0][:60]}")
        name, first = m[1], m[2]
        rest = [ln[2:] if ln.startswith("  ") else ln for ln in field[1:]]
        if name.startswith(HIDDEN):
            if name.startswith("SemEval"):  # "**SemEval parent: None**" keeps its value in the name
                facts["parent"] = first or name.partition(":")[2].strip()
            elif name.startswith("One-"):
                facts["paper"] = first
            elif not name.startswith("ID"):
                facts["names"] = f"<h3>{inline(name)}</h3><p>{inline(first)}</p>" + render(rest)
            continue
        if name.startswith(EXCLUDES):
            excludes = [re.sub(r"^ *(-|\d+\.) +", "", ln) for ln in rest]
        shown += f"<section><h3>{inline(name.rstrip(':'))}</h3>"
        shown += (f"<p>{inline(first)}</p>" if first else "") + render(rest) + "</section>"
    return {"html": pane(shown), "excludes": excludes, "facts": facts}


def has(text: str, tid: str) -> bool:
    return re.search(rf"(?<![A-Za-z]){tid}(?![A-Za-z])", text) is not None


def language(lang: str, only: list[str]) -> dict[str, object]:
    src = HERE / "source" / lang
    ties, rules = numbered(src / "4-tie-breakers.md"), numbered(src / "2-rules.md")
    labels = {}
    for head, lines in sections(src / "3-labels.md")[1]:
        tid = head.split(" ")[0]
        if tid in IDS:
            labels[tid] = {"title": head.split("(", 1)[1].rstrip(")"), **technique(lines)}
    if list(labels) != IDS:
        sys.exit(f"{lang}: techniques found: {list(labels)}")
    pairs = {}
    for a in only:
        for b in IDS:
            if a == b:
                continue
            named = [n for n, t in ties.items() if has(t["title"], a) and has(t["title"], b)]
            near = [n for n, t in ties.items() if has(t["text"], a) and has(t["text"], b)]
            lines = [[x, inline(e)] for x, y in ((a, b), (b, a))
                     for e in labels[x]["excludes"] if has(e, y)]
            pairs[f"{a}-{b}"] = {"own": bool(named), "ties": named or near,
                                  "lines": [] if named else lines}
    def page(*names: str) -> str:
        lines: list[str] = []
        for name in names:
            path = src / f"{name}.md"
            lines += [ln for ln in path.read_text(encoding="utf-8").splitlines()
                      if not ln.startswith("# ")] + [""]
        return render(lines)

    label_intro, blocks = sections(src / "3-labels.md")
    coarse = [(h, ln) for h, ln in blocks if h.split(" ")[0] not in IDS]
    paper = lang == "en"
    facts = f"<h2>{FACTS[lang][0]}</h2>" + render(label_intro)
    facts += '<div class="wide"><table><thead><tr>' + "".join(
        f"<th>{h}</th>" for h in FACTS[lang][1:]) + "</tr></thead><tbody>"
    for tid in IDS:
        fact = labels[tid]["facts"]
        facts += f"<tr><td><b>{tid}</b></td><td>{inline(fact['parent'])}</td>"
        facts += (f"<td>{inline(fact['paper'])}</td>" if paper else "") + "</tr>"
    facts += "</tbody></table></div>" + labels["OTHER"]["facts"]["names"]
    facts += "".join(f"<h3>{inline(h)}</h3>" + render(ln) for h, ln in coarse)
    about = page("0-about") + facts + page("8-changelog", "A-glossary")
    if paper:
        about += page("B-references")
    else:  # the changelog table and the references are kept in English only
        en = HERE / "source" / "en"
        for name in ("8-changelog", "B-references"):
            text = (en / f"{name}.md").read_text(encoding="utf-8").replace("\n## ", "\n### ")
            text = re.sub(r"^## (.*)", r"### \1 (English)", text)
            about += '<div lang="en">' + render(text.splitlines()).replace(
                'data-n="8"', "") + "</div>"
    flow = (src / "7-decision-flow.md").read_text(encoding="utf-8").splitlines()[1:]
    cues = (src / "5-cues.md").read_text(encoding="utf-8").splitlines()[1:]
    strip = ("num", "title", "html")
    data = {
        "labels": {t: {k: labels[t][k] for k in ("title", "html")} for t in only},
        "ties": {n: {k: t[k] for k in strip} for n, t in ties.items()},
        "tieIntro": render(sections(src / "4-tie-breakers.md")[0]),
        "rules": {n: {k: t[k] for k in strip} for n, t in rules.items()},
        "pairs": pairs, "docs": {"learn": page("1-purpose", "2-rules"),
                                 "fix": page("6-image-text"), "about": about,
                                 "join": page("join")},
        "flow": render(flow), "cues": pane(render(cues)),
    }
    for ref in re.findall(r'data-ref=\\?"([\d.]+)', json.dumps(data)):
        if ref not in tuple("12345678AB") and ref not in ties and ref not in rules:
            sys.exit(f"{lang}: link to a missing Section {ref}")
    return data


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", default="", help="technique IDs for a sample, e.g. SM,DO")
    args = parser.parse_args()
    only = [t for t in args.only.split(",") if t] or IDS
    if bad := [t for t in only if t not in IDS]:
        sys.exit(f"Unknown technique: {bad}")
    langs = {lang: language(lang, only) for lang in ("en", "bn")}
    for part in ("ties", "rules"):
        if list(langs["en"][part]) != list(langs["bn"][part]):
            sys.exit(f"The two languages have different sections in {part}")
    rules = sorted(n for g in GROUPS for n in g) + [IMAGES]
    if sorted(rules) != sorted(langs["en"]["rules"]):
        sys.exit("GROUPS does not cover every rule in Section 2")
    data = {"ids": IDS, "only": only, "tieMap": TIES, "ruleMap": RULES, "groups": GROUPS,
            "images": IMAGES, "lang": langs}
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    page = (HERE / "template.html").read_text(encoding="utf-8").replace("/*DATA*/", blob)
    out = HERE / ("index.html" if only == IDS else "codebook-sample.html")
    out.write_text(page, encoding="utf-8")
    print(f"Wrote {out.name}: {', '.join(only)}, {len(page.encode()) // 1024} KB")


if __name__ == "__main__":
    main()
