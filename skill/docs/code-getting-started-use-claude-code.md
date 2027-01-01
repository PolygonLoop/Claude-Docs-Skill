Source: https://code.claude.com/docs/en/memory

# How Claude remembers your project

> Give Claude persistent instructions with CLAUDE.md or AGENTS.md files, and let Claude accumulate learnings automatically with auto memory.

Each Claude Code session begins with a fresh context window. CLAUDE.md files and auto memory carry knowledge across sessions:

* **CLAUDE.md files**: instructions you write to give Claude persistent context. Claude can also read a repository's `AGENTS.md` files in place of CLAUDE.md
* **Auto memory**: notes Claude writes itself based on your corrections and preferences

This page covers how to:

* Write and organize CLAUDE.md files
* Use an existing AGENTS.md as your project instructions
* Scope rules to specific file types with `.claude/rules/`
* Configure auto memory so Claude takes notes automatically
* Troubleshoot (section: Troubleshoot memory issues) when instructions aren't being followed

## CLAUDE.md vs auto memory

Use CLAUDE.md files when you want to guide Claude's behavior. Auto memory lets Claude learn from your corrections without manual effort.

| | CLAUDE.md files | Auto memory |
| :- | :- | :- |
| **Who writes it** | You | Claude |
| **What it contains** | Instructions and rules | Learnings and patterns |
| **Scope** | Project, user, or org | Per repository, shared across worktrees |
| **Loaded into** | Every session | Sessions with auto memory on (section: Enable or disable auto memory), up to the first 200 lines or 25KB of `MEMORY.md` (section: How it works) |
| **Use for** | Coding standards, workflows, project architecture | Your preferences, corrections you give Claude, project context Claude can't derive from the code |

Subagents can also maintain their own auto memory. See [subagent configuration](/docs/en/sub-agents) for details.

Claude treats CLAUDE.md files and auto memory as context. They aren't enforced configuration. To block an action regardless of what Claude decides, use a [PreToolUse hook](/docs/en/hooks-guide) instead. The more specific and concise your instructions, the more consistently Claude follows them.

## CLAUDE.md files

CLAUDE.md files are markdown files that give Claude persistent instructions for a project, your personal workflow, or your entire organization. You write these files in plain text; Claude reads them at the start of every session. If your repository uses `AGENTS.md` instead, see AGENTS.md.

### When to add to CLAUDE.md

Treat CLAUDE.md as the place you write down what you'd otherwise re-explain. Add to it when:

* Claude makes the same mistake a second time
* A code review catches something Claude should have known about this codebase
* You type the same correction or clarification into chat that you typed last session
* A new teammate would need the same context to be productive

Keep it to facts Claude should hold in every session: build commands, conventions, project layout, "always do X" rules. If an entry is a multi-step procedure or only matters for one part of the codebase, move it to a [skill](/docs/en/skills) or a path-scoped rule instead. The [extension overview](/docs/en/features-overview) covers when to use each mechanism.

### Choose where to put CLAUDE.md files

CLAUDE.md files can live in several locations, each with a different scope. The table below lists them in load order, from broadest scope to most specific, so a project instruction appears in context after a user instruction.

| Scope | Location | Purpose | Use case examples | Shared with |
| - | - | - | - | - |
| **Managed policy** | • macOS: `/Library/Application Support/ClaudeCode/CLAUDE.md` • Linux and WSL: `/etc/claude-code/CLAUDE.md` • Windows: `C:\Program Files\ClaudeCode\CLAUDE.md` | Organization-wide instructions managed by IT/DevOps | Company coding standards, security policies, compliance requirements | All users in organization |
| **User instructions** | `~/.claude/CLAUDE.md`, or `CLAUDE.md` in the directory you set as [`CLAUDE_CONFIG_DIR`](/docs/en/env-vars) | Personal preferences for all projects | Code styling preferences, personal tooling shortcuts | Only you (all projects) |
| **Project instructions** | `./CLAUDE.md` or `./.claude/CLAUDE.md`. See AGENTS.md for when `./AGENTS.md` loads instead of or alongside them | Team-shared instructions for the project | Project architecture, coding standards, common workflows | Team members via source control |
| **Local instructions** | `./CLAUDE.local.md` | Personal project-specific preferences; add to `.gitignore` | Your sandbox URLs, preferred test data | Only you (current project) |

CLAUDE.md and CLAUDE.local.md files in the directory hierarchy above the working directory are loaded at launch. Files in subdirectories load on demand. See How CLAUDE.md files load for when they load and the full resolution order.

For large projects, you can break instructions into topic-specific files using project rules. Rules let you scope instructions to specific file types or subdirectories.

### Set up a project CLAUDE.md

A project CLAUDE.md can be stored in either `./CLAUDE.md` or `./.claude/CLAUDE.md`. Create this file and add instructions that apply to anyone working on the project: build and test commands, coding standards, architectural decisions, naming conventions, and common workflows. These instructions are shared through version control, so focus on project-level standards rather than personal preferences.

To confirm the file loaded, run [`/context all`](/docs/en/commands) in a new session and check the list under **Memory files**.

> [!TIP]
>
> Run `/init` to generate a starting CLAUDE.md automatically. Claude analyzes your codebase and creates a file with build commands, test instructions, and project conventions it discovers. If a CLAUDE.md already exists, `/init` suggests improvements rather than overwriting it. Refine from there with instructions Claude wouldn't discover on its own.
>
> For an interactive multi-phase flow instead, set the `CLAUDE_CODE_NEW_INIT` environment variable to `1` before you run `/init`. Set it in your shell or in the `env` block of a settings file, as shown in [Set environment variables](/docs/en/env-vars). With it set, `/init` asks which artifacts to set up: CLAUDE.md files, skills, and hooks. It then explores your codebase with a subagent, fills in gaps via follow-up questions, and presents a reviewable proposal before writing any files. The variable only changes how `/init` runs, so you can leave it set.

### Write effective instructions

Claude treats CLAUDE.md files as context, not enforced configuration, so how you write instructions affects how reliably Claude follows them. Write instructions that are concrete enough to verify:

* "Use 2-space indentation" instead of "Format code properly"
* "Run `npm test` before committing" instead of "Test your changes"
* "API handlers live in `src/api/handlers/`" instead of "Keep files organized"

Keep your files short, organized, and consistent:

* **Size**: target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence. Move instructions that matter for only part of the codebase into path-scoped rules (section: Path-specific rules), which load only when Claude works with matching files. Imports (section: Import additional files) help you organize a long file but don't reduce its context cost, because imported files load together with the CLAUDE.md that imports them.
* **Structure**: group related instructions under markdown headers and bullets. Organized sections are easier for Claude to follow than dense paragraphs.
* **Consistency**: if two instructions contradict each other, Claude may pick one arbitrarily. Review your CLAUDE.md files, nested CLAUDE.md files in subdirectories, and `.claude/rules/` periodically to remove outdated or conflicting instructions. To have Claude find them for you, run a prompt audit (section: Audit your instruction files).

#### Audit your instruction files

To have Claude check your instruction files for outdated or conflicting content, run `/doctor prompt-audit` in a session. Claude looks for problems such as instructions written for older models, references to files or commands that don't exist, and files that contradict each other. You get a report of findings with proposed edits, and nothing in your files changes until you ask Claude to apply them.

By default, the audit covers your CLAUDE.md, CLAUDE.local.md, and AGENTS.md files, plus the rules, skills, commands, subagents, and output styles under `.claude/` and `~/.claude/`. To audit one file or directory instead, pass its path, for example `/doctor prompt-audit .claude/skills/deploy`.

The audit runs through the bundled `/claude-api` skill. It's unavailable while that skill is turned off in [`skillOverrides`](/docs/en/skills) or with [`disableBundledSkills`](/docs/en/settings-reference). `/doctor prompt-audit` requires Claude Code v2.1.283 or later.

### Import additional files

CLAUDE.md files can import additional files using `@path/to/import` syntax. Imported files are expanded and loaded into context alongside the CLAUDE.md that references them.

Relative paths resolve relative to the file containing the import, not the working directory. Imported files can recursively import other files, with a maximum depth of four hops.

> [!NOTE]
>
> On Windows, write import paths with forward slashes, as in `@C:/Users/me/docs/api-conventions.md`. If you separate folders with backslashes, the file isn't loaded.

To import a file whose path contains spaces, put a backslash before each space. Without the backslashes, the path ends at the first space, even when the import is on a line of its own. A path wrapped in quotes isn't imported at all, with or without the backslashes. This import loads a file from a folder named `Design Docs`:

```text theme={null}
- API conventions @Design\ Docs/api-conventions.md
```

Import parsing skips Markdown code spans and fenced code blocks. To mention a path in your CLAUDE.md without importing it, wrap it in backticks: writing `` `@README.md` `` keeps the text literal, while `@README.md` outside backticks imports the file.

To pull in a README, package.json, and a workflow guide, reference them with `@` syntax anywhere in your CLAUDE.md:

```text theme={null}
See @README.md for project overview and @package.json for available npm commands for this project.

# Additional Instructions
- git workflow @docs/git-instructions.md
```

For private per-project preferences that shouldn't be checked into version control, create a `CLAUDE.local.md` at the project root. It loads alongside `CLAUDE.md` and is treated the same way. Add `CLAUDE.local.md` to your `.gitignore` so it isn't committed.

If you work across multiple git worktrees of the same repository, a gitignored `CLAUDE.local.md` only exists in the worktree where you created it. To share personal instructions across worktrees, import a file from your home directory instead:

```text theme={null}
# Individual Preferences
- @~/.claude/my-project-instructions.md
```

> [!WARNING]
>
> An import in a project-level memory file is external when its path resolves outside your working directory, like the home directory import above. The first time you start an interactive terminal session in a project with external imports, Claude Code shows an approval dialog listing the files. If you decline, the imports stay disabled and the dialog doesn't appear again.
>
> Claude Code shows the dialog to protect you from files other people commit to a shared project. User-scope memory files, such as `~/.claude/CLAUDE.md` and `~/.claude/rules/`, are files you wrote yourself. Except in [Cowork](https://claude.com/product/cowork) sessions on your desktop, Claude Code loads their imports without the dialog and trusts them like the rest of your personal configuration.

### How CLAUDE.md files load

Claude Code loads `CLAUDE.md` and `CLAUDE.local.md` from your current working directory and the directories above it. If you start in `/app`, put your instructions in `/app/CLAUDE.md` instead of `/CLAUDE.md`, because Claude Code skips the filesystem root when it checks parent directories.

All discovered files are concatenated into context rather than overriding each other. Across the directory tree, content is ordered from the highest directory down to your working directory, so instructions closer to where you launched Claude are read last. Within each directory, `CLAUDE.local.md` is appended after `CLAUDE.md`, so your personal notes are the last thing Claude reads at that level.

Claude also discovers `CLAUDE.md` and `CLAUDE.local.md` files in subdirectories under your current working directory. Instead of loading them at launch, Claude Code loads each one once Claude reads, writes, or edits another file in that subdirectory. Reading includes viewing the file with a Bash command that [counts as a read](/docs/en/tools-reference), such as `cat` or `head` on a single file. For files inside a worktree under `.claude/worktrees/`, see [Isolate subagents with worktrees](/docs/en/worktrees).

For example, if your repository is `shop/` and you start Claude Code in `shop/api/`, the files load at two different times:

* **At launch**: Claude Code loads the repository-wide `shop/CLAUDE.md` first, then `shop/api/CLAUDE.md`, then your personal notes in `shop/api/CLAUDE.local.md`.
* **Later**: Claude Code loads `shop/api/tests/CLAUDE.md` once Claude reads, writes, or edits another file in `tests/`.

This diagram shows where each of those files is and when it loads:

If you work in a large monorepo where other teams' CLAUDE.md files get picked up, use `claudeMdExcludes` to skip them. For the full layout of root and per-directory CLAUDE.md files and rules, see [Monorepos and large repos](/docs/en/large-codebases).

Block-level HTML comments (`<!-- maintainer notes -->`) in CLAUDE.md files are stripped before the content is injected into Claude's context. Use them to leave notes for human maintainers without spending context tokens on them. Comments inside code blocks are preserved. When you open a CLAUDE.md file directly with the Read tool, comments remain visible.

#### Load from additional directories

The `--add-dir` flag gives Claude access to additional directories outside your main working directory. By default, CLAUDE.md files from these directories are not loaded.

To also load memory files from additional directories, set the `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD` environment variable:

```bash theme={null}
CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1 claude --add-dir ../shared-config
```

The inline form sets the variable for that one launch in Bash or Zsh. To keep it on for every session, add it to the `env` block in `~/.claude/settings.json` as shown in [Set environment variables](/docs/en/env-vars).

With the variable set, Claude Code loads the additional directory's `CLAUDE.md`, `.claude/CLAUDE.md`, `CLAUDE.local.md`, and `.claude/rules/*.md` files except rules that set a `paths` field (section: Path-specific rules). `CLAUDE.local.md` is skipped if you exclude `local` from [`--setting-sources`](/docs/en/cli-reference).

### Organize rules with `.claude/rules/`

For larger projects, you can organize instructions into multiple files using the `.claude/rules/` directory. This keeps instructions modular and easier for teams to maintain. Rules can also be scoped to specific file paths (section: Path-specific rules), so they only load into context when Claude works with matching files, reducing noise and saving context space.

> [!NOTE]
>
> Rules load into context every session or when matching files are opened. For task-specific instructions that don't need to be in context all the time, use [skills](/docs/en/skills) instead, which only load when you invoke them or when Claude determines they're relevant to your prompt.

#### Set up rules

Place markdown files in your project's `.claude/rules/` directory. Each file should cover one topic, with a descriptive filename like `testing.md` or `api-design.md`. All `.md` files are discovered recursively, so you can organize rules into subdirectories like `frontend/` or `backend/`:

```text theme={null}
your-project/
├── .claude/
│   ├── CLAUDE.md           # Main project instructions
│   └── rules/
│       ├── code-style.md   # Code style guidelines
│       ├── testing.md      # Testing conventions
│       └── security.md     # Security requirements
```

Rules without `paths` frontmatter (section: Path-specific rules) are loaded at launch with the same priority as `.claude/CLAUDE.md`.

A subdirectory's `.claude/rules/` files load on demand, like that subdirectory's CLAUDE.md.

Project rules are skipped if you exclude `project` from [`--setting-sources`](/docs/en/cli-reference). Before v2.1.211, rules that load on demand, including path-scoped rules and rules in nested `.claude/rules/` directories, loaded even when `project` was excluded.

#### Path-specific rules

Rules can be scoped to specific files using YAML frontmatter with the `paths` field. These conditional rules only apply when Claude is working with files matching the specified patterns.

```markdown theme={null}
---
paths:
  - "src/api/**/*.ts"
---

# API Development Rules

- All API endpoints must include input validation
- Use the standard error response format
- Include OpenAPI documentation comments
```

A path-scoped rule loads when Claude uses the Read, Write, or Edit tool on a matching file. It also loads when Claude views a matching file with a Bash command that [counts as a read](/docs/en/tools-reference), such as `cat` or `head` on a single file.

If Claude changes a matching file with a shell command such as `sed -i`, the path-scoped rule doesn't load. To give Claude the rule's instructions for those changes too, put the instructions in a rule that loads when a session starts (section: Set up rules).

Each pattern in `paths` is relative to the rule's base directory:

* **Project rules**: the directory that contains the rule's `.claude` folder
* **User-level rules**: the session's [primary working directory](/docs/en/permissions)

To have path-scoped rules load for files in a sibling git worktree, start Claude Code in that worktree or [move the session there with `/cd`](/docs/en/permissions).

Use glob patterns in the `paths` field to match files by extension, directory, or any combination:

| Pattern | Matches |
| - | - |
| `**/*.ts` | `.ts` files anywhere under the base directory |
| `src/**/*` | All files under the base directory's `src/` |
| `*.md` | `.md` files anywhere under the base directory |
| `/*.md` | `.md` files directly in the base directory, not in subfolders |
| `src/components/*.tsx` | `.tsx` files directly in the base directory's `src/components/`, not in subfolders |

Glob syntax treats `[` as the start of a bracket expression such as `[abc]`. A pattern with a `[` that can't be read as a bracket expression, such as `photos [2024/**`, is invalid: it matches nothing, and the rule's other patterns keep working. To match a literal `[` in a file name, escape it inside single quotes, as in `'photos \[2024/**'`.

You can specify multiple patterns and use brace expansion to match multiple extensions in one pattern:

```markdown theme={null}
---
paths:
  - "src/**/*.{ts,tsx}"
  - "lib/**/*.ts"
  - "tests/**/*.test.ts"
---
```

Each brace group multiplies the number of expanded patterns: `src/*.{ts,tsx}` expands to two patterns, and `{a,b}/{c,d}/*.{ts,tsx}` to eight. To keep expansion bounded, a rule's whole `paths` list shares one budget of 1,000 expanded patterns and 4 MiB, and patterns without braces don't count against it.

Claude Code uses any pattern that would exceed the budget unexpanded, and its literal braces match no files.

#### Rule frontmatter reference

Configure a rule with YAML [frontmatter](/docs/en/glossary) between `---` markers at the top of the file. `paths` is the only field Claude Code reads from a rule; any other field is ignored without an error. Claude Code removes the frontmatter before loading the rule into context.

| Field | Required | Description |
| :- | :- | :- |
| `paths` | No | Glob patterns that scope the rule to matching files (section: Path-specific rules). Accepts a YAML list or a comma-separated string |

If the YAML between the markers doesn't parse, Claude Code ignores the frontmatter and loads the rule as if it had no `paths`. Run `claude --debug` to see the parse error.

#### Share rules across projects with symlinks

The `.claude/rules/` directory supports symlinks, so you can maintain a shared set of rules and link them into multiple projects.

Claude Code treats a symlink whose target is outside your working directory like an external import (section: Import additional files). The linked rules don't load until you approve external imports for the project, and after that only the ones without a `paths` field (section: Path-specific rules) load. To load shared rules without that approval, keep them in `~/.claude/rules/` (section: User-level rules), where they apply to every project on your machine.

This example links both a shared directory and an individual file:

```bash theme={null}
ln -s ~/shared-claude-rules .claude/rules/shared
ln -s ~/company-standards/security.md .claude/rules/security.md
```

If you point a `.claude/rules/` or `CLAUDE.md` symlink at a network path such as the UNC share `\\server\share` or a path under `/net` or `/Network`, the linked instructions don't load. Claude Code doesn't follow the link, because looking up such a path can contact the host it names. `\\wsl$` paths don't count as network paths.

#### User-level rules

Personal rules in `~/.claude/rules/` apply to every project on your machine. If you set [`CLAUDE_CONFIG_DIR`](/docs/en/env-vars), keep them in the `$CLAUDE_CONFIG_DIR/rules/` folder instead. To keep using your existing rules, make that folder a symlink to `~/.claude/rules`.

Use personal rules for preferences you want in every project:

```text theme={null}
~/.claude/rules/
├── preferences.md    # Your personal coding preferences
└── workflows.md      # Your preferred workflows
```

Claude Code loads user-level rules before project rules, so a project rule appears later in Claude's context than a user rule. Neither set overrides the other: if a user rule and a project rule conflict, Claude may follow either one, so keep the two consistent.

### Manage CLAUDE.md for large teams

For organizations deploying Claude Code across teams, you can centralize instructions and control which CLAUDE.md files are loaded.

#### Deploy organization-wide CLAUDE.md

Organizations can deploy a centrally managed CLAUDE.md that applies to all users on a machine. Developers can exclude other CLAUDE.md files with the `claudeMdExcludes` setting, but not this one. If a developer starts a session with CLAUDE.md loading turned off altogether, that session doesn't load the managed content either. Use the file for guidance, and enforce rules with [managed settings](/docs/en/managed-settings) such as `permissions.deny`.

**1. Create the file at the managed policy location**

* macOS: `/Library/Application Support/ClaudeCode/CLAUDE.md`
* Linux and WSL: `/etc/claude-code/CLAUDE.md`
* Windows: `C:\Program Files\ClaudeCode\CLAUDE.md`

**2. Deploy with your configuration management system**

Use MDM, Group Policy, Ansible, or similar tools to distribute the file across developer machines.

The `claudeMd` key lets you put managed CLAUDE.md content directly inside `managed-settings.json` instead of deploying a separate file.

**Scope**: all users on the machine, in any repository. For repository-specific guidance, commit a project CLAUDE.md instead.

**Precedence**: same as a managed CLAUDE.md file. Loads before user and project CLAUDE.md.

**Where it's honored**: managed and policy settings only. Setting `claudeMd` in user, project, or local settings has no effect.

The example below adds behavioral instructions directly in a managed settings file:

```json theme={null}
{
  "claudeMd": "Always run `make lint` before committing.\nNever push directly to main."
}
```

A managed CLAUDE.md and [managed settings](/docs/en/managed-settings) serve different purposes. Use settings for technical enforcement and CLAUDE.md for behavioral guidance:

| Concern | Configure in |
| :- | :- |
| Block specific tools, commands, or file paths | Managed settings: `permissions.deny` |
| Enforce sandbox isolation | Managed settings: `sandbox.enabled` |
| Environment variables and API provider routing | Managed settings: `env` |
| Login method and organization restrictions | Managed settings: `forceLoginMethod`, `forceLoginOrgUUID` |
| Code style and quality guidelines | Managed CLAUDE.md |
| Data handling and compliance reminders | Managed CLAUDE.md |
| Behavioral instructions for Claude | Managed CLAUDE.md |

Settings rules are enforced by the client regardless of what Claude decides to do. CLAUDE.md instructions shape Claude's behavior but are not a hard enforcement layer.

#### Exclude specific CLAUDE.md files

In large monorepos, ancestor CLAUDE.md files may contain instructions that aren't relevant to your work. The `claudeMdExcludes` setting lets you skip specific files by path or glob pattern. You can't exclude a managed CLAUDE.md file with `claudeMdExcludes`.

This example excludes a top-level CLAUDE.md and a rules directory from a parent folder. Add it to `.claude/settings.local.json` so the exclusion stays local to your machine:

```json theme={null}
{
  "claudeMdExcludes": [
    "**/monorepo/CLAUDE.md",
    "/home/user/monorepo/other-team/.claude/rules/**"
  ]
}
```

Patterns are matched against absolute file paths using glob syntax. You can configure `claudeMdExcludes` at any [settings layer](/docs/en/settings): user, project, local, or managed policy. Arrays merge across layers.

To exclude a rules file you reach through a symlink (section: Share rules across projects with symlinks), whether the file or its directory is the link, write the pattern against either path: the file's path under `.claude/rules/` or its link target. A pattern that matches either path excludes the file. Before v2.1.239, only a pattern that matched the link target excluded the file.

## AGENTS.md

Claude Code can read [`AGENTS.md`](/docs/en/glossary) as your project instructions, so a repository already set up for other coding agents works without adding a `CLAUDE.md`, an import, or a setting. This table shows what Claude reads by default for each combination of instruction files in your repository:

| Your repository has | Claude reads |
| :- | :- |
| An `AGENTS.md`, and no `CLAUDE.md` or `CLAUDE.local.md` in your working directory or above it | Your `AGENTS.md` |
| An `AGENTS.md` and a `CLAUDE.md` or `CLAUDE.local.md` in your working directory or above it | Your `CLAUDE.md` files only |
| A `CLAUDE.md` that already imports `AGENTS.md` (section: Share one file with other coding tools) | Your `CLAUDE.md`, with `AGENTS.md` included through the import |

To change the default, for example to have Claude always read both files, read only `CLAUDE.md`, or read only your organization's managed instructions, change the **Project instructions** setting (section: Choose which instruction files load).

> [!NOTE]
>
> Reading `AGENTS.md` directly requires Claude Code v2.1.277 or later. In some sessions Claude can't read `AGENTS.md`, so import it from a `CLAUDE.md` (section: Share one file with other coding tools) there instead.

### When Claude Code reads AGENTS.md

By default, Claude reads `AGENTS.md` only when you have no `CLAUDE.md` in your working directory or above it. Here's which of your files count for that check:

* **Count, so Claude reads them instead of `AGENTS.md`**: a `CLAUDE.md`, `.claude/CLAUDE.md`, or `CLAUDE.local.md` in your working directory or a directory above it
* **Don't count, and keep loading alongside `AGENTS.md`**: your `~/.claude/CLAUDE.md`, your organization's managed `CLAUDE.md`, and `.claude/rules/` files

When none count, here's what Claude reads:

* **At session start**: every `AGENTS.md` and `.claude/AGENTS.md` in your working directory and the directories above it
* **As Claude works in subdirectories**: a subdirectory's `AGENTS.md`, when Claude opens a file there with the Read tool and that subdirectory has none of the three `CLAUDE.md` files of its own
* **Inside each `AGENTS.md`**: `@path` imports (section: Import additional files) are expanded, `claudeMdExcludes` patterns apply, and subagents that [start without project instructions](/docs/en/sub-agents) start without these files too
* **Not read**: `AGENTS.local.md`, `AGENTS.override.md`, or anything under a `.agents/` directory

> [!NOTE]
>
> Because `CLAUDE.local.md` counts, adding one to keep your own uncommitted instructions in a project that relies on `AGENTS.md` stops Claude from reading `AGENTS.md` for you. To keep your `CLAUDE.local.md` and still have Claude read `AGENTS.md`, set **Project instructions** to `claude-md-and-agents-md` (section: Choose which instruction files load).

### Choose which instruction files load

To change which files Claude reads, type `/config` in a terminal session to open the settings panel, then set **Project instructions** to one of these values:

| Value | What Claude reads |
| :- | :- |
| `claude-md-or-agents-md` | Your `CLAUDE.md` files, or your `AGENTS.md` files when you have no `CLAUDE.md` or `CLAUDE.local.md` in your working directory or above it. This is the default |
| `claude-md-and-agents-md` | Your `CLAUDE.md` and `AGENTS.md` files together, each directory's `CLAUDE.md` files first and its `AGENTS.md` after them. Claude Code skips an `AGENTS.md` it has already loaded, so one that your `CLAUDE.md` imports or symlinks to isn't read twice |
| `claude-md` | Your `CLAUDE.md` files only |
| `managed-only` | Only the managed `CLAUDE.md` and auto memory at launch. Your project, local, and user `CLAUDE.md` files, your `.claude/rules/` files, and every `AGENTS.md` are excluded. A subdirectory's `CLAUDE.md` and `.claude/rules/` files, and path-scoped rules (section: Path-specific rules), still load on demand |

You can also set the value in a settings file instead of `/config`. Add it to [`pluginConfigs`](/docs/en/settings-reference) under `cc-plugin-agents-md@builtin`, the ID of the built-in plugin that reads `AGENTS.md`. Claude Code reads the entry from `~/.claude/settings.json`, a `--settings` file, or [managed settings](/docs/en/managed-settings), and ignores it in project and local settings files. This example has Claude read both files:

```json settings.json theme={null}
{
  "pluginConfigs": {
    "cc-plugin-agents-md@builtin": {
      "options": { "instructionFiles": "claude-md-and-agents-md" }
    }
  }
}
```

Before v2.1.285, the plugin's ID was `agents-md@builtin`, and Claude Code ignored an entry under `cc-plugin-agents-md@builtin`. If earlier versions also read your settings file, use `agents-md@builtin` there. Claude Code v2.1.285 and later reads an entry under either ID.

Your change applies from the next message you send and in every new session.

### When AGENTS.md support is unavailable

In these sessions Claude reads `CLAUDE.md` files only, and **Project instructions** doesn't appear in the `/config` settings panel:

* You're on a Claude Code version before v2.1.277
* You used `/plugin` to disable the built-in plugin that reads `AGENTS.md`
* In some cases, it's your [first session after you upgrade](/docs/en/env-vars) from v2.1.276 or earlier. Claude reads `AGENTS.md` from your next session on

Before v2.1.281, some sessions, such as those on Amazon Bedrock or with telemetry disabled, read `CLAUDE.md` files only. On those versions, update Claude Code. To give Claude your `AGENTS.md` in any of these sessions, import it from a `CLAUDE.md` (section: Share one file with other coding tools).

### Where AGENTS.md differs from CLAUDE.md

An `AGENTS.md` that Claude reads through the **Project instructions** setting differs from a `CLAUDE.md` in these places:

| | `CLAUDE.md` | `AGENTS.md` read through the setting |
| :- | :- | :- |
| Directories you add with `--add-dir` while `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD` (section: Load from additional directories) is set | Their `CLAUDE.md` loads | Their `AGENTS.md` doesn't load |
| An `@path` import of a file outside your working directory | Claude Code asks you to approve external imports (section: Import additional files) when an interactive terminal session starts | Loads only if you already approved external imports for this project, with no prompt |

### Remove an earlier AGENTS.md workaround

If you set Claude Code up to read `AGENTS.md` before it did so on its own, here's what to do with each common setup:

* **A `CLAUDE.md` containing `@AGENTS.md`**: you can leave it. Remove the `CLAUDE.md` if it contains nothing else, or keep it if some of your sessions can't load `AGENTS.md` directly.
* **A `CLAUDE.md` that tells Claude in words to read `AGENTS.md`**: Claude sees `AGENTS.md` only if it decides to open the file. Delete the `CLAUDE.md` so Claude reads `AGENTS.md` directly, or replace the sentence with an `@AGENTS.md` import.
* **A `CLAUDE.md` symlinked to `AGENTS.md`**: nothing, or delete the symlink. Either way Claude reads the content once.
* **A `SessionStart` hook that prints `AGENTS.md`**: remove it. Once Claude reads `AGENTS.md` directly, the hook adds a second copy to the context.

### Share one file with other coding tools

When Claude isn't reading your `AGENTS.md` directly, you can still keep it as the one file every tool shares by putting an `@AGENTS.md` import in a `CLAUDE.md` next to it. Do this when your project also has a `CLAUDE.md`, when you've set **Project instructions** to `claude-md`, or in sessions that can't load `AGENTS.md`.

Add any Claude-specific instructions below the import:

```markdown CLAUDE.md theme={null}
@AGENTS.md

## Claude Code

Use plan mode for changes under `src/billing/`.
```

If you don't need Claude-specific content, a symlink also works:

```bash theme={null}
ln -s AGENTS.md CLAUDE.md
```

The command prints no output on success. Before you choose the symlink over the import, check these constraints:

* **Editing**: Claude reads `CLAUDE.md` through the link, but the Edit and Write tools [refuse to write through a symlink](/docs/en/errors), and the refusal directs Claude to edit the link's target, `AGENTS.md`, instead
* **Windows**: if you or anyone who clones the repository works on Windows, use the `@AGENTS.md` import instead. Creating a symlink there needs Administrator privileges or Developer Mode, and Git checks a committed symlink out as a plain text file unless `core.symlinks` is enabled, which leaves that clone with a one-line `CLAUDE.md` in place of your instructions

With either approach, run `/context all` in your next session and confirm `CLAUDE.md` appears under **Memory files**.

### Migrate instructions from other tools

Running [`/init`](/docs/en/commands) reads other tools' instruction files and incorporates the relevant parts into the generated `CLAUDE.md`:

* Cursor rules in `.cursor/rules/` or `.cursorrules`
* Copilot rules in `.github/copilot-instructions.md`
* With `CLAUDE_CODE_NEW_INIT=1` set: `AGENTS.md`, `.devin/rules/`, `.windsurf/rules/` or `.windsurfrules`, and `.clinerules`

You can also run [`/import`](/docs/en/commands) to bring a supported coding agent's configuration into Claude Code, which appends a one-time copy of instruction files such as `AGENTS.md` to the matching `CLAUDE.md` and carries over MCP servers, commands, subagents, and skills.

## Auto memory

Auto memory lets Claude accumulate knowledge across sessions without you writing anything. As it works, Claude saves four kinds of notes for itself. Claude records the kind as a `type` field in the memory file's frontmatter:

* `user`: your role, expertise, and working preferences
* `feedback`: corrections you give Claude and approaches you confirm
* `project`: ongoing work, deadlines, and decisions that Claude can't derive from the code or git history
* `reference`: where to find information outside the project, such as an issue tracker or dashboard

Claude skips anything it can derive from the codebase, such as architecture, file paths, or debugging fixes. It also skips anything your CLAUDE.md files already say.

Claude doesn't save something every session. It decides what's worth remembering based on whether the information would be useful in a future conversation.

### Enable or disable auto memory

Auto memory is on by default in local sessions. Outside [Claude Tag](https://claude.com/docs/claude-tag/overview) sessions, a session in a [self-hosted environment](/docs/en/self-hosted-environments-configuration) runs with auto memory off by default.

To toggle it, open `/memory` in a session and use the auto memory toggle, which saves `autoMemoryEnabled` to your user settings at `~/.claude/settings.json`.

The toggle turns auto memory off but doesn't turn it back on in these sessions:

* A [background session](/docs/en/agent-view)
* A session that another Claude Code session started, such as when Claude runs `claude` through its Bash tool

While auto memory is off there, the toggle reads `off · can't be turned on here; use a session started outside Claude Code`. To turn auto memory back on, run `claude` directly in your terminal and use the `/memory` toggle in that session.

To turn it off for a single project, add the `autoMemoryEnabled` setting to the project settings file [your sessions load](/docs/en/settings):

```json theme={null}
{
  "autoMemoryEnabled": false
}
```

To disable auto memory via environment variable, set `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`.

### Storage location

Each project gets its own memory directory at `~/.claude/projects/<project>/memory/`. The `<project>` path is derived from the git repository, so all worktrees and subdirectories within the same repo share one auto memory directory. Outside a git repo, the project root is used instead.

If you set [`CLAUDE_CODE_PROJECT_DIR_NAME`](/docs/en/sessions) beside `CLAUDE_CONFIG_DIR`, Claude Code uses that name as the `<project>` directory under `<config dir>/projects/` instead, whichever repository you launch it in, so projects launched with that config directory share one auto memory directory. Requires Claude Code v2.1.234 or later.

To store auto memory in a different location, set `autoMemoryDirectory` in your `settings.json`. It is read from any [settings scope](/docs/en/settings): user, project, local, policy, or `--settings`.

```json theme={null}
{
  "autoMemoryDirectory": "~/my-custom-memory-dir"
}
```

The value must be an absolute path or start with `~/`.

When you set it in a project's `.claude/settings.json` or `.claude/settings.local.json`, Claude Code honors it under the same [workspace trust rule as hooks in settings files](/docs/en/permissions). While [`permissions.blockReadsOutsideWorkingDirectories`](/docs/en/settings-reference) is on, Claude Code loads no auto memory from a directory that a [repository-supplied settings file](/docs/en/permissions) chooses and saves none to it, wherever that directory sits.

The directory contains a `MEMORY.md` index and one topic file per memory:

```text theme={null}
~/.claude/projects/<project>/memory/
├── MEMORY.md           # Index, one line per memory, loaded at session start
├── user_role.md        # One memory
├── feedback_testing.md # One memory
└── ...                 # Any other topic files Claude creates
```

`MEMORY.md` acts as an index of the memory directory. Claude reads and writes files in this directory throughout your session, using `MEMORY.md` to keep track of what's stored where.

Claude Code deletes old session transcripts after the [`cleanupPeriodDays`](/docs/en/settings-reference) retention period, but excludes the memory files in the memory directory from that [retention sweep](/docs/en/claude-directory). `MEMORY.md` and topic files stay until you or Claude edits or deletes them.

### How it works

While auto memory is on, the first 200 lines or 25KB of `MEMORY.md`, whichever comes first, load at session start. Claude keeps `MEMORY.md` concise by moving detailed notes into separate topic files.

After Claude writes to `MEMORY.md`, Claude Code measures the file against the 200-line and 25KB read limits. If the file is near a limit, Claude Code reminds Claude to shorten it: keep one line per entry, move detail into topic files, and merge or drop stale entries. If the file is over a limit, the write still succeeds, but Claude Code returns an [error telling Claude to rewrite the index](/docs/en/errors), because everything past the limit is dropped on the next load.

> [!NOTE]
>
> This limit applies only to `MEMORY.md`. Claude Code skips a CLAUDE.md file over 4 MiB. Path-scoped rules and CLAUDE.md files in subdirectories have a smaller per-file limit of their own.

Claude Code doesn't load topic files such as `user_role.md` or `feedback_testing.md` at startup. Claude reads them on demand using its standard file tools when it needs the information.

When you see messages like "Saved 2 memories" or "Recalled 2 memories", Claude is updating or reading its auto memory.

When Claude writes a memory file that begins with YAML frontmatter, Claude Code records the write time in a `modified` frontmatter field as an ISO 8601 timestamp. The timestamp shows how current the fact is, both to you and to Claude when it reads the memory back.

### Audit and edit your memory

Auto memory files are plain markdown you can edit or delete at any time. Run `/memory` to browse and open memory files from within a session.

## View and edit with `/memory`

The `/memory` command lists your CLAUDE.md, CLAUDE.local.md, and other memory file locations across user and project scopes. The list includes user and project CLAUDE.md entries for files that don't exist yet. Select any file to open it in your editor. Selecting one that doesn't exist yet creates it first. You can also toggle auto memory on or off and open what Claude saved.

GUI editors such as VS Code open the file in a separate window, and you can keep using the session while it's open. Terminal editors such as Vim take over the terminal until you exit.

When you ask Claude to remember something, like "always use pnpm, not npm" or "remember that the API tests require a local Redis instance," Claude saves it to auto memory. To add instructions to CLAUDE.md instead, ask Claude directly, like "add this to CLAUDE.md," or edit the file yourself via `/memory`.

## Troubleshoot memory issues

These are the most common issues with CLAUDE.md and auto memory, along with steps to debug them.

### Claude isn't following my CLAUDE.md

CLAUDE.md content is delivered as a user message after the system prompt, not as part of the system prompt itself. Claude reads it and tries to follow it, but there's no guarantee of strict compliance, especially for vague or conflicting instructions.

These steps can help when Claude isn't following an instruction:

* Run `/context all` and check the list under **Memory files** to verify the CLAUDE.md and CLAUDE.local.md files that should load at launch. If one is missing there, Claude can't see it. Use `/memory` to open and edit the files.
* If an `Instruction file not loaded` notice appears, see [what it means and what to do about it](/docs/en/errors).
* A `CLAUDE.md` in a subdirectory of your working directory doesn't appear under **Memory files**, because it loads on demand rather than at launch. When it loads, a `Loaded` line with its path appears in the terminal. To test a new one, create it from your shell rather than asking Claude to write it, then ask Claude to read a file in that subdirectory.
* Check that the relevant CLAUDE.md is in a location that gets loaded for your session (see Choose where to put CLAUDE.md files).
* If you set [`CLAUDE_CONFIG_DIR`](/docs/en/env-vars), instruction files in `~/.claude` can stop loading in v2.1.347 or later. To keep your existing `CLAUDE.md` file loading, add `@~/.claude/CLAUDE.md` to `$CLAUDE_CONFIG_DIR/CLAUDE.md`.
* Make instructions more specific. "Use 2-space indentation" works better than "format code nicely."
* Look for conflicting instructions across CLAUDE.md files. If two files give different guidance for the same behavior, Claude may pick one arbitrarily.
* Check whether your instruction competes with guidance Claude Code adds on its own. If your CLAUDE.md sets commit or pull request rules, turn off the built-in ones with [`includeGitInstructions`](/docs/en/settings-reference) or change the attribution text with [`attribution`](/docs/en/settings-reference).

If the instruction is something that must run at a specific point, such as before every commit or after each file edit, write it as a [hook](/docs/en/hooks-guide) instead. Hooks execute as shell commands at fixed lifecycle events and apply regardless of what Claude decides to do.

For instructions you want at the system prompt level, use [`--append-system-prompt`](/docs/en/cli-reference). You pass it at launch, so it's better suited to scripts and automation than interactive use. For how it behaves when you resume a conversation, see [System prompt flags in resumed conversations](/docs/en/cli-reference).

> [!TIP]
>
> Use the [`InstructionsLoaded` hook](/docs/en/hooks) to log which `CLAUDE.md` and rules files are loaded, when they load, and why. This is useful for debugging path-specific rules or lazy-loaded files in subdirectories.

### My AGENTS.md isn't loading

If your repository has an `AGENTS.md` and Claude doesn't seem to know what it says, the usual cause is a `CLAUDE.md` somewhere on the project path. By default Claude reads `AGENTS.md` only when you have no `CLAUDE.md` or `CLAUDE.local.md` in your working directory or above it. Check these in order:

1. Look for a `CLAUDE.md`, `.claude/CLAUDE.md`, or `CLAUDE.local.md` in your working directory or a directory above it, other than your `~/.claude/CLAUDE.md`. If you find one, Claude reads it instead of `AGENTS.md` unless you set **Project instructions** to `claude-md-and-agents-md`.
2. Run `claude --version` and confirm v2.1.277 or later. Before v2.1.281, some sessions, such as those on Amazon Bedrock or with telemetry disabled, couldn't load `AGENTS.md` either, so on those versions update to v2.1.281 or later.
3. Type `/config` in a terminal session to open the settings panel and confirm **Project instructions** isn't set to `claude-md` or `managed-only`. If you don't see the setting there at all, your session is one that can't load `AGENTS.md`.

To check whether Claude read your `AGENTS.md`, run `/memory` and look for its path in the list.

Before v2.1.280, `/memory` and `/context` didn't list an `AGENTS.md` that Claude read directly. On those versions, ask Claude what its project instructions say instead.

If you want to keep the `CLAUDE.md` you found, or your session can't load `AGENTS.md`, add a `CLAUDE.md` next to your `AGENTS.md` that imports it (section: Share one file with other coding tools).

### I don't know what auto memory saved

Run `/memory` to open what Claude has saved. If you see the **Open auto-memory folder** option, select it to read, edit, or delete the markdown files (section: Storage location).

### My CLAUDE.md is too large

Files over 200 lines consume more context and may reduce adherence. Claude Code skips a file over 4 MiB. Use path-scoped rules (section: Path-specific rules) to load instructions only when Claude works with matching files, or trim content that isn't needed in every session. Splitting into `@path` imports (section: Import additional files) helps organization but doesn't reduce context, since imported files load with the CLAUDE.md importing them.

In the terminal, you see a warning in `/status` when a CLAUDE.md, rules file, or `@path` import that loads at session start is too large. With a 200K context window, the warning starts at 40,000 characters per file. You also see a warning when files under that size add up past a combined limit.

The [`/doctor`](/docs/en/commands) checkup proposes trims for a checked-in CLAUDE.md: it cuts content Claude can derive from the codebase, such as directory layouts, dependency lists, and architecture overviews, and keeps pitfalls, rationale, and conventions that differ from tool defaults.

> [!NOTE]
>
> Keep each path-scoped rules file within its own per-file size limit, because Claude receives only the start of a file that's over it.

### Claude ignores the end of my subdirectory CLAUDE.md

When a subdirectory `CLAUDE.md` or a rules file that loads on demand is over a per-file size limit, Claude receives only the start of it. That part ends with a note telling Claude to read the rest with the Read tool, and until Claude chooses to, the later instructions aren't in its context.

Check whether your file is over the limit, and shrink it if it is:

1. Confirm that the limit applies to your file. The limit applies to these files, which load on demand:
   * `CLAUDE.md` and `CLAUDE.local.md` in a subdirectory of the directory where you started Claude Code, and the files they import (section: Import additional files) with `@path`
   * Rules files in a subdirectory's `.claude/rules/`
   * Path-scoped rules (section: Path-specific rules) in your project's `.claude/rules/` or in `~/.claude/rules/`
2. Find the limit for your session's [context window](/docs/en/model-config):
   * **200K context window**: 40,000 characters
   * **1M context window**: 200,000 characters on Claude Opus 4.6 and Claude Sonnet 4.6, and 150,000 characters on later models
3. In Bash or Zsh, run `wc -m path/to/CLAUDE.md` to print your file's character count.
4. Compare the count with your limit:
   * **Over the limit**: trim the file, or move part of it into one or more rules files, which each count against the limit on their own
   * **Under the limit**: look for another cause under Claude isn't following my CLAUDE.md

Before v2.1.309, Claude Code didn't apply this limit to files that load on demand.

### Instructions seem lost after `/compact`

Project-root CLAUDE.md survives compaction: after `/compact`, Claude re-reads it from disk and re-injects it into the session. Rules with `paths:` frontmatter (section: Path-specific rules) load again on demand, and so do a subdirectory's CLAUDE.md and `.claude/rules/` files.

If an instruction disappeared after compaction, it was given only in conversation or is in a file that loads on demand and hasn't loaded again yet. Add conversation-only instructions to CLAUDE.md to make them persist. See [What survives compaction](/docs/en/context-window).

See Write effective instructions for guidance on size, structure, and specificity.

## Related resources

* [Debug your configuration](/docs/en/debug-your-config): diagnose why CLAUDE.md or settings aren't taking effect
* [Skills](/docs/en/skills): package repeatable workflows that load on demand
* [Settings](/docs/en/settings): configure Claude Code behavior with settings files
* [Subagent memory](/docs/en/sub-agents): let subagents maintain their own auto memory


Source: https://code.claude.com/docs/en/sessions

# Manage sessions

> Name, resume, branch, and switch between Claude Code conversations. Covers `--continue`, `--resume`, `--from-pr`, the `/resume` picker, session naming, exporting transcripts, and where transcripts are stored.

A [session](/docs/en/glossary) is a saved conversation tied to a project directory. Claude Code stores it locally as you work, so you can resume where you left off, branch to try a different approach, or switch between tasks.

The VS Code extension [shares the CLI's conversation history](/docs/en/vs-code-settings), and the [desktop app](/docs/en/desktop) can [resume a CLI session](/docs/en/desktop). This page covers the CLI. For cloud sessions, see [Use Claude Code in the cloud](/docs/en/claude-code-on-the-web).

## Resume a session

Sessions are saved continuously to local transcript files (section: Export and locate session data) as you work, so you can return to one after exiting or running `/clear`. Use these entry points:

| Command | What it does |
| :- | :- |
| `claude --continue` | Reopens the most recent session in the current directory |
| `claude --resume` | Opens the session picker (section: Use the session picker) |
| `claude --resume <name>` | Resumes the named session directly |
| `claude --resume <session-id>` | Resumes the session with that ID (section: Resume by session ID or name) |
| `claude --resume <transcript-path>` | Resumes the session stored in the `.jsonl` transcript file (section: Where transcripts are stored) at that absolute path |
| `claude --from-pr <number>` | Opens the session picker filtered to sessions linked to that pull request |
| `/resume` | Switches to a different session from inside an active session |

### Resume a running background session

When the conversation you resume with `claude --resume` or `/resume` belongs to a [background session](/docs/en/agent-view) that is still running, Claude Code opens the running session itself. With `--bg` on the command line, the resume is a [background dispatch](/docs/en/agent-view) instead. Before v2.1.285, Claude Code refused and told you to open the session with `claude attach <id>`, or to stop it with `claude stop <id>` first.

* **From your shell**: `claude --resume <session>` runs [`claude attach`](/docs/en/agent-view) on that session in the same terminal instead of loading the transcript itself. A prompt you pass on the command line, as in `claude --resume <session> "check the tests too"`, goes to the session as its next turn first, and Claude Code prints `Sent your prompt to the background session (<id>); opening it…` before attaching. `claude -p --resume <session> "prompt"` typed at a terminal does the same, so `-p` doesn't keep that run non-interactive.

  Claude Code doesn't open the session when the command line has any of these:

  * Piped or redirected input or output
  * Flags that configure the session, such as `--permission-mode`, `--model`, or `--settings`
  * Flags that read the output, such as `--output-format json` or `--json-schema`
  * Flags that limit or rewind the run, such as `--max-turns` or `--max-budget-usd`

  With any of these, or when [agent view is turned off](/docs/en/agent-view), Claude Code sends nothing and exits with status 1, printing that the session is running in the background along with the `claude attach <id>` command that opens it, or telling you to find it in `claude agents` when it can't determine the ID. Add `--fork-session` to resume a copy of the conversation instead. To continue the conversation itself in a session of your own, with your flags applied, run `claude stop <id>` and then repeat the command.

  A prompt that starts with `/` or `!` isn't sent, and neither is any prompt while the session waits on your answer to a question. In both cases Claude Code doesn't open the session, and the message includes `Your prompt was not sent to it` with the reason.
* **From inside a session**: `/resume` moves your current conversation to the background and attaches this terminal to the running session, printing `Opening "<title>", running in the background (<id>)`. Press `←` on an empty prompt to return to agent view, which also lists the conversation you left. When the current conversation can't move to the background, for example because you're already attached to a background session or session persistence is off, `/resume` prints the `claude attach` command to run instead.

### What a resumed session restores

When Claude Code loads a conversation from its transcript, the resumed session restores the conversation along with the state saved in it:

* Conversation history: the messages, tool calls, and results. If the session was [compacted](/docs/en/context-window), Claude continues with the last compaction's summary, the messages that compaction left unsummarized, and every message since.
* Model: with `claude --resume` or `--continue`, the session continues on the model it was using, except in the cases in [Which model a resumed session uses](/docs/en/model-config).
* Permission mode: if you resume from a terminal with `claude --continue`, `claude --resume <session-id>`, or `claude --resume <name>` when the name matches one session, without `-p`, Claude Code restores the permission mode the session was in, except in the cases in permission mode on resume, which also covers the session picker, `/resume`, and resuming with `claude -p`. Pass `--permission-mode` or `--dangerously-skip-permissions` to override the restored mode.
* Active goal: a [goal](/docs/en/goal) that was still active when the session ended carries over.
* Session-scoped scheduled tasks: restored, with [exceptions](/docs/en/scheduled-tasks). Background Bash and monitor tasks aren't restored.
* Background work: a [background subagent](/docs/en/sub-agents), background Bash command, or [workflow](/docs/en/workflows) that ended with the previous process shows up in the resumed transcript as a note that it didn't finish.

#### Flags to pass again when you resume

> [!NOTE]
>
> Don't repeat launch flags when you reopen a [background session](/docs/en/agent-view) while it runs, or when you resume it by full session ID with `--bg` after it stops.

For any other `claude --continue` or `claude --resume`, pass [flags](/docs/en/cli-reference) such as these again, because Claude Code doesn't restore them:

* **MCP servers**: `--mcp-config`
* **Plugins**: `--plugin-dir`
* **Directories**: `--add-dir`, as in `claude --continue --add-dir ../shared`. Use `--add-dir` for directories you added with `/add-dir` too.
* **Extra settings**: `--settings`
* **Fallback models**: `--fallback-model`
* **Tool access**: `--tools`, `--allowedTools`, `--disallowedTools`

For `--system-prompt` and `--append-system-prompt`, see [System prompt flags in resumed conversations](/docs/en/cli-reference).

#### Permission mode on resume

Which permission mode Claude Code starts a resumed session in depends on how you resume. The cases below apply when Claude Code loads the conversation from its transcript; when you open a background session that is still running (section: Resume a running background session) instead, that session keeps the permission mode it is in.

* Terminal: `claude --continue`, `claude --resume <session-id>`, or `claude --resume <name>` when the name matches one session, without `-p`. Claude Code restores the permission mode the session was in, except in the cases in the table. Pass `--permission-mode` or `--dangerously-skip-permissions` to override the restored mode.
* Non-interactive: `claude -p --resume` or `claude -p --continue`. Claude Code starts the run in the permission mode a new `claude -p` run would start in, except that a session that ended in plan mode resumes in plan mode under the conditions below.
* VS Code: the extension's chat panel. The table covers only a conversation that ended in plan mode; for the rest, see [resume past conversations](/docs/en/vs-code-guide).
* Session picker at launch: a session you select from the session picker (section: Use the session picker), whether you opened it with `claude --resume` alone, `claude --from-pr`, or a name that matches more than one session. Claude Code starts the session in the permission mode it would start a new session in from the same command line, except that a session that ended in plan mode resumes in plan mode. If you pass `--permission-mode`, `--dangerously-skip-permissions`, or `--fork-session`, Claude Code doesn't restore plan mode. No other stored permission mode is restored.
* `/resume` inside a session, with or without an argument: the conversation you switch to continues in the permission mode your current session is in, except that a conversation that ended in plan mode resumes in plan mode, even if you launched Claude Code with `--permission-mode` or `--dangerously-skip-permissions`. If that conversation was already open earlier in this run of Claude Code, such as the conversation you started in or one you left with `/clear` or `/resume`, it continues in your current permission mode instead.

If plan mode doesn't come back when you resume from the command line or with `/resume`, also check for these causes:

* A [deny rule](/docs/en/permissions) removes the [`ExitPlanMode`](/docs/en/tools-reference) tool
* The [`permissions.denyInsteadOfPrompting`](/docs/en/settings-reference) setting is on

Restoring plan mode on the non-interactive and VS Code paths requires Claude Code v2.1.246 or later. Each row names the permission mode the session ended in, which of the terminal, non-interactive, and VS Code paths you resume it by, and the permission mode Claude Code starts the resumed session in.

| Session ended in | How you resume | Permission mode after you resume |
| :- | :- | :- |
| `bypassPermissions` | Terminal | The permission mode a new session would start in. To [bypass permissions](/docs/en/permission-modes) again, enable it at launch with one of its launch flags or `permissions.defaultMode: "bypassPermissions"` in [user, `--settings`, or managed settings](/docs/en/settings-reference) |
| `plan` | Terminal | Plan mode. With `--fork-session`, the permission mode a new session would start in |
| `plan` | Terminal, when a deny rule removes `ExitPlanMode` or `permissions.denyInsteadOfPrompting` is on | The permission mode a new session would start in |
| `auto` | Terminal | `auto`, only when your account still meets the [auto mode requirements](/docs/en/permission-modes) |
| Manual | Terminal | Manual when a new session would start in auto mode from the [built-in default](/docs/en/permission-modes). When a `defaultMode` from a settings file [takes effect](/docs/en/permission-modes), Claude Code starts the resumed session in that mode instead |
| `plan` | Non-interactive, under the conditions below | Plan mode |
| Any mode | Non-interactive, in any other case | The permission mode a new `claude -p` run would start in |
| `plan` | VS Code | Plan mode, with [the exceptions for VS Code](/docs/en/vs-code-troubleshooting) |

##### Resume in plan mode with `-p`

A `claude -p --resume` or `claude -p --continue` run resumes in plan mode only when all of these conditions hold:

* You pass [`--permission-prompt-tool`](/docs/en/cli-reference) and don't pass [`--permission-prompts none`](/docs/en/headless), so that Claude Code can present the plan for approval
* [`permissions.denyInsteadOfPrompting`](/docs/en/settings-reference) isn't on
* You don't pass `--permission-mode` or `--dangerously-skip-permissions`
* You don't pass `--fork-session`
* The run isn't started through [channels](/docs/en/channels)
* No [deny rule](/docs/en/permissions) removes the `ExitPlanMode` tool

### The "Resume this conversation?" dialog

If you see the "Resume this conversation?" dialog when resuming a session, its estimate is the share of your 5-hour usage limit that the saved conversation alone would use. The estimate doesn't count what you've already used.

On Pro, Max, and Ultra plans, the dialog can appear when you resume a long conversation [after a long break](/docs/en/prompt-caching) or on a different model. The estimated use comes when you send your first message after **Resume**, not when you select it. Choose by whether your next task still needs the saved conversation:

* **Resume**: keep working in the saved conversation.
* **Start a new conversation**: switch to work that doesn't need the saved conversation. To reopen it later, run `/resume` (section: Use the session picker) at the prompt. The estimate doesn't apply to your first message in the new conversation. If the option says that Claude can look up this conversation, you can still refer to earlier work in the new conversation.

> [!NOTE]
>
> If you see a different dialog with a **Resume from summary** option, select that option to use less of your limit by continuing from a saved [background summary](/docs/en/settings-reference). If you select **Don't ask again** in that dialog, you also turn off the "Resume this conversation?" dialog.

### Where the session picker looks

Claude Code stores sessions per project directory. By default the session picker shows:

* Sessions from the current worktree, including [background sessions](/docs/en/agent-view), which are marked `bg` in the list
* Sessions started elsewhere that added the current directory with `/add-dir`

Use `Ctrl+W` to widen to all worktrees of the repository or `Ctrl+A` to widen to every project on this machine.

If you start an interactive session inside another one, such as in a terminal window that Claude opened, you won't see it in the picker in terminals you opened yourself. `claude --continue` skips it there too.

* **To resume the session**: run `claude --resume <session-id>` with the ID from its transcript file (section: Where transcripts are stored) name. If the session [wasn't saved](/docs/en/errors), you can't resume it.
* **To see your next session in the picker**: set [`CLAUDE_CODE_FORCE_SESSION_PERSISTENCE=1`](/docs/en/env-vars) when you start it. Sessions in a tmux server that Claude started already appear in the picker.

#### `/loop`, `-p`, Agent SDK, and background sessions

Sessions whose first prompt was a [`/loop`](/docs/en/scheduled-tasks) command don't appear in the picker, and `claude --continue` skips them too.

Claude Code leaves sessions created with [`claude -p`](/docs/en/headless) or the [Agent SDK](/docs/en/agent-sdk/overview) out of the session picker and out of `claude --continue`. You can still resume one by passing its session ID to `claude --resume <session-id>`. When you run [`claude -p --continue`](/docs/en/headless), Claude Code includes `-p`, SDK, and `/loop` sessions.

`claude --continue` opens a [background session](/docs/en/agent-view) that has finished, but not one that is still running; opening finished background sessions requires Claude Code v2.1.257 or later. If your most recent conversation is one you [moved to the background](/docs/en/agent-view) and it is still running there, Claude Code exits with `Your most recent conversation is running in the background` and that session's ID. Attach to the session from [`claude agents`](/docs/en/agent-view), or run `claude --resume` to pick another one.

#### Sessions in other worktrees and projects

When you select a session from another worktree of the same repository, Claude Code resumes it in place; when the session's own worktree no longer exists, Claude Code [resumes it in your current directory](/docs/en/worktrees). When you select a session from an unrelated project, Claude Code copies a `cd` and resume command to your clipboard instead. If that project's directory no longer exists, Claude Code resumes the session in your current directory rather than copying a `cd` command that would fail.

Moving a session with [`/cd`](/docs/en/commands) relocates it to the new directory's project storage, so it appears in that directory's picker afterward.

#### Resume by session ID or name

You can run `claude --resume <session-id>` from any directory, so you can resume a session that started elsewhere or moved with [`/cd`](/docs/en/commands). Claude Code looks for the ID in this order:

1. The current project directory and its git worktrees
2. Every other project on this machine

The cross-project search resolves the ID only when exactly one other project holds a transcript with messages for it, so a hand-copied duplicate makes Claude Code report not-found rather than resume an arbitrary copy. If no stored session matches the ID, Claude Code reports `No conversation found with session ID: <session-id>`.

Resuming by name resolves across the current repository and its worktrees. Both forms look for an exact match and resume it directly even if it lives in a different worktree:

| Command | Exact match | Ambiguous name |
| :- | :- | :- |
| `claude --resume <name>` | Resumes directly | Opens the session picker with the name pre-filled as a search term |
| `/resume <name>` | Resumes directly | Reports an error; run `/resume` with no argument to open the session picker |

## Name your sessions

Give sessions descriptive names so they're findable in the session picker and resumable by name. This matters most when you're working on several tasks in parallel.

| When | How to set the name |
| :- | :- |
| At startup | `claude -n auth-refactor` |
| During a session | `/rename auth-refactor`. The name also appears on the prompt bar |
| From the session picker | Highlight a session and press `Ctrl+R` |
| On plan accept | Accepting a plan in [plan mode](/docs/en/permission-modes) gives the session a generated title based on the plan unless you've already named it |
| From claude.ai or the Claude app | Rename a [Remote Control session](/docs/en/remote-control); Claude Code applies the same name in the CLI. Requires Claude Code v2.1.221 or later |
| From the desktop app | Rename a session in the [desktop app](/docs/en/desktop) |

Once you name a session through a CLI route or from claude.ai, return to it with `claude --resume <name>` or `/resume <name>`; a desktop-app session resumes in the [desktop app](/docs/en/desktop).

Sessions you don't name still get two labels that Claude Code assigns. Only the generated title works as a resume handle:

* Default display name: the working directory's name plus a two-character suffix, for example `my-app-3f`, given to an interactive session when it starts. You see that name in listings of running sessions, such as [`claude agents --json`](/docs/en/agent-view) output, until a name you set or a generated title replaces it. Before v2.1.341, the default display name stays until you name the session or accept a plan.

  In v2.1.349 or later with Remote Control on, you see an untitled session listed under the name that claude.ai and the Claude app show, such as `mac-quiet-otter`.

* Generated title: if you don't name a session, Claude Code generates a session title for it. The title is a short summary of your first prompt, written by a background request to the small/fast model, normally a Haiku-class model. A `claude -p` run you start directly from a shell or script doesn't get one.

  If you set [`CLAUDE_CODE_DISABLE_TERMINAL_TITLE`](/docs/en/env-vars) to `1`, terminal and Agent SDK sessions don't get this title.

  Accepting a plan replaces the generated title with a title based on the plan. You can pass either title to `claude --resume` or `/resume`, and Claude Code resolves it the same way as a name you set.

## Use the session picker

Run `/resume` inside a session, or `claude --resume` with no arguments, to open the interactive session picker. Use these keyboard shortcuts to navigate, search, and widen the list:

| Shortcut | Action |
| :- | :- |
| `↑` / `↓` or `k` / `j` | Navigate between sessions |
| `Enter` | Resume the highlighted session |
| `Space` | Preview the session content. `Ctrl+V` also works on terminals that don't capture it as paste |
| `Ctrl+R` | Rename the highlighted session |
| `/` or any printable character other than `Space`, `j`, or `k` | Enter search mode and filter sessions. Paste a GitHub, GitHub Enterprise, GitLab, or Bitbucket pull or merge request URL to find the session that created it |
| `Ctrl+A` | Show sessions from all projects on this machine. Press again to return to the current repository |
| `Ctrl+W` | Show sessions from all worktrees of the current repository. Press again to return to the current worktree. Only shown in multi-worktree repositories |
| `Ctrl+B` | Filter to sessions from the current git branch. Press again to show all branches |
| `Ctrl+E` | Archive or unarchive (section: Archive a session) the highlighted session, if the keyboard hints show `ctrl+e` |
| `Ctrl+S` | Show or hide archived sessions (section: Archive a session), if the keyboard hints show `ctrl+s` |
| `Esc` | Exit the session picker or search mode |

Each session's row is labeled with the first of these that exists: the name you set, the AI-generated session title, a conversation summary, or one of your prompts.

Sessions created with `/branch` or `--fork-session` get their own session IDs and appear as separate rows.

### Archive a session

You can archive a session to hide it from the session picker (section: Use the session picker) if you see `ctrl+e` in the picker's keyboard hints:

* **Archive a session**: highlight it and press `Ctrl+E`.
* **Bring a session back**: press `Ctrl+S` to show archived sessions, then highlight the session and press `Ctrl+E`.

With [feature-flag fetching](/docs/en/env-vars) on, `claude --continue` skips a session you archive from the picker until you bring it back or send it a message. Claude Code still deletes the archived session's transcript under the [retention sweep rules](/docs/en/claude-directory).

## Branch a session

Branching creates a copy of the conversation so far and switches you into it, leaving the original intact. Use it to try a different approach without losing the path you were on.

From inside a session, run `/branch` with an optional name:

```text theme={null}
/branch try-streaming-approach
```

If you omit the name, Claude Code names the new branch after the first prompt in the conversation.

From the command line, combine `--continue` or `--resume` with `--fork-session`:

```bash theme={null}
claude --continue --fork-session
```

The `/branch` confirmation prints two session IDs: the new branch you are now in and the original. The original is unchanged on disk and remains in the session picker; return to it with `/resume <original-name>` or by passing its ID to `/resume`.

`/branch` copies the transcript and switches the running Claude Code process to write to it. That distinction determines what the branch inherits:

| State | After `/branch` |
| :- | :- |
| Conversation history | Copied into the branch up to the point you ran `/branch` |
| "Allow for this session" permission grants | Carried over; the branch runs in the same process, so your existing grants still apply. If you fork into a separate process with `--fork-session`, the new process starts without them and you re-approve there |
| In-flight [background subagents](/docs/en/sub-agents) and [background Bash commands](/docs/en/interactive-mode) | Keep running. Their output appears in the new branch you switched into, not in the original session |
| [Remote Control](/docs/en/remote-control) connection | Stays connected. A phone or browser connected to the session follows you into the branch and keeps receiving new messages there |

If you resume the same session in two terminals or two `claude -p` runs at the same time, both write to one transcript. When you resume that session later, messages from one of them can be missing. To keep both conversations, add `--fork-session` to each `claude` command. For checkpoint-based rewind within a single session, see [Checkpointing](/docs/en/checkpointing).

## Manage context within a session

These commands control what's in the context window without leaving the session:

* **`/clear`**: start fresh with an empty context. Claude Code saves the previous session; resume it with `/resume`, or, in the same Claude Code process, from [the rewind menu's previous-session entry](/docs/en/checkpointing). With no argument, the new session keeps a name you set with `--name` or `/rename`, but not an AI-generated session title. To name the session you're leaving instead, pass the name, as in `/clear release-prep`; the new session then starts unnamed
* **`/compact [instructions]`**: replace history with a summary, optionally focused on what you specify
* **`/context`**: show what is currently consuming context

For how compaction interacts with CLAUDE.md, skills, and rules, see the [context window guide](/docs/en/context-window). For strategies on when to clear versus compact, see [Best practices](/docs/en/best-practices).

## Export and locate session data

Run `/export` to open a menu that lets you copy the current conversation to your clipboard or save it as a plain-text file. Pass a filename to skip the menu and write directly to that file. On v2.1.327 or later, that file can't already exist.

### Access conversations from scripts

`/export` produces a rendered transcript for a person to read. The interfaces below produce structured data for a script to parse: a JSON result from a run, the path to a session's transcript file, or a live stream of events. Pick by what triggers the script:

* **Run Claude once and capture the result**: invoke `claude -p` with [`--output-format json` or `stream-json`](/docs/en/headless) to capture the result, session ID, usage, and cost of a non-interactive run as structured JSON.
* **Ask an existing session a question**: pass a session ID to [`claude -p --resume`](/docs/en/headless) to send a follow-up prompt, such as a summary request, and capture the structured response.
* **React to session events**: read the `transcript_path` field that [hooks](/docs/en/hooks) and [status line commands](/docs/en/statusline) receive as input. A `SessionEnd` hook can archive the transcript when a session ends.
* **Embed Claude in a TypeScript or Python app**: use the [Agent SDK](/docs/en/agent-sdk/overview) to receive each message programmatically.

The example below uses the second interface. It sends a follow-up prompt to an existing session and reads the answer with `jq`:

```bash theme={null}
claude -p --resume <session-id> --output-format json "summarize what we changed" | jq -r '.result'
```

### Where transcripts are stored

By default, Claude Code stores transcripts as JSONL at `~/.claude/projects/<project>/<session-id>.jsonl`, where `<project>` is your working directory path with non-alphanumeric characters replaced by `-`. For a working directory whose converted name exceeds 200 characters, Claude Code truncates the name to 200 characters and appends a hash of the full path, so the directory name stays within filesystem limits.

Each line is a JSON object: a message, a tool use or result, a record of a request Claude Code sent the model, or a metadata entry. The entry format is internal to Claude Code and changes between versions, so scripts that parse these files directly can break on any release. To build on session data, use `/export` or the script interfaces (section: Access conversations from scripts) instead.

The location, retention, and write behavior are configurable:

| To | Set | Where |
| - | - | - |
| Move storage off `~/.claude` | [`CLAUDE_CONFIG_DIR`](/docs/en/env-vars) | Environment variable |
| Name the `<project>` directory yourself (section: Name the project directory yourself) | [`CLAUDE_CODE_PROJECT_DIR_NAME`](/docs/en/env-vars) | Environment variable |
| Change the 30-day retention | [`cleanupPeriodDays`](/docs/en/settings-reference) | `settings.json` |
| Set an age limit for [transcripts from Claude Desktop's Code tab](/docs/en/claude-directory) | [`desktopSessionCleanupPeriodDays`](/docs/en/settings-reference) | User settings, managed settings, or `--settings` |
| Limit how large a `-p` or Agent SDK session's transcript file grows | [`CLAUDE_CODE_TRANSCRIPT_LOCAL_GC`](/docs/en/env-vars) | Environment variable |
| Suppress transcript writes in interactive, `-p`, and Agent SDK sessions | [`CLAUDE_CODE_SKIP_PROMPT_HISTORY`](/docs/en/env-vars) | Environment variable |
| Suppress transcript writes for one non-interactive run | [`--no-session-persistence`](/docs/en/cli-reference) | CLI flag with `claude -p` |

### Delete session data

Transcripts age out under the [retention sweep rules](/docs/en/claude-directory). To delete a project's transcripts and related state sooner, run [`claude purge`](/docs/en/claude-directory). If you delete a [background session](/docs/en/agent-view) with [`claude rm <id>`](/docs/en/agent-view), its transcript stays on disk and remains available through `claude --resume`.

### Name the project directory yourself

By default, Claude Code derives the `<project>` name from the whole working directory path. To choose the name yourself, set `CLAUDE_CODE_PROJECT_DIR_NAME` alongside `CLAUDE_CONFIG_DIR`. Claude Code then stores that session's transcripts and [auto memory](/docs/en/memory) under your name. This suits a host that embeds Claude Code and gives each session its own config directory. Requires Claude Code v2.1.234 or later.

For example, this launch keeps tenant A's data under `/srv/tenant-a` and names its project directory `work`:

```bash theme={null}
CLAUDE_CONFIG_DIR=/srv/tenant-a CLAUDE_CODE_PROJECT_DIR_NAME=work claude
```

Claude Code writes the session's transcripts to `/srv/tenant-a/projects/work/` and its auto memory to `/srv/tenant-a/projects/work/memory/`, whatever the working directory is.

Three rules apply when you set it:

* **Set `CLAUDE_CONFIG_DIR` too**: the name doesn't vary with the working directory, so under the default `~/.claude` it would merge every project's transcripts and auto memory into one directory. Claude Code ignores `CLAUDE_CODE_PROJECT_DIR_NAME` when `CLAUDE_CONFIG_DIR` is unset.
* **Use 1-64 letters, digits, hyphens, or underscores**: don't use a Windows device name such as `con`. Claude Code ignores any other value and uses the derived name.
* **Set it in the shell environment that starts `claude`**: Claude Code reads it once at startup from that environment, so an `env` block in a settings file can't set it.

Set the same `CLAUDE_CODE_PROJECT_DIR_NAME` value each time you start Claude Code with that `CLAUDE_CONFIG_DIR`. If you omit it, Claude Code reads and writes the directory with the derived name again. To list the interactive sessions stored under the name you chose, press `Ctrl+A` in the session picker (section: Use the session picker). To resume a session stored under either name, run `claude --resume <session-id>` (section: Resume a session).

## See also

These pages cover related session and parallelism mechanics:

* [Worktrees](/docs/en/worktrees): run isolated parallel sessions on separate branches
* [Checkpointing](/docs/en/checkpointing): rewind code and conversation to an earlier point
* [Context window](/docs/en/context-window): what fills context and what survives compaction
* [Non-interactive mode](/docs/en/headless): session behavior under `claude -p`


Source: https://code.claude.com/docs/en/common-workflows

# Common workflows

> Step-by-step guides for exploring codebases, fixing bugs, refactoring, testing, and other everyday tasks with Claude Code.

This page collects short recipes for everyday development. For higher-level guidance on prompting and context management, see [Best practices](/docs/en/best-practices).

This page covers:

* Prompt recipes for exploring code, fixing bugs, refactoring, testing, PRs, and documentation
* Resume previous conversations so a task can span multiple sittings
* Run parallel sessions with worktrees so concurrent edits don't collide
* Plan before editing to review the approach before Claude starts the work
* Delegate research to subagents to keep your main context clean
* Pipe Claude into scripts for CI and batch processing

## Prompt recipes

These are prompt patterns for everyday tasks like exploring unfamiliar code, debugging, refactoring, writing tests, and creating PRs. Each works in any Claude Code surface; adapt the wording to your project.

### Understand new codebases

For configuring Claude Code in a monorepo or large codebase, see [Monorepos and large repos](/docs/en/large-codebases).

#### Get a quick codebase overview

Suppose you've just joined a new project and need to understand its structure quickly.

**1. Navigate to the project root directory**

```bash theme={null}
cd /path/to/project 
```

Replace `/path/to/project` with the path to your project.

**2. Start Claude Code**

```bash theme={null}
claude 
```

**3. Ask for a high-level overview**

```text wrap theme={null}
give me an overview of this codebase
```

**4. Dive deeper into specific components**

```text wrap theme={null}
explain the main architecture patterns used here
```

```text wrap theme={null}
what are the key data models?
```

```text wrap theme={null}
how is authentication handled?
```

> [!TIP]
>
> Tips:
>
> * Start with broad questions, then narrow down to specific areas
> * Ask about coding conventions and patterns used in the project
> * Request a glossary of project-specific terms

#### Find relevant code

Suppose you need to locate code related to a specific feature or functionality.

**1. Ask Claude to find relevant files**

```text wrap theme={null}
find the files that handle user authentication
```

**2. Get context on how components interact**

```text wrap theme={null}
how do these authentication files work together?
```

**3. Understand the execution flow**

```text wrap theme={null}
trace the login process from front-end to database
```

> [!TIP]
>
> Tips:
>
> * Be specific about what you're looking for
> * Use domain language from the project
> * Install a [code intelligence plugin](/docs/en/plugins/code-intelligence) for your language to give Claude precise "go to definition" and "find references" navigation

***

### Fix bugs efficiently

Suppose you've encountered an error message and need to find and fix its source.

**1. Share the error with Claude**

```text wrap theme={null}
I'm seeing an error when I run npm test
```

**2. Ask for fix recommendations**

```text wrap theme={null}
suggest a few ways to fix the @ts-ignore in user.ts
```

**3. Apply the fix**

```text wrap theme={null}
update user.ts to add the null check you suggested
```

> [!TIP]
>
> Tips:
>
> * Tell Claude the command to reproduce the issue and get a stack trace
> * Mention any steps to reproduce the error
> * Let Claude know if the error is intermittent or consistent

***

### Refactor code

Suppose you need to update old code to use modern patterns and practices.

For porting an entire codebase to a new language, see [how Anthropic runs large-scale code migrations with Claude Code](https://claude.com/blog/ai-code-migration) on the blog.

**1. Identify legacy code for refactoring**

```text wrap theme={null}
find deprecated API usage in our codebase
```

**2. Get refactoring recommendations**

```text wrap theme={null}
suggest how to refactor utils.js to use modern JavaScript features
```

**3. Apply the changes safely**

```text wrap theme={null}
refactor utils.js to use ES2024 features while maintaining the same behavior
```

**4. Verify the refactoring**

```text wrap theme={null}
run tests for the refactored code
```

> [!TIP]
>
> Tips:
>
> * Ask Claude to explain the benefits of the modern approach
> * Request that changes maintain backward compatibility when needed
> * Do refactoring in small, testable increments

***

### Work with tests

Suppose you need to add tests for uncovered code.

**1. Identify untested code**

```text wrap theme={null}
find functions in NotificationsService.swift that are not covered by tests
```

**2. Generate test scaffolding**

```text wrap theme={null}
add tests for the notification service
```

**3. Add meaningful test cases**

```text wrap theme={null}
add test cases for edge conditions in the notification service
```

**4. Run and verify tests**

```text wrap theme={null}
run the new tests and fix any failures
```

Claude can generate tests that follow your project's existing patterns and conventions. When asking for tests, be specific about what behavior you want to verify. Claude examines your existing test files to match the style, frameworks, and assertion patterns already in use.

To improve coverage, ask Claude to identify edge cases you might have missed. Claude can analyze your code paths and suggest tests for error conditions, boundary values, and unexpected inputs that are often overlooked.

***

### Create pull requests

You can create pull requests by asking Claude directly ("create a pr for my changes"), or guide Claude through it step-by-step:

**1. Summarize your changes**

```text wrap theme={null}
summarize the changes I've made to the authentication module
```

**2. Generate a pull request**

```text wrap theme={null}
create a pr
```

**3. Review and refine**

```text wrap theme={null}
enhance the PR description with more context about the security improvements
```

To find the session later, run `claude --from-pr 1234` with your own PR number, which opens the session picker filtered to sessions linked to that PR, or paste the PR URL into the [`/resume` picker](/docs/en/sessions) search. Claude Code links the session to the PR when Claude creates it with `gh pr create` or `glab mr create`, and when Claude [works on an existing PR](/docs/en/agent-view).

> [!TIP]
>
> Review Claude's generated PR before submitting and ask Claude to highlight potential risks or considerations.

### Handle documentation

Suppose you need to add or update documentation for your code.

**1. Identify undocumented code**

```text wrap theme={null}
find functions without proper JSDoc comments in the auth module
```

**2. Generate documentation**

```text wrap theme={null}
add JSDoc comments to the undocumented functions in auth.js
```

**3. Review and enhance**

```text wrap theme={null}
improve the generated documentation with more context and examples
```

**4. Verify documentation**

```text wrap theme={null}
check if the documentation follows our project standards
```

> [!TIP]
>
> Tips:
>
> * Specify the documentation style you want (JSDoc, docstrings, etc.)
> * Ask for examples in the documentation
> * Request documentation for public APIs, interfaces, and complex logic

***

### Work in notes and non-code folders

Claude Code works in any directory. Run it inside a notes vault, a documentation folder, or any collection of markdown files to search, edit, and reorganize content the same way you would code. Claude reads files fresh on each tool call, so it sees edits you make in another application the next time it reads that file.

***

### Work with images

Suppose you need to work with images in your codebase, and you want Claude's help analyzing image content.

**1. Add an image to the conversation**

You can use any of these methods:

1. Drag and drop an image into the Claude Code window
2. Copy an image and paste it into the CLI with `Ctrl+V`, or with [`Alt+V` on Windows and WSL](/docs/en/interactive-mode)
3. Provide an image path to Claude, for example "Analyze this image: /path/to/your/image.png"

**2. Ask Claude to analyze the image**

```text wrap theme={null}
What does this image show?
```

```text wrap theme={null}
Describe the UI elements in this screenshot
```

```text wrap theme={null}
Are there any problematic elements in this diagram?
```

**3. Use images for context**

```text wrap theme={null}
Here's a screenshot of the error. What's causing it?
```

```text wrap theme={null}
This is our current database schema. How should we modify it for the new feature?
```

**4. Get code suggestions from visual content**

```text wrap theme={null}
Generate CSS to match this design mockup
```

```text wrap theme={null}
What HTML structure would recreate this component?
```

> [!TIP]
>
> Tips:
>
> * Use images when text descriptions would be unclear or cumbersome
> * Include screenshots of errors, UI designs, or diagrams for better context
> * You can work with multiple images in a conversation
> * Image analysis works with diagrams, screenshots, mockups, and more
> * When Claude references images (for example, `[Image #1]`), `Cmd+Click` (Mac) or `Ctrl+Click` (Windows/Linux) the link to open the image in your default viewer

***

### Reference files and directories

Use @ to quickly include files or directories without waiting for Claude to read them.

**1. Reference a single file**

```text wrap theme={null}
Explain the logic in @src/utils/auth.js
```

This includes the content of the file in the conversation when it fits the [Read tool](/docs/en/tools-reference)'s token limit, 25,000 tokens by default. A text file larger than 256KB isn't included.

**2. Reference a directory**

```text wrap theme={null}
What's the structure of @src/components?
```

**3. Reference MCP resources**

```text wrap theme={null}
Show me the data from @github:repos/owner/repo/issues
```

See [MCP resources](/docs/en/mcp) for details.

> [!TIP]
>
> Tips:
>
> * File paths can be relative or absolute
> * Type `@` to open a suggestion menu and press Tab to complete the path
> * @ file references add `CLAUDE.md` in the file's directory and parent directories to context
> * Directory references show file listings, not contents
> * You can reference multiple files in a single message (for example, "@file1.js and @file2.js")

To stop `@` references from including file contents and directory listings, set [`CLAUDE_CODE_DISABLE_FILE_MENTIONS`](/docs/en/env-vars) to `1` in your shell or in the [`env` block](/docs/en/env-vars) of user settings or [managed settings](/docs/en/managed-settings). Claude then receives the paths you referenced with a note to read them using its file tools. The variable requires Claude Code v2.1.299 or later, and Claude Code ignores it in project and local settings.

Your [`PreToolUse` hooks](/docs/en/hooks) don't run when Claude Code includes a file you reference with `@`, because it makes no tool call. If you rely on those hooks to control what Claude reads, block specific paths or stop `@` references from including files:

* **Block specific paths**: add a [`Read` deny rule](/docs/en/permissions) for them. Claude Code doesn't include a file that the rule matches.
* **Stop `@` references from including files**: set `CLAUDE_CODE_DISABLE_FILE_MENTIONS=1`, which stops `@` file and directory references in your messages from including content, even for paths your hooks don't check. Your matching hooks then run before Claude opens a referenced path with a tool such as `Read`.

***

### Run Claude on a schedule

Suppose you want Claude to handle a task automatically on a recurring basis, like reviewing open PRs every morning, auditing dependencies weekly, or checking for CI failures overnight.

Pick a scheduling option based on where you want the task to run:

| Option | Where it runs | Best for |
| :- | :- | :- |
| [Cloud scheduled tasks](/docs/en/routines) | Cloud, Anthropic-managed by default | Tasks that should run even when your computer is off. Can also trigger on API calls or GitHub events in addition to a schedule. Configure at [claude.ai/code/routines](https://claude.ai/code/routines). |
| [Desktop scheduled tasks](/docs/en/desktop-scheduled-tasks) | Your machine, via the desktop app | Tasks that need direct access to local files, tools, or uncommitted changes. |
| [GitHub Actions](/docs/en/github-actions) | Your CI pipeline | Tasks tied to repo events like opened PRs, or cron schedules that should live alongside your workflow config. |
| [`/loop`](/docs/en/scheduled-tasks) | The current CLI session | Quick polling while a session is open. |

> [!TIP]
>
> When writing prompts for scheduled tasks, be explicit about what success looks like and what to do with results. The task runs autonomously, so it can't ask clarifying questions. For example: "Review open PRs labeled `needs-review`, leave inline comments on any issues, and post a summary in the `#eng-reviews` Slack channel."

***

### Ask Claude about its capabilities

Claude can answer questions about its own features and limitations. To get an answer from the current documentation, ask it to check the Claude Code docs.

#### Example questions

```text wrap theme={null}
check the Claude Code docs: can Claude Code create pull requests?
```

```text wrap theme={null}
how does Claude Code handle permissions?
```

```text wrap theme={null}
what skills are available?
```

```text wrap theme={null}
how do I use MCP with Claude Code?
```

```text wrap theme={null}
how do I configure Claude Code for Amazon Bedrock?
```

```text wrap theme={null}
what are the limitations of Claude Code?
```

> [!NOTE]
>
> Run `/powerup` in the terminal for interactive lessons with animated demos.

> [!TIP]
>
> Tips:
>
> * Ask specific questions to get detailed answers
> * Claude can explain complex features like MCP integration, enterprise configurations, and advanced workflows

***

## Resume previous conversations

When a task spans multiple sittings, pick up where you left off instead of re-explaining context. Claude Code saves every conversation locally.

```bash theme={null}
claude --continue
```

This resumes the most recent session in the current directory; if there isn't one yet, it prints `No conversation found to continue` and exits. Use `claude --resume` to choose from a list, or `/resume` from inside a running session. See [Manage sessions](/docs/en/sessions) for naming, branching, and the full picker reference.

## Run parallel sessions with worktrees

Work on a feature in one terminal while Claude fixes a bug in another, without the edits colliding. Each [git worktree](https://git-scm.com/docs/git-worktree) is a separate checkout on its own branch, created from an existing commit, so the repository needs at least one commit first.

```bash theme={null}
claude --worktree feature-auth
```

Run the same command with a different name in a second terminal to start an isolated parallel session. See [Worktrees](/docs/en/worktrees) for cleanup, `.worktreeinclude`, and non-git VCS support. To monitor parallel sessions from one screen instead of separate terminals, see [background agents](/docs/en/agent-view).

## Plan before editing

For changes you want to review first, switch to plan mode. Claude reads files and proposes a plan before starting the work. The status bar shows `⏸ plan mode on` while plan mode is active.

```bash theme={null}
claude --permission-mode plan
```

See [Plan mode](/docs/en/permission-modes) for the approval flow and editing the plan in your text editor.

## Delegate research to subagents

Exploring a large codebase fills your context with file reads. Delegate the exploration so only the findings come back.

```text wrap theme={null}
use a subagent to investigate how our auth system handles token refresh
```

The subagent reads files in its own context window and reports a summary. See [Subagents](/docs/en/sub-agents) for defining custom agents with their own tools and prompts.

## Pipe Claude into scripts

Run Claude non-interactively for CI, pre-commit hooks, or batch processing.

```bash theme={null}
git log --oneline -20 | claude -p "summarize these recent commits"
```

See [Non-interactive mode](/docs/en/headless) for output formats, permission flags, and fan-out patterns.

## Next steps

> [card] [Best practices](/docs/en/best-practices)
>
> Patterns for getting the most out of Claude Code

> [card] [Manage sessions](/docs/en/sessions)
>
> Resume, name, and branch conversations

> [card] [Worktrees](/docs/en/worktrees)
>
> Run isolated parallel sessions

> [card] [Extend Claude Code](/docs/en/features-overview)
>
> Add skills, hooks, MCP, subagents, and plugins


Source: https://code.claude.com/docs/en/prompt-library

# Prompt library

> Copy-paste prompts for Claude Code, tagged by task and role.

This is a library of prompts to copy into Claude Code. Use it to explore ways of working you haven't tried, or when you're not sure where to start.

The prompts are collected from various Anthropic guides, including [Common workflows](/docs/en/common-workflows), [Best practices](/docs/en/best-practices), and [How Anthropic teams use Claude Code](https://claude.com/blog/how-anthropic-teams-use-claude-code). They're starting points rather than scripts. Select a prompt's title and read **Why this works** to see the pattern behind it so you can write your own.

Replace details such as file names and numbers with your own before you send one of these example prompts to Claude Code.

* **Get oriented in a new repository**: `give me an overview of this codebase: architecture, key directories, and how the pieces connect`
* **Explain unfamiliar code**: `explain what src/scheduler/queue.ts does and how data flows through it. write it up as an HTML page with a diagram, then open it in my browser`
* **Find where something happens**: `where do we validate uploaded file types?`
* **Check what breaks before you delete**: `what would break if I deleted the retryWithBackoff helper?`
* **Trace how code evolved**: `look through the commit history of internal/auth/session.go and summarize how it evolved and why`
* **Scope a change before you start**: `which files would I need to touch to add a dark mode toggle to settings?`
* **Ask the codebase a product question**: `I am a PM. walk me through what happens when a user clicks Export to PDF, from the UI down to the result`
* **Plan a multi-file change before touching code**: `plan how to refactor the payment module to support multiple currencies. list the files you would change, but don't edit anything yet`
* **Draft a spec by interview**: `I want to build per-workspace rate limits. interview me about implementation, UX, edge cases, and tradeoffs until we have covered everything, then write the spec to SPEC.md`
* **Turn a meeting into tickets**
  * Needs: your issue tracker added as a [claude.ai connector](/docs/en/mcp) or [MCP server](/docs/en/mcp).
  * `read @meeting-notes.md and write up the action items, then create a ticket in our issue tracker for each one, with acceptance criteria`
* **Map edge cases before building**: `list the error states, empty states, and edge cases for the file upload flow that the design needs to cover`
* **Turn a mockup into a working prototype**
  * Paste, drag, or @-mention your mockup image, then send this:
  * `here is a mockup. build a working prototype I can click through, matching the layout and states shown`
* **Implement from a screenshot and self-check**
  * Needs: a way for Claude to render and screenshot the result. The [Desktop app](/docs/en/desktop) has this built in. In the terminal, install the [Chrome extension](/docs/en/chrome) or a Playwright [MCP](/docs/en/mcp) server.
  * Paste, drag, or @-mention your design image, then send this:
  * `implement this design, then take a screenshot of the result, compare it to the original, and fix any differences`
* **Follow an existing pattern**: `look at how the existing webhook handler is implemented to understand the pattern, then build a payments webhook handler the same way`
* **Generate docs for undocumented code**: `find the public functions in src/auth/ without JSDoc comments and add them, matching the style already used in the file`
* **Add a small, well-defined feature**: `add a /health endpoint that returns the app version and uptime`
* **Build a small internal tool from scratch**: `create a drag-and-drop Kanban board with three columns using HTML, CSS, and vanilla JavaScript, then open it in my browser`
* **Work an issue end to end**
  * Needs: the [gh CLI](https://cli.github.com) authenticated, or GitHub added as a [claude.ai connector](/docs/en/mcp).
  * `read issue #312, implement the fix, and run the tests`
* **Find and update copy across the codebase**: `find every place we say "Sign up free" or a close variant, show me each one in context, then update them all to "Start free trial". leave tests and the changelog alone`
* **Draft a document from past examples**: `read the privacy impact assessments in legal/pia/ to learn the structure and voice, then draft a new one for the new analytics integration`
* **Write tests, run them, fix failures**: `write tests for app/parsers/feed.py, run them, and fix any failures`
* **Drive implementation from tests**: `write tests for the password reset flow first, then implement it until they pass`
* **Fill gaps from a coverage report**: `read coverage/coverage-summary.json and add tests for the lowest-covered files until each is above 80%`
* **Migrate a pattern across the codebase**: `migrate everything from the old logging API to the structured logger: identify every place that needs to change, then make the changes`
* **Port code to another language**: `port this Python module to Rust, keeping the same public API and test behavior`
* **Optimize against a measurable target**: `optimize the search query to bring p95 latency from 2s down to under 500ms`
* **Fix a precise visual bug**: `the login button extends 20px beyond the card border on mobile. fix it.`
* **Review your changes before you commit**: `review my uncommitted changes and flag anything that looks risky before I commit`
* **Review a pull request**
  * Needs: the [gh CLI](https://cli.github.com) authenticated, or GitHub added as a [claude.ai connector](/docs/en/mcp).
  * `review PR #247 and summarize what changed, then list any concerns`
* **Review infrastructure changes before applying**
  * Paste your plan output into the prompt first, then send this:
  * `here is my Terraform plan output. what is this going to do, and is anything here going to cause problems?`
* **Run a security review with a subagent**: `use a subagent to review src/api/ for security issues and report what it finds`
* **Catch issues before formal review**: `review launch-post.md for unsupported claims, missing attributions, and brand-guideline issues and list anything I should fix before it goes to legal`
* **Course-correct a wrong approach**: `that is not right: the function signature needs to stay backward-compatible. try a different approach`
* **Narrow the scope of a change**: `that is too much. keep only the changes to the validation logic in src/forms/ and undo your other edits`
* **Turn a correction into a rule**: `you keep using default exports when this project uses named exports. add a rule to CLAUDE.md so this stops happening`
* **Resolve merge conflicts**: `resolve the merge conflicts in this branch and explain what you kept from each side`
* **Commit with a generated message**: `commit these changes with a message that summarizes what I did`
* **Open a pull request from a ticket**
  * Needs: your issue tracker added as a [claude.ai connector](/docs/en/mcp) or [MCP server](/docs/en/mcp).
  * `find the ticket about the login timeout in our issue tracker and open a PR that implements it`
* **Draft release notes from git history**: `compare v2.3.0 to v2.4.0 and draft release notes grouped by feature, fix, and breaking change`
* **Write a CI workflow**: `write a GitHub Actions workflow that runs the tests and deploys to staging on every push to main`
* **Find and fix a failing test**: `the UserAuth test is failing, find out why and fix it`
* **Investigate a reported error**: `users are seeing 500 errors on /api/settings. investigate and tell me what is going on`
* **Fix a build error at the root**
  * Paste the error output into the prompt first, then send this:
  * `here is a build error. fix the root cause and verify the build succeeds`
* **Investigate a production incident**: `the checkout endpoint started returning 500s an hour ago. check the logs, recent deploys, and config changes, then tell me the most likely cause`
* **Diagnose from a console screenshot**
  * Paste, drag, or @-mention your screenshot, then send this:
  * `here is a screenshot of our Kubernetes dashboard. walk me through why this pod is failing and give me the exact commands to fix it`
* **Query logs in plain English**
  * Needs: your data warehouse or log store added as a [claude.ai connector](/docs/en/mcp) or [MCP server](/docs/en/mcp).
  * `show me all failed logins for the auth service over the past 24 hours. write the query, run it, and tell me what stands out`
* **Analyze a data file**
  * Drag your file into the prompt, or replace the path below with an @-mention of your own:
  * `read @reports/q1-signups.csv, summarize the key patterns, and write the results to an HTML page with charts, then open it in my browser`
* **Generate variations from performance data**
  * Drag your file into the prompt, or replace the path below with an @-mention of your own:
  * `read @ads-performance.csv, find the underperforming headlines, and generate 20 new variations that stay under 90 characters`
* **Turn a recurring task into a skill**: `create a /precommit skill for this project that runs the linter and tests, then drafts a commit message`
* **Add a hook for repeat behavior**: `write a hook that runs prettier after every edit to a .ts or .tsx file`
* **Connect a tool with MCP**: `connect our error tracker via MCP so you can read its stack traces directly`
* **Capture what to remember for next time**: `summarize what we did this session and suggest what to add to CLAUDE.md`

## What makes these prompts work

The prompts above share a few patterns. Recognizing them helps you adapt any prompt here to your own task.

**Describe the outcome, not the steps.** Say what you want and let Claude find the files. The prompt below works without naming a single file path.

```text wrap theme={null}
add rate limiting to the public API and make sure existing tests still pass
```

**Give it a way to check its own work.** Ask for run, test, compare, or verify in the same prompt so Claude iterates instead of stopping after one attempt. To check the finished change against the running app, run [`/verify`](/docs/en/skills).

```text wrap theme={null}
write the migration, run it against the dev database, and confirm the schema matches
```

**Point at a reference.** Name an existing file, test, or pattern to match so the new code is consistent with what you already have.

```text wrap theme={null}
add a settings page that follows the same layout as the profile page
```

**State the measurable target.** When the goal is performance or coverage, give the metric and threshold so completion is unambiguous.

```text wrap theme={null}
get the bundle size under 200KB and show me what you removed
```

**Give it the artifact.** Paste errors, logs, screenshots, and plan output directly in the prompt, or type `@` to reference a file. Claude reads the source instead of your description of it.

```text wrap theme={null}
why is the build failing? @build.log
```

**Say how you want the answer.** Name the format, length, or audience so the explanation fits how you'll use it. To make a format the default for every response, set an [output style](/docs/en/output-styles).

```text wrap theme={null}
explain how the payment retry logic works as an HTML page with a diagram, then open it in my browser
```

For more on each pattern, see [best practices](/docs/en/best-practices).

## Where these come from

These prompts are based on patterns from published Anthropic resources:

* [Common workflows](/docs/en/common-workflows): step-by-step guides for the core tasks
* [Best practices](/docs/en/best-practices): prompting patterns and project setup
* [How Anthropic teams use Claude Code](https://claude.com/blog/how-anthropic-teams-use-claude-code): real workflows from engineering, product, design, and data teams, with deep dives on [legal](https://claude.com/blog/how-anthropic-uses-claude-legal), [marketing](https://claude.com/blog/how-anthropic-uses-claude-marketing), and [cybersecurity](https://claude.com/blog/how-anthropic-uses-claude-cybersecurity)
* [Scaling agentic coding guide](https://resources.anthropic.com/hubfs/Scaling%20agentic%20coding%20across%20your%20organization.pdf): the enterprise adoption guide

For video walkthroughs of these patterns, see the free [Claude Code in Action](https://academy.claude.com/courses/claude-code-in-action) course on [Claude Academy](https://academy.claude.com/).

## Related resources

The prompts on this page are starting points. Once one works for your project, the next step is making it repeatable: save it as a [skill](/docs/en/skills) so anyone on your team can run it as a `/command`, and record the conventions Claude learned in [CLAUDE.md](/docs/en/memory) so every session starts with that context instead of Claude relearning it. For larger or riskier changes, [plan mode](/docs/en/permission-modes) shows you the file list before any edits happen.

If you're introducing Claude Code across a team, see [administration](/docs/en/admin-setup) for managed settings and policy, and [costs and usage](/docs/en/costs) for how this work is billed on your plan.


Source: https://code.claude.com/docs/en/best-practices

# Best practices for Claude Code

> Get more out of Claude Code: tell Claude what it can't see, give it a check to run, and enforce the rules that can't have exceptions.

Claude Code is built in a way that, in most cases, your first plain prompt in a fresh session already does the right thing, without any setup on your part.

For example:

* To let commands run without you approving each one, new terminal and VS Code sessions start in [auto mode](/docs/en/permission-modes).
* To keep your main conversation focused while independent work happens in parallel, Claude can delegate to [subagents](/docs/en/sub-agents).
* To keep a long session going without you managing it, your conversation is compacted automatically before the context window fills.

This page covers what to do when the defaults aren't enough. That usually happens when your project has knowledge, rules, or constraints that Claude can't see from the code alone:

* A deploy process that lives in someone's head
* A file that must never be read
* A check that has to pass before anything counts as done
* A budget you need to stay under

No default can know those things about your project, so this is where a small amount of setup on your side pays off.

When a session doesn't go the way you expected, it's almost always one of these:

* Claude built something different from what you had in mind, or it has to rediscover the same fact at the start of every session. It's missing information it can't get from reading the repo. See Tell Claude what it can't see.
* Claude said it was done and it wasn't quite, usually because it had no way to check its own work. See Give Claude a check to run.
* Claude did something that must never happen in this repo, or skipped a step that must always happen. A prompt alone can't guarantee either of those. See Enforce the rules that can't have exceptions.
* Claude got it right, but it took more time, tokens, or permission prompts than the task was worth. See Change a default.

Let Claude run without you applies the same four points to unattended runs, and What you can stop doing lists the advice that current models have made unnecessary.

> [!NOTE]
>
> Setup for a whole team is on a separate page: [Set up Claude Code for your organization](/docs/en/admin-setup).

## Deterministic and non-deterministic instructions

Every instruction you give Claude Code is one of these:

1. Non-deterministic: you write the instruction, and Claude (the model) reads it. This can be your prompt, `CLAUDE.md`, or a skill. The model then decides what to do with this information. It usually follows your commands, and current models are good at understanding your intent without much context, but there's no *guarantee* that it'll follow your instructions.
2. Deterministic: you configure the instruction, and Claude Code (the harness) *has* to execute this. This can be a hook, a deny rule, or a managed setting. Claude Code applies this every time, no matter what the model decided to do.

Most things in Claude Code come in both forms:

| | Non-deterministic (Claude decides) | Deterministic (you configure) |
| :- | :- | :- |
| What to do | Your prompt, `CLAUDE.md`, skills Claude picks up itself | Hooks, and which skills only you can start |
| What it can touch | Auto mode's classifier | Deny rules, the sandbox in [strict mode](/docs/en/sandbox-setup), managed settings |
| When it's done | A request for evidence, `/goal`, `/code-review` | Tests, typecheck, a `Stop` hook, CI |
| How much it spends | Effort level, Claude's own pace | `--max-turns` or [`--max-budget-usd`](/docs/en/cli-reference) with `-p`, a [spend limit](/docs/en/costs) you've set |
| Who has the last word | Claude's summary of what it did | Branch protection, a person who approves the merge |

Most of the time, you want Claude to decide. Almost every guideline has exceptions, and current models are good at reading the code in front of them and judging whether a guideline fits the situation. With the actual code in front of it, Claude is usually better placed to make that call than a rule you wrote in advance.

The deterministic kind is for a rule you don't want left to Claude's judgment. This doesn't have to be anything dramatic. Auto mode already [blocks the dramatic things](/docs/en/permission-modes), like a production deploy or a force push over someone's work. It's usually something specific to *your* project, and it can be as niche as you want it to be:

* Never edit the generated client in `src/gen/`
* Always run the license-header script after creating a file

You could've written either of these as a line in `CLAUDE.md` or in your prompt, and Claude would follow it nearly every time. But no matter how strongly you word it, whether Claude follows that line on a given turn is still Claude's call.

> [!TIP]
>
> If you keep adding emphasis to a `CLAUDE.md` line and Claude still misses it, that's a sign the line belongs in a hook. The reverse holds too: if you have hooks for things that are only preferences, delete them and let Claude decide.

## Tell Claude what it can't see

> [!TIP]
>
> Only write down what Claude can't find by reading the repo, or what it would otherwise spend time rediscovering every session.

Claude starts every task by reading your code, and current models are *very* good at this. They'll find your file layout, your conventions, your test framework, and how existing components are built, usually faster than you could explain them. That means Claude already knows most of what you might be tempted to write down for it.

What it can't find is the information that was never in the repo:

* A decision your team made in a meeting
* A deploy process that lives in one person's head
* The environment variable your integration tests need

There's also information that *is* in the repo but takes a few minutes of digging to find, and Claude has to redo that digging at the start of every session.

A good test before you write anything down for Claude:

1. Could it find this by reading the code?
2. Would it actually go and look?

If both are yes, leave it out.

### Write a specific prompt

A specific prompt helps for the same reason, because it gives Claude information it doesn't already have. If you name the file, describe the symptom, and say what "fixed" looks like up front, you usually save yourself a round of corrections later.

The same goes for a preference between two reasonable approaches: Claude can't read that from the code, so if you care which one it picks, say so up front.

| Instead of | Try |
| :- | :- |
| *"fix the login bug"* | *"users report login fails after the session times out. look at token refresh in src/auth/, write a failing test that reproduces it, then fix it"* |
| *"add a calendar widget"* | *"follow the pattern in HotDogWidget.php and build a calendar widget that lets you pick a month and page between years. no new libraries"* |

If you already have the thing Claude needs, hand it over instead of describing it:

* A file: type `@` and the path to [include the file contents](/docs/en/common-workflows) in your message.
* An image: paste the screenshot of the design or the error into the prompt.
* Command output: pipe it in from your shell with `cat error.log | claude -p "what's going on here"`.

Phrases like `think step by step` or `be thorough` are ordinary prompt text rather than keywords. The main control for how hard Claude thinks is the [effort level](/docs/en/model-config), which Change the model and effort covers. Wording like that can still nudge Claude within its effort setting, but it won't lift it past it.

One phrase that does still help is `be ambitious`. Claude tends to read a request conservatively and build the smallest thing that satisfies it, since it can't see how much you were hoping for. When you want the fuller version, with the edge cases handled and the natural follow-on included, say so:

```text theme={null}
build the settings page from the mockup. be ambitious: empty and error states, the save flow wired up, keyboard navigation, not just the layout
```

That's telling Claude about scope, which only you know, rather than how hard to think.

And when you're exploring rather than fixing something specific, a vague prompt like `what would you improve in this file?` is completely fine. You'll correct a bit more as you go, and that's the trade-off.

### Brainstorm with Claude first

When you don't know exactly what you want yet, you don't have to work it all out before you prompt. Ask Claude to interview you instead:

```text theme={null}
I want to add rate limiting to the public API but haven't thought it through yet. Interview me until you could write the spec, then write it to SPEC.md.
```

Claude comes back with multiple-choice questions about the parts you haven't pinned down: per-user versus per-key limits, what happens to requests over the limit, what's out of scope. It keeps asking until the answers add up to a spec.

Once `SPEC.md` exists, start a fresh session to build from it, so the build begins with a clean context and a written definition of done. It's also the file you'll point the reviewer at later, in Give Claude a check to run.

### Keep CLAUDE.md short

Claude Code loads [`CLAUDE.md`](/docs/en/memory) into every session, which means every line in it takes a little of Claude's attention on *every* task, whether it's relevant or not. That's why the file works best when it only holds what Claude couldn't work out from the code itself:

* How to confirm work in this repo: the exact test, typecheck, and lint commands, and how to run a single test file
* Places where the code is misleading: an old pattern that's everywhere but that new code must not copy, or a directory that looks unused but isn't
* Decisions that aren't in the repo: which error helper the team settled on, how deploys work, what needs a migration review
* Anything you've had to correct twice already

A `CLAUDE.md` that passes that test stays short:

```markdown CLAUDE.md theme={null}
# Commands
- Install: pnpm install
- Run one test file: pnpm vitest run path/to/file.test.ts
- Typecheck: pnpm tsc --noEmit

# Conventions
- Use the error helpers in src/lib/errors.ts, never throw raw strings
- src/legacy/ is still live but don't copy its patterns into new code

# Gotchas
- Integration tests need DATABASE_URL set, see .env.example
```

To confirm the file loaded, run [`/context all`](/docs/en/commands) in a new session with [Remote Control](/docs/en/remote-control) off. Look for `CLAUDE.md` in the **Memory files** list.

Notice that the typecheck line is only the command. Claude needs to know the command so it can check its own work as it goes. To have Claude Code run the typecheck itself and send Claude back to work when it fails, use a `Stop` hook (section: Enforce the check with a Stop hook).

You don't have to write the file from scratch:

* `/init` generates a starting version from your codebase. From there the work is mostly removing lines. The [memory guide](/docs/en/memory) recommends staying under 200.
* `/doctor` suggests cuts for anything Claude can [already work out from the code](/docs/en/memory).
* `/doctor prompt-audit` flags instructions that were written for older models, point at files that no longer exist, or [contradict each other](/docs/en/memory).

Your personal preferences go in `CLAUDE.local.md` instead of `CLAUDE.md`, and you add that file to `.gitignore` so it stays out of the repo.

If your repo already has an `AGENTS.md`, Claude [reads it](/docs/en/memory) until you add a `CLAUDE.md` or `CLAUDE.local.md`. To have Claude read both, [import `AGENTS.md`](/docs/en/memory) into the file you add.

> [!NOTE]
>
> If Claude keeps ignoring a line that *is* in `CLAUDE.md`, adding IMPORTANT probably won't fix it. Either the file has grown long enough that the line gets lost, or the line is a rule that can't have exceptions, in which case it belongs in a hook (section: Enforce the rules that can't have exceptions).

### Scope rules to one part of the codebase

If a rule only matters in one part of the codebase, put it in [`.claude/rules/`](/docs/en/memory) with a `paths:` filter so it only loads when Claude is actually working there. For example, this `.claude/rules/api.md` loads for TypeScript files under `src/api/`:

```markdown .claude/rules/api.md theme={null}
---
paths:
  - "src/api/**/*.ts"
---
- Validate request bodies with the zod schemas in src/api/schemas/, don't hand-roll checks
- Every new endpoint needs an entry in openapi.yaml, CI fails without it
```

### Put team procedures in skills

A more capable model knows more about engineering, but not how *your* team does a release, what your incident runbook says, or how you want API docs written. That kind of knowledge goes in a [skill](/docs/en/skills): a procedure or a piece of team knowledge saved at `.claude/skills/<name>/SKILL.md`.

Skills are also lighter on context than `CLAUDE.md` for this kind of thing. For a skill Claude can start on its own, it sees the name and description in every session, but only [reads the full file](/docs/en/skills) when the task calls for it. A long release procedure sitting in a skill doesn't weigh on your unrelated bug fix the way it would in `CLAUDE.md`.

> [!NOTE]
>
> The `CLAUDE.md` rule applies to skills too: only write down what Claude can't find on its own.

For a workflow with side effects, like actually cutting that release, add `disable-model-invocation: true`. Claude then [can't start the skill on its own](/docs/en/skills), and it only runs when you type `/release` yourself. Saved as `.claude/skills/release/SKILL.md`, it could look like this:

```markdown .claude/skills/release/SKILL.md theme={null}
---
name: release
description: Cut a new release. Bumps the version, writes the changelog entry, tags it and pushes the tag so CI can publish.
disable-model-invocation: true
---
1. Make sure you're on main with a clean tree. If not, stop and ask.
2. Run `pnpm changeset version` and commit the result.
3. Summarize the PRs merged since the last tag into CHANGELOG.md, one line each, user-facing changes only.
4. Tag `v<new version>` and push the tag. CI publishes from there, never publish from your machine.
```

### Connect the tools Claude needs

Some of what Claude can't see lives in another system entirely, like your issue tracker or your error dashboard. If that system has a CLI, that's usually the easiest way in. With `gh` installed and signed in, for example, Claude will open pull requests and read review comments without any explanation from you. For a CLI it hasn't seen before, pointing it at `--help` is enough.

For systems without a CLI, there's [MCP](/docs/en/mcp). You add a server from your shell:

```bash theme={null}
claude mcp add --transport http notion https://mcp.notion.com/mcp
```

To see the server, run `/mcp` in a new session in the project where you added it. Each connected server adds its tool names and instructions to the context, so it's worth [turning off the ones you don't need](/docs/en/mcp) in the `/mcp` panel.

And if you work in a typed language, a [code intelligence plugin](/docs/en/plugins/code-intelligence) lets Claude jump straight to a definition instead of reading through many files to find it.

## Give Claude a check to run

Claude stops when the work looks done. If it has nothing to run that tells it whether the work actually *is* done, "looks done" is all it has to go on. In practice that makes you the test suite, and every mistake sits there until you happen to notice it.

If you give it something that comes back pass or fail, Claude can close that loop itself. It makes the change, runs the check, and if something broke it reads the output and fixes it before running the check again.

> [!TIP]
>
> Give Claude something it can run that comes back pass or fail. Once it has that, it can keep going on its own and you don't have to watch.

The check can be almost anything, as long as Claude can read the result:

* A test file
* A build's exit code
* A linter
* A script that diffs output against a fixture
* A [browser screenshot](/docs/en/chrome) next to the mockup

If your repo already has one of these, the single most useful line in your `CLAUDE.md` is the command that runs it.

How strict you make the check is up to you. The options go from Claude deciding for itself all the way to Claude Code enforcing it:

* In the prompt: `run the auth tests after, and keep going until they pass`. Claude decides for itself when it's satisfied. This works for any task, today, with no setup.
* As a goal: [`/goal all tests in tests/auth pass and lint is clean`](/docs/en/goal) sets a condition that a separate model checks against the conversation after every turn, and Claude keeps going until it's met. You rarely need this in the session yourself. It matters for long background runs, where Claude sometimes ends a turn with a progress summary while items are still open, and the goal sends it back.
* As a Stop hook: a [`Stop` hook](/docs/en/hooks) runs your script whenever Claude tries to end its turn, and sends Claude back to work if the script exits with code 2. This one is enforced by Claude Code (the harness), with exceptions such as the [block limit](/docs/en/hooks) and [structured output that matches your schema](/docs/en/hooks). There's an example further down (section: Enforce the check with a Stop hook).
* By someone who didn't write the code: in the terminal, [`/code-review`](/docs/en/code-review-local) reviews the diff in a fresh subagent that hasn't seen your conversation.

Whichever option you use, ask Claude for *evidence*: the command it ran and its output, or the screenshot. "All tests pass" on its own tells you very little, and reading the output is faster than rerunning the check yourself. For a session you weren't watching, it's also the only evidence you have.

> [!TIP]
>
> Once Claude says it's done, you can also run [`/verify`](/docs/en/skills) in the session, which has Claude build and run the app and look at the result. That catches the kind of problem that tests and typechecks miss.

### Review against your spec

If you'd rather have the review check the work against your plan than hunt for bugs in general, write the review prompt yourself:

```text theme={null}
use a subagent to review the rate limiter diff against SPEC.md, check every requirement is implemented and the listed edge cases have tests, report gaps that affect correctness and skip style
```

> [!NOTE]
>
> Don't drop the `skip style` part of that prompt. A reviewer that's asked to find problems will always find *something*. If you fix every finding, you end up with extra abstraction layers and tests for cases that can't happen.

### Enforce the check with a Stop hook

The `Stop` hook version of the typecheck rule is a few lines in `.claude/settings.json`. Exit code 2 is what blocks the stop. Whatever the command prints to stderr goes back to Claude as the reason it can't finish yet, which is why the compiler output is redirected there:

```json .claude/settings.json theme={null}
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          { "type": "command", "command": "pnpm tsc --noEmit 1>&2 || exit 2" }
        ]
      }
    ]
  }
}
```

To see it work, introduce a type error in your code, then ask Claude a question. Instead of finishing, Claude receives the compiler errors and keeps going until `tsc` passes. If the hook blocks [eight stops in a row](/docs/en/hooks) with no tool call between them, Claude Code overrides the next block and ends the turn. To raise the cap, set [`CLAUDE_CODE_STOP_HOOK_BLOCK_CAP`](/docs/en/env-vars).

## Enforce the rules that can't have exceptions

> [!TIP]
>
> For a rule you don't want left to Claude's judgment, use a hook, a deny rule, or a managed setting. `CLAUDE.md` is for guidelines, and Claude is allowed to decide a guideline doesn't apply.

Take three rules you might have in `CLAUDE.md` today: `Never read .env`, `Always run the formatter after editing`, `Don't touch the migrations folder`. Claude will follow these almost every time. For the few where "almost" isn't good enough, move them out of `CLAUDE.md` and into configuration that Claude Code (the harness) applies itself. From then on, the outcome doesn't depend on what the model remembers or decides.

### Enforce steps with hooks

[Hooks](/docs/en/hooks-guide) run something of yours at fixed points in Claude's loop: before or after a tool call, when Claude tries to stop, when a session starts, and so on. That something can be:

* A shell command (the usual case)
* A POST to an HTTP endpoint
* A tool call on one of your MCP servers
* A [`prompt` or `agent` hook](/docs/en/hooks), which lets a model decide

A `prompt` or `agent` hook asks *another model* to decide, so it isn't deterministic either. To enforce a rule, use a `command`, `http`, or `mcp_tool` hook. On events such as `PreToolUse`, add [`onFailure: "block"`](/docs/en/hooks) to that hook so a crash or timeout also stops the action. For a hook that scans commits for secrets, say, you'd rather block the commit than let it through unscanned while the scanner is down.

Here's the formatter rule as a `PostToolUse` hook. It runs after every `Edit` or `Write`, and whether Claude remembers the rule no longer matters, because Claude isn't the one running it:

```json .claude/settings.json theme={null}
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          { "type": "command", "command": "f=$(jq -r '.tool_input.file_path') && npx prettier --write --ignore-unknown \"$f\"" }
        ]
      }
    ]
  }
}
```

To check the hook, ask Claude to use the `Edit` tool to add a badly indented line to a file Prettier formats. The saved file comes back with the indentation fixed. To also format files that Claude changes with a shell command such as `sed -i`, [add a hook that scans the working tree](/docs/en/hooks-guide) for changed files.

The migrations rule becomes a [`PreToolUse` hook](/docs/en/hooks-guide) that exits with code 2 for paths under `migrations/`. Ask Claude to `write a hook that blocks edits to the migrations folder`, then check `/hooks`. To block edits by some shell commands too, add an [`Edit(./migrations/**)` deny rule](/docs/en/permissions). Don't overdo it, though: a hook is for a rule with *zero* exceptions, and `Prefer named exports` has plenty, so that one stays in `CLAUDE.md`.

### Limit access with permission rules and the sandbox

[Permission rules](/docs/en/permissions) decide what Claude is allowed to run, read, and fetch. `deny` rules hold in every permission mode, including auto and `bypassPermissions`, which is exactly why the `.env` rule belongs there:

```json .claude/settings.json theme={null}
{
  "permissions": {
    "allow": ["Bash(pnpm tsc --noEmit)"],
    "ask": ["Bash(git push *)"],
    "deny": ["Read(./.env)", "Read(./.env.local)", "Read(./secrets/**)"]
  }
}
```

To check the `deny` rules, ask Claude to open `.env` with the `Read` tool. Claude Code blocks the call.

Rules match tool calls, not intent, so it's worth knowing where the edges are:

* Claude Code also applies the `Read` rule to [some Bash commands](/docs/en/permissions), such as `cat .env`.
* The rule doesn't apply to a script that opens the file.
* A `WebFetch` deny rule for a domain does nothing about `curl` to that same domain, unless the sandbox is on.

For an OS-level limit on filesystem or network access, turn on the [sandbox](/docs/en/sandboxing) with `/sandbox` in a session. It limits Claude's shell commands on macOS, Linux, and WSL2 and [picks up your `Read` deny rules and `WebFetch(domain:...)` rules](/docs/en/sandboxing) too.

By default Claude can still ask to retry a blocked command outside the sandbox, and that request goes through the normal permission flow. [Strict sandbox mode](/docs/en/sandbox-setup), in the `/sandbox` **Overrides** tab, turns that retry off.

> [!WARNING]
>
> Auto mode is a classifier model that judges actions. It's good at that, but like any judgment call it can be wrong. You can also tune what it treats as risky, and your org can turn it off entirely, so your "never" rules belong in deny rules or hooks.

### Choose who a rule applies to

Where a rule lives decides who it applies to:

* `.claude/settings.local.json` and `~/.claude/settings.json` are yours alone. When you select **Yes, and don't ask again** for a command, Claude Code saves that rule to the local file.
* `.claude/settings.json` and the hooks in it belong to the repo. Once you commit them, they apply to everyone who works in the repo. Its deny rules apply right away. Its `allow` rules wait until each person accepts the [trust dialog](/docs/en/permissions) for that folder, and [workspace trust](/docs/en/hooks) also decides when its hooks start running on their machine.
* [Managed settings](/docs/en/managed-settings) belong to the organization. They come from the admin console, MDM, or a `managed-settings.json` file, and they're the place for a security team's policy. For their limits, see [What a developer can change](/docs/en/managed-settings). If you are the person who sets them, see [Set up Claude Code for your organization](/docs/en/admin-setup).

Whatever the scope, keep the enforced set small. Every hook and deny rule will occasionally fire when it shouldn't, and someone has to maintain each one. If you ever find yourself at forty of them, most are probably preferences that Claude could have weighed on its own.

## Change a default

> [!TIP]
>
> The defaults are good enough to leave alone until a task costs more time, tokens, or interruptions than it should. When that happens, run `/usage` in the session to see where it went.

A new session already makes a handful of decisions for you:

* Interactive terminal and VS Code sessions start in auto mode.
* It runs [Claude Opus at medium effort](/docs/en/model-config) on most plans and providers.
* It decides whether to delegate work to subagents.
* It compacts the conversation as it grows.

Most of the time you never think about these. When a task does cost more than it should, one of these four is usually why.

### Change the permission mode

Both ends of the permission range have a cost:

* **Manual mode**: you approve every edit and every command that isn't read-only yourself. Safe, but after the tenth prompt you start approving without reading, and nothing moves while you're away from the keyboard.
* **`bypassPermissions`**: approves everything your deny and ask rules don't cover, which only makes sense in a disposable container.

[Auto mode](/docs/en/permission-modes) sits between the two, and it's what interactive terminal and VS Code sessions [start in](/docs/en/permission-modes). Claude works without stopping for routine approvals, and a classifier model checks actions in [a fixed order](/docs/en/permission-modes) before they run. It concentrates on [the things you'd want a person to stop](/docs/en/permission-modes):

* `curl | bash`
* Production deploys and migrations
* Force pushes over other people's work
* Sensitive data sent to external endpoints
* Actions that look driven by content Claude read rather than by you

When auto mode blocks an action, the action shows up under **Recently blocked** in `/permissions`, where you can [approve the action so Claude may retry](/docs/en/auto-mode-config). After [three blocks in a row](/docs/en/permission-modes) (or twenty in total), auto mode pauses and goes back to asking you.

The sandbox still confines the [shell commands it wraps](/docs/en/sandbox-reference).

> [!NOTE]
>
> You can also say `don't push until I've reviewed` in the conversation, and the classifier [treats that as a block signal](/docs/en/permission-modes). It's still a model reading the transcript, and the sentence can get lost when the conversation compacts, so anything that matters belongs in a deny rule.

The opposite problem is the classifier repeatedly stopping something that's routine in your setup. Rather than approving it manually every time, add it to `autoMode.allow` or describe your trusted infrastructure in the [auto mode configuration](/docs/en/auto-mode-config). It's plain English rather than patterns, and [`/auto-mode-setup`](/docs/en/auto-mode-config) can draft the `environment` part for you from your project and recent sessions:

```json ~/.claude/settings.json theme={null}
{
  "autoMode": {
    "environment": [
      "$defaults",
      "Source control: github.com/example-org and every repo under it",
      "Trusted internal domains: *.internal.example.com"
    ],
    "allow": [
      "$defaults",
      "Deploying to the staging namespace is fine, it's isolated from production and resets nightly"
    ]
  }
}
```

> [!WARNING]
>
> Keep `"$defaults"` in every list you set, because without it your entries [can replace](/docs/en/auto-mode-config) that list's built-in rules instead of adding to them. You can lose the built-in context in `environment`, the exceptions in `allow`, and the blocks on force pushes and production deploys in `soft_deny`.
>
> The `autoMode` block also has to live in `~/.claude/settings.json` rather than the project, because the classifier ignores `autoMode` in project settings.

If you'd rather see an edit or command before it happens, `Shift+Tab` in the session cycles through the permission modes, Manual included, or start with `claude --permission-mode manual` from your shell. If Manual then asks too often, `/fewer-permission-prompts` scans your recent transcripts for common read-only Bash and MCP calls and adds them to an allowlist in `.claude/settings.json`.

### Change the model and effort

[Effort](/docs/en/model-config) is the main control for how long Claude thinks. On most plans and providers, the [default Opus](/docs/en/model-config) runs at `medium`, which is plenty for everyday feature work with a clear scope. The times you'd move it, with `/effort` in the session:

* Raise it with `/effort high` or `/effort xhigh` when getting it right depends on cases that are quick to overlook. Think of a bug in code you didn't write, a flaky test, or a schema change where Claude has to find every reader of the old shape. Claude then checks more edge cases and verifies more of its work before answering, which is where the extra time and tokens go.
* Lower it with `/effort low` when you're going back and forth quickly and reviewing each result anyway: brainstorming, a first sketch, a rename across a few files. Claude gets you a starting point sooner, and since you're steering every step, the extra deliberation wouldn't have changed much besides the wait.
* Save `max` for a hard problem you want Claude to work through without you, like hunting for a security vulnerability. On ordinary tasks it tends to overthink, so the answer costs more and may be no better than `high` would have given you.
* When only the next message needs it, like one tricky question in the middle of otherwise routine work, put [`ultrathink`](/docs/en/model-config) in that prompt instead of changing the setting.

For the model itself, the default Opus handles most coding well and Sonnet costs less on routine work. To use [Claude Fable 5.2](/docs/en/model-config), run `/model fable`. Haiku is a good fit for subagents doing simple jobs.

### Know what subagents cost

Claude can delegate work to [subagents](/docs/en/sub-agents):

* It can send broad codebase searches to the built-in Explore agent.
* It can [fork](/docs/en/sub-agents) side tasks while fork mode is on (the default).
* The subagents it starts run in the background by default, so your main conversation keeps moving.

If Claude does the work itself and you wanted a subagent, ask for one in your prompt.

Subagents pay off in these situations:

* Running independent pieces of work at the same time, so the whole task finishes sooner
* Keeping long output, like a full test run or a wide search, out of your main conversation, where it would otherwise ride along for the rest of the session
* Getting a reviewer that hasn't seen how the code was written
* Giving a task fewer tools than the main session has, like a reviewer that can read but not edit

What they cost you is mostly tokens, since every subagent sends its own requests and they count against the same usage as your main conversation. Sometimes it's time as well: a fresh subagent first has to gather context your conversation already had, so it can end up *slower* than doing the task where you are.

And by default it's the same model (or a smaller one) on the same task. You get parallelism or a fresh pair of eyes out of it, but not a smarter answer.

To spend less on them:

* Set [`model: haiku`](/docs/en/sub-agents) in a subagent's definition if its work is simple, like collecting the files that import a module or checking links in the docs. That kind of job doesn't need the bigger model, and Haiku costs a lot less per request.
* Ask for short summaries back, so twenty results don't fill your context anyway.
* Give a custom subagent in `.claude/agents/` only `tools: Read, Grep, Glob`. Now it's a reviewer that can't edit anything, and that limit is enforced by Claude Code rather than requested in a prompt.

That reviewer is one short file, `.claude/agents/reviewer.md`:

```markdown .claude/agents/reviewer.md theme={null}
---
name: reviewer
description: Reviews changed files against the spec they were built from. Use after implementing a feature, before opening the PR.
tools: Read, Grep, Glob
---
You're reviewing code you didn't write. Compare the changed files against the spec you're given,
check that every requirement is implemented and the listed edge cases have tests,
and report only the gaps that affect correctness. Skip style.
```

Ask Claude to `have the reviewer compare the rate limiter against SPEC.md` and the gaps come back into your session, where Claude can fix them.

### Keep cost and context down

With a 1M-token window on most current models and [auto-compaction](/docs/en/model-config) before it fills, you'll rarely run out of context. You can still *pay* for context you don't need, though. Every request sends the whole conversation, so a session that's collected three unrelated tasks re-reads all three on every turn of the fourth. That's [discounted while the cache is warm](/docs/en/costs) and full price once it expires.

[`/usage`](/docs/en/costs) is the first place to look. On Pro, Max, Ultra, Team, and Enterprise it breaks your usage down by skill, subagent, plugin, and MCP server. It also flags patterns like long context or frequent cache misses once one of them passes 10% of your usage. From there, the usual fixes:

* `/clear` between unrelated tasks, so the next task doesn't keep paying for the previous one's history. In the terminal, `/clear oauth-migration` names the session you're leaving, so you can find it in `/resume` later.
* `/compact` with a focus, like `/compact keep the API changes and the test commands`. On a long session `/compact` is itself a big request, since it reads the whole conversation to summarize it, and even more so once the cache has expired.
* Keep an eye on background work: a `/loop`, a goal's check after every turn, and Claude's own subagents all keep sending requests while you aren't typing.

> [!NOTE]
>
> The [prompt cache](/docs/en/prompt-caching) lasts about an hour on a subscription and five minutes on an API key, cloud provider, or usage credits. Subagents get five minutes unless you change it.
>
> On the one-hour cache, Claude Code can [compact an idle session](/docs/en/settings-reference) that holds about 200K tokens or more, so you continue from a summary. If you don't need the history at all, a fresh session still costs less.

## Steer the session

> [!TIP]
>
> Watch the first minute, press `Esc` the moment Claude drifts, and after two failed corrections run `/clear` and write a better prompt instead of a third.

No amount of configuration replaces watching the first minute and stepping in when Claude heads somewhere you didn't intend. There are only a few controls for that, and they're worth knowing by heart:

* `Esc` stops Claude's current turn and keeps everything up to that point, so you can redirect. To stop background subagents in the terminal, use their [stop shortcut](/docs/en/interactive-mode).
* In a local terminal session, `/rewind`, or `Esc` twice on an empty prompt, opens the [rewind menu](/docs/en/checkpointing). There you roll the code, the conversation, or both back to an earlier prompt. That makes it low-risk to try the bolder approach first and rewind if it doesn't work out. The same menu can also summarize part of the conversation when it has gone stale.
* `/clear` starts over. If you've corrected the same thing twice and it's still wrong, a third correction mostly adds to a conversation that already contains two failed attempts for Claude to keep re-reading. `/clear` plus one new prompt that folds in what you learned works better almost every time.

> [!WARNING]
>
> Checkpoints cover the files Claude edited with its own file tools in your main conversation, so a file that only a Bash command touched [isn't restored](/docs/en/checkpointing). They work alongside git rather than replacing it.

Two smaller ones: [`/btw`](/docs/en/interactive-mode) answers a quick question without adding anything to the history. For work that spans several days, `/rename oauth-migration` in the session names it, so that [`claude --resume oauth-migration`](/docs/en/sessions) from your shell picks it back up later. `claude --continue` resumes the most recent one.

## Let Claude run without you

> [!TIP]
>
> Before a run goes unattended, make sure it knows what done looks like, can check its own work, and can only touch what it should. Give it a cap on turns or spend, and have a person approve the result at the end.

Everything on this page matters a little more once you're not around to catch mistakes. While you're watching, Claude missing some piece of context isn't a big deal: you notice within a message or two and tell it. In a run you started before going to bed, nobody tells it, and you find out the next morning that it spent the whole night building on the wrong assumption.

Before you leave a task running on its own, it's worth going through these five questions with that specific task in mind:

1. Does it know what done looks like? A goal condition, a spec file, or a failing test it has to turn green.
2. Can it check its own work? The test suite, a `Stop` hook, some kind of review step.
3. What's it allowed to touch? Permission rules, `dontAsk`, the sandbox, a worktree, the one branch it may push to.
4. What stops it? `--max-turns`, `--max-budget-usd`, a spend limit.
5. Where does the result go, and who signs off? A PR, a comment, or a summary, and then a person approving the merge, the deploy, or anything else you can't take back.

### Run Claude from a script

[`claude -p "prompt"`](/docs/en/headless) runs once and exits, which is how Claude Code ends up in CI jobs, git hooks, and shell loops.

In a script you'll almost always want a few more flags:

* [`--bare`](/docs/en/headless) skips your hooks, skills, MCP servers, and `CLAUDE.md` files from the repo and your home directory. Set `ANTHROPIC_API_KEY`, pass an [`apiKeyHelper`](/docs/en/settings-reference) in the `--settings` file, or use your cloud provider's credentials, because bare mode doesn't use your claude.ai login.
* `--append-system-prompt`, `--mcp-config`, and `--settings` explicitly pass in what the run *does* need. Hooks you pass with `--settings` [don't run under `--bare`](/docs/en/headless), so don't use `--bare` for a run that needs them.
* `--allowedTools` pre-approves its tools, and [`--permission-mode dontAsk`](/docs/en/permission-modes) refuses most other calls that would have prompted.
* `--output-format json` gives you a single result object to parse, and `stream-json` with `--verbose` streams events as they happen.

Put together, that looks like this:

```bash theme={null}
for file in $(cat files.txt); do
  claude --bare -p "Migrate $file to the new logger API and commit. Reply OK or FAIL." \
    --allowedTools "Read,Edit,Bash(git add *),Bash(git commit *)" \
    --permission-mode dontAsk \
    --max-turns 20
done
```

When a run finishes, Claude replies `OK` or `FAIL`, and a run that hits the turn limit exits with an error instead. Try it on three files first, see what goes wrong, fix the prompt, then run the rest.

Auto mode works with `-p` too if you pass `--permission-mode auto`. In a non-interactive run, a classifier block denies that one action and Claude carries on, and repeated blocks don't pause the run the way they do in a terminal. Read [how the thresholds apply there](/docs/en/permission-modes) before you rely on it.

### Start runs on a schedule or an event

Something has to start a run: you, a timer, or an event like a failed CI check or a new PR.

Inside an open session that's [`/loop`](/docs/en/scheduled-tasks), which repeats a prompt on an interval:

```text theme={null}
/loop 15m check CI on this branch, and if it's red pull the failing job's log, fix it and push
```

Each run is another turn in the same session, so don't leave one going in a long conversation.

For anything that should happen while your laptop is closed, [`/schedule`](/docs/en/routines) in the CLI sets up a [cloud scheduled task](/docs/en/routines) that runs on a timer. It needs a claude.ai login rather than an API key. You can add a GitHub-event trigger by asking Claude, or an API trigger at [claude.ai/code/routines](https://claude.ai/code/routines).

> [!WARNING]
>
> Before you leave a cloud scheduled task running, protect `main` with a [GitHub branch rule the task can't bypass](/docs/en/routines). And watch the first few runs of anything new before trusting it unattended.

### Run sessions in parallel

When you have separate pieces of work going at once, give each its own checkout so the edits can't collide. [`claude -w feature-auth`](/docs/en/worktrees) starts a session in a new worktree, and the desktop app does the same when you [turn on the **Worktree** option](/docs/en/desktop). Each Anthropic-hosted [cloud session](/docs/en/claude-code-on-the-web) gets its own checkout.

A worktree is a fresh checkout, which means gitignored files like `.env` aren't there and dependencies aren't installed. For the first, list the gitignored files you need in a [`.worktreeinclude`](/docs/en/worktrees) at the repo root (same syntax as `.gitignore`) and Claude Code copies them into every worktree it creates:

```text .worktreeinclude theme={null}
.env
.env.local
config/dev-credentials.json
```

Keep the list to small files, since `node_modules` in there would mean a full copy per worktree. For dependencies, keep the install command in `CLAUDE.md` so Claude can run it in a new checkout.

You rarely have to clean any of this up yourself:

* When you exit an unnamed worktree session, Claude Code [can remove a worktree it created with git](/docs/en/worktrees) if `git status` is clean and there are no new commits. Otherwise, or if you named the session with [`-n` or `/rename`](/docs/en/sessions), Claude Code asks first.
* Subagent and background-session worktrees that get left behind [can be removed automatically](/docs/en/worktrees) once they're older than `cleanupPeriodDays` and hold no work.

> [!NOTE]
>
> A `claude -p --worktree` run is one you clean up yourself, since it exits without asking. Remove those with `git worktree remove <path>`, and if git refuses because the worktree is locked, `git worktree unlock <path>` first.

For one big mechanical change across many files, [`/batch migrate every handler to the v2 response helpers`](/docs/en/commands) splits the work into 5 to 30 units and shows you the plan. Once you approve it, each unit gets its own worktree and opens a PR or reports what happened. From your shell, [`claude agents`](/docs/en/agent-view) (still a research preview) gives you one screen for your background sessions.

A second session also works as an independent reviewer. One session writes the rate limiter, and another in the same checkout reviews `@src/middleware/rateLimiter.ts` without having watched it being written. Paste the reviewer's findings into the first session, or ask the reviewer to [send them](/docs/en/cross-session-messaging).

## What you can stop doing

Every one of these was good advice when it was written. Most were workarounds for something the model couldn't reliably do yet, and the models have since caught up. If a few are still habits, here's why it's safe to drop them.

| The old advice | Why it's gone |
| :- | :- |
| The context window is your main constraint, manage it aggressively | Most current models have a 1M-token window and compaction happens on its own, so running out is rare. `/clear` between tasks is still worth doing, because a focused context gets you better answers and costs less. |
| Add IMPORTANT or ALL CAPS to instructions Claude keeps missing | Older models sometimes needed the emphasis. Current ones follow a plainly worded line, and piling on emphasis mostly makes Claude over-apply the rule. If it's a rule that can't bend, turn it into a hook or a deny rule. If the line is getting lost in a long file, the file needs to be shorter. |
| Use subagents to protect your context window | Running out of context is rarely the problem anymore. Subagents are still great for parallel work, keeping noisy output out of your way, and independent review, but each of those costs extra tokens. |
| Delegate to a subagent for a better answer | Handing the same task to a subagent doesn't make the answer any better. A fresh reviewer does help, because it hasn't seen your reasoning, which is a different thing from delegating. |
| `think hard`, `think harder`, `be thorough` in the prompt | Effort is the control for that. Those phrases are ordinary prompt text that nudges Claude within its effort setting rather than keywords that raise it. `ultrathink` still works: it asks for deeper reasoning on that single turn without touching your effort setting. |
| Tell Claude to keep going, loop until done, don't be lazy | Current models usually continue through an agreed task without being told. Giving Claude a check to pass is different, and still worth doing. If a run does stop short, say `continue`, and for runs nobody's watching, [`/goal`](/docs/en/goal) or a `Stop` hook (section: Enforce the check with a Stop hook) can send Claude back to work. |
| Describe your architecture and file layout in `CLAUDE.md` | Claude reads the repo itself. Only write down what isn't in there. |

If any other advice on this page ever starts to feel like busywork, that's probably a sign it belongs in this table too.

## Related resources

* [How Claude Code works](/docs/en/how-claude-code-works): the loop, the tools, and what loads at startup
* [Explore the context window](/docs/en/context-window): what uses space in a session and when it loads
* [Extend Claude Code](/docs/en/features-overview): the choice between skills, hooks, MCP, subagents, and plugins
* [Choose a permission mode](/docs/en/permission-modes) and [Configure permissions](/docs/en/permissions)
* [Manage costs effectively](/docs/en/costs)
* [Run Claude Code programmatically](/docs/en/headless) and [Automate work with cloud scheduled tasks](/docs/en/routines)
* For team leads and admins: [Set up Claude Code for your organization](/docs/en/admin-setup)
