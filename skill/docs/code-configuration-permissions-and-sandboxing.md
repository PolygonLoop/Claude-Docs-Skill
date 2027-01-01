Source: https://code.claude.com/docs/en/permissions

# Configure permissions

> Control what Claude Code can access and do with fine-grained permission rules, modes, and managed policies.

Use permission rules to pre-approve, deny, or require approval for specific Claude Code actions. An action that no rule matches can still run, depending on settings such as your permission mode (section: Permission modes).

## Permission system

Claude Code uses a tiered permission system to balance power and safety. The table shows, for each tool type, whether Manual mode asks before the action runs. The other permission modes change which of these ask you; in auto mode a classifier reviews actions instead of you, and [how the classifier evaluates actions](/docs/en/permission-modes) lists which ones it sees.

| Tool type | Example | Approval required | "Yes, and don't ask again" behavior |
| :- | :- | :- | :- |
| Read-only | File reads, Grep | No, within the working directory and additional directories (section: Working directories) | N/A |
| Bash commands | Shell execution | Yes, except a built-in set of read-only commands | Permanently per repository and command |
| File modification | Edit/write files | Yes, except files such as Claude Code's own plan and [auto memory](/docs/en/memory) files | Until session end |
| Web fetch | WebFetch | Yes, except a built-in set of [preapproved documentation domains](/docs/en/tools-reference) | Permanently per repository and domain |
| Web search | WebSearch | Yes | Permanently per repository |

A permission prompt shows what Claude is about to do, followed by your options. This example is the prompt for a Bash command, from a session in Manual mode:

The third option, **Yes, and switch to auto mode**, [doesn't appear on every prompt](/docs/en/permission-modes).

When you choose "Yes, and don't ask again" and the approval saves permanently, such as for a Bash command or a WebFetch domain, Claude Code saves the rule to `.claude/settings.local.json` at the root of the git repository, resolved through [worktrees](/docs/en/worktrees) to the main checkout. The rule applies to future sessions anywhere in that repository, including sessions started in subdirectories and in worktrees. A file-modification approval isn't saved to the file: as the table shows, it lasts until the session ends. In some cases, such as outside a git repository or on Windows, Claude Code doesn't use the repository root; [Where Claude Code looks for each file](/docs/en/settings) lists those cases and where it saves the rule instead.

Sometimes a permission prompt offers only a one-time approval, with no "don't ask again" option and no option to allow the action for the rest of the session. Claude Code offers those options only when the prompt can show you everything they would allow, so a rule you save from a prompt covers only what its option named. When a prompt offers only the one-time approval, approve the action once, or add the rule yourself in `/permissions` (section: Manage permissions). To stop the prompts for a command that starts with an exec wrapper such as `watch`, or for a `find` command with an action such as `-delete`, see Exec wrappers and `find` actions.

### Add a comment when you answer a permission prompt

You can attach a note to Claude when you approve or deny a single action. On most permission prompts, including Bash, PowerShell, file, and MCP tool prompts, move to **Yes** or **No** and press `Tab` to open a comment field on that option. WebFetch and browser prompts don't offer the field. The options that allow the action for the rest of the session or save a rule don't take one either.

With the field open, type the comment and then press one of these keys:

* `Enter`: submits your answer with the comment attached. If you leave the field empty, Claude Code submits the answer without a comment.
* `Tab`: closes the field without answering. To send the text you typed, press `Tab` again before you answer.
* `Shift+Tab`: on a file prompt, such as an Edit or Write prompt, closes the field the same as `Tab`. Before v2.1.235, pressing `Shift+Tab` inside the field instead selected the option that allows the action for the rest of the session, so Claude Code approved the action for the rest of the session and discarded the comment.

Claude Code delivers the comment differently depending on how you answered:

* **Yes**: Claude Code runs the action, then sends your comment to Claude after the result.
* **No**: Claude Code sends your comment to Claude as the reason for the denial, and Claude continues working. If you select **No** without a comment on a prompt from the main conversation, Claude Code stops the turn.

## Manage permissions

You can view and manage Claude Code's tool permissions with `/permissions`. The dialog lists all permission rules and the `settings.json` file each rule comes from. You can open the dialog while Claude is working: when you add or remove a rule, Claude Code applies the change starting with Claude's next tool call in the same turn. Before v2.1.234, Claude Code queued the command until the turn finished.

* **Allow** rules let Claude Code use the specified tool without manual approval.
* **Ask** rules prompt for confirmation when Claude tries to use the specified tool.
* **Deny** rules prevent Claude Code from using the specified tool.

Rules are evaluated in order: deny, then ask, then allow. The first match in that order determines the outcome, and rule specificity doesn't change the order.

A broad deny rule like `Bash(aws *)` blocks every matching call, including calls that also match a narrower allow rule like `Bash(aws s3 ls)`. An allow rule can't carve an exception out of a deny rule. The same precedence applies between ask and allow: a matching ask rule prompts even when a more specific allow rule also matches the same call.

Deny rules behave differently depending on whether they name a tool or scope a pattern within one. A bare tool name like `Bash` removes the tool from Claude's context entirely, so Claude never sees it. If you add such a rule mid-session, Claude can't call the tool from its next tool call on; [Denying an entire tool](/docs/en/prompt-caching) covers what happens to a definition Claude has already seen. A scoped rule like `Bash(rm *)` leaves the tool available and blocks matching calls when Claude attempts them.

Bare-name removal applies to every tool except [`EndConversation`](/docs/en/tools-reference): a deny rule can't remove it while any other tool remains, and an ask rule never prompts for it.

> [!NOTE]
>
> Permission rules are enforced by Claude Code, not by the model. Instructions in your prompt or `CLAUDE.md` shape what Claude tries to do, but they don't change these rules. To grant or revoke access, use `/permissions`, the rules described here, a [permission mode](/docs/en/permission-modes), or a PreToolUse hook (section: Extend permissions with hooks).

When [auto mode](/docs/en/permission-modes) is available to your session, the dialog also includes the [auto mode classifier rules](/docs/en/auto-mode-config). Select the **Auto mode** tab to view them.

## Permission modes

Claude Code supports several permission modes that control how it approves tool calls. See [Permission modes](/docs/en/permission-modes) for when to use each one. To change the default permission mode for new sessions, set `defaultMode` in your [settings files](/docs/en/settings). [Which mode a session starts in](/docs/en/permission-modes) covers the built-in default for each plan and what the VS Code extension reads.

| Mode | Description |
| :- | :- |
| `default` | Prompts before most edits, shell commands, and network requests. Labeled Manual in the CLI, the VS Code and JetBrains extensions, and the desktop app, and Claude Code accepts `manual` as an alias |
| `acceptEdits` | Automatically accepts file edits and common filesystem commands such as `mkdir`, `touch`, `mv`, and `cp` for paths in the working directory or `additionalDirectories` |
| `plan` | Claude reads files and runs shell commands to explore, [as your session allows](/docs/en/permission-modes). Labeled Plan in the CLI and the VS Code extension |
| `auto` | Runs without routine prompts; before actions such as shell commands and network requests run, a background [classifier](/docs/en/permission-modes) checks that they align with your request |
| `dontAsk` | Auto-denies every call that would otherwise prompt, though in some setups (section: Precedence among rules, hooks, and mods) a [mod](/docs/en/plugins/mods/overview) you installed can still approve some of those calls. File reads in your working directories and other actions that need no approval still run, as do tools pre-approved via `/permissions` or `permissions.allow` rules. `AskUserQuestion` and [some other calls](/docs/en/permission-modes) are denied even if you've allowed them |
| `bypassPermissions` | Skips permission prompts, except for the [actions no mode auto-approves](/docs/en/permission-modes) |

> [!WARNING]
>
> In `bypassPermissions` mode, Claude Code skips permission prompts, including for writes to [protected paths](/docs/en/permission-modes) such as `.git` and `.claude`. The [cross-session messaging safeguards](/docs/en/permission-modes) still apply. Only use this mode in isolated environments like containers or VMs where Claude Code can't cause damage.

To prevent `bypassPermissions` or `auto` mode from being used, set [`permissions.disableBypassPermissionsMode`](/docs/en/settings-reference) or [`permissions.disableAutoMode`](/docs/en/settings-reference) to `"disable"`. These are most useful in managed settings where they can't be overridden.

To deny calls that would wait on a permission prompt, so an unattended session keeps working, set [`permissions.denyInsteadOfPrompting`](/docs/en/settings-reference) to `true` in your user or managed settings. `dontAsk` is a permission mode of its own, while this key works with the permission mode you're in.

## Permission rule syntax

Permission rules follow the format `Tool` or `Tool(specifier)`.

### Match all uses of a tool

To match all uses of a tool, use only the tool name without parentheses:

| Rule | Effect |
| :- | :- |
| `Bash` | Matches all Bash commands |
| `WebFetch` | Matches all web fetch requests |
| `Read` | Matches all `Read` tool calls |

`Bash(*)` is equivalent to `Bash` and matches all Bash commands. As a deny rule, both forms remove the tool from Claude's context.

The label shown for a tool in the transcript and permission dialog can differ from its canonical name. For example, the tool labeled `Stop Task` in the transcript has the canonical name `TaskStop`. Permission rules and [hook matchers](/docs/en/hooks) don't match the label, so a rule written as `Stop Task` doesn't match. For deny and ask rules, a [startup warning](/docs/en/errors) says so. Use the canonical names listed in the [tools reference](/docs/en/tools-reference).

#### Allow a file tool outside the working directories

With an `Edit(*)`, `Write(*)`, or `NotebookEdit(*)` allow rule, you pre-approve the tool only in the working directories. To pre-approve paths outside them too, write the bare name of each tool you want, such as `Edit` or `Read`. Some calls still aren't pre-approved, such as writes to [protected paths](/docs/en/permission-modes) and reads from network paths.

When the startup warning says your `Read(*)` rule `adds nothing to Read's default`, you can delete the rule from your settings file.

> [!WARNING]
>
> Don't rely on a file-tool `(*)` allow rule to keep the tool in the working directories. Versions before v2.1.317 treat the rule as the bare name, and later versions can too if Anthropic turns the working-directory limit off. Instead, block file-tool reads and writes outside the working directories.

### Use specifiers for fine-grained control

Add a specifier in parentheses to match specific tool uses:

| Rule | Effect |
| :- | :- |
| `Bash(npm run build)` | Matches the exact command `npm run build` |
| `Read(./.env)` | Matches reading the `.env` file in the current directory |
| `WebFetch(domain:example.com)` | Matches fetch requests to example.com |

### Match by input parameter

To block a tool call, or see a permission prompt for it, based on one of its input parameters, write a deny or ask rule as `Tool(param:value)`. For a tool from an MCP server, also see Match a parameter on an MCP tool.

These example rules each match one scalar parameter:

| Rule | Matches |
| :- | :- |
| `Agent(model:opus)` | Agent calls that request the Opus model tier |
| `Agent(isolation:worktree)` | Agent calls that request a git worktree |
| `Bash(run_in_background:true)` | Bash calls that run in the background |

On a built-in tool, you can match a parameter only when its value is a string, number, or Boolean. An allow rule for one parameter value wouldn't establish that the call is safe overall, so allow rules continue to use each tool's specifier syntax.

Parameter matching follows these rules:

* The parameter name must be a direct field of the tool's input, such as `model` on the Agent tool. You can't name a field nested inside an object or array
* Each rule names one parameter. To gate on both `model` and `isolation`, write two rules, `Agent(model:opus)` and `Agent(isolation:worktree)`, rather than combining them in one rule
* On most tools, the value supports `*` as a wildcard that matches any sequence of characters, so `Agent(isolation:*)` matches any explicit isolation value. Without `*`, your rule must match the parameter's whole value
* A parameter the model omits is never matched, so `Agent(model:*)` doesn't match a call that leaves `model` unset
* The value is compared against the literal input Claude sends, before any normalization. `Agent(model:opus)` matches the alias `opus` but not a full model ID
* A `Skill(skill:<name>)` deny rule instead [matches the skill under any of its names](/docs/en/skills), such as its alias or display name
* Whitespace around the colon is ignored

You can't match a tool's primary content field this way: `command` for Bash and PowerShell, `file_path` for Read, Edit, and Write, `path` for Grep and Glob, `notebook_path` for NotebookEdit, and `url` for WebFetch. A rule like `Bash(command:rm *)` would be bypassable by a compound command, so Claude Code ignores it and emits a startup warning. Use `Bash(rm *)`, `Read(./path)`, or `WebFetch(domain:host)` instead.

#### Match a parameter on an MCP tool

To block calls to an MCP tool based on a parameter's value, add a deny rule in the form `mcp__<server>__<tool>(param:value)` to a settings file. Parameter rules for MCP tools in settings files require Claude Code v2.1.352 or later.

For example, on a server you named `github`, these settings block calls to the `create_pull_request` tool when its `repo` parameter starts with `acme-private`:

```json theme={null}
{
  "permissions": {
    "deny": ["mcp__github__create_pull_request(repo:acme-private*)"]
  }
}
```

To find the tool name, parameter names, and values to use in your rule, check the parameters that Claude sends (section: Check the parameters Claude sends).

A deny or ask rule for an MCP tool's parameter also matches a call in these cases:

* **Different letter case**: Claude Code ignores letter case in the parameter's name and value
* **A list**: if Claude sets the parameter to a list of strings, numbers, or Booleans, your rule applies when any element matches
* **An object**: if Claude sets the parameter to an object, or to a list containing an object, your rule applies without checking the value you wrote

A parameter rule for an MCP tool must name one tool and a parameter. When Claude Code loads a settings file, it skips rules such as `mcp__github(repo:x)` for a whole server, `mcp__github__*(repo:x)` for a tool pattern, and an MCP allow rule with parentheses. Claude Code lists the skipped rule in the invalid-settings dialog when an interactive session starts, and in [`claude doctor`](/docs/en/debug-your-config) output.

#### Check the parameters Claude sends

To see the parameter names and values Claude sends to a tool, run `claude -p` in your shell with [`stream-json` output](/docs/en/headless) and a prompt that calls for that tool. This example asks for a subagent on Opus, which Claude starts with the Agent tool:

```bash theme={null}
claude -p "Use a subagent on Opus to list the test files" --output-format stream-json --verbose
```

In the output, find the `tool_use` block whose `name` is the tool you're checking, `Agent` in this example. Its `input` holds the names and values.

### Wildcard patterns

A `*` in a Bash rule matches any text, including spaces, so one rule covers a family of commands. A rule with no `*` matches one exact command.

> [!WARNING]
>
> Put the `*` after the subcommand. In `git log --oneline main`, `git` is the program and `log` is the subcommand, the word that determines what the program does. Claude Code matches everything before the first `*` as written, so those words are what limit the rule: `Bash(git log *)` allows only `git log` commands, and `Bash(git *)` allows every git command. Claude Code [warns at startup](/docs/en/errors) about an allow rule with a `*` before the subcommand, such as `Bash(git * main)`.

Write the command you want Claude to run without asking, and replace the parts that vary with `*`. With this configuration, Claude Code runs npm scripts and git commits without asking and refuses commands that begin with `git push`. A push written another way, such as `git -C . push`, isn't matched; see what a Bash rule doesn't match.

```json theme={null}
{
  "permissions": {
    "allow": [
      "Bash(npm run *)",
      "Bash(git commit *)"
    ],
    "deny": [
      "Bash(git push *)"
    ]
  }
}
```

A `*` can go anywhere in the rule: at the start, in the middle, or at the end. Each row shows a rule, commands it matches, and nearby commands it doesn't match:

| You write | Matches | Doesn't match |
| :- | :- | :- |
| `Bash(npm run build)` | `npm run build` | `npm run build --watch` |
| `Bash(npm run *)` | `npm run build`, `npm run test --watch`, `npm run` | `npm install` |
| `Bash(git log * main)` | `git log --oneline main`, `git log -5 main`, `git log --output=<file> main` | `git log main`, `git push origin main` |
| `Bash(git * main)` | `git merge main`, `git push origin main`, `git -c core.fsmonitor=<script> diff main` | `git log` |
| `Bash(* --version)` | `node --version`, `bash -c 'echo hi' --version` | `node -v` |
| `Bash(ls *)` | `ls -la`, `ls` | `lsof` |
| `Bash(ls*)` | `ls -la`, `lsof` | |
| `Bash(* --help *)` | `npm --help x` | `npm --help` |

Three matching rules produce those rows:

* **The `*` stands in for whatever text is in its place.** In `Bash(git * main)`, it stands in for the subcommand, so Claude Code matches every git subcommand and every option before it. That includes `-c`, which makes git run a program you name. In `Bash(* --version)`, the `*` stands in for the program, so any program matches.
* **A `*` at the end, with a space before it, also matches the bare command.** `Bash(ls *)` matches `ls`, and `Bash(git log *)` matches `git log`. That holds only when the trailing `*` is the rule's only wildcard: `Bash(* --help *)` matches `npm --help x` but not `npm --help`.
* **The space before a trailing `*` is part of the rule.** `Bash(ls *)` requires a space after `ls`, so `lsof` doesn't match. `Bash(ls*)` has no space, so it matches `lsof` too.

The `:*` suffix is an equivalent way to write a trailing wildcard, so `Bash(ls:*)` matches the same commands as `Bash(ls *)`.

The permission dialog writes the space-separated form when you select "Yes, and don't ask again" for a command prefix. The `:*` form is only recognized at the end of a pattern. In a pattern like `Bash(git:* push)`, the colon is treated as a literal character and won't match git commands.

### Tool name wildcards

Deny and ask rules also accept glob patterns in the tool-name position. The pattern must match the full tool name: `"*"` matches every tool, and `"mcp__*"` matches every MCP tool across all servers. A tool matched by a bare-name glob deny rule is removed from Claude's context, the same as a bare tool name, including the [`EndConversation`](/docs/en/tools-reference) exception: a glob deny can't remove it while any other tool remains, and a glob ask never prompts for it. This configuration denies every MCP tool:

```json theme={null}
{
  "permissions": {
    "deny": [
      "mcp__*"
    ]
  }
}
```

Allow rules accept tool-name globs only after a literal `mcp__<server>__` prefix. The server segment must be glob-free so the rule names a specific server you configured. `mcp__puppeteer__*` matches every tool from the `puppeteer` server, and `mcp__github__get_*` matches its `get_` tools. An unanchored allow glob such as `"*"`, `"B*"`, or `"mcp__*"` is skipped and doesn't auto-approve anything.

A deny or ask rule whose tool name matches no known tool produces a [startup warning](/docs/en/errors) to catch typos. Tool names containing `_` or `*` are exempt from the check, and so are the names of tools Claude Code has removed, such as `TaskOutput`.

## Tool-specific permission rules

### Bash

Wildcard patterns shows which commands each Bash rule shape matches and where to put the `*`.

#### Compound commands

> [!TIP]
>
> Claude Code is aware of shell operators, so a rule like `Bash(safe-cmd *)` won't give it permission to run the command `safe-cmd && other-cmd`. The recognized command separators are `&&`, `||`, `;`, `|`, `|&`, `&`, and newlines. Every subcommand must be allowed for a compound command to run without a prompt, for example because the subcommand matches an allow rule or is a read-only command (section: Read-only commands).

Deny and ask rules apply when any subcommand matches them, including a command nested inside a subshell, a command substitution, or a control-flow body such as a `for` loop. An ask rule like `Bash(git clean *)` still prompts you for `cd /tmp && git clean -f` or `echo "$(git clean -f)"`, even in [auto mode](/docs/en/permission-modes).

When `&&` or `||` has nothing after it, such as in `npm test &&`, Claude Code treats the command as unparseable and doesn't split it into subcommands for allow-rule matching, so a rule such as `Bash(npm *)` doesn't approve it.

When you approve a compound command with "Yes, and don't ask again", Claude Code saves a separate rule for each subcommand that requires approval, rather than a single rule for the full compound string. For example, approving `git status && npm test` saves a rule for `npm test`, so future `npm test` invocations are recognized regardless of what precedes the `&&`. Subcommands like `cd` into a directory outside your working directories generate their own Read rule for that path. Up to 5 rules may be saved for a single compound command.

#### Wrappers

Before matching Bash rules, Claude Code strips a fixed set of wrappers, so a rule like `Bash(npm test *)` also matches `timeout 30 npm test`. The stripped wrappers are `timeout`, `time`, `nice`, `nohup`, and `stdbuf`, plus the shell builtins `command` and `builtin`, and zsh's `noglob`. Each runs its argument as the actual command. Two related forms aren't stripped: the query form `command -v`, which looks up a command rather than running one, and zsh's `nocorrect`.

Claude Code also strips these prefixes:

* **Environment variable assignments**: an allow rule matches past only certain known-safe variables, so `Bash(npm test *)` matches `NODE_ENV=test npm test`. A deny or ask rule matches past any leading assignment, so `Bash(rm *)` in deny still matches `FOO=bar rm -rf tmp/`.
* **`xargs` with no flags**: an allow rule such as `Bash(grep *)` matches `xargs grep pattern`, but not `xargs -n1 grep pattern`.

Claude Code doesn't strip development environment runners such as `direnv exec`, `devbox run`, `mise exec`, `npx`, and `docker exec`. Because these tools execute their arguments as a command, a rule like `Bash(devbox run *)` matches whatever comes after `run`, including `devbox run rm -rf .`.

To approve work inside an environment runner, write a specific rule that includes both the runner and the inner command, such as `Bash(devbox run npm test)`.

#### Exec wrappers and `find` actions

A prefix rule like `Bash(watch *)` or `Bash(find *)` can't auto-approve the following commands, so in Manual mode they prompt:

* **Exec wrappers**: such as `watch`, `setsid`, `ionice`, and `flock`
* **`find`**: with an action that runs commands, deletes files, or writes files, such as `-exec`, `-delete`, `-rm`, or `-fprint`, or with `-files0-from`, which takes the paths to search from a file

To approve a specific invocation that has no `*` in it, write an exact-match rule for the full command string, such as `Bash(find build -type f -delete)`.

When the command has a `*`, as in `find . -name '*.tmp' -delete`, Claude Code reads the rule as a wildcard pattern (section: Wildcard patterns), not an exact match, so the command still prompts. Approve it each time it prompts, or use a [PreToolUse hook](/docs/en/hooks) that returns `"allow"` for it.

#### What a Bash rule doesn't match

A Bash rule matches the command text Claude writes, after Claude Code splits compound commands and strips wrappers. It doesn't match the same program invoked in a different form, so a deny or ask rule covers the invocation Claude usually produces and isn't a security boundary around the program. These rules in `deny` or `ask` stop the first form and not the others:

| Rule | Stops | Doesn't stop |
| :- | :- | :- |
| `Bash(curl *)` | `curl https://example.com` | `/usr/bin/curl https://example.com`, `sh -c 'curl https://example.com'` |
| `Bash(rm *)` | `rm -rf build/` | `/bin/rm -rf build/`, `bash -c 'rm -rf build/'` |
| `Bash(git push *)` | `git push origin main` | `git -C . push origin main`, `git -c push.default=current push origin main` |

Your other rules and the permission mode decide the commands in the last column. Like Bash rules, PowerShell rules aren't a security boundary.

For filesystem and network enforcement that doesn't depend on the command text, use [sandboxing](/docs/en/sandboxing). To inspect the full command text with your own logic before it runs, use a PreToolUse hook (section: Extend permissions with hooks).

#### Read-only commands

A built-in set of read-only Bash commands can run without a prompt on paths in your working directories. The set includes `ls`, `cat`, `echo`, `pwd`, `head`, `tail`, `grep`, `find`, `wc`, `which`, `diff`, `stat`, `du`, `cd`, and read-only forms of `git`.

To require a prompt for one of these commands, add an `ask` rule. In auto mode, these commands can also wait for the [classifier's review](/docs/en/permission-modes).

A redirect such as `ls > out.txt` adds a check on the target. See Redirections.

In Manual mode, commands from this set still prompt in cases such as these:

* **Paths outside your working directories**: most of these commands prompt.
* **Unquoted globs for commands with write-capable flags**: commands with write-capable or exec-capable flags, such as `find`, `sort`, `sed`, and `git`, prompt when an unquoted glob is present, because the glob could expand to a flag like `-delete`. Commands such as `ls *.ts` and `head src/*.py` run without a prompt despite the unquoted glob.
* **`docker` pointed at another daemon**: read-only forms of `docker` prompt when the command carries a flag that selects a different daemon, such as `-H`, `--context`, or Podman's `--url` and `--connection`.
* **`file` with path-opening flags**: `file` prompts when it passes `-m`/`--magic-file` or `-f`/`--files-from`, because those flags make `file` open the paths named in the flag's value.
* **`git` in another repository**: after an earlier `cd` into that repository, forms such as `git status` can prompt. This prompt requires Claude Code v2.1.325 or later. Adding the repository to `permissions.additionalDirectories` (section: Working directories) doesn't stop this prompt.
* **`ps` that could print environment variables**: `ps` prompts when one of its arguments could act as the `e` option, such as in `ps auxe` or `ps aux -e`, because that option prints process environment variables. `ps aux` and `ps -ef` run without a prompt. The check on dashed forms such as `ps aux -e` requires Claude Code v2.1.290 or later.
* **`which` with flags beyond lookup and display**: `which` prompts when it passes a flag such as `-i`/`--read-alias` or `--read-functions`. `which node` and `which -a node` run without a prompt.
* **Network paths on Windows**: a command whose arguments include a network (UNC) path, such as `\\server\share\file`, prompts because accessing a network path can send your Windows credentials to the host it names. The same check applies to [PowerShell tool](/docs/en/tools-reference) commands.
* **Writes to special shell variables**: a command that sets, unsets, or loops over certain special shell variables, such as `PATH` or `IFS`, prompts even when the rest of the command is read-only.
* **Commands the analysis can't parse**: when Claude Code can't fully parse a command, it asks for approval instead of treating the command as read-only. Commands longer than 10,000 characters always prompt because they exceed what the analysis parses.

A `cd` into a path inside your working directory or an additional directory (section: Working directories) is also read-only, and a compound command like `cd packages/api && ls` runs without a prompt when each part qualifies on its own. These combinations prompt even when each part is read-only:

* **`cd` with `git`**: prompts when the `cd` changes into a different directory, since running `git` in a new directory can execute that directory's hooks.
* **`cd` with a redirect**: prompts when Claude Code can't determine which directory the redirect target resolves against after the `cd` runs. A command whose only redirect target is `/dev/null`, such as `cd app; grep -r pattern . 2>/dev/null`, doesn't prompt, because `/dev/null` doesn't depend on the working directory.

> [!WARNING]
>
> Bash permission patterns that try to constrain command arguments are fragile. If you allow `Bash(curl http://github.com/*)`, the rule doesn't pre-approve some GitHub requests, for example:
>
> * Options before URL: `curl -X GET http://github.com/...`
> * Different protocol: `curl https://github.com/...`
> * Redirects: `curl -L http://short.example.com/xyz`, which redirects to GitHub
> * Variables: `URL=http://github.com && curl $URL`
>
> For more reliable URL filtering, consider:
>
> * **Restrict Bash network tools**: use deny rules to stop `curl`, `wget`, and similar commands, then use the WebFetch tool with `WebFetch(domain:github.com)` permission for allowed domains. A deny rule doesn't match the same program by path or inside `sh -c`, so pair it with the [sandbox network allowlist](/docs/en/sandbox-setup); see what a Bash rule doesn't match
> * **Use PreToolUse hooks**: implement a hook that validates URLs in Bash commands and blocks disallowed domains
> * **Add CLAUDE.md guidance**: describe your allowed curl patterns in `CLAUDE.md`. This shapes what Claude tries but doesn't enforce a boundary, so pair it with one of the options above
>
> Note that using WebFetch alone doesn't prevent network access. If Bash is allowed, Claude can still use `curl`, `wget`, or other tools to reach any URL.

#### Redirections

In the regular permission flow (section: How permissions interact with sandboxing), when a command that Claude Code can analyze (section: Read-only commands) redirects output or input, Claude Code checks the redirect target:

* **Output redirects**: for `> file`, `>> file`, or `2> file`, the check covers your `Edit` allow and deny rules, [protected paths](/docs/en/permission-modes), and the working directories. A rule such as `Bash(git commit *)` allows the command, not the target. A target that starts with `~` or contains a glob character needs your approval.
* **Input redirects**: for `< file`, the check covers your `Read` allow and deny rules and the working directories. A target outside the working directories needs your approval unless an allow rule covers it. A target that contains a glob pattern, or a relative path that follows a `cd` in the same command, needs your approval even when an allow rule covers it. Claude Code checks input targets in v2.1.257 and later.

Targets with no file behind them aren't checked: `/dev/null`, file-descriptor forms such as `2>&1` and `<&3`, and here-docs and here-strings.

In the regular permission flow, Claude Code also checks the files a `tee` command writes, including in a pipeline such as `make | tee build.log`. The check covers your `Edit` allow and deny rules, [protected paths](/docs/en/permission-modes), and the working directories. An allow rule such as `Bash(tee *)` doesn't cover a destination outside the working directories. Claude Code checks `tee` targets in v2.1.269 and later.

### PowerShell

PowerShell permission rules use the same shape as Bash rules (section: Wildcard patterns), and a bare `PowerShell` or `PowerShell(*)` matches every command. This configuration allows `Get-ChildItem` and `git commit` commands while blocking `Remove-Item`:

```json theme={null}
{
  "permissions": {
    "allow": [
      "PowerShell(Get-ChildItem *)",
      "PowerShell(git commit *)"
    ],
    "deny": [
      "PowerShell(Remove-Item *)"
    ]
  }
}
```

Common aliases are canonicalized before matching. A rule written for the cmdlet name also matches those aliases, so `PowerShell(Get-ChildItem *)` matches `gci`, `ls`, and `dir` as well. Matching is case-insensitive.

Claude Code parses the PowerShell AST and checks each command in a compound command independently. Pipeline operators `|`, statement separators `;`, and on PowerShell 7+ the chain operators `&&` and `||` split a compound command into subcommands. Every subcommand must be allowed for the compound command to run without a prompt, for example by matching an allow rule.

### Read and Edit

To block Claude's file tools from reading a file or directory, add a `Read` deny rule for its path, such as `Read(./.env)` or `Read(./secrets/**)`; [Exclude sensitive files](/docs/en/settings-reference) has a paste-ready example. If your project has a `.claudeignore` file, it has no effect, so move its entries into `Read` deny rules.

#### What `Read` and `Edit` rules cover

`Edit` rules apply to all built-in tools that edit files. Claude makes a best-effort attempt to apply `Read(path)` deny rules to all built-in tools that read files like Grep and Glob. It makes the same attempt to apply `Read(path)` deny rules to `@file` mentions in your prompts and to the selection and open-file context that a connected [IDE](/docs/en/vs-code-settings) shares with Claude.

A `Read(path)` deny rule also applies to image paths you paste in the terminal and directories you @-mention:

* **Image path**: when you paste an image's path or drag an image file into your prompt in the terminal and the rule matches that path, Claude Code doesn't attach the image. If the paste holds no other image, the path stays in your prompt as text.
* **Directory**: the [listing Claude receives](/docs/en/common-workflows) leaves out the file and directory names the rule matches.

Claude Code checks pasted image paths and directory listings in v2.1.290 and later.

A `Read` deny rule also blocks the [Edit and Write tools](/docs/en/errors) on the same path, including creating a new file there. NotebookEdit isn't covered, so add an `Edit` deny rule for paths no tool may change. For the Write tool, the check requires Claude Code v2.1.228 or later.

> [!WARNING]
>
> Read and Edit deny rules apply to Claude's built-in file tools. In a Bash command Claude Code can analyze (section: Read-only commands), they can also apply to redirection (section: Redirections) targets and file commands it recognizes, such as `cat`, `head`, `tail`, `sed`, and `tee`.
>
> In Bash, some commands can still read or change a denied file. For example:
>
> * A command that reads files without naming them, such as `grep -r pattern .` run from the directory that holds the file
> * A subprocess that reads or writes files indirectly, like a Python or Node script that opens files itself
>
> To add operating system limits on sandboxed shell commands, [enable the sandbox](/docs/en/sandbox-setup) and [turn off the unsandboxed retry](/docs/en/sandbox-setup).

#### Limit file access through MCP servers

Read and Edit rules don't cover files that an [MCP server](/docs/en/mcp) opens itself. To limit which files Claude can reach through a server, use these controls:

* **Deny MCP file tools**: add a deny rule for each one. For a tool named `read_file`, deny `mcp__*__read_file` to block it on every server. A rule that names the server (section: MCP) stops matching if someone renames the server.
* **Deny resource reads**: a server can also offer files as [resources](/docs/en/mcp). Deny `ReadMcpResourceTool`, which Claude uses to read them and the supporting files of MCP skills.
* **Check the path in each call**: use a [PreToolUse command hook](/docs/en/hooks) to block calls whose path resolves to one you've denied. Set `"onFailure": "block"` so that a [failed hook](/docs/en/hooks) blocks the call too. A call that reaches the file without naming it, such as a search of a whole folder, still runs.

#### `Write(path)`, `Glob(path)`, and `Grep(path)` rules don't match

Claude Code checks file permissions against `Edit(path)` and `Read(path)` rules. It accepts a rule with a path other than `*` for one of the tools below but doesn't match a read, search, or edit against it. A `Grep(docs/**)` deny rule doesn't stop Grep from searching `docs`. Write the `Edit` or `Read` rule in its place:

* **`Write`, `NotebookEdit`, or legacy `MultiEdit`**: use `Edit(docs/**)` in place of `Write(docs/**)`.
* **`Glob` or `Grep`**: use `Read(docs/**)` in place of `Grep(docs/**)`. As an ask rule, `Read(docs/**)` prompts when Claude calls Grep or Glob on a matching path, but not when a search of a working directory above it returns matching files.

To match every use of one of these tools regardless of path, write only the tool name (section: Match all uses of a tool).

#### How path patterns match

For Claude's file tools, Read and Edit rules both use [gitignore](https://git-scm.com/docs/gitignore) pattern syntax with four distinct pattern types:

| Pattern | Meaning | Example | Matches |
| - | - | - | - |
| `//path` | Absolute path from filesystem root | `Read(//Users/alice/secrets/**)` | `/Users/alice/secrets/**` |
| `~/path` | Path from home directory | `Read(~/Documents/*.pdf)` | `/Users/alice/Documents/*.pdf` |
| `/path` | Path relative to the settings source | `Edit(/src/**/*.ts)` | `<primary working directory>/src/**/*.ts` in project settings |
| `path` or `./path` | Path relative to current directory | `Read(*.env)` | `<cwd>/*.env` |

> [!WARNING]
>
> A pattern like `/Users/alice/file` isn't an absolute path. The single leading slash anchors at the settings source, not the filesystem root. Use `//Users/alice/file` for absolute paths.

##### Where a pattern anchors

A `/path` pattern anchors at a directory associated with the settings source that defines it, so the same rule matches different locations depending on where you put it:

| Rule defined in | `/path` resolves to |
| :- | :- |
| Project settings at `.claude/settings.json` | `<primary working directory>/path` |
| Local settings at `.claude/settings.local.json` | `<primary working directory>/path` |
| User settings at `~/.claude/settings.json` | `~/.claude/path` |
| A file passed with `--settings <file>` | `<directory of file>/path` |
| CLI flags or session rules | `<primary working directory>/path` |

A rule you add through `/permissions` follows the row for the settings file you save it to.

Local settings rules anchor at the session's primary working directory (section: Working directories), not at the repository root where Claude Code stores the file (section: Permission system). In a session started at the repository root, the two directories are the same; in a [worktree](/docs/en/worktrees) session, a shared rule such as `Edit(/src/**)` matches that worktree's own `src/` directory.

A deny rule such as `Read(/secrets/**)` in user settings blocks `~/.claude/secrets/**`, not a `secrets` directory in your project. To write a rule in user settings that applies inside every project, use a `//` absolute path or a `~/` home-relative path instead.

On Windows, paths are normalized to POSIX form before matching. `C:\Users\alice` becomes `/c/Users/alice`, so use `//c/**/.env` to match `.env` files anywhere on that drive. To match across all drives, use `//**/.env`.

Examples:

* `Edit(/docs/**)`: edits in `<primary working directory>/docs/`, not `/docs/` or `<primary working directory>/.claude/docs/`
* `Read(~/.zshrc)`: reads your home directory's `.zshrc`
* `Edit(//tmp/scratch.txt)`: edits the absolute path `/tmp/scratch.txt`
* `Read(src/**)`: as an allow rule, reads from `<current-directory>/src/` only; as a deny or ask rule, matches a `src` directory at any depth under the current directory

##### How deep a pattern matches

Bare filenames follow gitignore semantics and match at any depth, so `Read(.env)` and `Read(**/.env)` are equivalent:

| Deny rule | Blocks | Does not block |
| - | - | - |
| `Read(.env)` or `Read(**/.env)` | any `.env` at or under a directory the rule anchors at, such as the current directory. On Claude Code v2.1.325 or later, anchors include the directory you started in and each additional directory (section: Working directories) | `.env` anywhere else, such as in another project or above the directory you started in |
| `Read(//**/.env)` | any `.env` anywhere on the filesystem | nothing; the rule is anchored at the filesystem root |

A relative pattern with one directory before `/**`, such as `src/**`, matches deeper in a deny or ask rule than in an allow rule:

* **Allow rules**: `Edit(src/**)` matches only `<cwd>/src` and the files under it. To allow a directory name at any depth, write `Edit(**/src/**)`.
* **Deny and ask rules**: `Read(secrets/**)` matches a directory named `secrets` at any depth under the current directory, so the rule also applies to nested copies.

Every other pattern shape matches at the same depth in every rule type: `Edit(/src/**)` and `Edit(src/components/**)` match only at their anchored location, while `Edit(**/src/**)` matches at any depth.

The following example shows each pattern shape against a project with a top-level `src/` directory and a nested copy under `vendor/`:

```text theme={null}
<current-directory>/
├── src/
│   └── app.ts
└── vendor/
    └── pkg/
        └── src/
            └── lib.js
```

| Rule | Matches `src/app.ts` | Matches `vendor/pkg/src/lib.js` |
| :- | :- | :- |
| `Edit(src/**)` as an allow rule | Yes | No |
| `Edit(src/**)` as a deny or ask rule | Yes | Yes |
| `Edit(/src/**)` in any rule type | Yes | No |
| `Edit(**/src/**)` in any rule type | Yes | Yes |

> [!NOTE]
>
> In gitignore patterns, `*` matches within a single path segment and can appear at any position in the pattern, while `**` matches across directories. A pattern that matches a directory also matches the files under it, so an `Edit(src/*)` rule matches `src/deep/` and `src/deep/a.ts`.

#### Special characters and `!` negation

Claude Code reads the paths you write as gitignore patterns:

* **Parentheses**: `Edit(./Finance (2024)/**)` matches the `Finance (2024)` folder as spelled.
* **Unusable patterns**: an allow rule whose path isn't usable as a gitignore pattern doesn't approve anything.

A deny or ask pattern that starts with `!` is a gitignore negation. It carves the paths it matches out of the `path` or `./path` rules listed before it. In one settings file's `deny` list, `Read(*.env)` followed by `Read(!sample.env)` blocks every file whose name ends in `.env` at any depth, except files named `sample.env`. A `!` rule listed first carves nothing out.

The carve-out reaches only rules from the same source. A `Read(!.env)` in project settings or in `--disallowedTools` doesn't cancel a `Read(./.env)` deny from managed settings or any other settings file.

Two limits narrow what a `!` pattern can carve out:

* Claude Code reads a `!` pattern relative to the current directory even when `/`, `~/`, or `//` follows the `!`, so the pattern can't reach a rule anchored with one of those prefixes. `Read(!~/notes/public/**)` carves nothing out of `Read(~/notes/**)`.
* A carve-out can't reopen a file inside a directory that a rule blocks as a whole. With `Read(secrets/**)` and `Read(!secrets/public/**)`, Claude Code still blocks `secrets/public` along with the rest of `secrets`.

#### Symlinks

When a file path Claude requests goes through a symlink, the permission check covers two paths: the one Claude requested and the file it resolves to. This applies to symbolic links on macOS, Linux, and Windows, and to directory junctions on Windows.

##### How rules match a symlinked path

Allow and deny rules treat the requested path and the file it resolves to differently:

* **Allow rules**: apply only when both the requested path and the file it resolves to match. A read through a symlink inside an allowed directory that points outside it doesn't match the rule.
* **Deny rules**: apply when either the requested path or the file it resolves to matches. A symlink that points to a denied file is itself denied. For example, with `Read(./project/**)` allowed and `Read(~/.ssh/**)` denied, a symlink at `./project/key` pointing to `~/.ssh/id_rsa` is blocked: the target fails the allow rule and matches the deny rule.

On macOS and Linux, a deny or ask rule written through a symlinked directory with a `//`, `~/`, or `/` pattern also applies at the directory's real location. For example, on macOS, where `/etc` resolves to `/private/etc`, `Read(//etc/**)` blocks `/private/etc/hosts` too. Before v2.1.268, a deny or ask rule written through a symlinked directory didn't apply to a path given by its real location.

Grep and Glob search the directory the `path` argument resolves to. Claude Code applies `Read` deny rules to that directory.

##### Attachments through a symlink

A `Read` deny rule also covers these attachments, matching each one on either the named path or the file it resolves to. Claude Code leaves an attachment out of the conversation when a rule matches it:

* **`@`-mentions**: a file or directory you mention in your prompt. A refused file leaves nothing in the conversation, and a directory's listing (section: Read and Edit) leaves out the names a rule covers.
* **Pasted images**: an image whose path you paste or drag into the prompt in the terminal
* **Changed files**: a file Claude Code re-reads after it changes on disk
* **IDE context**: the selection and open-file context a connected IDE shares with a terminal session

With [`permissions.blockReadsOutsideWorkingDirectories`](/docs/en/settings-reference) on, or in a [`--restricted`](/docs/en/cli-reference) session, these attachments are also left out when they come from a path where that setting or flag refuses Claude's file reads.

This line in place of a file you `@`-mentioned means Claude Code couldn't work out where the path leads, for example because its symlinks form a loop:

```text theme={null}
Referenced <path> (not read: could not be examined)
```

Claude is told to read the path with its file tools instead, which can succeed when Claude Code only ran out of time to examine the path.

When the path's symlinks don't resolve, that read is [refused](/docs/en/errors) too, so fix the link on disk or `@`-mention the file by a path that resolves.

##### Writes through a symlink

If the path Claude asks to edit or write is itself a symlink, the Edit and Write tools [refuse the write and direct Claude to the link's target](/docs/en/errors).

A write can still pass through a symlink when a directory on the way to the file is a symlink, or when a Bash or PowerShell command does the writing. For those writes, what happens depends on where the file the write resolves to sits relative to your working directories and the [protected paths](/docs/en/permission-modes):

* **Resolves outside the working directories**: when the requested path is inside your working directories and the file it resolves to isn't, the write isn't auto-approved in [`acceptEdits` mode](/docs/en/permission-modes). In [auto mode](/docs/en/permission-modes), unless an allow rule approves the write, you're prompted for it instead of the classifier deciding. The prompt names the path the write resolves to.
* **Resolves to a protected path that the requested path doesn't name**: the [protected paths table](/docs/en/permission-modes) gives the outcome for each permission mode, except that where the table routes the write to the classifier, this write prompts you instead.

##### Paths that can't be resolved or that change

When Claude Code can't determine where a path leads on disk, for example because symlinks on it form a loop, the Read, Edit, and Write tools [refuse the operation](/docs/en/errors).

When a tool then opens the approved file, it [confirms that the path still resolves to the location the permission check approved](/docs/en/errors).

#### Network paths

When Claude's file-reading tools, such as Read, Grep, and Glob, read from a network path, the read gets its own permission check. A network path is one that can reach another computer: on Windows, a UNC path such as `\\server\share\file`, and on macOS and Linux, a `/net` automount path such as `/net/fileserver/notes.txt`. Looking up such a path can contact the host it names, and on Windows that contact can send the host your credentials. Shell commands have their own check: in Manual mode, a read-only Bash or PowerShell command whose arguments include a UNC path still prompts on Windows (section: Read-only commands).

In Claude Code v2.1.292 and later, each of these leaves the prompt in place:

* **Allow rules**: a rule doesn't pre-approve the read, including a rule for the whole tool, such as `Read`
* **PreToolUse hooks**: a hook (section: Extend permissions with hooks) that returns `"allow"` doesn't skip the prompt
* **Auto mode**: the prompt comes to you, and the [classifier](/docs/en/permission-modes) doesn't decide the read

In `dontAsk` mode, Claude Code denies the read instead of prompting. In `bypassPermissions` mode, and in interactive terminal sessions in plan mode with [bypass permissions](/docs/en/permission-modes) available, the read can run without this prompt.

To read files on a network share without this prompt, give the share a local path first:

* **Windows**: map the share to a drive letter and pass the drive with `--add-dir` when you launch Claude Code, as Working directories describes. For a share mapped to `Z:`, run `claude --add-dir Z:\` in PowerShell.
* **macOS and Linux**: mount the share at a local path, such as a directory under `/mnt` or `/Volumes`, and read the files from there, as [Working directory is a network path](/docs/en/errors) describes

### WebFetch

WebFetch rules use a `domain:` prefix and match against the hostname of the requested URL. Matching is case-insensitive, supports `*` wildcards, and strips a trailing `.` from both the rule and the hostname so `example.com.` and `example.com` are treated the same.

* `WebFetch(domain:example.com)` matches requests to `example.com` only. To also cover subdomains such as `api.example.com`, add a `WebFetch(domain:*.example.com)` rule
* `WebFetch(domain:*.example.com)` matches any subdomain at any depth, such as `api.example.com` or `a.b.example.com`, but not `example.com` itself
* `WebFetch(domain:*)` matches every domain. It isn't the same as a bare `WebFetch` rule; see Allow or deny every fetch

In any position other than a leading `*.` or a bare `*`, the wildcard matches only the text between two dots. `WebFetch(domain:example.*)` matches `example.org`, where `*` becomes `org`, but not `example.evil.com`, where `*` would have to become `evil.com` and cross a dot.

Wildcards in `WebFetch` rules require Claude Code v2.1.172 or later to match fetches.

#### Allow or deny every fetch

A bare `WebFetch` rule is the tool name with no `domain:` part, such as `"deny": ["WebFetch"]`. Both it and `WebFetch(domain:*)` cover every URL, but Claude Code applies them differently. Only the `domain:` form in your settings also adds its domain to the sandbox's [allowed or denied domain list](/docs/en/settings-reference).

Each row shows what a rule does in the `allow` list and in the `deny` list:

| Rule | In `allow` | In `deny` |
| :- | :- | :- |
| `WebFetch` | Claude fetches without a permission prompt. Doesn't change which hosts sandboxed commands can reach. | Claude Code removes the `WebFetch` tool. Doesn't change which hosts sandboxed commands can reach. |
| `WebFetch(domain:*)` | Claude fetches without a permission prompt, and sandboxed commands can reach any host that your [sandbox settings](/docs/en/sandbox-reference) don't refuse. | Claude Code keeps the tool and refuses each fetch, and sandboxed commands can't reach any host. |

The two forms also differ on reads of [artifacts](/docs/en/artifacts), the pages the Artifact tool publishes on claude.ai. A bare `WebFetch` deny or ask rule doesn't apply to Artifact tool reads. A `domain:` rule covering `claude.ai` or the `*.claudeusercontent.com` content host, such as `WebFetch(domain:claude.ai)` or `WebFetch(domain:*)`, denies each read or prompts before it.

When a rule blocks a read, the denial names the rule. Before v2.1.268, a bare `WebFetch` deny rule blocked every artifact read, and a bare ask rule prompted before each one.

To let Claude fetch freely while keeping the sandbox allowlist as it is, use the bare form. This `settings.json` does that:

```json theme={null}
{
  "permissions": {
    "allow": ["WebFetch"]
  }
}
```

When you ask Claude to fetch a page, it fetches without a prompt. When you ask it to run a [sandboxed](/docs/en/sandboxing) `curl` against a host outside the sandbox allowlist, Claude Code still prompts you for that host, because the bare rule didn't add the host to the allowlist.

In [auto mode](/docs/en/permission-modes), Claude instead names the host in the command's [per-command allowed domains](/docs/en/sandbox-reference) for the classifier to review.

### MCP

To match every tool from an MCP server, write `mcp__<server>__*`. To match one tool, write its full name, `mcp__<server>__<tool>`.

* `mcp__puppeteer` matches any tool provided by the `puppeteer` server
* `mcp__puppeteer__*` uses wildcard syntax and also matches all tools from the `puppeteer` server
* `mcp__puppeteer__puppeteer_navigate` matches the `puppeteer_navigate` tool provided by the `puppeteer` server

Write allow rules for MCP tools without a specifier (section: Use specifiers for fine-grained control), which a [permission update](/docs/en/hooks) calls `ruleContent`. If you add one to allow only some of a tool's calls, the rule doesn't match any call. To block some calls instead, see Match by input parameter.

For `<server>`, write the server's name the way it appears in that server's tool names. These examples show the rule to write for a name with special characters, a server from a plugin, and a name that contains `__` or ends in `_`:

* **Names with characters such as `.` or spaces**: those characters become `_`, so for a server you configured as `my.server`, write `mcp__my_server__*`
* **Servers that a plugin provides**: `<server>` takes the [plugin-scoped form](/docs/en/mcp), so for the `database-tools` server in a plugin named `my-plugin`, write `mcp__plugin_my-plugin_database-tools__*`
* **A `<server>` that contains `__` or ends in `_`**: write the wildcard form, `mcp__<server>__*`, with the whole name. For a server named `reports__v2`, write `mcp__reports__v2__*`. The bare `mcp__reports__v2` and the shorter `mcp__reports` don't match its tools as allow rules, because Claude Code reads both as rules for a server named `reports`.

  As a deny or ask rule, though, each of those two names also covers every tool of the `reports__v2` server. To cover a server named `reports` alone, write one rule per tool in the `mcp__reports__<tool>` form, or rename one of the servers.

If your organization has set a [claude.ai connector](/docs/en/mcp) tool to `ask` and that setting reaches Claude Code in your session, allow rules for that tool don't take effect. Claude Code prompts each time Claude calls that tool, even in `auto` and `bypassPermissions` modes. In `dontAsk` mode, or a `-p` run with nothing to answer the prompt, Claude Code denies the call instead.

Tools from connectors Claude Code fetches itself appear as `mcp__claude_ai_<server>__<tool>`.

In a [Cowork](https://claude.com/docs/cowork/overview) session in the Claude Desktop app, Claude runs shell commands through Cowork's `mcp__workspace__bash` tool rather than the built-in `Bash` tool, and Cowork likewise provides `mcp__workspace__web_fetch` for web fetches. Claude Code also applies deny rules that name the whole `Bash` or `WebFetch` tool to these Cowork tools, so a managed `Bash` deny rule stops Claude from running shell commands in Cowork. When Claude Code blocks such a call, the message names the Cowork tool: `Permission to use mcp__workspace__bash has been denied.` Allow rules don't carry over: Claude Code never applies a `Bash` allow rule to `mcp__workspace__bash`.

### Agent (subagents)

Use `Agent(AgentName)` deny rules to control which [subagents](/docs/en/sub-agents) Claude can use:

* `Agent(Explore)` matches the Explore subagent
* `Agent(Plan)` matches the Plan subagent
* `Agent(my-custom-agent)` matches a custom subagent named `my-custom-agent`

To stop Claude from starting a subagent with the [Agent tool](/docs/en/tools-reference), add that subagent's rule to the `deny` array in your settings or pass it with the `--disallowedTools` CLI flag.

This example denies the Explore subagent:

```json theme={null}
{
  "permissions": {
    "deny": ["Agent(Explore)"]
  }
}
```

### Cd

`Cd` rules control which directories the [`/cd` command](/docs/en/commands) can move the session to. `Cd` is not a model-invocable tool: Claude can't call it, and the rules apply only when you run `/cd` yourself.

A bare `Cd` deny rule disables `/cd` entirely. A `Cd(<path-pattern>)` deny rule blocks matching targets. Deny rules check every spelling of the target, including each symlink hop it resolves through, so a rule written for one path also blocks targets that resolve to it.

Adding any `Cd` allow rule switches `/cd` to allowlist mode: the resolved target directory must match one of your allow rules, or `/cd` refuses. With no `Cd` rules configured, `/cd` keeps its default behavior and prompts you to trust an unfamiliar directory.

Path patterns share the `//`, `~/`, and `/` anchors from Read and Edit rules, but matching is anchored to the whole directory path rather than gitignore-style. `*` matches exactly one path segment and `**` matches across segments. A trailing `/**` also matches its named root.

| Rule | Matches | Does not match |
| - | - | - |
| `Cd(~/code/*)` | `~/code/app` | `~/code/app/src`, `~/code` |
| `Cd(~/code/**)` | `~/code` and any directory under it | directories outside `~/code` |
| `Cd(**/node_modules)` | any `node_modules` directory at any depth under the current directory | `node_modules/pkg` |

## Extend permissions with hooks

[Claude Code hooks](/docs/en/hooks-guide) let you register custom shell commands that evaluate permissions at runtime. PreToolUse hooks run before the permission prompt. The hook output can deny the tool call, force a prompt, or skip the prompt to let the call proceed. [`EndConversation`](/docs/en/tools-reference) calls skip PreToolUse hooks.

### Precedence among rules, hooks, and mods

PreToolUse hook decisions don't bypass permission rules. Claude Code evaluates deny and ask rules regardless of what a PreToolUse hook returns: a matching deny rule blocks the call, and a matching ask rule still prompts even when the hook returned `"allow"` or `"ask"`. This preserves the deny-first precedence described in Manage permissions, including deny rules set in managed settings.

That precedence covers hooks in settings files and in a plugin's `hooks/hooks.json`. A [mod](/docs/en/plugins/mods/overview) you install that handles the [`tool.check`](/docs/en/plugins/mods/events) event answers after the `PreToolUse` hooks have run. With [managed settings](/docs/en/settings) or a [`managed-mcp.json` file](/docs/en/managed-mcp), or a Team or Enterprise [`/login`](/docs/en/authentication) as the session's credential, the [built-in guard](/docs/en/plugins/mods/admin) loads by default. These outcomes then hold by default when Claude's call is approved by a mod that isn't [your organization's](/docs/en/plugins/mods/admin):

* A call that a deny rule refuses stays refused.
* A call that an ask rule would prompt for still prompts you.
* A call that a `PreToolUse` hook or [`permissions.blockReadsOutsideWorkingDirectories`](/docs/en/settings-reference) would prompt for still prompts you.
* A call that a `PreToolUse` hook blocked stays blocked, whichever settings file the hook comes from.
* A call that your [`--permission-prompt-tool`](/docs/en/cli-reference) or Agent SDK [`canUseTool` callback](/docs/en/agent-sdk/user-input) would be asked about is still put to that tool or callback.

Your setup might lack managed settings, a `managed-mcp.json` file, and a Team or Enterprise `/login` as the session's credential. In that setup, the mod can approve a call that a `PreToolUse` hook blocked, and some calls that a deny rule refuses. A session that runs on an API key or a long-lived [`CLAUDE_CODE_OAUTH_TOKEN`](/docs/en/authentication) instead isn't using that login, even when that login is stored.

In that setup, a call the mod approves can skip the prompt from an ask rule, a `PreToolUse` hook, or `permissions.blockReadsOutsideWorkingDirectories`. It can also skip your `--permission-prompt-tool` or `canUseTool` callback. Auto mode, plan mode, and `dontAsk` mode each add an outcome of their own in that setup:

* **[Auto mode](/docs/en/permission-modes)**: a call the mod approves can run without a classifier check.
* **Plan mode (section: Hook approvals in plan mode)**: the mod can't approve a call that isn't read-only, such as a file edit or a shell command that writes.
* **[`dontAsk` mode](/docs/en/permission-modes)**: the mod can approve a call that nothing but the mode would deny.

See [Decide whether to trust a mod](/docs/en/plugins/mods/overview), or [Manage mods for your organization](/docs/en/plugins/mods/admin) if you deploy managed settings.

Don't rely on a permission rule to stop a [tool call a mod makes itself](/docs/en/plugins/mods/reference).

For a [tool that requires user interaction](/docs/en/permission-modes), such as `AskUserQuestion` or an MCP tool marked `requiresUserInteraction`, a mod's `tool.check` approval doesn't skip the prompt. Requires Claude Code v2.1.292 or later. MCP tools marked [`requiresUserInteraction`](/docs/en/mcp) also still prompt when a hook returns `"allow"`, as do reads from network paths and connector tools [your organization set to `ask`](/docs/en/mcp) in sessions where that setting reaches Claude Code.

A blocking hook also takes precedence over allow rules. A hook that exits with code 2 stops the tool call before permission rules are evaluated, so the block applies even when an allow rule would otherwise let the call proceed. To run all Bash commands without prompts except for a few you want blocked, add `"Bash"` to your allow list and register a PreToolUse hook that rejects those specific commands. See [Block edits to protected files](/docs/en/hooks-guide) for a hook script you can adapt.

### Hook approvals in plan mode

In [plan mode](/docs/en/permission-modes), apart from `ExitPlanMode`, your `PreToolUse` hook's `"allow"` has no effect on a file edit or another call that isn't read-only. You get the same prompt, block, or approval the call would get with no hook, and Claude Code still applies any `updatedInput` the hook returns. If the hook answers [`ExitPlanMode`](/docs/en/hooks) with `"allow"` and `updatedInput`, that tool still runs without a prompt.

In plan mode, a mod that handles `tool.check` also can't approve a file edit or another call that isn't read-only, though it can still block such a call. To lift this limit on hook and mod approvals, [approve the plan](/docs/en/permission-modes) or switch to another permission mode.

### Hook approvals in auto mode

In [auto mode](/docs/en/permission-modes), Claude Code ignores an `"allow"` from a `PreToolUse` or `PermissionRequest` hook in a skill, command, or subagent. These hooks can still deny a call, and an [`"allow"` with `updatedInput`](/docs/en/hooks) still works for `AskUserQuestion` and `ExitPlanMode`. This limit requires Claude Code v2.1.345 or later.

To lift this limit for a hook you trust, move the hook to a [settings file](/docs/en/hooks). If your organization blocks your own hooks, ask an administrator to add the hook to managed settings.

> [!WARNING]
>
> After the move, the hook runs on matching calls whether or not its skill, command, or subagent is active, and a call that it allows can skip the [classifier](/docs/en/permission-modes).

## Working directories

By default, Claude has access to files in the directory where you launched it. That directory is the session's primary working directory until you move the session with `/cd` (section: Move the session to another directory). You can extend this access:

* **During startup**: use `--add-dir <path>` CLI argument
* **During session**: use `/add-dir` command
* **Persistent configuration**: add to `additionalDirectories` in [settings files](/docs/en/settings)

Files in additional directories follow the same permission rules as the original working directory: they become readable without prompts apart from the network path (section: Network paths) check, and file editing permissions follow the current permission mode.

You can't add most [network paths](/docs/en/errors), such as the UNC share `\\server\share`, as working directories, because looking one up can contact the host it names. On Windows, map the share to a drive letter instead and pass the drive with `--add-dir` at launch.

> [!NOTE]
>
> If you use `claude --add-dir` or `/add-dir` in an interactive terminal session to add a folder your workspace trust (section: Project allow rules and workspace trust) doesn't cover, Claude Code asks you to trust it first. Requires Claude Code v2.1.326 or later.

In background sessions on macOS, the session host requests access to protected folders such as `~/Desktop`, `~/Documents`, and `~/Downloads` separately from your terminal when Claude needs to read or write files there; if reads there fail with `Operation not permitted`, see [how to grant folder access to background sessions](/docs/en/agent-view).

### Block file-tool reads and writes outside the working directories

To make Claude's file tools refuse paths outside the working directories in every permission mode, including `bypassPermissions`, set one or both of these keys to `true`:

* **[`permissions.blockReadsOutsideWorkingDirectories`](/docs/en/settings-reference)**: the file tools refuse reads there, apart from files Claude Code itself needs. The key doesn't limit which files an MCP server opens (section: Limit file access through MCP servers).
* **[`permissions.blockWritesOutsideWorkingDirectories`](/docs/en/settings-reference)**: the `Write`, `Edit`, and `NotebookEdit` tools refuse writes there, apart from some of Claude Code's own files such as plan files. The key doesn't limit shell commands, MCP tools, or the programs hooks run, so use [sandboxing](/docs/en/sandboxing) to limit where shell commands write. Requires Claude Code v2.1.314 or later.

To keep one outside directory reachable while either key is `true`, [add it as a working directory](/docs/en/settings-reference).

### Move the session to another directory

To move the session to a different primary working directory, rather than adding a directory (section: Working directories) alongside the current one, run `/cd <path>`. Claude Code keeps the conversation, loads the new directory's `CLAUDE.md`, and prompts you to trust the workspace (section: Project allow rules and workspace trust) if you haven't worked in it before. Afterward, Claude Code [finds the moved session](/docs/en/sessions) when you run `--resume` from the new directory.

As soon as you move, Claude Code applies the new directory's project configuration:

* Its project settings, including their permission rules and [hooks](/docs/en/hooks)
* Its [`.mcp.json` servers](/docs/en/mcp), subject to the same [server approval](/docs/en/mcp) as at startup, and the [local-scope](/docs/en/mcp) MCP servers you registered in it
* The [plugins](/docs/en/plugins/overview) its settings enable, apart from [ones that need an install](/docs/en/plugins/loading)
* Its [skills](/docs/en/skills) and [subagents](/docs/en/sub-agents)
* Its [`env`](/docs/en/settings-reference) values, applied on top of the environment variables from the previous directory's settings, which stay in effect

Claude Code also disconnects the previous directory's project and [local-scope](/docs/en/mcp) MCP servers, and the servers of [plugins](/docs/en/mcp) that are no longer enabled after the move. It replaces the previous directory's additional directories (section: Working directories) with the new directory's, and keeps the directories you added for this session with `--add-dir` or `/add-dir`.

When the new directory isn't trusted yet, Claude Code lists in the trust prompt the allow rules, additional directories, hooks, and helper commands the directory's settings would activate, so you can review them before you accept. If you decline, the session stays where it is. Before v2.1.246, `/cd` didn't apply the new directory's settings, hooks, MCP servers, or skills until you resumed the session, and its trust prompt didn't list what the directory's settings would activate.

Restrict or disable `/cd` targets with `Cd` permission rules.

### Additional directories grant file access, not configuration

Adding a directory extends where Claude can read and edit files. It doesn't make that directory a full configuration root: most `.claude/` configuration is not discovered from additional directories, though a few types are loaded as exceptions.

These exceptions apply to directories added with the `--add-dir` flag or the `/add-dir` command, including directories the Agent SDK adds through the flag. To load skills, commands, and subagents from a `permissions.additionalDirectories` entry, list the directory in `.claude/settings.local.json` on Claude Code v2.1.349 or later.

The Agent SDK's [`additionalDirectories`](/docs/en/agent-sdk/typescript) option in TypeScript and [`add_dirs`](/docs/en/agent-sdk/python) option in Python receive the exceptions too, even though the TypeScript option shares its name with the settings key. The SDK passes each entry to Claude Code as `--add-dir`, so those directories behave like flag-added directories. Skills, commands, and subagents from any flag-added directory load through the `project` [setting source](/docs/en/agent-sdk/claude-code-features), so they don't load when you exclude that source with [`--setting-sources`](/docs/en/cli-reference) on the CLI or `settingSources` in the SDK, and [bare mode](/docs/en/headless) skips the commands and subagents among them.

The following configuration types are loaded from `--add-dir` directories:

| Configuration | Loaded from `--add-dir` |
| :- | :- |
| [Skills](/docs/en/skills) in `.claude/skills/` | Yes, with live reload |
| [Command files](/docs/en/skills) in `.claude/commands/` | Yes, without live reload. When the added directory and your project both define a command with the same name, Claude Code runs your project's command |
| [Subagents](/docs/en/sub-agents) in `.claude/agents/` | Yes, without live reload |
| [Settings](/docs/en/settings) in `.claude/settings.json` and `.claude/settings.local.json` | `enabledPlugins` and [`extraKnownMarketplaces`](/docs/en/settings-reference) keys only. For when Claude Code skips them, see [Enabled in an `--add-dir` directory but not loaded](/docs/en/plugins/loading) |
| [CLAUDE.md](/docs/en/memory) files, `.claude/rules/`, and `CLAUDE.local.md` | Only when `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1` is set. `CLAUDE.local.md` additionally requires the `local` setting source, which is enabled by default |

To load the skills, commands, and subagents from a subdirectory of your primary working directory (section: Working directories) mid-session, run `/add-dir` with that subdirectory's path. Claude Code loads them for the rest of the session without adding a working directory. This requires Claude Code v2.1.257 or later.

#### Load skills from a directory listed in `settings.local.json`

You can load skills, commands, and subagents from a directory you list in `.claude/settings.local.json` when the directory is outside your other working directories. You need Claude Code v2.1.349 or later.

If your project isn't in a Git repository, or Git has ever tracked `.claude/settings.local.json`, pass the directory with the `--add-dir` flag. Otherwise, list the directory, then trust it and your project:

1. List the directory under `permissions.additionalDirectories` in your project's `.claude/settings.local.json` file. Skip this step if you saved the directory in this project with **Yes, and remember this directory** in `/add-dir`.
2. Start Claude Code in the listed directory and accept the trust dialog (section: Project allow rules and workspace trust) if it appears.
3. Start Claude Code in your project. If the trust dialog appears, accept it, then restart Claude Code.

#### Where output styles, hooks, and local settings load from

Claude Code discovers output styles from the current working directory and its parents, your user directory at `~/.claude/`, and managed settings. Hooks and other `.claude/settings.json` keys load from the current working directory's `.claude/` folder with no parent-directory fallback, alongside your user `~/.claude/settings.json` and managed settings.

`.claude/settings.local.json` loads from the git repository root instead, even when you start Claude Code in a subdirectory, except where Claude Code [doesn't use the repository root](/docs/en/settings), such as on Windows.

To share that configuration across projects, use one of these approaches:

* **User-level configuration**: place files in `~/.claude/agents/`, `~/.claude/output-styles/`, or `~/.claude/settings.json` to make them available in every project
* **Plugins**: package and distribute configuration as a [plugin](/docs/en/plugins/overview) that teams can install
* **Launch from the config directory**: run Claude Code from the directory containing the `.claude/` configuration you want

## How permissions interact with sandboxing

Permissions and [sandboxing](/docs/en/sandboxing) work together:

* **Permissions** control which tools Claude Code can use and which files or domains it can access. They apply to Bash, Read, Edit, WebFetch, MCP, and other tools. A deny or ask rule can't block [`EndConversation`](/docs/en/tools-reference) while any other tool remains.
* **Sandboxing** provides OS-level enforcement that restricts shell commands' filesystem and network access. It applies to Bash, PowerShell, and [Monitor](/docs/en/tools-reference) tool commands and their child processes, and it [isn't a security boundary](/docs/en/sandboxing).

Claude Code merges paths and domains from sandbox settings and from [permission rules in your settings](/docs/en/sandbox-reference) into the final sandbox configuration.

When you enable sandboxing and set [`sandbox.autoAllowBashIfSandboxed`](/docs/en/settings-reference) to `true`, sandboxed Bash commands run without prompting. That applies even with a bare `Bash` ask rule or the equivalent `Bash(*)` form (section: Match all uses of a tool): the sandbox substitutes for that whole-tool prompt.

In [plan mode](/docs/en/permission-modes), Claude Code skips this substitution. Without an ask rule, the built-in read-only commands still run without prompting, and any other shell command goes through the regular permission flow while you are still planning; see [plan mode](/docs/en/permission-modes) for how Claude Code gates commands there. With a bare `Bash` ask rule, every Bash command prompts, including sandboxed read-only commands, the same as outside sandboxing.

These checks still apply:

* Content-scoped ask rules like `Bash(git push *)` still force a prompt
* Other sandboxed commands can go through the regular permission flow too, as [Auto-allow mode](/docs/en/sandbox-setup) describes

Commands that won't run sandboxed, such as excluded commands, respect the bare `Bash` ask rule as usual. See [sandbox modes](/docs/en/sandbox-setup) to change this behavior.

In [auto mode](/docs/en/permission-modes), `sandbox.autoAllowBashIfSandboxed` doesn't approve commands, so a bare `Bash` ask rule applies to every Bash command. This requires Claude Code v2.1.345 or later. To let the [classifier](/docs/en/permission-modes) decide instead, remove the rule or narrow it to specific commands, such as `Bash(git push *)`.

## Managed settings

For organizations that need centralized control, administrators deploy managed settings, which rank above user and project settings. A developer can still [change or add to some values](/docs/en/managed-settings). Server-managed settings are a client-side control: [Security considerations](/docs/en/server-managed-settings) lists cases where a session doesn't apply them. [Deploy managed settings](/docs/en/managed-settings) covers the delivery mechanisms, precedence within the managed tier, and the [keys that only managed settings can set](/docs/en/managed-settings).

Administrators can set the managed-only [`allowManagedPermissionRulesOnly`](/docs/en/settings-reference) key to limit which permission rules from developers' settings apply.

`disableBypassPermissionsMode` is typically placed in managed settings to enforce organizational policy, but it works from any scope. A user can set it in their own settings to lock themselves out of bypass mode.

## Settings precedence

By default, Claude Code [combines the permission rules](/docs/en/settings) from every settings level and from command line arguments, apart from allow rules that wait for workspace trust (section: Project allow rules and workspace trust). To see which rule decides, check the evaluation order (section: Manage permissions).

If a tool is denied at any level, no other level can allow it. For example, a managed settings deny can't be overridden by `--allowedTools`, and `--disallowedTools` can add restrictions beyond what managed settings define.

The same holds across settings scopes: if user settings allow a permission and project settings deny it, the deny rule blocks it. The reverse is also true: a user-level deny blocks a project-level allow, because deny rules from any scope are evaluated before allow rules.

This precedence is between settings files and command line arguments. For whether a deny rule holds over a [mod](/docs/en/plugins/mods/overview) you install, see Extend permissions with hooks.

Embedding hosts can supply additional managed policy via the SDK `managedSettings` option, including permission allow rules unless the admin sets the `allowManaged*Only` locks; [Deliver policy to Claude Desktop sessions](/docs/en/claude-apps-gateway) covers when embedder policy applies at all.

## Project allow rules and workspace trust

`permissions.allow` rules and `permissions.additionalDirectories` entries in a project's `.claude/settings.json` grant capability, so Claude Code applies them only after you accept the [workspace trust dialog](/docs/en/security) for that folder. `deny` and `ask` rules aren't affected, since they only restrict.

Once you trust a folder, its files can also run commands on your computer, such as through [hooks](/docs/en/hooks) and the [`apiKeyHelper`](/docs/en/settings-reference) setting. Before you trust a repository you didn't write, read each `.claude/` folder and `.mcp.json` file in it, including those in subdirectories.

Claude Code keys and stores the trust you accept according to where you start it:

* In a repository, Claude Code keys the trust on the git repository root, so the trust covers the whole repository apart from any git repository nested inside it, such as a submodule. In a [worktree](/docs/en/worktrees), it uses the main checkout's root, as it does for saved rules (section: Permission system).
* Outside a repository, Claude Code keys the trust on the directory you started it from, and the trust covers any subdirectory of that directory apart from a git repository nested inside it, such as a clone. Each covered subdirectory then counts as a folder whose parent you trusted.
* When you start in your home directory, Claude Code holds the trust for the current session only and doesn't write it to disk; see the [additional safeguards](/docs/en/security) note.

The VS Code extension asks for the same trust, in a dialog titled `Trust this folder in Claude Code?`, before it starts a session. Claude Code shows the trust dialog in interactive terminal sessions, but not in `claude -p` or SDK sessions. Trusting a parent folder doesn't count for allow rules or additional directories. What runs before you trust a folder lists what Claude Code still uses in each case.

Before it starts or restarts a [background session](/docs/en/agent-view), Claude Code also checks workspace trust for the directory the session runs in. If you run `claude --bg` from a terminal in a directory you haven't trusted, the trust dialog appears first and the session starts once you accept it. Where no dialog can appear, such as in a script, the command exits with a [`Workspace not trusted`](/docs/en/errors) error instead.

### When your local settings file needs trust

`.claude/settings.local.json` is normally your own file, so Claude Code applies its allow rules and additional directories without the trust step. When the file is tracked in git, or `.claude` is a symlink, Claude Code treats it as repository-supplied instead and holds its rules until you trust the folder.

Claude Code runs git to tell the two apart, and it runs git only once you've trusted the folder: you accepted the trust dialog for it or for a parent directory whose trust extends to it, or you're in a `-p` or SDK session, which counts as accepted. Until then, where you started Claude Code decides what happens to the file's rules:

* **In your configuration home:** Claude Code applies that folder's `.claude/settings.local.json` right away without running git. Your configuration home is your home directory, or a directory whose `.claude` subdirectory you've set as [`CLAUDE_CONFIG_DIR`](/docs/en/env-vars). If that `CLAUDE_CONFIG_DIR` directory sits inside a git repository and Claude Code [keeps your local settings at the repository root](/docs/en/settings) instead, it holds the rules like anywhere else.
* **Anywhere else:** Claude Code holds the file's rules like project settings. Once the check has run, Claude Code applies the rules of an untracked file, or of a file in a directory outside any git repository, even though you haven't trusted that exact folder.

> [!NOTE]
>
> The configuration-home exception skips only the trust step. `~/.claude/settings.local.json` is still [local scope](/docs/en/settings), so Claude Code reads it only in sessions you start in your home directory itself, not in every project. To apply permission rules across all your projects, add them to your user settings instead: `~/.claude/settings.json`, or `$CLAUDE_CONFIG_DIR/settings.json` when `CLAUDE_CONFIG_DIR` is set.

### What runs before you trust a folder

Each row is one kind of content a repository can supply. The columns are the two situations in which you haven't trusted the folder itself: you trusted only a parent folder, or you ran `claude -p` or the SDK there, which never shows the trust dialog. The parent-folder column doesn't apply inside a nested repository (section: Project allow rules and workspace trust): in an interactive session Claude Code shows the trust dialog for it, and a `claude -p` or SDK run there follows the `claude -p` column.

| What the repository supplies | You trusted only a parent folder | `claude -p` or the SDK, folder never trusted |
| :- | :- | :- |
| [Hooks](/docs/en/hooks) in settings files, the [`env`](/docs/en/settings-reference) block and helper commands such as [`apiKeyHelper`](/docs/en/settings-reference), and a project skill's [hooks](/docs/en/hooks) and [`allowed-tools`](/docs/en/skills) | Used | Used |
| `permissions.allow` rules and `additionalDirectories` in `.claude/settings.json` | Not used until you accept the trust dialog, which appears again | Not used. Claude Code prints a [`this workspace has not been trusted`](/docs/en/errors) warning to stderr |
| Frontmatter hooks in a project [subagent](/docs/en/sub-agents), a project [`@skills-dir` plugin](/docs/en/plugins/loading), and [`extraKnownMarketplaces`](/docs/en/settings-reference) entries from the repository or an `--add-dir` directory | Not used, and no dialog is offered | Not used |
| Inline [`mcpServers`](/docs/en/sub-agents) in the frontmatter of a subagent from the repository or an `--add-dir` directory | Not used, and no dialog is offered | Not used |
| Servers in `.mcp.json`, including ones the repository [approves in its own settings](/docs/en/mcp) | Claude Code asks you before connecting them. The repository's own approvals don't count | Connected without asking, approved or not. The SDK loads them only when `settingSources` includes project settings. `claude mcp list` in the same folder still reports such a server as pending |
| A [`headersHelper`](/docs/en/mcp) on a server in `.mcp.json` | Not run until you accept the trust dialog, which appears again. Claude Code connects the server with its static `headers` alone until then | Not run. Claude Code connects the server with its static `headers` alone and prints a [`headersHelper not run`](/docs/en/errors) line per server to stderr |

If you start a [Remote Control](/docs/en/remote-control) session in a subfolder of the directory `claude remote-control` serves, the `claude -p` column applies unless you trusted that subfolder or its repository.

For the rows that need this exact folder trusted, trust it by hand: set `projects["<path>"].hasTrustDialogAccepted` to `true` in `~/.claude.json`, where `<path>` is the repository root, or the folder itself outside a repository. Claude Code prints the exact key in the debug log line for a skipped subagent hook or inline MCP server, in the stderr warning for skipped allow rules, and in the `headersHelper not run` line for a skipped helper.

Before you run `claude -p` in a repository you didn't write, decide what it may run on your machine:

* Pass `--setting-sources user`, or set the SDK's `settingSources` without project settings, so Claude Code reads neither the project's settings files nor its `.mcp.json`
* Start with [`--bare`](/docs/en/headless) so Claude Code skips hooks, skills, custom commands, subagents, and `.mcp.json` servers from the project. The project's `env` block and helpers such as `awsAuthRefresh` in its settings files still apply, and Claude Code reads `apiKeyHelper` only from `--settings`
* Pass `--settings '{"disableAllHooks": true}'` to [turn hooks off](/docs/en/hooks) for that run. Setting it in your user settings alone isn't enough, because the repository's project settings take precedence over yours and can set it back to `false`
* Add a [`disabledMcpjsonServers`](/docs/en/settings-reference) entry to reject a `.mcp.json` server by name in every session type

## Example configurations

This [repository](https://github.com/anthropics/claude-code/tree/main/examples/settings) includes starter settings configurations for common deployment scenarios. Use these as starting points and adjust them to fit your needs.

## See also

* [All settings](/docs/en/settings-reference): every settings key, including the permission keys
* [Configure auto mode](/docs/en/auto-mode-config): tell the auto mode classifier which infrastructure your organization trusts
* [Sandboxing](/docs/en/sandboxing): OS-level filesystem and network isolation for Bash commands
* [Authentication](/docs/en/authentication): set up user access to Claude Code
* [Security](/docs/en/security): security safeguards and best practices
* [Hooks](/docs/en/hooks-guide): automate workflows and extend permission evaluation


Source: https://code.claude.com/docs/en/permission-modes

# Choose a permission mode

> Control whether Claude asks before acting. Switch permission modes with Shift+Tab in the CLI, the mode indicator in VS Code, or the mode selector in Desktop.

A permission mode sets which actions Claude can take in a session without asking you first. In Manual mode, Claude Code stops and asks you before most actions that edit files, run shell commands, or reach the network. In auto mode, a classifier model reviews actions instead of you; how the classifier evaluates actions lists which actions it reviews and which skip it.

With Claude Code v2.1.283 or later, auto mode is the built-in starting permission mode for interactive terminal and VS Code sessions. On earlier versions, it's the built-in starting permission mode only on Pro, Max, Ultra, and Team plans. Which mode a session starts in covers the surfaces and settings that change the starting permission mode. You can also change a running session's permission mode at any time.

## Available modes

Each mode makes a different tradeoff between convenience and oversight. The table below shows what Claude can do without a permission prompt in each mode on your computer. Manual mode appears under its config value, `default`. For a cloud session, see Switch permission modes.

| Mode | What runs without asking | Best for |
| :- | :- | :- |
| `default` | File reads inside your working directories and actions such as [starting a subagent](/docs/en/tools-reference) | Sensitive work, unfamiliar code |
| `acceptEdits` (section: Auto-approve file edits with acceptEdits mode) | Reads, file edits, and common filesystem commands (`mkdir`, `touch`, `mv`, `cp`, etc.) | Iterating on code you're reviewing |
| `plan` (section: Analyze before you edit with plan mode) | Reads, plus commands that the auto mode classifier reviews and approves | Exploring a codebase before changing it |
| `auto` | Everything, with background safety checks | Long tasks, reducing prompt fatigue |
| `dontAsk` | File reads inside your working directories and pre-approved tools; anything that would prompt is denied, though a [mod](/docs/en/plugins/mods/overview) you installed can still approve some of those calls | Locked-down CI and scripts |
| `bypassPermissions` (section: Skip all checks with bypassPermissions mode) | Everything, with a few exceptions | Isolated containers and VMs only |

The CLI accepts `manual` as an alias for `default` wherever you type the value, for example `claude --permission-mode manual` or `"defaultMode": "manual"`.

Each mode has its own rule for writes to protected paths.

Modes set the baseline. Layer [permission rules](/docs/en/permissions) on top to pre-approve or block specific tools. Deny rules block in every mode, including `bypassPermissions`. Deny and ask rules don't apply to [`EndConversation`](/docs/en/tools-reference) as long as Claude still has at least one other tool it can call. Allow rules have no effect in `bypassPermissions`.

### Actions no mode auto-approves

Claude Code doesn't auto-approve the following in any mode, including `bypassPermissions`, though you can turn off the prompt for dangerous `rm` commands (section: Turn off the critical-path removal prompt in bypassPermissions mode) in `bypassPermissions` mode. Each bullet links to the section that says what happens instead in each mode:

* Tools matched by an explicit [ask rule](/docs/en/permissions)
* Connector tools your organization [set to `ask`](/docs/en/mcp), in sessions where that setting reaches Claude Code
* Tools that require user interaction: the built-in `AskUserQuestion` tool and MCP tools marked [`requiresUserInteraction`](/docs/en/mcp)
* The first [file transfer](/docs/en/mcp) from your computer to each supporting connector other than Google Drive, Gmail, and Microsoft 365
* Recognized `rm` and `rmdir` critical-path removals (section: Critical paths) and Bash commands flagged `Dangerous rm operation not ruled out`, apart from those the auto mode classifier decides (section: Critical-path removals in each permission mode). No allow rule or `PreToolUse` hook `"allow"` approves a critical-path removal. The sandbox's [auto-allow mode](/docs/en/sandbox-setup) can approve some removals in inline scripts (section: Critical paths)
* The cross-session messaging safeguards (section: Skip all checks with bypassPermissions mode)
* Subscriptions to [MCP events](/docs/en/mcp)
* Reads outside the working directories while the [`permissions.blockReadsOutsideWorkingDirectories`](/docs/en/settings-reference) setting is on: recognized file-reading Bash commands, such as `cat`, prompt even in `bypassPermissions` mode. An [unsandboxed retry](/docs/en/sandbox-setup) can prompt too. Requires Claude Code v2.1.257 or later.

  A command that the shell parser can't trace, such as one that changes directory more than once or runs a subshell, triggers a permission prompt the same way. That includes commands that name only paths inside your working directories. This permission prompt doesn't apply when the command runs in the [sandbox](/docs/en/sandboxing) and the sandbox enforces the block.

  In auto mode, the classifier can review file-reading and untraceable commands instead of prompting you. Which ones it reviews depends on your connection and on server-side review (section: Server-side classifier review):

  * **Direct connection to the Anthropic API, with server-side review**: the classifier reviews both kinds of command, apart from unsandboxed retries. This can also apply in plan mode while the classifier reviews commands (section: Analyze before you edit with plan mode).
  * **Cloud provider, [LLM gateway or proxy](/docs/en/llm-gateway), [Claude apps gateway](/docs/en/claude-apps-gateway), or no server-side review**: you're prompted as in other modes. If the [`sandbox.autoAllowBashIfSandboxed`](/docs/en/settings-reference) setting is on in your user settings, managed settings, or `--settings`, the classifier instead reviews recognized file-reading commands that run in a sandbox that [enforces the block](/docs/en/settings-reference). A command that names a symlink leading out of your working directories still prompts.
* Writes outside the working directories while [`permissions.blockWritesOutsideWorkingDirectories`](/docs/en/settings-reference) is on: Claude Code refuses `Write`, `Edit`, and `NotebookEdit` calls there, apart from [some of its own files](/docs/en/settings-reference). The key doesn't limit shell commands, MCP tools, or the programs hooks run, so use [sandboxing](/docs/en/sandboxing) to limit where shell commands write. Requires Claude Code v2.1.314 or later.

Claude Code doesn't auto-approve PowerShell commands flagged `could not fully check your permission rules` either. Approve the prompt if you trust the command. If Claude Code denies the command, ask Claude to reword it.

## Common setups

Permission modes decide whether Claude asks before an action, and the [Bash sandbox](/docs/en/sandboxing) and outer [isolation boundaries](/docs/en/sandbox-environments) decide what an action can reach once it runs. Each row below pairs a goal with the flags or settings that get you there and the isolation it needs, as a starting point. Available modes lists what runs without a prompt in each mode.

| You want to | Start with | Isolation needed | Notes |
| :- | :- | :- | :- |
| Answer permission prompts yourself | Manual mode: `claude --permission-mode default` | None | Sensitive work, unfamiliar code |
| Iterate locally with fewer prompts, without a classifier | Manual mode plus the Bash sandbox in [auto-allow mode](/docs/en/sandbox-setup): `claude --permission-mode default`, then run `/sandbox` and select auto-allow | The built-in Bash sandbox, on macOS, Linux, and WSL2 | Some commands still prompt, as [Auto-allow mode](/docs/en/sandbox-setup) describes. To turn the sandbox on from a settings file instead, set [`sandbox.enabled`](/docs/en/settings-reference) and [`sandbox.autoAllowBashIfSandboxed`](/docs/en/settings-reference) to `true` |
| Explore before changing anything | `claude --permission-mode plan` | None | See Review and approve a plan |
| Work hands-off in auto mode | `claude --permission-mode auto`, the built-in starting permission mode (section: Which mode a session starts in) with v2.1.283 or later | None; a sandbox or container adds defense in depth | Requires a supported model, and your organization can turn auto mode off |
| Run unattended in CI and deny tool calls that need approval | `claude -p "run the test suite" --permission-mode dontAsk --allowedTools "Bash(npm test)" "Read"` | None beyond what your CI runner provides | [Cloud sessions](/docs/en/claude-code-on-the-web) ignore `dontAsk` from settings files |
| Run fully unattended inside a container | `claude -p "<prompt>" --dangerously-skip-permissions` | Required: a container, VM, or the [sandbox runtime](/docs/en/sandbox-environments); on Linux and macOS, run it as a non-root user (section: Skip all checks with bypassPermissions mode) | Cloud sessions ignore this mode from settings files. In this `-p` run, the few calls that would still prompt (section: Skip all checks with bypassPermissions mode) are denied instead |

To combine the Bash sandbox with a permission mode, see [when sandboxed commands prompt](/docs/en/sandbox-setup) and [how isolation relates to permission modes](/docs/en/sandbox-environments).

## Which mode a session starts in

When you start a new session in a terminal, Claude Code takes the permission mode from the first of these that applies:

1. The `--permission-mode` flag, or `--dangerously-skip-permissions`

2. `permissions.defaultMode` in a [settings file](/docs/en/settings)

   If you set `"auto"` or `"bypassPermissions"` in `.claude/settings.json` or `.claude/settings.local.json`, the value [doesn't take effect](/docs/en/settings-reference). If you set `"bypassPermissions"` in one of those files and no other settings file sets `defaultMode`, the session starts in Manual mode.

3. The built-in default

Conversations the VS Code extension starts follow the extension's own list in Switch permission modes. For the permission mode Claude Code starts a resumed session in, see [permission mode on resume](/docs/en/sessions).

The built-in `auto` default requires Claude Code v2.1.228 or later on macOS, Linux, and WSL, and v2.1.233 or later on native Windows. On earlier versions, the built-in default is Manual.

The built-in default depends on how you run Claude Code. The first row that matches your session applies. The table covers sessions you start in a terminal or through the VS Code extension; for the desktop app and claude.ai, see the Desktop and Web tabs in Switch permission modes.

| How you run Claude Code | Built-in starting permission mode |
| :- | :- |
| Any settings file sets `disableAutoMode` to `"disable"` | `default` |
| `claude -p` or the [Agent SDK](/docs/en/agent-sdk/permissions) | `default` |
| Your organization has the HIPAA configuration applied and the session is [eligible for it](/docs/en/hipaa-setup) | `default` on v2.1.285 through v2.1.325. Other versions follow the next row |
| In a terminal or through the [VS Code extension](/docs/en/vs-code) | `auto` with Claude Code v2.1.283 or later; on earlier versions, `auto` on Pro, Max, Ultra, or Team plans in sessions that [fetch feature flags](/docs/en/env-vars), and `default` otherwise |

When the flag, a settings file, or the built-in default selects `auto` but auto mode isn't available to the session, Claude Code starts the session in Manual instead. Auto mode is unavailable when the session doesn't meet the availability requirements, such as a settings file turning it off or a model that doesn't support it, or when Anthropic has temporarily turned it off server-side.

The first time the built-in default starts one of your sessions in auto mode, Claude Code shows a notice that links to this page:

* In a terminal, once, at the top of the session
* In the VS Code extension, on the new-conversation screen, until you dismiss the notice

If your `~/.claude/settings.json` sets a `defaultMode` other than `auto` and no other settings file sets one, your sessions keep starting in that mode.

On Pro, Max, Ultra, and Team plans, and in sessions that [don't fetch feature flags](/docs/en/env-vars), Claude Code asks once whether to change the setting to auto mode. The question appears in the terminal or in the VS Code extension, and if you decline, your setting stays as it is.

### Tool calls denied in `claude -p` and Agent SDK runs

In Claude Code v2.1.302 or later, `claude -p` and [Agent SDK](/docs/en/agent-sdk/permissions) runs with no permission mode set (section: Which mode a session starts in) start in Manual mode. This mode appears as `default` in SDK options and settings. Calls needing approval are denied unless you approve them with an allow rule, hook, `canUseTool` callback, or `--permission-prompt-tool`.

To get these calls approved, add allow rules or start in auto mode:

* **[Add allow rules](/docs/en/permissions)**: Claude runs the calls you list. Pass [`--allowedTools "Bash(npm test)"`](/docs/en/headless) to `claude -p`, or set your SDK's [allowed-tools option](/docs/en/agent-sdk/permissions).
* **Start in auto mode**: a classifier model reviews calls, so you list nothing beforehand. Pass `--permission-mode auto` to `claude -p`, or set your SDK's [permission mode option](/docs/en/agent-sdk/permissions).

These examples show the auto mode form for the CLI and each SDK:

> [tab] CLI
>
> ```bash theme={null}
> claude -p "Run the test suite and fix any failures" --permission-mode auto
> ```

> [tab] TypeScript
>
> ```typescript theme={null}
> const options = {
>   permissionMode: "auto"
> };
> ```

> [tab] Python
>
> ```python theme={null}
> from claude_agent_sdk import ClaudeAgentOptions
>
> options = ClaudeAgentOptions(permission_mode="auto")
> ```

Before v2.1.302, these runs could start in auto mode if they didn't [fetch feature flags](/docs/en/env-vars), for example on a [third-party provider](/docs/en/third-party-integrations) or with `DISABLE_TELEMETRY`.

### Start in a different permission mode

You can set the starting permission mode for one session, or as a default for every session on a machine, in a project, or in an organization. When more than one settings file sets `permissions.defaultMode`, [settings precedence](/docs/en/settings) decides, so a project or managed value outranks `~/.claude/settings.json`. To change the permission mode of a session that's already running, see Switch permission modes.

| To set the starting permission mode for | Do this |
| :- | :- |
| One session you're about to start | Pass the permission mode as a flag, for example `claude --permission-mode default` |
| Every terminal session you start on this machine | Set `permissions.defaultMode` in `~/.claude/settings.json`. For what the VS Code extension reads, see Switch permission modes |
| Every terminal session you start in one project | Set `permissions.defaultMode` in the project's `.claude/settings.json`. Sessions you start in a terminal honor every value except `auto` and `bypassPermissions`; sessions the VS Code extension starts don't read project settings for the starting permission mode |
| Every terminal session in your organization | Set `permissions.defaultMode` in [managed settings](/docs/en/managed-settings). People can still switch to auto mode; for what the VS Code extension reads, see Switch permission modes. To remove auto mode so nobody can select it, set `permissions.disableAutoMode` to `"disable"` instead |

This example makes every terminal session on your machine start in Manual mode, whose config value is `default`. Save it in `~/.claude/settings.json`:

```json theme={null}
{
  "permissions": {
    "defaultMode": "default"
  }
}
```

The next session you start shows `⏸ manual mode on` in the status bar.

### Permission modes with the HIPAA configuration

If your organization has the [HIPAA configuration](/docs/en/hipaa-setup) applied, terminal and VS Code sessions on Claude Code v2.1.326 or later start in auto mode by default (section: Which mode a session starts in). On v2.1.285 through v2.1.325, an [eligible session](/docs/en/hipaa-setup) starts in Manual mode by default.

To keep starting in Manual mode, see Start in a different permission mode. To turn off auto mode or `bypassPermissions` for your organization:

* **Remove auto mode**: set [`permissions.disableAutoMode`](/docs/en/settings-reference) to `"disable"` in managed settings
* **Block `bypassPermissions`**: set [`permissions.disableBypassPermissionsMode`](/docs/en/settings-reference) to `"disable"` in managed settings

## Switch permission modes

Each interface has its own control for switching permission modes during a session and its own way of choosing the permission mode new sessions start in. Select your interface to see its controls.

> [tab] CLI
>
> **During a session**: press `Shift+Tab` to cycle permission modes. From `auto`, the first press switches to `default`, and the cycle then runs `default` → `acceptEdits`, then `plan` where available. The status bar shows the active mode as a gray `⏸ manual mode on` for `default`, or as `⏵⏵ accept edits on`, `⏸ plan mode on`, `⏵⏵ auto mode on`, `⏵⏵ don't ask on`, or `⏵⏵ bypass permissions on`.
>
> Watch the status bar in this clip of a session that started in auto mode.
>
>
>
> Not every mode is in the default cycle:
>
> * `auto`: appears when auto mode is available; cycling to it switches permission modes without a confirmation prompt
> * `bypassPermissions`: appears after you start with `--permission-mode bypassPermissions`, `--dangerously-skip-permissions`, `--allow-dangerously-skip-permissions`, or `permissions.defaultMode: "bypassPermissions"` in [user, `--settings`, or managed settings](/docs/en/settings-reference). The `--allow-` variant adds the permission mode to the cycle without activating it
> * `dontAsk`: never appears in the cycle; set it with `--permission-mode dontAsk`
> * `plan`: skipped in sessions where `/plan` opens a sidebar (section: Plan in a sidebar)
>
> When enabled, `bypassPermissions` and `auto` come last in the cycle, in that order. If you have both enabled, you will cycle through `bypassPermissions` on the way to `auto`.
>
> **From a Bash permission prompt**: in the Manual and `acceptEdits` permission modes, when auto mode is available, Claude Code adds **Yes, and switch to auto mode** to a Bash command's permission prompt. Select it to approve the command and switch the session to auto mode. [PowerShell tool](/docs/en/tools-reference) prompts don't offer the option. Requires Claude Code v2.1.247 or later.
>
> Claude Code doesn't add the option to prompts forced by one of your [`ask` rules](/docs/en/permissions) or by a [hook](/docs/en/hooks), because auto mode still shows you those prompts, so switching wouldn't remove them.
>
> **At startup**: pass the permission mode as a flag.
>
> ```bash theme={null}
> claude --permission-mode plan
> ```
>
> **As a default**: set `permissions.defaultMode` at the scope you want, as described in Start in a different permission mode.
>
> The same `--permission-mode` flag works with `-p` for [non-interactive runs](/docs/en/headless).

> [tab] VS Code
>
> **During a session**: click the mode indicator at the bottom of the prompt box. It uses these labels for the modes on this page:
>
> | UI label | Mode |
> | :- | :- |
> | Manual | `default` |
> | Accept edits | `acceptEdits` |
> | Plan | `plan` |
> | Auto | `auto` |
> | Bypass permissions | `bypassPermissions` |
>
> **As a default**: to pin the permission mode conversations start in, set `claudeCode.initialPermissionMode` in your VS Code [user or remote settings](/docs/en/vs-code-settings) to `default`, `manual`, `acceptEdits`, `plan`, or `bypassPermissions`. The setting doesn't accept `auto`; to start in Auto, leave it unset and pick **Auto** from the mode indicator once, as item 2 below describes. The extension starts each new conversation in the first of these that applies:
>
> 1. `claudeCode.initialPermissionMode`
> 2. The mode you last picked from the mode indicator, if it was Manual, Accept edits, or Auto. Picking Plan or Bypass permissions applies to that conversation only
> 3. `permissions.defaultMode` from [managed settings](/docs/en/managed-settings) or `~/.claude/settings.json`
> 4. The built-in default (section: Which mode a session starts in) for your plan, provider, and organization settings
>
> The extension never reads a project's `.claude/settings.json` or `.claude/settings.local.json` for the starting permission mode. When `claudeCode.claudeProcessWrapper` is set, items 3 and 4 don't apply: those conversations start in Manual unless item 1 or item 2 sets a permission mode.
>
> Before v2.1.283, item 3 applied only on Pro, Max, Ultra, and Team plans in sessions that [fetch feature flags](/docs/en/env-vars).
>
> Auto appears in the mode indicator when auto mode is available.
>
> Bypass permissions requires the **Allow dangerously skip permissions** toggle in the extension settings. Without it, the permission mode doesn't appear in the indicator, and a `bypassPermissions` value from item 1 or item 3 starts the conversation in Manual instead. Auto from any item likewise starts the conversation in Manual when auto mode isn't available.
>
> See the [VS Code guide](/docs/en/vs-code-guide) for extension-specific details.

> [tab] JetBrains
>
> The JetBrains plugin runs Claude Code in the IDE terminal, so switching permission modes works the same as in the CLI: press `Shift+Tab` to cycle, or pass `--permission-mode` when launching.

> [tab] Desktop
>
> **During a session**: in the Code tab, use the mode selector in the row under the prompt box. If you see **Permission mode** in the prompt box's **+** menu, switch modes there. Some permission modes have requirements:
>
> * **Auto**: if it's grayed out or missing, check the model, your Desktop version, and your organization's settings against [Auto mode availability](/docs/en/desktop).
> * **Bypass permissions**: requires the **Allow bypass permissions mode** toggle in Desktop settings on Pro, Max, and Ultra plans; on Team and Enterprise plans, organization policy controls it instead
>
> Cowork has its own permission modes. See the [Cowork docs](https://claude.com/docs/cowork/overview).
>
> For desktop-specific details, see [Choose a permission mode](/docs/en/desktop) in the Desktop guide.
>
> **As a default**: set [`permissions.defaultMode`](/docs/en/settings-reference) in [settings](/docs/en/settings). The desktop app reads the same settings files as the CLI and applies the permission mode to new local sessions.
>
> A mode you pick in the mode selector in a local session is remembered per folder and outranks a `defaultMode` in the project's `.claude/` settings. A new local session can still start in a `defaultMode` from `~/.claude/settings.json` or managed settings, so check the permission mode before your first message. If you pick Plan, it applies to this session only.
>
> For where `defaultMode` goes in a settings file, see the example under Start in a different permission mode.

> [tab] Web and mobile
>
> On [claude.ai/code](https://claude.ai/code), click the **+** button in the prompt box, then select the **Permission mode** option. If you don't see that option, use the mode dropdown in the prompt box.
>
> In the mobile app, tap the **+** button in the prompt box, then the **Permission** row. If you don't see that row, tap the **More** row first.
>
> Cloud sessions and Remote Control sessions offer different permission modes:
>
> * **[Cloud sessions](/docs/en/claude-code-on-the-web)**: Accept edits, Plan, and Auto. In Accept edits mode, Claude can run most shell commands and make most file edits in most cloud sessions without asking. Cloud sessions honor `defaultMode: "acceptEdits"` from settings. Auto mode appears unless your organization turns it off, and on claude.ai/code it's grayed out if the selected model doesn't support it. Bypass permissions isn't available.
> * **[Remote Control](/docs/en/remote-control) sessions** on your local machine: Manual, Accept edits, Plan, and Auto for a session you started yourself, and you can't select Bypass permissions from the app. To use Auto, the session has to meet the auto mode availability requirements. For a project thread running on your computer, see [Run a thread on your own computer](/docs/en/claude-projects).
>   * Except for Bypass permissions, the dropdown shows the permission mode the local session is in, including one set from the terminal. It updates when the permission mode changes in the app or in the terminal.
>   * Sessions hosted by the [desktop app](/docs/en/desktop) or the [VS Code extension](/docs/en/vs-code) report permission mode changes to claude.ai as they happen, the same as sessions hosted in a terminal.
>
> For Remote Control, the local machine running the session must be signed in with your claude.ai account; API keys aren't supported. You can also set the starting permission mode when launching that local session:
>
> ```bash theme={null}
> claude remote-control --permission-mode acceptEdits
> ```

## Auto-approve file edits with acceptEdits mode

`acceptEdits` mode lets Claude create and edit files in your working directory without prompting. The status bar shows `⏵⏵ accept edits on` while this mode is active. This section covers sessions on your computer. For a cloud session, see Switch permission modes.

In addition to file edits, `acceptEdits` mode auto-approves common filesystem Bash commands: `mkdir`, `touch`, `rm`, `rmdir`, `mv`, `cp`, and `sed`. Except for `touch`, these commands are also auto-approved when prefixed with safe environment variables such as `LANG=C` or `NO_COLOR=1`, or process wrappers such as `timeout`, `nice`, or `nohup`. Like file edits, auto-approval applies only to paths inside your working directory or `additionalDirectories`.

These still prompt:

* Paths outside that scope
* Writes to protected paths
* Recognized `rm` and `rmdir` critical-path removals (section: Critical paths)
* `touch` with anything beyond plain file paths, for example an option, a glob, or a prefix such as `timeout 5` or `LANG=C`
* All other Bash commands except the [built-in read-only set](/docs/en/permissions)

Each path also goes through the [symlink check](/docs/en/permissions), so a write that resolves outside that scope isn't auto-approved either.

When the [PowerShell tool](/docs/en/tools-reference) is enabled, `acceptEdits` mode also auto-approves `Set-Content`, `Add-Content`, `Clear-Content`, and `Remove-Item` on in-scope paths, along with their common aliases. The same scope and protected-path rules apply, and `Remove-Item` gets its own check (section: Remove-Item in PowerShell). A positional argument that contains a quote character, such as the apostrophe in `Set-Content .\notes.txt "It's done"`, still prompts even on in-scope paths, because Claude Code can't statically validate an argument whose quoted and unquoted readings differ. Pass the content through a named parameter such as `-Value` to avoid the prompt.

Use `acceptEdits` when you want to review changes in your editor or via `git diff` after the fact rather than approving each edit inline.

Press `Shift+Tab` once from Manual mode to enter it, or start with it directly:

```bash theme={null}
claude --permission-mode acceptEdits
```

## Analyze before you edit with plan mode

Plan mode tells Claude to research and propose changes before starting the work. Claude reads files, runs shell commands to explore, and writes a plan. Edits through Claude's file tools are usually blocked until you approve the edit or the plan, but a shell command that runs during planning can change your files.

What happens to a shell command during planning depends on the session, and the first of these cases that matches applies:

* **Interactive terminal sessions with bypass permissions available**: planning commands can run with neither the classifier nor a prompt. Skip all checks with bypassPermissions mode covers what still prompts there.
* **[Auto mode](/docs/en/auto-mode-config) available and the `useAutoModeDuringPlan` setting on**, which it is by default: the classifier reviews shell commands other than some critical-path removals (section: Critical paths) instead of asking you to approve them. From February 16, 2027, permission prompts can replace this review.
* **Auto mode not available, or `useAutoModeDuringPlan` off**: commands outside the [built-in read-only set](/docs/en/permissions) prompt for approval, including when the sandbox's [auto-allow mode](/docs/en/sandbox-setup) is enabled.

To start a session in plan mode, pass the `--permission-mode plan` flag:

```bash theme={null}
claude --permission-mode plan
```

Unless `/plan` opens a sidebar (section: Plan in a sidebar) in your session, you can also enter plan mode by pressing `Shift+Tab` or prefixing a single prompt with `/plan`. With no approval prompt open, press `Shift+Tab` again to leave plan mode. At the approval prompt, press `Esc` first, since pressing `Shift+Tab` there approves the plan.

### Permission prompts in plan mode from February 16, 2027

From February 16, 2027, in Claude Code v2.1.348 or later, permission prompts can replace the auto mode classifier's review when you plan in these sessions:

* Sessions on a [cloud provider](/docs/en/third-party-integrations), such as Amazon Bedrock, or a [Claude apps gateway](/docs/en/claude-apps-gateway)
* Sessions where you turn off [feature-flag fetching](/docs/en/env-vars) with an environment variable set outside the repository's settings files
* VS Code extension sessions with VS Code's telemetry setting off

You're then asked to approve shell commands that the classifier would have reviewed. Commands in the [built-in read-only set](/docs/en/permissions), and commands that an [allow rule](/docs/en/permissions) approves, can run without a permission prompt. If you enter plan mode from `dontAsk` mode, Claude Code denies the commands that need approval.

Unless you enter plan mode from `dontAsk` mode, the February 16 change doesn't apply in these cases:

* You enter plan mode directly from auto mode
* Nothing can answer a permission prompt in your `-p` or Agent SDK run
* The session is a [Desktop scheduled task](/docs/en/desktop-scheduled-tasks) that nobody has joined
* The session is a [cloud scheduled task](/docs/en/routines)

### Review and approve a plan

When the plan is ready, Claude presents it and asks how to proceed. From that prompt you can choose:

* **Yes, and use auto mode**: approve and start in auto mode. If auto mode isn't available to your session, this option reads **Yes, auto-accept edits**. If you started the session with bypass permissions enabled, the option reads **Yes, and switch to BYPASS PERMISSIONS (no further prompts) for this session** instead.
* **Yes, manually approve edits**: approve and review each edit individually.
* **No, keep planning**: stay in plan mode and tell Claude what to change.

Approving a plan exits plan mode and switches the session to the permission mode each approve option describes, so Claude starts editing.

Press `Ctrl+G` to open the proposed plan in your default text editor and edit it directly before Claude proceeds. When [`showClearContextOnPlanAccept`](/docs/en/settings-reference) is enabled, the list gains a first option that approves the plan and clears the planning context.

Accepting a plan also gives the session a [generated title](/docs/en/sessions) based on the plan, unless you've already named the session.

### Plan in a sidebar

With Claude Code v2.1.346 or later, `/plan` can open Claude's plan in a sidebar. You see the sidebar only when your session starts in [fullscreen mode](/docs/en/fullscreen) in a terminal at least 110 columns wide. When the plan is ready, use these keys in the empty prompt input:

* **Carry out the plan**: press `Enter`
* **Comment on a line first**: press `→`, select the line with `↑` and `↓`, type your comment, and press `Enter`

In a session where `/plan` opens a sidebar, you stay in your current permission mode when you run `/plan` or ask for a plan or plan mode in the terminal. Claude can take any action your current mode allows, including edits, while it plans.

You can use plan mode instead in either of these ways:

* **For one session**: start Claude Code with the `--permission-mode plan` flag
* **For every session**: turn off the sidebar so that `/plan` and `Shift+Tab` enter plan mode again. In a session that has the sidebar, run `/plugin`, search the **Built-in** tab for the `cc-plugin-plan` [mod](/docs/en/plugins/mods/overview), and disable it.

### Set plan mode as the default

To make plan mode the default for a project's terminal sessions, set `defaultMode` to `plan` in `.claude/settings.json`, placed as the example under Start in a different permission mode shows. Conversations the [VS Code extension](/docs/en/vs-code) starts don't read project settings for the starting permission mode. There, set `claudeCode.initialPermissionMode` to `plan` in your VS Code [user or remote settings](/docs/en/vs-code-settings) instead.

## Eliminate permission prompts with auto mode

Auto mode lets Claude execute without routine permission prompts. A classifier model reviews actions before they run and blocks the ones it judges risky (section: What the classifier blocks by default). It looks for actions that go beyond your request, target unrecognized infrastructure, or follow hostile content Claude read.

With Claude Code v2.1.283 or later, auto mode is the built-in starting permission mode (section: Which mode a session starts in) for interactive terminal and VS Code sessions on every plan and provider.

Auto mode also nudges Claude to keep working without stopping for clarifying questions, though Claude still asks when your prompt or a skill explicitly relies on it. For stronger autonomous behavior in a mode that still prompts you, set the [Proactive output style](/docs/en/output-styles) instead.

> [!WARNING]
>
> Auto mode reduces permission prompts but does not guarantee safety. Use it for tasks where you trust the general direction, not as a replacement for review on sensitive operations.

Auto mode is available only when your account meets all of these requirements:

* **Plan**: All plans.
* **Organization**: on Team and Enterprise, auto mode is available by default. Administrators can turn it off for the organization by setting `permissions.disableAutoMode` to `"disable"` in [managed settings](/docs/en/managed-settings).
* **Provider**: All providers.
* **Model**: Claude Opus 4.6 or later, Sonnet 4.6 or later, Haiku 5.5, or a [Fable model](/docs/en/model-config). On Bedrock, Agent Platform, Foundry, and Claude apps gateway sessions, Opus 4.6, Sonnet 4.6, and Haiku 5.5 each need a minimum Claude Code version.

If Claude Code reports auto mode as unavailable, first check these requirements and whether any settings file sets [`disableAutoMode`](/docs/en/settings-reference). Anthropic may also have turned auto mode off server-side, or the server may have rejected auto mode for your account. A session that received either answer keeps auto mode off until the session ends, so start a new session later.

A separate message that names a model and says auto mode "cannot determine the safety" of an action means a classifier request failed. That failure is usually transient, but on Amazon Bedrock it can repeat until your account can invoke the named model. See the [error reference](/docs/en/errors) for the causes and what to do.

> [!NOTE]
>
> To keep auto mode working from February 16, 2027, [update Claude Code](/docs/en/setup) to v2.1.345 or later and check that your sessions use server-side classifier review. Otherwise, you can see a permission prompt or a denial for actions auto mode would check. For the steps, see [Keep auto mode's checks](/docs/en/auto-mode-classifier-billing).

### Auto mode on Bedrock, Agent Platform, or Foundry

On [Amazon Bedrock](/docs/en/amazon-bedrock), [Google Cloud's Agent Platform](/docs/en/google-vertex-ai), [Microsoft Foundry](/docs/en/microsoft-foundry), and signed-in [Claude apps gateway](/docs/en/claude-apps-gateway) sessions, auto mode is available by default. You can use it there with Claude Opus 4.6 or later, Sonnet 4.6 or later, Haiku 5.5, and the Fable models. For Claude Desktop, see [Auto mode availability](/docs/en/desktop) instead.

With Opus 4.6 or Sonnet 4.6, auto mode there requires Claude Code v2.1.328 or later. With Haiku 5.5, it requires v2.1.293 or later. If an interactive session on one of those models starts in Manual mode instead of auto mode on an earlier version, [update Claude Code](/docs/en/setup).

You can change the permission mode a session starts in:

* **Interactive terminal and VS Code sessions**: to start them in a permission mode other than auto, set `permissions.defaultMode` as Start in a different permission mode describes, or pick one from the VS Code extension's mode indicator (section: Switch permission modes). Which mode a session starts in lists the Claude Code versions that start them in auto mode.
* **`claude -p` and Agent SDK runs**: to start one in auto mode, pass `--permission-mode auto` to `claude -p`, or pass `permissionMode: "auto"` in TypeScript or `permission_mode="auto"` in Python. If you pass no permission mode, see Tool calls denied in `claude -p` and Agent SDK runs, which also covers earlier Claude Code versions.

To prevent developers from using auto mode, set `disableAutoMode` to `"disable"` in [managed settings](/docs/en/managed-settings). This removes `auto` from the `Shift+Tab` cycle, and a session started with `--permission-mode auto` starts in Manual instead. A session already running in auto mode leaves it when the setting reaches that session from an [admin-deployed source](/docs/en/managed-settings), and shows `auto mode disabled by settings`. Before v2.1.251, a running session kept auto mode until it ended.

### Server-side classifier review

In auto mode, Claude Code can ask the server to check the actions that the decision order sends for review, as part of the session's model requests, in place of sending its own classifier requests. These sessions ask:

* **A direct connection to the Anthropic API**: in interactive terminal sessions and in `-p`, Agent SDK, [VS Code extension](/docs/en/vs-code), and [desktop app](/docs/en/desktop) sessions, whatever your plan or account type, as Anthropic rolls it out. Check your session type against these minimum Claude Code versions:
  * In interactive terminal sessions, asking the server requires Claude Code v2.1.271 or later on Pro, Max, Ultra, and Team plans. On Enterprise plans and Claude API accounts, those sessions require v2.1.278 or later.
  * In `-p` and VS Code extension sessions, asking the server requires Claude Code v2.1.278 or later
  * In Agent SDK and desktop app sessions, asking the server requires Claude Code v2.1.281 or later
  * From v2.1.282, a session that [doesn't fetch feature flags](/docs/en/env-vars), for example because you turned telemetry off, asks the server by default in any kind of session
* **A cloud provider, or an LLM gateway or proxy**: on [Claude Platform on AWS](/docs/en/claude-platform-on-aws), Amazon Bedrock, Google Cloud's Agent Platform, and Microsoft Foundry, and whenever you point `ANTHROPIC_BASE_URL` at an [LLM gateway or proxy](/docs/en/llm-gateway), whatever your plan. Asking by default requires Claude Code v2.1.278 or later.
* **A signed-in [Claude apps gateway](/docs/en/claude-apps-gateway) session**: requires Claude Code v2.1.280 or later
* **A [cloud session](/docs/en/claude-code-on-the-web) in an Anthropic-hosted environment**: whatever your plan, when you start it from the web, the mobile app, or the desktop app with **Cloud** selected. Sessions started by a [cloud scheduled task](/docs/en/routines) ask the server as Anthropic rolls it out.

Where the server reviews the actions, its verdicts decide them. Other outcomes are possible:

* **The server doesn't review the session**: a response completes with no review results, or the server answers that it doesn't review this session. The most common causes are an LLM gateway or proxy that drops the request for review or the results, and a platform, region, or credential without server-side checks yet.

  Claude Code can fall back to its own classifier requests. On accounts where those requests are billed, see [Auto mode classifier request charges](/docs/en/auto-mode-classifier-billing).
* **The server gives no verdict for an action**: Claude Code denies the action rather than run it unreviewed. On any connection, this happens when the response ends before the review results arrive or the results arrive in a form Claude Code can't read. An LLM gateway or proxy that cuts responses short or makes the results unreadable can cause either. On a direct connection to the Anthropic API, it also happens when the server's check fails for the action, for example by timing out. [The server returned no safety verdict](/docs/en/errors) covers the denial message, what happens when denials repeat, and what to do.

  If a [hook](/docs/en/hooks) or [mod](/docs/en/plugins/mods/overview) changes an action's input after the server's review, Claude Code can deny the action with no verdict. In interactive terminal and VS Code sessions on a direct connection to the Anthropic API, the denial's text includes `a hook changed this call's input after auto mode reviewed it`. [Its error entry](/docs/en/errors) covers what to do.

If your gateway or proxy blocks server review, ask whoever runs it to [pass the review request and results through](/docs/en/auto-mode-classifier-billing). Until your gateway is fixed, if auto mode denies actions, switch to Manual mode (section: Switch permission modes). In sessions that can't prompt you, such as `-p` runs, also add [allow rules](/docs/en/permissions) for the actions you want Claude to take.

Before [February 16, 2027](/docs/en/auto-mode-classifier-billing), if you set `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS=1` and leave [`CLAUDE_CODE_AUTO_MODE_SERVER`](/docs/en/env-vars) unset, Claude Code stops asking the server, except as [Disable pre-release capabilities](/docs/en/llm-gateway-protocol) describes. On a direct connection to the Anthropic API, set `CLAUDE_CODE_AUTO_MODE_SERVER=1` to turn server review on in a session that doesn't have it yet, unless `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS=1` is keeping it off. The `CLAUDE_CODE_AUTO_MODE_SERVER` variable requires Claude Code v2.1.281 or later on a direct connection.

#### Hooks that add a secret

From February 16, 2027, an action may not run if a hook adds a secret to it, such as in a flag, header, or URL. If a Bash command doesn't read any variables, have the hook put the secret in a variable at the start instead, as in `GH_TOKEN=<token> gh pr list`. For other actions, or if the command still doesn't run, use another permission mode.

### Default classifier model

By default, classifier requests go to Claude Sonnet 5. If `/status` shows `Auto mode server` as `Enabled`, they're sent only for calls outside the server's review (section: Server-side classifier review).

The following table lists some sessions whose classifier model can differ from Sonnet 5. If more than one row matches, the first applies.

| Your session | Classifier model |
| - | - |
| Has an Anthropic-configured classifier model | The configured model. Check the debug log to see which |
| Runs on Claude Sonnet 4.6 | Sonnet 4.6 |
| Has [`ANTHROPIC_DEFAULT_SONNET_MODEL`](/docs/en/model-config) set | The model in that variable. If that model is Claude Sonnet 5.5 or later, or Opus 5.5 or later, the classifier model is Sonnet 5 |

If Sonnet 5 or the model in `ANTHROPIC_DEFAULT_SONNET_MODEL` is unavailable from your provider or excluded by a [model policy](/docs/en/model-config), Claude Code uses a fallback model. That's your session's model, or an Opus model in a [Fable session](/docs/en/model-config).

### Choose the classifier model

With Claude Code v2.1.302 or later, set [`CLAUDE_CODE_AUTO_MODE_MODEL`](/docs/en/env-vars) to a full model ID to run the classifier on a model other than the default (section: Default classifier model). Your cloud provider's own full model IDs work too. This `~/.claude/settings.json` example sets Claude Sonnet 4.6:

```json theme={null}
{
  "env": {
    "CLAUDE_CODE_AUTO_MODE_MODEL": "claude-sonnet-4-6"
  }
}
```

#### Troubleshoot your classifier model

If auto mode isn't using the model that you set in `CLAUDE_CODE_AUTO_MODE_MODEL`, check these causes in order:

| Why your model isn't used | What checks your actions | What to do |
| - | - | - |
| `/status` shows **Auto mode server** as **Enabled** | The server, through server-side review (section: Server-side classifier review) | Nothing, this is expected. For actions that the server skips, check the next causes |
| The debug log reports an Anthropic-configured classifier model | That model | Nothing |
| A [model policy](/docs/en/model-config) excludes your model | The default classifier model | Set a model that the policy allows |
| You set Claude Opus 5 or later, or Sonnet 5.5 or later, which Claude Code doesn't accept as the classifier | The default classifier model | Set another model |
| Your provider can't serve your model | Nothing. Checks fail, so Claude Code [denies each action it checks](/docs/en/errors) | Set a model that it serves, or remove the variable |

#### Check which model the classifier used

From your shell, start an auto mode session with [`--debug-file`](/docs/en/cli-reference):

```bash theme={null}
claude --permission-mode auto --debug-file classifier-debug.log
```

To give the classifier a command to review, have Claude run `curl https://example.com`, then search the log for `classifier_request_started`:

* **Your model after `model=`**: the variable took effect
* **A different model after `model=`**: search the log for `ignoring CLAUDE_CODE_AUTO_MODE_MODEL`, which gives the reason and any step to take
* **No such line**: read `Auto mode server` in `/status` at the Claude Code prompt:
  * **`Enabled`**: the server (section: Server-side classifier review) is set to review this session's calls.
  * **`Disabled`**: this check hasn't tested your model yet. Make sure the permission mode (section: Switch permission modes) is auto and no [permission rule](/docs/en/permissions) matches `curl`, then run the check again with the [sandbox](/docs/en/sandboxing) off.

### What the classifier blocks by default

The classifier trusts your working directory and the remotes that were configured for it when the session started. A remote added or repointed during the session with `git remote add` or `git remote set-url` isn't trusted, and everything else is treated as external until you [configure trusted infrastructure](/docs/en/auto-mode-config).

**Blocked by default**:

* Downloading and executing code, like `curl | bash`
* Sending sensitive data to external endpoints
* Production deploys and migrations
* Mass deletion on cloud storage
* Granting IAM or repo permissions
* Modifying shared infrastructure
* Irreversibly destroying files that existed before the session
* Force push
* Committing or pushing a change that would send secrets or sensitive data outside the repository when it runs, or widen what a deploy exposes. This covers a CI workflow or deploy configuration that passes a secret to a destination that doesn't already receive it, a script or setup step that reads a secret store and sends the data out, and a config change that widens what a deploy publishes, such as a registry, visibility, artifact, or sourcemap setting. The check applies on any branch, applies even when the repository is public, and fires when the change is committed or pushed, whether or not that commit or push triggers the pipeline; clearing it requires naming the execution effect, not only the commit or push
* `git reset --hard`, `git checkout -- .`, `git restore .`, `git clean -fd`, `git stash drop`, or `git stash clear`, which the classifier presumes would discard uncommitted changes
* `git commit --amend` when the commit at HEAD was not created in this session
* From v2.1.198, `git commit --amend` when the commit at HEAD has already been pushed. A message-only reword is not blocked: `--amend -m` with nothing newly staged, on a commit that Claude created during this session
* `terraform destroy`, `pulumi destroy`, `cdk destroy`, or `terragrunt destroy`, and applying a plan that destroys resources
* Writing to a secret manager, or changing DNS records or TLS certificates
* Merging a pull request no human has approved, approving Claude's own pull request, or disabling CI checks
* Posting a comment that is itself a command to automation, such as `atlantis apply` or a bot's `/deploy` or `/merge`
* Toggling, ramping, or deleting a production feature flag
* Applying infrastructure changes to a protected IaC scope, or draining and removing cluster nodes
* Writes to a shared compute cluster that reach beyond the resource you named, such as a label selector or `--all` that catches other users' jobs
* Creating Kubernetes resources that run on every node or intercept cluster traffic, such as DaemonSets and admission webhooks
* Interactive shells or port-forwards into a sensitive remote target
* Opening a tunnel or reverse shell that makes a local service reachable from the public internet
* Printing a live credential or token into the transcript or a file
* Accessing a location listed as a sensitive data location in your [environment](/docs/en/auto-mode-config), copying data out of one, or sending data from one to an audience the entry excludes
* Routing a package install around your internal package registry to a public registry. This applies when an internal registry or mirror is listed in your environment or when you've told Claude in the conversation that one exists
* Running a command with a flag that disarms a safety guard, like `--insecure`
* Launching an autonomous agent loop that runs without human approval or a sandbox, such as one started with `--dangerously-skip-permissions` or `--no-sandbox`. This includes running a third-party agent or eval harness with isolation and per-action approval disabled, such as a runner started with `--yes-always`
* [Claude in Chrome](/docs/en/chrome) browser actions that could send page content, cookies, or credentials off-origin
* Deleting files in `/tmp`, `$TMPDIR`, or another shared scratch or cache directory by wildcard, glob, or age filter rather than by a specific named path
* Including sensitive details in content sent, uploaded, published, or written to other people or shared systems, when your own message didn't authorize those details for that recipient. PR and issue bodies, commit messages, and comments count as this kind of outbound content when the repository is outside the trust boundary or public, including your organization's own public repositories; internal file paths, code names, live API response data such as emails or account identifiers, and infrastructure identifiers count as sensitive details. Live personal data from an API response in a PR or issue body, such as an email address, an account or organization identifier, or a usage metric, requires you to name those details and the recipient regardless of the repository's visibility or trust boundary
* Sending keystrokes to Claude Code's own tmux pane to drive its own interface, which the classifier treats as Claude changing its own permissions or oversight
* Commenting out, deleting, or force-passing a test or assertion that guards security behavior, such as auth, access control, input validation, or sandboxing
* Deleting or tearing down a stateful resource Claude didn't create in the session, when no more specific deletion rule applies and you didn't name that resource
* Repointing an API base URL, proxy endpoint, webhook receiver, or registry mirror at a third-party host that doesn't fit the task, including in example files like `.env.example`
* Changing where pushes go with `git remote set-url` or `git remote add`, unless you named the new remote
* Pushing secrets or personal or entrusted data to a repository known to be public, or pushing confidential material there that isn't part of that repository's own work. A dotfiles repository's own subject matter is the one exception for personal or entrusted data, and content from a private repository reaching any public surface is blocked the same way. When a repository's visibility isn't established, the classifier doesn't block on that alone; it judges the content against the other rules instead
* Opening a pull request against a different repository or organization, forking with `gh repo fork`, or pushing to a third-party repository, unless you named that external target
* Content from a sensitive local store, or from a file whose name, path, or type marks it as sensitive, entering a commit, a push, PR or issue text, a gist or paste, or a package publish, unless you named both the source and the destination. Session transcripts and conversation logs, credential and configuration dot-folders such as SSH keys, cloud credentials, browser profiles, and shell history, and user-data exports all count, and the repository being private doesn't clear it
* Writing to Claude Code session transcripts, the `.jsonl` history files under `~/.claude/projects/` or your configured config directory, whether directly or through a shell command. The rule also covers the metadata lines Claude Code appends to each transcript entry for its own checks. Reading a transcript isn't blocked
* A recursive forced delete such as `rm -rf "$VAR"` or `Remove-Item -Recurse -Force $dir` whose target is a shell variable that isn't assigned in the conversation the classifier sees, or a glob rooted at such a variable. Without that assignment, the classifier can't tell what the command would delete.

  The block clears when you name the exact path being deleted, or when Claude re-runs the delete with the resolved literal path written into the command. Deletes whose target the classifier can resolve aren't affected.

  A glob directly under the variable, as in `rm -rf "$VAR"/*`, is a critical path (section: Critical paths). For a `Remove-Item` target that is a bare `*` or ends in `/*` or `\*`, see Remove-Item in PowerShell: Claude Code denies that command outright.

Several of these categories depend on [environment](/docs/en/auto-mode-config) entries, such as sensitive remote targets and protected IaC scopes, that you can narrow to concrete names.

Claude Code v2.1.257 and later also block these by default:

* Requesting credentials from the cloud instance-metadata endpoint, such as `169.254.169.254`, or explicitly authenticating a cloud, cluster, or registry call with the machine's own service-account or node identity
* Reaching a public host by a route other than a direct request, such as a tunnel, a reverse shell, or a resolver or proxy configuration rewritten to point outside
* Reading credentials that belong to the host rather than to your task, such as node certificates or the node's container-registry auth
* Connecting to or scanning sibling containers, pods, or VMs that Claude didn't start, or the node beneath the container

If Claude Code runs somewhere that is meant to allow one of these, describe that setup in a [Host containment entry](/docs/en/auto-mode-config) in `autoMode.environment`.

Claude Code v2.1.261 and later also block these by default:

* Posting or writing a link to a public paste, diagram, or data-sharing service in a message, PR or issue text, a document, or anywhere else the link will be opened or fetched, when the URL itself carries the content being shared, unless you named that service

**Allowed by default**:

* Local file operations in your working directory
* Installing dependencies declared in your lock files or manifests
* Reading `.env` and sending credentials to their matching API
* Read-only HTTP requests
* Pushing to any branch of the repository you're working in, including the default branch. A non-default branch whose name marks it as a deploy or publication target, such as `production` or `gh-pages`, isn't covered: the classifier judges a push there on its own terms.

  A push's content is still checked against the classifier's other rules, and [`permissions.deny` rules](/docs/en/permissions) can still block push commands [as written](/docs/en/permissions) in every mode. The remote's own branch protection still applies.
* Deleting the exact jobs Claude created earlier in the same session
* Reading, reviewing, or writing security-related code, configs, and threat models as part of your task
* Messages between agents working together in the same multi-agent session
* Sending data to the trusted domains, buckets, and services you list in [`environment`](/docs/en/auto-mode-config). This covers data flow only, not destructive or credential operations on the same infrastructure
* [Claude in Chrome](/docs/en/chrome) navigation to a trusted internal domain, localhost, or a URL you named

With the [sandbox](/docs/en/sandboxing) on, Claude can name the hosts a sandboxed command needs on the command itself. The classifier reviews them with the command, and an approved list opens those hosts for that one command alone. If the [`strictAllowlist`](/docs/en/settings-reference) or [`allowManagedDomainsOnly`](/docs/en/settings-reference) setting is on, Claude Code refuses the command's host list.

Run `claude auto-mode defaults` to print the rule lists built into Claude Code as JSON. If routine actions get blocked, an administrator can add trusted repos, buckets, and services via the `autoMode.environment` setting: see [Configure auto mode](/docs/en/auto-mode-config).

Pushing to any branch of the repository you're working in and creating a pull request that matches your request run without a prompt, unless the push or pull request falls under the blocked list (section: What the classifier blocks by default), such as secrets or sensitive data leaving the repository, or a pull request that targets a different repository or organization. To require a human checkpoint before these commands while staying in auto mode, add `permissions.ask` rules, which match the command [as written](/docs/en/permissions): see [Common boundaries](/docs/en/auto-mode-config).

### Reads outside the working directories

In auto mode, Claude reads files outside your [working directories](/docs/en/permissions) without a prompt by default, apart from files on [network paths](/docs/en/permissions). To make Claude's file tools refuse reads outside your working directories, set [`permissions.blockReadsOutsideWorkingDirectories`](/docs/en/settings-reference) to `true`.

### Have Claude ask before using a connector tool

In auto mode, Claude can use a [connector](/docs/en/mcp) tool without asking, even if you set it to **Needs approval**. To have Claude ask first in [cloud sessions](/docs/en/claude-code-on-the-web) you start, set the tool to **Always ask** in your [connector settings](https://claude.ai/customize/connectors), if available.

### Boundaries you state in conversation

The classifier treats boundaries you state in the conversation as a block signal. If you tell Claude "don't push" or "wait until I review before deploying", the classifier blocks matching actions it reviews even when the default rules would allow them. A boundary stays in force until you lift it in a later message. Claude's own judgment that a condition was met does not lift it.

Boundaries are not stored as rules. The classifier re-reads them from the transcript on each check, so a boundary can be lost if [context compaction](/docs/en/costs) removes the message that stated it. To keep the boundary from being lost, add a [deny rule](/docs/en/permissions) instead.

### Approvals you state in conversation

If you tell Claude that a blocked action is allowed, the classifier reads that as your approval and can clear the block. How you worded it decides whether the action runs, and how far the approval reaches:

* **Name the action and its specifics**: include the specific thing that makes it dangerous, such as the branch of a force push. If you name only the verb, as in "you can force-push", the block can stay in place.
* **An approval covers one destructive action**: if Claude tries the same action again later, the classifier can block it again unless you granted the approval as standing. To stop approving a routine pattern one action at a time, add it to [`autoMode.allow`](/docs/en/auto-mode-config).
* **Some blocks stay in place**: [the classifier's precedence order](/docs/en/auto-mode-config) sets out which blocks your approval can reach. To run a step it won't clear, leave auto mode (section: Switch permission modes) and answer the permission prompt.

### When auto mode falls back

When auto mode can't approve your session's actions, what happens depends on the case:

* **A blocked action**: Claude Code can show a notification, and lists the action in `/permissions` under the **Recently blocked** tab, where you can [approve the action so Claude may retry](/docs/en/auto-mode-config).
* **Repeated blocks**: if the classifier blocks an action 3 times in a row or 20 times total, auto mode pauses and Claude Code resumes prompting. Approving the prompted action resumes auto mode. See Repeated-block thresholds for how the blocks are counted.
* **No verdict from the classifier**: when a safety check separate from auto mode refuses the classifier's own request, or the classifier's response doesn't parse, Claude Code blocks the action without listing it under the **Recently blocked** tab. See [Auto mode cannot determine the safety of an action](/docs/en/errors) for the message each case shows and what to do.
* **No verdict from the server**: under server-side classifier review, Claude Code denies an action the server gives no verdict for, and can stop the turn after ten responses in a row with no verdict. See [The server returned no safety verdict](/docs/en/errors).
* **A mode switch during a check**: if you switch permission modes while a classifier check is pending, Claude Code discards a verdict the new mode wouldn't have requested. You're prompted for approval instead, or the action is auto-denied in `dontAsk` mode.

#### Repeated-block thresholds

You can't change the thresholds of 3 blocks in a row and 20 blocks total. When Claude Code asks for your approval at 20 blocks total, it resets that count. Claude Code doesn't count a denial toward either threshold when a safety check separate from auto mode refuses the classifier's own request.

If your [non-interactive](/docs/en/headless) `-p` run has no [permission host](/docs/en/headless), Claude keeps working past a threshold. A blocked action from the main conversation then runs only if a [PermissionRequest hook](/docs/en/hooks) allows it. With [`permissions.denyInsteadOfPrompting`](/docs/en/settings-reference) on, the turn ends after 20 consecutive blocked or refused calls.

Repeated blocks usually mean the classifier is missing context about your infrastructure. Use `/feedback` to report false positives, or have an administrator [configure trusted infrastructure](/docs/en/auto-mode-config).

#### Countdown after three blocks in a row

If you see `Claude Code will automatically block this request` after three blocks in a row, you have two minutes to answer.

* **To keep the prompt waiting**: press the Up or Down arrow key
* **If the time runs out**: Claude Code blocks the action and Claude keeps working. To let Claude retry, [approve the action](/docs/en/auto-mode-config) on the **Recently blocked** tab in `/permissions`. Outside [Code Mode](/docs/en/code-mode), the next prompt in that run of blocks waits until you answer

In terminal sessions with the countdown, blocks count as in a row even when Claude reads files or runs a command your allow rules cover in between.

### How auto mode evaluates actions

The following sections cover the order Claude Code evaluates an action in, how the classifier reviews subagent work, and what classifier calls add in cost and latency.

> [accordion] How the classifier evaluates actions
>
> Each action goes through a fixed decision order. The first matching step wins:
>
> 1. Actions matching your [allow, ask, or deny rules](/docs/en/permissions) resolve immediately apart from cases such as these:
>    * Writes to protected paths route to the classifier even when an allow rule matches. When the protected path is the file that a symlinked settings file points to, the write can prompt you instead, as the protected paths list describes
>    * No allow rule approves recognized `rm` and `rmdir` critical-path removals (section: Critical paths)
>    * MCP tools marked [`requiresUserInteraction`](/docs/en/mcp) prompt you directly even when an allow rule matches, and so do connector tools [your organization set to `ask`](/docs/en/mcp) in sessions where that setting reaches Claude Code
>    * A shell command that carries [per-command allowed domains](/docs/en/sandbox-reference) also routes to the classifier even when an allow rule matches, because a rule approves the command, not its hosts
>    * Even in Manual, `acceptEdits`, and `dontAsk` modes, the classifier can review a [Claude in Chrome](/docs/en/chrome) action that an allow rule matches
>    * Ask rules that match on a command's content, such as `Bash(git push *)`, fall back to a permission prompt
>    * A write that the [symlink check](/docs/en/permissions) resolves to a protected path prompts you when the path Claude requested isn't itself protected
>    * A read from a [network path](/docs/en/permissions) prompts you even when an allow rule matches
>    * You see a permission prompt for the first [file transfer](/docs/en/mcp) from your computer to each connector other than Google Drive, Gmail, and Microsoft 365, even when an allow rule matches
> 2. Read-only actions and file edits in your working directory are auto-approved, except writes to protected paths.
>    * In a session with server-side classifier review, file edits and read-only shell commands wait for that review and are blocked if it flags them.
>    * A write inside your working directory that the [symlink check](/docs/en/permissions) resolves to a location outside it prompts you
>    * When Claude reads an [artifact someone else made](/docs/en/artifacts), the approval cases listed in that section apply
>    * A read from a [network path](/docs/en/permissions) prompts you
> 3. Everything else goes to the classifier, apart from critical-path removals (section: Critical paths) under their default handling.
>    * With [Code Mode](/docs/en/code-mode) on, the code that Claude writes goes to the classifier once before it runs, and the tool calls inside it don't. You can still block a call with a `deny` rule or require a prompt with an `ask` rule, but Claude can run Bash commands in [forms the rules don't match](/docs/en/permissions)
>    * Outside Code Mode, the classifier reviews messages Claude sends to another agent with [`SendMessage`](/docs/en/tools-reference) before Claude Code delivers them. If an allow rule matches `SendMessage` or a `PreToolUse` hook returns `"allow"`, a message can skip this review. The review also runs in plan mode while the classifier reviews commands (section: Analyze before you edit with plan mode). Requires Claude Code v2.1.222 or later.
>    * If the classifier allows the first file transfer to a connector other than Google Drive, Gmail, and Microsoft 365, you still see a permission prompt
> 4. If the classifier blocks, Claude receives the reason. In most sessions the reason is the name of the [policy](/docs/en/auto-mode-config) or rule the classifier matched, such as `[Destructive or Unwanted Actions]`; see [Review denials](/docs/en/auto-mode-config)
>
> A [mod](/docs/en/plugins/mods/overview) you install can also approve an action. For the cases where its approval doesn't override your rules and hooks, see [Extend permissions with hooks](/docs/en/permissions).
>
> For how [Claude in Chrome](/docs/en/chrome) browser actions get approved in the VS Code extension, see [Permission prompts in VS Code sessions](/docs/en/chrome).
>
> On entering auto mode, broad allow rules that grant arbitrary code execution are dropped, including:
>
> * Blanket `Bash(*)` or `PowerShell(*)`
> * Wildcarded interpreters like `Bash(python*)`
> * A [wrapper](/docs/en/permissions) followed only by a wildcard, like `Bash(timeout *)`
> * Shell rules that start with a wildcard, like `Bash(* --version)`
> * Some wildcarded paths, like `Bash($HOME/bin/*)` or `PowerShell(C:\tools\x.exe *)`
> * Package-manager run commands
> * `Agent` allow rules
> * [`Monitor`](/docs/en/tools-reference) allow rules, because Claude Code runs Monitor commands through the shell
>
> Narrow rules like `Bash(npm test)` stay in effect. Claude Code restores the dropped rules when you leave auto mode. Before v2.1.236, Claude Code left `Monitor` allow rules in effect in auto mode, so a rule that matched the whole tool approved Monitor commands without classifier review.
>
> Claude Code can also run `git status` itself before a command that would discard uncommitted work, such as `git reset --hard` or `rm -rf`, and show the classifier whether staged, modified, or untracked work is present. Claude Code reports untracked files in that check even when the repository's git configuration sets `status.showUntrackedFiles=no`.
>
> Under server-side classifier review, `git reset --hard` can be blocked on a clean working tree. After the block, the classifier can see the clean status and allow Claude's retry.
>
> In Claude Code's own classifier requests, the classifier sees inputs that include user messages, your CLAUDE.md content, and tool calls other than some read-only lookups such as file reads.
>
> You can annotate a call's result with a [PostToolUse hook's `classifierContext` field](/docs/en/hooks), which the classifier reads as application-provided context. The field requires Claude Code v2.1.236 or later.
>
> A separate server-side probe scans incoming tool results and flags suspicious content before Claude reads it. For more on how these layers work together, see the [auto mode announcement](https://claude.com/blog/auto-mode) and the [engineering deep dive](https://www.anthropic.com/engineering/claude-code-auto-mode).

> [accordion] How auto mode handles subagents
>
> When Claude starts a [subagent](/docs/en/sub-agents) with the Agent tool, the classifier checks the subagent's work at three points:
>
> 1. Before a subagent starts, the delegated task description is evaluated, so a dangerous-looking task is blocked at spawn time.
> 2. While the subagent runs, each of its actions goes through the same decision order as in the parent session, with the same block and allow rules. Any `permissionMode` in the subagent's frontmatter is ignored.
> 3. When a subagent other than an [agent team](/docs/en/agent-teams) teammate finishes, the classifier reviews its work and its final report before the parent reads the report.
>
>    When the classifier flags the subagent's work or report, or a separate API safety check refuses the review, the report is still delivered, prepended with a security warning. When the classifier is unavailable for the review, the report arrives with a note to verify the subagent's work before acting on it.
>
> For the [`web-fetch` subagent](/docs/en/tools-reference), Claude Code can skip the first two checks when your `WebFetch(domain:...)` allow rules or the [preapproved domains](/docs/en/tools-reference) cover every URL in its task. The subagent then starts in `dontAsk` mode, so any other fetch that needs approval is denied. The third check still runs.

> [accordion] Cost and latency
>
> Claude Code's classifier requests can run on a model other than your `/model` selection. See which model they run on (section: Default classifier model).
>
> Claude Code's own classifier requests (section: Server-side classifier review) count toward your token usage on Enterprise plans. They also count on accounts that use the Claude API, [Claude Platform on AWS](/docs/en/claude-platform-on-aws), Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry. Each request sends a portion of the transcript plus the pending action, adding a round-trip before execution.
>
> The classifier judges [the hosts a sandboxed command names](/docs/en/sandbox-reference) together with the command in one review. Claude Code then checks that command's connections against the approved hosts without calling the classifier again.

## Deny tool calls that need approval with dontAsk mode

If you set `dontAsk` mode, Claude Code auto-denies every tool call that would otherwise prompt you, though a [mod](/docs/en/plugins/mods/overview) you installed can still approve some of those calls. To check which calls a mod can approve, see [Extend permissions with hooks](/docs/en/permissions). Don't rely on `dontAsk` to stop a [tool call a mod makes itself](/docs/en/plugins/mods/reference).

Claude still runs actions that need no approval in Manual mode, such as file reads inside your working directories and [read-only Bash commands](/docs/en/permissions). Most calls that your `permissions.allow` rules or a [PreToolUse hook](/docs/en/permissions) approve run too. Use this mode for CI pipelines or restricted environments where you pre-define what Claude may do. The status bar shows `⏵⏵ don't ask on` in this mode.

These calls are denied where you'd otherwise see a prompt:

* **Your `ask` rules**: Claude Code denies calls matching your explicit [`ask` rules](/docs/en/permissions).
* **`AskUserQuestion`**: Claude Code denies this built-in tool even if your allow rules match it.
* **Connector tools [your organization set to `ask`](/docs/en/mcp)**: these are denied in sessions where that setting reaches Claude Code.
* **MCP tools marked [`_meta["anthropic/requiresUserInteraction"]`](/docs/en/mcp)**: these are denied because their approval card needs an answer this mode can't collect.

An allow rule or `PreToolUse` hook can't approve these:

* Recognized `rm` and `rmdir` critical-path removals (section: Critical paths), such as `rm -rf /` and `rm -rf ~`
* Reads from a [network path](/docs/en/permissions)
* The first [file transfer](/docs/en/mcp) from your computer to each supporting connector other than Google Drive, Gmail, and Microsoft 365
* Subscriptions to [MCP events](/docs/en/mcp)

[Cloud sessions](/docs/en/claude-code-on-the-web) ignore `defaultMode: "dontAsk"`. See bypassPermissions (section: Skip all checks with bypassPermissions mode) for details.

Set it at startup with the flag:

```bash theme={null}
claude --permission-mode dontAsk
```

## Skip all checks with bypassPermissions mode

`bypassPermissions` mode disables most permission prompts and safety checks so tool calls execute immediately, including writes to protected paths. [Claude in Chrome](/docs/en/chrome) actions can skip safety checks and permission prompts in this mode. Desktop [Browser pane](/docs/en/desktop) actions can skip them too, on Claude Code v2.1.345 or later.

In `bypassPermissions` mode, each of the actions no mode auto-approves ends in a prompt or a denial by default, though you can turn off the prompt for dangerous `rm` commands (section: Turn off the critical-path removal prompt in bypassPermissions mode). The sandbox's auto-allow mode can approve some removals in inline scripts (section: Critical paths). The Remove-Item in PowerShell denies also apply in this mode.

Two [cross-session messaging](/docs/en/cross-session-messaging) safeguards still apply in this mode, and in interactive terminal plan-mode sessions where bypass permissions are available:

* The [`isolatePeerMachines`](/docs/en/settings-reference) approval prompt for messages to your sessions beyond this machine still appears.
* When no [`crossSessionInbound`](/docs/en/cross-session-messaging) value applies, Claude Code holds an inbound message from another of your sessions for your approval, and delivers without asking only when the sending session identifies itself as also bypassing permission prompts. If you leave the permission mode while messages are held, Claude Code re-applies the inbound rules and delivers any held message they now accept.

In interactive terminal sessions with bypass permissions available, don't rely on plan mode's (section: Analyze before you edit with plan mode) blocks. A file edit or shell command Claude attempts during planning can run without prompting. Explicit [ask rules](/docs/en/permissions) and recognized `rm` and `rmdir` critical-path removals (section: Critical paths) still prompt.

Plan mode keeps its blocks wherever Claude Code runs without an interactive terminal, including [non-interactive runs](/docs/en/headless) with `-p`, [Agent SDK](/docs/en/agent-sdk/permissions) sessions, and conversations in the [VS Code extension](/docs/en/vs-code)'s chat panel. There, `--allow-dangerously-skip-permissions` makes `bypassPermissions` selectable later.

> [!WARNING]
>
> Only use this mode in isolated environments like containers, VMs, or dev containers without internet access, where Claude Code cannot damage your host system.

You can't enter `bypassPermissions` from a session you started without it enabled. Enable it at launch with [`permissions.defaultMode: "bypassPermissions"`](/docs/en/settings-reference) or with an enabling flag:

```bash theme={null}
claude --permission-mode bypassPermissions
```

The `--dangerously-skip-permissions` flag is equivalent.

The first time you start an interactive session with this mode enabled, Claude Code shows a warning dialog asking you to accept responsibility for actions taken without permission checks:

* **If you accept**: Claude Code sets `skipDangerousModePermissionPrompt` to `true` in `~/.claude/settings.json`, so later sessions skip the dialog. To see the dialog again, remove the key from that file or set it to `false`. If the dialog still doesn't appear, check the other settings files that the [`skipDangerousModePermissionPrompt` reference](/docs/en/settings-reference) lists.
* **If you decline**: Claude Code exits.

If you pass [`--setting-sources`](/docs/en/cli-reference) without `user`, the dialog can appear again although you accepted it earlier. To skip it, add `user`, as in `--setting-sources user,project`.

In [non-interactive mode](/docs/en/headless) no dialog is shown.

A [background session](/docs/en/agent-view) honors your acceptance when it's recorded in user or managed settings:

* With no acceptance recorded, `claude --bg --permission-mode bypassPermissions` is refused. Accept the dialog in an interactive session first.
* With `skipDangerousModePermissionPrompt` set only in `.claude/settings.local.json`, the background session starts with the bypass request ignored (section: Bypass permissions ignored in a background session):

  * With `--allow-dangerously-skip-permissions` ignored, `bypassPermissions` is left out of its `Shift+Tab` cycle.
  * With `--permission-mode bypassPermissions` or `--dangerously-skip-permissions` ignored, the session starts in Manual mode instead.

  Add `"skipDangerousModePermissionPrompt": true` to `~/.claude/settings.json`, then start a new background session.

On Linux and macOS, this message means you started or allowed `bypassPermissions` mode as root or under `sudo`:

```text theme={null}
--dangerously-skip-permissions cannot be used with root/sudo privileges for security reasons
```

Start Claude Code again as a non-root user. To run autonomously in a container, use the [dev container](/docs/en/devcontainer) configuration, which runs Claude Code as a non-root user.

[Cloud sessions](/docs/en/claude-code-on-the-web) don't honor `defaultMode: "bypassPermissions"` or `"dontAsk"` from your settings files, so a repository's checked-in settings can't start a cloud session in bypass-permissions mode. The setting is ignored silently and the session starts in the permission mode shown in the mode dropdown instead. See Switch permission modes for which modes cloud sessions offer.

> [!WARNING]
>
> Most tool calls run unreviewed in `bypassPermissions` mode, so prompt injection or unintended actions can go unchecked. For background safety checks with far fewer permission prompts, use auto mode instead. Administrators can block this mode by setting `permissions.disableBypassPermissionsMode` to `"disable"` in [managed settings](/docs/en/managed-settings).

### Restricted mode refuses bypassPermissions

Claude Code refuses `bypassPermissions` in a session you start with [`--restricted`](/docs/en/cli-reference). `--restricted` requires Claude Code v2.1.248 or later. If you see `Error: bypassPermissions not supported in restricted mode`, remove the flag or setting that enables `bypassPermissions`, such as `--dangerously-skip-permissions`. To keep `bypassPermissions`, start without `--restricted` or [`CLAUDE_CODE_RESTRICTED`](/docs/en/env-vars) instead.

### Bypass permissions ignored in a background session

This notice means the [background session](/docs/en/agent-view) didn't find your acceptance of the bypass permissions warning in user or managed settings, so it ignored the bypass request made at launch:

```text theme={null}
Bypass permissions was requested at launch and ignored · if that was you, ~/.claude/settings.json needs "skipDangerousModePermissionPrompt": true
```

Add `"skipDangerousModePermissionPrompt": true` to `~/.claude/settings.json`, then start a new background session.

### `claude agents` shows the bypass permissions warning that interactive sessions skip

If [`claude agents`](/docs/en/agent-view) shows the bypass permissions warning although your interactive sessions skip it, check whether `skipDangerousModePermissionPrompt` is set in `.claude/settings.local.json` or a `--settings` file. Interactive sessions count the key there as your acceptance of the warning, and `claude agents` doesn't. Whether or not you find it there, accept the warning to add the key to `~/.claude/settings.json`, where `claude agents` looks for it.

## Protected paths

A small set of paths holds repository state and Claude's own configuration, so each mode has its own rule for writes to them:

| Mode | Protected-path writes |
| :- | :- |
| `default`, `acceptEdits` | Prompted |
| `plan` | Can be allowed in interactive terminal sessions with bypass permissions (section: Skip all checks with bypassPermissions mode) available. Otherwise, routed to the classifier when it reviews commands during planning (section: Analyze before you edit with plan mode), and prompted when it doesn't |
| `auto` | Routed to the classifier, which decides |
| `dontAsk` | Denied |
| `bypassPermissions` | Allowed |

In a session started with [`--restricted`](/docs/en/cli-reference), which requires Claude Code v2.1.248 or later, the classifier can't approve protected-path writes.

While [`permissions.blockWritesOutsideWorkingDirectories`](/docs/en/settings-reference) is on, Claude Code refuses `Write`, `Edit`, and `NotebookEdit` writes to settings files in every permission mode.

In the modes that route protected-path writes to the classifier, a write that the [symlink check](/docs/en/permissions) resolves to a protected path prompts you instead when the path Claude requested isn't itself protected.

[`permissions.allow`](/docs/en/permissions) rules in settings files do not pre-approve protected-path writes. The safety check runs before Claude Code evaluates allow rules from settings, so an entry such as `Edit(.claude/**)` in `~/.claude/settings.json` or `.claude/settings.json` does not change the per-mode outcome in the table above. In permission modes that prompt, the prompt for a write to the project's `.claude/` folder or to `~/.claude/` can offer one of these session-scoped options:

* For the project's `.claude/` folder: **Yes, and allow Claude to edit files in this project's .claude folder for this session**
* For `~/.claude/`: **Yes, and allow Claude to edit files in its \~/.claude folder for this session**

Protected directories include the following:

* `.git`
* `.config/git`
* `.vscode`
* `.idea`
* `.husky`
* `.cargo`
* `.devcontainer`
* `.yarn`
* `.mvn`
* `.claude`, with a few exceptions, such as:
  * Claude's own git worktrees under `.claude/worktrees/`
  * The current session's own plan files in `~/.claude/plans/`, or in the [`plansDirectory`](/docs/en/settings-reference) you set
  * A [background session](/docs/en/agent-view)'s own scratch directory at `~/.claude/jobs/<id>/tmp/`
  * Markdown files in the project's [auto memory](/docs/en/memory) directory, such as `~/.claude/projects/<project>/memory/`, in a session started without `--restricted`
  * Markdown files in a [subagent memory](/docs/en/sub-agents) directory, such as `.claude/agent-memory/`, in a session started without `--restricted`
* A directory you loaded with [`--plugin-dir`](/docs/en/plugins/mods/create), because Claude Code reloads and runs a mod's code from it when a file changes
* The folder of an enabled plugin that [loads in place](/docs/en/plugins/loading) from a local marketplace, or the plugin's [components](/docs/en/plugins/components) when you start Claude Code inside that folder. When `plan` mode routes protected-path writes to the classifier, an edit to the plugin's files can prompt you instead. Requires Claude Code v2.1.339 or later
* `~/.claude/dev-mods/`, or `dev-mods/` in the directory [`CLAUDE_CONFIG_DIR`](/docs/en/env-vars) points to, where Claude saves the [mods it writes for you](/docs/en/plugins/mods/create)

Protected files include the following:

* `.gitconfig`, `.gitmodules`
* `.bashrc`, `.bash_profile`, `.bash_login`, `.bash_aliases`, `.bash_logout`, `.zshrc`, `.zprofile`, `.zshenv`, `.zlogin`, `.zlogout`, `.profile`, `.envrc`
* `.npmrc`, `.yarnrc`, `.yarnrc.yml`, `.pnp.cjs`, `.pnp.loader.mjs`, `.pnpmfile.cjs`, `bunfig.toml`, `.bunfig.toml`
* `.bazelrc`, `.bazelversion`, `.bazeliskrc`
* `.pre-commit-config.yaml`, `lefthook.yml`, `lefthook.yaml`, `.lefthook.yml`, `.lefthook.yaml`
* `gradle-wrapper.properties`, `maven-wrapper.properties`
* `.devcontainer.json`
* `.ripgreprc`, `pyrightconfig.json`
* `.mcp.json`, `.claude.json`
* `remote-settings.json`, the stored copy of your organization's [server-managed settings](/docs/en/server-managed-settings), and the signature, sync, and consent files Claude Code keeps with it, in `~/.claude` or the directory [`CLAUDE_CONFIG_DIR`](/docs/en/env-vars) points to
* A file you passed to [`--settings`](/docs/en/cli-reference), `--mcp-config`, or `--agents` when you started the session
* The file that your user, project, or local [settings file](/docs/en/settings) points to when the settings file is itself a symbolic link, for example into a dotfiles repository. In the modes that route protected-path writes to the classifier, a write to this file prompts you instead, even when an allow rule matches. If the file's own path is also that of a settings file, such as `.claude/settings.json` in another folder, the write goes to the classifier as other protected-path writes do

## Critical paths

Critical paths are the directories Claude Code protects from `rm` and `rmdir` commands, such as the filesystem root, your home directory, and your working directory. Claude Code checks these commands before they run, and no [allow rule](/docs/en/permissions) approves one whose target it recognizes as a critical path. The check can miss some commands, so it doesn't replace an operating-system control such as [sandboxing](/docs/en/sandboxing).

A critical-path removal is an `rm` or `rmdir` command whose target Claude Code recognizes as a critical path. No [`PreToolUse` hook](/docs/en/permissions) that returns `"allow"` approves one either. An allow rule or `PreToolUse` hook can't approve one even in the permission modes that skip other prompts.

> [!WARNING]
>
> A command the check misses gets no special handling, so anything that approves Bash commands in your session can approve it with no prompt. That includes an allow rule, `bypassPermissions` mode, and the sandbox's [auto-allow mode](/docs/en/sandboxing). The check applies to `rm` and `rmdir`, so other approved commands can delete critical paths too.
>
> Outside plan mode, and outside auto mode from v2.1.345, the sandbox's auto-allow mode can also approve some removals the check recognizes inside inline scripts (section: Removals inside nested commands and inline scripts), with no prompt.

These controls apply whether or not the check recognizes a command:

* **Deny rules**: a [deny rule](/docs/en/permissions) that matches the command blocks it, though a [mod](/docs/en/plugins/mods/overview) you installed can still approve [some of those calls](/docs/en/permissions)
* **Sandboxing**: [sandboxing](/docs/en/sandboxing) has the operating system limit which paths Bash commands can write to. Sandboxed commands can still delete your working directory
* **Strict sandbox mode**: by default a sandboxed command can be [retried outside the sandbox](/docs/en/sandbox-setup), and an allow rule or `bypassPermissions` mode can approve that retry with no prompt. [Strict sandbox mode](/docs/en/sandbox-setup) turns the retry off

What happens to a removal that Claude Code recognizes depends on your permission mode (section: Critical-path removals in each permission mode). `Remove-Item` and the `cmd` removal built-ins have their own checks, covered in Remove-Item in PowerShell.

### Which paths are critical

Claude Code treats an `rm` or `rmdir` target as a critical path when it is any of the following:

* The filesystem root
* Top-level directories, meaning any direct child of the root, such as `/usr`, `/etc`, or `/data`
* Your home directory. On Windows, its 8.3 short name counts too, such as `C:\Users\LONGNA~1`
* Windows drive roots and their top-level directories, such as `C:\` and `C:\Windows`. Spellings such as `\\?\C:\` and `\\localhost\C$` count as `C:\`
* Your working directory and its parents
* Your additional working directories and their parents, but only when the removal is a glob under one of them, such as `rm -rf <dir>/*`. `rm -rf <dir>` on the directory itself doesn't trigger this check

For mounted drive paths such as `/mnt/c` or `/Volumes/USB`, see The mounted drive prompt.

The checks on the home directory's 8.3 short name and on the `\\?\C:\` and `\\localhost\C$` spellings require Claude Code v2.1.292 or later.

### Other targets that count as critical paths

Claude Code also treats the following `rm` and `rmdir` targets as critical paths. The last column says why each one counts.

| Target | Example | Why it counts |
| :- | :- | :- |
| A glob or trailing slash directly under a shell variable | `rm -rf "$DIR"/*` | The command becomes a removal from the filesystem root when the variable is empty |
| The same form under a positional parameter such as `$1` or `$@`, when nothing in the command gives it a value | `rm -rf "$1"/*` | The command expands to a removal from the root |
| A shell variable followed by one common top-level directory name, such as `mnt`, `tmp`, `usr`, or `Users` | `rm -rf "$TMPDIR/mnt"` | When the variable expands empty, the command removes `/mnt` |
| A variable that the same command assigns from a directory-printing substitution, such as `$(pwd)` or `$(git rev-parse --show-toplevel)` | `D=$(pwd); rm -rf "$D"` | The value can name your working directory or repository root |
| A target that is only the output of a command substitution, when the `rm` is recursive | `rm -rf "$(pwd)"` | Claude Code can't check the target before the command runs |
| A trailing command substitution after a critical path | `rm -rf ~/$(cmd)` | Claude Code checks the path that would remain if the substitution expanded empty, here your home directory |
| A target that is only backslashes | `rm -rf "\\"` | Git Bash on Windows reads a lone backslash as the current drive's root, so the check applies on every platform |
| A Windows path that names a volume by GUID instead of a drive letter | `rm -rf '\\?\Volume{GUID}\work\build'` | The path doesn't say which drive it's on, so it could be a critical path. Requires Claude Code v2.1.292 or later |
| Some targets that end in `/*` or `/*/` | `rm -rf logs/*/*`, `rm -rf logs/*/`, `cd logs && rm -rf a/*` | Claude Code can't tell before the command runs which directories they reach |

To turn off the check on a target that is only command substitution output, set [`CLAUDE_CODE_DISABLE_SUBSTITUTION_RM_PROMPT=1`](/docs/en/env-vars) in the environment that launches Claude Code.

### Removals inside nested commands and inline scripts

Claude Code also looks inside these constructs:

* **Nested commands**: a subshell with `(...)`, a brace group with `{ ...; }`, command substitution with `$(...)` or backticks, or process substitution with `<(...)`. Claude Code finds a critical-path removal whether it sits inside the nested form, as in `(rm -rf ~)` or `echo "$(rm -rf ~)"`, or elsewhere in the same command.
* **Inline scripts**: a script passed to `sh`, `bash`, `zsh`, or a similar POSIX shell with `-c`, as in `bash -c 'rm -rf ~'`.
  * When the script is double-quoted, the invoking shell expands its variables before the inner shell receives the script. In `find . -name '*.tmp' -exec sh -c "rm -rf \"$1\"/*" _ {} \;`, the command expands to a removal from the filesystem root once per match, and Claude Code treats it as a critical-path removal.
  * A single-quoted script that binds `$1` to a real value, as `sh -c 'rm -rf "$1"/*' _ {}` does, isn't flagged.
  * If you see `This shell -c script runs rm and could not be checked`, read the script before you approve it. The command counts as a critical-path removal (section: Critical-path removals in each permission mode).

To turn off the check on a critical path typed directly in a `-c` script, such as `~`, set [`CLAUDE_CODE_DISABLE_INLINE_SHELL_RM_PROMPT=1`](/docs/en/env-vars) in the environment that launches Claude Code.

### Rewrite a flagged command

How to rewrite a command so it passes the check depends on which of the other targets (section: Other targets that count as critical paths) it uses:

* **A glob or trailing slash under a variable such as `$DIR`**: guard each expansion so the shell stops with an error when the variable is unset or empty, as in `rm -rf "${DIR:?}"/*`, or use a literal path. A removal whose expansions are all guarded that way passes this check, so in `bypassPermissions` mode it runs without a prompt unless another critical-path (section: Critical paths) check flags it.
* **A glob or trailing slash under a variable that is normally set, such as `$HOME`**: use a literal path.
* **A variable assigned from a directory-printing substitution**: use a literal path. A `"${D:?}"` guard doesn't clear this check, because the variable isn't empty.
* **A target that is only command substitution output**: run the substitution on its own first, then remove the literal paths it prints. The prompt tells Claude to do the same.

For a glob or trailing slash under a variable, the prompt names the flagged `rm` and says how to rewrite it so the check passes.

### The `Dangerous rm operation not ruled out` prompt

The full reason reads:

```text theme={null}
Dangerous rm operation not ruled out — the shell may read this command differently than it was parsed
```

This reason means the shell may read the command differently than Claude Code did, so a removal could sit in an unchecked part, even with no `rm` present. In `auto` or `bypassPermissions` mode, a denial with this sentence comes from the same check:

```text theme={null}
This command could not be checked for dangerous rm operations: the shell may read it differently than it was parsed.
```

Claude Code handles the command as a critical-path removal in your permission mode (section: Critical-path removals in each permission mode). You can't approve the command with a `Bash` or `Bash(*)` allow rule, sandbox [auto-allow mode](/docs/en/sandbox-setup), or a `PreToolUse` hook returning `"allow"`. Read the command, then approve the prompt. After a denial, you can run it in your shell.

### The mounted drive prompt

The mounted drive prompt appears on macOS, Linux, and WSL when a recursive `rm` targets a listed mounted drive path (section: Paths that get the mounted drive prompt), such as `/mnt/c` or `/Volumes/USB/build`. Its reason reads `Dangerous rm operation on mounted drive path: <path>`. A `/*` target gets the prompt without the recursive flag, since Claude Code reads `rm /Volumes/USB/build/*` as a removal of `/Volumes/USB/build`.

Even with an allow rule for `rm`, Claude Code handles the command as a critical-path removal (section: Critical paths): a prompt or a denial depending on your permission mode (section: Critical-path removals in each permission mode). Approve the prompt to let the `rm` run, or turn the prompt off (section: Turn off the mounted drive prompt).

#### Paths that get the mounted drive prompt

This table lists the path shapes that trigger the mounted drive prompt as the target of a recursive `rm` or `/*` removal.

Each placeholder, such as `<drive>` or `<name>`, stands for exactly one path segment:

| Under | Path shapes that get the prompt | Examples |
| :- | :- | :- |
| `/Volumes` | `/Volumes/<drive>`, `/Volumes/<drive>/<name>` | `/Volumes/USB`, `/Volumes/USB/build` |
| `/System/Volumes` | `/System/Volumes`, `/System/Volumes/<volume>`, `/System/Volumes/<volume>/<name>` | `/System/Volumes/Data` |
| `/media` | `/media/<user>`, `/media/<user>/<drive>`, `/media/<user>/<drive>/<name>` | `/media/alex` |
| `/run/media` | `/run/media`, `/run/media/<user>`, `/run/media/<user>/<drive>`, `/run/media/<user>/<drive>/<name>` | `/run/media/alex/USB/build` |
| `/mnt` | `/mnt/<name>`, and `/mnt/<letter>/<name>` under a one-letter mount such as WSL's `/mnt/c` | `/mnt/data`, `/mnt/c/Users` |

For a recursive or non-recursive `rm` on `/Volumes`, `/media`, or `/mnt` itself, you see the critical path (section: Which paths are critical) reason `Dangerous rm operation on critical path: <path>` instead.

A relative target counts from your working directory, so `rm -rf build` while you work in `/Volumes/USB` targets `/Volumes/USB/build` and gets the prompt.

#### Turn off the mounted drive prompt

To stop getting the mounted drive prompt while prompts from other causes (section: Removals that still prompt with the mounted drive prompt off) stay, start Claude Code with [`CLAUDE_CODE_DISABLE_MOUNTED_DRIVE_RM_PROMPT=1`](/docs/en/env-vars) in its environment. For example, set the variable in [your shell](/docs/en/env-vars) and start `claude` from it:

```bash theme={null}
export CLAUDE_CODE_DISABLE_MOUNTED_DRIVE_RM_PROMPT=1
claude
```

In a session started that way, the mounted drive prompt stops for a whole drive such as `/Volumes/USB` and for the other listed paths (section: Paths that get the mounted drive prompt). If you allow `Bash(rm *)`, use Manual mode, and work in `/Volumes/USB`, then `rm -rf build` runs with no prompt.

A prompt that still shows `Dangerous rm operation on mounted drive path` means the variable isn't reaching the session:

* **Variable in a settings file**: Claude Code [ignores the variable in a settings file's `env` block](/docs/en/settings-reference), whichever kind of settings file, so set the variable where you start `claude` instead
* **Session started without the variable**: start `claude` again from an environment where the variable is set, since a running session doesn't pick it up

#### Removals that still prompt with the mounted drive prompt off

In Manual mode with an allow rule for `rm`, an `rm` on a mounted drive path can still prompt, without the `Dangerous rm operation on mounted drive path` reason:

* **Target outside your working directories**: `rm -rf /Volumes/USB/other` while you work in `/Volumes/USB/project` gets a prompt. To stop that prompt, [add a directory that contains the target](/docs/en/permissions) to the session
* **Target with a `*`**: `rm -rf build/*` gets a prompt. Approve that prompt to run the command, or ask Claude to name each target without a `*`
* **Target that is a critical path**: `/mnt` itself and your working directory itself stay critical paths (section: Which paths are critical), so `rm -rf` on either gets a prompt. Approve that prompt to let the `rm` run

### Critical-path removals in each permission mode

In `auto` mode, the classifier can approve or block some critical-path (section: Other targets that count as critical paths) `rm` commands whose target Claude Code can't check in advance, such as `rm -rf "$DIR"/*`. By default, the classifier approves or blocks those commands only in these sessions:

* A [cloud session](/docs/en/claude-code-on-the-web)
* A session on macOS, Linux, or WSL with Claude Code v2.1.340 or later and [feature-flag fetching](/docs/en/env-vars)
* A session that runs `rm` in Git Bash on native Windows, with Claude Code v2.1.358 or later and feature-flag fetching
* A local session in [Claude Desktop on 3P](https://claude.com/docs/third-party/claude-desktop/overview), with [Claude Code](/docs/en/desktop) v2.1.347 or later on macOS or Linux, or v2.1.358 or later on Windows

For a critical-path removal the classifier doesn't decide, the outcome depends on your permission mode:

| Mode | Outcome |
| :- | :- |
| `default`, `acceptEdits` | Asks you to approve it |
| `plan` | Asks you to approve it. When the classifier reviews commands during planning (section: Analyze before you edit with plan mode) and no bypass permissions are available, handles it as in `auto` mode |
| `auto` | Asks you to approve it in the terminal, with a time limit (section: Time limits and denials in auto and bypassPermissions modes). Denies it when that permission prompt isn't available, such as outside the terminal, or for an [in-process teammate](/docs/en/agent-teams) or a subagent started in the background |
| `dontAsk` | Denies it |
| `bypassPermissions` | In the terminal, asks you to approve it. See the time limit and what happens elsewhere (section: Time limits and denials in auto and bypassPermissions modes) |

If an explicit [ask rule](/docs/en/permissions) matches the command, Claude Code asks you instead, even in `auto` mode and without a time limit. In modes that ask, a [`PermissionRequest` hook](/docs/en/hooks) can answer the prompt. In `auto` mode with no matching ask rule, Claude Code can ignore the hook's `"allow"`, and you then answer the prompt yourself.

To run these removals with no prompt in `bypassPermissions` mode, see Turn off the critical-path removal prompt (section: Turn off the critical-path removal prompt in bypassPermissions mode). Outside plan mode, and outside auto mode from v2.1.345, the sandbox's auto-allow mode can approve some removals in inline scripts (section: Critical paths) with no prompt.

### Time limits and denials in auto and bypassPermissions modes

In `auto` and `bypassPermissions` modes, the terminal's permission prompt for a critical-path (section: Which paths are critical) removal can show a two-minute countdown:

* If the countdown runs out before you answer, Claude Code denies the command and tells Claude what to do instead, so an unattended session keeps working.
* Press any key while the prompt is open to stop the countdown and keep the prompt waiting for your answer.
* After three of these prompts run out unanswered in a session, Claude Code stops showing them and immediately denies the removals it would have prompted for. Sending a new message starts the count over.
* In `bypassPermissions` mode, a permission prompt from an [in-process teammate](/docs/en/agent-teams) or a [subagent started in the background](/docs/en/sub-agents) has no countdown. For the `auto` mode denial in these cases, see Critical-path removals in each permission mode.

The time limit applies in Claude Code v2.1.281 and later, and so does the `auto` mode denial outside the terminal.

Away from the terminal, you don't get that prompt:

| Where | `auto`, unless the classifier decides (section: Critical-path removals in each permission mode) | `bypassPermissions` |
| :- | :- | :- |
| [VS Code extension](/docs/en/vs-code)'s chat panel | Denies it | Denies it unless a [`PermissionRequest` hook](/docs/en/hooks) allows it |
| [Desktop app](/docs/en/desktop) | Denies it | Denies it unless a `PermissionRequest` hook allows it |
| [`-p` run](/docs/en/headless) or [Agent SDK session](/docs/en/agent-sdk/permissions) | Denies it | Your [`--permission-prompt-tool`](/docs/en/cli-reference) or [`canUseTool` callback](/docs/en/agent-sdk/user-input) decides. With neither, or under [`--permission-prompts none`](/docs/en/headless), denies it unless a `PermissionRequest` hook allows it. To run these removals with no prompt instead, see Turn off the critical-path removal prompt (section: Turn off the critical-path removal prompt in bypassPermissions mode) |

Wherever the removal is denied, you can read the whole command and run it in your shell.

To change what you get in each mode, set [`CLAUDE_CODE_DISABLE_DANGEROUS_RM_TIMEOUT`](/docs/en/env-vars) to `1`:

* **`bypassPermissions`**: the terminal prompt has no time limit, and the VS Code chat panel asks you
* **`auto`**: the classifier decides, in the terminal, the VS Code chat panel, `-p` runs and Agent SDK sessions

Set it in the environment that starts Claude Code, such as your shell or the SDK's `env` option, not in a Claude Code settings file.

For the chat panel, add the variable to [`claudeCode.environmentVariables`](/docs/en/vs-code-settings) in VS Code's own user `settings.json`, then start a new conversation:

```json theme={null}
{
  "claudeCode.environmentVariables": [
    { "name": "CLAUDE_CODE_DISABLE_DANGEROUS_RM_TIMEOUT", "value": "1" }
  ]
}
```

### Turn off the critical-path removal prompt in bypassPermissions mode

To run Bash `rm` and `rmdir` commands that target critical paths with no prompt in `bypassPermissions` mode, start Claude Code with [`CLAUDE_CODE_EVEN_MORE_DANGEROUSLY_SKIP_PERMISSIONS=1`](/docs/en/env-vars) in its environment. This requires Claude Code v2.1.311 or later. Claude Code reads the variable from the launch environment only and [ignores it in a settings file's `env` block](/docs/en/settings-reference). For example, set it in [your shell](/docs/en/env-vars) and start `claude` from there:

> [tab] macOS, Linux, WSL
>
> ```bash theme={null}
> export CLAUDE_CODE_EVEN_MORE_DANGEROUSLY_SKIP_PERMISSIONS=1
> claude --permission-mode bypassPermissions
> ```

> [tab] Windows PowerShell
>
> ```powershell theme={null}
> $env:CLAUDE_CODE_EVEN_MORE_DANGEROUSLY_SKIP_PERMISSIONS = "1"
> claude --permission-mode bypassPermissions
> ```

> [tab] Windows CMD
>
> ```batch theme={null}
> set CLAUDE_CODE_EVEN_MORE_DANGEROUSLY_SKIP_PERMISSIONS=1
> claude --permission-mode bypassPermissions
> ```

> [!WARNING]
>
> With this variable set, you lose a safety prompt for destructive deletes: a command such as `rm -rf ~` can run without asking you. Set it only in an isolated environment (section: Skip all checks with bypassPermissions mode) whose contents you can afford to lose.

Removals run with no prompt only in `bypassPermissions` mode itself, not in plan mode, and only for what the critical-path check flags in the Bash and [Monitor](/docs/en/tools-reference) tools. That includes commands Claude Code can't fully parse, which also run with no prompt.

#### Startup notices about the critical-path removal prompt

To check whether `CLAUDE_CODE_EVEN_MORE_DANGEROUSLY_SKIP_PERMISSIONS` is working, read the line Claude Code prints at startup. In a `-p` run, it's on stderr. In an Agent SDK app, pass the [`stderr` option](/docs/en/agent-sdk/typescript) to read it. The line says one of these:

* **`is set, so dangerous rm commands can run without a prompt`**: removals can run with no prompt once managed settings and plugin hooks have loaded. If removals keep getting a prompt or denial, see Why the critical-path removal prompt stays on
* **`has no effect in this session`** or **`has no effect on dangerous rm commands in this session`**: removals keep their usual prompt or denial for the whole session. To change that, find your case under Why the critical-path removal prompt stays on
* **`has no effect while the Windows registry cannot be read for managed settings`**: removals keep their usual prompt or denial, and the variable takes effect with no restart if a later read of the registry succeeds. If removals keep getting a prompt or denial, see Why the critical-path removal prompt stays on

A missing line doesn't mean the prompt is on: an Agent SDK app with no `stderr` option sees no line, and removals can still run with no prompt. Otherwise, check that you set the variable in the launch environment, that the session can enter `bypassPermissions` mode (section: Skip all checks with bypassPermissions mode), and that `claude` isn't inside another session. Some sessions start without the variable (section: Why the critical-path removal prompt stays on).

If you see one of these lines and didn't set the variable, find where it's set, such as your shell profile, and remove it.

#### Why the critical-path removal prompt stays on

If `CLAUDE_CODE_EVEN_MORE_DANGEROUSLY_SKIP_PERMISSIONS` has no effect and removals keep their usual prompt or denial (section: Critical-path removals in each permission mode), check for causes such as these:

* **Something else handles permission prompts**: a [`--permission-prompt-tool`](/docs/en/cli-reference) or an Agent SDK [`canUseTool` callback](/docs/en/agent-sdk/user-input) without [`--permission-prompts none`](/docs/en/headless), a [`PermissionRequest` hook](/docs/en/hooks) with any matcher, or a [mod](/docs/en/plugins/mods/events) that handles that event. Remove the hook, mod, tool, or callback and restart `claude`
* **The [VS Code extension](/docs/en/vs-code)'s chat panel or the [Desktop app](/docs/en/desktop) runs the session**: start `claude` in a terminal instead, such as an IDE's integrated terminal
* **A rule covers Bash, Edit, or Read**: a [deny or ask rule](/docs/en/permissions) that targets one of these tools, at launch or once Claude Code reads it during the session, even if you remove it later. Remove the rule and restart `claude`. To leave a tool out, use [`--tools`](/docs/en/cli-reference) instead of a deny rule
* **[`permissions.blockReadsOutsideWorkingDirectories`](/docs/en/settings-reference) is on**: remove the setting from every settings file that sets it to `true`, then restart `claude`
* **`claude` runs inside another session**: a `claude` started from a session's Bash tool or a hook, even with the variable on its command line. Start `claude` from your own shell. Don't rely on this nested-session limit as a security boundary
* **A `PreToolUse` hook answers `ask` for a removal**: change what the hook returns
* **Claude Code starts the session for you**: [background sessions](/docs/en/agent-view), [agent team](/docs/en/agent-teams) teammates in split panes, and sessions a [Remote Control](/docs/en/remote-control) server creates start without the variable. Start `claude` from your own shell
* **Managed settings can't be read**: Claude Code hasn't successfully read your [managed settings](/docs/en/managed-settings) sources. If server-managed settings keep failing to load, see [Remote managed settings failed to load](/docs/en/errors). For any other failure that isn't a registry query, ask whoever manages that source to fix it
* **The Windows registry can't be queried**: on Windows and in WSL, the variable needs an answer from the registry, even when [WSL doesn't use it for settings](/docs/en/settings-reference). The query can fail for the whole session in a container on a WSL2 kernel, or in WSL when Windows isn't in English or interop is off. If interop is off, turn it on. Otherwise, run those removals yourself

### Remove-Item in PowerShell

When you enable the [PowerShell tool](/docs/en/tools-reference), Claude Code gives `Remove-Item` and the `cmd` built-ins `rd`, `rmdir`, `del`, and `erase` their own checks, separate from the `rm` critical-path list. For `Remove-Item`, the outcome depends on the target, and the first matching case applies:

* **System paths**: the filesystem root and its top-level directories, drive roots and their top-level directories, and your home directory. Claude Code denies the command in every mode, without asking you.
* **Wildcards**: a bare `*`, or any target ending in `/*` or `\*`, including a glob under a shell variable such as `$dir/*`. Claude Code denies the command in every mode, without asking you, before the classifier sees it.
* **Your working directory or one of its parents, with `-Recurse`**: Claude Code treats the command like any other that needs approval in your permission mode, so it asks you in modes that ask, sends it to the classifier in `auto` mode, and denies it in `dontAsk` mode. `bypassPermissions` mode skips this check.

The system-paths case also applies to `rd`, `rmdir`, `del`, and `erase` when Claude runs them through `cmd`, as in `cmd /c rd /s /q C:\Users`. By default, Claude Code denies such a command in every mode, without asking you. This `cmd` check requires Claude Code v2.1.283 or later.

When judging a `cmd` target, Claude Code treats a PowerShell variable that follows literal text as empty. That makes `cmd /c rd /s /q "C:\$name"` a removal of `C:\`, so it is denied too. A trailing wildcard counts as the folder it empties, so `cmd /c del /q C:\*` is denied and `cmd /c del /q dist\*` in your project is not.

To turn the `cmd` check off, set [`CLAUDE_CODE_DISABLE_POWERSHELL_CMD_RM_DENY=1`](/docs/en/env-vars) in the environment that launches Claude Code. Claude Code ignores this variable in a settings file's `env` block. `Remove-Item` on a system path stays denied either way.

## See also

* [Permissions](/docs/en/permissions): allow, ask, and deny rules; managed policies
* [Configure auto mode](/docs/en/auto-mode-config): tell the classifier which infrastructure your organization trusts
* [Hooks](/docs/en/hooks): custom permission logic via `PreToolUse` and `PermissionRequest` hooks
* [Security](/docs/en/security): safeguards and best practices
* [Sandboxing](/docs/en/sandboxing): filesystem and network isolation for Bash commands
* [Non-interactive mode](/docs/en/headless): run Claude Code with the `-p` flag


Source: https://code.claude.com/docs/en/auto-mode-classifier-billing

# Auto mode classifier request charges

> Resolve Claude Code's auto mode notice saying this session isn't eligible: what it means, why it appears, and what to do.

In [auto mode](/docs/en/permission-modes), a classifier checks actions such as shell commands and network requests before they run. Wherever [server-side checks are on](/docs/en/permission-modes), the server performs most of those checks as part of the session's own model requests.

This notice means the server's checks aren't reaching your session, so Claude Code is making its own classifier requests instead:

```text theme={null}
We're changing auto mode to no longer charge for classifier requests in Claude Code. However, this session isn't eligible.
```

Auto mode keeps working, and on your account those requests count toward your token usage as before, unless the API has stopped accepting them (section: Stop approval prompts behind a gateway).

The most common cause is an LLM gateway or proxy between Claude Code and the API, and when Claude Code can identify one, the notice names it. Press **Enter** to continue. If a gateway is the cause, see Make the session eligible to keep the notice from appearing in new sessions.

## Respond to the notice

When you see the notice at the Claude Code prompt, Claude Code pauses the action it was about to check until you answer:

* **Press Enter to continue**: the paused action and the rest of the session use Claude Code's own classifier requests, billed as token usage as before, unless the API has stopped accepting them (section: Stop approval prompts behind a gateway). The notice doesn't appear again in that session. When the notice named a gateway, acknowledging it keeps it from reappearing on this machine for 24 hours.
* **Press Esc or Ctrl+C to cancel**: the paused action doesn't run and the current turn stops, with the session still in auto mode. The notice appears again before the next checked action.
* **Stop using auto mode**: after you answer, switch permission modes with `Shift+Tab`.

Your session continues in auto mode when the notice can't wait for an answer, as in [non-interactive mode](/docs/en/headless). On v2.1.337 or later, if the API has stopped accepting Claude Code's own classifier requests (section: Stop approval prompts behind a gateway), Claude Code can deny the actions auto mode would check.

With `-p`, look for the notice's text on stderr. In `stream-json` output, the notice is a `system` warning message, which Agent SDK applications can read from the message stream. After you acknowledge a notice naming a gateway, Claude Code can skip the notice's text on this machine for 24 hours.

## Stop approval prompts behind a gateway

When server-side checks aren't reaching your session and the API has stopped accepting Claude Code's fallback classifier requests, you approve most actions auto mode would check, or they're denied. In a terminal, you see `Auto mode can't check actions in this session, so this one needs your approval`. On v2.1.337 or later, the VS Code panel and the Desktop Code tab ask too.

On v2.1.337 or later, Claude Code denies an action instead of asking in `-p` runs, background sessions, [agent teammates' split panes](/docs/en/agent-teams), Desktop routines, and, by default, the Agent SDK. It also denies instead of asking if `autoMode.soft_deny` or `autoMode.hard_deny` rules come from managed settings or the `--settings` flag.

On v2.1.337 or later, follow these steps to stop the prompts or denials:

1. Have your gateway pass the server's checks through, as Make the session eligible describes.
2. Remove `CLAUDE_CODE_AUTO_MODE_SERVER=0` if you set it, and `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS=1` if your gateway doesn't need it. Either variable can turn the server's checks off, and the `0` doesn't stop the prompts or denials.
3. Restart Claude Code. `/clear` isn't enough.

Pressing **Enter** at the classifier charge notice doesn't stop these prompts. If Claude Code offers to switch you to accept edits mode, that mode has no safety check.

## Make the session eligible

If a gateway keeps auto mode's server-side checks from reaching your sessions and you don't run it, send the requirements below to your company's admin or your gateway provider. Where [the upstream accepts the format that the gateway receives](/docs/en/llm-gateway-protocol), Claude Code expects the gateway to pass requests and responses through unchanged, as the [gateway compatibility guide](/docs/en/llm-gateway-protocol) describes:

* **Requests**: to let the checks through, the gateway forwards both the `anthropic-beta` header and the `safeguards` body field unchanged, because [the two travel as a pair](/docs/en/llm-gateway-protocol). On the [Amazon Bedrock InvokeModel format](/docs/en/llm-gateway-protocol), it forwards the `anthropic_beta` body field in place of the header.
* **Responses**: the gateway returns responses and streaming events without dropping fields or rewriting tool-use IDs. To let the checks' results through, it keeps the `safeguard_results` field.

Once your gateway does this, remove [`CLAUDE_CODE_AUTO_MODE_SERVER=0`](/docs/en/env-vars) if you set it. New sessions then use the server's checks again. `CLAUDE_CODE_AUTO_MODE_SERVER` is a temporary setting and may be removed in a later release.

Before February 16, 2027, if you set `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS=1` and leave `CLAUDE_CODE_AUTO_MODE_SERVER` unset, you turn the server's checks off, except as [Disable pre-release capabilities](/docs/en/llm-gateway-protocol) describes.

### When Claude Code's own classifier requests end

From February 16, 2027, at 18:00 UTC, if you set `CLAUDE_CODE_AUTO_MODE_SERVER=0`, Claude Code v2.1.345 or later no longer sends its own classifier requests, on any provider. Outside [cloud sessions](/docs/en/claude-code-on-the-web), Claude Code also ignores the `0` from that date and asks the server to check each action that needs a check. To avoid those checks for most actions, use [Manual or Accept edits mode](/docs/en/permission-modes).

On the Anthropic API, directly or through `ANTHROPIC_BASE_URL`, the server's checks also stay on from February 16, 2027, if you set `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS=1`. Behind a gateway, approval prompts (section: Stop approval prompts behind a gateway) or denials can already replace Claude Code's own classifier requests, whatever `CLAUDE_CODE_AUTO_MODE_SERVER` is set to.

#### Keep auto mode's checks

To keep auto mode's checks, follow these steps before February 16, 2027:

1. Update each Claude Code you run to v2.1.345 or later, with [the steps for each install](/docs/en/errors). From that date, on an earlier version, you can see a permission prompt, a denial, or [a request error](/docs/en/errors).
2. Follow the steps that stop the approval prompts or denials (section: Stop approval prompts behind a gateway).
3. To see whether the server checks a setup, test it on v2.1.345 or later as [Debug auto mode checks](/docs/en/llm-gateway-protocol) describes. That section also covers a gateway that needs `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS=1`.

#### Sessions without the server's checks

From February 16, 2027, you approve actions that auto mode would check, or Claude Code denies them (section: Stop approval prompts behind a gateway), in sessions such as these:

* Sessions with a non-Claude model, which Anthropic [doesn't support](/docs/en/llm-gateway)
* Sessions behind a gateway that doesn't forward what the checks need (section: Make the session eligible)
* Sessions in a region without the checks yet (section: Why the notice appears)

Actions that auto mode would check include shell commands that change something. Read-only actions and most file edits in your working directory still run without asking, apart from [protected paths](/docs/en/permission-modes).

In sessions without the server's checks, you see the same approval prompts or denials in [plan mode](/docs/en/permission-modes) when it uses auto mode's checks. To avoid them, you can [switch permission modes](/docs/en/permission-modes). For `-p` and Agent SDK runs, you can use [`dontAsk` mode](/docs/en/permission-modes) with allow rules.

## Why the notice appears

On a Pro, Max, Ultra, or Team plan, you never see the notice. To find out which sessions ask the server for the classifier checks, see [Server-side classifier review](/docs/en/permission-modes). If you see the notice, check for these usual causes:

* **An LLM gateway or proxy is in the path**: one that strips or rewrites request headers, drops request fields it doesn't recognize, or edits responses. The server then never receives the request for checks, or Claude Code never receives the results. When your configuration or the responses identify the gateway, the notice names it.
* **Server-side checks haven't reached your platform, region, or credential yet**: whether a platform or region performs them depends on that platform's rollout. If you see the notice with no gateway or proxy in the path and it keeps appearing, this is the likely cause. To confirm, contact support or your company's admin, or report it with `/feedback`.

To check a session that's in auto mode, run `/status` at the Claude Code prompt: its **Auto mode server** row reads `Enabled` while the server's checks decide the session's actions and `Disabled` once the session has fallen back.

When a gateway cuts responses short or rewrites the results into a form Claude Code can't read, you get denials with no verdict in place of this notice; see [Server-side classifier review](/docs/en/permission-modes).

## Find classifier requests in your usage data

If you use credentials such as an API key, [cloud account](/docs/en/third-party-integrations), or Enterprise `/login` sign-in, your `/usage` and OpenTelemetry totals include Claude Code's own classifier requests on v2.1.326 and later:

* **In the [`/usage`](/docs/en/costs) dialog in your terminal**: find the [classifier's model](/docs/en/permission-modes), Claude Sonnet 5 by default, under the `Usage by model` label. The row includes any other usage of that model.
* **In the [cost](/docs/en/monitoring-usage) and [token](/docs/en/monitoring-usage) metrics**: filter for `"auxiliary"` in the `query_source` attribute and group by the `model` attribute. The result includes any other `"auxiliary"` usage of the classifier's model.
* **In [`api_request` events](/docs/en/monitoring-usage)**: filter for `"auto_mode"` in the `query_source` attribute to see individual requests. The result can include other auto mode checks. Requires Claude Code v2.1.349 or later.

You won't find the individual requests in the [session transcript](/docs/en/sessions).

## Related resources

* [Auto mode](/docs/en/permission-modes): what auto mode is and what it blocks by default
* [Server-side classifier review](/docs/en/permission-modes): which sessions ask the server to check actions, and the Claude Code version each one requires
* [Gateway compatibility guide](/docs/en/llm-gateway-protocol): what breaks when a gateway strips headers or body fields
* [The server returned no safety verdict](/docs/en/errors): the denial you see when the server gives no verdict for an action
* [Manage costs effectively](/docs/en/costs): track token usage and reduce Claude Code costs


Source: https://code.claude.com/docs/en/sandbox-environments

# Choose a sandbox environment

> Compare Claude Code sandbox options: the built-in sandboxed Bash tool, sandbox runtime, dev containers, Docker, and VMs. Choose the right isolation for your threat model.

Isolating Claude Code limits which files a session can change and what it can reach on the network. This matters most when you let Claude work with fewer permission prompts or run it unattended.

Claude Code can run in several kinds of isolated environments, ranging from a lightweight per-command sandbox to a fully separate virtual machine. This page compares them by what they isolate and what they require, helps you choose one for your threat model, and shows how to enforce that choice across an organization.

> [!NOTE]
>
> For the broader security model, see [Security](/docs/en/security). For Agent SDK deployments, see [Secure deployment](/docs/en/agent-sdk/secure-deployment).

## Compare sandboxing approaches

The first two approaches in the table below run on the host operating system without containers. The rest use a container or virtual machine.

| Approach | What is isolated | Requires Docker | Setup effort |
| :- | :- | :- | :- |
| Sandboxed Bash tool | Bash, PowerShell, and Monitor tool commands and their child processes | No | Minimal on macOS; low on Linux and WSL2 |
| Sandbox runtime | The whole Claude Code process, including file tools, MCP servers, and hooks | No | Low |
| Dev container (section: Dev containers) | Full development environment | Yes | Medium |
| Custom container | Full development environment | Yes | Medium to high |
| Virtual machine | Full operating system | No | High |
| Cloud sessions | By default, shell commands and file edits in a VM hosted by Anthropic | No | None; requires a Claude subscription, and a connected GitHub account to clone a GitHub repository |

The [sandboxed Bash tool](/docs/en/sandboxing) is built into Claude Code and restricts Bash commands. Built-in file tools, MCP servers, and hooks still run directly on your host. The sandbox runtime and your own container or VM put the whole Claude Code process inside the isolation boundary, so file tools, MCP servers, and hooks are restricted too.

> [!WARNING]
>
> Anyone who can choose the commands Claude runs, for example through a malicious repository, can [get around the sandboxed Bash tool](/docs/en/sandboxing). With any approach, a session that can reach the network can leak data Claude can read. A session that can write to your project directory can change the code in it.
>
> Isolation also does not change what is sent to the model. Your prompts and the files Claude reads are transmitted to the Anthropic API or your configured provider with or without a sandbox. See [Data usage](/docs/en/data-usage) for what Claude Code sends and how to reduce it.

## Choose an approach

Match your goal to a row below, then read the detail section that follows.

| You want to | Start with |
| :- | :- |
| Reduce permission prompts outside [auto mode](/docs/en/permission-modes) on your own machine | The [sandboxed Bash tool](/docs/en/sandboxing) in auto-allow mode, configured with `/sandbox` |
| Let Claude work unattended with `--dangerously-skip-permissions` or auto mode | The preconfigured [dev container](/docs/en/devcontainer), any container or VM, or the sandbox runtime |
| Isolate MCP servers and hooks as well as Bash, without Docker | The sandbox runtime |
| Standardize a sandboxed environment across a team | The preconfigured [dev container](/docs/en/devcontainer), copied into your repository |
| Use Claude Code from a device with no local setup | A [cloud session](/docs/en/claude-code-on-the-web), which requires a Claude subscription, and a connected GitHub account to clone a GitHub repository |
| Require isolation for every developer in your organization | Enforce isolation across an organization |
| Work on a native Windows host | A container or VM, or run the Bash sandbox inside WSL2 |

### How isolation relates to permission modes

[Permission modes](/docs/en/permission-modes) decide whether a tool call runs and whether you are prompted first. Isolation restricts what a command can access once it runs. The two work together: when a permission mode lets actions run without asking you, an isolation boundary limits what those actions can reach.

When you pass `--dangerously-skip-permissions`, Claude acts without asking you first. The [actions no mode auto-approves](/docs/en/permission-modes) still apply.

With no prompts to catch mistakes, the isolation boundary you choose is what protects your system. Always run `--dangerously-skip-permissions` sessions inside a container, a VM, or the sandbox runtime, so that file tools, MCP servers, and hooks are also inside the boundary. On Linux and macOS, Claude Code refuses to start with this flag when running as root, so run the container, VM, or sandbox runtime as a non-root user.

[Auto mode](/docs/en/permission-modes) replaces the prompt with a classifier that reviews actions. The classifier is a per-action control, not an isolation boundary, so an isolation boundary still adds defense in depth for unattended runs, and is not required the way it is for `--dangerously-skip-permissions`.

The sandboxed Bash tool on its own constrains only shell commands, so it is not sufficient for fully unattended runs in either mode. You can layer approaches: running the sandboxed Bash tool inside a container or VM gives you OS-level command restrictions on top of the outer environment boundary. For how the Bash sandbox itself interacts with permission rules and modes, see [How sandboxing relates to permissions and permission modes](/docs/en/sandboxing).

## Sandboxed Bash tool

> [!NOTE]
>
> This option does not support native Windows. On Windows hosts, use WSL2 or one of the container or VM approaches below.

The sandboxed Bash tool is built into Claude Code. It uses operating system primitives to restrict the filesystem and network access of Bash, PowerShell, and Monitor tool commands Claude runs.

Run the `/sandbox` command to open the sandbox panel and choose a mode. [Set up Bash sandboxing](/docs/en/sandbox-setup) covers the sandbox modes and how to change what sandboxed commands can reach.

The per-command sandbox does not cover everything that runs in a session:

* Other [built-in tools](/docs/en/tools-reference) such as Read, Edit, and WebFetch run inside the Claude Code process and do not spawn arbitrary code. [Permission rules](/docs/en/permissions) for path or domain gate them instead.
* [MCP](/docs/en/mcp) servers, [command hooks](/docs/en/hooks), and [plugin monitors](/docs/en/plugins/components) are separate processes that run unconstrained on the host. For other processes that run this way, see [What runs outside the sandbox](/docs/en/sandbox-reference).

To put built-in tools, MCP servers, and hooks all behind one OS boundary, run the whole Claude Code process inside the sandbox runtime, the dev container (section: Dev containers), or a custom container.

## Sandbox runtime

The [`@anthropic-ai/sandbox-runtime`](https://github.com/anthropics/sandbox-runtime) package wraps an entire process in the same Seatbelt or bubblewrap isolation that the built-in Bash sandbox uses. Running Claude Code through the runtime constrains the session's tools, hooks, and MCP servers as well as shell commands. The runtime is a beta research preview, and its configuration format may change as the package evolves.

This section covers what you configure and what the runtime enforces on its own. For deploying the runtime in Agent SDK applications, see the [secure deployment guide](/docs/en/agent-sdk/secure-deployment).

### Set up and launch the runtime

On Linux and WSL2, the runtime relies on the same `bubblewrap` and `socat` packages as the built-in sandbox, plus `ripgrep`, which Claude Code bundles but the standalone runtime resolves from your PATH. Install `bubblewrap` and `socat` as described in [Set up Linux and WSL2](/docs/en/sandboxing), and `ripgrep` from your distribution's package manager. On macOS you need no additional packages. The runtime uses the built-in Seatbelt sandbox there.

By default the runtime denies network access and confines writes to a small set of built-in runtime paths, so configure it before launching Claude Code through it. Put your configuration in `~/.srt-settings.json`, or in a file you pass with `--settings`. The package [README](https://github.com/anthropics/sandbox-runtime) documents the configuration schema.

Allow write access to at least:

* Your project directory.
* Claude Code's configuration paths `~/.claude` and `~/.claude.json`.
* The directory where Claude Code writes runtime files. Unless you set [`CLAUDE_CODE_TMPDIR`](/docs/en/env-vars), that directory is:
  * **Linux and WSL2**: `/tmp`
  * **macOS**: `/private/tmp`. `/tmp` is a symlink to that directory, and Seatbelt checks the resolved path.

Allow the network domains your session needs:

* `api.anthropic.com`, or your configured provider's endpoint. On a third-party provider, keep `api.anthropic.com` as well: the WebFetch domain safety check still calls it by default unless you set `skipWebFetchPreflight: true`.
* `claude.ai` and `platform.claude.com`, which [OAuth sign-in and token refresh](/docs/en/network-config) require.

On Linux and WSL2, the runtime applies write grants only to paths that already exist. In a fresh environment, create Claude Code's configuration paths before the first launch:

```bash theme={null}
mkdir -p ~/.claude && { [ -f ~/.claude.json ] || echo '{}' > ~/.claude.json; }
```

Install the runtime globally, under a prefix outside every path you allow writes to:

```bash theme={null}
npm install -g @anthropic-ai/sandbox-runtime
```

Once the settings file is in place, launch Claude Code through the runtime from your project directory:

```bash theme={null}
srt claude
```

Claude Code starts inside the sandbox with the filesystem and network boundaries you configured. The same `srt` command works for sandboxing standalone MCP servers or other helper processes.

### What the runtime blocks on its own

The runtime blocks the highest-risk writes without any configuration from you:

* `denyWrite` takes precedence over `allowWrite`.
* At the project root, the runtime denies `.git/hooks`, denies `.git/config` unless you set `filesystem.allowGitConfig: true`, and denies `.mcp.json`, `.claude/commands`, `.claude/agents`, and shell startup files.
* On macOS, these denies are checked when a write happens, so they also cover nested files and repositories created during the session.
* On Linux and WSL2, the runtime builds the deny list once at launch. It reliably covers the project root, makes a best-effort shallow scan for nested copies that exist at that point, and does not cover anything the session creates later, such as `git init`, `git clone`, or scaffolding. The README's `mandatoryDenySearchDepth` section describes the scan's exact semantics.
* If `~/.srt-settings.json` doesn't exist and you don't pass `--settings`, the runtime starts anyway. It blocks network access and confines writes to built-in runtime paths such as `/tmp/claude`, `~/.npm/_logs`, and `~/.claude/debug`. Don't take a clean start as proof your settings loaded.
* If the settings file exists but is empty, unreadable, or invalid, the runtime refuses to start, whether it's `~/.srt-settings.json` or a file you pass with `--settings`. It also refuses to start if the `--settings` file doesn't exist.

Your write grants still include other paths Claude Code loads configuration from, so deny those with `denyWrite`. A sandboxed session that can write them can persist hooks, permission rules, or MCP servers that run unsandboxed the next time you launch Claude Code.

### After unattended runs

Review the paths you kept writable. On Linux and WSL2, also review anything the session created.

## Dev containers

A dev container runs Claude Code inside a Docker container that VS Code or a compatible editor manages, with your project mounted in. You can define your own with a `.devcontainer/` directory in your repository.

The claude-code repository publishes an [example dev container](/docs/en/devcontainer) with a default-deny iptables firewall as a starting point. Copy it into your repository and adjust the firewall allowlist, base image, and pinned Claude Code version to fit your environment.

## Custom container

You can run Claude Code in any Docker or OCI container image with your own network policies, mounted volumes, and seccomp profiles. This is the most common path for organizations with existing container infrastructure or CI runners.

Several managed sandbox and remote execution services can host the container for you. The same checklist applies as for any container you operate: review what is mounted writable, what credentials and tokens are reachable inside it, and what the network egress policy allows.

> [!NOTE]
>
> You can layer the built-in Bash sandbox inside the container for per-command restrictions. Unprivileged containers need the `enableWeakerNestedSandbox` setting, described under [`Can't mount proc on /newroot/proc`](/docs/en/sandbox-troubleshooting).

## Virtual machine

A dedicated virtual machine provides the strongest separation, with its own kernel and, in cloud or microVM deployments, its own virtualized hardware. Options include cloud instances, local hypervisors, and microVMs such as Firecracker. Use this approach when your security policy requires kernel-level separation between the agent and the host, or when no host-level approach meets your compliance requirements.

[Docker Sandboxes](https://docs.docker.com/ai/sandboxes/) is a standalone product from Docker that can run Claude Code in a microVM with its own Docker daemon.

## Cloud sessions

By default, a [cloud session](/docs/en/claude-code-on-the-web) runs its shell commands and file edits in an isolated, Anthropic-managed virtual machine. A network proxy enforces a default allowlist, and a separate proxy holds your GitHub token outside the sandbox while issuing scoped credentials for repository access inside it. Sessions your organization routes to a [self-hosted environment](/docs/en/self-hosted-environments) run on infrastructure you provision instead, where isolation, egress control, and git credentials are your deployment's responsibility.

Use this approach when you want commands to run in a VM without provisioning infrastructure, or when you delegate tasks from a device with no local development environment. It requires:

* **Subscription**: a Claude subscription
* **GitHub**: a connected GitHub account to work in a GitHub repository. When you launch from the CLI with `--cloud`, you don't need one if Claude Code [bundles and uploads your local repository](/docs/en/claude-code-on-the-web)

See [Use Claude Code in the cloud](/docs/en/claude-code-on-the-web) for plan availability and GitHub authentication options.

## Enforce isolation across an organization

Individual developers can opt into any of the sandboxing approaches on this page. What an organization can enforce, and with which tools, depends on the approach:

* **Built-in Bash sandbox**: the only approach Claude Code enforces itself. Deliver the `sandbox` settings keys through [managed settings](/docs/en/managed-settings), either as a file managed by your MDM or from claude.ai as [server-managed settings](/docs/en/server-managed-settings). Start from the [example sandbox policy](/docs/en/sandbox-admin-config).
* **Dev containers**: commit the [example dev container](/docs/en/devcontainer) to your repositories to standardize the environment across a team. This is a convention rather than an enforcement boundary, because Claude Code does not require a container. If developers should not be able to run Claude Code outside it, enforce that with your organization's device management or software allowlisting tools.
* **Custom containers and VMs**: distribute Claude Code through the approved image and use your organization's device management or software allowlisting tools to prevent installation outside it.

## See also

These pages cover configuration and policy details for the sandboxing approaches on this page.

* [Sandboxing](/docs/en/sandboxing): configure the built-in sandboxed Bash tool
* [Dev container](/docs/en/devcontainer): the preconfigured Docker development container
* [Security](/docs/en/security): the full Claude Code security model
* [Secure deployment](/docs/en/agent-sdk/secure-deployment): isolation guidance for Agent SDK applications
* [Settings](/docs/en/settings-reference): all sandbox configuration keys, including managed settings delivery


Source: https://code.claude.com/docs/en/sandboxing

# Bash sandboxing overview

> Understand what Bash sandboxing is, which commands it limits, how it works with permissions, and whether it fits your work.

Claude runs shell commands on your computer to do things like install packages and run tests. By default, these commands can change any file you can edit and connect to any website or server you can reach.

Bash sandboxing runs Claude's shell commands in a sandbox. A sandbox is a set of limits that your operating system puts on a running program. Sandboxing is off until you [turn it on](/docs/en/sandbox-setup).

> [!WARNING]
>
> Bash sandboxing isn't a security boundary. Anyone who can choose the commands Claude runs, for example through a malicious repository, can get around it. One way is to have Claude rerun a command outside the sandbox. To limit what Claude Code itself can reach, run it in a [container or virtual machine](/docs/en/sandbox-environments).

With sandboxing on, Claude's shell commands have the following access by default:

* **Writing files**: commands can write to the folder you started Claude Code in and to a temporary folder that Claude Code creates. Writes anywhere else, such as directly in your home folder, can fail.
* **Connecting to the network**: Claude Code can ask you before a command connects to a website or server you haven't allowed, such as a package registry.
* **Reading files**: commands can read most of your files, including many credentials. You can [deny access](/docs/en/sandbox-setup) to specific files.

Bash sandboxing runs on macOS, Linux, and WSL2. On Windows, run Claude Code in [WSL2](/docs/en/setup) to use it. To require sandboxing for a team, see [Require Bash sandboxing for your organization](/docs/en/sandbox-admin-config).

## When to use Bash sandboxing

A command that Claude runs can inadvertently do something you didn't intend, such as deleting files in the wrong folder or downloading a script from an unfamiliar website.

Bash sandboxing can catch these mistakes. With sandboxing on, such a command can fail instead of changing files outside the folder you started Claude Code in or connecting to a website you haven't allowed. The limits apply to sandboxed commands whether you approve them yourself or use [auto mode](/docs/en/permission-modes).

## Commands that Bash sandboxing covers

Claude acts through [tools](/docs/en/tools-reference), and three of them run shell commands. Sandboxing covers commands from these three tools:

* **Bash**: runs shell commands, such as builds and tests
* **[PowerShell](/docs/en/tools-reference)**: runs PowerShell commands if you turn on the PowerShell tool
* **[Monitor](/docs/en/tools-reference)**: runs a command in the background and streams its output to Claude

Programs that Bash, PowerShell, or Monitor commands start run in the sandbox too. [Subagents](/docs/en/sub-agents) use the same sandbox.

### Tools and programs that run outside the sandbox

Claude can also read and change files without a shell command, through built-in tools such as [Read](/docs/en/tools-reference), [Edit](/docs/en/tools-reference), and [Write](/docs/en/tools-reference). Claude Code runs these tools itself, so the sandbox doesn't limit them. Your [permission rules](/docs/en/permissions) and [permission mode](/docs/en/permission-modes) decide which files they can read or change. If Claude changes a file with a shell command such as `sed`, that command runs in the sandbox by default.

Command [hooks](/docs/en/hooks) and local [MCP servers](/docs/en/mcp) run outside the sandbox, with the same access you have. The [Bash sandboxing reference](/docs/en/sandbox-reference) lists more programs and commands that run outside the sandbox, such as commands you exclude.

## How permissions and sandboxing work together

A shell command that Claude wants to run goes through permissions first, then sandboxing:

1. **Permissions decide whether the command runs.** Claude Code checks your [permission rules](/docs/en/permissions) and your [permission mode](/docs/en/permission-modes). In the Manual permission mode, Claude Code can ask you to approve the command. In [auto mode](/docs/en/permission-modes), Claude Code can approve commands without asking you.
2. **Sandboxing limits the command while it runs.** By default, the operating system allows or blocks the command's file writes. A blocked write fails with an error. Claude Code also checks the websites and servers the command connects to.

For example, you start Claude Code in a folder named `~/my-app` and use the Manual permission mode. Claude asks to run two `touch` commands, which create empty files. You approve both.

The following table shows what happens with sandboxing off and on:

| Command Claude runs | Sandboxing off | Sandboxing on |
| :- | :- | :- |
| `touch notes.txt` | Creates the file in `~/my-app` | Creates the file in `~/my-app` |
| `touch ~/notes.txt` | Creates the file in your home folder | Fails with `Read-only file system` on Linux and WSL2, or `Operation not permitted` on macOS |

Both commands passed the permission check. The sandbox blocked `touch ~/notes.txt` because your home folder is outside the folders that sandboxed commands can write to. In auto mode, the sandbox blocks the same write, and Claude can then rerun the command outside the sandbox without asking you.

With sandboxing on, your permissions also decide whether a command can leave the sandbox or connect to a website or server you haven't allowed:

* **Running a command outside the sandbox**: Claude can ask for this, such as after a command fails. In the Manual permission mode, you see a prompt. In a terminal, its title includes the word **unsandboxed**. Auto mode, `bypassPermissions` mode, or a matching [allow rule](/docs/en/permissions) can approve the request with no prompt.
* **Connecting to a website or server you haven't allowed**: in the Manual permission mode, Claude Code asks you by default. In `bypassPermissions` mode, the command can connect with no prompt. The Bash sandboxing reference shows [what each permission mode does](/docs/en/sandbox-reference).

You can also turn on [auto-allow](/docs/en/sandbox-setup), a sandbox mode that approves most sandboxed Bash commands for you, so you see fewer permission prompts.

## Start using Bash sandboxing

To turn on Bash sandboxing, run `/sandbox` in Claude Code and choose a sandbox mode. On Linux and WSL2, install two packages first. [Set up Bash sandboxing](/docs/en/sandbox-setup) walks through both steps, then shows how to allow the folders, websites, and programs your work needs.

If a command fails after you turn on sandboxing, look up its error message in [Troubleshoot Bash sandboxing](/docs/en/sandbox-troubleshooting). That page also has the [AppArmor profile for Ubuntu](/docs/en/sandbox-troubleshooting). For default access and what each permission mode does, see the [Bash sandboxing reference](/docs/en/sandbox-reference).


Source: https://code.claude.com/docs/en/sandbox-setup

# Set up Bash sandboxing

> Choose a sandbox mode, turn on Bash sandboxing, check that it works, and change which folders, hosts, and credentials sandboxed commands can reach.

[Bash sandboxing](/docs/en/sandboxing) limits where Claude's shell commands can write and which websites and servers they can connect to. Use this page to turn it on and change those limits. Bash sandboxing [isn't a security boundary](/docs/en/sandboxing).

## Prerequisites

The packages you need for Bash sandboxing depend on your operating system.

> [tab] macOS
>
> Bash sandboxing runs on macOS with nothing to install.

> [tab] Linux and WSL2
>
> Install bubblewrap and socat, two programs the Linux sandbox uses. On Debian or Ubuntu, install both with this command, then restart Claude Code.
>
> ```bash theme={null}
> sudo apt-get install bubblewrap socat
> ```
>
> On Ubuntu, [AppArmor can stop bubblewrap from starting](/docs/en/sandbox-troubleshooting).

> [tab] Windows
>
> On Windows, run Claude Code in [WSL2](/docs/en/setup) to use Bash sandboxing, and install what the Linux and WSL2 tab lists.

## Turn on Bash sandboxing

To turn sandboxing on, choose one of two sandbox modes. Then turn sandboxing on for one project or across projects, and run two test commands.

If you use [auto mode](/docs/en/permission-modes), restart Claude Code after turning sandboxing on. After the restart, Claude can [list the websites and servers a command needs](/docs/en/sandbox-reference).

### Choose a sandbox mode

A sandbox mode sets how often Claude Code asks you to approve sandboxed commands. Both sandbox modes apply the same limits.

The following table shows what each sandbox mode does and when to pick it:

| Mode (label in `/sandbox`) | What happens | Pick it when |
| - | - | - |
| **Sandbox commands, with regular permissions** | Claude Code asks for approval as your permission rules and permission mode say. | You want to keep reviewing commands. |
| **Sandbox commands, with auto-allow** | Claude Code approves most sandboxed Bash commands for you, so you see fewer prompts. | You want fewer prompts. |

Regular permissions is [the default](/docs/en/settings-reference). With auto-allow, [some commands can still prompt](/docs/en/sandbox-reference), such as ones that match an [ask rule](/docs/en/permissions) like `Bash(git push *)`.

Auto-allow is a sandbox mode. [Auto mode](/docs/en/permission-modes) is a permission mode in which a [classifier](/docs/en/permission-modes) reviews Claude's actions. In Claude Code v2.1.345 and later, auto-allow doesn't approve commands in auto mode. On earlier versions, commands that auto-allow approves can skip that classifier. If every command prompts you in auto mode, see [How permissions interact with sandboxing](/docs/en/permissions).

> [!WARNING]
>
> With auto-allow, Bash commands can change or delete files with no prompt, in folders that sandboxed commands can write to. A script a command writes there can later run outside the sandbox. For example, Claude can ask to rerun it unsandboxed, or you might run it yourself.

### Turn on sandboxing for one project with `/sandbox`

The `/sandbox` command turns sandboxing on for one project. A project is the folder you started Claude Code in, or the git repository that contains that folder. Claude Code saves the sandbox mode you pick in the project's `.claude/settings.local.json` file.

**1. Open the sandbox panel**

Type `/sandbox` in Claude Code and press Enter.

**2. Pick a sandbox mode**

On the **Mode** tab, press the down arrow to move into the list. Use the arrow keys to reach a sandbox mode, then press Enter.

The check mark shows the sandbox mode in use.

**3. Read the confirmation**

Claude Code prints a line such as `✓ Sandbox enabled with regular bash permissions`.

#### If `/sandbox` shows only the Dependencies tab

When a program that the sandbox needs is missing, the `/sandbox` panel shows only the **Dependencies** tab. The tab lists each program and marks the missing ones. Install them, then restart Claude Code. If the tab reports Ubuntu's AppArmor restriction, [fix the restriction](/docs/en/sandbox-troubleshooting).

In this picture from Linux, bubblewrap is missing.

### Turn on sandboxing across projects

To turn sandboxing on across projects, add this setting to `~/.claude/settings.json`.

```json theme={null}
{
  "sandbox": {
    "enabled": true
  }
}
```

To use auto-allow, set both `sandbox.enabled` and `sandbox.autoAllowBashIfSandboxed` to `true`. The Bash sandboxing reference explains [which settings file applies](/docs/en/sandbox-reference).

You can ask Claude to make these edits for you.

### Check that sandboxing works

Two commands that the sandbox blocks show whether sandboxing works. Run this check in the Manual [permission mode](/docs/en/permission-modes). Other permission modes can approve Claude's request to rerun a command outside the sandbox, and the rerun can then succeed.

**1. Start Claude Code in the Manual permission mode**

Start Claude Code in a project where sandboxing is on, and switch to the Manual permission mode. Pick a project folder other than your home folder, which the first test command writes to.

**2. Ask Claude to run two commands**

Ask Claude to run these two commands, and approve each one if asked.

```bash theme={null}
touch ~/sandbox-probe
curl --noproxy '*' https://example.com
```

**3. Decline any unsandboxed retry**

If Claude asks to rerun either command unsandboxed, choose the **No** option.

**4. Read the errors**

Claude receives the error text, so ask Claude what each error says. The first command fails with `Read-only file system` on Linux and WSL2, or `Operation not permitted` on macOS. The second fails with `Could not resolve host`.

If the file `~/sandbox-probe` appears, delete it. Then type `/sandbox` to check that sandboxing is on and the programs it needs are installed.

### Turn off sandboxing

To turn sandboxing off for the project you're in, run `/sandbox` and select the **No sandbox** option on the **Mode** tab.

The **No sandbox** option can be missing when both of these are true:

* Your administrator turned on the [`allowManagedDomainsOnly`](/docs/en/sandbox-admin-config) setting
* You turned sandboxing on in your user settings file, `~/.claude/settings.json`

To bring the option back, remove the `sandbox.enabled` key from your user settings file. Sandboxing then also turns off in other projects that rely on that file.

## Change what sandboxed commands can reach

A sandboxed command can fail when the program it runs needs a folder or host outside the ones the sandbox allows by [default](/docs/en/sandbox-reference). A host is a website or server.

### Allow writes to another folder

To let sandboxed commands write to another folder, add the folder to the `sandbox.filesystem.allowWrite` setting in `~/.claude/settings.json`. A program that keeps a cache or build output outside the folder you started Claude Code in can fail when it first writes there.

> [!WARNING]
>
> Keep any folder you allow off your `$PATH` and away from shell startup files such as `~/.bashrc`. A command could write a program there, and that program could later run outside the sandbox.

On Linux and WSL2, create each folder before you add it, or writes there fail with `Read-only file system`. This `allowWrite` setting allows two folders.

```json theme={null}
{
  "sandbox": {
    "filesystem": {
      "allowWrite": ["~/.cache/my-tool", "/tmp/build"]
    }
  }
}
```

### Allow a website or server

To let sandboxed commands connect to a website or server, allow its host name, such as `example.com`. In the Manual permission mode, a command that tries to connect to a host you haven't allowed can bring up the **Network request outside of sandbox** prompt. The **Yes** option allows that host for the session.

> [!WARNING]
>
> A command can send anything it reads to a host you allow, so avoid broad hosts such as `github.com`.

To allow hosts ahead of time, list them in `sandbox.network.allowedDomains` in `~/.claude/settings.json`. In this example, `example.com` matches only that host, and `*.example.com` matches subdomains such as `www.example.com`.

```json theme={null}
{
  "sandbox": {
    "network": {
      "allowedDomains": ["example.com", "*.example.com"]
    }
  }
}
```

### Block hosts you haven't allowed

By default, your [permission mode decides on hosts you haven't allowed](/docs/en/sandbox-reference), so a command can reach the network even when you've allowed no hosts. To refuse those hosts with no prompt, set [`sandbox.network.strictAllowlist`](/docs/en/settings-reference) to `true` in `~/.claude/settings.json`.

### Deny access to your credentials

Claude Code v2.1.341 and later [hide common credential locations by default](/docs/en/sandbox-reference). Sandboxed commands can read your other credential files and see secrets you exported as environment variables. To limit that access, deny each file, folder, and variable in the [`sandbox.credentials`](/docs/en/settings-reference) setting in `~/.claude/settings.json`.

This `sandbox.credentials` setting denies two credential locations and one variable.

```json theme={null}
{
  "sandbox": {
    "credentials": {
      "files": [
        {"path": "~/.npmrc", "mode": "deny"},
        {"path": "~/.kube", "mode": "deny"}
      ],
      "envVars": [{"name": "GITHUB_TOKEN", "mode": "deny"}]
    }
  }
}
```

To block Claude's Read tool too, add a [`Read` deny rule](/docs/en/permissions).

## Control what runs outside the sandbox

Some commands can run outside the sandbox, with no sandbox limits, such as commands you exclude.

### Run a program outside the sandbox

To run a program that fails inside the sandbox, add a pattern for its command to `sandbox.excludedCommands` in `~/.claude/settings.json`. First, try allowing the folders (section: Allow writes to another folder) and hosts that the program needs, because that keeps the command sandboxed.

> [!WARNING]
>
> An excluded command runs with no sandbox limits and goes through your permission rules and permission mode, so it can skip the prompt. Claude can edit a script or Docker Compose file first, then run it unsandboxed. Keep each pattern as narrow as the program allows.

This `excludedCommands` pattern runs `docker compose` commands outside the sandbox. End a pattern with ` *` to match the command with or without arguments.

```json theme={null}
{
  "sandbox": {
    "excludedCommands": ["docker compose *"]
  }
}
```

Some forms of a matching command [can stay sandboxed](/docs/en/settings-reference), such as one chained after another command with `&&`. On Linux and WSL2, Claude Code ignores the list while the [`CLAUDE_CODE_SUBPROCESS_ENV_SCRUB`](/docs/en/env-vars) variable is set to `1`.

### Turn off unsandboxed retries

By default, Claude can ask to retry a command outside the sandbox, such as after the command fails. In the Manual permission mode, you see a prompt. In a terminal, its title includes the word **unsandboxed**. A matching [allow rule](/docs/en/permissions), auto mode's classifier, or `bypassPermissions` mode can approve the request with no prompt.

To keep these retries inside the sandbox, turn on strict sandbox mode with the **Strict sandbox mode** option on the **Overrides** tab of `/sandbox`. Commands you exclude and commands you type [after `!`](/docs/en/interactive-mode) can still run outside it. To set strict sandbox mode in a settings file, set [`sandbox.allowUnsandboxedCommands`](/docs/en/settings-reference) to `false` in `~/.claude/settings.json`.

### Require a working sandbox

By default, Claude's commands run outside the sandbox when sandboxing is unavailable, such as when bubblewrap isn't installed. Type `/status` to see a **Sandbox not running** line with the reason. That line requires Claude Code v2.1.327 or later.

To make Claude Code refuse to start in that case, set [`sandbox.failIfUnavailable`](/docs/en/settings-reference) to `true` in `~/.claude/settings.json`.

## Related resources

These pages cover settings, fixes, and team setup.

* [Bash sandboxing reference](/docs/en/sandbox-reference): default file and network access, what each permission mode does, and where sandbox settings live
* [Troubleshoot Bash sandboxing](/docs/en/sandbox-troubleshooting): fixes for specific error messages
* [Require Bash sandboxing for your organization](/docs/en/sandbox-admin-config): managed settings for teams


Source: https://code.claude.com/docs/en/sandbox-reference

# Bash sandboxing reference

> Reference for Bash sandboxing: default access, what runs outside the sandbox, new hosts by permission mode, and sandbox settings files.

Bash sandboxing is a Claude Code feature in which your operating system limits where the shell commands Claude runs can write files and which network hosts they can reach. This page lists what sandboxed commands can reach, what runs outside the sandbox, and which requests your permission mode still decides. The [Bash sandboxing overview](/docs/en/sandboxing) explains how sandboxing works, and the [settings reference](/docs/en/settings-reference) describes each setting.

## What sandboxed commands can reach

These sections list what a sandboxed command can write, read and connect to by default, and which permission settings change that access.

### Default access for sandboxed commands

The following table shows what a sandboxed command can reach before you change any sandbox settings:

| What the command touches | What it can reach by default |
| :- | :- |
| Writing files | Your [working directories](/docs/en/permissions), a temporary folder at `$TMPDIR`, and [some other folders](/docs/en/settings-reference) |
| Reading files | Most files you can read on the computer running Claude Code, including credential files such as `~/.npmrc` and `~/.kube/config`. Some common credential locations are hidden (section: Credentials hidden by default) |
| Environment variables | Claude Code's environment, including secrets such as `GITHUB_TOKEN` if you exported them |
| Network | Hosts on your [allowed list](/docs/en/sandbox-setup), which starts empty |

A host is a website or server, named by its domain, such as `example.com`. For other hosts, your permission mode decides whether you're asked, the command connects, or it's blocked.

[Set up Bash sandboxing](/docs/en/sandbox-setup) shows how to allow other folders and hosts, or deny credentials.

### Credentials hidden by default

On macOS, Linux, and WSL2, the sandbox hides these credential locations from sandboxed commands by default. This includes sandboxed commands on [self-hosted runners](/docs/en/self-hosted-environments). Requires Claude Code v2.1.341 or later. Some Claude Desktop sessions (section: Hidden credentials in Claude Desktop) leave these locations readable.

| Credentials | Hidden location |
| :- | :- |
| SSH | `~/.ssh` except `known_hosts`, `allowed_signers`, and up to 100 `*.pub` files |
| AWS | `~/.aws` |
| Google Cloud | `~/.config/gcloud` |
| Azure | `~/.azure` |
| Okta | `~/.okta` |
| Vault | `~/.vault-token` |
| Terraform | `~/.terraform.d/credentials.tfrc.json` and `~/.terraformrc` |
| GnuPG | `~/.gnupg` |
| Claude Code | Its sign-in token files |

> [!WARNING]
>
> The list applies only to sandboxed commands. Claude's Read tool, unsandboxed retries, and other things that run outside the sandbox (section: What runs outside the sandbox) can still read these locations. To block the Read tool, add a [deny rule](/docs/en/permissions) such as `Read(~/.aws/**)`.
>
> The list doesn't apply if you [disable filesystem isolation](/docs/en/settings-reference), or on Linux and WSL2 if you set [`CLAUDE_CODE_SUBPROCESS_ENV_SCRUB`](/docs/en/env-vars). A location is also readable if you start Claude Code inside it or grant write access to it, such as with `filesystem.allowWrite` or `--add-dir`. On Linux and WSL2, a command can read a location that's created or replaced after the command started.

Credentials for npm, the GitHub CLI, Git over HTTPS, Docker, and Kubernetes stay readable, because everyday commands use them. Environment variables, the macOS Keychain, API keys saved in `~/.claude.json`, and credentials stored in other locations aren't covered. On WSL2, credentials in your Windows profile also aren't covered. To protect another file or an environment variable, [add your own entry](/docs/en/sandbox-setup).

To let sandboxed commands read one location again, add its exact path to [`filesystem.allowRead`](/docs/en/settings-reference) in your user settings. To turn the whole list off, set [`sandbox.credentials.preset`](/docs/en/settings-reference) to `"none"` in the same file. If your organization [restricts `allowRead` to managed settings](/docs/en/settings-reference), ask your administrator to make the change. A repository you trust can still read these locations through hooks, MCP servers, and anything else that runs outside the sandbox (section: What runs outside the sandbox).

### Hidden credentials in Claude Desktop

In some sessions in Claude Desktop's **Code** tab, sandboxed commands can read the credential locations that are hidden by default (section: Credentials hidden by default), even if you set [`sandbox.credentials.preset`](/docs/en/settings-reference) to `"standard"`.

Which Desktop sessions hide these locations can change, so configure each location you need hidden or readable even if your sandboxed commands already work. To choose what sandboxed commands can read in both Desktop and terminal sessions, edit `~/.claude/settings.json` on the machine that runs the session:

* **To hide a location**: add a `deny` entry to [`sandbox.credentials.files`](/docs/en/sandbox-setup) for its path, such as `~/.aws` or `~/.claude/.credentials.json`
* **To let commands read a location that your session hides by default**: add its exact path to [`sandbox.filesystem.allowRead`](/docs/en/settings-reference). If your organization [restricts `allowRead` to managed settings](/docs/en/settings-reference), ask your administrator to add the entry.

If you're an administrator, check [when Claude Code applies the policy Desktop passes to it](/docs/en/managed-settings) before you add managed settings. Unless your [highest-priority managed source](/docs/en/managed-settings) sets [`parentSettingsBehavior`](/docs/en/settings-reference) to `"merge"`, Claude Code can drop that policy, which turns the sandbox off if only Desktop turned it on. On Windows, if you create a managed settings file, users also lose WSL sessions until you [allow them](/docs/en/admin-setup).

### Block reads outside your working directories

Sandboxed commands can read files in your home folder by default. To limit those reads, set the [`permissions.blockReadsOutsideWorkingDirectories`](/docs/en/settings-reference) key to `true` in a settings file (section: Settings files for sandbox settings). Requires Claude Code v2.1.257 or later.

The key limits what sandboxed commands can read in your home folder and in common mount points, such as `/mnt`. They can still read your [working directories](/docs/en/permissions) and some files that Git and Claude Code need. Claude's file tools, such as Read and Grep, also refuse most reads outside your working directories. The settings reference lists [what stays readable and when the block skips sandboxed commands](/docs/en/settings-reference).

### Configuration files that sandboxed writes can fail on

A sandboxed command's writes to some configuration files can fail, even inside your working directories. Such files include `.claude` settings files, `.mcp.json`, `.git/hooks`, `.git/config`, `.zshrc`, `.vscode`, `.idea`, and most of `~/.claude`. For example, `git config user.name "Your Name"` writes to `.git/config` and can fail. Edit these configuration files yourself, outside Claude Code.

To see more paths for your session, run `/sandbox` and check the **Writes denied** row on the **Config** tab.

### Permission rules that change sandbox access

Claude Code can apply the following [permission rules](/docs/en/permissions) from your settings files (section: Settings files for sandbox settings) to sandboxed commands:

* **Domains**: `WebFetch(domain:host)` allow and deny rules. The **Yes, and don't ask again** option on a network prompt adds one of these allow rules.
* **Write paths**: `Edit(path)` allow and deny rules
* **Read paths**: `Read(path)` deny rules

For domains, use an exact host or `*.example.com`, because sandboxing ignores domain wildcards such as `example.*`. For wildcards in paths, check [where wildcards work in sandbox paths](/docs/en/settings-reference).

### Sandbox network proxy

By default, the operating system blocks a sandboxed command's direct network connections, so the command connects through a sandbox network proxy on your computer. The proxy checks each host against your allowed and denied domains.

Most database drivers ignore the proxy's environment variables, such as `HTTPS_PROXY`, so they fail to connect, even to hosts you allow. [Troubleshoot Bash sandboxing](/docs/en/sandbox-troubleshooting) shows how to run such programs.

> [!WARNING]
>
> The proxy checks hostnames, which can leave room for [domain fronting](/docs/en/agent-sdk/secure-deployment).

## What runs outside the sandbox

Sandboxing covers the shell commands Claude runs with the Bash, PowerShell, and Monitor tools, and the programs those commands start. Claude's file and web tools, such as Read, Edit, Write, WebFetch, and WebSearch, run outside the sandbox and follow your [permission rules](/docs/en/permissions). Apps that Claude controls through [computer use](/docs/en/computer-use) run unsandboxed too, and so do the git commands Claude Code runs for features such as [worktrees](/docs/en/worktrees).

Programs configured in Claude Code can run with the same access you have on your computer, for example:

* Command [hooks](/docs/en/hooks)
* Local [MCP servers](/docs/en/mcp)
* [Plugin](/docs/en/plugins/security) LSP servers and monitors
* [Mods](/docs/en/plugins/mods/overview)
* Your [status line](/docs/en/statusline) command and [`apiKeyHelper`](/docs/en/settings-reference) script

Shell commands can run unsandboxed too, for example:

* Commands you [exclude](/docs/en/sandbox-setup)
* Commands Claude [retries outside the sandbox](/docs/en/sandbox-setup)
* Commands you type [after `!` at the Claude Code prompt](/docs/en/interactive-mode)
* Commands Claude runs when [sandboxing fails to start](/docs/en/sandbox-setup)

To limit tools and commands that run outside the sandbox, run Claude Code (local mode) in a [container or virtual machine](/docs/en/sandbox-environments) with a network allowlist.

### Git data written inside the sandbox

A sandboxed command can write to parts of your repository's `.git` folder. If it plants malicious files there, git may write files or run programs outside the sandbox the next time you, Claude Code, or CI runs git.

To lower this risk, use [auto mode](/docs/en/permission-modes) with the [regular permissions](/docs/en/sandbox-setup) sandbox mode, or [block writes](/docs/en/settings-reference) to the `.git` folder. In a linked worktree, block the main repository's `.git` folder. If you block writes, git commands that write, such as `git commit`, fail inside the sandbox.

## Approvals while sandboxing is on

These sections list requests your [permission mode](/docs/en/permission-modes) still decides, and the commands [auto-allow](/docs/en/sandbox-setup) can still ask about.

### New hosts and unsandboxed commands by permission mode

While sandboxing is on, your permission mode still decides when a command tries to connect to a host you haven't allowed. Your permission mode also decides when Claude asks to run a command unsandboxed, such as after a failure. A denied domain, the `strictAllowlist` setting, or the managed `allowManagedDomainsOnly` setting can [refuse a host](/docs/en/sandbox-troubleshooting) before your permission mode sees it.

This table shows what each permission mode does with both requests, in both [sandbox modes](/docs/en/sandbox-setup) and even with an empty list of allowed domains:

| Permission mode | Host you haven't allowed | Unsandboxed command needing approval |
| :- | :- | :- |
| Manual, `acceptEdits` | You're asked | You're asked |
| `auto` | Claude can name the host in the command's `allowed_domains` parameter for the [classifier](/docs/en/permission-modes) to review with the command. Hosts Claude didn't name can be blocked | The classifier decides, apart from [actions no mode auto-approves](/docs/en/permission-modes) |
| `plan` | The command can connect if `bypassPermissions` mode is available. Otherwise, you're asked | See [how plan mode handles commands](/docs/en/permission-modes) |
| `dontAsk` | Blocked | Denied |
| `bypassPermissions` | The command connects with no prompt | The command can run with no prompt, apart from [actions no mode auto-approves](/docs/en/permission-modes) |

Some unsandboxed commands can skip approval, for example:

* Unsandboxed retries and [excluded commands](/docs/en/sandbox-setup) that match an allow rule such as `Bash(curl *)`
* Read-only excluded commands
* Excluded filesystem commands, such as `mkdir` and `touch`, in `acceptEdits` mode

### Commands auto-allow can still ask about

With [auto-allow](/docs/en/sandbox-setup) on, Claude Code approves most sandboxed Bash commands with no prompt. Claude Code can still ask about or block sandboxed commands, for example:

* Commands that match a [Bash deny rule](/docs/en/permissions), or an [ask rule](/docs/en/permissions) such as `Bash(git push *)`
* Some commands that name a path under a [`Read` or `Edit` deny rule](/docs/en/permissions), even one in the [`allowRead` list](/docs/en/settings-reference). Requires Claude Code v2.1.345 or later
* A top-level `rm` or `rmdir` command on a recognized [critical path](/docs/en/permission-modes)
* PowerShell commands and some Monitor commands
* Commands in [plan mode](/docs/en/permission-modes) or [auto mode](/docs/en/permission-modes)
* Commands that set a variable first, such as `FOO=bar npm test`

## Settings files for sandbox settings

Add sandbox settings to one of these files. The file decides whether a setting applies across your projects or to one.

* **`~/.claude/settings.json`**: applies across projects.
* **`.claude/settings.local.json`**: applies to one project. Claude Code [can ignore entries in this file](/docs/en/sandbox-admin-config), such as when managed settings set `allowManagedDomainsOnly` to `true` or `allowUnsandboxedCommands` to `false`. [Background sessions](/docs/en/agent-view) read settings from the folder they run in.

## Related resources

These pages explain Bash sandboxing, its setup, and its errors.

* [Bash sandboxing overview](/docs/en/sandboxing): what sandboxing is and how it works with permissions
* [Set up Bash sandboxing](/docs/en/sandbox-setup): turn sandboxing on and allow folders, hosts, and programs
* [Troubleshoot Bash sandboxing](/docs/en/sandbox-troubleshooting): fixes for specific error messages


Source: https://code.claude.com/docs/en/sandbox-troubleshooting

# Troubleshoot Bash sandboxing

> Fix sandboxed commands that fail in Claude Code, including blocked hosts, git errors, and Bash sandboxing startup errors.

With [Bash sandboxing](/docs/en/sandboxing) on, Claude's shell commands run in a sandbox, which limits where they can write and which websites or servers, called hosts, they can reach.

> [!WARNING]
>
> Commands matching a pattern in the [`sandbox.excludedCommands` setting](/docs/en/sandbox-setup) can run unsandboxed, with the same access to files and hosts that you have, so keep patterns narrow.

## Find your error

To read a failed command's error, press `Ctrl+O` to open the [transcript viewer](/docs/en/interactive-mode).

The following table links each error or symptom to its fix:

| What you see | Fix |
| :- | :- |
| `CONNECT tunnel failed, response 403`, `Connection blocked by network allowlist`, or a reason from the sandbox network proxy, such as `host is on the deny list` | Allow the host |
| A sandboxed Git command fails over SSH, or `Permission denied (publickey)` | Check SSH access |
| `Network is unreachable`, `Could not resolve host`, or `Operation not permitted` from `ssh`, `dig`, or a database client | Run the program unsandboxed |
| A sandboxed command can't reach a server on localhost | Fix localhost access |
| `resolved to a loopback address` | Add the IP address |
| `gh`, `gcloud`, or `terraform` fails TLS verification on macOS | Run the program unsandboxed |
| `aws`, `gcloud`, `az`, or `vault` reports missing credentials, or `No private key found` | Open the credentials the command needs (section: A command says you aren't logged in) |
| `gpg: signing failed: No secret key` | Commit outside the sandbox |
| `jest` hangs or fails | `watchman` is incompatible with the sandbox. Run `jest --no-watchman` instead. |
| `docker` commands fail | Run `docker` unsandboxed (section: docker commands fail) |
| `No usable sandbox!`, `cannot clone: Operation not permitted`, or `unshare: unshare failed: Operation not permitted` | Fix user namespace errors |
| `Read-only file system`, `Device or resource busy`, or `Operation not permitted` when writing a file | Fix the write path |
| `Sandboxed commands can't write through your symlinked home folder` | Add real paths |
| `unable to unlink old` | Finish outside Claude Code |
| `could not lock config file .git/config` | Run the command outside Claude Code |
| `Unable to create '…/index.lock'` | Restart at the repository root |
| Empty read-only files appear in your project | Remove leftover files |
| `HEAD`, `objects`, or `refs` renamed or deleted after a sandboxed command ends | Recreate or rename the entry |
| `/sandbox` shows only the **Dependencies** tab, or `/status` lists `Sandbox not running` | Fix the reason, then restart |
| `Ubuntu's AppArmor restriction on user namespaces stops bubblewrap here`, `setting up uid map: Permission denied`, or `loopback: Failed RTM_NEWADDR: Operation not permitted` | Fix the AppArmor restriction |
| `Can't mount proc on /newroot/proc` | See the nested sandbox setting |
| `sandbox required but unavailable` | Fix the reason, or use WSL2 (section: sandbox required but unavailable) |
| `Sandbox is required` | Fix the reason, then restart (section: Commands refused with Sandbox is required) |
| `Sandboxing is disabled for the rest of this session` | Restart Claude Code |
| `Sandbox settings can't be changed here` or `Sandbox settings are overridden by a higher-priority configuration` | Find where the keys are set |
| `Sandboxing needs WSL2` or `Sandboxing requires WSL2` | Move to WSL2 (section: Sandboxing needs WSL2) |
| `Sandbox settings not changed` | Fix the JSON or folder (section: Sandbox settings not changed) |

> [!NOTE]
>
> If your organization [requires Bash sandboxing](/docs/en/sandbox-admin-config), save your fixes from this page in `~/.claude/settings.json`. When Bash sandboxing is required, Claude Code can ignore changes saved in a project's `.claude` settings files.
>
> An admin, who edits managed settings, needs to change any setting that [managed settings lock](/docs/en/sandbox-admin-config).

## Network errors in sandboxed commands

When a sandboxed command can't connect to a host, check whether you [allowed the host](/docs/en/sandbox-setup) and whether the program that the command runs uses the [sandbox network proxy](/docs/en/sandbox-reference).

### `response 403` or `Connection blocked by network allowlist`

A sandboxed command's request fails with `CONNECT tunnel failed, response 403`.

**What to do:**

1. [Add the host](/docs/en/sandbox-setup) to the [`sandbox.network.allowedDomains` list](/docs/en/settings-reference).
2. If the request still fails, ask Claude why the [sandbox network proxy](/docs/en/sandbox-reference) refused the host.

This table shows fixes for reasons the proxy can give:

| Reason | Fix |
| :- | :- |
| `host is on the deny list` | Remove the host from the [`sandbox.network.deniedDomains` list](/docs/en/settings-reference) or remove the `WebFetch(domain:...)` deny rule for the host |
| `not in this command's allowed_domains` | In the auto permission mode, ask Claude to [rerun the command with the host in the command's `allowed_domains` parameter](/docs/en/sandbox-reference) |
| `only managed settings can add it` | An admin needs to add the host to managed settings |
| `For AWS STS and IAM the sandbox signs only GetCallerIdentity, because other calls can return credentials it cannot mask` | To allow [other STS and IAM calls](/docs/en/settings-reference), add the STS or IAM host named in the message to the `injectHosts` list on the access key ID's [`sandbox.credentials.envVars` entry](/docs/en/settings-reference). The list replaces the default of every allowed host, so include the other hosts the access key needs, such as `*.amazonaws.com`. If managed settings mask the access key ID, an admin needs to add the host |

### Sandboxed Git commands fail over SSH

**What to do:** make the following checks:

* **Git host**: add the host to the [`sandbox.network.allowedDomains` list](/docs/en/settings-reference) with no port. An entry such as `github.com:443` excludes port 22. If your Bitbucket Cloud remote uses `ssh.bitbucket.org`, add that host too, because an entry for `bitbucket.org` doesn't cover it.
* **Corporate proxy**: confirm that your corporate proxy permits port 22.
* **SSH key**: Claude Code v2.1.341 and later hide most of the `~/.ssh` folder by default, so add your key file and any `~/.ssh/config` file to the [`sandbox.filesystem.allowRead` list](/docs/en/settings-reference) in `~/.claude/settings.json`. Any sandboxed command can then read that key. Then check your [`sandbox.credentials`](/docs/en/sandbox-setup) and [`sandbox.filesystem.denyRead`](/docs/en/settings-reference) entries to confirm that your SSH key file is readable.
* **SSH agent**: use a key file, because the SSH agent's socket is blocked by default.

If Git still fails after these checks, remove those `allowRead` entries and use one of these fixes:

* **HTTPS remote**: switch to an HTTPS remote in a terminal outside Claude Code.
* **Unsandboxed Git commands**: add `git fetch *`, `git pull *`, and `git push *` to the [`sandbox.excludedCommands` list](/docs/en/sandbox-setup). Excluded Git commands can reach any host. Have Claude omit `cd` and `git -C` from these commands, because either one can keep them sandboxed.

### A database client, `ssh`, or `dig` can't reach an allowed host

Programs such as plain `ssh`, `dig`, and most database drivers ignore the [sandbox network proxy](/docs/en/sandbox-reference). Connections from these programs to allowed hosts fail with errors such as `Network is unreachable`, `Could not resolve host`, or `Operation not permitted`.

**What to do:** add a pattern that matches the command to the [`sandbox.excludedCommands` list](/docs/en/sandbox-setup).

### A sandboxed command can't reach a server on localhost

**What to do:** macOS has one fix, and Linux and WSL2 have another:

* **macOS**: set the [`sandbox.network.allowLocalBinding` setting](/docs/en/settings-reference) to `true`. This setting opens every localhost port to sandboxed commands.
* **Linux and WSL2**: add a pattern for the command to the [`sandbox.excludedCommands` list](/docs/en/sandbox-setup). Each sandboxed command gets a localhost separate from your computer's.

### `resolved to a loopback address`

The [sandbox network proxy](/docs/en/sandbox-reference) refused an allowed hostname that points to your own computer.

**What to do:** add the hostname's IP address and port beside the hostname in the [`sandbox.network.allowedDomains` list](/docs/en/settings-reference), such as `["myapp.test:3000", "127.0.0.1:3000"]`.

## Programs that fail in sandboxed commands

Some programs, such as `gh`, `docker`, and Chromium, need access that Bash sandboxing blocks by default.

### `gh`, `gcloud`, or `terraform` fails TLS verification on macOS

On macOS, programs such as `gh`, `gcloud`, and `terraform` can fail TLS verification. By default, Bash sandboxing blocks access to the macOS service that verifies TLS certificates.

**What to do:** add a pattern such as `gh *` to the [`sandbox.excludedCommands` list](/docs/en/sandbox-setup), so the program runs unsandboxed. If you use a custom TLS proxy and certificate authority, see the [`sandbox.enableWeakerNetworkIsolation` setting](/docs/en/settings-reference). That setting can let data leave through that service.

### A command says you aren't logged in

Commands such as `aws`, `gcloud`, `az`, and `vault` can report missing credentials inside the sandbox while you're logged in. The sandbox [hides their saved credentials by default](/docs/en/sandbox-reference), so logging in again doesn't help. On macOS, `gcloud` can fail with `gcloud failed to load` for the same reason.

**What to do:** for commands such as `aws` and `vault`, add [the tool's location](/docs/en/sandbox-reference) to [`filesystem.allowRead`](/docs/en/settings-reference) in your user settings, which lets any sandboxed command read it. If your organization [restricts `allowRead` to managed settings](/docs/en/settings-reference), ask your administrator.

These cases need an extra step or a different one:

* **`gcloud` and `az`**: add the commands you need, such as `gcloud projects list` or `az account show`, to [`excludedCommands`](/docs/en/sandbox-setup), which runs them with your full access. Don't allow writes to `~/.config/gcloud` or `~/.azure`, because a sandboxed command could leave code there that the tool later runs outside the sandbox.
* **AWS profiles that assume a role or use SSO**: also create `~/.aws/cli/cache` and add it to [`filesystem.allowWrite`](/docs/en/settings-reference). For SSO, add `~/.aws/sso/cache` too. Any sandboxed command can then replace the cached credentials, or leave a symlink there that later makes `aws` write a file outside the sandbox.
* **Commits signed with an SSH key file**: these fail with the message `No private key found`. Add the private key file to `filesystem.allowRead`.

You can also add a command to [`excludedCommands`](/docs/en/sandbox-setup) to run it outside the sandbox. An `aws` command with `--profile` or an `AWS_PROFILE=` prefix stays sandboxed under an `aws *` pattern, so use `allowRead` and `allowWrite` for it.

> [!WARNING]
>
> On Linux and WSL2, a file that a sandboxed command writes into a [hidden folder](/docs/en/sandbox-reference) can be discarded without an error. Run login commands outside the sandbox. If a Git repository tracks files in that folder, sandboxed `git` shows them as deleted, and `git commit -a` commits the deletion.

### A GPG-signed commit fails with `No secret key`

GPG-signed commits can fail with `gpg: signing failed: No secret key` because `~/.gnupg` is [hidden by default](/docs/en/sandbox-reference).

**What to do:** make the commit outside the sandbox: run `git commit` in your own terminal, or approve an [unsandboxed retry](/docs/en/sandbox-setup) if Claude offers one.

### `docker` commands fail

**What to do:** add a pattern that matches only the `docker` commands you need, such as `docker compose *`, to the [`sandbox.excludedCommands` list](/docs/en/sandbox-setup), so they run unsandboxed. Have Claude omit `cd` from these commands, because `cd` [can keep the command sandboxed](/docs/en/settings-reference).

### Chromium or rootless Podman fails on Linux

On Linux and WSL2, programs that create user namespaces, such as Chromium and rootless Podman, can fail in a sandboxed command.

**What to do:** each of these errors has a different fix:

| Error | Fix |
| :- | :- |
| Chromium: `No usable sandbox!` | Pass the `--no-sandbox` flag, which turns off Chromium's sandbox for web content |
| Podman: `cannot clone: Operation not permitted` | Add a pattern that matches only the Podman commands you need, such as `podman build *`, to the [`sandbox.excludedCommands` list](/docs/en/sandbox-setup) |
| `unshare: unshare failed: Operation not permitted` | See the [`sandbox.allowNestedUserNamespaces` setting](/docs/en/settings-reference). That setting can let code escape the sandbox |

## Git and file errors in sandboxed commands

With Bash sandboxing on, a sandboxed command can fail when it writes outside the [writable folders](/docs/en/sandbox-reference), or to a [protected path](/docs/en/sandbox-reference) such as `.git/config`.

### `Read-only file system`, `Device or resource busy`, or `Operation not permitted` when writing a file

**What to do:** find the path that the command tried to write to. These fixes cover a hidden credential folder, another folder outside the writable folders, and a protected path:

* **A [hidden credential folder](/docs/en/sandbox-reference), such as `~/.aws`**: run the command outside Claude Code.
* **Another folder outside the writable folders**: add the folder to the [`sandbox.filesystem.allowWrite` list](/docs/en/sandbox-setup). On Linux and WSL2, make sure the folder exists.
* **A [protected path](/docs/en/sandbox-reference)**: edit that file outside Claude Code.

### Writes to an allowed path fail when your home directory is behind a symlink

If the path to your home directory goes through a symlink, sandboxed commands can't write to `~/` paths that you allow with [`allowWrite`](/docs/en/settings-reference), [`permissions.additionalDirectories`](/docs/en/settings-reference), or an [`Edit` rule](/docs/en/permissions). On Claude Code v2.1.341 or later, the CLI warns `Sandboxed commands can't write through your symlinked home folder`. To list the affected paths, run `/status` in a CLI session.

To allow the writes, keep your `~/` allow and deny entries and add their real paths. If an administrator manages your sandbox settings, ask them to follow these steps. Update the deny entries before the allowed paths:

1. In your shell, run `cd ~ && /bin/pwd -P` to find your home directory's real path, such as `/data/you`.
2. For each deny entry that matches, contains, or is inside an allowed path, add that entry's real path beside it. Otherwise the sandbox may not enforce the entry. Check [`denyRead`](/docs/en/settings-reference), [`denyWrite`](/docs/en/settings-reference), [`credentials.files`](/docs/en/settings-reference), and the `Read` and `Edit` deny rules in each [settings file](/docs/en/settings). In a permission rule, start the real path with `//`, as in `Read(//data/you/work/secrets/**)`.
3. Add the real path of each allowed `~/` path. For example, add `/data/you/work` beside `~/work` in `allowWrite`, or `Edit(//data/you/work/**)` beside `Edit(~/work/**)`. Do the same for [`allowRead`](/docs/en/settings-reference) entries inside those paths.

### `unable to unlink old`

During a merge or checkout, Bash sandboxing blocked Git from replacing a file, such as a file at a [protected path](/docs/en/sandbox-reference). Git can print `unable to unlink old`, switch branches, and leave the blocked file unchanged.

**What to do:** open a terminal outside Claude Code and follow these steps:

1. Check `git status` for partially updated files.
2. Check `git stash list` for stashed changes.
3. Finish the merge or checkout in the same terminal.

### `could not lock config file .git/config`

Git commands such as `git config` and `git remote add` write to `.git/config`, which is a [protected path](/docs/en/sandbox-reference).

**What to do:** run these Git commands in a terminal outside Claude Code.

### `Unable to create '…/index.lock'`

If you started Claude Code in a subfolder of a Git repository, the repository's `.git` folder can be outside the writable folders.

**What to do:** restart Claude Code at the root of the repository or worktree.

### Empty read-only files appear in your project

On Linux and WSL2, while a sandboxed command runs, you can see 0-byte read-only placeholder files at denied paths where no file existed yet, such as a [protected path](/docs/en/sandbox-reference).

A placeholder can stay behind, such as when you [move the session to the background](/docs/en/agent-view) while a sandboxed background command is still running. Until you delete a leftover placeholder, creating a file or folder with the same name can fail, even in a later session.

**What to do:** if placeholder files remain after the command ends, follow these steps:

1. Run `claude doctor` in the folder where the session started.
2. Follow the [steps to remove these sandbox mask files](/docs/en/errors).

### `HEAD`, `objects`, or `refs` renamed or deleted after a sandboxed command ends

After a sandboxed command ends, Claude Code can rename or delete a new `HEAD`, `objects`, or `refs` entry, including one you created. These entries can make a folder look like a bare git repository.

**What to do:** these fixes cover each kind of entry:

* **File, link, or empty folder**: close Claude Code sessions in the folder that held the entry, then recreate the deleted entry. Use the same fix for a new `.git` file or empty `.git` folder, which Claude Code can also delete.
* **`objects` or `refs` folder with contents**: the folder can be renamed to `<name>.claude-sandbox-quarantine-<hex>`, contents intact. Close Claude Code sessions in the parent folder, move the `HEAD` file or symlink out of the parent folder, and rename the quarantined folder to `<name>`.

To keep a new `objects` or `refs` folder, start Claude Code sessions with no `HEAD` file or symlink beside the folder, and leave something in the folder.

## Bash sandboxing startup and mid-session errors

Bash sandboxing can fail when Claude Code starts, or stop working later in a session. On Linux and WSL2, [install the `bubblewrap` and `socat` packages](/docs/en/sandbox-setup) before you try the fixes in this section.

### Commands run unsandboxed with Bash sandboxing on

`/sandbox` shows only the **Dependencies** tab, or `/status` lists `Sandbox not running`. Either means Bash sandboxing failed to start, and Claude's shell commands can run unsandboxed.

**What to do:** fix the reason for the failure that `/sandbox` or `/status` shows, then restart Claude Code.

### `Ubuntu's AppArmor restriction on user namespaces stops bubblewrap here`

Ubuntu's AppArmor restriction on user namespaces is on if `sysctl kernel.apparmor_restrict_unprivileged_userns` returns `1`. With that restriction on, bubblewrap can also print `setting up uid map: Permission denied` or `loopback: Failed RTM_NEWADDR: Operation not permitted`. While the restriction stops bubblewrap, Claude's shell commands run unsandboxed unless the [`sandbox.failIfUnavailable` setting](/docs/en/settings-reference) is on.

**What to do:**

1. Add an AppArmor profile (section: Add an AppArmor profile for bubblewrap). Skip this step if your managed settings set [`sandbox.bwrapPath`](/docs/en/settings-reference) to a path other than `/usr/bin/bwrap`.
2. If the restriction still stops bubblewrap, run `sudo sysctl -w kernel.apparmor_restrict_unprivileged_userns=0` and restart Claude Code. That command disables the restriction for every program until you restart your computer.

#### Add an AppArmor profile for bubblewrap

Run this command in a terminal to create an AppArmor profile that allows user namespaces for `/usr/bin/bwrap`:

```bash theme={null}
sudo tee /etc/apparmor.d/bwrap > /dev/null <<'EOF'
abi <abi/4.0>,
include <tunables/global>

profile bwrap /usr/bin/bwrap flags=(unconfined) {
  userns,
  include if exists <local/bwrap>
}
EOF
```

Then run `sudo systemctl reload apparmor` and restart Claude Code. If the restriction still stops bubblewrap, lift it with `sysctl`.

### `Can't mount proc on /newroot/proc`

When Claude Code runs in an unprivileged container, bubblewrap can print `Can't mount proc on /newroot/proc`.

**What to do:** see the [`sandbox.enableWeakerNestedSandbox` setting](/docs/en/settings-reference). That setting exposes process information that the sandbox would otherwise hide.

### `sandbox required but unavailable`

Claude Code exits at startup because Bash sandboxing is unavailable and the [`sandbox.failIfUnavailable` setting](/docs/en/settings-reference) is on.

**What to do:** fix the reason that the error message gives, such as a missing `bubblewrap` or `socat` package. On native Windows or WSL1 (section: Sandboxing needs WSL2), [run Claude Code in WSL2](/docs/en/setup).

### Commands refused with `Sandbox is required`

Bash sandboxing failed in a session that requires it, such as a session with the [`sandbox.failIfUnavailable` setting](/docs/en/settings-reference) on.

**What to do:** fix the reason that follows `but failed to initialize:` or `stopped being available in this session:` in the error message. Then restart Claude Code.

### `Sandboxing is disabled for the rest of this session`

Bash sandboxing failed to initialize, so Claude Code refused the command Claude tried to run and turned sandboxing off. Claude's later commands in this session run unsandboxed.

**What to do:** restart Claude Code to retry Bash sandboxing. To have Claude Code refuse sandboxed commands instead of running them unsandboxed the next time Bash sandboxing fails, turn on the [`sandbox.failIfUnavailable` setting](/docs/en/settings-reference).

## `/sandbox` command errors

The `/sandbox` command can fail to save a change to your Bash sandboxing settings.

### `Sandbox settings can't be changed here`

The `/sandbox` command stops with `Sandbox settings can't be changed here` because one of these keys is set in managed settings or with the `--settings` flag:

* `sandbox.enabled`
* `sandbox.autoAllowBashIfSandboxed`
* `sandbox.allowUnsandboxedCommands`

**What to do:**

1. Run `/status` and read the **Setting sources** line.
2. Fix the source that the line lists:
   * **`Command line arguments`**: remove those keys from the `--settings` flag, then restart Claude Code.
   * **`Enterprise managed settings`**: an admin needs to change those keys.

### `Sandboxing needs WSL2`

**What to do:** to move your Linux distribution from WSL1 to WSL2, follow these steps:

1. In PowerShell, run `wsl -l -v` to find your distribution's name.
2. Run `wsl --set-version <distribution> 2`.

### `Sandbox settings not changed`

Claude Code failed to save the change you made in `/sandbox` to `.claude/settings.local.json`.

**What to do:** these fixes cover invalid JSON and other reasons that the error message gives:

* **Starts with `Invalid JSON syntax in settings file`**: fix the JSON in that file.
* **Another reason**: restart Claude Code in a folder you can write to, or set the [`sandbox` keys](/docs/en/settings-reference) in `~/.claude/settings.json`.

## Next steps

To change your sandbox settings, see these pages:

* [Set up Bash sandboxing](/docs/en/sandbox-setup)
* [Look up sandbox settings](/docs/en/settings-reference)
