#!/usr/bin/env python3
"""Build the page from data/releases.toml, content/history.md and template/page.html.

Needs Python 3.12 or newer and git, and nothing else. See README.md.
"""

import argparse
import datetime
import html
import re
import shutil
import subprocess
import sys
import tomllib
from itertools import groupby
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ARCHIVE = "https://github.com/Shen-Language/original-shen-sources"
RELEASE_TAG = re.compile(r"shen-\d|S\d")
REQUIRED = {"language", "version", "date", "link", "summary"}
OPTIONAL = {"date_text", "tag", "recovered", "highlight"}


def fail(problems):
    sys.exit("\n".join(f"error: {p}" for p in problems))


# Text

def inline(text):
    """Escape text, and render `code`, [links](url) and *italics*."""
    out = []
    for i, part in enumerate(re.split(r"`([^`]+)`", text)):
        part = html.escape(part, quote=False)
        if i % 2:
            out.append(f"<code>{part}</code>")
            continue
        part = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)",
                      lambda m: f'<a href="{m[2].replace(chr(34), "%22")}">{m[1]}</a>', part)
        # An opening asterisk follows no letter, so that the name T* stays as it is.
        out.append(re.sub(r"(?<![\w*])\*(?=\S)([^*]+)\*(?!\w)", r"<i>\1</i>", part))
    return "".join(out)


def chart(caption, lines):
    rows = []
    for line in lines:
        label, _, value = (s.strip() for s in line.rpartition("|"))
        number = re.search(r"\d[\d,]*", value)
        if not label or not number:
            fail([f"history.md: a chart line must be 'label | number': {line!r}"])
        rows.append((label, value, int(number[0].replace(",", ""))))
    top = max(n for _, _, n in rows)
    bars = "".join(
        f'<div><dt>{inline(label)}</dt><dd><i style="width:{100 * n / top:.1f}%"></i>'
        f"<b>{inline(value)}</b></dd></div>" for label, value, n in rows)
    return f"<figure><figcaption>{inline(caption)}</figcaption><dl>{bars}</dl></figure>"


def blocks(text):
    """Split the story into (kind, argument, lines)."""
    lines = iter(re.sub(r"<!--.*?-->", "", text, flags=re.S).splitlines())
    paragraph = []
    for line in lines:
        fence = re.match(r"```(\w+) (.+)", line)
        heading = re.match(r"(##|###) (.+)", line)
        if paragraph and (fence or heading or not line.strip()):
            yield "p", " ".join(paragraph), []
            paragraph = []
        if fence:
            body = []
            for inner in lines:
                if inner.strip() == "```":
                    break
                if inner.startswith("```"):
                    fail([f"history.md: no closing ``` after {line!r}"])
                body.append(inner)
            else:
                fail([f"history.md: no closing ``` after {line!r}"])
            yield fence[1], fence[2], [b for b in body if fence[1] != "chart" or b.strip()]
        elif heading:
            yield heading[1], heading[2].strip(), []
        elif line.strip():
            paragraph.append(line.strip())
    if paragraph:
        yield "p", " ".join(paragraph), []


def cite(text):
    """Take the `[^name]: source` lines out of the story, and number each `[^name]`."""
    sources, order = {}, []

    def define(m):
        if m[1] in sources:
            fail([f"history.md: two sources are named {m[1]!r}"])
        sources[m[1]] = m[2].strip()
        return ""

    def number(m):
        if m[1] not in sources:
            fail([f"history.md: no source is named {m[1]!r}"])
        if m[1] not in order:
            order.append(m[1])
        n = order.index(m[1]) + 1
        title = html.escape(re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", sources[m[1]]))
        return f'<sup><a href="#source-{n}" title="{title}">{n}</a></sup>'

    text = re.sub(r"^\[\^([\w-]+)\]:(.*)$", define, text, flags=re.M)
    page = re.sub(r"\[\^([\w-]+)\]", number, story(text))
    unused = [name for name in sources if name not in order]
    if unused:
        fail([f"history.md: nothing cites the source {name!r}" for name in unused])
    items = "".join(f'<li id="source-{n}">{inline(sources[name])}</li>'
                    for n, name in enumerate(order, 1))
    return page, f"<ol>{items}</ol>"


def story(text):
    out, state = [], "lead"      # lead -> era -> span -> event
    for kind, arg, lines in blocks(text):
        if kind == "##":
            if state == "event":
                out.append("</div></article></div></section>\n")
            anchor = re.sub(r"\W+", "-", arg.lower())
            out.append(f'<section class="era" id="{anchor}"><header><h2>{inline(arg)}</h2>')
            state = "era"
        elif kind == "###":
            if state not in ("span", "event"):
                fail([f"history.md: {arg!r} must follow a ## heading and its years"])
            year, colon, title = arg.partition(": ")
            if not colon:
                fail([f"history.md: write '### year: title', not {arg!r}"])
            if state == "event":
                out.append("</div></article>")
            out.append(f'\n<article class="ev"><div class="y">{inline(year)}</div>'
                       f'<div class="tx"><h3>{inline(title)}</h3>')
            state = "event"
        elif kind == "p" and state == "lead":
            out.append(f'<p class="lead">{inline(arg)}</p>\n')
        elif kind == "p" and state == "era":
            out.append(f"<p>{inline(arg)}</p></header><div>")
            state = "span"
        elif state != "event":
            fail([f"history.md: text outside an event: {arg!r}"])
        elif kind == "p":
            out.append(f"<p>{inline(arg)}</p>")
        elif kind == "chart":
            out.append(chart(arg, lines))
        elif kind == "code":
            code = html.escape("\n".join(lines), quote=False)
            out.append(f"<figure><figcaption>{inline(arg)}</figcaption><pre>{code}</pre></figure>")
        else:
            fail([f"history.md: unknown block ```{kind}"])
    if state != "event":
        fail(["history.md: the story must end with an event"])
    return "".join(out) + "</div></article></div></section>"


# Releases

def archive_tags(archive):
    done = subprocess.run(["git", "ls-remote", "--tags", "--refs", archive],
                          capture_output=True, text=True)
    if done.returncode:
        fail([f"cannot read the tags of {archive}: {done.stderr.strip()}"])
    return {line.split("refs/tags/", 1)[1] for line in done.stdout.splitlines()}


def name(release):
    return f"{release['language']} {release['version']}"


def anchor(release):
    return re.sub(r"[^\w.]+", "-", name(release).lower())


def check(data, tags):
    problems, releases = [], data.get("release", [])
    seen, seen_tags = set(), set()
    for i, r in enumerate(releases, 1):
        where = f"releases.toml: {r.get('language', '?')} {r.get('version', f'(release {i})')}"
        for key in sorted(REQUIRED - r.keys()):
            problems.append(f"{where}: no {key}")
        for key in sorted(r.keys() - REQUIRED - OPTIONAL):
            problems.append(f"{where}: unknown field {key}")
        for key, value in r.items():
            if key != "date" and (not isinstance(value, str) or not value.strip()):
                problems.append(f"{where}: {key} must be text, and not empty")
        if type(r.get("date", datetime.date.min)) is not datetime.date:
            problems.append(f"{where}: date must be written as 2011-09-27, without quotes")
        if r.get("language") not in ("Qi", "Shen"):
            problems.append(f"{where}: language must be Qi or Shen")
        if not str(r.get("link", "https://")).startswith(("https://", "http://")):
            problems.append(f"{where}: link must start with https://")
        if "highlight" in r and r["highlight"] not in data.get("highlights", []):
            problems.append(f"{where}: highlight must be one of the list at the top of the file")
        if r.get("recovered") and r.get("language") == "Shen" and r.get("tag") not in tags:
            problems.append(f"{where}: recovered, but the archive has no tag {r.get('tag')}")
    if problems:
        fail(problems)
    if not releases:
        fail(["releases.toml: no releases"])
    for r in releases:
        if anchor(r) in seen:
            problems.append(f"releases.toml: {name(r)} is there twice")
        seen.add(anchor(r))
        if "tag" in r:
            if r["tag"] in seen_tags:
                problems.append(f"releases.toml: {name(r)}: another release has the tag {r['tag']}")
            seen_tags.add(r["tag"])
    for a, b in zip(releases, releases[1:]):
        if a["date"] > b["date"]:
            problems.append(f"releases.toml: {name(b)} is dated before {name(a)}, which it follows")
    for tag in sorted(t for t in tags if RELEASE_TAG.match(t)):
        if tag not in seen_tags:
            problems.append(f"releases.toml: the archive has {tag}, and no release names that tag")
    if problems:
        fail(problems)


def day(date):
    return f"{date.day} {date:%b %Y}"


def has_files(release, tags):
    return "recovered" in release or release.get("tag") in tags


def timeline(releases, gaps, tags):
    first, last = releases[0]["date"], releases[-1]["date"]
    start, end = datetime.date(first.year, 1, 1), datetime.date(last.year + 1, 1, 1)

    def at(date):
        return 100 * (date - start).days / (end - start).days

    def mark(r):
        kind = "m" if not has_files(r, tags) else r["language"][0].lower()
        return f'<i class="{kind}" style="left:{at(r["date"]):.2f}%"></i>'

    marks = "".join(map(mark, releases))
    notes = "".join(
        f'<span style="left:{at(g["start"]):.2f}%;width:{at(g["end"]) - at(g["start"]):.2f}%">'
        f'{inline(g["label"])}</span>' for g in gaps)
    # A narrow screen shows every fourth year, counted back from the last.
    years = "".join(
        f'<b{"" if (last.year - y) % 4 == 0 else " class=o"} '
        f'style="left:{at(datetime.date(y, 1, 1)):.2f}%">{y}</b>'
        for y in range(first.year, last.year + 1))
    return (f'<div class="strip" role="img" aria-label="{len(releases)} releases over time, from '
            f'{first:%B %Y} to {last:%B %Y}. The list below gives each one.">'
            f'<div class="tk">{marks}{notes}</div><div class="ax">{years}</div></div>'
            '<p class="n lg">Each line is a release: black for Qi, blue for Shen. '
            'Short grey lines are versions whose original files are missing.</p>')


def release_item(r, reason, tags):
    label = html.escape(r["version"] if r["language"] == "Shen" else name(r))
    if r.get("tag") in tags:
        label = f'<a href="{ARCHIVE}/tree/{html.escape(r["tag"])}">{label}</a>'
    note = f'<a href="{html.escape(r["link"])}">{html.escape(r.get("date_text", day(r["date"])))}</a>'
    if "recovered" in r:
        note += f' · original files recovered {inline(r["recovered"])}'
    elif not has_files(r, tags):
        note += " · original files missing"
    if reason:
        note += f'<span class="why"> · {inline(reason)}</span>'
    return (f'<li id="{anchor(r)}"{"" if reason else " class=x"}><b>{label}</b>'
            f'<div><p>{inline(r["summary"])}</p><p class="n">{note}</p></div></li>\n')


def release_list(releases, gaps, tags):
    out, language, previous = [], None, None
    for (lang, year), group in groupby(releases, lambda r: (r["language"], r["date"].year)):
        group = list(group)
        if lang != language:
            out.append(f'<h3 class="lang{" b" if lang == "Shen" else ""}">{lang}</h3>\n')
            language = lang
        for gap in gaps:
            if previous and previous <= gap["start"] and gap["end"] <= group[0]["date"]:
                out.append(f'<p class="gap">{inline(gap["text"])}</p>\n')
        previous = group[-1]["date"]
        reasons = [r.get("highlight") or ("Latest release" if r is releases[-1] else None)
                   for r in group]
        items = "".join(release_item(r, why, tags) for r, why in zip(group, reasons))
        out.append(f'<section class="yr{"" if any(reasons) else " x"}"><h4>{year}</h4>'
                   f"<ol>{items}</ol></section>\n")
    return "".join(out)


def main():
    parser = argparse.ArgumentParser(description="Build the history page.")
    parser.add_argument("--archive", default=ARCHIVE,
                        help="where to read release tags: a URL, or a local clone to work offline")
    parser.add_argument("--output", type=Path, default=ROOT / "_site")
    options = parser.parse_args()

    try:
        data = tomllib.loads((ROOT / "data/releases.toml").read_text("utf-8"))
    except tomllib.TOMLDecodeError as error:
        fail([f"releases.toml: {error}"])
    tags = archive_tags(options.archive)
    check(data, tags)
    releases, gaps = data["release"], data.get("gap", [])

    history, sources = cite((ROOT / "content/history.md").read_text("utf-8"))
    parts = {
        "count": str(len(releases)),
        "story": history,
        "sources": sources,
        "timeline": timeline(releases, gaps, tags),
        "releases": release_list(releases, gaps, tags),
    }
    page = re.sub(r"\{\{(\w+)\}\}", lambda m: parts[m[1]],
                  (ROOT / "template/page.html").read_text("utf-8"))
    shutil.copytree(ROOT / "static", options.output, dirs_exist_ok=True)
    (options.output / "index.html").write_text(page, "utf-8")
    missing = [name(r) for r in releases if not has_files(r, tags)]
    print(f"{len(releases)} releases, {len(missing)} without their original files: "
          + ", ".join(missing))


if __name__ == "__main__":
    main()
