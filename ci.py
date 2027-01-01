#!/usr/bin/env python3
"""What CI runs. Works the same on GitHub Actions and on Forgejo Actions.

    python3 ci.py update      build, and commit and tag the result locally if it differs
    python3 ci.py publish     push it and make the release
    python3 ci.py release     release the checked-out tag (second host)

update always builds from the current pages and compares with the newest tag. It publishes nothing
if the skill would be the same apart from its date. Tags are dates: 2027-01-08, and 2027-01-08.2
for a second build on one day. build.json in each tag records the pages it was built from.
"""

import argparse
import base64
import datetime
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid

import build as builder

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "build.json")
SKILL = os.path.join(HERE, "skill")
WORK = os.path.join(HERE, "_ci_tmp")
TAG = re.compile(r"(\d{4}-\d{2}-\d{2})(?:\.(\d+))?")
BOT = ("-c", "user.name=github-actions[bot]",
       "-c", "user.email=41898282+github-actions[bot]@users.noreply.github.com")


def tag_order(tag):
    date, number = TAG.fullmatch(tag).groups()
    return date, int(number or 1)


def local_tags():
    return sorted((t for t in git("tag", "--list").split() if TAG.fullmatch(t)), key=tag_order)


def checkout(tag):
    """Unpacks the skill and build.json of a tag. Returns (skill folder, state)."""
    folder = os.path.join(WORK, "tag")
    shutil.rmtree(folder, ignore_errors=True)
    os.makedirs(folder)
    git("-c", "core.symlinks=false", "--work-tree", folder, "checkout", tag, "--", "skill", "build.json")
    git("reset", "-q")  # the line above also touches the index
    with open(os.path.join(folder, "build.json"), encoding="utf-8") as h:
        return os.path.join(folder, "skill"), json.load(h)


# ----------------------------------------------------------------- update


def compare(old, new):
    """{"new": titles, "changed": titles, "removed": titles}"""
    return {
        "new": [new[u]["title"] for u in new if u not in old],
        "changed": [new[u]["title"] for u in new if u in old and old[u]["hash"] != new[u]["hash"]],
        "removed": [old[u]["title"] for u in old if u not in new],
    }


def update():
    shutil.rmtree(WORK, ignore_errors=True)
    os.makedirs(WORK)
    try:
        pages = builder.load_pages()
        tags, tree = local_tags(), os.path.join(WORK, "skill")
        last = None
        if tags:
            # with the old date, so that the date alone doesn't count as a change
            published, last = checkout(tags[-1])
            builder.build(pages, tree, last["date"])
            if builder.read_tree(tree) == builder.read_tree(published):
                print(f"Nothing to publish: the skill would be the same as {tags[-1]}.")
                return
        date = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
        number = 1 + sum(tag_order(t)[0] == date for t in tags)
        tag = date if number == 1 else f"{date}.{number}"
        sections, entries = builder.build(pages, tree, date)
        print(f"{len(pages)} pages, {sections} sections, {entries} table entries. Checks passed.")
        now = {p["url"]: {"title": p["title"], "hash": hashlib.sha256(p["text"].encode()).hexdigest()[:16]} for p in pages}
        changes = compare(last["pages"], now) if last else {}
        state = {
            "date": date,
            "claude_code": builder.newest_version(pages),
            "count": len(pages),
            "previous": tags[-1] if tags else "",
            "changes": changes,
            "pages": now,
        }
        shutil.rmtree(SKILL, ignore_errors=True)
        shutil.move(tree, SKILL)
        with open(STATE, "w", encoding="utf-8") as h:
            json.dump(state, h, indent=1, ensure_ascii=False)
            h.write("\n")
        counts = ", ".join(f"{len(t)} {what}" for what, t in changes.items() if t) or "no page changes"
        first = f"{tag}: {counts} since {tags[-1]}" if last else f"{tag}: first build, {len(pages)} pages"
        more = [f"Claude Code docs up to version {state['claude_code']}."]
        for what, titles in changes.items():
            if titles:
                more += ["", f"{what.capitalize()}:"] + [f"- {t}" for t in titles]
        message = first + "\n\n" + "\n".join(more)
        git("add", "-A", "--", "skill", "build.json")
        if git("diff", "--cached", "--name-only"):
            git(*BOT, "commit", "-q", "-m", message)
        git(*BOT, "tag", "-a", tag, "-m", message)
        print("Built", first)
    finally:
        shutil.rmtree(WORK, ignore_errors=True)


# ---------------------------------------------------------------- publish


def env(name):
    value = os.environ.get(name, "")
    if not value:
        raise builder.BuildError(f"{name} is not set; this command runs in CI")
    return value


def git(*command, token=False):
    """git, with the CI token passed through the environment, so it is in no file and no command line."""
    extra = dict(os.environ)
    if token:
        login = base64.b64encode(f"x-access-token:{env('GITHUB_TOKEN')}".encode()).decode()
        extra.update(GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="http.extraheader",
                     GIT_CONFIG_VALUE_0=f"AUTHORIZATION: basic {login}")
    return subprocess.run(["git", *command], cwd=HERE, env=extra, check=True, stdout=subprocess.PIPE, text=True).stdout.strip()


def remote_tags():
    found = git("ls-remote", "--tags", "--refs", "origin", token=True)
    return [t for t in re.findall(r"refs/tags/(\S+)$", found, re.M) if TAG.fullmatch(t)]


def publish():
    """Pushes the new build, then releases every tag that has no release. Safe to run again."""
    branch = env("GITHUB_REF_NAME")
    default = re.search(r"^ref: refs/heads/(\S+)\tHEAD$", git("ls-remote", "--symref", "origin", "HEAD", token=True), re.M)
    if not default or default.group(1) != branch:
        raise builder.BuildError(f"this run is on the branch {branch}; start it on the default branch")
    there = remote_tags()
    new = [t for t in local_tags() if t not in there]
    if new:
        # all or nothing: a tag never exists without its commit on the branch
        git("push", "-q", "--atomic", "origin", f"HEAD:refs/heads/{branch}", *(f"refs/tags/{t}" for t in new), token=True)
        print("Pushed", ", ".join(new))
    done = {r["tag_name"] for r in all_releases() if not r["draft"]}
    missing = sorted(set(there + new) - done, key=tag_order)
    for tag in missing:
        release(tag)
    if not missing:
        print("Every build is released.")


# ---------------------------------------------------------------- release


def api(method, url, body=None, content_type="application/json"):
    data = json.dumps(body).encode() if isinstance(body, dict) else body
    request = urllib.request.Request(url, data=data, method=method, headers={
        "Authorization": f"token {env('GITHUB_TOKEN')}",
        "Accept": "application/json",
        "Content-Type": content_type,
        "User-Agent": "Claude-Docs-Skill",
    })
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            text = response.read()
    except urllib.error.HTTPError as error:
        detail = error.read()[:300].decode("utf-8", "replace")
        raise builder.BuildError(f"{method} {urllib.parse.urlsplit(url).path}: HTTP {error.code} {detail}")
    return json.loads(text) if text else None


def upload(made, path):
    name = os.path.basename(path)
    with open(path, "rb") as h:
        data = h.read()
    if os.environ.get("FORGEJO_ACTIONS") == "true":
        mark = uuid.uuid4().hex
        body = (f'--{mark}\r\nContent-Disposition: form-data; name="attachment"; filename="{name}"\r\n'
                "Content-Type: application/octet-stream\r\n\r\n").encode() + data + f"\r\n--{mark}--\r\n".encode()
        url = f"{env('GITHUB_API_URL')}/repos/{env('GITHUB_REPOSITORY')}/releases/{made['id']}/assets?name={name}"
        api("POST", url, body, f"multipart/form-data; boundary={mark}")
    else:
        url = made["upload_url"].split("{")[0] + "?name=" + urllib.parse.quote(name)
        api("POST", url, data, "application/octet-stream")


def notes(state, file):
    lines = [
        f"{state['count']} pages of the Claude Code docs and the Claude help center, as of {state['date']}. "
        f"Covers Claude Code up to version {state['claude_code']}.",
        "",
        f"`{file}` is the skill. Its SHA-256 checksum is in `SHA256SUMS`.",
    ]
    if state["previous"]:
        lines += ["", f"## Changes since {state['previous']}"]
        for what, titles in state["changes"].items():
            if titles:
                lines += ["", f"**{len(titles)} {what}**", ""]
                # in code marks, so that nothing in a title works as a link or a mention
                lines += [f"- `{t.replace('`', '')}`" for t in titles[:100]]
                if len(titles) > 100:
                    lines.append(f"- and {len(titles) - 100} more")
        if not any(state["changes"].values()):
            lines += ["", "The pages are the same; the way the skill is built changed."]
    lines += ["", "Built automatically; nobody has read the changes. Not made or endorsed by Anthropic, "
                  "which the documentation text belongs to."]
    return "\n".join(lines)


def releases_url():
    return f"{env('GITHUB_API_URL')}/repos/{env('GITHUB_REPOSITORY')}/releases"


def all_releases():
    found, page = [], 1
    while True:
        part = api("GET", f"{releases_url()}?per_page=50&limit=50&page={page}")
        found += part
        if not part:
            return found
        page += 1


def release(tag):
    """Packages the tag's own files and releases them: draft, files, then public, so that a
    release is never visible without its files."""
    base = releases_url()
    known = [r for r in all_releases() if r["tag_name"] == tag]
    if any(not r["draft"] for r in known):
        print(f"{tag} is already released.")
        return
    for stale in known:  # left behind by a run that failed halfway
        api("DELETE", f"{base}/{stale['id']}")
    if not git("tag", "--list", tag):
        git("fetch", "-q", "--depth", "1", "origin", f"+refs/tags/{tag}:refs/tags/{tag}", token=True)
    latest = tag == max(set(remote_tags()) | {tag}, key=tag_order)

    try:
        skill, state = checkout(tag)
        file = builder.package(skill, os.path.join(WORK, "dist"), tag)
        sums = os.path.join(WORK, "dist", "SHA256SUMS")
        with open(file, "rb") as f, open(sums, "w", encoding="utf-8") as h:
            h.write(f"{hashlib.sha256(f.read()).hexdigest()}  {os.path.basename(file)}\n")
        made = api("POST", base, {
            "tag_name": tag, "name": f"Claude docs {tag}",
            "body": notes(state, os.path.basename(file)), "draft": True,
        })
        for path in (file, sums):
            upload(made, path)
        api("PATCH", f"{base}/{made['id']}", {"draft": False, "tag_name": tag, "make_latest": "true" if latest else "false"})
        print("Released", tag)
    finally:
        shutil.rmtree(WORK, ignore_errors=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=("update", "publish", "release"))
    args = parser.parse_args()
    try:
        if args.command == "update":
            update()
        elif args.command == "publish":
            publish()
        else:
            tag = env("GITHUB_REF_NAME")
            if not TAG.fullmatch(tag):
                raise builder.BuildError(f"{tag} is not a skill tag")
            release(tag)
    except (builder.BuildError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(f"ERROR: {error}\nNothing more was published.")


if __name__ == "__main__":
    main()
