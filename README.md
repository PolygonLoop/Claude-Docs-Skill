# Claude-Docs-Skill

This repository contains a skill with the Claude Code documentation and the Claude help center, for offline lookups. The agent searches an index and reads only the section it needs, instead of fetching whole web pages.

It is a skill as the Agent Skills standard defines it. For information about the standard, see [agentskills.io](https://agentskills.io).

Builds are automatic. Nobody reads the changes before they are published here. Not made or endorsed by Anthropic.

## Use it

Download `claude-docs-YYYY-MM-DD.skill` from the [latest release](../../releases/latest) and add it to your agent. The same files are in [`skill/`](skill/), unpacked.

The skill is called `cc-docs-skill`, because Anthropic reserves the word "claude" in skill names. The name never changes, so a new version replaces an installed one.

To try it:

> In Claude Code, what does ANTHROPIC_MODEL do?

## What is in it

- **Claude Code:** terminal, editors, cloud and desktop, settings, permissions, hooks, MCP, skills, subagents, plugins, code review, commands, environment variables, error messages, and the newest 50 versions of the changelog.
- **Claude apps:** chats, projects, memory, artifacts, connectors, Cowork, Claude Desktop, Claude in Chrome, and account basics.

Left out: the Agent SDK and the API, plans and billing, Team and Enterprise administration, gateways, cloud providers, mobile apps, and privacy and legal. [`exclude.txt`](exclude.txt) has the exact list.

Three indexes say where everything is: `HEADINGS-code.tsv`, `HEADINGS-apps.tsv`, and `ENTRIES.tsv` for named things such as settings, flags, commands and error messages.

## Versions

The pages are checked every week. If anything changed, a new release appears, named by date, with a list of the new, changed and removed pages. Every version stays available under [Releases](../../releases).

## Build it yourself

```
python3 build.py
```

Needs Python 3.8 or newer and nothing else. It downloads about 15 MB and writes the `.skill` file to `dist/`. To build with other pages, edit `exclude.txt`; `python3 build.py --list` shows every page with its group and name.

Front matter, notes to crawlers and images are removed from the pages, and links between them are shortened. The wording is not changed.

## Rights

The documentation text belongs to Anthropic. This repository claims no rights in it and grants none.
