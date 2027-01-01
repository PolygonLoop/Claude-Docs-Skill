#!/usr/bin/env python3
"""Builds an Agent Skill (https://agentskills.io) from the Claude Code docs and the Claude help center.

    python3 build.py             download the current pages and write dist/claude-docs-YYYY-MM-DD.skill
    python3 build.py --list      show what is included, and write nothing

What is left out is in exclude.txt. Sources: https://code.claude.com/docs/llms.txt and
https://support.claude.com/llms.txt, and the Markdown pages they list.

Needs Python 3.8+ and nothing else. CI does not use this command line; it calls load_pages(),
build() and package() from ci.py.
"""

import argparse
import concurrent.futures
import datetime
import os
import re
import shutil
import sys
import time
import urllib.error
import urllib.request
import zipfile

# The skill's own name. An installed skill is replaced by its name, so do not change it.
# It can't be "claude-docs": Anthropic reserves the word "claude" in skill names.
NAME = "cc-docs-skill"
FILE_NAME = "claude-docs"  # of the .skill file
HERE = os.path.dirname(os.path.abspath(__file__))
CODE_INDEX = "https://code.claude.com/docs/llms.txt"
APPS_INDEX = "https://support.claude.com/llms.txt"
CODE_PAGE = "https://code.claude.com/docs/en/"
APPS_PAGE = "https://support.claude.com/en/articles/"
CHANGELOG_VERSIONS = 50  # the newest entries of the Claude Code changelog to keep

# Limits of the apps that read skills; the strictest one known applies.
MAX_FILES = 200  # Claude: reported by third parties, not documented
MAX_BYTES = 30 * 1024 * 1024  # Claude
MAX_FILE_BYTES = 10 * 1024 * 1024  # Open WebUI
MAX_SKILL_MD = 20000  # characters; Open WebUI shows a model only a preview of a longer SKILL.md
MAX_INDEX = 10000  # characters; an index file over this loses its descriptions, to fit one default read

FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
HEADING = re.compile(r"^(#{1,4})\s+(\S.*?)\s*#*\s*$")
INLINE_CODE = re.compile(r"(`+[^`\n]*`+)")
LINK = re.compile(r"(?<!!)\[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^()\s]*(?:\([^()]*\)[^()\s]*)*)\)")
ENTRY = re.compile(r"^\s*\|\s*((?:\\\||[^|])*`(?:\\\||[^|])*)\|")  # a table row whose first cell holds code

INTERNAL_END = re.compile(r"(\.md)?([?#].*)?$")
TRACKING = re.compile(r"\\?[?&]utm_.*$")


class BuildError(Exception):
    """The result must not be used."""


# ---------------------------------------------------------------- download


def get(url):
    for attempt in range(4):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "Claude-Docs-Skill"})
            with urllib.request.urlopen(request, timeout=60) as response:
                return response.read().decode("utf-8").replace("\r\n", "\n")
        except (urllib.error.URLError, OSError, UnicodeDecodeError) as error:
            failed = error
            time.sleep(2 * (attempt + 1))
    print(f"  not available: {url} ({failed})")
    return None


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def code_pages(index):
    """The Claude Code pages, in the order and groups of their index."""
    pages, heads, seen = [], {}, set()
    for line in index.split("\n"):
        head = re.match(r"^(#{2,5}) (.*)", line)
        if head:
            level = len(head.group(1))
            heads = {k: v for k, v in heads.items() if k < level}
            heads[level] = head.group(2).strip()
            continue
        item = re.match(r"- \[(.*?)\]\((" + re.escape(CODE_PAGE) + r"[^)\s]+)\.md\)(?::\s*(.*))?", line)
        if item and item.group(2) not in seen:
            seen.add(item.group(2))
            path = list(dict.fromkeys(heads[k] for k in sorted(heads) if k != 3)) or ["Other"]
            pages.append({"part": "code", "url": item.group(2), "title": item.group(1), "path": path,
                          "id": item.group(2)[len(CODE_PAGE):], "desc": item.group(3) or ""})
    return pages


def apps_pages(index):
    """The English help center articles, in the order and sections of their index."""
    if "\n## English\n" not in index:
        raise BuildError("the help center index has no English part; its format has changed")
    pages, section, seen = [], "Other", set()
    for line in index.split("\n## English\n", 1)[1].split("\n## ", 1)[0].split("\n"):
        if line.startswith("### "):
            section = line[4:].replace("\\", "").strip()
        item = re.match(r"- \[(.*)\]\((" + re.escape(APPS_PAGE) + r"(\d+)[^)\s]*)\.md\)", line)
        if item and item.group(3) not in seen:
            seen.add(item.group(3))
            pages.append({"part": "apps", "url": item.group(2), "title": item.group(1).replace("\\", ""),
                          "path": [section], "id": item.group(3), "desc": ""})
    return pages


def exclusions():
    """{(part, "group" or "page", name)} from exclude.txt."""
    rules = set()
    with open(os.path.join(HERE, "exclude.txt"), encoding="utf-8") as h:
        for number, line in enumerate(h, 1):
            line = line.split("#", 1)[0].strip()
            if not line:
                continue
            rule = re.match(r"(code|apps) (group|page): (\S.*)$", line)
            if not rule:
                raise BuildError(f"exclude.txt line {number} is not understood: {line}")
            rules.add(rule.groups())
    return rules


def select(pages, rules):
    """(included, left out, rules that match nothing). A group rule covers its subgroups."""
    used, keep, drop = set(), [], []
    for page in pages:
        mine = {(page["part"], "page", page["id"])}
        mine |= {(page["part"], "group", " > ".join(page["path"][:n + 1])) for n in range(len(page["path"]))}
        hit = mine & rules
        used |= hit
        (drop if hit else keep).append(page)
    return keep, drop, sorted(rules - used)


# ---------------------------------------------------------------- cleaning


def fence_lines(text):
    """Yields (line, in_code) for each line; fence lines count as code."""
    fence = ""
    for line in text.split("\n"):
        mark = FENCE.match(line)
        if fence:
            yield line, True
            if mark and mark.group(1)[0] == fence[0] and len(mark.group(1)) >= len(fence) and line.strip() == mark.group(1):
                fence = ""
        elif mark:
            fence = mark.group(1)
            yield line, True
        else:
            yield line, False


def plain(text):
    """Text without links, bold and backticks. What stands in code stays exactly as it is."""
    pieces = INLINE_CODE.split(LINK.sub(r"\1", text))
    return "".join(p.strip("`") if i % 2 else p.replace("*", "") for i, p in enumerate(pieces)).strip()


def clean(page, source):
    """The page's text: no front matter, no notes to crawlers, no pictures, short links."""
    text = re.sub(r"\A---\n.*?\n---\n", "", source, flags=re.S).strip()
    text = re.sub(r"\A(?:>[^\n]*\n)*?> ## Documentation Index\n(?:>[^\n]*\n)*", "", text).strip()
    if page["id"] == "changelog":
        text = recent(text)
    anchors = {}
    for line, code in fence_lines(text):
        head = None if code else re.match(r"^(#{1,6})\s+(\S.*?)\s*$", line)
        if head:
            title = plain(head.group(2))
            anchors[re.sub(r"\s", "-", re.sub(r"[^\w\s-]", "", title.lower()))] = title

    def link(m):
        label, target = m.group(1), m.group(2)
        if target.startswith("#"):
            title = anchors.get(target[1:], "")
            return f"{label} (section: {title})" if title and title.lower() not in plain(label).lower() else label
        if target.startswith(CODE_PAGE):
            return f"[{label}](/docs/en/{INTERNAL_END.sub('', target[len(CODE_PAGE):])})"
        return f"[{label}]({TRACKING.sub('', target)})"

    out = []
    for line, code in fence_lines(text):
        if not code:
            spans = [m.span() for m in INLINE_CODE.finditer(line)]
            line = LINK.sub(lambda m: m.group(0) if any(a <= m.start() and m.end() <= b for a, b in spans) else link(m), line)
            pieces = INLINE_CODE.split(line)
            line = "".join(p if i % 2 else re.sub(r"!\[[^\]]*\]\([^)]*\)|</?(?:img|video|source|sup)\b[^>]*>", "", p)
                           for i, p in enumerate(pieces)).rstrip()
        out.append(line)
    text = re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()
    if not re.match(r"# ", text):
        text = f"# {page['title']}\n\n{text}"
    return f"Source: {page['url']}\n\n{text}"


def recent(text):
    """The changelog with its newest versions only, each as a section."""
    text = re.sub(r"(?m)^\*\*(\d+\.\d+\.\d+)\*\*$", r"## \1", text)
    starts = [m.start() for m in re.finditer(r"(?m)^## \d+\.\d+\.\d+$", text)]
    if len(starts) < 10:
        raise BuildError("the Claude Code changelog has changed its format")
    if len(starts) > CHANGELOG_VERSIONS:
        text = text[:starts[CHANGELOG_VERSIONS]] + "## Older versions\n\nNot in this copy. See https://code.claude.com/docs/en/changelog."
    return text


# ------------------------------------------------------------------ skill


def write(out, rel, text):
    full = os.path.join(out, rel)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as h:
        h.write(text.rstrip("\n") + "\n")


def write_topic(out, topic, label, pages):
    """Writes docs/<topic>.md and index/<topic>.md. Returns (section rows, table entry rows)."""
    rel = f"docs/{topic}.md"
    lines, sections, entries, spans = [], [], [], []
    for page in pages:
        start = len(lines)
        found, section = [], page["title"]
        for number, (line, code) in enumerate(fence_lines(page["text"])):
            head = None if code else HEADING.match(line)
            if head:
                section = plain(head.group(2))
                found.append((start + number, len(head.group(1)), section))
            entry = None if code else ENTRY.match(line)
            if entry:
                name = re.sub(r"\s+", " ", plain(entry.group(1).replace("\\|", "|")))
                entries.append((start + number, start + number, name, f"{page['title']} > {section}"))
        lines += page["text"].split("\n")
        end = len(lines) - 1
        spans.append((start, end, page))
        for k, (line, level, title) in enumerate(found):
            stop = next((n - 1 for n, other, _t in found[k + 1:] if other <= level), end)
            sections.append((start if k == 0 else line, stop, title, page["title"]))  # the first has the Source line
        lines += ["", ""]
    offsets = [0]
    for line in lines:
        offsets.append(offsets[-1] + len(line) + 1)

    def place(first, last):
        return f"{first + 1},{last + 1}", offsets[first], offsets[last + 1] - offsets[first]

    for with_descriptions in (True, False):
        index = [f"# {label}", "", f"The pages in {rel}. Each line: lines | offset | chars | title: what it covers.", ""]
        for first, last, page in spans:
            desc = describe(page) if with_descriptions else ""
            index.append("- {} | {} | {} | ".format(*place(first, last)) + page["title"] + (f": {desc}" if desc else ""))
        if sum(len(x) + 1 for x in index) <= MAX_INDEX:
            break
    write(out, rel, "\n".join(lines))
    write(out, f"index/{topic}.md", "\n".join(index))
    rows = lambda found: ["\t".join(map(str, (rel, *place(a, b), title, where))) for a, b, title, where in found]
    return rows(sections), rows(entries)


def describe(page):
    """One short sentence about the page: from its index, or its first paragraph."""
    text = page["desc"]
    if not text:
        for line, code in fence_lines(page["text"]):
            line = plain(line)
            if not code and len(line.split()) > 5 and line[0] not in "#|>-*" and not line.startswith("Source:"):
                text = line
                break
    text = re.sub(r"\s+", " ", plain(text)).replace("\t", " ")
    if len(text) > 150:
        text = text[:150].rsplit(" ", 1)[0] + "..."
    return "" if text.lower() == page["title"].lower() else text


def newest_version(pages):
    """The newest Claude Code version in the changelog page."""
    text = next((p["text"] for p in pages if p["id"] == "changelog"), "")
    found = re.search(r"(?m)^## (\d+\.\d+\.\d+)$", text)
    return found.group(1) if found else "unknown"


def build(pages, out, date):
    shutil.rmtree(out, ignore_errors=True)
    os.makedirs(out)
    rows = {"code": [], "apps": []}
    entries, topics = [], {"code": [], "apps": []}
    groups = {}
    for page in pages:
        groups.setdefault((page["part"], " > ".join(page["path"][:2])), []).append(page)
    for (part, label), members in groups.items():
        topic = f"{part}-{slug(label)}"
        found, named = write_topic(out, topic, label, members)
        rows[part] += found
        entries += named
        names = ", ".join(p["title"] for p in members)
        if len(names) > 100:
            names = names[:100].rsplit(",", 1)[0] + ", ..."
        topics[part].append(f"- `{topic}`: {names}")
    header = "file\tlines\toffset\tchars\t{}\t{}\n"
    for part in rows:
        write(out, f"HEADINGS-{part}.tsv", header.format("heading", "page") + "\n".join(rows[part]))
    write(out, "ENTRIES.tsv", header.format("entry", "page > section") + "\n".join(entries))
    with open(os.path.join(HERE, "SKILL.template.md"), encoding="utf-8") as h:
        text = h.read()
    values = {
        "name": NAME, "date": date, "code_version": newest_version(pages),
        "code_pages": sum(p["part"] == "code" for p in pages), "apps_pages": sum(p["part"] == "apps" for p in pages),
        "tokens": f"{sum(len(p['text']) for p in pages) / 4e6:.1f} million",
        "code_topics": "\n".join(topics["code"]), "apps_topics": "\n".join(topics["apps"]),
    }
    write(out, "SKILL.md", re.sub(r"\{\{(\w+)\}\}", lambda m: str(values[m.group(1)]), text))
    check(out, pages)
    return len(rows["code"]) + len(rows["apps"]), len(entries)


def read_tree(folder):
    files = {}
    for root, _dirs, names in os.walk(folder):
        for name in names:
            full = os.path.join(root, name)
            with open(full, encoding="utf-8", newline="") as h:
                files[os.path.relpath(full, folder).replace(os.sep, "/")] = h.read()
    return files


def check(folder, pages):
    """Raises BuildError if a limit is exceeded or an index points at the wrong place."""
    files = read_tree(folder)
    size = {rel: len(text.encode()) for rel, text in files.items()}
    for problem, found in (
        (f"more than {MAX_FILES} files", len(files) > MAX_FILES),
        (f"more than {MAX_BYTES:,} bytes", sum(size.values()) > MAX_BYTES),
        (f"a file over {MAX_FILE_BYTES:,} bytes", max(size.values()) > MAX_FILE_BYTES),
        (f"SKILL.md is over {MAX_SKILL_MD:,} characters", len(files["SKILL.md"]) > MAX_SKILL_MD),
        ("SKILL.md has a name or description that is not allowed",
         not re.match(r'---\nname: (?!.*(?:claude|anthropic|--))[a-z0-9][a-z0-9-]{0,62}[a-z0-9]\ndescription: "[^"<>\n]{1,1024}"\n---\n', files["SKILL.md"])),
    ):
        if found:
            raise BuildError(problem)
    lines = {rel: text.split("\n") for rel, text in files.items() if rel.startswith("docs/")}

    def text_at(rel, span, offset, chars):
        first, last = map(int, span.split(","))
        by_lines = "\n".join(lines[rel][first - 1:last]) + "\n"
        return by_lines if by_lines == files[rel][int(offset):int(offset) + int(chars)] else ""

    for table in ("HEADINGS-code.tsv", "HEADINGS-apps.tsv", "ENTRIES.tsv"):
        for row in files[table].rstrip("\n").split("\n")[1:]:
            cells = row.split("\t")
            text = "\n".join(plain(x.replace("\\|", "|")) for x in text_at(*cells[:4]).split("\n")) if len(cells) == 6 else ""
            if cells[4] not in re.sub(r" +", " ", text):
                raise BuildError(f"{table} points at the wrong place: {row[:140]!r}")
    listed = 0
    for rel, text in files.items():
        if rel.startswith("index/"):
            for place in re.findall(r"(?m)^- (\d+,\d+) \| (\d+) \| (\d+) \| ", text):
                listed += 1
                if not text_at("docs/" + rel[6:], *place).startswith("Source: http"):
                    raise BuildError(f"{rel} points at the wrong place: {place[0]}")
            if f"`{rel[6:-3]}`" not in files["SKILL.md"]:
                raise BuildError(f"SKILL.md does not list {rel}")
    if listed != len(pages):
        raise BuildError(f"{listed} pages indexed, {len(pages)} expected")


def package(skill, out, tag):
    """Writes the .skill file: a ZIP with one folder. It depends only on its contents. The date is
    in the file name only, so that a newer skill replaces an installed one."""
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, f"{FILE_NAME}-{tag}.skill")
    files = read_tree(skill)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
        for name in sorted(files, key=lambda p: (p != "SKILL.md", p)):
            item = zipfile.ZipInfo(f"{NAME}/{name}", (1980, 1, 1, 0, 0, 0))
            item.compress_type = zipfile.ZIP_DEFLATED
            item.external_attr = 0o644 << 16
            archive.writestr(item, files[name])
    return path


# ------------------------------------------------------------------- main


def choose_pages():
    """(pages to include, pages left out), from the two indexes and exclude.txt."""
    code, apps = get(CODE_INDEX), get(APPS_INDEX)
    if not code or not apps:
        raise BuildError("an index could not be downloaded")
    known = code_pages(code) + apps_pages(apps)
    if sum(p["part"] == "code" for p in known) < 100 or sum(p["part"] == "apps" for p in known) < 100:
        raise BuildError("an index lists far fewer pages than it should; its format has probably changed")
    pages, left_out, unused = select(known, exclusions())
    for rule in unused:
        print("WARNING: exclude.txt matches nothing with", "{} {}: {}".format(*rule))
    return pages, left_out


def load_pages():
    """Downloads and cleans the pages. All or nothing: a hole would look like "not documented"."""
    pages, left_out = choose_pages()
    print(f"Downloading {len(pages)} pages ({len(left_out)} left out)", flush=True)
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        for number, (page, text) in enumerate(zip(pages, pool.map(lambda p: get(p["url"] + ".md"), pages)), 1):
            page["source"] = text
            if number % 50 == 0:
                print(f"  {number}", flush=True)
    missing = sum(p["source"] is None for p in pages)
    if missing:
        raise BuildError(f"{missing} pages could not be downloaded; try again later")
    broken = [p for p in pages if re.match(r"\s*(<!doctype html|<html)", p["source"], re.I)]
    for page in broken:
        print(f"WARNING: left out, because the site returns website code for it: {page['url']}")
    if len(broken) > 5:
        raise BuildError(f"{len(broken)} pages came back as website code")
    pages = [p for p in pages if p not in broken]
    for page in pages:
        page["text"] = clean(page, page.pop("source"))
    return pages


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--list", action="store_true", help="show the selection and write nothing")
    args = parser.parse_args()
    work = os.path.join(HERE, "_build_tmp")
    try:
        if args.list:
            pages, left_out = choose_pages()
            group = None
            for page in pages:
                if (page["part"], page["path"]) != group:
                    group = (page["part"], page["path"])
                    print(f"\n{page['part']} group: {' > '.join(page['path'])}")
                print(f"  {page['id']:45} {page['title']}")
            print(f"\nIncluded: {len(pages)}. Left out: {len(left_out)}.")
            return
        pages = load_pages()
        date = datetime.date.today().isoformat()
        sections, entries = build(pages, os.path.join(work, "skill"), date)
        print(f"{len(pages)} pages, {sections} sections, {entries} table entries. Checks passed.")
        print("Wrote", package(os.path.join(work, "skill"), os.path.join(HERE, "dist"), date))
    except (BuildError, OSError) as error:
        sys.exit(f"ERROR: {error}\nNo skill was written.")
    finally:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    main()
