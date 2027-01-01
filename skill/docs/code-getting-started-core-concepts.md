Source: https://code.claude.com/docs/en/how-claude-code-works

# How Claude Code works

> Understand the agentic loop, built-in tools, and how Claude Code interacts with your project.

Claude Code is an agentic assistant that runs in your terminal. While it excels at coding, it can help with anything you can do from the command line: writing docs, running builds, searching files, researching topics, and more.

This guide covers the core architecture, built-in capabilities, and tips for working effectively (section: Work effectively with Claude Code). For step-by-step walkthroughs, see [Common workflows](/docs/en/common-workflows). For extensibility features like skills, MCP, and hooks, see [Extend Claude Code](/docs/en/features-overview).

## The agentic loop

When you give Claude a task, it works through three phases: **gather context**, **take action**, and **verify results**. These phases blend together. Claude uses tools throughout, whether searching files to understand your code, editing to make changes, or running tests to check its work.

The loop adapts to what you ask. A question about your codebase might only need context gathering. A bug fix cycles through all three phases repeatedly. A refactor might involve extensive verification. Claude decides what each step requires based on what it learned from the previous step, chaining dozens of actions together and course-correcting along the way.

You're part of this loop too. You can interrupt at any point to steer Claude in a different direction, provide additional context, or ask it to try a different approach.

The agentic loop is powered by two components: models that reason and tools that act. Claude Code is the layer around the model that provides the tools and manages the context the model sees. This surrounding layer is what the term agentic harness refers to.

### Models

Claude Code uses [Claude models](https://platform.claude.com/docs/en/models/overview) to understand your code and reason about tasks. Claude can read code in any language, understand how components connect, and figure out what needs to change to accomplish your goal. For complex tasks, it breaks work into steps, executes them, and adjusts based on what it learns.

When this guide says "Claude chooses" or "Claude decides," it's referring to the Claude model. To change or configure models, see [Model configuration](/docs/en/model-config).

### Tools

Tools are what make Claude Code agentic. Without tools, Claude can only respond with text. With tools, Claude can act: read your code, edit files, run commands, search the web, and interact with external services. Each tool use returns information that feeds back into the loop, informing Claude's next decision.

The built-in tools generally fall into five categories, each representing a different kind of agency.

| Category | What Claude can do |
| - | - |
| **File operations** | Read files, edit code, create new files, rename and reorganize |
| **Search** | Find files by pattern, search content with regex, explore codebases |
| **Execution** | Run shell commands, start servers, run tests, use git |
| **Web** | Search the web, fetch documentation, look up error messages |
| **Code intelligence** | See type errors and warnings after edits, jump to definitions, find references (requires [code intelligence plugins](/docs/en/plugins/code-intelligence)) |

These are the primary capabilities. Claude also has tools for spawning subagents, asking you questions, and other orchestration tasks. See [Tools available to Claude](/docs/en/tools-reference) for the complete list.

Claude chooses which tools to use based on your prompt and what it learns along the way. When you say "fix the failing tests," Claude might:

1. Run the test suite to see what's failing
2. Read the error output
3. Search for the relevant source files
4. Read those files to understand the code
5. Edit the files to fix the issue
6. Run the tests again to verify

Each tool use gives Claude new information that informs the next step. This is the agentic loop in action.

**Extending the base capabilities:** The built-in tools are the foundation. You can extend what Claude knows with [skills](/docs/en/skills), connect to external services with [MCP](/docs/en/mcp), automate workflows with [hooks](/docs/en/hooks), and offload tasks to [subagents](/docs/en/sub-agents). These extensions form a layer on top of the core agentic loop. See [Extend Claude Code](/docs/en/features-overview) for guidance on choosing the right extension for your needs.

## What Claude can access

When you run `claude` in a directory, Claude Code gains access to:

* **Your project.** Files in your directory and subdirectories, plus files elsewhere, depending on your [permission mode](/docs/en/permission-modes).
* **Your terminal.** Any command you could run: build tools, git, package managers, system utilities, scripts. If you can do it from the command line, Claude can too.
* **Your git state.** Current branch, uncommitted changes, and recent commit history.
* **Your [CLAUDE.md](/docs/en/memory).** A markdown file where you store project-specific instructions, conventions, and context that Claude should know every session. If your repository has an AGENTS.md for other coding agents, Claude [can read that](/docs/en/memory) in place of a CLAUDE.md.
* **[Auto memory](/docs/en/memory).** Learnings Claude saves automatically as you work, like your preferences. The first 200 lines or 25KB of MEMORY.md, whichever comes first, load at session start while auto memory is on.
* **Extensions you configure.** [MCP servers](/docs/en/mcp) for external services, [skills](/docs/en/skills) for workflows, [subagents](/docs/en/sub-agents) for delegated work, and [Claude in Chrome](/docs/en/chrome) for browser interaction.

Because Claude sees your whole project, it can work across it. When you ask Claude to "fix the authentication bug," it searches for relevant files, reads multiple files to understand context, makes coordinated edits across them, runs tests to verify the fix, and commits the changes if you ask. This is different from inline code assistants that only see the current file.

## Environments and interfaces

An execution environment is the machine where Claude edits files and runs commands. An interface is where you send Claude prompts and see its work, such as the terminal or the desktop app.

### Execution environments

Claude Code can run in these environments, each with different tradeoffs for where your code executes.

| Environment | Where code runs | Use case |
| - | - | - |
| **Local** | Your machine | Default. Full access to your files, tools, and environment |
| **Cloud** | Anthropic-managed VMs, or [self-hosted environments](/docs/en/self-hosted-environments) your organization operates | Offload tasks, work on repos you don't have locally |
| **SSH** | A remote machine that you can log in to over SSH, such as a dev box or your own VM | Work on the code on that machine from the desktop app, in an [SSH session](/docs/en/desktop-ssh) |
| **Remote Control** | Your machine, controlled from a browser | Use the web UI while execution and your files stay local |

### Interfaces

You can access Claude Code through the terminal, the [desktop app](/docs/en/desktop), [IDE extensions](/docs/en/vs-code), [claude.ai/code](https://claude.ai/code), [Remote Control](/docs/en/remote-control), and [CI/CD pipelines](/docs/en/github-actions). See [Use Claude Code everywhere](/docs/en/overview) for the list.

## Work with sessions

Claude Code saves your conversation locally as you work. Each message, tool use, and result is written to a plaintext JSONL file under `~/.claude/projects/`, which enables rewinding (section: Undo changes with checkpoints), resuming, and forking (section: Resume or fork sessions) sessions. Claude Code also snapshots the files Claude edits. For paths, retention, and how to clear this data, see [application data in `~/.claude`](/docs/en/claude-directory).

**Sessions are independent.** Each new session starts with a fresh context window, without the conversation history from previous sessions. Claude can persist learnings across sessions using [auto memory](/docs/en/memory), and you can add your own persistent instructions in [CLAUDE.md](/docs/en/memory).

### Work across branches

Each Claude Code conversation is a session tied to your current directory. The `/resume` picker shows sessions from the current worktree by default, with keyboard shortcuts to widen the list to other worktrees or projects. See [Manage sessions](/docs/en/sessions) for the full list of picker shortcuts and how name resolution works.

Claude sees your current branch's files. When you switch branches, Claude sees the new branch's files, but your conversation history stays the same.

Since sessions are tied to directories, you can run parallel Claude sessions by using [git worktrees](/docs/en/worktrees), which create separate directories for individual branches.

### Resume or fork sessions

Resuming a session with `claude --continue` or `claude --resume` reopens it under the same session ID and appends new messages to the existing conversation. Forking with `--fork-session` or `/branch` copies the history into a new session ID, leaving the original unchanged.

For the resume flags, the `/resume` picker, naming, and what happens when the same session is open in two terminals, see [Manage sessions](/docs/en/sessions).

### The context window

Claude's context window holds your conversation history, file contents, command outputs, [CLAUDE.md](/docs/en/memory), [auto memory](/docs/en/memory), loaded skills, and system instructions. As you work, context fills up. Claude compacts automatically, but instructions from early in the conversation can get lost. Put persistent rules in CLAUDE.md, and run `/context` to see what's using space.

For an interactive walkthrough of what loads and when, see [Explore the context window](/docs/en/context-window).

#### Context Claude Code adds on its own

If Claude follows a rule you didn't write, such as adding a `Co-Authored-By` trailer to a commit, the rule may have come from a [system reminder](/docs/en/glossary). As you work, Claude Code adds its own context to the conversation alongside your messages:

* Your CLAUDE.md files
* The instructions of your [output style](/docs/en/output-styles)
* A note that a file Claude edited earlier has since changed on disk
* The commit and pull request attribution lines

To change or remove the attribution lines, set [`attribution`](/docs/en/settings-reference). To remove Claude Code's built-in commit and pull request instructions, set [`includeGitInstructions`](/docs/en/settings-reference) to `false`. For the other switches, see [Turn off the context your agent replaces](/docs/en/agent-sdk/modifying-system-prompts).

#### When context fills up

Claude Code manages context automatically as you approach the [auto-compact window](/docs/en/model-config). It compacts the conversation into a summary. The summary keeps your requests and key code snippets, but detailed instructions from early in the conversation may be lost. Put persistent rules in CLAUDE.md.

To control what's preserved during compaction, add a "Compact Instructions" section to CLAUDE.md or run `/compact` with a focus (like `/compact focus on the API changes`).

If a single file or tool output is so large that context refills immediately after each summary, Claude Code stops auto-compacting after a few attempts and shows an error instead of looping. See [Auto-compaction stops with a thrashing error](/docs/en/troubleshooting) for recovery steps.

Run `/context` to see what's using space. MCP tool definitions are deferred by default and loaded on demand via [tool search](/docs/en/mcp), so only tool names and server instructions consume context until Claude uses a specific tool.

#### Manage context with skills and subagents

Beyond compaction, you can use other features to control what loads into context.

[Skills](/docs/en/skills) load on demand. Claude sees skill descriptions at session start, but the full content only loads when a skill is used. For skills you invoke manually, set `disable-model-invocation: true` to keep descriptions out of context until you need them. For skills you didn't write, use [`skillOverrides`](/docs/en/skills) to do the same from settings.

[Subagents](/docs/en/sub-agents) work in their own context window. A subagent starts fresh unless it's a [fork](/docs/en/sub-agents), which starts with a copy of your conversation so far. Either way, the subagent's tool calls stay out of your context, and Claude gets back a summary when the subagent finishes.

See [context costs](/docs/en/features-overview) for what each feature costs, and [reduce token usage](/docs/en/costs) for tips on managing context.

## Stay safe with checkpoints and permissions

Claude has two safety mechanisms: checkpoints let you undo file changes, and permissions control what Claude can do without asking.

### Undo changes with checkpoints

Claude Code snapshots the files Claude edits so you can restore those files. See [checkpoint limitations](/docs/en/checkpointing). If something goes wrong, press `Esc` twice to rewind to a previous state, or ask Claude to undo.

Checkpoints are separate from git and remain available when you resume a conversation. They only cover file changes, and a restore [skips symlinked and hard-linked files](/docs/en/checkpointing). Actions that affect remote systems (databases, APIs, deployments) can't be checkpointed. You control those with your permission mode and permission rules.

### Control what Claude can do

Choose a [permission mode](/docs/en/permission-modes) to set what Claude can do without asking you:

* **Auto**: a classifier reviews most actions in the background and blocks the risky ones instead of asking you. With Claude Code v2.1.283 or later, it's the [built-in starting permission mode](/docs/en/permission-modes) for interactive terminal and VS Code sessions. On earlier versions, it's the built-in starting permission mode only on Pro, Max, Ultra, and Team plans.
* **Manual**: Claude asks before file edits and shell commands
* **Accept edits**: Claude edits files and runs common filesystem commands like `mkdir` without asking, and outside a cloud session still asks for other commands that aren't read-only
* **Plan**: Claude explores and proposes a plan before starting the work

You can also allow specific commands in `.claude/settings.json` so Claude doesn't ask each time. This is useful for trusted commands like `npm test` or `git status`. Settings can be scoped from organization-wide policies down to personal preferences. See [Permissions](/docs/en/permissions) for details.

***

## Work effectively with Claude Code

These tips help you get better results from Claude Code. For more on specific prompts, verification, and the rules worth enforcing rather than prompting for, see [Best practices](/docs/en/best-practices).

### Ask Claude Code for help

Claude Code can teach you how to use it. Ask questions like "how do I set up hooks?" or "what's the best way to structure my CLAUDE.md?" and Claude will explain.

Built-in commands also guide you through setup:

* `/init` generates a starter CLAUDE.md for your project
* `/doctor` runs a setup checkup that diagnoses installation and configuration issues and can fix them

### It's a conversation

Claude Code is conversational, so start with what you want, then refine:

```text theme={null}
Fix the login bug
```

\[Claude investigates, tries something]

```text theme={null}
That's not quite right. The issue is in the session handling.
```

\[Claude adjusts approach]

When the first attempt isn't right, you don't start over. You iterate.

#### Interrupt and steer

You can redirect Claude at any point without starting over. Do either of these:

* **Press `Esc`** to stop Claude immediately. The running tool call is canceled and Claude waits for your next instruction. If you have messages queued, Claude Code [sends them next](/docs/en/interactive-mode).
* **Type a correction and press `Enter`** without stopping Claude. The message shows as queued in the conversation. If Claude is running tool calls, it reads the message as soon as those calls finish, within the same turn, and adjusts before its next step. [Queue messages while Claude works](/docs/en/interactive-mode) covers when other queued entries are sent.

### Delegate, don't dictate

Think of delegating to a capable colleague. Give context and direction, then trust Claude to figure out the details:

```text theme={null}
The checkout flow is broken for users with expired cards.
The relevant code is in src/payments/. Can you investigate and fix it?
```

You don't need to specify which files to read or what commands to run. Claude figures that out.

## What's next

> [card] [Extend with features](/docs/en/features-overview)
>
> Add skills and MCP connections

> [card] [Common workflows](/docs/en/common-workflows)
>
> Step-by-step guides for typical tasks


Source: https://code.claude.com/docs/en/features-overview

# Extend Claude Code

> Understand when to use CLAUDE.md, Skills, subagents, hooks, MCP, and plugins.

Claude Code combines a model that reasons about your code with [built-in tools](/docs/en/how-claude-code-works) for file operations, search, execution, and web access. The built-in tools cover most coding tasks. This guide covers the extension layer: features you add to customize what Claude knows, connect it to external services, and automate workflows.

> [!NOTE]
>
> For how the core agentic loop works, see [How Claude Code works](/docs/en/how-claude-code-works).

**New to Claude Code?** Start with [CLAUDE.md](/docs/en/memory) for project conventions, then add other extensions as specific triggers come up (section: Build your setup over time).

## Overview

Extensions plug into different parts of the agentic loop:

* **[CLAUDE.md](/docs/en/memory)** adds persistent context Claude sees every session
* **[Output styles](/docs/en/output-styles)** set Claude's role, tone, and response format for every response in a session
* **[Skills](/docs/en/skills)** add reusable knowledge and invocable workflows
* **[Code intelligence](/docs/en/tools-reference)** connects Claude to a language server for symbol-level navigation and live type errors
* **[MCP](/docs/en/mcp)** connects Claude to external services and tools
* **[Subagents](/docs/en/sub-agents)** run their own loops in isolated context, returning summaries
* **[Dynamic workflows](/docs/en/workflows)** run many subagents from a script Claude writes, returning one result
* **[Cross-session messaging](/docs/en/cross-session-messaging)** lets Claude pass a message from one of your sessions to another
* **[Hooks](/docs/en/hooks-guide)** run your script, HTTP request, MCP tool call, prompt, or subagent when Claude Code reaches a lifecycle event
* **[Plugins](/docs/en/plugins/overview)** and **[marketplaces](/docs/en/plugins/overview)** package and distribute these features

[Skills](/docs/en/skills) are the most flexible extension. A skill is a markdown file containing knowledge, workflows, or instructions. You can invoke skills with a command like `/deploy`, or Claude can load them automatically when relevant. Skills can run in your current conversation or in an isolated context via subagents.

## Match features to your goal

Features range from always-on context that Claude sees every session, to on-demand capabilities you or Claude can invoke, to background automation that runs on specific events. The table below shows what's available and when each one makes sense.

| Feature | What it does | When to use it | Example |
| - | - | - | - |
| **CLAUDE.md** | Persistent context loaded every conversation | Project conventions, "always do X" rules | "Use pnpm, not npm. Run tests before committing." |
| **[Output style](/docs/en/output-styles)** | Instructions that set Claude's role, tone, and response format for a whole session | A voice, length, or format you want in every response, or Claude working as something other than a software engineer | The built-in Concise style for shorter responses; a custom style that answers every question with a diagram first |
| **Skill** | Instructions, knowledge, and workflows Claude can use | Reusable content, reference docs, repeatable tasks | `/deploy` runs your deployment checklist; API docs skill with endpoint patterns |
| **Subagent** | Isolated execution context that returns summarized results | Context isolation, parallel tasks, specialized workers | Research task that reads many files but returns only key findings |
| **[Dynamic workflow](/docs/en/workflows)** | Script Claude writes that runs many subagents in the background | Work that outgrows a handful of subagents, or findings you want cross-checked | Audit a whole codebase, with a second set of agents verifying each finding |
| **[Cross-session messaging](/docs/en/cross-session-messaging)** | Claude delivers a message from one of your sessions to another | Sessions you run yourself that need each other's findings mid-task | One session warns another that a change it made breaks what the other is building on |
| **[Code intelligence](/docs/en/tools-reference)** | Language-server navigation and diagnostics | Typed languages, large codebases where grep is slow or imprecise | Jump to a symbol's definition instead of reading the whole file |
| **MCP** | Connect to external services | External data or actions | Query your database, post to Slack, control a browser |
| **Hook** | Script, HTTP request, MCP tool call, prompt, or subagent triggered by events | Automation that must run on every matching event | Run ESLint after every file edit |
| **[Artifact](/docs/en/artifacts)** | Publish session output as a private, interactive web page | Output you want to see or share visually rather than as terminal text | An incident timeline that updates as Claude investigates |

**[Plugins](/docs/en/plugins/overview)** are the packaging layer. A plugin bundles skills, hooks, subagents, and MCP servers into a single installable unit. Plugin skills are namespaced (like `/my-plugin:review`) so multiple plugins can coexist. Use plugins when you want to reuse the same setup across multiple repositories or distribute to others via a **[marketplace](/docs/en/plugins/overview)**.

### Build your setup over time

Each feature has a recognizable trigger, and most teams add them in roughly this order:

| Trigger | Add |
| :- | :- |
| Claude gets a convention or command wrong twice | Add it to [CLAUDE.md](/docs/en/memory) |
| You keep asking Claude to be shorter, explain more, or answer in the same format | Set an [output style](/docs/en/output-styles) |
| You keep typing the same prompt to start a task | Save it as a user-invocable [skill](/docs/en/skills) |
| You paste the same playbook or multi-step procedure into chat for the third time | Capture it as a [skill](/docs/en/skills) |
| You keep copying data from a browser tab Claude can't see | Connect that system as an [MCP server](/docs/en/mcp) |
| Claude reads many files to find where a symbol is defined or used | Install a [code intelligence plugin](/docs/en/plugins/code-intelligence) for your language |
| A side task floods your conversation with output you won't reference again | Route it through a [subagent](/docs/en/sub-agents) |
| You want something to happen every time without asking | Write a [hook](/docs/en/hooks-guide) |
| A second repository needs the same setup | Package it as a [plugin](/docs/en/plugins/overview) |

The same triggers tell you when to update what you already have. A repeated mistake or a recurring review comment is a CLAUDE.md edit, not a one-off correction in chat. A workflow you keep tweaking by hand is a skill that needs another revision.

### Compare similar features

Some features can seem similar. For a deeper walkthrough of choosing between them, see [Steering Claude Code: when to use CLAUDE.md, skills, hooks, and subagents](https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more) on the blog. Here's how to tell them apart.

> [tab] Skill vs Subagent
>
> Skills and subagents solve different problems:
>
> * **Skills** are reusable content you can load into any context
> * **Subagents** are isolated workers that run separately from your main conversation
>
> | Aspect | Skill | Subagent |
> | - | - | - |
> | **What it is** | Reusable instructions, knowledge, or workflows | Isolated worker with its own context |
> | **Key benefit** | Share content across contexts | Context isolation. Work happens separately, only summary returns |
> | **[Context window](/docs/en/context-window) impact** | Adds to your main window | Uses a separate window with its own input and output tokens |
> | **Best for** | Reference material, invocable workflows | Tasks that read many files, parallel work, specialized workers |
>
> **Skills can be reference or action.** Reference skills provide knowledge Claude uses throughout your session (like your API style guide). Action skills tell Claude to do something specific (like `/deploy` that runs your deployment workflow).
>
> **Use a subagent** when you need context isolation or when your context window is getting full. The subagent might read dozens of files or run extensive searches, but your main conversation only receives a summary. Since subagent work doesn't consume your main context, this is also useful when you don't need the intermediate work to remain visible. Custom subagents can have their own instructions and can preload skills.
>
> **They can combine.** A subagent can preload specific skills (`skills:` field). A skill can run in isolated context using `context: fork`. See [Skills](/docs/en/skills) for details.

> [tab] CLAUDE.md vs Skill
>
> Both store instructions, but they load differently and serve different purposes.
>
> | Aspect | CLAUDE.md | Skill |
> | - | - | - |
> | **Loads** | Every session, automatically | On demand |
> | **Can trigger workflows** | No | Yes, with `/<name>` |
> | **Best for** | "Always do X" rules | Reference material, invocable workflows |
>
> **Put it in CLAUDE.md** if Claude should always know it: coding conventions, build commands, project structure, "never do X" rules.
>
> **Put it in a skill** if it's reference material Claude needs sometimes (API docs, style guides) or a workflow you trigger with `/<name>` (deploy, review, release).
>
> **Rule of thumb:** Keep CLAUDE.md under 200 lines. If it's growing, move reference content to skills or split into [`.claude/rules/`](/docs/en/memory) files.

> [tab] CLAUDE.md vs Output style
>
> Both give Claude standing instructions. CLAUDE.md carries what Claude should know, and an output style sets how Claude responds.
>
> | Aspect | CLAUDE.md | Output style |
> | - | - | - |
> | **Holds** | Facts and rules about your project | A role, tone, and response format |
> | **Switching** | Always loaded | One active at a time; [switch styles](/docs/en/output-styles) whenever you want |
> | **Best for** | Build commands, conventions, "never do X" rules | Shorter responses, explanations alongside code, a non-engineering role |
>
> **Put it in CLAUDE.md** if it's true of the project whatever style you're in: coding conventions, build commands, project structure.
>
> **Use an output style** if it's about the response itself and you might want it off again: length, format, how much Claude explains, or a different role such as a writing assistant. Claude Code includes [built-in styles](/docs/en/output-styles), and you can write your own.
>
> **They combine.** Claude follows both as instructions, so neither is enforced. For anything that has to happen every time, use a [hook](/docs/en/hooks-guide).

> [tab] CLAUDE.md vs Rules vs Skills
>
> All three store instructions, but they load differently:
>
> | Aspect | CLAUDE.md | `.claude/rules/` | Skill |
> | - | - | - | - |
> | **Loads** | Every session | Every session, or when matching files are opened | On demand, when invoked or relevant |
> | **Scope** | Whole project | Can be scoped to file paths | Task-specific |
> | **Best for** | Core conventions and build commands | Language-specific or directory-specific guidelines | Reference material, repeatable workflows |
>
> **Use CLAUDE.md** for instructions every session needs: build commands, test conventions, project architecture.
>
> **Use rules** to keep CLAUDE.md focused. Rules with [`paths` frontmatter](/docs/en/memory) only load when Claude works with matching files, saving context.
>
> **Use skills** for content Claude only needs sometimes, like API documentation or a deployment checklist you trigger with `/<name>`.

> [tab] Subagent vs Dynamic workflow
>
> Both do work outside your main conversation. With subagents, Claude decides turn by turn what runs next. In a workflow, the script decides:
>
> * **Subagents** are workers Claude spawns, each returning a summary to the conversation that spawned it
> * **[Dynamic workflows](/docs/en/workflows)** are scripts Claude writes that run many subagents in the background and return one result
>
> **Use a subagent** when you need a quick, focused worker: research a question, verify a claim, review a file. The subagent does the work and returns a summary, so your main conversation stays clean. Subagents that Claude [named](/docs/en/sub-agents) when it spawned them can also [message each other](/docs/en/sub-agents).
>
> **Use a dynamic workflow** when a job [outgrows a handful of subagents](/docs/en/workflows), or when you want the findings cross-checked before you see them, such as a codebase-wide audit, a large migration, or a plan drafted from several angles. To start one, [ask for a workflow in your prompt](/docs/en/workflows).
>
> **To pass a finding from one of your sessions to another**, ask the first session's Claude to send it. Claude delivers it with [cross-session messaging](/docs/en/cross-session-messaging). [Run agents in parallel](/docs/en/agents) compares the other ways to run more than one Claude at once, including sessions you hand off and check back on later.

> [tab] MCP vs Skill
>
> MCP connects Claude to external services. Skills extend what Claude knows, including how to use those services effectively.
>
> | Aspect | MCP | Skill |
> | - | - | - |
> | **What it is** | Protocol for connecting to external services | Knowledge, workflows, and reference material |
> | **Provides** | Tools and data access | Knowledge, workflows, reference material |
> | **Examples** | Slack integration, database queries, browser control | Code review checklist, deploy workflow, API style guide |
>
> These solve different problems and work well together:
>
> **MCP** gives Claude purpose-built tools for an external system, with the connection and authentication handled by the server.
>
> **Skills** give Claude knowledge about how to use those tools effectively, plus workflows you can trigger with `/<name>`. A skill might include your team's database schema and query patterns, or a `/post-to-slack` workflow with your team's message formatting rules.

> [tab] Hook vs Skill
>
> Claude Code runs a hook at a lifecycle event; it loads a skill into context for Claude to apply.
>
> | Aspect | Hook | Skill |
> | - | - | - |
> | **Runs** | A shell command, HTTP request, MCP tool call, LLM prompt, or subagent | Instructions Claude reads and follows |
> | **Triggered by** | [Lifecycle events](/docs/en/hooks) such as `PostToolUse` or `SessionStart` | You typing `/<name>`, or Claude matching the description to your task |
> | **Determinism** | Fires on its event without Claude deciding | Claude interprets the instructions; outcome can vary |
> | **Context cost** | Zero unless the hook returns output | Description loads each session; full content loads when used |
> | **Best for** | Linting after edits, blocking unsafe commands, logging, notifications | Workflows that need reasoning, reference material, multi-step tasks |
>
> **Use a hook** when the action must happen the same way every time and doesn't need Claude to think. For example: format on save, reject `rm -rf /`, post a Slack message when a session ends.
>
> **Use a skill** when Claude should decide how to apply the steps, or when the content is knowledge rather than a script. For example: a `/release` checklist, your API style guide, a debugging playbook.
>
> **Put guardrails in hooks.** An instruction like "never edit `.env`" in CLAUDE.md or a skill is a request, not a guarantee. A `PreToolUse` hook that blocks the edit is enforcement. If a rule must hold every time, make it a hook rather than a prompt instruction.
>
> **Pair a hook with a skill.** Use a `PostToolUse` hook to run your linter and [send the errors to Claude](/docs/en/hooks). To give Claude your own rules for fixing the errors, write a skill such as `/fix-lint`.

### Precedence among personal, project, and organization features

Personal features apply only to you, project features are shared with your team through the repository, and organization features come from your administrators. If you have the same feature in two places, such as a personal and a project `deploy` skill, what Claude Code uses depends on the feature:

* **CLAUDE.md files and hooks:** all of them apply. When [CLAUDE.md](/docs/en/memory) instructions conflict, Claude may follow either one, so keep them consistent. See [hook locations](/docs/en/hooks) for settings that disable some hooks.
* **Skills, subagents, and MCP servers with the same name:** only one applies. If your organization deploys one through [managed settings](/docs/en/managed-settings), Claude Code uses that one over any that you saved for yourself or in the project. Otherwise, it uses the one that ranks first:
  * [Skills](/docs/en/skills): your personal skill over the project's. A [plugin skill](/docs/en/plugins/components) is prefixed with the plugin's name, so you can use both it and your own.
  * [Subagents](/docs/en/sub-agents): the project's over your personal one.
  * [MCP servers](/docs/en/mcp): the server you added for yourself in this project, then the project's shared one, then the one you added for all your projects.

### Combine features

Each extension solves a different problem: CLAUDE.md handles always-on context, skills handle on-demand knowledge and workflows, MCP handles external connections, subagents handle isolation, and hooks handle automation. Real setups combine them based on your workflow.

For example, you might use CLAUDE.md for project conventions, a skill for your deployment workflow, MCP to connect to your database, and a hook to run linting after every edit. Each feature handles what it's best at.

| Pattern | How it works | Example |
| - | - | - |
| **Skill + MCP** | MCP provides the connection; a skill teaches Claude how to use it well | MCP connects to your database, a skill documents your schema and query patterns |
| **Skill + Subagent** | A skill spawns subagents for parallel work | `/audit` skill kicks off security, performance, and style subagents that work in isolated context |
| **CLAUDE.md + Skills** | CLAUDE.md holds always-on rules; skills hold reference material loaded on demand | CLAUDE.md says "follow our API conventions," a skill contains the full API style guide |
| **Hook + MCP** | A hook triggers external actions through MCP | Post-edit hook sends a Slack notification when Claude modifies critical files |

## Understand context costs

Every feature you add consumes some of Claude's context. Too much can fill up your context window, but it can also add noise that makes Claude less effective; skills may not trigger correctly, or Claude may lose track of your conventions. Understanding these trade-offs helps you build an effective setup. For an interactive view of how these features combine in a running session, see [Explore the context window](/docs/en/context-window).

### Context cost by feature

Each feature has a different loading strategy and context cost:

| Feature | When it loads | What loads | Context cost |
| - | - | - | - |
| **CLAUDE.md** | Session start | Content of each file that loads at session start | Every request |
| **Output styles** | Session start, and again when you switch styles | The active style's full instructions; nothing for the Default style | Every request |
| **Skills** | Session start + when used | Descriptions at start, full content when used | Low (descriptions every request)\* |
| **MCP servers** | Session start | Tool names; full schemas on demand | Low until a tool is used |
| **Code intelligence** | After file edits and on demand | Diagnostics after edits; symbol locations on lookup | Low; reduces file reads elsewhere |
| **Subagents** | When spawned | Fresh context with specified skills, or the parent conversation for a [fork](/docs/en/sub-agents) | Isolated from main session |
| **Hooks** | On trigger | Nothing (runs externally) | Zero, unless hook returns additional context |

\*Set [`disable-model-invocation: true`](/docs/en/skills) in a skill's frontmatter to keep its description out of Claude's context. For a skill you didn't write, set [`skillOverrides`](/docs/en/skills) in settings to do the same without editing its file.

### Understand how features load

Each feature loads at different points in your session. The tabs below explain when each one loads and what goes into context.

> [tab] CLAUDE.md
>
> **When:** Session start
>
> **What loads:** Content of each CLAUDE.md file that loads at session start (managed, user, and project levels).
>
> **Inheritance:** Claude reads CLAUDE.md files from your working directory and the directories above it. It discovers nested ones under your working directory as it works with files there. See [How CLAUDE.md files load](/docs/en/memory) for details. If a nested CLAUDE.md is over its [per-file size limit](/docs/en/memory), Claude receives only the start of the file.
>
> > [!TIP]
> >
> > Keep CLAUDE.md under 200 lines. Move reference material to skills, which load on demand. To get [trim proposals for a checked-in CLAUDE.md](/docs/en/memory), run `/doctor`.

> [tab] Skills
>
> Skills are extra capabilities in Claude's toolkit. They can be reference material (like an API style guide) or invocable workflows you trigger with `/<name>` (like `/deploy`). Claude Code includes [bundled skills](/docs/en/commands) like `/code-review`, `/batch`, and `/debug`. You can also create your own.
>
> **When:** Depends on the skill's configuration. By default, descriptions load at session start and full content loads when used. For user-only skills (`disable-model-invocation: true`), nothing loads until you invoke them.
>
> **What loads:** For model-invocable skills, Claude sees names and descriptions in every request. When you invoke a skill with `/<name>` or Claude loads it automatically, the full content loads into your conversation.
>
> **How Claude chooses skills:** Claude matches your task against skill descriptions to decide which are relevant. If descriptions are vague or overlap, Claude may load the wrong skill or miss one that would help. To tell Claude to use a specific skill, invoke it with `/<name>`.
>
> **Context cost:** Low until used. User-only skills have zero cost until invoked.
>
> **In subagents:** The full content of skills listed in a subagent's `skills` field [loads into its context at launch](/docs/en/sub-agents), rather than on demand. Subagents can still discover and invoke unlisted project, user, and plugin skills through the Skill tool.
>
> > [!TIP]
> >
> > Use `disable-model-invocation: true` for skills with side effects. This saves context and ensures they run only when you name them.

> [tab] MCP servers
>
> **When:** Session start.
>
> **What loads:** Tool names and server instructions from connected servers. Full JSON schemas stay deferred until Claude needs a specific tool.
>
> **Context cost:** [Tool search](/docs/en/mcp) is on by default, so idle MCP tools consume minimal context.
>
> > [!TIP]
> >
> > Run `/mcp` to see each server's connection status. Run `/context all` to see how many tokens each loaded MCP tool uses. Claude Code [reconnects to remote servers automatically](/docs/en/mcp) if they drop, and you can disconnect servers you're not actively using.

> [tab] Code intelligence
>
> **When:** After file edits, and on demand when Claude navigates code.
>
> **What loads:** Type errors and warnings after each file edit. Definition, reference, and type information when Claude looks up a symbol.
>
> **Context cost:** Low. Symbol lookups often replace broad file reads, so net context use can go down.
>
> > [!TIP]
> >
> > The LSP tool is inactive until you install a [code intelligence plugin](/docs/en/plugins/code-intelligence) for your language.

> [tab] Subagents
>
> **When:** On demand, when you or Claude spawns one for a task.
>
> **What loads:** Fresh, isolated context containing:
>
> * The agent's own system prompt
> * Full content of skills listed in the agent's `skills:` field
> * CLAUDE.md and git status. The built-in Explore and Plan agents [start with neither](/docs/en/sub-agents), and an agent whose definition sets [`omitClaudeMd`](/docs/en/sub-agents) starts without the user, project, and local CLAUDE.md files.
> * Whatever context the lead agent passes in the prompt
>
> For a [fork](/docs/en/sub-agents), Claude Code loads the parent's conversation so far, system prompt, and tools instead.
>
> **Context cost:** Isolated from main session.
>
> > [!TIP]
> >
> > Use subagents for work that doesn't need your full conversation context. Their isolation prevents bloating your main session.

> [tab] Hooks
>
> **When:** On trigger. Claude Code runs hooks at specific lifecycle events like tool execution, session boundaries, prompt submission, permission requests, and compaction. See [Hooks](/docs/en/hooks) for the full list.
>
> **What loads:** Nothing by default. Hooks execute outside the main conversation.
>
> **Context cost:** Zero, unless the hook returns output that gets added as messages to your conversation.
>
> > [!TIP]
> >
> > Hooks are ideal for side effects (linting, logging) that don't need to affect Claude's context.

## Learn more

Each feature has its own guide with setup instructions, examples, and configuration options.

> [card] [CLAUDE.md](/docs/en/memory)
>
> Store project context, conventions, and instructions

> [card] [Skills](/docs/en/skills)
>
> Give Claude domain expertise and reusable workflows

> [card] [Subagents](/docs/en/sub-agents)
>
> Offload work to isolated context

> [card] [Dynamic workflows](/docs/en/workflows)
>
> Run many subagents from one script

> [card] [Cross-session messaging](/docs/en/cross-session-messaging)
>
> Let Claude message your other sessions

> [card] [MCP](/docs/en/mcp)
>
> Connect Claude to external services

> [card] [Hooks](/docs/en/hooks-guide)
>
> Automate actions with hooks

> [card] [Plugins](/docs/en/plugins/overview)
>
> Bundle and share feature sets

> [card] [Marketplaces](/docs/en/plugins/create-marketplace)
>
> Host and distribute plugin collections


Source: https://code.claude.com/docs/en/claude-directory

# Explore the .claude directory

> Where Claude Code reads CLAUDE.md, settings.json, hooks, skills, commands, subagents, workflows, rules, and auto memory. Explore the .claude directory in your project and ~/.claude in your home directory.

`.claude` is a directory where you keep Claude Code configuration, such as instructions, settings, skills, and subagents.

## Explore the directory

This file tree shows your project's `.claude` directory, the `~/.claude` directory (section: Directory locations) in your home directory, and related files next to them, such as `CLAUDE.md`. Click files in the tree to see what each one does, when it loads, and an example.

**`CLAUDE.md`**

**When it loads**: Loaded into context at session start

Project-specific instructions that shape how Claude works in this repository. Put your conventions, common commands, and architectural context here.

**`.mcp.json`**

**When it loads**: In interactive sessions, MCP servers you've [approved](/docs/en/mcp) load when the session begins. Tool schemas are deferred by default and load on demand via [tool search](/docs/en/mcp)

Configures Model Context Protocol (MCP) servers that give Claude access to external tools: databases, APIs, browsers, and more. This file holds the project-scoped servers your whole team uses. Personal servers you want to keep to yourself go in `~/.claude.json`.

**`.worktreeinclude`**

**When it loads**: Read when Claude creates a [git worktree](/docs/en/worktrees) via `--worktree`, the `EnterWorktree` tool, or subagent `isolation: worktree`

Lists gitignored files to copy from your main repository into each new worktree. Worktrees are fresh checkouts, so untracked files like `.env` are missing by default. Patterns here use `.gitignore` syntax. Only files that match a pattern and are also gitignored get copied.

**`.claude/`**

Project settings, rules, skills, subagents, and other configuration. If you use git, commit most of these files to share them, and keep personal ones such as `settings.local.json` out of your commits.

**`.claude/settings.json`**

**When it loads**: Read at session start. Most edits [apply to the running session](/docs/en/settings)

Settings that Claude Code applies directly. Permissions control which commands and tools Claude can use; hooks run your scripts at specific points in a session. Unlike CLAUDE.md, which Claude reads as guidance, these are enforced whether Claude follows them or not.

This file ranks above `~/.claude/settings.json` and below `.claude/settings.local.json`, the `--settings` flag, and managed settings in [settings precedence](/docs/en/settings). For most single-value keys, such as `model`, Claude Code uses the highest-ranked value. Most lists, such as `permissions.allow`, [merge across files](/docs/en/settings).

**`.claude/settings.local.json`**

**When it loads**: Read at session start. Most edits [apply to the running session](/docs/en/settings)

Your personal settings for this project. Same JSON format as `settings.json`, gitignored when Claude Code saves a setting to it.

This file ranks above `.claude/settings.json` and below the `--settings` flag and managed settings in [settings precedence](/docs/en/settings). For most single-value keys, such as `model`, Claude Code uses the highest-ranked value. Most lists, such as `permissions.allow`, [merge across files](/docs/en/settings).

**`.claude/rules/`**

**When it loads**: Rules without `paths:` frontmatter load at session start. Rules with `paths:` load [on demand](/docs/en/memory) for matching files

Project instructions split into topic files. Like CLAUDE.md, rules are guidance that Claude Code doesn't enforce. For enforced behavior use [hooks](/docs/en/hooks) or [permissions](/docs/en/permissions).

**`.claude/skills/`**

**When it loads**: Invoked with `/skill-name` or when Claude matches the task to a skill

Each skill is a folder with a `SKILL.md` file plus any supporting files it needs. By default, both you and Claude can invoke a skill. Use [frontmatter](/docs/en/skills) to control that: `disable-model-invocation: true` so Claude can't invoke a skill like `/deploy` on its own, or `user-invocable: false` so only Claude can invoke the skill.

**`.claude/commands/`**

**When it loads**: Invoked with `/command-name` or when Claude matches the task to a command

Holds single-file commands: a prompt saved as `.claude/commands/deploy.md` runs as `/deploy`. For a new command, use a skill, which can bundle reference docs, templates, or scripts alongside the prompt.

**`.claude/output-styles/`**

**When it loads**: Read at startup in the terminal, so restart Claude Code after you add or edit a style

Each Markdown file defines an [output style](/docs/en/output-styles), a set of instructions that adjusts how Claude works. To share a style, such as a review mode, with everyone on the project, commit it here. See `~/.claude/output-styles/` for how to select one.

**`.claude/agents/`**

**When it loads**: Each subagent runs in its own context window when you or Claude invoke it

Each Markdown file with `name` and `description` frontmatter defines a subagent with its own system prompt, tool access, and optionally its own model. Useful for parallel work or isolated tasks.

**`.claude/workflows/`**

**When it loads**: Loaded at startup when [workflows are on](/docs/en/workflows). Each saved workflow runs as a `/<name>` command

Each `.js` file is a [dynamic workflow](/docs/en/workflows): a script the runtime executes to spawn and coordinate many subagents. To add one, have Claude write a workflow, then run `/workflows` in the session and save it here.

**`.claude/agent-memory/`**

**When it loads**: First 200 lines of a subagent's `MEMORY.md`, capped at 25KB, loaded into its system prompt when the subagent runs

Subagents with [`memory: project`](/docs/en/sub-agents) in their frontmatter get a dedicated memory directory here while [auto memory](/docs/en/memory) is on. Each subagent reads and writes its own `MEMORY.md`, separate from your main session's auto memory in `~/.claude/projects/`.

**`.claude/agent-memory/<agent-name>/MEMORY.md`**

**When it loads**: First 200 lines, capped at 25KB, loaded into the subagent's system prompt when the subagent runs

An index of the notes the subagent has saved. The subagent creates and updates this file itself, in the same format as your main [auto memory](/docs/en/memory) index.

**`~/.claude.json`**

**When it loads**: Read at session start for your preferences and MCP servers. Claude Code writes back to it when you change a [global config option](/docs/en/settings-reference) in `/config` or trust a project folder

Holds account details, per-project trust decisions, your personal MCP servers, and UI toggles.

**`~/.claude/`**

The global counterpart to your project `.claude/` directory. Configuration files in this directory apply to you in every project on this machine.

**`~/.claude/CLAUDE.md`**

**When it loads**: Loaded at session start in every project on this machine

Your global instruction file. Loaded alongside the project CLAUDE.md. If the two conflict, Claude may follow either one. Keep this file to preferences that apply everywhere: response style, commit format, personal conventions.

**`~/.claude/settings.json`**

**When it loads**: Read at session start. Most edits [apply to the running session](/docs/en/settings)

Same format as project `settings.json`: permissions, hooks, model, and environment variables. Put settings here that you want in every project, like allow rules, a preferred model, or a notification hook.

This file ranks below the project's settings files, the `--settings` flag, and managed settings in [settings precedence](/docs/en/settings). For most single-value keys, such as `model`, Claude Code uses the highest-ranked value. Most lists, such as `permissions.allow`, [merge across files](/docs/en/settings).

**`~/.claude/keybindings.json`**

**When it loads**: Read at session start and hot-reloaded when you edit the file

Rebind keyboard shortcuts in the interactive CLI. Run `/keybindings` in a session to create or open this file. Check the [reserved shortcuts](/docs/en/keybindings) before you pick a key.

**`~/.claude/themes/`**

**When it loads**: Read at session start and [hot-reloaded](/docs/en/terminal-config) when files change. Listed in `/theme`

Each `.json` file defines a custom color theme: a built-in `base` preset plus an `overrides` map of color tokens. Run `/theme` in a session to create one, or write the JSON yourself. Selecting a custom theme stores `custom:<slug>` as your theme preference.

**`~/.claude/projects/`**

**When it loads**: The current project's `memory/MEMORY.md` loads at session start while auto memory is on. The topic files it lists are read on demand

Holds [auto memory](/docs/en/memory), the notes Claude saves across sessions: your role and preferences, corrections you give it, project decisions, and where to find information outside the project. Each project gets its own memory directory keyed by the repository path.

**`~/.claude/projects/<project>/memory/MEMORY.md`**

**When it loads**: First 200 lines, capped at 25KB, loaded at session start while [auto memory](/docs/en/memory) is on

An index pointing to topic files for detail. Claude creates and updates this file as it works. You can edit or delete it.

**`~/.claude/projects/<project>/memory/user_role.md`**

**When it loads**: Claude reads this when a related task comes up

An example of a topic file. Claude saves each memory in its own topic file, picks the filename, and lists it in `MEMORY.md`.

**`~/.claude/rules/`**

**When it loads**: Rules without `paths:` frontmatter load at session start. Rules with `paths:` load [on demand](/docs/en/memory) for matching files

Same format as project `.claude/rules/`, applied to every project on this machine. Use this for conventions you want across all your work, like personal code style or commit message format.

**`~/.claude/skills/`**

**When it loads**: Invoked with `/skill-name` or when Claude matches the task to a skill

Skills you built for yourself, available in all your projects on this machine. Same format as project `.claude/skills/`.

**`~/.claude/commands/`**

**When it loads**: Invoked with `/command-name` or when Claude matches the task to a command

Same format as project `.claude/commands/`, available in all your projects on this machine.

**`~/.claude/output-styles/`**

**When it loads**: Read at startup in the terminal, so restart Claude Code after you add or edit a style

Each Markdown file defines an [output style](/docs/en/output-styles), a set of instructions that adjusts how Claude works. Use a style to adapt Claude Code for uses beyond coding, or to add teaching or review modes.

Select a built-in or custom style with `/output-style` or `/config` in a session, or with the `outputStyle` key in settings. Styles here are available in every project on this machine. If a project style has the same name, Claude Code uses the project's style.

**`~/.claude/agents/`**

**When it loads**: Each subagent runs in its own context window when you or Claude invoke it

Subagents defined here are available across all your projects on this machine. Same format as project `.claude/agents/`.

**`~/.claude/workflows/`**

**When it loads**: Loaded at startup when [workflows are on](/docs/en/workflows). Each saved workflow runs as a `/<name>` command

Workflow scripts saved here are available across all your projects on this machine. A project workflow with the same name in `.claude/workflows/` takes precedence.

**`~/.claude/agent-memory/`**

**When it loads**: First 200 lines of a subagent's `MEMORY.md`, capped at 25KB, loaded into its system prompt when the subagent runs

Subagents with `memory: user` in their frontmatter store knowledge here while [auto memory](/docs/en/memory) is on. That knowledge persists across all projects. For project-scoped subagent memory, see `.claude/agent-memory/`.

## What's not shown

The explorer covers files you author and edit. A few related files live elsewhere:

| File | Location | Purpose |
| - | - | - |
| `managed-settings.json` | System-level, varies by OS | Enterprise-enforced settings that your own settings files and `--settings` values can't override, apart from [narrow exceptions](/docs/en/settings). See [where to save the file](/docs/en/managed-settings) and [which managed source Claude Code uses](/docs/en/managed-settings). |
| `CLAUDE.local.md` | Project root | Your private preferences for this project, loaded alongside CLAUDE.md. Create it manually and add it to `.gitignore`. |
| `AGENTS.md` | Project root, `.claude/`, or any directory | Project instructions you write for AI coding agents. Claude Code can [load it](/docs/en/memory) in place of a `CLAUDE.md`. |
| Installed plugins | `~/.claude/plugins` | Cloned marketplaces, installed plugin versions, the `installed_plugins.json` install record, and per-plugin data, managed by `claude plugin` commands. Plugins [synced from your claude.ai account](/docs/en/plugins/loading) download into `~/.claude/plugins/synced/`. For a plugin installed from a marketplace [`command` source](/docs/en/plugins/marketplace-reference) in link mode, Claude Code stores links here instead of a copy, and the plugin's files stay in the directory the command prints. A `command` source requires Claude Code v2.1.229 or later. A plugin listed by relative path in a marketplace you added from a local path also [loads in place](/docs/en/plugins/loading) from its source directory rather than from a cache copy. See [plugin caching](/docs/en/plugins/loading) for how orphaned versions are cleaned up. |

`~/.claude` also holds data Claude Code writes as you work: transcripts, prompt history, file snapshots, caches, and logs. See application data below.

## Directory locations

A `.claude` directory applies to one project or to all your projects, depending on where you put it:

* **In a project**: `.claude/` applies to [that project](/docs/en/settings). If you use git, commit most of its files (section: File reference) to share them.
* **In your home directory**: `~/.claude` applies to all your projects on this machine. On Windows, the path is `%USERPROFILE%\.claude`.

To have Claude Code use a different directory for your personal settings, session history, plugins, and `.claude.json` file, set the [`CLAUDE_CONFIG_DIR`](/docs/en/env-vars) environment variable.

## Choose the right file

Different kinds of customization live in different files.

The following table shows where common changes belong:

| You want to | Edit | Scope | Reference |
| :- | :- | :- | :- |
| Give Claude project context and conventions | `CLAUDE.md` | project or global | [Memory](/docs/en/memory) |
| Allow or block specific tool calls | `settings.json` `permissions` or `hooks` | project or global | [Permissions](/docs/en/permissions), [Hooks](/docs/en/hooks) |
| Run a script before or after tool calls | `settings.json` `hooks` | project or global | [Hooks](/docs/en/hooks) |
| Set environment variables for the session | `settings.json` `env` | project or global | [Settings](/docs/en/settings-reference) |
| Keep personal overrides out of git | `settings.local.json` | project only | [Settings scopes](/docs/en/settings) |
| Add a prompt or capability you invoke with `/name` | `skills/<name>/SKILL.md` | project or global | [Skills](/docs/en/skills) |
| Define a specialized subagent with its own tools | `agents/*.md` | project or global | [Subagents](/docs/en/sub-agents) |
| Orchestrate many subagents from a script | `workflows/*.js` | project or global | [Dynamic workflows](/docs/en/workflows) |
| Connect external tools over MCP | `.mcp.json` | project only | [MCP](/docs/en/mcp) |
| Change how Claude formats responses | `output-styles/*.md` | project or global | [Output styles](/docs/en/output-styles) |

## File reference

This table lists every file the explorer covers. Project-scope files live in your repo under `.claude/` (or at the root for `CLAUDE.md`, `.mcp.json`, and `.worktreeinclude`). Global-scope files live in `~/.claude/` and apply across all projects.

> [!NOTE]
>
> Several things can override what you put in these files:
>
> * [Managed settings](/docs/en/server-managed-settings) deployed by your organization take precedence over every settings file and `--settings` value, apart from the [exceptions under Settings precedence](/docs/en/settings)
> * CLI flags like `--permission-mode` or `--settings` override `settings.json` for that session
> * Some environment variables take precedence over their equivalent setting, but this varies: check the [environment variables reference](/docs/en/env-vars) for each one
>
> See [settings precedence](/docs/en/settings) for the full order.

Click a filename to open that node in the explorer above.

| File | Scope | Commit | What it does | Reference |
| - | - | - | - | - |
| `CLAUDE.md` | Project and global | ✓ | Instructions loaded every session | [Memory](/docs/en/memory) |
| `rules/*.md` | Project and global | ✓ | Topic-scoped instructions, optionally path-gated | [Rules](/docs/en/memory) |
| `settings.json` | Project and global | ✓ | Permissions, hooks, env vars, model defaults | [Settings](/docs/en/settings) |
| `settings.local.json` | Project only | | Your personal overrides, gitignored when Claude Code saves a setting to it | [Settings scopes](/docs/en/settings) |
| `.mcp.json` | Project only | ✓ | Team-shared MCP servers | [MCP scopes](/docs/en/mcp) |
| `.worktreeinclude` | Project only | ✓ | Gitignored files to copy into new worktrees | [Worktrees](/docs/en/worktrees) |
| `skills/<name>/SKILL.md` | Project and global | ✓ | Reusable prompts invoked with `/name` or auto-invoked | [Skills](/docs/en/skills) |
| `commands/*.md` | Project and global | ✓ | Single-file prompts; same mechanism as skills | [Skills](/docs/en/skills) |
| `output-styles/*.md` | Project and global | ✓ | Custom instruction sets that adjust how Claude works | [Output styles](/docs/en/output-styles) |
| `agents/*.md` | Project and global | ✓ | Subagent definitions with their own prompt and tools | [Subagents](/docs/en/sub-agents) |
| `workflows/*.js` | Project and global | ✓ | Dynamic workflow scripts written by Claude and saved from `/workflows`; each saved workflow runs as a `/<name>` command | [Dynamic workflows](/docs/en/workflows) |
| `agent-memory/<name>/` | Project and global | ✓ | Persistent memory for subagents | [Persistent memory](/docs/en/sub-agents) |
| `~/.claude.json` | Global only | | App state, account details, UI toggles, personal MCP servers. If it's missing, Claude Code creates it when you start a session or run a subcommand such as `claude auth status`, but not for `--version` or `--help`. | [Global config](/docs/en/settings-reference) |
| `projects/<project>/memory/` | Global only | | Auto memory: Claude's notes to itself across sessions | [Auto memory](/docs/en/memory) |
| `keybindings.json` | Global only | | Custom keyboard shortcuts | [Keybindings](/docs/en/keybindings) |
| `themes/*.json` | Global only | | Custom color themes | [Custom themes](/docs/en/terminal-config) |

## Frontmatter fields by file

Skills, command files, subagents, output styles, and rules read their configuration from YAML [frontmatter](/docs/en/glossary) at the top of the file, and each accepts its own set of fields. This table lists the field names for each file and links to the reference that describes them.

| File | Frontmatter fields | Reference |
| - | - | - |
| `skills/<name>/SKILL.md` | `name`, `description`, `when_to_use`, `argument-hint`, `arguments`, `disable-model-invocation`, `user-invocable`, `allowed-tools`, `disallowed-tools`, `model`, `effort`, `context`, `agent`, `background`, `hooks`, `paths`, `shell`, `metadata`, `license`, `compatibility` | [Skill frontmatter](/docs/en/skills) |
| `commands/*.md` | The skill fields except `name` and `paths` | [Skill frontmatter](/docs/en/skills) |
| `agents/*.md` | `name`, `description`, `tools`, `disallowedTools`, `model`, `permissionMode`, `maxTurns`, `autoCompactWindow`, `skills`, `mcpServers`, `hooks`, `memory`, `background`, `effort`, `isolation`, `color`, `initialPrompt`, `omitClaudeMd`, `experimental` | [Subagent frontmatter](/docs/en/sub-agents) |
| `output-styles/*.md` | `name`, `description`, `keep-coding-instructions`, `force-for-plugin` | [Output style frontmatter](/docs/en/output-styles) |
| `rules/*.md` | `paths` | [Rule frontmatter](/docs/en/memory) |

Agents shipped in a [plugin](/docs/en/plugins/components) honor a subset of the subagent fields.

## Troubleshoot configuration

If a setting, hook, or file isn't taking effect, see [Debug your configuration](/docs/en/debug-your-config) for the inspection commands and a symptom-first lookup table.

## Application data

Beyond the config you author, `~/.claude` holds data Claude Code writes during sessions. These files are plaintext. Anything that passes through a tool is written to a transcript on disk: file contents, command output, pasted text.

The transcript can also hold what Claude Code sends the model with your messages:

* The system prompt
* Tool definitions
* Request parameters
* The instruction files it loaded, such as CLAUDE.md

### Cleaned up automatically

Claude Code deletes the files in the paths below once they're older than [`cleanupPeriodDays`](/docs/en/settings-reference), as long as it can safely determine the retention period. The default is 30 days and the minimum is 1; setting `0` fails with a validation error. The same age cutoff applies to automatic removal of [orphaned worktrees](/docs/en/worktrees).

| Path under `~/.claude/` | Contents |
| - | - |
| `projects/<project>/<session>.jsonl` | Conversation transcript: messages, tool calls, and tool results, plus the system prompt, tool definitions, and parameters of the requests Claude Code sent the model |
| `projects/<project>/<session>.orphaned-<timestamp>-<suffix>.jsonl`, `projects/<project>/<session>.jsonl.superseded-<timestamp>` | A previous transcript for the session that Claude Code set aside instead of overwriting or deleting it. It doesn't appear in the session picker |
| `projects/<project>/<session>/subagents/` | [Subagent](/docs/en/sub-agents) transcripts in the same format as the session transcript, removed with the parent session transcript when it ages out |
| `projects/<project>/<session>/tool-results/` | Large tool outputs spilled to separate files, your messages that were too long to send in full, and full-size copies of [images that MCP tools return](/docs/en/mcp) |
| `projects/<project>/<session>/mcp-tasks/` | What a resumed session needs to follow its running [MCP tasks](/docs/en/mcp) again, and the results of finished tasks that Claude hasn't read yet |
| `projects/<project>.<hash>/connector-downloads/` | Files Claude [saved from a connector](https://support.claude.com/en/articles/18534325-send-files-to-connected-apps-and-save-files-from-them#h_4c5bd074f6) |
| `file-history/<session>/` | Pre-edit snapshots of files Claude changed, used for [checkpoint restore](/docs/en/checkpointing). Holds snapshots for the 100 most recent checkpoints; snapshot files that no retained checkpoint references are deleted, except each file's first snapshot |
| `plans/` | Plan files written during [plan mode](/docs/en/permission-modes) |
| `debug/` | Per-session debug logs, written while debug logging is on, such as when you start with [`--debug`](/docs/en/cli-reference) or run `/debug` |
| `child-logs/` | Per-session logs from [`claude remote-control`](/docs/en/remote-control). This directory stays in `~/.claude` if you set the [`CLAUDE_CONFIG_DIR`](/docs/en/env-vars) variable. |
| `paste-cache/` | Contents of large pastes |
| `image-cache/<session>/` | Attached images saved by Claude Code v2.1.274 and earlier. Later versions save pasted and attached images in a per-session `images/` directory under the temp directory that [`CLAUDE_CODE_TMPDIR`](/docs/en/env-vars) controls. The sweep removes other sessions' leftover directories in `image-cache/` without waiting for the `cleanupPeriodDays` cutoff. |
| `uploads/<session>/` | Files you attach from the web or mobile app, and photos you attach from the mobile app, when messaging a [Remote Control](/docs/en/remote-control) session. An attachment to a [cloud session](/docs/en/claude-code-on-the-web) is saved in that session's own cloud environment instead, not on your machine. |
| `dev-mods/<session>/` | [Mods that Claude wrote](/docs/en/plugins/mods/create) during the session |
| `session-env/` | Per-session environment metadata |
| `tasks/` | Task lists written by the task tools, one directory per list |
| `shell-snapshots/` | Aliases, functions, and shell options applied by the [Bash tool](/docs/en/tools-reference) to each command. Removed on clean exit. The sweep clears any left after a crash. |
| `backups/` | Earlier versions of `~/.claude.json`, copied when Claude Code rewrites the file. Claude Code keeps the five newest copies, plus a copy of any version it couldn't parse. Past the age cutoff, the last copy that holds your configuration is deleted too. If the current file parses, holds your configuration, and is under 8 MiB, you're left with a new copy of it. |
| `feedback-bundles/` | Redacted transcript archives written by `/feedback` on third-party providers or when no Anthropic credentials are configured, for sending to your Anthropic account team |
| `feedback/drafts/` | Unsent drafts from [Claude-drafted feedback](/docs/en/tools-reference), which was removed. Swept after `cleanupPeriodDays` or 30 days, whichever is shorter. |
| `usage-data/` | `report.html` and timestamped report copies written by [`/insights`](/docs/en/costs), plus cached per-session analysis data used to build them |
| `skills/.trash/`, `plugins/.trash/` | [Skills](/docs/en/skills) and [plugins](/docs/en/plugins/loading) that the claude.ai sync removed, such as after you turn one off on claude.ai or stop syncing. Recover them here. Claude Code can delete a folder before the age cutoff when it's over 7 days old and has three newer copies, or when `.trash/` holds over 1,024 folders |
| `plugins/installed_plugins.set-aside.<date>.<hash>.json`, `plugins/installed_plugins.unreadable.<date>.<hash>.kept` | Dated copies Claude Code makes before rewriting [`installed_plugins.json`](/docs/en/plugins/loading): install records it dropped, and the contents of a file it couldn't read. |
| `plugins/data/.set-aside/` | Data directories of plugins from a marketplace that your organization replaced with one of the same name. Their age counts from the day Claude Code moved them, and a shorter `cleanupPeriodDays` in project settings doesn't apply. To keep one, move it somewhere else before the sweep deletes it. |
| `plugins/mcpb/` | The files Claude Code extracted from the [MCP bundles](/docs/en/plugins/components) that plugins declare. A bundle's age counts from the last session that used it. |
| `todos/`, `statsig/`, `logs/` | Legacy directories that Claude Code no longer writes to. |

Session files in `sessions/`, auto memory, and Claude Desktop and Cowork transcripts each follow their own retention rule:

* **`sessions/`**: contains small files for each running session, including one used to detect concurrent sessions and crashes. Claude Code removes each file when its session exits and can clear crash leftovers when a later session starts.

  Claude Code can't tell from these files whether a session on another machine or in another container is running. If you share `~/.claude` between several machines or containers, a running session can be missing from [`claude agents --json`](/docs/en/agent-view).
* **`seed-admin/`**: scratch git directories Claude Code makes while packaging your repository for an [ultrareview](/docs/en/ultrareview) or a [cloud session upload](/docs/en/claude-code-on-the-web). When an upload ends, or in a later session if it was interrupted, Claude Code removes that upload's directory and leaves `seed-admin/` in place.
* **Auto memory**: the sweep doesn't delete the memory files in a project's [auto memory](/docs/en/memory) directory, `projects/<project>/memory/`. Claude Code removes that directory only if it has been empty for the whole retention period. Before v2.1.228, the sweep treated folders inside the memory directory as session data and could delete old files beneath it.
* **Claude Desktop and Cowork transcripts**: see Code tab transcript retention and Cowork transcript retention.

Claude Code skips the age-based sweep in these cases:

* **Bare mode**: when you run `claude -p` with [`--bare`](/docs/en/headless), Claude Code doesn't run the sweep in that session.
* **Paused sweep**: if Claude Code can't safely determine the retention period, it pauses the sweep; the [`retention_sweep` event](/docs/en/monitoring-usage) reports why. When the cause is a settings file that can't be read or parsed, or settings errors with `cleanupPeriodDays` or `desktopSessionCleanupPeriodDays` set, `/status` shows a warning until you fix the cause.

When [managed settings](/docs/en/managed-settings) provide `cleanupPeriodDays`, Claude Code runs the sweep at the managed value even when a lower-priority settings file has errors.

To check that the machines in your organization run the sweep with the retention period you set, see [Check the retention sweep](/docs/en/monitoring-usage).

#### Code tab transcript retention

By default, Claude Code keeps transcripts of sessions you started or last continued in Claude Desktop's [Code tab](/docs/en/desktop) at any age. To set a limit, see the [`desktopSessionCleanupPeriodDays`](/docs/en/settings-reference) setting and its version requirement.

Claude Code ignores any limit and deletes these transcripts after `cleanupPeriodDays` when your organization's configuration requires it, for example:

* `cleanupPeriodDays` from [managed settings](/docs/en/managed-settings) is in effect
* The [HIPAA configuration applies to your sessions](/docs/en/hipaa-setup)

#### Cowork transcript retention

Claude Code doesn't delete the transcripts of a closed local Cowork session, however old they are. Claude Desktop can delete them, for example under the [HIPAA configuration](https://claude.com/docs/cowork/hipaa-setup#when-claude-desktop-deletes-cowork-tasks). While a session is open, Claude Code can delete transcripts that the session no longer uses, such as when `cleanupPeriodDays` from [managed settings](/docs/en/managed-settings) is in effect in the session.

### Session scratchpad directory

The scratchpad is a per-session directory that Claude Code gives Claude for temporary files: intermediate results, helper scripts, and drafts that don't belong in your project. When Claude says it saved something "to the scratchpad", the file is there. Claude uses it instead of `/tmp`, and can create, edit, and read files in it without a permission prompt.

To get the scratchpad's exact path, ask Claude. Claude Code creates the scratchpad inside its temp directory. These are the temp directory's paths on each platform:

* **macOS**: `/private/tmp/claude-<uid>/`
* **Linux**: `/tmp/claude-<uid>/`, or `$TMPDIR/claude-<uid>/` when `$TMPDIR` is set
* **Windows**: `%TEMP%\claude\`

To move the temp directory, set the [`CLAUDE_CODE_TMPDIR`](/docs/en/env-vars) environment variable. Hooks receive the current session's scratchpad path in the [`scratchpad_dir`](/docs/en/hooks) field.

Scratchpad files last as long as the session's transcript: the retention sweep (section: Cleaned up automatically) deletes the scratchpad when it deletes the transcript, and `claude purge` (section: Clear local data) doesn't touch the temp directory. Because the scratchpad sits under the system temp location, your operating system can also clear it, such as on restart. To keep something Claude wrote there, ask Claude to move it into your project.

A session has a scratchpad only when all of these hold:

* You're signed in with a claude.ai account rather than an API key
* The session uses the Anthropic API, not Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry
* [`enableArtifact`](/docs/en/settings-reference) isn't set to `false`

### Kept until you delete them

Apart from the rows that say otherwise, the retention cleanup sweep doesn't remove the paths below, and Claude Code keeps them until you delete them.

| Path under `~/.claude/` | Contents |
| - | - |
| `history.jsonl` | Prompts you've typed, with timestamp and project path. Used for up-arrow recall, `Ctrl+R` history search, and `!` shell-command completion. Each sweep removes the entries older than `cleanupPeriodDays` when the [HIPAA configuration applies to your sessions](/docs/en/hipaa-setup). |
| `stats-cache.json` | Aggregated token and cost counts shown by `/usage` |
| `remote-settings.json` | Cached copy of [server-managed settings](/docs/en/server-managed-settings) for your organization, or `{}` when your organization has configured none. Only present when the session [fetches them](/docs/en/server-managed-settings). Claude Code checks for updates at startup and hourly during a session. Claude Code deletes it when you log out. |
| `remote-settings-consent.json` | Per-organization or per-gateway hash of the server-managed settings that need approval, such as hooks, that you [approved](/docs/en/server-managed-settings) or Claude Code [applied without asking](/docs/en/server-managed-settings) |
| `cache/changelog.md` | Cached copy of the Claude Code changelog, shown by `/release-notes`. Refreshed in the background. |
| `policy-limits.json` | Cached feature policy settings for your organization. Only present for some account types. Refreshed automatically. A `policy-limits.json.stamp.json` sidecar records which account or API key the cache belongs to. Claude Code deletes both files when you log out. |

#### State files to keep

Depending on which features you use, `~/.claude/` also holds files that the tables under Application data don't list. Of those, caches and lock files are safe to delete. Keep these state files:

* `.credentials.json`: your [login credentials](/docs/en/authentication)
* `agent-memory/`: [subagent memory](/docs/en/sub-agents)
* `jobs/` and `daemon/`: [background session](/docs/en/agent-view) state

### Plaintext storage

Transcripts and history are not encrypted at rest. OS file permissions are the only protection. If a tool reads a `.env` file or a command prints a credential, that value is written to `projects/<project>/<session>.jsonl`. You can reduce exposure in the following ways:

* Lower `cleanupPeriodDays` to shorten how long Claude Code keeps transcripts
* To give transcripts from Claude Desktop's Code tab an age limit too, see the [`desktopSessionCleanupPeriodDays`](/docs/en/settings-reference) setting and its version requirement
* Skip writing transcripts with one of these options. With any of them, some session files are still saved to disk, such as debug logs (section: Cleaned up automatically) while debug logging is on.
  * **Interactive, `-p`, or Agent SDK session**: set the [`CLAUDE_CODE_SKIP_PROMPT_HISTORY`](/docs/en/env-vars) environment variable, which also skips prompt history
  * **`-p` session**: pass the `--no-session-persistence` flag
  * **TypeScript Agent SDK**: set the `persistSession` option to `false`
* Use [permission rules](/docs/en/permissions) to deny reads of credential files

### Clear local data

Run `claude purge` to delete the state Claude Code holds for one project. It deletes:

* Transcripts and auto memory under `projects/`
* Per-session `tasks/`, `debug/`, and `file-history/` entries
* Matching prompt lines in `history.jsonl`
* The project's entry in `~/.claude.json`

Images you pasted or attached in the project's sessions and each session's scratchpad (section: Session scratchpad directory) are in Claude Code's temp directory (section: Session scratchpad directory), so the purge doesn't remove them. The retention sweep (section: Cleaned up automatically) deletes the images once they're older than `cleanupPeriodDays`.

The command prints the full deletion plan and asks for confirmation before removing anything.

Before v2.1.288, the command was `claude project purge`.

The examples below use `~/work/my-repo` as a placeholder. Replace it with the path to your project. If no state matches the path, the command prints an error and exits with status 1.

Preview the plan without deleting anything:

```bash theme={null}
claude purge ~/work/my-repo --dry-run
```

The plan lists each matching item and why it is included:

```text theme={null}
Purge plan for /home/user/work/my-repo:

  dir:    /home/user/.claude/projects/-home-user-work-my-repo
           project transcripts (.jsonl) and memory/
  config: projects["/home/user/work/my-repo"]
           project entry in ~/.claude.json (trust, history, MCP servers)
  filter: /home/user/.claude/history.jsonl
           12 prompt(s) typed in this project

shell-snapshots/ are not project-scoped and will not be touched
backups/ may still contain this project entry in old .claude.json snapshots (/home/user/.claude/backups); at most 5 are kept and they rotate out automatically
Dry run: 3 item(s) would be deleted.
```

Delete with a single confirmation prompt:

```bash theme={null}
claude purge ~/work/my-repo
```

The command prints the same plan, then asks `Delete 3 item(s) for /home/user/work/my-repo from this computer? This can't be undone. [y/N]` and deletes only if you answer `y`.

Omit the path to pick a project from an interactive list.

Skip the confirmation prompt for use in scripts:

```bash theme={null}
claude purge ~/work/my-repo --yes
```

Other options:

* Pass `--all` instead of a path to purge state for every project at once, which deletes `history.jsonl` outright rather than filtering it.
* Pass `-i` to step through the deletion plan one item at a time.

The command leaves `shell-snapshots/` and `backups/` alone because those are not project-scoped, and warns about them in the plan output. If anyone ran [`/heapdump`](/docs/en/troubleshooting) on the machine, delete the `.heapsnapshot` files it wrote too. A heap snapshot contains the full conversation and any credentials the process held, and neither the retention sweep nor the purge touches it.

You can also delete any of the application-data paths above yourself, apart from the state files to keep.

| Delete | You lose |
| - | - |
| `~/.claude/projects/` | Resume, continue, and rewind for past sessions, and auto memory for every project |
| `~/.claude/history.jsonl` | Up-arrow prompt recall, `Ctrl+R` history search, and `!` shell-command completion |
| `~/.claude/paste-cache/` | Pasted text in recalled prompts; see [paste large content](/docs/en/terminal-config) |
| `~/.claude/uploads/` | Attachments that past [Remote Control](/docs/en/remote-control) sessions refer to by path |
| `~/.claude/file-history/` | Checkpoint restore for past sessions |
| `~/.claude/stats-cache.json` | Historical totals shown by `/usage` |
| `~/.claude/usage-data/` | Past [`/insights`](/docs/en/costs) reports and the cached analysis data used to build them |
| `~/.claude/feedback-bundles/` | Feedback and bug-report archives you haven't yet sent to your Anthropic account team |
| `~/.claude/feedback/drafts/` | [Claude-drafted feedback](/docs/en/tools-reference) you haven't sent |
| `~/.claude/remote-settings.json` | Nothing. Re-fetched on next launch. |
| `~/.claude/cache/changelog.md` | Nothing. Refreshed in the background. |
| `~/.claude/policy-limits.json` | Nothing. Refreshed automatically. |
| `~/.claude/tasks/` | Your [task lists](/docs/en/interactive-mode), including any still in use |
| `~/.claude/skills/.trash/`, `~/.claude/plugins/.trash/` | The chance to recover [synced skills](/docs/en/skills) and [synced plugins](/docs/en/plugins/loading) that Claude Code removed |
| `~/.claude/plugins/installed_plugins.set-aside.<date>.<hash>.json`, `~/.claude/plugins/installed_plugins.unreadable.<date>.<hash>.kept` | The copies of plugin install records that Claude Code dropped or couldn't read. Nothing reads them back |
| `~/.claude/session-env/` | The environment variables that hooks saved for each session through [`CLAUDE_ENV_FILE`](/docs/en/hooks) |
| `~/.claude/debug/`, `~/.claude/plans/`, `~/.claude/shell-snapshots/` | Nothing user-facing |
| `~/.claude/backups/` | The earlier copies you can [restore `~/.claude.json` from](/docs/en/errors) |
| `~/.claude/todos/`, `~/.claude/statsig/`, `~/.claude/logs/`, `~/.claude/image-cache/` | Nothing. Legacy directories not written by current versions. |

Don't delete `~/.claude.json`, `~/.claude/settings.json`, or `~/.claude/plugins/`: those hold your account details, preferences, and installed plugins.

#### Finish a failed `claude purge`

If `claude purge` prints `Couldn't delete`, fix the cause or follow the instructions shown for each listed item. Then run the same command again, adding the project's path if you picked the project from the interactive list.

If the failed purge ran on a version before v2.1.339, also manually delete any paths in its `Couldn't delete` list that are inside `~/.claude/projects/`, `~/.claude/tasks/`, `~/.claude/debug/`, or `~/.claude/file-history/`.

## Related resources

* [Manage Claude's memory](/docs/en/memory): write and organize CLAUDE.md, rules, and auto memory
* [Configure settings](/docs/en/settings): set permissions, hooks, environment variables, and model defaults
* [Create skills](/docs/en/skills): build reusable prompts and workflows
* [Configure subagents](/docs/en/sub-agents): define specialized agents with their own context


Source: https://code.claude.com/docs/en/context-window

# Explore the context window

> An interactive simulation of how Claude Code's context window fills during a session. See what loads automatically, what each file read costs, and when rules and hooks fire.

Claude Code's context window holds everything Claude knows about your session: your instructions, the files it reads, its own responses, and content that never appears in your terminal. The timeline below plays a full session from startup to compaction: what loads before you type, what each file read, rule, and hook adds as Claude works, and how a subagent keeps large reads out of your context. See the written breakdown (section: What the timeline shows) for the same content as a list.

## What the timeline shows

* **Before you type anything**: CLAUDE.md, auto memory, MCP tool names, and skill descriptions all load into context. [AGENTS.md files](/docs/en/memory) can load in place of CLAUDE.md. Your own setup may add more here, like an [output style](/docs/en/output-styles) or text from [`--append-system-prompt`](/docs/en/cli-reference).
* **As Claude works**: each file read adds to context, [path-scoped rules](/docs/en/memory) load automatically alongside matching files, and a [PostToolUse hook](/docs/en/hooks-guide) fires after each edit.
* **The follow-up prompt**: a [subagent](/docs/en/sub-agents) handles the research in its own separate context window, so the large file reads stay out of yours. Only the summary and a small metadata trailer come back.
* **At the end of the session**: you run `/compact`, which replaces the conversation with a structured summary. Most startup content reloads automatically. See what survives compaction for what reloads and what gets summarized.

> [accordion] Token counts for each step
>
> Compare how many tokens each step adds in the timeline's example session. The counts are illustrative and vary with your CLAUDE.md size, MCP servers, and file lengths. For real numbers, check your own session.
>
> | Phase | What enters context | Example tokens |
> | :- | :- | -: |
> | Before you type | System prompt | 4,200 |
> | Before you type | Auto memory (`MEMORY.md`) | 680 |
> | Before you type | Environment info | 280 |
> | Before you type | MCP tool names | 120 |
> | Before you type | Skill descriptions | 450 |
> | Before you type | `~/.claude/CLAUDE.md` | 320 |
> | Before you type | Project CLAUDE.md | 1,800 |
> | First prompt | Your prompt | 45 |
> | As Claude works | Read `src/api/auth.ts` | 2,400 |
> | As Claude works | Read `src/lib/tokens.ts` | 1,100 |
> | As Claude works | Rule `api-conventions.md` | 380 |
> | As Claude works | Read `middleware.ts` | 1,800 |
> | As Claude works | Read `auth.test.ts` | 1,600 |
> | As Claude works | Rule `testing.md` | 290 |
> | As Claude works | Search for `refreshToken` | 600 |
> | As Claude works | Claude's analysis | 800 |
> | As Claude works | Edit `auth.ts` | 400 |
> | As Claude works | Prettier hook output | 120 |
> | As Claude works | Edit `auth.test.ts` | 600 |
> | As Claude works | Prettier hook output | 100 |
> | As Claude works | `npm test` output | 1,200 |
> | As Claude works | Claude's summary of its changes | 400 |
> | Follow-up prompt | Your follow-up prompt | 40 |
> | Follow-up prompt | Claude's call to the subagent | 80 |
> | Follow-up prompt | Subagent's summary | 420 |
> | Follow-up prompt | Claude's response | 1,200 |
> | End of the session | `!git status` and its output | 180 |
> | End of the session | `/commit-push` skill body | 620 |
>
> Before `/compact`, 22,225 tokens are in use. The subagent uses another 9,890 tokens in its own context window.
>
> After `/compact`, 10,195 tokens are in use: the "Before you type" rows, a 1,725-token conversation summary, and the `/commit-push` skill body.

## What survives compaction

When a long session compacts, Claude Code summarizes the conversation history to fit the context window.

| Mechanism | After compaction |
| :- | :- |
| System prompt and output style | Both still apply |
| Project-root CLAUDE.md and unscoped rules | Reloaded from disk |
| Auto memory | Reloaded from disk |
| Skill descriptions | Rebuilt from your current [skills](/docs/en/skills) and reloaded. Requires Claude Code v2.1.304 or later |
| [Git status snapshot](/docs/en/settings-reference) | If the session started with one, Claude Code reads a fresh one from your repository |
| The plan Claude wrote in [plan mode](/docs/en/permission-modes) | Reloaded from disk |
| Rules with `paths:` frontmatter | Claude Code reloads them [on demand](/docs/en/memory) |
| A subdirectory's CLAUDE.md and `.claude/rules/` files | Claude Code reloads them [on demand](/docs/en/memory) |
| Files Claude read or edited | On v2.1.345 or later, Claude gets the paths of up to five of the most recently modified files, so it can read them again |
| Invoked skill bodies | Added back up to a per-skill and a total [token limit](/docs/en/skills); oldest dropped first |
| [Background commands](/docs/en/interactive-mode) and background [subagents](/docs/en/sub-agents) | Keep running. Claude Code reminds Claude which ones are still running so it doesn't start a duplicate |
| Context that hooks added earlier | Summarized with the rest of the conversation |
| [SessionStart hooks](/docs/en/hooks-guide) that match the `compact` source | Claude Code runs them and adds their output to the compacted context |

If you see the `Referenced file` label and a file's name after compaction, Claude has only that file's path.

[Path-scoped rules](/docs/en/memory) and nested CLAUDE.md files load into the conversation history on demand, so compaction can summarize them away with everything else. To keep a rule across compaction, put it in the project-root `.claude/rules/` without `paths:` frontmatter, or move it to the project-root CLAUDE.md.

Skill bodies are added back after compaction, but large skills are truncated to fit the per-skill cap, and the oldest invoked skills are dropped once the total budget is exceeded. Truncation keeps the start of the file, so put the most important instructions near the top of `SKILL.md`.

## When your context fills up

Claude Code compacts automatically as you approach the [auto-compact window](/docs/en/model-config), so a long conversation doesn't end your session. The automatic pass works the same way as the `/compact` step in the timeline. See [When context fills up](/docs/en/how-claude-code-works) for what it preserves. For when Claude Code also compacts a conversation you leave idle, see [idle compaction](/docs/en/settings-reference).

You can also act before the automatic pass runs:

* **Compact with a focus**: run `/compact` with instructions, like `/compact focus on the auth bug fix`, before starting a long new task. The summary keeps what you choose instead of what the automatic pass guesses is important.
* **Compact part of the conversation**: run `/rewind`, select a message, and choose **Summarize from here** or **Summarize up to here**. See [Rewind and summarize](/docs/en/checkpointing) for what each option keeps and how to guide the summary.
* **Compact earlier or later**: run [`/autocompact`](/docs/en/commands) with a token count, like `/autocompact 500k`, to set how full the context window gets before the automatic pass runs. See [Set the auto-compact window](/docs/en/model-config) for accepted values and overrides.
* **Clear between tasks**: run `/clear` when switching to unrelated work. Old conversation crowds out the files you need next and costs tokens on every message.
* **Delegate large reads**: send research to a [subagent](/docs/en/sub-agents) so the file contents stay in its context window, not yours.

If you need a larger window rather than a smaller conversation, choose a model with a 1 million token context window. Fable models, Sonnet 5 and later, Haiku 5.5, Opus 4.6 and later, and Sonnet 4.6 support it. See [Extended context](/docs/en/model-config) for availability by plan and how to select a `[1m]` model variant. To keep a session from compacting well before 1M, see [Compaction near 400K on a 1M model](/docs/en/model-config).

The point where automatic compaction runs depends on your model and configuration. See [Default auto-compact thresholds](/docs/en/model-config) for the boundaries per model, and [Correct the window for a gateway or custom model ID](/docs/en/model-config) if Claude Code assumes the wrong window for your model ID, such as an [LLM gateway](/docs/en/llm-gateway) alias.

## Check your own session

The visualization uses representative numbers. To see your actual context usage at any point, run `/context` for a live breakdown by category with optimization suggestions, including which CLAUDE.md and auto memory files loaded. Run `/memory` to open and edit those files.

In [fullscreen mode](/docs/en/fullscreen), run `/context all` to see the per-file list.

## Related resources

For deeper coverage of the features shown in the timeline, see these pages:

* [Extend Claude Code](/docs/en/features-overview): when to use CLAUDE.md vs skills vs rules vs hooks vs MCP
* [Store instructions and memories](/docs/en/memory): CLAUDE.md hierarchy and auto memory
* [Subagents](/docs/en/sub-agents): delegate research to a separate context window
* [Best practices](/docs/en/best-practices): keep sessions focused and costs down
* [Prompt caching](/docs/en/prompt-caching): which actions invalidate the cached prefix
* [Reduce token usage](/docs/en/costs): strategies for keeping context usage low


Source: https://code.claude.com/docs/en/prompt-caching

# How Claude Code uses prompt caching

> See why a model switch triggers a slow uncached turn in Claude Code, what `/compact` costs, and how to check your prompt cache hit rate.

Prompt caching makes Claude Code faster and more cost-efficient. Without caching, the API would reprocess your full history on every turn. With caching, it reuses what it already processed, bills the re-read at the [cached token rate](https://platform.claude.com/docs/en/about-claude/pricing), and fully processes only what changed.

Claude Code handles prompt caching for you, unless you disable it (section: Disable prompt caching). It is still useful to know how prompt caching works, because some actions invalidate the cache and make the next response slower and more expensive while it rebuilds. This page covers which actions those are, why some settings wait for a restart to apply, and how to check cache performance when usage looks high.

## How the cache is organized

Each time you send a message in Claude Code, it makes a new API request. The model doesn't remember anything between requests, so Claude Code re-sends the full context: the system prompt, your project context, every prior message and tool result, and your new message. New content is appended at the end, which means most of each request is identical to the one before it. Prompt caching is how the API avoids reprocessing the part that didn't change.

The API caches by matching the start of each request, called the prefix, against content it recently processed. On a normal turn, the prefix is the entire previous request and only the latest exchange is new. The match is exact, so a change anywhere in the prefix recomputes everything after it. There is no per-file or per-segment caching. See [how prompt caching works](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#how-prompt-caching-works) in the API reference for the underlying mechanism.

To get the most out of prefix matching, Claude Code orders each request so content that rarely changes between turns comes first:

| Layer | Content | Changes when |
| - | - | - |
| System prompt | Core instructions, tool definitions | The set of loaded tool definitions changes |
| Project context | CLAUDE.md, auto memory, unscoped rules | Session starts, or after `/clear` or `/compact` |
| Conversation | Your messages, Claude's responses, tool results | Every turn |

An addition to the conversation layer leaves the system prompt and project context cached. A change to the system prompt invalidates everything, because all later content now sits behind a different prefix. The third column gives common triggers rather than an exhaustive list, and the sections below cover the full set.

The prefix-match rule explains most of the behaviors on this page. [Plan mode](/docs/en/permission-modes) and [skill loading](/docs/en/skills), for example, append their instructions as conversation messages, so the cached prefix stays intact.

Two settings don't appear in the layer table but still affect what stays cached:

* **Model**: each model has its own cache. Switching models recomputes the entire request even when the content is identical. See Switching models below.
* **Effort level**: on most models, each effort level has its own cache, so changing effort mid-session recomputes the entire request. See Changing effort level for the models that keep the cache.

> [!TIP]
>
> Pick your model and effort level at the top of a session, then save `/compact` for natural breaks between tasks. The fewer changes you make mid-task, the higher your cache hit rate.

### Where the cache lives

Caching happens server-side, in whichever infrastructure serves your model. Where that is depends on how you authenticate:

* **API key, Claude subscription, or [Claude Platform on AWS](/docs/en/claude-platform-on-aws)**: the cache lives in Anthropic's infrastructure, accessed through the [Claude API](https://platform.claude.com/docs)
* **Amazon Bedrock or Google Cloud's Agent Platform**: the cache lives in your cloud provider's serving infrastructure
* **Microsoft Foundry**: depends on the deployment's [hosting option](https://platform.claude.com/docs/en/build-with-claude/claude-in-microsoft-foundry#hosting-options). Hosted on Azure deployments are served on Azure infrastructure; Hosted on Anthropic deployments are served on Anthropic's infrastructure
* **Custom `ANTHROPIC_BASE_URL` or [LLM gateway](/docs/en/llm-gateway)**: the cache lives wherever your requests are forwarded, and whether caching works depends on the gateway

Claude Code also appends system context mid-conversation, such as file-change notices, and marks that block for caching on every provider and connection unless you set [`CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS`](/docs/en/llm-gateway-protocol), in which case that block is sent uncached.

At the provider's own endpoint, Amazon Bedrock and its [Mantle endpoint](/docs/en/amazon-bedrock), Google Cloud's Agent Platform, and Microsoft Foundry cache the block the same way the Claude API does.

When your requests pass through an [LLM gateway](/docs/en/llm-gateway), a custom `ANTHROPIC_BASE_URL`, or a cloud provider base-URL override such as [`ANTHROPIC_BEDROCK_BASE_URL`](/docs/en/env-vars), what stays cached depends on how the gateway handles the [`cache_control` markers](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#explicit-cache-breakpoints) Claude Code sends:

* **Forwards them unchanged**: the block and your conversation cache the same as at the provider's own endpoint.
* **Rejects the marked request with a `400` error naming `cache_control`**: Claude Code re-sends the request with the marker moved off the block and onto your last conversation message, and keeps it there until Claude Code exits. The block bills as uncached input; your conversation stays cached.
* **Removes the markers while returning success**: your entire conversation history bills as uncached input on every turn. A gateway that converts block-form system content to a plain string drops the marker the same way.

For what each provider stores and processes, see [data usage](/docs/en/data-usage). Wherever the cache lives, entries expire after a period of inactivity, and Cache lifetime below covers the TTL and how to extend it.

## Actions that invalidate the cache

These actions can cause the next request to miss part or all of the cache. You see a one-time slower, more expensive turn, after which the new prefix is cached. Most of them are avoidable mid-task once you know they have a cost. A model switch can feel free until you notice the slower turn that follows.

* Switching models
* Changing effort level
* Turning on fast mode
* Connecting or removing an MCP server
* Enabling or disabling a plugin
* Denying an entire tool
* Compacting the conversation
* Accumulating many images
* Upgrading Claude Code

### Switching models

Each model has its own cache. Switching with [`/model`](/docs/en/model-config) means the next request reads the entire conversation history with no cache hits, even though the content is identical.

When you run `/model` at the terminal, Claude Code asks you to confirm the switch only while the cache is still warm and the new model isn't the one that produced the last response. The cache stays warm for one cache TTL (section: Cache lifetime) after Claude Code last sent a request in this conversation or Claude last responded. Once that time passes, the cache has expired, so Claude Code switches without asking.

You can also require this confirmation or skip it with a [PreModelSwitch hook](/docs/en/hooks).

These features also switch models, so the next request starts a fresh cache:

* **[`opusplan`](/docs/en/model-config)**: switches between Opus and Sonnet each time you toggle plan mode
* **[Automatic model fallback](/docs/en/model-config)**: moves your session to a fallback model after a flagged request

#### Skills and commands that set a model

When a skill or command's [`model` value applies](/docs/en/skills) and differs from the session's current model, that turn is a model switch. The next request reads the entire conversation history with no cache hits. The session model resumes on your next prompt. With `context: fork`, the value goes to a [subagent](/docs/en/skills) with its own cache (section: Subagents and the cache) instead.

### Changing effort level

On most models, changing the [effort level](/docs/en/model-config) mid-session means the next request reads the entire conversation history with no cache hits. While the cache is still warm, Claude Code asks you to confirm the change first.

#### Models that keep cached context when effort changes

On Fable 5.1 and later, Opus 5.5 and later, Sonnet 5.5 and later, and Haiku 5.5, your setup decides whether an effort change keeps the cache:

* **An API key or a Claude subscription**: by default, the cache stays intact and Claude Code [applies the new level](/docs/en/model-config) without asking
* **Amazon Bedrock, Google Cloud's Agent Platform, or a [Claude apps gateway](/docs/en/claude-apps-gateway)**: keeping the cache requires Claude Code v2.1.347 or later
* **You set [`CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS`](/docs/en/llm-gateway-protocol), or your organization has a HIPAA configuration**: the next request has no cache hits

### Turning on fast mode

[Fast mode](/docs/en/fast-mode) and standard speed keep separate caches, so after you turn fast mode on or off, the next request can't use what the other speed cached. The first time you turn fast mode on in a conversation, the whole conversation so far is billed as a [cache write](https://platform.claude.com/docs/en/about-claude/pricing#prompt-caching) at [fast mode pricing](/docs/en/fast-mode). To keep that cost small, turn it on at the start of a session.

* If you turn it on while Claude is working, that turn finishes at standard speed, and the charge applies to your next turn's first request.
* If running `/fast` also [switches your model](/docs/en/fast-mode), that model switch (section: Switching models) starts a fresh cache on its own from the next request in the running turn.

Each later toggle reads uncached whatever the speed you switch to doesn't have cached. Speed changes Claude Code makes on its own, such as the [fallback to standard speed](/docs/en/fast-mode) after a rate limit and the return to fast mode later, count as toggles too.

### Connecting or removing an MCP server

Tool definitions sit in the system prompt layer, so the cache invalidates when the set of tool definitions in the request changes between turns. Toggling the [advisor tool](/docs/en/advisor) is an exception: its definition sits after the cache breakpoint, so enabling or disabling `/advisor` keeps the cached prefix intact. Whether an [MCP server](/docs/en/mcp) change does this depends on whether [tool search](/docs/en/mcp) defers the session's MCP tools, the default on supported models:

* **Tools deferred**: Claude Code keeps the tool list from the conversation's first request for the whole conversation, so a server connecting or disconnecting mid-session doesn't disturb anything already cached. A server that finishes connecting after the first request supplies its tools as deferred definitions that Claude loads on demand.
* **Tools loaded upfront**: adding a definition invalidates the cache, and so does removing one on purpose. This applies when tool search is [off or unavailable](/docs/en/mcp), such as on Google Cloud's Agent Platform models earlier than Opus 4.5, Sonnet 4.5, and Haiku 4.5.

Without tool search, whether a mid-session server change invalidates the cache depends on what changed. For each change, this table gives whether the cache is kept and what happens to the tool definitions in the next request.

| Mid-session change | Cache | Tool definitions in the next request |
| - | - | - |
| A server connects, or a [dynamic tool update](/docs/en/mcp) adds tools | Invalidated | The new definitions are added |
| A server drops out with no action on your part, such as a stdio server's process exiting | Kept | The server's definitions stay unchanged |
| A remote server [reconnects automatically](/docs/en/mcp) after its connection drops | Kept, unless a request sent while the server reconnects adds the `WaitForMcpServers` tool, which invalidates the cache once | The server's definitions stay unchanged. A request sent while the server reconnects can add `WaitForMcpServers` when the conversation hasn't listed it yet, and the tool then stays listed for the rest of the conversation |
| You remove a tool on purpose, such as with a deny rule (section: Denying an entire tool) or by disabling its server in `/mcp` | Invalidated | The definition is removed |

When you resume a conversation whose tools load into the prefix, one of its MCP servers can still be connecting as the first request goes out. If the transcript recorded that server's tool definitions, that request includes them as recorded, so it doesn't change when the server finishes connecting with the same tools.

### Enabling or disabling a plugin

When you enable or disable a [plugin](/docs/en/plugins/overview), what the change costs depends on which component types the plugin provides. The cases below cover each component type, when Claude Code applies the change, and what happens when you disable a plugin again in the same session.

#### Plugin components that keep the cache

Claude Code never invalidates the cache for a plugin's skills, commands, agents, hooks, monitors, or themes. It appends their content after the existing conversation, so the next request pays for that content and still reads everything before it from the cache.

#### Plugins that provide MCP servers

When you enable or disable a plugin that provides [MCP servers](/docs/en/plugins/components), Claude Code follows the same rules as when you connect or remove an MCP server (section: Connecting or removing an MCP server).

#### Code intelligence plugins

When you enable a [code intelligence plugin](/docs/en/plugins/code-intelligence), Claude gets the [LSP tool](/docs/en/tools-reference).

#### When plugin changes apply

A change you make in the `/plugin` menu goes through [`/reload-plugins`](/docs/en/plugins/cli-reference), which Claude Code runs for you when you close the menu. Any cost comes on the first turn after the change applies. Claude Code can also apply a change on its own:

* For a plugin with a `command` source, Claude Code [can reload the plugin itself](/docs/en/plugins/loading).
* When you [install a plugin from the `/plugin` interface](/docs/en/plugins/install), Claude Code can activate it during the install. The install summary tells you whether it did.
* When you [move the session with `/cd`](/docs/en/permissions) on v2.1.246 or later, Claude Code applies the plugins the new directory's settings enable, apart from [ones that need an install](/docs/en/plugins/loading). The change is part of the move, without the full re-read warning that pauses a `/reload-plugins`.
* In interactive sessions, when you add or remove a plugin in a [folder of plugins](/docs/en/plugins/create) you passed with `--plugin-dir`, the change applies right away. If applying it would trigger a full re-read, Claude Code holds the change instead and shows a notice to run `/reload-plugins`. Requires Claude Code v2.1.265 or later.

When `/reload-plugins` runs and the reload would trigger a full re-read, Claude Code shows a warning and doesn't apply the reload. Run `/reload-plugins --force` to apply it anyway.

`/reload-plugins` also runs in sessions without an interactive terminal, such as the desktop app, the Agent SDK, and [non-interactive mode](/docs/en/headless) with `-p`, when you type it into the session directly. Requires Claude Code v2.1.260 or later. In those sessions the reload applies everything except [plugin MCP server changes](/docs/en/plugins/cli-reference).

#### Plugins you enable and then disable in one session

When you disable a plugin you enabled earlier in the session, Claude Code restores the previous request shape. If that prefix is still within its cache lifetime, the next request reads the older cache entry instead of rebuilding.

### Denying an entire tool

If you add a bare tool name like `Bash` or `WebFetch` as a [deny rule](/docs/en/permissions), Claude can't call that tool from your next request on, whether you add the rule through `/permissions` or by [editing a settings file directly](/docs/en/settings). That includes a rule you add through `/permissions` in the middle of a turn.

When [tool search](/docs/en/mcp) is active, which is the default on supported models, the request's tool definitions don't change and the cached prefix survives. When tool search is unavailable or disabled, Claude Code removes the definition from the next request, which invalidates the cache, and so does removing the rule later.

Only a deny rule that matches in the tool-name position blocks a tool this way: a bare tool name, the equivalent `Bash(*)` form, or a [tool-name glob](/docs/en/permissions) like `"*"`. A glob that matches only MCP tools, such as `"mcp__*"`, blocks those tools the same way. Scoped deny rules like `Bash(rm *)`, and all allow and ask rules, don't change which tools Claude sees. Claude Code checks them when Claude attempts a call, leaving the prefix intact.

### Compacting the conversation

[Compaction](/docs/en/context-window) replaces your message history with a summary. This invalidates the conversation layer: the next request has a new, shorter history that doesn't share a prefix with the old one.

* **System prompt**: when the conversation's prompt is current, the next request reads this layer from the cache. If that prompt is out of date, such as after you resume the conversation (section: Resuming a session), Claude Code switches to the current prompt and the next request rebuilds this layer's cache once.
* **Project context**: Claude Code reloads this layer from disk. It's cached together with the conversation, so after `/compact` or automatic compaction its cache is rebuilt even if its files are unchanged.

To produce the summary, Claude Code sends a separate request. The request repeats your conversation's system prompt, tools, and the history being summarized. It ends with a summarization instruction. While the cache is warm, that request reads your prefix from the cache. A mid-session `/compact` then costs a fraction of what the context size suggests and spends most of its time generating the summary.

After a break longer than the cache lifetime, there is no cache left to read, so the summarization request reprocesses that history as uncached input. This is why `/compact` costs the most when you [resume an old session](/docs/en/sessions). In both the warm and cold cases, the turn after compaction rebuilds the conversation cache for only the much shorter history, so that turn isn't the slow part.

> [!TIP]
>
> Compaction works in your favor when the context you discard is content you no longer need. To choose when its overhead happens, run `/compact` at a natural break in your work, such as between tasks, instead of waiting for auto-compaction to trigger mid-task. If you've gone down a path you want to abandon entirely, `/rewind` (section: Rewinding the conversation) to an earlier turn instead. Rewinding truncates back to a prefix that is already cached, rather than building a new one as compaction does.

If you leave a long conversation idle while it is on the one-hour TTL (section: Which TTL each request gets), Claude Code can compact it. To turn idle compaction off, set [`idleCompaction`](/docs/en/settings-reference) to `false`, which requires Claude Code v2.1.290 or later.

### Accumulating many images

The API limits how many images and PDFs each request can carry. For the current numbers, see [Request limits](https://platform.claude.com/docs/en/build-with-claude/vision#request-limits) in the API docs. Claude Code also caps the total size of the images and PDFs in a request, so large screenshots reach the limit with fewer images than small ones.

When the next request would pass either limit, Claude Code removes a batch of older images and PDFs from what it sends. Claude can no longer see the removed images. If Claude needs one of them, share it again.

Removing images changes the messages that held them, so the next request reprocesses the conversation from the earliest of those messages onward. Because Claude Code removes a batch at a time, you see one slower turn per batch rather than one with each new screenshot.

### Upgrading Claude Code

A new Claude Code version typically updates the system prompt or tool definitions, so the first conversation you start after an upgrade builds its cache from the top. [Auto-update](/docs/en/setup) downloads new versions in the background but applies them on the next launch, never mid-session, so you see this as an uncached first turn after restarting rather than a surprise during a session. Set `DISABLE_AUTOUPDATER=1` to control when upgrades apply.

> [!NOTE]
>
> For what it costs to resume a conversation you started before the upgrade, see Resuming a session.

## Actions that keep the cache

These actions either append to the end of the conversation or don't touch the request at all.

* Editing files in your repository
* Editing CLAUDE.md mid-session
* Changing permission mode
* Changing output style
* Invoking skills and commands
* Running `/recap`
* Rewinding the conversation
* Spawning a subagent (section: Subagents and the cache)

### Editing files in your repository

When you edit a source file Claude already read, the cached prefix stays intact, because your edit doesn't change the copy already in the conversation.

### Editing CLAUDE.md mid-session

When you edit your project-root or user-level CLAUDE.md mid-session, the cached prefix stays intact. Claude Code reads these files at session start and holds them in memory. To reload them, run `/clear` or `/compact`, or restart Claude Code.

[Nested CLAUDE.md files in subdirectories](/docs/en/memory) and [rules with `paths:` frontmatter](/docs/en/memory) load later, on demand. Editing one yourself before it loads takes effect. After it loads, the content is part of the conversation history, so a mid-session edit doesn't retroactively change it.

### Changing permission mode

Switching between [permission modes](/docs/en/permission-modes), such as from Manual to accept edits, does not change the system prompt or tool definitions, so mode changes are cache-safe. The exception is plan mode with the [`opusplan`](/docs/en/model-config) model setting, which switches the model between Opus and Sonnet as you enter or leave plan mode. That makes the mode toggle a model switch (section: Switching models).

### Changing output style

When you switch [output styles](/docs/en/output-styles) mid-session with [`/output-style`](/docs/en/output-styles), `/config`, or the `outputStyle` setting, Claude uses the new style starting with your next message. Claude Code delivers the new style's instructions as a message in the conversation, so that request still reads the system prompt and the earlier conversation from the cache.

### Invoking skills and commands

[Skills](/docs/en/skills) and [commands](/docs/en/commands) inject their instructions as user messages at the point of invocation. Nothing earlier in the conversation changes. A skill or command whose [`model` value applies](/docs/en/skills) can be a model switch (section: Switching models) for that turn.

### Running `/recap`

[`/recap`](/docs/en/interactive-mode) generates a summary for display in your terminal. Unlike `/compact`, it appends the summary as command output rather than replacing your message history, so the cached prefix stays intact.

### Rewinding the conversation

[`/rewind`](/docs/en/checkpointing) truncates your conversation back to an earlier turn. The remaining history is the same content the cache was built from at that point, and the system prompt and project context layers are unchanged, so the next request hits the earlier cache entry. Every turn since then has read through that prefix, which kept the entry warm even if the original turn was longer ago than the TTL.

Restoring file checkpoints alongside the conversation has no separate effect on the cache.

## Resuming a session

When you [resume a session](/docs/en/sessions), the next request reads from the cache whatever part of its prefix is unchanged and still within the cache lifetime. The layer table at the top of this page says what changes each layer.

The system prompt would change after a Claude Code upgrade (section: Upgrading Claude Code) or with different [`--append-system-prompt`](/docs/en/cli-reference) text on the resume. By default, the resumed conversation keeps the system prompt it started with, so its history still sits behind the same prompt, and the change takes effect once the conversation is compacted or in a new conversation. [System prompt flags in resumed conversations](/docs/en/cli-reference) covers the cases where Claude Code rebuilds the prompt on every request instead.

## Cache lifetime

Cached prefixes expire after a period of inactivity. Each request that hits the cache resets the timer, so the cache stays warm as long as you keep working. After a long enough gap, the next request recomputes the full input and re-establishes the cache, which is why the first turn back after stepping away can be noticeably slower.

The time to live (TTL) controls how long a gap the cache survives. The API offers two: a five-minute TTL, and a [one-hour TTL](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#1-hour-cache-duration) that keeps the cache warm through longer breaks but [charges a higher rate for cache writes](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#pricing). The longer TTL helps when you leave a session idle and come back to it, because you skip the reprocessing an expired prefix costs. It costs more on short bursts of work that never idle past five minutes, where the higher write rate applies and the longer cache lifetime goes unused.

### Which TTL each request gets

Claude Code decides the TTL per request, and every request falls in one of two fixed buckets:

* **Main conversation**: your interactive turns, non-interactive `-p` runs, and Agent SDK turns, plus the helpers Claude Code runs inline with them
* **Everything else**: the requests Claude Code makes outside that conversation, such as [subagents](/docs/en/sub-agents), [workflows](/docs/en/workflows), in-process [teammates](/docs/en/agent-teams), forks, compaction, and session titles

Unless you choose a TTL yourself, Claude Code requests the one-hour TTL only on a Claude subscription within your plan's included usage. There it requests the hour for the main conversation, plus a small set of helper requests that Anthropic controls server-side. This table gives each bucket's default TTL under both kinds of billing.

| Request bucket | Claude subscription, within plan usage | Usage credits past your plan's limit, API key, or cloud provider |
| - | - | - |
| Main conversation | One hour | Five minutes |
| Everything else | Five minutes, except the server-controlled helper requests, which get one hour | Five minutes |

Once you go over your plan's usage limit and Claude Code draws on [usage credits](https://support.claude.com/en/articles/12429409-extra-usage-for-paid-claude-plans), you are billed for that usage, so Claude Code drops the main conversation to the five-minute TTL, which charges a lower rate for cache writes. To keep the one-hour TTL there, choose the TTL yourself.

### Choose the TTL yourself

You can set a TTL for either bucket. Each control takes `5m` or `1h`, and Claude Code ignores any other value.

* **Main conversation**: the [`promptCacheTtl`](/docs/en/settings-reference) setting, or the `CLAUDE_CODE_PROMPT_CACHE_TTL` [environment variable](/docs/en/env-vars)
* **Everything else**: the [`subagentPromptCacheTtl`](/docs/en/settings-reference) setting, or the `CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL` environment variable

Both settings and both environment variables require Claude Code v2.1.242 or later. If you sign in with an API key or use a cloud provider, set `promptCacheTtl` to `1h` to give the main conversation a one-hour cache. Requests outside it keep the five-minute default until you choose a TTL for that bucket too.

When more than one control applies, Claude Code takes the first match in this order:

1. `FORCE_PROMPT_CACHING_5M=1`, which forces five minutes for both buckets
2. The bucket's environment variable
3. The bucket's setting
4. For a subagent's requests, the `cacheTtl` value in the subagent's [`experimental` frontmatter field](/docs/en/sub-agents), which requires Claude Code v2.1.248 or later. Claude Code ignores a `1h` there while your Claude subscription is using usage credits
5. `ENABLE_PROMPT_CACHING_1H=1`, which requests one hour for both buckets
6. The default for the request's bucket (section: Which TTL each request gets)

Set `FORCE_PROMPT_CACHING_5M=1` when you're debugging cache behavior, comparing the two TTLs, or overriding a longer TTL set in [managed settings](/docs/en/managed-settings).

To confirm which TTL your main conversation's cache writes used, run `claude -p "hello" --output-format json` and read `usage.cache_creation` in the result. Claude Code reports one-hour cache writes under `ephemeral_1h_input_tokens` and five-minute cache writes under `ephemeral_5m_input_tokens`.

To get one hour through a gateway or on Amazon Bedrock:

* **LLM gateway you set with `ANTHROPIC_BASE_URL`**: part of the one-hour request travels in the `anthropic-beta` header, so configure the gateway to [forward that header unchanged](/docs/en/llm-gateway-protocol)
* **[Claude apps gateway](/docs/en/claude-apps-gateway)**: ask your administrator to request the one-hour TTL in a [gateway policy](/docs/en/claude-apps-gateway-config)
* **Amazon Bedrock**: prompt caching support, minimum cacheable prefix length, and one-hour TTL availability all vary by model. If cache token counts stay at zero, check [supported models, regions, and limits](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-caching.html#prompt-caching-models) in the Amazon Bedrock documentation.

## Cache scope

In Claude Code, the cache is effectively scoped to one machine and directory. The system prompt embeds your auto memory paths, and the conversation opens with an announcement of the working directory, platform, shell, and OS version. Two sessions in different directories therefore build different prefixes and miss each other's cache.

* Sessions you run in parallel in the same directory build matching prefixes and can read each other's cache.
* Sequential sessions share the prefix only when the git status snapshot taken at startup matches, since each conversation also carries the branch and recent commits from that snapshot.

The underlying API cache is broader. Caches are isolated between organizations, and on some providers, [between workspaces within an organization](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#cache-storage-and-sharing). Within those boundaries, two requests share a cache only when their model, speed (section: Turning on fast mode), and prefix match.

For Agent SDK callers running fleets of automated processes, see [improve prompt caching across users and machines](/docs/en/agent-sdk/modifying-system-prompts) to move the auto memory location out of the system prompt.

## Check cache performance

Cache performance shows up as two token counts the API reports on every response. The most direct way to watch them live is a [statusline script](/docs/en/statusline) that reads the `current_usage` object:

| Field | Meaning |
| - | - |
| `cache_creation_input_tokens` | Tokens written to the cache on this turn, billed at the cache write rate |
| `cache_read_input_tokens` | Tokens served from cache on this turn, billed at the model's [cached token rate](https://platform.claude.com/docs/en/about-claude/pricing), below the standard input rate |

A high read-to-creation ratio means caching is working well. If creation stays high turn after turn, something is changing in your prefix. The actions that invalidate the cache section lists the usual causes.

For a per-session summary, run `/usage`. After the main conversation's first response, Claude Code adds a [`Prompt cache (main)` line](/docs/en/costs) to the Session block, showing the session's hit ratio, miss count, and whether the cache is warm right now. A status line script can read the same numbers from the [`prompt_cache` object](/docs/en/statusline). Both require Claude Code v2.1.251 or later.

The `Prompt cache (main)` line also names the likely cause of the last miss when Claude Code can identify one, for example `likely cause: tool definitions changed`. The likely-cause text requires Claude Code v2.1.260 or later.

For visibility across an organization, the OpenTelemetry exporter reports cache read and creation tokens per user and session. See [Monitor usage](/docs/en/monitoring-usage) for the metric and event attribute reference.

### Check the prompt cache in VS Code

In the [VS Code extension](/docs/en/vs-code), the chat panel's prompt box tracks how much time the prompt cache has left.

**Prompt cache clock**: a clock icon in the prompt box estimates how much time the conversation's prompt cache (section: How the cache is organized) has left before it expires. It counts down from the cache's five-minute or one-hour lifetime (section: Cache lifetime), and each response that uses the cache restarts the countdown. Apart from compaction, the actions that invalidate the cache don't reset the clock.

Where you see the minutes left in the countdown depends on the **New Look** setting:

* With the [**New Look** setting](/docs/en/vs-code-settings) off, the icon shows the minutes left during the countdown, such as **12m**.
* With the **New Look** setting on, the icon stays hidden during the countdown, so hover over the model name in the prompt box to see the minutes left. After you change the model, effort level, thinking, or fast mode, the countdown continues, but you don't see the minutes until the next response.

When the countdown runs out, or right after the conversation is compacted (section: Compacting the conversation), you see the icon without minutes until the next response. After the countdown, the cache has likely expired, so the response to your next message can be slower and more expensive while the cache rebuilds. If the five-minute lifetime keeps running out between your messages, see Choose the TTL yourself.

## Subagents and the cache

A [subagent](/docs/en/sub-agents) starts its own conversation with its own system prompt and tool set, separate from the parent's. Its first request doesn't read the parent's cache, because the two prefixes differ, and it warms a cache of its own across its turns. Subagents fall outside the main-conversation TTL bucket (section: Which TTL each request gets), so they get five minutes even on a subscription until you choose a longer one (section: Choose the TTL yourself).

The parent's cache is unaffected. From the parent's side, the subagent's call and result append to the conversation, leaving the parent's prefix intact.

A [fork](/docs/en/sub-agents), by contrast, inherits the parent's system prompt, tools, and conversation history exactly, so its first request reads the parent's cache.

Other requests can also read a prefix that an earlier request cached:

* **Session copies**: a session you [copy with `/fork`](/docs/en/agent-view) receives its isolation instruction as a message at the end of the copied conversation, so the cache that the original conversation built stays intact.
* **Compaction**: the summarization call described in Compacting the conversation uses the same prefix-sharing approach.
* **Resumed subagents**: when Claude [resumes a subagent](/docs/en/sub-agents), the resumed run's first request can read the cache the original run warmed.
* **Workflow fan-outs**: in a [workflow fan-out](/docs/en/workflows) of same-prefix agents, Claude Code holds all but the first for up to 5 seconds by default, so their first requests can read the prefix that the first agent cached.

## Disable prompt caching

Disabling caching is occasionally useful when debugging caching behavior with a specific model or provider. To turn it off, set one of these environment variables to `1`:

| Variable | Effect |
| - | - |
| `DISABLE_PROMPT_CACHING` | Disable for all models |
| `DISABLE_PROMPT_CACHING_HAIKU` | Disable for the default Haiku model |
| `DISABLE_PROMPT_CACHING_SONNET` | Disable for the default Sonnet model |
| `DISABLE_PROMPT_CACHING_OPUS` | Disable for the default Opus model |
| `DISABLE_PROMPT_CACHING_FABLE` | Disable for Fable only |

The `DISABLE_PROMPT_CACHING_HAIKU` variable applies to the default Haiku model, the model the `haiku` alias resolves to. It disables caching wherever that model runs, including the main conversation when it is your main model. Covering the main conversation requires Claude Code v2.1.283 or later.

The Sonnet and Opus variables cover only your [default version](/docs/en/model-config) of that model. For example, if your default Sonnet is Sonnet 5.6, `DISABLE_PROMPT_CACHING_SONNET` leaves caching on for Sonnet 5. To turn caching off for another version, set `DISABLE_PROMPT_CACHING`.

### Set caching policy for an organization

To turn caching off for your organization, set `DISABLE_PROMPT_CACHING` in [managed settings](/docs/en/managed-settings):

```json managed-settings.json theme={null}
{
  "env": {
    "DISABLE_PROMPT_CACHING": "1"
  }
}
```

To set how long the main conversation's cache lasts (section: Choose the TTL yourself) instead, set `CLAUDE_CODE_PROMPT_CACHE_TTL` in the `env` block of managed settings.

## Related resources

* [Lessons from building Claude Code: Prompt caching is everything](https://claude.com/blog/lessons-from-building-claude-code-prompt-caching-is-everything): the design rationale for plan mode, deferred tool loading, and compaction
* [Explore the context window](/docs/en/context-window): what loads into context and when
* [Reduce token usage](/docs/en/costs): strategies beyond caching for managing context size
* [Track and reduce costs](/docs/en/agent-sdk/cost-tracking): cache token tracking and TTL configuration for Agent SDK callers
* [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching): the underlying API mechanism, breakpoints, and pricing
