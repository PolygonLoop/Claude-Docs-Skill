Source: https://code.claude.com/docs/en/settings

# Settings files and precedence

> Change Claude Code settings, pick the scope a key belongs in, verify the change, and learn which value Claude Code uses when a key is set in several places.

Settings are the JSON keys that change how Claude Code behaves: which model it starts with, what it can run without asking, which files it can't read, how it looks in your terminal, and what your organization enforces.

> [!TIP]
>
> To look up a specific key, go to [All settings](/docs/en/settings-reference), which lists every key with the file you set it in, its default, and an example.

Claude Code reads settings from JSON settings files such as `~/.claude/settings.json`. It looks for them in a few locations, and the file it reads a setting from decides who the setting applies to (section: Settings files and who they affect). This page covers those files: which one to put a setting in, how to change a setting and confirm it applied, and which value Claude Code uses when the same key is set in more than one file. [Configure permissions](/docs/en/permissions) covers what Claude Code can run without asking and how to write `allow`, `ask`, and `deny` rules.

> [!NOTE]
>
> This page covers Claude Code running on your machine: the terminal, the [VS Code](/docs/en/vs-code) and [JetBrains](/docs/en/jetbrains) extensions, and the [desktop app](/docs/en/desktop), which all read the same settings files. A [cloud session](/docs/en/claude-code-on-the-web) runs on a different machine and reads only some of them; see Settings in cloud sessions.

## Settings files and who they affect

Claude Code reads settings from four files, and an organization can also deliver managed settings from the claude.ai console. Each source has a scope: the set of people and projects a setting saved in it applies to, whether that's only you, everyone in a project, or everyone in your organization.

| Scope | File | Who it affects | Use it for |
| :- | :- | :- | :- |
| User | `~/.claude/settings.json` | You, in every project on this machine | Personal preferences: theme, editor mode, default model, your own permission rules |
| Shared project | `.claude/settings.json` | Everyone working in the folder that contains it. In a git repository, commit it so teammates get it | Team permissions, hooks, plugins, and the environment variables the project needs |
| Project local | `.claude/settings.local.json` | You, in this one project only. Claude Code keeps it out of git when it creates the file; if you create it by hand, add it to `.gitignore` yourself | Personal overrides for one project, and testing before you share |
| Managed | `managed-settings.json` and other [managed sources](/docs/en/managed-settings) | Everyone your organization deploys it to; Settings precedence says what can override it | Security policy and compliance requirements |

In the File column, `~/.claude` is the `.claude` folder in your home directory, and a bare `.claude` is the `.claude` folder inside your project.

### Compare the scope of each settings file

Suppose you have three projects on your machine, `website/`, `api/`, and `acme-app/`, a teammate has their own clone of `acme-app/`, and you start a cloud session (section: Settings in cloud sessions) on `acme-app/`.

The graphic below shows which of those folders a setting applies in when you start Claude Code from them. Click a settings file to see the folders it reaches.

Settings file

Your machine

A teammate’s machine

A cloud session

* **`~/.claude/settings.json`**: every project on your machine, and nothing on your teammate's or in the cloud session
* **`acme-app/.claude/settings.json`**: your `acme-app/`. It reaches your teammate's clone and the cloud session only if you commit the file to version control; until you do, it's a file on your disk like any other and nobody else has it
* **`acme-app/.claude/settings.local.json`**: your `acme-app/` only. Claude Code adds it to your global git excludes the first time it writes the file, so it stays out of your commits; if you create the file by hand, add it to `.gitignore` yourself (section: Keep personal settings out of a repository)
* **Managed settings**, whether a `managed-settings.json` file, an MDM policy, or [server-managed settings](/docs/en/server-managed-settings) from the claude.ai console: every project on every machine your organization deploys it to, or that you sign in to with your organization account. Only server-managed settings reach the cloud session

### Find or create your settings files

Installing Claude Code doesn't create any settings file. If your machine or project already has one, it came from one of these sources:

* **Managed**: your organization deploys it. You don't create or edit it.
* **Shared project**: a project that already uses Claude Code may have one committed. If not, create it at `.claude/settings.json` in the project folder.
* **User** and **Project local**: create them yourself, or let Claude Code create them. It writes `~/.claude/settings.json` when you save a user setting, such as the theme. It writes `.claude/settings.local.json` when you give a standing approval on a permission prompt, such as "Yes, and don't ask again" for a Bash command.

> [!NOTE]
>
> On Windows, `~/.claude` means `%USERPROFILE%\.claude`. To keep the home-directory files somewhere else, set [`CLAUDE_CONFIG_DIR`](/docs/en/env-vars); Claude Code then stores your settings, session history, and plugins there instead.

Claude Code also keeps a fifth file, [`~/.claude.json`](/docs/en/claude-directory), that it writes for itself; you don't need to edit it. It holds your account details, [MCP server](/docs/en/mcp) configurations, per-project state such as trust decisions, and the [global config keys](/docs/en/settings-reference) that `/config` writes for you.

### Share settings with your team

Commit `.claude/settings.json` so everyone who clones the repository gets the same permissions, hooks, and plugin settings. Each teammate can still override it for themselves in their own `.claude/settings.local.json`, so personal exceptions don't need a commit. For a complete team file, see [a team's shared settings](/docs/en/settings-example).

Some of what you commit waits until each teammate [trusts the folder](/docs/en/permissions), and a few keys never take effect from a repository file; Troubleshoot a setting that doesn't apply covers both.

### Keep personal settings out of a repository

To change a setting for yourself in one project, save it in `.claude/settings.local.json` inside the project. Claude Code applies that file over the committed `.claude/settings.json`, so if the committed file sets `"model": "claude-sonnet-5"` and you want Opus, put `"model": "claude-opus-5-5"` in your local file and only your sessions change.

Claude Code also writes to this file, keeps it out of your commits, and applies its allow rules without the trust step:

* **Claude Code writes it too.** When Claude asks permission to run a Bash command and you choose "Yes, and don't ask again", Claude Code saves that [permission approval](/docs/en/permissions) here as an `allow` rule.
* **You don't need to gitignore it yourself, unless you created it by hand.** The first time Claude Code writes the file in a git repository that doesn't already ignore it, it adds `**/.claude/settings.local.json` to your global git excludes file, so the file stays out of your commits in every repository. That file is `core.excludesFile` when your global git config sets it to an absolute or `~`-prefixed path; otherwise it's `$XDG_CONFIG_HOME/git/ignore`, or `~/.config/git/ignore` when `XDG_CONFIG_HOME` is unset. If you created the file by hand and Claude Code hasn't written to it yet, add it to `.gitignore` yourself.
* **Its allow rules don't wait for trust while the file stays untracked.** Because the file is yours and not the repository's, Claude Code applies its `allow` rules without the [workspace trust](/docs/en/permissions) step it requires for the committed file. If the file is tracked by git, the trust step applies to it too; see [When your local settings file needs trust](/docs/en/permissions).

#### Where Claude Code keeps the local file in a git repository

When Claude asks permission to run a Bash command and you choose "Yes, and don't ask again", Claude Code saves that approval as an `allow` rule in `.claude/settings.local.json`. If you start Claude Code in a subdirectory of a git repository, it reads and writes that file at the repository root and applies the approval across the whole repository. In a [worktree](/docs/en/worktrees), it uses the file at the main checkout's root.

Two rules qualify the root location:

* **When the file stays with `.claude/settings.json` instead**: outside a git repository, when the repository root is your home directory, on Windows, or when the repository root or its `.git` or `.claude` entry isn't owned by your user.
* **Paths in the file don't anchor at the repository root**: a permission rule that starts with `/` or a relative sandbox path [anchors at the session's primary working directory](/docs/en/permissions) instead.

Before v2.1.211, Claude Code kept the file in the starting directory. It still reads a file an earlier version left there alongside the root file. If both files set the same single-value key, such as `model`, the root file's value applies. Permission rules from both files combine unless [managed settings](/docs/en/permissions) restrict them. The Agent SDK's [`resolveSettings()`](/docs/en/agent-sdk/typescript) helper reads the file from the starting directory.

Claude Code reads the shared `.claude/settings.json` from the session's [primary working directory](/docs/en/permissions), so to use a file committed at the repository root, start Claude Code there. After you [move the session with `/cd`](/docs/en/permissions), Claude Code reads both project files from the new directory instead, placing the local file by the same rules. Reading them from the directory you moved to requires Claude Code v2.1.246 or later. For a worktree session that you start from the desktop app, see [What worktrees share with the main checkout](/docs/en/worktrees).

### Check what your organization enforces

If your organization manages Claude Code, some settings are decided for you and nothing you put in your own files changes them. To see which, run `/status`: the `Setting sources` line names the managed source that applies to you. [What a developer can change](/docs/en/managed-settings) covers local admin rights and tools other than Claude Code.

Managed settings reach you through the [delivery mechanisms](/docs/en/managed-settings) on the managed settings page, most commonly:

* [Server-managed settings](/docs/en/server-managed-settings), which Claude Code fetches from the claude.ai admin console or a self-hosted [Claude apps gateway](/docs/en/claude-apps-gateway)
* MDM or OS-level policies, and `managed-settings.json` files in a system directory
* An embedding host such as Claude Desktop, through the SDK `managedSettings` option; see [Control policy from an embedding host](/docs/en/managed-settings)

In a [Cowork](https://claude.com/docs/cowork/overview) session that runs on your machine in the Claude Desktop app, Claude Code doesn't fetch server-managed settings from the claude.ai admin console, and it reads policy deployed to your device unless your organization's Claude Desktop configuration sets `requireCoworkFullVmSandbox`. [Where and when a policy applies](/docs/en/managed-settings) covers Cowork and cloud sessions.

If you're the administrator, [Set up Claude Code for your organization](/docs/en/admin-setup) walks through choosing what to enforce, and [Deploy managed settings](/docs/en/managed-settings) covers delivery and how to confirm a policy is in force. For the warning the managed settings editor in the claude.ai admin console can show, see [Configure server-managed settings](/docs/en/server-managed-settings).

## Change a setting

You can change a setting from the `/config` menu, by editing a settings file, or for one session from the command line.

Claude Code's system prompt isn't published. To give Claude standing instructions, use [`CLAUDE.md` files](/docs/en/memory) or the `--append-system-prompt` flag.

### Use the /config menu

Run `/config` inside Claude Code and open the **Config** tab. It lists a short set of personal options such as theme, editor mode, and verbose output, not every settings key. Select an option to change it; Claude Code saves it for you:

* **Most options**: `~/.claude/settings.json`
* **Output style**: `.claude/settings.local.json`
* **The [global config options](/docs/en/settings-reference)**: `~/.claude.json`

To set one option without the menu, pass `key=value`, such as `/config verbose=true`.

> [!NOTE]
>
> `/config` is part of the terminal interface. The [VS Code](/docs/en/vs-code) chat panel and the [desktop app](/docs/en/desktop) don't open it; change settings there by editing a settings file or through those apps' own settings.

### Edit a settings file

Open the settings file for the scope you want in your editor and add or change a key. Settings files are strict JSON: a `//` comment or a trailing comma is a syntax error, and Claude Code reports the file as a Settings Error (section: Fix a broken settings file) at the next start. For example, to let Claude Code run your lint and test commands without asking and stop it reading `.env` files, add this to `~/.claude/settings.json`:

```json ~/.claude/settings.json theme={null}
{
  "$schema": "https://json.schemastore.org/claude-code-settings.json",
  "permissions": {
    "allow": [
      "Bash(npm run lint)",
      "Bash(npm run test *)"
    ],
    "deny": [
      "Read(./.env)",
      "Read(./.env.*)"
    ]
  }
}
```

Each entry under `permissions` is a rule that names a tool and what it may do; [Configure permissions](/docs/en/permissions) explains the syntax. The `$schema` line points to the [published JSON schema](https://json.schemastore.org/claude-code-settings.json) for Claude Code settings, which gives you autocomplete and inline validation in VS Code, Cursor, and any other editor that supports JSON schema. The schema can lag behind the newest CLI releases, so a validation warning on a recently documented key doesn't mean your configuration is invalid.

After you save, run `/status` inside Claude Code to confirm the file loaded; Confirm what loaded says what the `Setting sources` line shows and how a broken file is reported.

For a complete personal file, team file, and organization file, each shown with a comment on every key it sets, see the [example settings files](/docs/en/settings-example).

### Change a setting for one session

To try a value without saving it, set it when you start Claude Code. You have three ways to do it:

* **`--settings`**: pass a key as JSON, inline or as a path to a file. Claude Code applies it above your user, project, and local files and below managed settings. With `--settings`, you can't set [`Managed` or `Global config`](/docs/en/settings-reference) keys or some user settings keys, such as [`prependPlugins`](/docs/en/settings-reference).
* **A flag for that key**: some keys have their own flag, such as `--model` for `model` and `--effort` for `effortLevel` and `modelSettings`.
* **An environment variable**: export the key's paired variable before you run `claude`, such as `ANTHROPIC_MODEL` for `model`.

Each key's entry on the [settings reference](/docs/en/settings-reference) lists its per-session overrides and which one takes precedence, so check the entry for the key you want to change.

Commands you run inside a session mostly save your choice: when you change a setting in `/config`, Claude Code writes it to your settings files, and `/model` saves the value as your default for new sessions.

If you press `s` in the `/model` picker, Claude Code switches the model without saving it as your user default. [Adjust effort level](/docs/en/model-config) says which `/effort` picks Claude Code saves as your default for the model you're using and which apply to the current session only.

For example, to start one session on Opus without changing your default:

```bash theme={null}
claude --settings '{"model": "claude-opus-5-5"}'
```

### When edits take effect

Claude Code watches your settings files and reloads them when they change, so it applies most edits to the running session without a restart, including edits to `permissions`, `hooks`, and credential helpers such as `apiKeyHelper`. Claude Code also loads a settings file you create mid-session if its folder existed when the session started. For the project's `.claude/` folder, it loads the file even when you create the folder in the same session.

The reload covers user, project, local, and managed settings. Claude Code runs the [`ConfigChange` hook](/docs/en/hooks) for direct edits to settings files, not for managed settings that arrive from MDM or the claude.ai console. Managed settings that arrive through MDM or from the claude.ai console reach a running session on a schedule rather than on save; the [delivery table](/docs/en/managed-settings) gives it per source.

Claude Code reads some keys only once, at session start, so an edit to one of them doesn't reach the running session. Admin-side keys that also wait for a restart, such as `requiredMinimumVersion`, are listed under [where and when a policy applies](/docs/en/managed-settings). The ones you're most likely to edit mid-session:

* [`model`](/docs/en/settings-reference): use [`/model`](/docs/en/model-config) to switch mid-session. Each model has its own prompt cache, so the first request after a switch re-reads the whole conversation uncached; see [Switching models](/docs/en/prompt-caching)
* [`effortLevel`](/docs/en/settings-reference) and [`modelSettings`](/docs/en/settings-reference): use [`/effort`](/docs/en/model-config) to change effort mid-session

If you remove [`permissions.blockReadsOutsideWorkingDirectories`](/docs/en/settings-reference) mid-session, the file tools keep the block in the running session. To lift it, remove the key from every settings file that sets it, then restart each running session.

### Confirm what loaded

Run `/status` inside Claude Code to see which settings sources are active. The **Status** tab includes a `Setting sources` line that lists the sources in use, such as `User settings` or `Project local settings`, and skips empty files. Settings you pass with the `--settings` flag show as `Command line arguments`.

When [managed settings](/docs/en/admin-setup) are in effect, the managed settings entry shows in parentheses how they reached your machine.

To list settings entries Claude Code rejected, run [`claude doctor`](/docs/en/debug-your-config).

### Fix a broken settings file

Claude Code reports broken JSON and some invalid values at the start of an interactive session:

* **Settings Error**: a user, project, or local file has invalid JSON or a value the schema rejects. At the start of an interactive session Claude Code shows a dialog that lets you fix the file with Claude's help, exit, or continue without the broken settings.
* **Settings Warning**: only individual entries fail, such as a malformed permission rule or an unknown hook event name. Claude Code skips those values and keeps the rest of the file in effect.
* **Managed settings**: Claude Code keeps enforcing the rest of the file. [Invalid entries in managed settings](/docs/en/managed-settings) says what it drops and which keys fall back to a stricter value until you fix them. For a managed settings document that isn't valid JSON, see [Managed settings document could not be parsed](/docs/en/errors).
* **Configuration error**: [`~/.claude.json`](/docs/en/claude-directory) can't be parsed. A `claude -p` run exits. See [Configuration error in \~/.claude.json](/docs/en/errors) to restore an earlier copy. Claude Code copies the broken file to `~/.claude/backups/.claude.json.corrupted.<timestamp>`, and in an interactive session asks whether to exit and fix it or reset to the default configuration. When the file is blank and there's no backup to restore, Claude Code starts with default settings.

After you continue, run `/status` to see the affected files and `claude doctor` for the details of each error.

#### Broken settings in a `-p` run

A `-p` run shows no dialog. Unless [a managed settings document can't be parsed](/docs/en/errors), Claude Code skips a broken user, project, or local file or its broken values and continues with the rest.

With the default `text` [output format](/docs/en/headless), stderr lists what didn't load or was skipped:

```text theme={null}
These settings did not load, so nothing in them is in effect, including hooks, permission rules and sandbox settings, though environment variables they already set can stay:
  /home/you/.claude/settings.json (cleanupPeriodDays): Expected number, but received string
These settings entries were skipped; the rest of each source is in effect:
  /home/you/app/.claude/settings.json (permissions.allow): Invalid permission rule "Bash(ls) x" was skipped: Malformed Tool(content) rule. Rules take the form Tool or Tool(content) and must end at the closing ")"; parentheses inside the content are literal
Fix each problem listed, then start Claude Code again. For settings sent with applyFlagSettings, shown as SDK inline settings, send them again instead.
```

After a `-p` run that ignores a setting, run `claude doctor` from your terminal to see what it dropped.

## Settings precedence

When the same key appears in more than one place, Claude Code uses the value from the highest level that sets it. The stack below shows the levels, highest on top; a key at a higher level overrides the same key anywhere below it.

Settings precedence, highest first: managed settings, command line, project local, shared project, user. A key set at a higher level overrides the same key set lower down.

In order, highest precedence first:

1. **Managed settings**: what your organization deploys through a `managed-settings.json` file, an MDM policy, or [server-managed settings](/docs/en/server-managed-settings). Nothing in your own settings files or `--settings` overrides a managed key. For the managed keys a flag such as `--model` can change for one session, see [What a developer can change](/docs/en/managed-settings).
2. **Command line**: JSON you pass with `--settings <file-or-json>`, for one session only. See Change a setting for one session.
3. **Project local settings** (`.claude/settings.local.json`): your personal settings for this project.
4. **Shared project settings** (`.claude/settings.json`): settings checked into source control.
5. **User settings** (`~/.claude/settings.json`): your personal settings for every project.

Environment variables aren't a level in this stack. When a behavior has both a shell variable and a settings key, which one applies is decided per pair, not by level: `ANTHROPIC_MODEL` exported in your shell applies over the `model` key from any file, while `ANTHROPIC_DEFAULT_MODEL` applies only when no file sets `model`. The [environment variables reference](/docs/en/env-vars) says which keys have a pair and which one Claude Code reads first. An `env` block inside a settings file is an ordinary key and follows the levels above.

For a few security-sensitive keys, Claude Code honors a stricter value from a lower level over a managed value; Exceptions to managed settings precedence lists them.

### Lists merge instead of overriding

When you set the same list key, such as `permissions.allow`, in more than one file, Claude Code combines the lists instead of picking one, so each file can add entries without removing another file's. Four keys that hold model lists or per-model entries follow their own rules:

* [`fallbackModel`](/docs/en/settings-reference) is an ordered chain where position carries meaning, so Claude Code takes the whole value from the highest-precedence file that defines it.
* [`modelPicker`](/docs/en/settings-reference) holds one ordered list of rows plus a replace flag, so Claude Code never merges rows from two sources. It takes the whole value from the highest of managed settings, `--settings`, and user settings that defines it, and ignores the key in project and local settings. Requires Claude Code v2.1.242 or later.
* [`availableModels`](/docs/en/settings-reference): when the managed settings Claude Code applies define it, Claude Code applies that list as-is and ignores entries you add in user, project, or local settings, unless an app that embeds Claude Code supplies its own model list; see Exceptions to managed settings precedence. Across managed sources the list never merges either; [how Claude Code combines managed sources](/docs/en/managed-settings) says which source's list applies. Across non-managed scopes Claude Code merges the arrays as usual.
* [`modelSettings`](/docs/en/settings-reference): Claude Code resolves it one model at a time, together with [`effortLevel`](/docs/en/settings-reference). The `modelSettings` entry states which file's value applies to a model.

### Precedence examples

While Claude works, Claude Code shows a one-line tip under the spinner, such as "Use /config to change your default permission mode (including Plan Mode)". Suppose you want those tips off, so you set [`spinnerTipsEnabled`](/docs/en/settings-reference) to `false` in `~/.claude/settings.json`. Each scenario below is something that can turn them back on, and what you can do about it.

#### Team settings override personal settings

Your team's `.claude/settings.json` sets it to `true`. Claude Code uses the project value because shared project sits above user, so you see tips in that project and nowhere else.

You can get your value back: add `"spinnerTipsEnabled": false` to `.claude/settings.local.json` in that project. Project local sits above shared project, so your sessions there stop showing tips and your teammates' sessions don't change.

#### Organization settings override everything

If your organization's managed settings set the `spinnerTipsEnabled` key to `true`, that value overrides user, project, and local settings and the `--settings` flag.

To turn the tips off, ask your administrator to change the managed value. Run `/status` to see which managed source applies.

#### The command line overrides your files for one session

You started the session with `claude --settings '{"spinnerTipsEnabled": true}'`. Command line sits above every file except managed, so that session shows tips even though your files say `false`.

You get your value back on the next session; `--settings` lasts one session and doesn't write to any file.

#### A flag or environment variable sets the same thing

Some keys have a command line flag or an environment variable that overrides the settings value regardless of which file set it: `ANTHROPIC_MODEL` overrides the [`model`](/docs/en/settings-reference) setting, and `--model` overrides both for a session.

Whether you can get your value back depends on the key: unset the variable or drop the flag, and check the key's entry on the [settings reference](/docs/en/settings-reference) and the variable's row on the [environment variables reference](/docs/en/env-vars) for which one Claude Code uses.

### Troubleshoot a setting that doesn't apply

When you set a key and Claude Code doesn't behave as if you had, start with `/status` to see which files it loaded, then find your symptom below. [Debug your configuration](/docs/en/debug-your-config) covers the wider checks, including a clean-configuration test.

#### A value you set is ignored

Something else is setting the same key, the file can't set that value, or the file didn't load:

* **A higher level sets it.** Another settings file, a `--settings` flag, or a managed source sets the key above yours; the stack (section: Settings precedence) says which. A flag or environment variable can also override the key on its own, decided key by key; the key's entry on the [settings reference](/docs/en/settings-reference) says which one Claude Code uses, and the [`env` entry](/docs/en/settings-reference) covers a managed `env` value versus a shell export.
* **A security key keeps its strict value.** For a few keys Claude Code honors the restrictive value from any file, so a project `true` for [`disableClaudeAiConnectors`](/docs/en/settings-reference) stays on; see Exceptions to managed settings precedence.
* **The file can't set that value.** [`permissions.defaultMode`](/docs/en/settings-reference) values `auto` and `bypassPermissions` don't take effect from project or local settings; set them in user or managed settings instead, or pass `--permission-mode` for one session. Before v2.1.257, `bypassPermissions` took effect from any file.

  A telemetry export variable in an [`env`](/docs/en/settings-reference) block doesn't take effect from project or local settings either, apart from a few off values. [Variables Claude Code ignores in `env`](/docs/en/settings-reference) lists the variables and those values.
* **The file is broken.** Invalid JSON or a rejected value makes Claude Code skip the file or the entry; see Fix a broken settings file.

#### A change you made in Claude Code is lost in new sessions

When you save a choice for new sessions from inside Claude Code, such as a default model with `/model`, Claude Code writes it to your user settings file, `~/.claude/settings.json`. If you can't write to that file, for example because another tool generates it or links it to a read-only copy, the change applies to the current session and is gone in the next one. Set the key in the tool that generates the file, or replace the file with one you can write to.

If you can write to the file and the change still doesn't last, check whether the change was for one session only (section: Change a setting for one session) or a higher level sets the same key (section: A value you set is ignored). For the `model` key, [A new session starts on a different model than you picked](/docs/en/model-config) lists more causes.

#### A managed change hasn't reached you

Managed sources reach a running session on the schedule in the [delivery table](/docs/en/managed-settings), so restart the session first. If `/status` then names a different source than the one your administrator changed, a higher-priority source applies; [How Claude Code combines managed sources](/docs/en/managed-settings) gives the order.

#### A committed key doesn't reach teammates

Two things keep a key in `.claude/settings.json` from applying for everyone who clones it:

* **Claude Code ignores the key in a repository file.** Look for `User, local, or managed`, `User or managed`, `User`, `Managed`, or `Global config` in the Scope column of the [settings index](/docs/en/settings-reference). Those keys never apply from the shared file, apart from a few that a repository file can still switch off. Each of those entries says so on its Scope line. `Global config` keys apply only from `~/.claude.json`.

  Inside the `env` key, the telemetry export variables never apply from the shared file either, apart from a few off values; see [Variables Claude Code ignores in `env`](/docs/en/settings-reference).
* **The key waits for trust.** `permissions.allow` rules, `permissions.additionalDirectories`, `extraKnownMarketplaces`, and most [`env`](/docs/en/settings-reference) values apply only after each teammate [trusts the folder](/docs/en/permissions). Until then they still see prompts and don't get plugins from a marketplace the file declares. `deny` and `ask` rules apply right away.

#### Permission rules combine differently than you expected

* **You chose "Yes, and don't ask again" on a permission prompt but still get prompted for the same tool.** That choice saved an `allow` rule to your local file, and an `allow` rule there doesn't outrank an `ask` rule from a project or managed file; [how permission rules combine](/docs/en/permissions) explains the order. In the VS Code extension the approval card lets you pick the destination file, including the project's shared file, which changes the rule for everyone; in the CLI, Claude Code writes only to your local file.
* **Your organization's allow rules still apply alongside yours.** That's expected: Claude Code merges [`permissions.allow`](/docs/en/settings-reference) across scopes. If your organization sets [`allowManagedPermissionRulesOnly`](/docs/en/settings-reference), the key limits which of your own rules apply.

### Exceptions to managed settings precedence

For a few keys whose values restrict a session, Claude Code honors a restrictive value from a scope that otherwise couldn't override managed settings.

The following table lists those keys, the value Claude Code honors, and from where:

| Key | Value Claude Code honors | Notes |
| :- | :- | :- |
| [`disableClaudeAiConnectors`](/docs/en/settings-reference) | `true` from any scope | Honored even when a managed source sets `false` |
| [`disableRemoteControl`](/docs/en/settings-reference) | `true` from any scope | Honored even when a managed source sets `false`. Requires Claude Code v2.1.339 or later |
| [`enableArtifact`](/docs/en/settings-reference) | `false` from any scope, and `disableArtifact: true` from any scope | Honored even when a managed source sets `true`; nothing turns the [Artifact tool](/docs/en/artifacts) back on. Requires Claude Code v2.1.242 or later |
| [`isolatePeerMachines`](/docs/en/settings-reference) | `true` from any scope | Honored even when a managed source sets `false` |
| [`permissions.blockReadsOutsideWorkingDirectories`](/docs/en/settings-reference) | `true` from any scope | Honored even when a managed source sets `false`. Requires Claude Code v2.1.257 or later |
| [`permissions.blockWritesOutsideWorkingDirectories`](/docs/en/settings-reference) | `true` from any scope | Honored even when a managed source sets `false`. Requires Claude Code v2.1.314 or later |
| [`permissions.denyInsteadOfPrompting`](/docs/en/settings-reference) | `true` from `~/.claude/settings.json` or `--settings` | Honored even when a managed source sets `false`. Requires Claude Code v2.1.319 or later |
| [`autoMode.classifyAllShell`](/docs/en/settings-reference) | `true` from `~/.claude/settings.json` or `--settings` | Honored even when a managed source sets `false` |
| [`remoteControlAtStartup`](/docs/en/settings-reference) | `false` from `.claude/settings.json` or `.claude/settings.local.json` | Honored even when a managed source sets `true`; a project or local `true` is ignored. For a server-managed `true`, see [Enable Remote Control for all sessions](/docs/en/remote-control) |
| [`crossSessionInbound`](/docs/en/settings-reference) | A stricter value from `.claude/settings.json` or `.claude/settings.local.json`, on the `accept` \< `hold` \< `refuse` ladder | Honored over managed, `--settings`, and user values; a project or local value that isn't stricter is ignored |
| [`useAutoModeDuringPlan`](/docs/en/settings-reference) | `false` from any managed source, `--settings`, `~/.claude/settings.json`, or `.claude/settings.local.json` | Honored even when the winning managed source sets `true`; a `false` in `.claude/settings.json` is ignored. See [the key's entry](/docs/en/settings-reference) for when a user or local `false` doesn't apply |
| [`syncClaudeAiSkills`](/docs/en/settings-reference) | `false` from any managed source, `--settings`, `~/.claude/settings.json`, or `.claude/settings.local.json` | Honored even when the winning managed source sets `true`; a `false` in `.claude/settings.json` is ignored |
| [`syncClaudeAiPlugins`](/docs/en/settings-reference) | `false` from any managed source, `--settings`, `~/.claude/settings.json`, or `.claude/settings.local.json` | Honored even when the winning managed source sets `true`; a `false` in `.claude/settings.json` is ignored |
| [`maxEffortLevel`](/docs/en/settings-reference) | A lower cap from any scope, including `--settings` | Honored even when the managed settings Claude Code applies set a higher cap; the lowest cap applies. Requires Claude Code v2.1.267 or later |

An app that runs Claude Code inside itself and sets [`CLAUDE_CODE_PROVIDER_MANAGED_BY_HOST`](/docs/en/env-vars) is also an exception. Claude Code takes that app's model configuration over the `model`, `fallbackModel`, `modelPicker`, and `modelOverrides` keys from every managed source, and over the model-selection variables in a managed `env` block, such as `ANTHROPIC_MODEL` and the `ANTHROPIC_DEFAULT_*_MODEL` family. Claude Code keeps a managed [`availableModels`](/docs/en/settings-reference) allowlist in force unless the app supplies its own.

## Settings in cloud sessions

A [cloud session](/docs/en/claude-code-on-the-web) runs in a [cloud environment](/docs/en/cloud-environments) on a fresh clone of your repository. That changes which settings reach it:

* **Cloud threads in a project**: in a cloud thread in a [project](/docs/en/claude-projects), none of a repository's `.claude/settings.json` permission rules, hooks, or `env` apply, however many repositories the project has. [What threads pick up from your repositories](/docs/en/claude-projects) lists what to use instead.
* **Shared project settings** (`.claude/settings.json`): read if the session started with one repository and none was added since. Commit a setting there to apply it in those sessions. Some sessions, such as a project's threads, [load less of the file](/docs/en/cloud-environments).
* **Shared project settings with several repositories**: in an Anthropic-hosted environment, a session with several repositories starts above the clones and reads only the `enabledPlugins` and `extraKnownMarketplaces` keys from each repository's `.claude/settings.json`, not permission rules, hooks, `env`, or other keys. The marketplaces a repository declares still [aren't added in a cloud session](/docs/en/cloud-environments). For a self-hosted environment, see [which repository's settings apply](/docs/en/self-hosted-environments-configuration).
* **User and project local settings** (`~/.claude/settings.json` and `.claude/settings.local.json`): your copies aren't read in the cloud environment. Both stay on your machine, and the local file isn't in the clone.
* **Managed settings**: a `managed-settings.json` file or MDM profile on your device doesn't reach a cloud session. Your organization's [server-managed settings](/docs/en/server-managed-settings) do; [surface coverage](/docs/en/model-config) lists which cloud sessions receive them. A [self-hosted environment](/docs/en/self-hosted-environments) also reads the managed settings file in its runner image. [How Claude Code combines managed sources](/docs/en/managed-settings) says when that file applies.
* **`/config`**: in your browser at claude.ai/code, opens **Settings > Code**. To change a setting for a cloud session, set an [environment variable](/docs/en/cloud-environments) on the environment. In a session that reads your repository's `.claude/settings.json`, you can instead commit the key to that file.

[What carries over from your setup](/docs/en/cloud-environments) lists the rest: `CLAUDE.md`, skills, MCP servers, plugins, and credentials.

## What's next

* [All settings](/docs/en/settings-reference): every key, with where you set it and an example
* [Example settings files](/docs/en/settings-example): a personal file, a team file, and an organization's managed file
* [Configure permissions](/docs/en/permissions): allow, ask, and deny rules, and what Claude Code runs without asking
* [Environment variables](/docs/en/env-vars): the variables Claude Code reads and the `env` block
* [Debug your configuration](/docs/en/debug-your-config): when a setting doesn't apply
* [Claude directory reference](/docs/en/claude-directory): every file Claude Code reads, including subagents, MCP servers, plugins, and `CLAUDE.md`


Source: https://code.claude.com/docs/en/settings-reference

# All settings

> Reference for Claude Code settings.json keys: where each one goes, its type and default, and a paste-ready example, with an index of keys.

Back to index (section: All settings)

This reference page lists each key Claude Code reads from a settings file, plus the short group of keys (section: Global config settings) it keeps in `~/.claude.json` instead. To pick a file, or check precedence, start with [Settings files and precedence](/docs/en/settings).

## Settings index

Every key below links to its entry. Scope lists the [files](/docs/en/settings) it can go in: `User` is `~/.claude/settings.json`, `Project` is `.claude/settings.json`, `Local` is `.claude/settings.local.json`, and `Managed` is [what your organization deploys](/docs/en/managed-settings). `Any file` means all four, and `Global config` means `~/.claude.json` (section: Global config settings).

| Key | Description | Topic | Scope |
| :- | :- | :- | :- |
| `advisorModel` | The advisor is deprecated and turns off starting in January 2027. Pick which model answers when Claude asks the [advisor tool](/docs/en/advisor) | Model and responses | Any file |
| `agent` | Start sessions as a named [subagent](/docs/en/sub-agents) with its prompt, tools, and model | Agents, sessions, and worktrees | Any file |
| `agentPushNotifEnabled` | Let Claude send a [push notification to your phone](/docs/en/remote-control) when it decides to | Remote, desktop, and notifications | Any file |
| `allowAllClaudeAiMcps` | Load the [claude.ai connectors](/docs/en/mcp) Claude Code fetches itself alongside a deployed [`managed-mcp.json`](/docs/en/managed-mcp) | MCP | Managed |
| `allowClaudeInChromeWithManagedMcp` | Let the built-in [Claude in Chrome](/docs/en/chrome) server run alongside a deployed [`managed-mcp.json`](/docs/en/managed-mcp) | MCP | Managed |
| `allowedAdminConsoleOrgUUIDs` | List the Enterprise Admin Console organizations whose settings a machine accepts | Authentication and providers | Managed |
| `allowedChannelPlugins` | Replace the default allowlist of [channel plugins](/docs/en/channels) that can push messages | Plugins and skills | Managed |
| `allowedHttpHookUrls` | Limit which URLs [HTTP hooks](/docs/en/hooks) can target | Hooks and automation | Any file |
| `allowedMcpServers` | Allowlist which [MCP servers](/docs/en/mcp) users can add | MCP | Any file |
| `allowedProviders` | Limit which [API providers](/docs/en/third-party-integrations) a machine may use | Authentication and providers | Managed |
| `allowManagedHooksOnly` | Run only the [hooks](/docs/en/hooks) your organization deploys | Hooks and automation | Managed |
| `allowManagedMcpServersOnly` | Make the managed [MCP](/docs/en/mcp) allowlist the only one that applies | MCP | Managed |
| `allowManagedPermissionRulesOnly` | Limit which [permission rules](/docs/en/permissions) from developers' settings apply | Permission settings | Managed |
| `allowMobileSimulatorToolsOutsideSandbox` | Let Claude use the [desktop](/docs/en/desktop) iOS Simulator pane where managed settings require the sandbox | Tools | Managed |
| `allowNestedModelAccessUnderForceLogin` | Allow [`--nested-model-access`](/docs/en/self-hosted-environments-reference) on a self-hosted runner host that restricts login | Authentication and providers | Managed |
| `alwaysThinkingEnabled` | Turn [extended thinking](/docs/en/model-config) off for every session | Model and responses | Any file |
| `apiKeyHelper` | Generate the [API credential](/docs/en/authentication) with your own command | Authentication and providers | Any file |
| `askUserQuestionTimeout` | Let an unanswered question [auto-continue](/docs/en/tools-reference) after idle time | Interface and terminal | User or managed |
| `appendPlugins` | Run your organization's [mods](/docs/en/plugins/mods/admin) after every mod a user installs | Plugins and skills | User or managed |
| `attribution` | Customize the attribution Claude Code adds to commits and pull requests | Git and attribution | Any file |
| `attribution.commit` | Change or hide the trailer Claude Code adds to commits | Git and attribution | Any file |
| `attribution.pr` | Change or hide the attribution line in pull request descriptions | Git and attribution | Any file |
| `attribution.sessionUrl` | Omit the claude.ai session link from [cloud](/docs/en/claude-code-on-the-web) and [Remote Control](/docs/en/remote-control) commits | Git and attribution | Any file |
| `attributionProject` | Name the claude.ai Project your usage is reported under | Privacy and telemetry | Any file |
| `attributionProjectPolicy` | Set your organization's default Project for usage reports | Privacy and telemetry | Managed |
| `autoCompactEnabled` | Turn [automatic compaction](/docs/en/context-window) off or on | Memory and context | Any file |
| `autoCompactWindow` | Set how full the context gets before Claude Code [compacts](/docs/en/context-window) | Memory and context | Any file |
| `autoConnectIde` | Connect to a running [VS Code](/docs/en/vs-code) or [JetBrains](/docs/en/jetbrains) IDE automatically from an external terminal | Global config settings | Global config |
| `autoContinueAtUsageLimit` | Wait in the open session and [continue the task automatically](/docs/en/interactive-mode) after a claude.ai usage limit resets | Interface and terminal | User or managed |
| `autoInstallIdeExtension` | Let `/ide` install the [IDE extension](/docs/en/vs-code) from an external terminal | Global config settings | Global config |
| `autoMemoryDirectory` | Store [auto memory](/docs/en/memory) in a directory you choose | Memory and context | Any file |
| `autoMemoryEnabled` | Turn [auto memory](/docs/en/memory) off or on | Memory and context | Any file |
| `autoMode` | Add your own allow and deny rules to the [auto mode](/docs/en/permission-modes) classifier | Permission settings | User or managed |
| `autoMode.classifyAllShell` | Send every shell command through the [auto mode classifier](/docs/en/permission-modes), even ones a narrow allow rule matches | Permission settings | User or managed |
| `autoScrollEnabled` | [Follow new output](/docs/en/fullscreen) to the bottom in fullscreen rendering | Interface and terminal | Any file |
| `autoUpdatesChannel` | Follow the stable [release channel](/docs/en/setup) instead of latest | Updates and versioning | Any file |
| `availableModels` | [Restrict which models](/docs/en/model-config) users can pick | Model and responses | Any file |
| `availableModelsMatch` | Make each `availableModels` model ID entry [permit only the version it names](/docs/en/model-config) | Model and responses | Managed |
| `awaySummaryEnabled` | Turn off the [session recap](/docs/en/interactive-mode) shown when you come back to the terminal | Remote, desktop, and notifications | Any file |
| `awsAuthRefresh` | Refresh expired [Bedrock credentials](/docs/en/amazon-bedrock) in `.aws` with your own command | Authentication and providers | Any file |
| `awsCredentialExport` | Supply [Bedrock credentials](/docs/en/amazon-bedrock) as JSON from your own command | Authentication and providers | Any file |
| `axScreenReader` | Render [screen-reader friendly output](/docs/en/accessibility) | Interface and terminal | User or managed |
| `bashEditDiffEnabled` | Record the [files that changed while a Bash command ran](/docs/en/hooks) in every permission mode | Interface and terminal | User or managed |
| `bashOutputMaxChars` | Set how much of a successful command's [output](/docs/en/tools-reference) Claude receives inline | Memory and context | Any file |
| `blockedMarketplaces` | Block [plugin marketplace](/docs/en/plugins/overview) sources for your organization | Plugins and skills | Managed |
| `browserExternalPageTools` | Keep Claude's tools off external pages in the [desktop](/docs/en/desktop) Browser pane | Tools | Managed |
| `channelsEnabled` | Allow [channels](/docs/en/channels) for your organization | Plugins and skills | Managed |
| `claudeInChromeDefaultEnabled` | Turn on [Chrome integration](/docs/en/chrome) when a session starts, in the interactive CLI and the VS Code extension | Global config settings | Global config |
| `claudeMd` | Inject organization-wide [CLAUDE.md](/docs/en/memory) instructions from managed settings | Memory and context | Managed |
| `claudeMdExcludes` | Skip specific [CLAUDE.md](/docs/en/memory) files when memory loads | Memory and context | Any file |
| `cleanupPeriodDays` | Choose how many days Claude Code keeps [transcripts](/docs/en/data-usage) before deleting them | Privacy and telemetry | Any file |
| `companyAnnouncements` | Show your organization's announcements at startup | Interface and terminal | Any file |
| `copyFullResponse` | Make [`/copy`](/docs/en/commands) copy the full response without showing the picker | Global config settings | Global config |
| `copyOnSelect` | Turn off automatic copying of text you select with the mouse in [fullscreen rendering](/docs/en/fullscreen) and agent view | Global config settings | Global config |
| `crossSessionInbound` | Choose whether Claude Code delivers [messages from your other sessions](/docs/en/cross-session-messaging), shows a notice without delivering them, or refuses them | Agents, sessions, and worktrees | Any file |
| `customHeadersHelper` | Generate rotating HTTP headers for a [gateway](/docs/en/llm-gateway) with your own command | Authentication and providers | User or managed |
| `defaultShell` | Choose whether Bash or PowerShell runs the shell commands you type with the [`!` prefix](/docs/en/interactive-mode) | Interface and terminal | Any file |
| `defaultToAgentsView` | Open [agent view](/docs/en/agent-view) instead of a new conversation when you run `claude` with no arguments | Global config settings | Global config |
| `deniedMcpServers` | Block specific [MCP servers](/docs/en/mcp) by URL, command, or name | MCP | Any file |
| `deniedModels` | [Block specific models](/docs/en/model-config), even ones `availableModels` permits | Model and responses | Managed |
| `desktopMcpServersListScope` | Choose where the managed [MCP](/docs/en/mcp) lists apply to servers added in the [desktop app](/docs/en/desktop) | MCP | Managed |
| `desktopSessionCleanupPeriodDays` | Set an age limit in days for transcripts from Claude Desktop's Code tab | Privacy and telemetry | User or managed |
| `dialogExpiry` | Set how long Claude Code waits for [Remote Control](/docs/en/remote-control) or an SDK host to answer a forwarded dialog before it cancels the dialog | Interface and terminal | User or managed |
| `diffTool` | Choose whether Claude's proposed file changes open in the [VS Code](/docs/en/vs-code) or [JetBrains](/docs/en/jetbrains) diff viewer or stay in the terminal | Global config settings | Global config |
| `disableAgentView` | Turn off background agents and [agent view](/docs/en/agent-view) | Agents, sessions, and worktrees | Any file |
| `disableAllHooks` | Turn off [hooks](/docs/en/hooks), a custom [status line](/docs/en/statusline), and a custom [`@` file suggestion](/docs/en/interactive-mode) command at once | Hooks and automation | Any file |
| `disableArtifact` | Deprecated; use `enableArtifact` to turn the [Artifact tool](/docs/en/artifacts) off | Remote, desktop, and notifications | Any file |
| `disableAutoMode` | Remove [auto mode](/docs/en/permission-modes) from the permission mode cycle | Permission settings | Any file |
| `disableBrowserExternalNavigation` | Limit the [desktop](/docs/en/desktop) Browser pane to localhost for people and Claude | Tools | Managed |
| `disableBundledSkills` | Turn off the [skills](/docs/en/skills) and [workflows](/docs/en/workflows) included with Claude Code | Plugins and skills | Any file |
| `disableClaudeAiConnectors` | Turn off [claude.ai connectors](/docs/en/mcp) so Claude Code doesn't fetch them | MCP | Any file |
| `disableCommandPluginSources` | Block [plugins](/docs/en/plugins/overview) that install by running a marketplace-declared command | Plugins and skills | Managed |
| `disableDeepLinkRegistration` | Stop Claude Code from registering the [`claude-cli://` handler](/docs/en/deep-links) | Remote, desktop, and notifications | Any file |
| `disableDesktopLocalSessions` | Turn off [Desktop Code sessions](/docs/en/desktop) that run on the device, leaving SSH to other hosts and cloud | Remote, desktop, and notifications | Managed |
| `disableDirectMcpSkills` | Turn [skills from MCP servers](/docs/en/mcp) other than connectors on or off for your organization | MCP | Managed |
| `disabledMcpjsonServers` | Reject specific servers from a project's [`.mcp.json`](/docs/en/mcp) | MCP | Any file |
| `disableMobileSimulatorTools` | Block Claude's tools in the [desktop](/docs/en/desktop) iOS Simulator pane | Tools | Managed |
| `disableRemoteControl` | Turn off [Remote Control](/docs/en/remote-control) | Remote, desktop, and notifications | Any file |
| `disableRemotePreviewScripts` | Turn off scripts in HTML files that developers open in the [desktop](/docs/en/desktop) app's SSH and WSL sessions | Remote, desktop, and notifications | Managed |
| `disableSideloadFlags` | Reject the CLI flags that sideload [plugins](/docs/en/plugins/overview), [subagents](/docs/en/sub-agents), and [MCP servers](/docs/en/mcp) | Enterprise and managed settings | Managed |
| `disableSkillShellExecution` | Stop [skills](/docs/en/skills) and custom commands from running inline shell | Plugins and skills | Any file |
| `disableWindowsBashCommandSplit` | On Windows, stop Claude Code from splitting a long [Bash command](/docs/en/tools-reference) into multiple arguments | Enterprise and managed settings | Managed |
| `disableWorkflows` | Turn [dynamic workflows](/docs/en/workflows) off for everyone; use `enableWorkflows` for yourself | Hooks and automation | Any file |
| `editorMode` | Use [vim key bindings](/docs/en/interactive-mode) in the input prompt | Interface and terminal | Any file |
| `effortLevel` | Set a default [effort level](/docs/en/model-config) for models without a saved level of their own | Model and responses | Any file |
| `emojiCompletionEnabled` | Turn off [`:shortcode:` emoji suggestions and replacement](/docs/en/interactive-mode) in the prompt input | Interface and terminal | Any file |
| `enableAllProjectMcpServers` | Approve every server in project [`.mcp.json`](/docs/en/mcp) files without a prompt | MCP | Any file |
| `enableArtifact` | Turn the [Artifact tool](/docs/en/artifacts) off with a `false` in any file; no file can turn it back on | Remote, desktop, and notifications | Any file |
| `enabledMcpjsonServers` | Approve specific servers from a project's [`.mcp.json`](/docs/en/mcp) | MCP | Any file |
| `enabledPlugins` | Turn individual [plugins](/docs/en/plugins/overview) on or off per scope | Plugins and skills | Any file |
| `enableWorkflows` | Turn [dynamic workflows](/docs/en/workflows) on or off against your plan's default | Hooks and automation | Any file |
| `enforceAnthropicSignIn` | Require a claude.ai login on Anthropic's API, or an Enterprise Admin Console sign-in | Authentication and providers | Managed |
| `enforceAvailableModels` | Keep the [`/model` Default choice](/docs/en/model-config) inside your `availableModels` allowlist | Model and responses | Any file |
| `env` | Set [environment variables](/docs/en/env-vars) for every session and its subprocesses | Memory and context | Any file |
| `externalEditorContext` | Show Claude's last response as comments when you press [Ctrl+G](/docs/en/interactive-mode) to edit | Global config settings | Global config |
| `extraKnownMarketplaces` | Register [marketplaces](/docs/en/plugins/overview) for a repository or an organization | Plugins and skills | Any file |
| `fallbackModel` | Name [backup models](/docs/en/model-config) for when the primary is overloaded | Model and responses | Any file |
| `fastMode` | Turn [fast mode](/docs/en/fast-mode) on for sessions where it's available | Model and responses | Any file |
| `fastModePerSessionOptIn` | Require developers to turn [fast mode](/docs/en/fast-mode) on each session | Model and responses | Any file |
| `feedbackDrafts` | Removed on December 7, 2026, together with [Claude-drafted feedback](/docs/en/tools-reference) | Privacy and telemetry | User or managed |
| `feedbackSurveyRate` | Change how often the [session quality survey](/docs/en/data-usage) appears | Privacy and telemetry | Any file |
| `fileCheckpointingEnabled` | Turn off or on the file snapshots that [`/rewind`](/docs/en/checkpointing) restores | Memory and context | Any file |
| `fileSuggestion` | Supply [`@` file autocomplete](/docs/en/interactive-mode) from your own command | Interface and terminal | Any file |
| `footerLinksRegexes` | Make issue or review IDs in output into clickable links below the input box | Interface and terminal | User or managed |
| `forceLoginGatewayUrl` | Set the [gateway URL](/docs/en/claude-apps-gateway) the login screen connects to | Authentication and providers | User or managed |
| `forceLoginMethod` | [Restrict login](/docs/en/authentication) to claude.ai, Claude Console, or a [cloud gateway](/docs/en/claude-apps-gateway) | Authentication and providers | Any file |
| `forceLoginOrgUUID` | [Pin claude.ai logins to your organization](/docs/en/authentication); only managed settings enforce it | Authentication and providers | Any file |
| `forceRemoteSettingsRefresh` | Block startup until [server-managed settings](/docs/en/server-managed-settings) are freshly fetched | Enterprise and managed settings | Managed |
| `gatewayInternalNetworks` | Let `/login` reach a [cloud gateway](/docs/en/claude-apps-gateway) on public IPv4 space your organization uses internally | Authentication and providers | Managed |
| `gcpAuthRefresh` | Refresh [Google Cloud credentials](/docs/en/google-vertex-ai) with your own command | Authentication and providers | Any file |
| `hooks` | Run your own commands as [hooks](/docs/en/hooks) at points in Claude Code's lifecycle | Hooks and automation | Any file |
| `httpHookAllowedEnvVars` | Limit which env vars [HTTP hooks](/docs/en/hooks) can put in headers | Hooks and automation | Any file |
| `idleCompaction` | Stop Claude Code from compacting a long conversation that you've stepped away from | Memory and context | Any file |
| `includeCoAuthoredBy` | Deprecated; use `attribution` to hide or change commit and PR attribution | Git and attribution | Any file |
| `includeGitInstructions` | Remove the built-in commit and PR instructions from Claude's context | Git and attribution | Any file |
| `inferenceIdpOidc` | Have developers sign in to your [LLM gateway](/docs/en/llm-gateway) with their company accounts | Authentication and providers | Managed |
| `inputNeededNotifEnabled` | Get a [push notification](/docs/en/remote-control) when Claude is waiting on you | Remote, desktop, and notifications | Any file |
| `isolatePeerMachines` | Ask you before Claude [messages one of your sessions on another machine](/docs/en/cross-session-messaging) | Agents, sessions, and worktrees | Any file |
| `keybindingFlavor` | Deprecated and has no effect; the word-editing shortcuts always [follow readline conventions](/docs/en/interactive-mode) | Interface and terminal | Any file |
| `language` | Have Claude respond in a language other than English | Model and responses | Any file |
| `leftArrowOpensAgents` | Turn off the `←` shortcut that [backgrounds the session and opens agent view](/docs/en/agent-view) | Global config settings | Global config |
| `managedMcpServers` | Provide remote [MCP servers](/docs/en/managed-mcp) to every user alongside the ones they add | MCP | Managed |
| `managedSourcesBehavior` | Compose every [managed source](/docs/en/managed-settings) you deploy instead of using the highest-priority one alone | Enterprise and managed settings | Managed |
| `maxEffortLevel` | Cap the [effort level](/docs/en/model-config) for every model or per model, on every provider | Model and responses | Any file |
| `maxProseWidth` | Cap how wide the prose in Claude's responses runs in a wide terminal | Interface and terminal | Any file |
| `minimumVersion` | Keep [auto-updates](/docs/en/setup) from installing anything below a version | Updates and versioning | Any file |
| `model` | Change the [model](/docs/en/model-config) Claude Code starts with | Model and responses | Any file |
| `modelOverrides` | [Map model IDs](/docs/en/model-config) to your provider's IDs, such as Bedrock ARNs | Model and responses | Any file |
| `modelPicker` | Choose which models the [`/model` picker](/docs/en/model-config) lists, in your own order and with your own labels | Model and responses | User or managed |
| `modelPricing` | Report spend at your organization's contracted rates instead of list price | Model and responses | Managed |
| `modelSettings` | Keep a saved [effort level](/docs/en/model-config) or [auto-compact window](/docs/en/model-config) per model, or cap one model's effort | Model and responses | Any file |
| `otelHeadersHelper` | Generate rotating [OpenTelemetry](/docs/en/monitoring-usage) headers with your own command | Authentication and providers | Any file |
| `outputStyle` | Change Claude's role, tone, and output format with an [output style](/docs/en/output-styles) | Model and responses | Any file |
| `parentSettingsBehavior` | Apply or drop restrictions an [SDK or IDE host](/docs/en/managed-settings) passes when you deploy [managed settings](/docs/en/managed-settings) | Enterprise and managed settings | Managed |
| `permissionExplainerEnabled` | Removed in v2.1.257, together with the `Ctrl+E` command explanation on shell permission prompts | Global config settings | Global config |
| `permissions` | Set allow, ask, and deny rules and the default [permission mode](/docs/en/permission-modes) | Permission settings | Any file |
| `permissions.additionalDirectories` | Give Claude file access to [directories outside the current one](/docs/en/permissions) | Permission settings | Any file |
| `permissions.allow` | Approve listed [tool uses](/docs/en/permissions) without a prompt | Permission settings | Any file |
| `permissions.ask` | Prompt before listed [tool uses](/docs/en/permissions) | Permission settings | Any file |
| `permissions.blockReadsOutsideWorkingDirectories` | Make the file tools refuse reads outside the [working directories](/docs/en/permissions) in every permission mode | Permission settings | Any file |
| `permissions.blockWritesOutsideWorkingDirectories` | Make the `Write`, `Edit`, and `NotebookEdit` tools refuse paths outside the [working directories](/docs/en/permissions) in every permission mode, apart from some of Claude Code's own files (section: What the write block refuses and what stays writable) | Permission settings | Any file |
| `permissions.defaultMode` | Set the default [permission mode](/docs/en/permission-modes) for new sessions | Permission settings | Any file |
| `permissions.deny` | Block listed [tool uses](/docs/en/permissions), including reads of files that hold secrets | Permission settings | Any file |
| `permissions.denyInsteadOfPrompting` | Deny tool calls that would wait on a [permission prompt](/docs/en/permissions), so a session nobody is watching keeps working | Permission settings | User or managed |
| `permissions.disableBypassPermissionsMode` | Prevent anyone from entering [bypassPermissions mode](/docs/en/permission-modes) | Permission settings | Any file |
| `plansDirectory` | Choose where [plan mode](/docs/en/permission-modes) writes plan files | Memory and context | Any file |
| `pluginConfigs` | Store the answers you gave a [plugin](/docs/en/plugins/overview)'s configuration dialog | Plugins and skills | User or managed |
| `pluginSuggestionMarketplaces` | Choose which [marketplaces](/docs/en/plugins/org) can surface plugin install suggestions in `/plugin` | Plugins and skills | Managed |
| `pluginTrustMessage` | Add your own text to the [plugin](/docs/en/plugins/overview) trust warning | Plugins and skills | Managed |
| `policyHelper` | Run an executable that computes [managed settings](/docs/en/managed-settings) at startup | Enterprise and managed settings | Managed |
| `policyHelper.path` | Name the [helper executable](/docs/en/managed-settings) Claude Code runs | Enterprise and managed settings | Managed |
| `policyHelper.refreshIntervalMs` | Re-run the [helper](/docs/en/managed-settings) in the background on an interval | Enterprise and managed settings | Managed |
| `policyHelper.timeoutMs` | Set how long Claude Code waits for the [helper](/docs/en/managed-settings) | Enterprise and managed settings | Managed |
| `precomputeCompactionEnabled` | Stop Claude Code from writing the [compaction](/docs/en/context-window) summary in the background before your context fills up | Memory and context | Any file |
| `preferredNotifChannel` | Choose a [terminal bell or desktop notification](/docs/en/terminal-config) for task completion | Remote, desktop, and notifications | Any file |
| `prefersReducedMotion` | [Reduce or turn off](/docs/en/accessibility) spinner, shimmer, and flash animations | Interface and terminal | Any file |
| `prependPlugins` | Run your organization's [mods](/docs/en/plugins/mods/admin) before every mod a user installs | Plugins and skills | User or managed |
| `processWrapper` | Run Claude Code's background processes through a [corporate launcher](/docs/en/corporate-launcher) on macOS and Linux | Agents, sessions, and worktrees | User or managed |
| `promptCacheTtl` | Choose the [prompt cache lifetime](/docs/en/prompt-caching) for the main conversation | Model and responses | Any file |
| `promptSuggestionEnabled` | Hide the grayed-out [prompt suggestions](/docs/en/interactive-mode) in the input box | Interface and terminal | Any file |
| `prStatusFooterEnabled` | Turn off the prompt footer's [PR review status](/docs/en/interactive-mode) badge and the pull request check behind it | Global config settings | Global config |
| `prUrlTemplate` | Point PR links at an internal code-review tool instead of github.com | Git and attribution | Any file |
| `remote.defaultEnvironmentId` | Pick the default [cloud environment](/docs/en/cloud-environments) for `claude --cloud`; a self-hosted `ccpool_` ID is read only from user and managed settings and `--settings` | Remote, desktop, and notifications | Any file |
| `remoteControlAtStartup` | Connect [Remote Control](/docs/en/remote-control) automatically when a session starts | Remote, desktop, and notifications | Any file |
| `requiredMaximumVersion` | [Refuse to start](/docs/en/setup) on a version newer than your organization allows | Updates and versioning | Managed |
| `requiredMinimumVersion` | [Refuse to start](/docs/en/setup) on a version older than your organization requires | Updates and versioning | Managed |
| `respectGitignore` | Keep gitignored files out of the [`@` file picker](/docs/en/interactive-mode) | Interface and terminal | Any file |
| `respondToBashCommands` | Stop Claude from responding after a [`!` shell command](/docs/en/interactive-mode) runs | Interface and terminal | Any file |
| `sandbox` | [Isolate Bash commands](/docs/en/sandboxing) from your filesystem and network on macOS, Linux, and WSL2 | Sandbox settings | Any file |
| `sandbox.allowAppleEvents` | Let [sandboxed](/docs/en/sandboxing) commands send Apple Events on macOS | Sandbox settings | User or managed |
| `sandbox.allowNestedUserNamespaces` | Let [sandboxed](/docs/en/sandbox-troubleshooting) commands create user namespaces on Linux and WSL2 | Sandbox settings | User or managed |
| `sandbox.allowNewRepositories` | Let [sandboxed](/docs/en/sandboxing) commands clone or create Git repositories in your working directory on macOS | Sandbox settings | User or managed |
| `sandbox.allowUnsandboxedCommands` | Let Claude retry a blocked command outside the [sandbox](/docs/en/sandbox-setup), or forbid it | Sandbox settings | Any file |
| `sandbox.autoAllowBashIfSandboxed` | Run [sandboxed](/docs/en/sandbox-setup) commands without a permission prompt | Sandbox settings | Any file |
| `sandbox.bwrapPath` | Point the [sandbox](/docs/en/sandboxing) at a bubblewrap binary outside `PATH` | Sandbox settings | Managed |
| `sandbox.credentials` | Deny or mask credential files and variables for [sandboxed](/docs/en/sandbox-setup) commands | Sandbox settings | Any file |
| `sandbox.credentials.allowPlaintextInject` | Let masked credentials reach plain HTTP services on trusted test networks | Sandbox settings | User or managed |
| `sandbox.credentials.awsPairs` | Link custom-named AWS key variables into one credential for re-signing | Sandbox settings | User or managed |
| `sandbox.credentials.envVars` | Deny or mask an environment variable for [sandboxed](/docs/en/sandboxing) commands | Sandbox settings | Any file |
| `sandbox.credentials.files` | Block or mask reads of a credential file inside the [sandbox](/docs/en/sandboxing) | Sandbox settings | Any file |
| `sandbox.credentials.preset` | Choose whether the [sandbox](/docs/en/sandbox-reference) hides common credential locations such as `~/.ssh` and `~/.aws` | Sandbox settings | User or managed |
| `sandbox.credentials.sigv4` | Choose whether streaming, presigned, or SigV4A AWS requests fail or pass through | Sandbox settings | User or managed |
| `sandbox.enabled` | Turn on [Bash sandboxing](/docs/en/sandbox-setup) on macOS, Linux, and WSL2 | Sandbox settings | Any file |
| `sandbox.enableWeakerNestedSandbox` | Run the Linux [sandbox](/docs/en/sandboxing) inside an unprivileged container | Sandbox settings | Any file |
| `sandbox.enableWeakerNetworkIsolation` | Let `gh`, `gcloud`, and `terraform` verify TLS behind a MITM proxy inside the [sandbox](/docs/en/sandbox-troubleshooting) on macOS | Sandbox settings | Any file |
| `sandbox.excludedCommands` | Name commands Claude Code can run outside the [sandbox](/docs/en/sandboxing) | Sandbox settings | Any file |
| `sandbox.failIfUnavailable` | Refuse to start when the [sandbox](/docs/en/sandboxing) can't, instead of running unsandboxed, except in an Anthropic-hosted environment | Sandbox settings | Any file |
| `sandbox.filesystem` | Control which paths [sandboxed](/docs/en/sandbox-reference) commands can read and write | Sandbox settings | Any file |
| `sandbox.filesystem.allowManagedReadPathsOnly` | Honor `allowRead` entries only from [managed settings](/docs/en/sandbox-admin-config) | Sandbox settings | Managed |
| `sandbox.filesystem.allowRead` | Re-open reading inside a region that `denyRead` blocks or that's hidden by default | Sandbox settings | Any file |
| `sandbox.filesystem.allowWrite` | Add paths [sandboxed](/docs/en/sandboxing) commands can write to | Sandbox settings | Any file |
| `sandbox.filesystem.ask` | List paths to approve before [sandboxed](/docs/en/sandboxing) commands use them | Sandbox settings | Any file |
| `sandbox.filesystem.denyRead` | Block [sandboxed](/docs/en/sandboxing) commands from reading specific paths | Sandbox settings | Any file |
| `sandbox.filesystem.denyWrite` | Block [sandboxed](/docs/en/sandboxing) commands from writing to specific paths | Sandbox settings | Any file |
| `sandbox.filesystem.disabled` | Turn off filesystem isolation while keeping network isolation | Sandbox settings | User or managed |
| `sandbox.ignoreViolations` | Silence violation reports for paths a command is expected to probe | Sandbox settings | Any file |
| `sandbox.network` | Control which hosts, ports, and sockets [sandboxed](/docs/en/sandbox-setup) commands reach | Sandbox settings | Any file |
| `sandbox.network.allowAllUnixSockets` | Let [sandboxed](/docs/en/sandboxing) commands connect to every Unix socket | Sandbox settings | Any file |
| `sandbox.network.allowedDomains` | Pre-allow domains so [sandboxed](/docs/en/sandboxing) commands don't prompt for them | Sandbox settings | Any file |
| `sandbox.network.allowLocalBinding` | Let [sandboxed](/docs/en/sandboxing) commands listen on network ports and connect to localhost on macOS | Sandbox settings | Any file |
| `sandbox.network.allowMachLookup` | Let macOS [sandboxed](/docs/en/sandboxing) tools like the iOS Simulator or Playwright reach their XPC services | Sandbox settings | Any file |
| `sandbox.network.allowManagedDomainsOnly` | Lock the network allowlist to [managed settings](/docs/en/sandbox-admin-config) | Sandbox settings | Managed |
| `sandbox.network.allowUnixSockets` | List Unix socket paths [sandboxed](/docs/en/sandboxing) commands can use on macOS | Sandbox settings | Any file |
| `sandbox.network.deniedDomains` | Block domains for [sandboxed](/docs/en/sandboxing) commands, even inside an allowed wildcard | Sandbox settings | Any file |
| `sandbox.network.httpProxyPort` | Route [sandbox](/docs/en/sandboxing) HTTP traffic through your own proxy | Sandbox settings | Any file |
| `sandbox.network.socksProxyPort` | Route [sandbox](/docs/en/sandboxing) SOCKS traffic through your own proxy | Sandbox settings | Any file |
| `sandbox.network.strictAllowlist` | Deny hosts outside the [allowlist](/docs/en/sandbox-setup) instead of prompting | Sandbox settings | User or managed |
| `sandbox.network.tlsTerminate` | Have the [sandbox](/docs/en/sandbox-setup) proxy terminate TLS so it can read HTTPS requests | Sandbox settings | User or managed |
| `sandbox.ripgrep` | Use your own ripgrep binary inside the [sandbox](/docs/en/sandboxing) | Sandbox settings | User or managed |
| `sandbox.socatPath` | Point the [sandbox](/docs/en/sandboxing) proxy at a `socat` binary outside `PATH` | Sandbox settings | Managed |
| `showClearContextOnPlanAccept` | Show a "clear context" option on the [plan accept screen](/docs/en/permission-modes) | Interface and terminal | Any file |
| `showNotificationPreviews` | Choose whether [desktop notifications](/docs/en/terminal-config) preview the conversation | Global config settings | Global config |
| `showThinkingSummaries` | See summaries of Claude's [thinking](/docs/en/model-config) instead of a collapsed stub | Model and responses | Any file |
| `showTurnDuration` | Hide the "Cooked for" duration after each response | Interface and terminal | Any file |
| `skillListingBudgetFraction` | Reserve more or less context for the [skill listing](/docs/en/skills) | Memory and context | Any file |
| `skillListingMaxDescChars` | Cap each skill's description length in the [skill listing](/docs/en/skills) | Memory and context | Any file |
| `skillOverrides` | [Hide or collapse a skill](/docs/en/skills) without editing its SKILL.md | Plugins and skills | Any file |
| `skipAutoPermissionPrompt` | Does nothing in v2.1.353 and later | Permission settings | User or managed |
| `skipDangerousModePermissionPrompt` | Skip the confirmation dialog before [bypassPermissions mode](/docs/en/permission-modes) | Permission settings | User, local, or managed |
| `skipWebFetchPreflight` | Skip the [WebFetch hostname check](/docs/en/tools-reference) when Anthropic is unreachable | Privacy and telemetry | Any file |
| `spellcheck` | Underline misspelled words in the prompt input with a [spell checker](/docs/en/interactive-mode) you install | Interface and terminal | User or managed |
| `spinnerTipsEnabled` | Hide tips in the spinner while Claude works | Interface and terminal | Any file |
| `spinnerTipsOverride` | Add your own tips to the spinner rotation, or replace the built-in tips | Interface and terminal | Any file |
| `spinnerVerbs` | Add or replace the verbs shown while a turn runs | Interface and terminal | Any file |
| `sshConfigs` | Add [SSH connections](/docs/en/desktop-ssh-admin) to the Desktop environment selector | Remote, desktop, and notifications | User or managed |
| `sshHostAllowlist` | Limit which hosts [Desktop SSH sessions](/docs/en/desktop-ssh-admin) can reach | Remote, desktop, and notifications | Managed |
| `sshHostCommands` | Add [SSH connections whose host comes from a command](/docs/en/desktop-ssh-admin) to the Desktop environment selector | Remote, desktop, and notifications | User or managed |
| `statusLine` | Run your own command to render a [status line](/docs/en/statusline) below the prompt | Interface and terminal | Any file |
| `strictKnownMarketplaces` | Allowlist the [marketplace](/docs/en/plugins/overview) sources users can add and install from | Plugins and skills | Managed |
| `strictPluginOnlyCustomization` | Block [skills](/docs/en/skills), [agents](/docs/en/sub-agents), [hooks](/docs/en/hooks), and [MCP servers](/docs/en/mcp) from user and project sources | Plugins and skills | Managed |
| `strictPluginOnlyCustomization.agents` | Block [agents](/docs/en/sub-agents) from user and project sources | Plugins and skills | Managed |
| `strictPluginOnlyCustomization.hooks` | Block [hooks](/docs/en/hooks) from user and project sources | Plugins and skills | Managed |
| `strictPluginOnlyCustomization.mcp` | Block [MCP servers](/docs/en/mcp) from user and project sources | Plugins and skills | Managed |
| `strictPluginOnlyCustomization.skills` | Block [skills](/docs/en/skills) from user and project sources | Plugins and skills | Managed |
| `subagentPromptCacheTtl` | Choose the [prompt cache lifetime](/docs/en/prompt-caching) for subagents and other requests outside the main conversation | Model and responses | Any file |
| `switchModelsOnFlag` | Switch models automatically or pause when a [safety classifier](/docs/en/model-config) flags a request | Model and responses | Any file |
| `syncClaudeAiPlugins` | In terminal sessions, stop loading the [plugins enabled on your claude.ai account](/docs/en/plugins/loading) and stop downloading new ones | Plugins and skills | User, local, or managed |
| `syncClaudeAiSkills` | In terminal sessions, stop downloading the [skills enabled on your claude.ai account](/docs/en/skills) | Plugins and skills | User, local, or managed |
| `syntaxHighlightingDisabled` | Turn off syntax highlighting in diffs and code blocks | Interface and terminal | Any file |
| `taskOutputMaxChars` | Removed in v2.1.277, together with the `TaskOutput` tool it sized | Memory and context | Any file |
| `teammateDefaultModel` | Removed in v2.1.234; see [Specify teammates and models](/docs/en/agent-teams) for how Claude Code picks a teammate's model | Global config settings | Global config |
| `teammateMode` | Choose how [agent team teammates display](/docs/en/agent-teams) | Agents, sessions, and worktrees | Any file |
| `terminalProgressBarEnabled` | Hide the terminal progress bar in terminals that support it | Interface and terminal | Any file |
| `terminalTitleFromRename` | Stop [`/rename`](/docs/en/sessions) and `--name` from changing the terminal tab title | Interface and terminal | Any file |
| `theme` | Pick the interface [color theme](/docs/en/terminal-config), built-in or custom | Interface and terminal | Any file |
| `timeFormat` | Show the times in the interface on a 12-hour or 24-hour clock, in UTC, or with a strftime pattern | Interface and terminal | Any file |
| `timeZone` | Show the times in the interface in a time zone other than your system's | Interface and terminal | Any file |
| `tui` | Choose the [fullscreen](/docs/en/fullscreen) or classic terminal renderer | Interface and terminal | Any file |
| `ultracode` | Have Claude plan a [workflow](/docs/en/workflows) for each substantive task without being asked | Model and responses | Any file |
| `useAutoModeDuringPlan` | Let the [auto mode](/docs/en/permission-modes) classifier review shell commands in [plan mode](/docs/en/permission-modes); set `false` to get prompts instead | Permission settings | User, local, or managed |
| `verbose` | Show [full tool output](/docs/en/cli-reference) instead of truncated summaries; `viewMode` takes precedence when both are set | Interface and terminal | Any file |
| `viewMode` | Start every session in [default, verbose, or focus view](/docs/en/cli-reference) | Interface and terminal | Any file |
| `vimInsertModeRemaps` | Map a two-key [INSERT-mode sequence](/docs/en/interactive-mode) such as `jj` to Escape | Interface and terminal | User or managed |
| `voice` | Turn on [voice dictation](/docs/en/voice-dictation) and pick hold or tap mode | Interface and terminal | Any file |
| `voiceEnabled` | Turn on [voice dictation](/docs/en/voice-dictation) with the older single-key form | Interface and terminal | Any file |
| `wheelScrollAccelerationEnabled` | Turn off [mouse-wheel acceleration](/docs/en/fullscreen) in fullscreen rendering | Interface and terminal | Any file |
| `workflowKeywordTriggerEnabled` | Let the word `ultracode` in a prompt start a [workflow](/docs/en/workflows); set `false` to type it without starting one | Hooks and automation | Any file |
| `workflowSizeGuideline` | Set the agent count Claude aims for in [dynamic workflows](/docs/en/workflows) | Hooks and automation | Any file |
| `worktree` | Configure how Claude Code creates git [worktrees](/docs/en/worktrees) | Agents, sessions, and worktrees | Any file |
| `worktree.baseRef` | Branch new [worktrees](/docs/en/worktrees) from the remote default branch or your local HEAD | Agents, sessions, and worktrees | Any file |
| `worktree.bgIsolation` | Let background sessions edit the working copy without a [worktree](/docs/en/worktrees) | Agents, sessions, and worktrees | Any file |
| `worktree.location` | Choose where [Desktop SSH sessions](/docs/en/desktop-ssh) create their worktrees on a remote machine | Agents, sessions, and worktrees | User |
| `worktree.sparsePaths` | Check out only the directories you need in each [worktree](/docs/en/worktrees) | Agents, sessions, and worktrees | Any file |
| `worktree.symlinkDirectories` | Symlink large directories into each [worktree](/docs/en/worktrees) instead of duplicating them | Agents, sessions, and worktrees | Any file |
| `wslInheritsWindowsSettings` | Have WSL read [managed settings](/docs/en/managed-settings) from the Windows policy chain | Enterprise and managed settings | Managed |

## Model and responses

Choose which models Claude Code uses and how it responds. For how these settings interact with the `/model` command and environment variables, see [Model configuration](/docs/en/model-config).

### `advisorModel`

The advisor is deprecated and turns off starting in January 2027. Pick which model answers when Claude calls the server-side [advisor tool](/docs/en/advisor). Unset it to turn the advisor off. The advisor must be at least as capable as your main model. See [Choose an advisor model](/docs/en/advisor) for the accepted pairings and what happens when you pick one that isn't accepted.

You don't usually edit this key by hand. Run `/advisor` to open a picker that shows the current choice, the models that can advise, and **No advisor**. Claude Code saves your pick to this key in `~/.claude/settings.json`. If you pick from a [Remote Control](/docs/en/remote-control) client or in a session attached to a remote worker, the pick applies to that session only and doesn't change this key.

If your account requires the [usage-credits consent](/docs/en/advisor), accept it first by running `/model fable`. Until you do, picking Fable in `/advisor` saves nothing and Claude Code tells you to run `/model fable` first.

* **Scope**: `Any file`
* **Type**: string, one of the aliases `"fable"`, `"opus"`, or `"sonnet"`, which resolve to Claude Code's current default version of that model family, or a full model ID such as `"claude-opus-5-5"`
* **Default**: unset, so the advisor is off
* **Per-session overrides**: `--advisor` takes precedence over this key for one session. [`CLAUDE_CODE_DISABLE_ADVISOR_TOOL`](/docs/en/env-vars) turns the advisor off, and this key can't turn it back on

```json settings.json theme={null}
{
  "advisorModel": "opus"
}
```

The key has no effect on providers where the advisor [isn't available](/docs/en/advisor), such as Amazon Bedrock. On Claude Platform on AWS or [Claude Models on Google Cloud (Anthropic managed)](/docs/en/claude-models-on-google-cloud-anthropic-managed), the key requires Claude Code v2.1.300 or later. `"fable"` requires [Fable access](/docs/en/advisor).

### `alwaysThinkingEnabled`

Turn [extended thinking](/docs/en/model-config) off for every session by setting this to `false`. Thinking is on by default, so `true` changes nothing. Most people set this through `/config` rather than by editing the file.

On models that always think, such as Opus 5.5, Sonnet 5.5, Haiku 5.5, and the Fable models, `false` has no effect. On [third-party providers](/docs/en/third-party-integrations) Claude Code omits the `thinking` parameter instead of turning thinking off, so adaptive-reasoning models may still think. With thinking turned off on the Anthropic API, Claude Code sends effort `high` instead of a higher level to models it knows [don't accept that combination](/docs/en/errors), such as Opus 5.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: no effect; thinking is already on
  * `false`: Claude Code turns extended thinking off for every session
* **Default**: unset, so thinking is on for models that support it
* **Per-session overrides**: [`MAX_THINKING_TOKENS`](/docs/en/env-vars) takes precedence over this key for one session: `0` turns thinking off, under the same model and provider limits as `false`, and a positive value turns thinking on even when this key is `false`. On adaptive-reasoning models the number itself is ignored

```json settings.json theme={null}
{
  "alwaysThinkingEnabled": false
}
```

### `availableModels`

Restrict which models people can select for the main session, [subagents](/docs/en/sub-agents), [skills](/docs/en/skills), and the [advisor](/docs/en/advisor). A managed list constrains `/model`, `--model`, and the `model` key in a developer's own files. With the default prefix matching, the Default option can still resolve to a model outside the list. To restrict the Default option too, see `enforceAvailableModels`.

* **Scope**: `Any file`. Deploy it in managed settings to enforce it for an organization.
* **Type**: array of model aliases or IDs
* **Default**: unset, so every model is available

This example lets people select only Sonnet and Haiku models:

```json settings.json theme={null}
{
  "availableModels": ["sonnet", "haiku"]
}
```

A model ID entry such as `"claude-opus-5"` also permits later versions that extend it, such as Opus 5.5. To block one of those versions, use `deniedModels`. To make each model ID entry permit only the version it names, use `availableModelsMatch`. See [Restrict model selection](/docs/en/model-config). For third-party provider IDs, see [Pin models for third-party deployments](/docs/en/model-config).

### `availableModelsMatch`

Choose how `availableModels` entries match model IDs. By default a model ID entry also permits later versions that extend it, so `"claude-opus-5"` permits Opus 5.5. With `"exact"`, each model ID entry permits only the version it names, so a newer version of that model stays blocked until you list it. Requires Claude Code v2.1.283 or later.

* **Scope**: `Managed`. Claude Code ignores the key in user, project, and local settings and in `--settings`, with a warning
* **Type**: string, one of:
  * `"prefix"`: a model ID entry permits its version and any model ID that extends it with another segment
  * `"exact"`: a model ID entry permits only the version it names, so `"claude-opus-5"` permits Opus 5 but not `claude-opus-5-5`. An entry such as `"claude-opus-4-5"` also permits its dated Anthropic model ID `claude-opus-4-5-20251101`. A family alias such as `"opus"` still permits the whole family unless [another entry names a model in that family](/docs/en/model-config). Claude Code ignores `best`, `opusplan`, and `default` entries
* **Default**: `"prefix"`

This example permits Opus 5 and Sonnet 5 and no later release of either:

```json managed-settings.json theme={null}
{
  "availableModels": ["claude-opus-5", "claude-sonnet-5"],
  "availableModelsMatch": "exact"
}
```

With `"exact"`, the Default option is also limited to the listed models whenever the list names at least one model or family. See [Block specific models or versions](/docs/en/model-config).

### `deniedModels`

Block specific models, with or without an `availableModels` allowlist and even when that list permits them. Claude Code hides a blocked model from the `/model` picker, and the model can't be selected anywhere `availableModels` is enforced. A session on the Default option doesn't run a blocked model either, as [Block specific models or versions](/docs/en/model-config) describes. Requires Claude Code v2.1.283 or later.

* **Scope**: `Managed`. Claude Code ignores the key in user, project, and local settings and in `--settings`, with a warning
* **Type**: array of model aliases or IDs
  * A family alias such as `"opus"` blocks every model in that family
  * A model ID such as `"claude-opus-5-5"` blocks that version in every spelling, including dated and provider-specific IDs
  * A model ID with no minor version, such as `"claude-opus-5"`, also blocks later minor versions such as Opus 5.5. Write `"claude-opus-5-0"` to block Opus 5 alone
  * `best`, `opusplan`, and `default` entries are ignored
* **Default**: unset, so no model is blocked

This example permits Opus and Sonnet models and blocks Opus 5.5:

```json managed-settings.json theme={null}
{
  "availableModels": ["opus", "sonnet"],
  "deniedModels": ["claude-opus-5-5"]
}
```

See [Block specific models or versions](/docs/en/model-config).

### `effortLevel`

Set a default [effort level](/docs/en/model-config) for models you haven't saved a level for. Lower levels are faster and cheaper on straightforward tasks, and higher levels reason more deeply on complex problems.

When you run `/effort low`, `medium`, `high`, or `xhigh` in an interactive session on your machine, Claude Code saves the level for the active model under `modelSettings` rather than writing this key. Before v2.1.251, `/effort` wrote this key.

Within the same settings file, Claude Code uses a model's saved level rather than this key. `modelSettings` states the cross-file precedence.

In a session attached to a remote worker, in a `-p` run, and in the Agent SDK, `/effort` applies to that session only. [Adjust effort level](/docs/en/model-config) lists the interactive picks that also apply to that session only. The message that `/effort` prints says which happened.

* **Scope**: `Any file`
* **Type**: string, one of:
  * `"low"`: the least reasoning, for short, scoped, latency-sensitive tasks that aren't intelligence-sensitive
  * `"medium"`: reduces token usage for cost-sensitive work that can trade off some intelligence
  * `"high"`: balances token usage and intelligence
  * `"xhigh"`: deeper reasoning at higher token spend
* **Default**: unset
* **Per-session overrides**: `--effort` takes precedence over this key for one session, and [`CLAUDE_CODE_EFFORT_LEVEL`](/docs/en/env-vars) takes precedence over both

```json settings.json theme={null}
{
  "effortLevel": "xhigh"
}
```

To set a default effort level for every model, add the `effortLevel` key to project, local, or managed settings, or to the settings you pass with the `--settings` flag. In your user settings file, `~/.claude/settings.json`, Claude Code ignores this key for Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.2, and newer models.

### `enforceAvailableModels`

The `/model` picker has a **Default** option, and [`default` model setting](/docs/en/model-config) describes the model it resolves to. An `availableModels` allowlist limits the models you can name, but with the default prefix matching (section: availableModelsMatch), **Default** can still resolve to a model outside the list. To restrict **Default** too, set this key to `true`.

When your organization deploys any managed settings, Claude Code reads this key from the managed source alone and ignores it in your other files.

For how this key applies to the startup model checks, see [Amazon Bedrock](/docs/en/amazon-bedrock) and [Google Cloud's Agent Platform](/docs/en/google-vertex-ai).

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: a non-empty `availableModels` list [applies to **Default** too](/docs/en/model-config)
  * `false`: this key doesn't change how **Default** resolves
* **Default**: `false`

This example restricts named selections to Sonnet and Haiku models and makes **Default** resolve to the first of them that is available:

```json settings.json theme={null}
{
  "availableModels": ["sonnet", "haiku"],
  "enforceAvailableModels": true
}
```

This key has no effect when `availableModels` is unset or empty. See [Enforce the allowlist for the Default model](/docs/en/model-config). For [Claude apps gateway](/docs/en/claude-apps-gateway) sessions, see [Start sessions on a model the policy allows](/docs/en/claude-apps-gateway-config) instead. Requires Claude Code v2.1.175 or later.

### `fallbackModel`

Name backup models for Claude Code to try, in order, when your primary model is overloaded or unavailable. Claude Code switches to the next available backup model for the rest of the turn.

A switch means one turn with a cold [prompt cache](/docs/en/prompt-caching) on the fallback model; your next message tries the primary model first again.

* **Scope**: `Any file`
* **Type**: array of model aliases or IDs; `"default"` expands to the default model
* **Default**: unset
* **Per-session overrides**: `--fallback-model` takes precedence over this key for one session

This example tries Sonnet 5 first, then Haiku 5.5, when your primary model fails:

```json settings.json theme={null}
{
  "fallbackModel": ["claude-sonnet-5", "claude-haiku-5-5"]
}
```

Unlike most array settings, this key doesn't merge across settings files: the highest-precedence file that defines it supplies the whole chain. If your project file sets `["claude-sonnet-5"]` and your user file sets `["claude-haiku-4-5"]`, the chain is `["claude-sonnet-5"]` only. Claude Code keeps at most three distinct allowed models from the list and ignores the rest. See [Fallback model chains](/docs/en/model-config).

### `fastMode`

Turn [fast mode](/docs/en/fast-mode) on for sessions where it's available, for interactive work such as rapid iteration or live debugging where you want speed at a higher cost per token. You don't usually edit this key yourself. Running `/fast` writes `fastMode: true` to `~/.claude/settings.json`, and running it again to turn fast mode off removes the key.

On the Anthropic API, Fable 5.2, Opus 5.5, and Opus 5 support fast mode. Running `/fast` there from an unsupported model other than Opus 4.8 switches you to Opus. See [Switch models while fast mode is on](/docs/en/fast-mode). On [Google Cloud's Agent Platform](/docs/en/fast-mode) and [Claude Models on Google Cloud (Anthropic managed)](/docs/en/fast-mode), `/fast` doesn't write this key, and Claude Code ignores a saved `true`.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: Claude Code turns fast mode on for sessions where it's available. For a saved `true` on Fable 5.2, you must also [run `/fast` while using Fable 5.2](/docs/en/fast-mode)
  * `false`: fast mode stays off
* **Default**: unset, so fast mode is off
* **Per-session overrides**: [`CLAUDE_CODE_DISABLE_FAST_MODE`](/docs/en/env-vars) turns fast mode off for one session, and this key can't turn it back on

```json settings.json theme={null}
{
  "fastMode": true
}
```

### `fastModePerSessionOptIn`

Normally, running `/fast` saves `fastMode` to a person's user settings, so new sessions on a supported model start with fast mode on. On Fable 5.2, that happens only if they [turned it on while using Fable 5.2](/docs/en/fast-mode). To make each person run `/fast` in each session they want it, set this key to `true`. Claude Code leaves `fastMode` in their file, so turning this key off restores the old behavior.

Owners on Team or Enterprise plans can deploy it organization-wide through [server-managed settings](/docs/en/server-managed-settings). When managed settings set the key, `/fast on` is refused outside interactive terminal sessions and reports that your organization has disabled fast mode. That covers [non-interactive mode](/docs/en/headless), the [VS Code extension](/docs/en/vs-code), and [cloud sessions](/docs/en/claude-code-on-the-web).

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: a saved `fastMode: true` no longer turns fast mode on at session start, so each person runs `/fast` in each session they want it; a `fastMode: true` passed with `--settings` still counts for that session unless managed settings set this key
  * `false`: a saved `fastMode: true` works as `fastMode` describes
* **Default**: `false`

```json settings.json theme={null}
{
  "fastModePerSessionOptIn": true
}
```

See [Require per-session opt-in](/docs/en/fast-mode).

### `language`

Have Claude respond in a language other than English by default. There is no fixed list for responses: Claude Code passes the value verbatim to Claude as an instruction to always respond in that language, so any language name Claude can read works. Claude Code doesn't check the value, so a misspelled name reaches Claude as written rather than producing an error. The same value sets the language for [voice dictation](/docs/en/voice-dictation), which does have a fixed list of [supported dictation languages](/docs/en/voice-dictation), and for auto-generated session titles.

* **Scope**: `Any file`
* **Type**: string, any language name, such as `"japanese"`, `"spanish"`, or `"french"`; Claude Code doesn't validate it
* **Default**: unset; session titles then match the language of your conversation

```json settings.json theme={null}
{
  "language": "japanese"
}
```

### `maxEffortLevel`

Cap the [effort level](/docs/en/model-config) a session can use, leaving lower levels available. Requires Claude Code v2.1.267 or later.

Claude Code applies the cap on the client, so some requests can run above it. Apart from those, a request for a higher level runs at the cap on every provider, including Amazon Bedrock, Google Cloud's Agent Platform, and Microsoft Foundry. That covers a level from `/effort`, the `/model` picker, `--effort`, [`CLAUDE_CODE_EFFORT_LEVEL`](/docs/en/env-vars), a skill's or subagent's `effort` frontmatter, or the model's own default.

* **Scope**: `Any file`. Deploy it in managed settings to enforce it for an organization. When several scopes set a cap, the lowest applies
* **Type**: string, one of `"low"`, `"medium"`, `"high"`, `"xhigh"`, or `"max"`. A `"max"` value sets no cap
* **Default**: unset, so no cap applies
* **Per-model caps**: add `maxEffortLevel` to a model's `modelSettings` entry. That entry replaces this key for the model only within the settings source that sets both, such as your user settings or one [managed source](/docs/en/managed-settings). Set `"max"` there to exempt the model from that source's cap; Claude Code still applies caps from other sources

This example caps every model at `medium` and exempts Sonnet 4.6:

```json settings.json theme={null}
{
  "maxEffortLevel": "medium",
  "modelSettings": {
    "claude-sonnet-4-6": {
      "maxEffortLevel": "max"
    }
  }
}
```

When your organization also sets an [effort limit](/docs/en/model-config) for a model, the lower of the two caps applies.

### `model`

Set the model every new session uses, so you don't have to pick one with `/model` each time. Setting it here doesn't stop you from switching mid-session. If your admin set an [organization default model](/docs/en/model-config) to override user selection, you get that model even when you set this key in user, project, or local settings.

* **Scope**: `Any file`
* **Type**: string, a model alias or full model ID
* **Default**: unset, so Claude Code uses your account's default model
* **Per-session overrides**: `--model` takes precedence over [`ANTHROPIC_MODEL`](/docs/en/env-vars), and both take precedence over this key for one session, including over a managed `model`; an `availableModels` list still applies to the pick

```json settings.json theme={null}
{
  "model": "claude-sonnet-5"
}
```

A value here outranks [`ANTHROPIC_DEFAULT_MODEL`](/docs/en/model-config), which Claude Code uses only when nothing else selects a model.

### `modelOverrides`

Map Anthropic model IDs to provider-specific model IDs, such as Amazon Bedrock inference profile ARNs. Each model picker entry then uses its mapped value when calling the provider API. Administrators use this on [Amazon Bedrock, Google Cloud's Agent Platform, and Microsoft Foundry](/docs/en/model-config) to route each model version to a specific inference profile, version name, or deployment for governance, cost allocation, or regional routing.

* **Scope**: `Any file`
* **Type**: object mapping model ID to provider model ID
* **Default**: unset

This example routes every call for Opus 4.6 to the named Bedrock inference profile:

```json settings.json theme={null}
{
  "modelOverrides": {
    "claude-opus-4-6": "arn:aws:bedrock:us-east-1:123456789012:inference-profile/example"
  }
}
```

See [Override model IDs per version](/docs/en/model-config).

### `modelPicker`

List the models the `/model` picker offers, in the order you write them and under labels you choose, so the picker lists the models your organization runs, after the built-in lineup or instead of it. Each row's `model` is taken verbatim, so it accepts anything `--model` accepts: an alias such as `opus`, an Anthropic model ID, or a provider-format ID for Amazon Bedrock, Google Cloud's Agent Platform, Microsoft Foundry, or an LLM gateway. Requires Claude Code v2.1.242 or later.

* **Scope**: `User or managed`. Claude Code reads the key from managed settings, `--settings`, and user settings, and ignores it in project and local settings so a repository you clone can't relabel the picker. The highest of those three that sets the key supplies the whole lineup, and Claude Code never combines lineups from two sources.
* **Type**: object with an `options` array of rows and an optional `replaceBuiltInOptions` Boolean
* **Default**: unset, so the picker shows the built-in lineup

This example adds two Bedrock deployments after the built-in lineup, under names your team recognizes:

```json managed-settings.json theme={null}
{
  "modelPicker": {
    "options": [
      { "model": "us.anthropic.claude-opus-4-8", "label": "Opus (production)" },
      {
        "model": "us.anthropic.claude-sonnet-4-6",
        "label": "Sonnet (production)",
        "description": "Day-to-day work"
      }
    ]
  }
}
```

#### Fields for `modelPicker`

The key takes two fields, one for the rows themselves and one for whether they replace the built-in lineup or add to it.

| Field | Type | What it does |
| :- | :- | :- |
| `options` | array of rows, each with a required `model` and optional `label`, `description`, and `behavesAs` | The rows the picker shows, in this order, except that a grayed-out row moves to the bottom. Without a `label`, Claude Code titles the row with the built-in name for a model it knows, or the model ID otherwise, and without a `description` it writes a generic second line |
| `replaceBuiltInOptions` | Boolean, default `false` | Set it to `true` to show only these rows, **Default**, and a row for the model the session is already using. Leave it unset to add these rows after the built-in lineup |

An entry in `options` can also carry an optional `behavesAs` string beside its `model`, which requires v2.1.257 or later. Set it to the ID of a model your Claude Code version already knows, such as `claude-opus-4-8`, on an entry whose `model` is newer than your version. Claude Code then applies that known model's capabilities and effort defaults to the entry instead of treating its model as unknown. The entry's label and the model ID Claude Code sends in requests don't change.

With `replaceBuiltInOptions` on, Claude Code hides every other row: the built-in lineup, the rows it adds for `availableModels` entries, the models [gateway discovery](/docs/en/llm-gateway-protocol) found, and [`ANTHROPIC_CUSTOM_MODEL_OPTION`](/docs/en/model-config). With it off, Claude Code skips a listed model that the built-in lineup already covers. A label changes what the picker shows, not which model Claude Code runs.

An `availableModels` allowlist still applies to these rows. Before you add a listed model to the allowlist, read [Merge behavior](/docs/en/model-config): a specific model ID narrows its family's wildcard entry. Claude Code also checks each row against the session before it shows the picker:

* **Dropped**: a row Claude Code can't serve, such as a retired model or a model your organization has no access to
* **Grayed out**: a row you can't select yet, shown with the reason
* **No row survives**: Claude Code keeps the built-in lineup, filtered by the allowlist as usual

Claude Code drops a row it can't parse and keeps the rest. See [Fix a broken settings file](/docs/en/settings).

### `modelPricing`

Report spend at the rates your organization pays instead of list price. Set it when your organization has contracted rates, so the dollar figures developers see match your bill. Claude Code applies the rates in `/usage`, the [status line](/docs/en/statusline), the Agent SDK's `total_cost_usd`, the [`--max-budget-usd`](/docs/en/cli-reference) limit, and the [OpenTelemetry](/docs/en/monitoring-usage) cost metric and events. You supply the rates: Claude Code doesn't read them from your contract or the Claude Console. Requires Claude Code v2.1.242 or later.

* **Scope**: `Managed`. Deploy the key through server-managed settings, an MDM policy, a `managed-settings.json` file, or a [policy helper](/docs/en/managed-settings). Claude Code ignores it in user, project, and local settings, in `--settings`, and on Windows in the user-writable [HKCU registry](/docs/en/managed-settings). With server-managed settings, each session reports costs at list price until that session's [settings fetch](/docs/en/server-managed-settings) has confirmed the setting. A host application that embeds Claude Code and sets [`CLAUDE_CODE_PROVIDER_MANAGED_BY_HOST`](/docs/en/env-vars) can supply a table of its own through the SDK [`managedSettings`](/docs/en/agent-sdk/typescript) option, which Claude Code uses only when no managed source sets the key and only in Claude Code v2.1.246 or later.
* **Type**: object with an optional `multiplier` and an optional `overrides` map
* **Default**: unset, so Claude Code reports list price unless a host application supplies a table

Set `multiplier` alone for a flat discount or markup, `overrides` alone for per-model rates, or both.

This example sets contracted rates for Sonnet 4.6 and then reduces every figure, the Sonnet row included, by 15%:

```json managed-settings.json theme={null}
{
  "modelPricing": {
    "multiplier": 0.85,
    "overrides": {
      "claude-sonnet-4-6": {
        "input": 2.4,
        "output": 12,
        "cacheRead": 0.24,
        "cacheWrite": 3
      }
    }
  }
}
```

Set `multiplier` above 1, up to 10, to mark every figure up. A markup requires Claude Code v2.1.271 or later. Earlier versions ignore a `multiplier` above 1 with a warning and keep the rest of the setting.

For the steps, including how to confirm the setting loaded, see [Report spend at your contracted rates](/docs/en/costs).

#### Fields for `modelPricing`

The `modelPricing` key takes two fields:

| Field | Type | What it does |
| :- | :- | :- |
| `multiplier` | number greater than 0 and at most 10 | Scales every cost Claude Code computes, whether or not an `overrides` row covers it. Below 1 is a discount, above 1 a markup |
| `overrides` | map of model ID to a rate object with `input`, `output`, `cacheRead`, `cacheWrite5m`, and `cacheWrite1h`, each 0 to 10000 | The USD-per-million-token rates for that model. See Which models a row applies to (section: Which models a modelPricing row applies to) |

Each `overrides` row needs all five rates, except that the legacy `cacheWrite` fills in whichever cache write rate isn't set. Versions before v2.1.334 require `cacheWrite`.

To set Haiku 5.5's [long-prompt rates](/docs/en/model-config), add a `longPrompt` object to its row, containing `abovePromptTokens: 100000`, `input`, `output`, `cacheRead`, `cacheWrite5m`, and `cacheWrite1h`. Requires v2.1.334 or later.

Claude Code uses a row's rates exactly as you wrote them, without adding the fast-mode surcharge or the [US-only-inference rate](https://platform.claude.com/docs/en/about-claude/pricing). If you also set `multiplier`, Claude Code applies it on top of the row's rates. Claude Code drops a row with a rate it can't parse, or a `multiplier` it can't parse, and keeps the rest; see [Fix a broken settings file](/docs/en/settings).

#### Which models a `modelPricing` row applies to

Claude Code decides which models a row applies to from the row's key:

* **A built-in model's ID**: a key Claude Code itself uses for a built-in model, whether that key is the model's own ID, such as `claude-sonnet-4-6`, or its Bedrock, Agent Platform, or Foundry ID. Claude Code applies the row to every dated snapshot ID and provider-specific ID of that model.
* **Any other key**: a key that isn't a built-in model's ID, such as a gateway model alias. Claude Code applies the row to that one ID only. When a model ID matches one of your keys exactly and also falls under a row keyed by a built-in model's ID, Claude Code uses the exact match.
* **A Bedrock application inference profile**: once Claude Code has resolved the profile to the model it routes to, through your `modelOverrides` map or the [`bedrock:GetInferenceProfile` lookup](/docs/en/amazon-bedrock), Claude Code applies that model's row to the profile.

### `modelSettings`

Save an [effort level](/docs/en/model-config) for each model you use. Requires Claude Code v2.1.251 or later.

In an interactive session on your machine, when you save `low`, `medium`, `high`, or `xhigh` as your default with `/effort` or the `/model` picker's effort slider, Claude Code writes that level here under the model you're using, so you rarely edit this key yourself. When you pick one of those levels in the [VS Code extension's model picker](/docs/en/vs-code), Claude Code saves it here the same way. The `effortLevel` entry lists the sessions where `/effort` applies to that session only.

Edit the key by hand to change or remove a level you saved.

A model's `effortLevel` here takes precedence over the top-level `effortLevel` in the same settings file. Across files, Claude Code resolves each model separately: the highest-precedence [settings file](/docs/en/settings) that sets either an `effortLevel` for that model or a top-level `effortLevel` that applies to that model (section: effortLevel) decides, so an `effortLevel` in managed settings outranks a level you saved in user settings. [Adjust effort level](/docs/en/model-config) lists what else can override a saved level, such as `--effort` at launch.

To cap one model's effort rather than set its level, add a `maxEffortLevel` field to that model's entry. The field requires Claude Code v2.1.267 or later.

* **Scope**: `Any file`
* **Type**: object mapping a model name to an object with any of these fields:
  * `effortLevel`: one of `"low"`, `"medium"`, `"high"`, or `"xhigh"`
  * `maxEffortLevel`: the highest effort level the model may run at
  * `autoCompactWindow`: a token count of `100000` or more, or `"auto"` for the window tuned for the model. [`/autocompact`](/docs/en/model-config) saves here. For that model, the value takes precedence over a top-level `autoCompactWindow` in the same settings file. Requires Claude Code v2.1.288 or later
* **Default**: unset

Claude Code writes each entry under the model's canonical name, such as `claude-opus-5-5`, and matches that model's alias, date-suffixed, `[1m]`, and recognized provider-specific IDs to the same entry.

This example keeps Opus 5.5 at `high` while other models use their own saved or default levels:

```json settings.json theme={null}
{
  "modelSettings": {
    "claude-opus-5-5": {
      "effortLevel": "high"
    }
  }
}
```

Run `/effort auto` to clear your saved level for the model you're using. Claude Code leaves the other entries and any top-level `effortLevel` in place.

### `outputStyle`

Select an [output style](/docs/en/output-styles) by name. An output style is a saved set of instructions that changes Claude's role, tone, and output format, such as the built-in Explanatory and Learning styles or one you wrote yourself.

If you change this key during a session, Claude uses the new style starting with your next message. For what that message costs in prompt caching, see [Changing output style](/docs/en/prompt-caching).

* **Scope**: `Any file`
* **Type**: string, the name of a [built-in](/docs/en/output-styles) or [custom](/docs/en/output-styles) output style
* **Default**: unset, so Claude Code uses the default style

This example selects the built-in Explanatory style, which adds educational insights between tasks:

```json settings.json theme={null}
{
  "outputStyle": "Explanatory"
}
```

### `promptCacheTtl`

Choose how long the [prompt cache](/docs/en/prompt-caching) holds the main conversation. This key applies to your interactive, `-p`, and Agent SDK turns, together with the helpers Claude Code runs inline with them. The one-hour lifetime keeps the cache warm across longer breaks, and the API [bills each cache write at a higher rate](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#pricing) than at the five-minute lifetime. Requires Claude Code v2.1.242 or later.

* **Scope**: `Any file`
* **Type**: string, one of:
  * `"5m"`: the cache holds for five minutes
  * `"1h"`: the cache holds for an hour
* **Default**: unset, so each main-conversation request gets [its default lifetime](/docs/en/prompt-caching)
* **Per-session overrides**: [`FORCE_PROMPT_CACHING_5M`](/docs/en/env-vars) takes precedence over everything else, then [`CLAUDE_CODE_PROMPT_CACHE_TTL`](/docs/en/env-vars), then this key, and last [`ENABLE_PROMPT_CACHING_1H`](/docs/en/env-vars)

This example keeps the main conversation on the one-hour lifetime and leaves subagents on five minutes:

```json settings.json theme={null}
{
  "promptCacheTtl": "1h",
  "subagentPromptCacheTtl": "5m"
}
```

For what each lifetime costs, see [Cache lifetime](/docs/en/prompt-caching).

### `showThinkingSummaries`

See summaries of Claude's [extended thinking](/docs/en/model-config) in interactive sessions. Set it if you want the full summaries when you expand thinking with `Ctrl+O`. When unset or `false`, the Anthropic API redacts thinking blocks and Claude Code shows a collapsed stub.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: you see full thinking summaries when you expand thinking with `Ctrl+O`
  * `false`: the Anthropic API redacts thinking blocks and Claude Code shows a collapsed stub
* **Default**: `false`

```json settings.json theme={null}
{
  "showThinkingSummaries": true
}
```

Redaction changes only what you see, not what the model generates. To reduce thinking spend, [lower the budget or disable thinking](/docs/en/model-config) instead.

### `subagentPromptCacheTtl`

Choose how long the [prompt cache](/docs/en/prompt-caching) holds the requests Claude Code makes outside the main conversation. This key applies to [subagents](/docs/en/sub-agents), [workflows](/docs/en/workflows), and Claude Code's own background and helper requests, such as compaction and session titles. The one-hour lifetime keeps the cache warm across longer breaks, and the API [bills each cache write at a higher rate](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#pricing) than at the five-minute lifetime. Requires Claude Code v2.1.242 or later.

* **Scope**: `Any file`
* **Type**: string, one of:
  * `"5m"`: the cache holds for five minutes
  * `"1h"`: the cache holds for an hour
* **Default**: unset, so each of these requests gets [its default lifetime](/docs/en/prompt-caching)
* **Per-session overrides**: [`FORCE_PROMPT_CACHING_5M`](/docs/en/env-vars) takes precedence over everything else, then [`CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL`](/docs/en/env-vars), then this key, then [`ENABLE_PROMPT_CACHING_1H`](/docs/en/env-vars), which asks for the one-hour lifetime on every request. For where a subagent's own frontmatter value ranks, see [Choose the TTL yourself](/docs/en/prompt-caching)

This example gives subagents and the other requests outside the main conversation the one-hour lifetime:

```json settings.json theme={null}
{
  "subagentPromptCacheTtl": "1h"
}
```

This key covers the requests `promptCacheTtl` doesn't, so set both to choose a lifetime for every request Claude Code makes. For how a subagent's cache differs from the main conversation's, see [Subagents and the cache](/docs/en/prompt-caching).

### `switchModelsOnFlag`

Choose what happens when a [safety classifier flags a request](/docs/en/model-config): switch to the fallback model and continue, or pause so you can choose between switching and editing the prompt.

* **Scope**: `Any file`. Appears in `/config` as **Switch models when a message is flagged**, with the options **Switch automatically** and **Ask each time**.
* **Type**: Boolean
  * `true`: Claude Code switches to the fallback model and continues
  * `false`: in an interactive session Claude Code pauses so you can choose between switching and editing the prompt; where no dialog can show, such as a `-p` run, the flagged request ends as an error
* **Default**: unset. Claude Code switches automatically, though it may [ask first](/docs/en/model-config) in an interactive session

```json settings.json theme={null}
{
  "switchModelsOnFlag": false
}
```

See [Ask before switching](/docs/en/model-config).

### `ultracode`

Start sessions with [ultracode](/docs/en/workflows) on. With it on, Claude plans a workflow for each substantive task instead of waiting for you to ask. Claude plans workflows only when [dynamic workflows](/docs/en/workflows) are enabled for you and your model supports `xhigh` effort. The key doesn't change the session's effort level: ultracode runs at whichever level the session uses. Claude Code reads this key but never writes it: `/effort ultracode` turns ultracode on for the current session only.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: sessions start with ultracode on when dynamic workflows are enabled for you and your model supports `xhigh`
  * `false`: sessions start with ultracode off
* **Default**: unset, so ultracode is off
* **Per-session overrides**: `/effort ultracode` turns ultracode on for one session without this key, and `/effort ultracode off` turns it off for one session when this key is `true`. The `--effort ultracode` flag also turns it on for one session, at `xhigh` effort

```json settings.json theme={null}
{
  "ultracode": true
}
```

The session's effort level comes from `effortLevel`, `modelSettings`, and the other [effort sources](/docs/en/model-config), and an [effort cap](/docs/en/model-config) such as `maxEffortLevel` lowers that level without turning ultracode off. This and the `/effort ultracode off` form require Claude Code v2.1.284 or later. Before v2.1.284, `ultracode: true` ran the session at `xhigh` effort, and an effort cap below `xhigh` kept ultracode off. An Agent SDK `apply_flag_settings` control request also accepts the key.

## Permission settings

Decide what Claude can do without asking, the default permission mode for new sessions, and what auto mode's classifier allows. For rule syntax and the permission model, see [Configure permissions](/docs/en/permissions).

### `allowManagedPermissionRulesOnly`

Limit which permission rules apply from user, project, local, and `--settings` files and from `--allowedTools`. The key covers allow, ask, and deny rules, so move the ones you rely on into managed settings.

When the sandbox is on, a developer's `Edit` and `WebFetch(domain:...)` allow rules in those files can still widen what shell commands can write to and connect to. For the settings you can lock, see [Limit which sandbox settings developers can change](/docs/en/sandbox-admin-config).

When [parent settings from an embedding host](/docs/en/managed-settings) apply, Claude Code treats them as part of the managed tier. It drops their `allow` rules and `additionalDirectories`, and keeps their `deny` and `ask` rules except `Read` and `Edit` rules whose pattern starts with `!`. A host can't carve paths out of the managed rules with a `!` rule, whether or not you set this key.

`--disallowedTools` rules and the current session's `deny` and `ask` rules still apply, including after Claude Code reloads settings mid-session. They only restrict, so they can't widen what the managed rules grant. Before v2.1.257, Claude Code dropped those command-line and session rules at the first settings reload.

For what a `!` pattern in a `--disallowedTools` or session rule can carve out, see [Read and Edit rules](/docs/en/permissions).

When you set this key, Claude Code v2.1.282 or later also ignores the [`allowed-tools`](/docs/en/skills) frontmatter in skills and `.claude/commands/` files from these sources:

* A repository's `.claude/` directory
* Your `~/.claude/skills/` and `~/.claude/commands/` directories, including [skills synced from claude.ai](/docs/en/skills)
* An `--add-dir` directory
* [Plugins declared with a `.claude-plugin` manifest](/docs/en/plugins/loading) inside `~/.claude/skills/` or the project's `.claude/skills/`
* Plugins installed from a marketplace or synced from claude.ai, apart from [exempt sources](/docs/en/plugins/org). Requires Claude Code v2.1.284 or later
* Plugins loaded for one session only, whose ids end in [`@inline`](/docs/en/plugins/loading), when all of these hold:
  * The session is a [Code session](/docs/en/desktop) or [Cowork session](/docs/en/managed-settings), other than a cloud session, for which the Claude Desktop app itself starts Claude Code
  * Your managed settings set the key, not only an embedding host's [parent settings](/docs/en/managed-settings)
  * The session runs Claude Code v2.1.305 or later

Skills from managed settings and bundled skills keep their `allowed-tools`. `@inline` plugins outside those Desktop sessions keep theirs too, except one named [`anthropic-skills`](/docs/en/skills). A skill's `disallowed-tools` still applies. For what a developer sees when Claude Code ignores the field, see [When only managed permission rules apply](/docs/en/skills).

* **Scope**: `Managed`
* **Type**: Boolean
  * `true`: Claude Code limits which permission rules from user, project, local, and `--settings` files apply
  * `false`: Claude Code applies permission rules from user, project, local, and `--settings` files in addition to the managed ones
* **Default**: unset, so Claude Code applies permission rules from user, project, and local settings and from `--settings`, in addition to the managed ones

```json managed-settings.json theme={null}
{
  "allowManagedPermissionRulesOnly": true
}
```

This key doesn't lock down the MCP server allowlist; for that, set `allowManagedMcpServersOnly`. See [Managed-only settings](/docs/en/managed-settings).

### `autoMode`

Add your own rules to what the [auto mode](/docs/en/permission-modes) classifier blocks and allows. Use it to tell the classifier which repos, buckets, and domains your organization trusts, so it stops blocking routine internal operations. The classifier has [built-in allow and deny rules](/docs/en/auto-mode-config). Include the literal string `"$defaults"` in every array you set, so your rules add to the built-in ones. If you leave it out, your rules [can replace them](/docs/en/auto-mode-config).

* **Scope**: `User or managed`
* **Type**: object with `environment`, `allow`, `soft_deny`, and `hard_deny` arrays of prose rules, plus the `classifyAllShell` Boolean
* **Default**: unset, so the classifier uses only its [built-in rules](/docs/en/auto-mode-config)

This example keeps the built-in `soft_deny` rules and adds one more that blocks `terraform apply`:

```json settings.json theme={null}
{
  "autoMode": {
    "soft_deny": ["$defaults", "Never run terraform apply"]
  }
}
```

When more than one of those files sets the same array, Claude Code concatenates the entries. For the rule format and how each array is applied, see [Configure auto mode](/docs/en/auto-mode-config).

### `autoMode.classifyAllShell`

Send every Bash and PowerShell command through the auto mode classifier while auto mode is active. By default, auto mode suspends only allow rules that could run arbitrary code: tool-wide and wildcard rules such as `Bash(*)`, and interpreter or shell-wrapper prefixes such as `Bash(python *)`. A command that any other allow rule matches, such as `Bash(npm test)`, skips the classifier unless it carries [per-command allowed domains](/docs/en/sandboxing). When it skips, a destructive argument the rule's prefix didn't anticipate can get through unseen. Setting this key suspends every shell allow rule for the session so the classifier sees every command. Requires Claude Code v2.1.193 or later.

* **Scope**: `User or managed`. Read wherever `autoMode` is read.
* **Type**: Boolean
  * `true`: while auto mode is active, Claude Code sends every Bash and PowerShell command through the classifier and suspends your shell allow rules; outside auto mode the rules still apply
  * `false`: auto mode suspends only allow rules that could run arbitrary code, such as `Bash(*)` and `Bash(python *)`; a command that any other allow rule matches skips the classifier unless it carries [per-command allowed domains](/docs/en/sandboxing), and every other shell command goes through it
* **Default**: `false`

```json settings.json theme={null}
{
  "autoMode": {
    "classifyAllShell": true
  }
}
```

This key works differently in a Code Mode session. See [Suspend shell allow rules](/docs/en/auto-mode-config).

### `disableAutoMode`

Remove [auto mode](/docs/en/permission-modes) from the `Shift+Tab` cycle. Any session that would otherwise [start in auto mode](/docs/en/permission-modes), whether from `--permission-mode auto`, a settings file, or the built-in default, starts in `default` instead. Administrators set it in managed settings to prevent developers in their organization from using auto mode.

* **Scope**: `Any file`. Most useful in [managed settings](/docs/en/managed-settings), where users can't override it. Also accepted under `permissions` as `permissions.disableAutoMode`.
* **Type**: the string `"disable"`
* **Default**: unset

```json settings.json theme={null}
{
  "disableAutoMode": "disable"
}
```

### `permissions`

Control which tools Claude can use without asking, which ones prompt, and which ones are blocked. Also set the default [permission mode](/docs/en/permission-modes) for new sessions. Every `permissions.*` key below nests under this object.

* **Scope**: `Any file`
* **Type**: object with keys such as `allow`, `ask`, `deny`, `additionalDirectories`, `blockReadsOutsideWorkingDirectories`, `blockWritesOutsideWorkingDirectories`, `defaultMode`, `denyInsteadOfPrompting`, `disableBypassPermissionsMode`, and `disableAutoMode`
* **Default**: unset

This example approves `npm run` commands without asking, prompts before `git push`, blocks reads of `.env`, and starts sessions in `acceptEdits`:

```json settings.json theme={null}
{
  "permissions": {
    "allow": ["Bash(npm run *)"],
    "ask": ["Bash(git push *)"],
    "deny": ["Read(./.env)"],
    "defaultMode": "acceptEdits"
  }
}
```

The three rule arrays share one syntax; see Permission rule syntax under `permissions.allow`. For how permission rules from different files combine, see [how permission rules merge across scopes](/docs/en/permissions); for how settings keys in general combine, see [Settings precedence](/docs/en/settings) on the settings guide.

### `useAutoModeDuringPlan`

Choose whether Claude Code uses the auto mode classifier to review shell commands in plan mode. Appears in `/config` as **Use auto mode during plan**.

* **Scope**: `User, local, or managed`.
  * A `false` in managed settings or `--settings` turns the classifier review off
  * A `false` in a user or local file can also turn it off, unless you exclude that file with an option such as [`--setting-sources`](/docs/en/cli-reference). Ignoring an excluded file requires Claude Code v2.1.314 or later
  * [Cloud sessions](/docs/en/settings) can ignore a `false` in a user or local file
* **Type**: Boolean
  * `true`: the same as unset; when auto mode is available, the classifier [can review shell commands during planning](/docs/en/permission-modes)
  * `false`: you get a permission prompt for every command outside the built-in read-only set
* **Default**: `true`

```json settings.json theme={null}
{
  "useAutoModeDuringPlan": false
}
```

### `permissions.allow`

List the tool uses Claude Code approves without asking you. In an MCP rule, `*` can appear only in the tool name after the `mcp__<server>__` prefix, such as `mcp__github__get_*`; it can't appear in the server name.

* **Scope**: `Any file`
* **Type**: array of permission rule strings
* **Default**: unset
* **Per-session overrides**: `--allowedTools` adds allow rules for one session, and a deny rule from any settings file still blocks a tool it names

This example lets Claude Code read your `.zshrc` without asking:

```json settings.json theme={null}
{
  "permissions": {
    "allow": ["Read(~/.zshrc)"]
  }
}
```

Claude Code applies `allow` rules from a project's `.claude/settings.json` only after you accept the [workspace trust dialog](/docs/en/permissions) for that folder.

#### Permission rule syntax

Permission rules follow the format `Tool` or `Tool(specifier)`. Claude Code evaluates `deny` rules first, then `ask`, then `allow`, and the first match decides regardless of how specific each rule is; see the [permission rule evaluation order](/docs/en/permissions).

Each row shows one rule shape and what it matches.

| Rule | What it matches |
| :- | :- |
| `Bash` | Every Bash command |
| `Bash(npm run *)` | Commands starting with `npm run` |
| `Read(./.env)` | Reads of the `.env` file |
| `WebFetch(domain:example.com)` | Fetch requests to example.com |

For the complete rule syntax, including wildcard behavior, tool-specific patterns for Read, Edit, WebFetch, MCP, and Agent rules, and the security limitations of Bash patterns, see [Permission rule syntax](/docs/en/permissions).

### `permissions.ask`

List the tool uses that prompt you for confirmation even in a permission mode that would otherwise approve them, such as `acceptEdits` or `bypassPermissions`. In `dontAsk` mode Claude Code denies a matching tool use instead of prompting.

A matching tool use can still run without your approval if a [`PermissionRequest` hook](/docs/en/hooks) or a [mod](/docs/en/plugins/mods/overview) allows it. With [sandbox auto-allow](/docs/en/permissions), sandboxed commands can skip a bare `Bash` ask rule.

* **Scope**: `Any file`
* **Type**: array of permission rule strings
* **Default**: unset

```json settings.json theme={null}
{
  "permissions": {
    "ask": ["Bash(git push *)"]
  }
}
```

### `permissions.deny`

List the tool uses Claude Code blocks. Use it for files that hold API keys, secrets, or environment values: Claude Code excludes matching files from file discovery and search results, denies reads of them, and blocks the [Edit and Write tools](/docs/en/permissions) on the matching paths.

Read and Edit deny rules apply to Claude's built-in file tools and to [some Bash commands](/docs/en/permissions), such as `cat .env`. Other commands can still reach matching files unless the sandbox blocks them. These include a script that opens files itself and a command that reads files without naming them, such as `grep -r pattern .`. For OS-level enforcement, [enable the sandbox](/docs/en/sandboxing).

* **Scope**: `Any file`
* **Type**: array of permission rule strings
* **Default**: unset
* **Per-session overrides**: `--disallowedTools` adds deny rules for one session alongside this key

This example denies reads of `.env` files, the `secrets` directory, and a credentials file, and blocks `curl` commands:

```json settings.json theme={null}
{
  "permissions": {
    "deny": [
      "Read(./.env)",
      "Read(./.env.*)",
      "Read(./secrets/**)",
      "Read(./config/credentials.json)",
      "Bash(curl *)"
    ]
  }
}
```

Tool names accept glob patterns, so `"*"` denies every tool and `"mcp__*"` denies every MCP tool. Claude Code ignores a deny rule for the [`EndConversation`](/docs/en/tools-reference) tool as long as any other tool is still available to Claude. A `Bash` deny rule matches the command as Claude writes it, so `Bash(curl *)` doesn't stop `/usr/bin/curl` or `sh -c 'curl …'`; see [what a Bash rule doesn't match](/docs/en/permissions). This key replaces the deprecated `ignorePatterns` configuration.

### `permissions.additionalDirectories`

Give Claude file access to directories outside the one you started in, as additional [working directories](/docs/en/permissions). Most `.claude/` configuration is [not discovered](/docs/en/permissions) from these directories.

* **Scope**: `Any file`, with [limits on the sandbox write access](/docs/en/sandbox-admin-config) that project and local entries give
* **Type**: array of directory paths
* **Default**: unset
* **Per-session overrides**: `--add-dir` and `/add-dir` add directories for one session alongside this key

```json settings.json theme={null}
{
  "permissions": {
    "additionalDirectories": ["../docs/"]
  }
}
```

Like `allow` rules, entries in a project's `.claude/settings.json` take effect only after you accept the [workspace trust dialog](/docs/en/permissions) for that folder.

### `permissions.blockReadsOutsideWorkingDirectories`

Make Claude's file tools refuse reads outside your [working directories](/docs/en/permissions) in every permission mode, including `bypassPermissions`. Claude Code denies `Read`, `Grep`, `Glob`, and `LSP` calls on those paths and tells Claude to ask you to add the directory with `/add-dir`. Files Claude Code itself needs stay readable, such as your skills, plugins, rules, agents, commands, and the `CLAUDE.md` memory file under `~/.claude/`. Requires Claude Code v2.1.257 or later.

Claude Code doesn't refuse shell commands the same way:

* [Actions no mode auto-approves](/docs/en/permission-modes) covers when a shell command that reads such a path prompts you
* Sandboxed commands under the block covers what a sandboxed command can read

A Bash command that the shell parser can't trace, such as one that changes directory more than once or runs a subshell, triggers a permission prompt even in `bypassPermissions` mode. That includes commands that name only paths inside your working directories. This permission prompt doesn't apply when the command runs in the [sandbox](/docs/en/sandboxing) and the sandbox enforces the block.

In auto mode or plan mode on a direct connection to the Anthropic API, the [auto mode classifier](/docs/en/permission-modes) can review [shell commands that would otherwise prompt you](/docs/en/permission-modes).

* **Scope**: `Any file`. A `true` in any file applies, so a repository can turn the block on for itself but can't lift yours.
* **Type**: Boolean
  * `true`: Claude's file tools refuse reads outside the working directories
  * `false`: the same as unset; the block still applies if another file sets `true`
* **Default**: unset, so reads outside the working directories follow your [permission mode](/docs/en/permission-modes)

```json settings.json theme={null}
{
  "permissions": {
    "blockReadsOutsideWorkingDirectories": true
  }
}
```

To lift the block, remove the key from every settings file that sets it, then restart each running session.

Directories you add with `--add-dir`, `/add-dir`, or `additionalDirectories` in your user or managed settings count as working directories for the block. Directories added only in repository settings don't count: those in `.claude/settings.json`, and those in `.claude/settings.local.json` unless git reports that file as untracked. In a directory that isn't a git repository, or when git tracks the file, Claude Code treats `.claude/settings.local.json` as repository settings, so put directories you want to keep readable in your user settings instead.

When `autoMemoryDirectory` comes from the project's `.claude/settings.json`, or from a `.claude/settings.local.json` [treated as repository-supplied](/docs/en/permissions), Claude Code loads no [auto memory](/docs/en/memory) from that directory and saves none to it.

#### Sandboxed commands under the block

When [sandboxing](/docs/en/sandboxing) is on, the block also covers sandboxed commands. Claude Code denies them read access to your home directory and to the other roots that hold user files: `/Users`, `/home`, `/root`, `/Volumes`, `/mnt`, `/media`, `/run/media`, and `/srv`. It then re-opens the working directories, [worktrees](/docs/en/worktrees) Claude Code creates in the session, the session temp directory, and the parts of `~/.claude` that commands need, such as skills and plugins. While the block is in force, `allowRead` and `allowWrite` entries from repository settings don't count.

When the session's working directory is a linked [git worktree](/docs/en/worktrees), including one Claude Code entered mid-session, the repository's common `.git` directory stays readable and writable to sandboxed commands, so git keeps working there.

In these cases the block doesn't reach sandboxed commands, while Claude's file tools keep enforcing it:

* Filesystem isolation is off through `sandbox.filesystem.disabled`
* `allowManagedReadPathsOnly` is set
* The path of the directory you started Claude Code in contains a glob character such as `*`, `?`, or `[`

Under the block, Claude Code re-opens your global git configuration files to sandboxed commands so `git` keeps your identity and settings:

* `~/.gitconfig`
* The `config`, `ignore`, and `attributes` files under `$XDG_CONFIG_HOME/git`, which defaults to `~/.config/git`
* Files your global git configuration names through `[include]`, `[includeIf]`, `core.excludesFile`, or `core.attributesFile`

Claude Code judges each file separately. When a file lies where a sandboxed command can write, directly or through a symlink, Claude Code doesn't re-open the files it names.

On Linux and WSL2, a configuration file that is a symlink can stay unreadable at its own path, and `git` then runs without it. `~/.git-credentials` and `$XDG_CONFIG_HOME/git/credentials` stay blocked.

If a re-opened file holds a secret, such as an `http.extraHeader` token, add its path to `sandbox.filesystem.denyRead`. A `denyRead` entry that covers a file always takes precedence over this re-open.

### `permissions.blockWritesOutsideWorkingDirectories`

Make the `Write`, `Edit`, and `NotebookEdit` tools refuse paths outside your [working directories](/docs/en/permissions) in every permission mode, including `bypassPermissions`, apart from some of Claude Code's own files (section: What the write block refuses and what stays writable). The key doesn't limit shell commands, MCP tools, or the programs hooks run. To limit where shell commands write, turn on [sandboxing](/docs/en/sandboxing). Requires Claude Code v2.1.314 or later.

Once the key is on, Claude Code also removes the `EnterWorktree` and `ExitWorktree` tools or refuses calls to them. To keep working in worktrees, follow [Claude has no `EnterWorktree` tool](/docs/en/worktrees).

* **Scope**: `Any file`. A `true` in any file the session loads applies, so a repository can turn the block on for itself but can't lift yours. In a [cloud session](/docs/en/claude-code-on-the-web), Claude Code might not apply the key, because the file tools run in a container that is itself the boundary.
* **Type**: Boolean
  * `true`: turns the block on
  * `false`: the same as unset; the block still applies if another file sets `true`
* **Default**: unset, so writes outside the working directories follow your [permission mode](/docs/en/permission-modes). The block is also on while Claude Code can't read the `permissions` object in your [managed settings](/docs/en/managed-settings).

```json settings.json theme={null}
{
  "permissions": {
    "blockWritesOutsideWorkingDirectories": true
  }
}
```

To test the block, ask Claude to use the Write tool to create a file outside your working directories, such as `~/block-test.txt` if your home directory isn't one of them. Claude Code refuses the call, and the refusal says the [setting blocks writes outside the working directories](/docs/en/errors).

To lift the block, remove the key from every settings file that sets it, then restart Claude Code.

#### What the write block refuses and what stays writable

Some of Claude Code's own files stay writable, such as plan files, the [scratchpad](/docs/en/claude-directory), a [background session](/docs/en/agent-view)'s `tmp` directory, and `.md` files in this project's [auto memory](/docs/en/memory).

Along with your own files outside the working directories, the block refuses writes to:

* **Claude Code settings files**: Claude Code [refuses these writes](/docs/en/errors) inside the working directories too, because a settings file can lift the block. Edit settings files yourself.
* **A directory that only repository settings add**: one that `additionalDirectories` lists only in `.claude/settings.json`, or in `.claude/settings.local.json` unless git reports that file as untracked
* **A subagent's worktree**: an [`isolation: worktree`](/docs/en/worktrees) subagent's file edits are refused when its worktree sits outside the working directories
* **Auto memory in a directory the repository chose**: a directory that `autoMemoryDirectory` names in repository settings

Settings files stay refused whatever you add. To let a write through in any of the other cases, add a working directory (section: Let one directory through the read or write block). `/add-dir` needs a directory that exists, so name the `.claude/worktrees` directory at the repository root for subagent worktrees.

#### Let one directory through the read or write block

To let Claude reach one directory outside the project while `blockReadsOutsideWorkingDirectories` or `blockWritesOutsideWorkingDirectories` is `true`, add it as a working directory. Run `/add-dir <directory>` in the session, pass `--add-dir <directory>` when you start Claude Code, or list it under `additionalDirectories` in your user or managed settings. No [allow rule](/docs/en/permissions) lets Claude's file tools through either block.

### `permissions.defaultMode`

Set the default [permission mode](/docs/en/permission-modes) for new sessions. When you leave it unset, the [built-in default](/docs/en/permission-modes) for your surface applies.

* **Scope**: `Any file`. `auto` and `bypassPermissions` don't take effect from project or local settings, so set them in `~/.claude/settings.json` instead. Before v2.1.257, `bypassPermissions` took effect from any file. For conversations the VS Code extension starts, Claude Code reads only user, managed, and `--settings` values.
* **Type**: string, one of:
  * `"default"`: Claude Code runs file reads inside your working directories and [some other actions](/docs/en/permission-modes) without asking
  * `"acceptEdits"`: Claude Code also runs file edits and common filesystem commands such as `mkdir` and `mv` without asking
  * `"plan"`: Claude Code reads and plans; see [plan mode](/docs/en/permission-modes) for what runs during planning
  * `"auto"`: Claude Code runs without routine prompts; before actions such as shell commands and network requests run, a background classifier checks that they align with your request
  * `"dontAsk"`: Claude Code auto-denies every call that would otherwise prompt, though a [mod](/docs/en/plugins/mods/overview) you installed can still approve [some of those calls](/docs/en/permissions). File reads inside your working directories, other actions that need no approval, and pre-approved tools still run, apart from reads from [network paths](/docs/en/permissions)
  * `"bypassPermissions"`: Claude Code runs everything without asking
  * `"manual"`: an alias for `"default"`
* **Default**: unset
* **Per-session overrides**: `--permission-mode`, and its equivalent `--dangerously-skip-permissions` for `bypassPermissions`, take precedence over this key for one session

```json settings.json theme={null}
{
  "permissions": {
    "defaultMode": "acceptEdits"
  }
}
```

Permission rules layer on top of every mode: `deny` rules block in every mode, including `bypassPermissions`. See [Permission modes](/docs/en/permission-modes). In cloud sessions, Claude Code honors only `acceptEdits`, `plan`, `default`, and `auto` from this key. For conversations the VS Code extension starts, see [which setting the extension reads for the starting permission mode](/docs/en/permission-modes).

### `permissions.denyInsteadOfPrompting`

Set this to `true` to keep a session running when nobody is there to answer a permission prompt. Claude Code denies a tool call that would otherwise wait on a prompt, and the turn continues. Requires Claude Code v2.1.319 or later.

A call goes ahead if an allow rule, your [permission mode](/docs/en/permission-modes), or auto mode's classifier approves it. To allow most calls that would otherwise prompt, answer from a [`PermissionRequest` hook](/docs/en/hooks).

* **Scope**: `User or managed`, and `--settings`. A repository can't set it for you.
* **Type**: Boolean
  * `true`: Claude Code denies calls that would otherwise prompt
  * `false`: the same as unset; calls are still denied if another of these sources sets `true`
* **Default**: unset, so a call that needs approval prompts you

In `~/.claude/settings.json`, this example starts sessions in auto mode and denies whatever would still fall back to a prompt:

```json settings.json theme={null}
{
  "permissions": {
    "defaultMode": "auto",
    "denyInsteadOfPrompting": true
  }
}
```

The key applies in `-p` runs, interactive terminal sessions, the [VS Code extension](/docs/en/vs-code), local sessions and [SSH sessions](/docs/en/desktop-ssh) in the [Desktop app](/docs/en/desktop), [subagents](/docs/en/sub-agents), and [agent teams](/docs/en/agent-teams). To deny what would prompt in a single [non-interactive](/docs/en/headless) run instead, pass [`--permission-prompts none`](/docs/en/headless) with `-p`.

#### What else `denyInsteadOfPrompting` stops

With the setting on, Claude Code also stops these requests for an answer:

* **Question and plan tools**: Claude Code leaves out [`AskUserQuestion`](/docs/en/tools-reference), `EnterPlanMode`, and `ExitPlanMode`, so a session in plan mode can't leave it on its own. A teammate in an agent team keeps `EnterPlanMode` and `ExitPlanMode`
* **MCP elicitation**: Claude Code cancels an [elicitation request](/docs/en/mcp) unless an [`Elicitation` hook](/docs/en/hooks) answers it
* **Permission hosts**: Claude Code doesn't ask your [`canUseTool` callback](/docs/en/agent-sdk/user-input) or [`--permission-prompt-tool`](/docs/en/cli-reference). To approve calls from code, answer from a `PermissionRequest` hook. Some calls are denied before any hook is asked, such as [`rm -rf ~`](/docs/en/permission-modes) in `auto` mode when no ask rule covers it.
* **Classifier billing notice**: where the [notice about billed classifier requests](/docs/en/auto-mode-classifier-billing) would open a dialog, Claude Code doesn't show it and denies the actions that need those requests

A session can still wait on the [workspace trust dialog](/docs/en/permissions) and on [project MCP server approval](/docs/en/mcp). Answer both before you leave the session running.

#### Messages from `denyInsteadOfPrompting`

These messages report refused calls. They aren't prompts, so nothing waits for your answer.

The denial Claude reads can open with this text:

```text theme={null}
Permission for this tool use was denied. It requires approval, and this session has no approval surface
```

In `stream-json` output, [the runs that emit a `permission_denied` message](/docs/en/agent-sdk/typescript) report this `decision_reason`:

```text theme={null}
no approval surface in this session; permission request denied automatically
```

In auto mode with the setting on, the turn ends after 20 calls in a row that the classifier blocked or a [safety check refused](/docs/en/errors), and you see this message:

```text theme={null}
20 actions were refused and no work went ahead in between, so Claude stopped.
```

A `-p` run reports that turn as `error_during_execution`.

### `permissions.disableBypassPermissionsMode`

Prevent anyone from entering `bypassPermissions` mode. A session started with the `--dangerously-skip-permissions` flag then opens in another permission mode, such as the one in the `permissions.defaultMode` setting. Claude Code also ignores an [agent definition's](/docs/en/sub-agents) `permissionMode: bypassPermissions`, so the subagent runs with the parent session's permission mode.

* **Scope**: `Any file`. Typically set in [managed settings](/docs/en/managed-settings) to enforce organizational policy.
* **Type**: the string `"disable"`
* **Default**: unset
* **Per-session overrides**: this key takes precedence over `--dangerously-skip-permissions`, which Claude Code ignores while the key is set

```json settings.json theme={null}
{
  "permissions": {
    "disableBypassPermissionsMode": "disable"
  }
}
```

Before v2.1.223, Claude Code applied the frontmatter permission mode even with bypass disabled.

### `skipAutoPermissionPrompt`

The `skipAutoPermissionPrompt` setting does nothing in v2.1.353 and later. Claude Code still accepts the key, so you can leave it in your settings file.

On v2.1.352 or earlier, set the key to `true` to skip the one-time terminal notice that you see after you or your organization turns on [auto mode](/docs/en/permission-modes).

* **Scope**: `User or managed`. A repository can't set it for you.
* **Type**: Boolean
* **Default**: unset

```json settings.json theme={null}
{
  "skipAutoPermissionPrompt": true
}
```

### `skipDangerousModePermissionPrompt`

Skip the confirmation dialog Claude Code shows before a session enters `bypassPermissions` mode, whether from `--dangerously-skip-permissions` or from `defaultMode: "bypassPermissions"`. Claude Code writes `true` here in your user settings when you accept that dialog once.

* **Scope**: `User, local, or managed`, and files passed with `--settings`. [Background sessions](/docs/en/permission-modes) count only user and managed settings. An untrusted repository can't skip the dialog for you.
* **Type**: Boolean
  * `true`: Claude Code skips the confirmation dialog before a session enters `bypassPermissions` mode
  * `false`: the same as unset; the dialog appears unless another of these files sets `true`
* **Default**: unset, so the dialog appears

```json settings.json theme={null}
{
  "skipDangerousModePermissionPrompt": true
}
```

## Sandbox settings

Isolate the commands Claude runs from your filesystem, your network, and your credentials. For how sandboxing works and platform requirements, see [Sandboxing](/docs/en/sandboxing).

### `sandbox`

Isolate the Bash commands Claude runs from your filesystem and network with [sandboxing](/docs/en/sandboxing). Turn the sandbox on with `enabled`, then narrow or widen what sandboxed commands can touch with the `filesystem`, `network`, and `credentials` sub-objects. The sandbox runs on macOS, Linux, and WSL2.

* **Scope**: `Any file`
* **Type**: object with `enabled`, `failIfUnavailable`, `autoAllowBashIfSandboxed`, `excludedCommands`, `allowUnsandboxedCommands`, `enableWeakerNestedSandbox`, `enableWeakerNetworkIsolation`, `allowAppleEvents`, `allowNestedUserNamespaces`, `bwrapPath`, `socatPath`, `ignoreViolations`, and `ripgrep`, plus the `filesystem`, `network`, and `credentials` objects
* **Default**: unset, so Claude Code runs commands without a sandbox

This turns the sandbox on, skips most permission prompts for sandboxed commands, and runs `docker compose` outside the sandbox. It also opens two extra write paths, hides your PostgreSQL password file, and pre-allows GitHub and npm:

```json settings.json theme={null}
{
  "sandbox": {
    "enabled": true,
    "autoAllowBashIfSandboxed": true,
    "excludedCommands": ["docker compose *"],
    "filesystem": {
      "allowWrite": ["/tmp/build", "~/.kube"],
      "denyRead": ["~/.pgpass"]
    },
    "network": {
      "allowedDomains": ["github.com", "*.npmjs.org"]
    }
  }
}
```

If you set the `enabled` or `failIfUnavailable` key in managed settings, the managed value applies. Claude Code merges array keys across the settings scopes the session loads, so a developer can append entries; see [Limit which sandbox settings developers can change](/docs/en/sandbox-admin-config) for the managed-only locks. To require Bash sandboxing for an organization, see [Deploy a Bash sandboxing policy](/docs/en/sandbox-admin-config).

### `sandbox.enabled`

Turn on [sandboxing](/docs/en/sandboxing) for Bash commands. When you pick a mode in the `/sandbox` panel, Claude Code writes this key to `.claude/settings.local.json` for the current project; set it in `~/.claude/settings.json` to sandbox every project.

* **Scope**: `Any file`, with [limits on project and local settings](/docs/en/sandbox-admin-config)
* **Type**: Boolean
  * `true`: Claude Code sandboxes Bash commands
  * `false`: Bash commands run unsandboxed
* **Default**: `false`

```json settings.json theme={null}
{
  "sandbox": {
    "enabled": true
  }
}
```

On Linux and WSL2 the sandbox needs `bubblewrap` and `socat`; see [Set up Linux and WSL2](/docs/en/sandbox-setup). When the sandbox can't start, Claude Code runs commands unsandboxed unless you also set `failIfUnavailable`.

### `sandbox.failIfUnavailable`

Make Claude Code exit with an error at startup when `sandbox.enabled` is `true` but the sandbox can't start because the platform doesn't support it or the dependency check fails. Without this key, Claude Code runs commands unsandboxed. Managed deployments that require sandboxing can use this setting.

On a platform the sandbox doesn't support, Claude Code doesn't start with this key on. See [Choose a rollout option for Windows computers](/docs/en/sandbox-admin-config).

* **Scope**: `Any file`, with [limits on project and local settings](/docs/en/sandbox-admin-config)
* **Type**: Boolean
  * `true`: Claude Code exits with an error at startup when `sandbox.enabled` is `true` but the sandbox can't start. If the sandbox passes that check and then fails to initialize, the session keeps running. Claude Code then [refuses each sandboxed command](/docs/en/sandbox-troubleshooting). A session in an Anthropic-hosted environment can start anyway and doesn't enforce your `sandbox` rules
  * `false`: Claude Code can run commands unsandboxed when the sandbox can't start. On native Windows in strict sandbox mode, it [refuses PowerShell commands](/docs/en/sandbox-admin-config) other than some excluded ones
* **Default**: `false`

This turns the sandbox on for managed machines and sets `failIfUnavailable` to `true`:

```json managed-settings.json theme={null}
{
  "sandbox": {
    "enabled": true,
    "failIfUnavailable": true
  }
}
```

### `sandbox.autoAllowBashIfSandboxed`

Let Claude Code run sandboxed Bash commands without a permission prompt. Commands that can't run in the sandbox still go through the regular permission flow. Outside plan mode and auto mode, sandboxed commands can skip a bare `Bash` ask rule. To set this key to `true` in managed settings, add it to the `sandbox` block of your [highest-ranked managed source](/docs/en/managed-settings).

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: Claude Code runs most sandboxed Bash commands without a permission prompt, as [Auto-allow mode](/docs/en/sandbox-setup) describes; `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` turns auto-allow off
  * `false`: sandboxed commands go through the regular permission flow, so your allow rules and permission mode decide. The `/sandbox` **Mode** tab calls this regular permissions mode
* **Default**: `false`. Before v2.1.324, the default was `true`

To keep the sandbox on and run sandboxed commands without a permission prompt, set both keys in your `sandbox` block:

```json settings.json theme={null}
{
  "sandbox": {
    "enabled": true,
    "autoAllowBashIfSandboxed": true
  }
}
```

In Claude Code v2.1.345 and later, the setting doesn't approve commands in [auto mode](/docs/en/permission-modes). If `permissions.blockReadsOutsideWorkingDirectories` is also on, the `sandbox.autoAllowBashIfSandboxed` setting can change [whether you or the auto mode classifier reviews](/docs/en/permission-modes) a command that reads outside your working directories.

### `sandbox.excludedCommands`

Name commands that Claude Code runs outside the sandbox, such as tools that don't work under it. Each entry uses the same syntax as the content of a `Bash(...)` [permission rule](/docs/en/permissions): an exact command, a prefix such as `docker *`, or a wildcard pattern. A pattern with no wildcard is an exact match, so `docker` matches only `docker` with no arguments.

Your entries take a Bash call out of the sandbox only when they cover every command in it, and some call shapes stay sandboxed even then. A `docker *` entry alone doesn't take `npm ci && docker build .` out of the sandbox.

* **Scope**: `Any file`. Entries combine into one list. Claude Code ignores entries in `.claude/settings.json` and `.claude/settings.local.json` when [certain managed or `--settings` keys](/docs/en/sandbox-admin-config) are set. On Linux and WSL2, it ignores the whole list while [`CLAUDE_CODE_SUBPROCESS_ENV_SCRUB`](/docs/en/env-vars) is set to `1`.
* **Type**: array of command patterns
* **Default**: unset, so no command is excluded

```json settings.json theme={null}
{
  "sandbox": {
    "excludedCommands": ["docker compose *"]
  }
}
```

Claude Code can keep a Bash call sandboxed when it has one of these shapes, among others:

* A full path or a `make` target, such as `/usr/local/bin/docker ps` or `make up`, under a `docker *` entry
* A command starting with `sudo`, `eval`, `xargs`, or `unshare`
* A `cd`, `pushd`, or `popd`, wherever it appears in the call
* A command substitution, a subshell, or a control-flow block such as `if` or `for`
* A redirection, such as `docker build . > build.log` or a `<<EOF` heredoc, other than one that only duplicates a file descriptor, as `2>&1` does
* A command name that comes from a variable
* A `git clone`, `git init`, `git worktree add`, `git worktree move`, or `git bundle create` with a path argument that is absolute, starts with `~`, or contains a `..` segment

For example, `cd build && docker compose up` stays sandboxed under a `docker *` entry, and adding a `cd` entry doesn't change that. Under a `git *` entry, `git clone <url> vendor/lib` runs outside the sandbox, but `git clone <url> ~/tools` stays sandboxed. A clone writes a whole tree of files, possibly executable ones, wherever its destination path points.

Excluded commands still go through the regular permission flow. The `excludedCommands` list isn't a security boundary: an excluded command [can run unsandboxed](/docs/en/sandbox-setup), with the same access to files, credentials, and hosts that you have. When a tool only needs to write somewhere specific, `filesystem.allowWrite` keeps it sandboxed.

### `sandbox.allowUnsandboxedCommands`

Let Claude retry a command outside the sandbox with the `dangerouslyDisableSandbox` parameter, such as after the sandbox blocks it. To turn off these retries from `/sandbox`, select **Strict sandbox mode** on the **Overrides** tab.

* **Scope**: `Any file`. If you set `false` in user settings, `--settings`, or managed settings, it overrides a project's `true`. For user settings, this requires v2.1.285 or later. With `false` in managed settings or `--settings`, Claude Code can also [ignore some repository settings](/docs/en/sandbox-admin-config).
* **Type**: Boolean
  * `true`: Claude can retry a command outside the sandbox with the `dangerouslyDisableSandbox` parameter
  * `false`: Claude Code ignores the `dangerouslyDisableSandbox` parameter when the value in effect comes from user settings, `--settings`, or managed settings. By default, the same applies when the value in effect comes from a project or local file. While the sandbox is running, commands that Claude runs are then sandboxed unless they match an `excludedCommands` entry
* **Default**: `true`

[Whether you see a prompt for a retry](/docs/en/sandbox-setup) depends on your permission mode and permission rules. To be prompted on Bash retries in auto mode and `bypassPermissions` mode, add an [ask rule](/docs/en/permissions) for `Bash(dangerouslyDisableSandbox:true)`.

This turns on strict sandbox mode in managed settings:

```json managed-settings.json theme={null}
{
  "sandbox": {
    "enabled": true,
    "allowUnsandboxedCommands": false
  }
}
```

Commands you type at the [`!` shell-mode prompt](/docs/en/interactive-mode) run [outside the sandbox](/docs/en/sandbox-reference) in most sessions, whether `allowUnsandboxedCommands` is `true` or `false`.

When you set this key to `false` and `sandbox.enabled` to `true` in managed settings, Claude's iOS Simulator tools can be off on Claude Desktop v5.1231.0 or later. To find out when the tools are off and how to turn them back on, see [Keep simulator tools on with a required sandbox](/docs/en/desktop-ios-simulator).

### `sandbox.filesystem`

Control which paths sandboxed commands can read and write. By default they can read most of the filesystem, including credential files that aren't [hidden by default](/docs/en/sandbox-reference), and write to paths such as these:

* The working directory and the per-user temp directory
* Directories you add with `--add-dir`, `/add-dir`, or `permissions.additionalDirectories`
* `/tmp/claude` and `~/.npm/_logs`

Widen or narrow that access with the arrays of paths under **Type**, or turn filesystem isolation off with the `disabled` key.

* **Scope**: `Any file`
* **Type**: object with `allowWrite`, `denyWrite`, `denyRead`, `allowRead`, and `ask` arrays, plus the `allowManagedReadPathsOnly` and `disabled` Booleans
* **Default**: unset, so the default read and write limits apply

This example lets sandboxed commands write to a build directory and your kubeconfig, and hides your PostgreSQL password file:

```json settings.json theme={null}
{
  "sandbox": {
    "filesystem": {
      "allowWrite": ["/tmp/build", "~/.kube"],
      "denyRead": ["~/.pgpass"]
    }
  }
}
```

Claude Code enforces these lists at the OS sandbox boundary, so they apply to every subprocess a sandboxed command starts, such as `kubectl`, `terraform`, or `npm`. Claude Code adds [permission rules](/docs/en/sandboxing) in your settings to the same lists: `Edit` allow and deny rules to `allowWrite` and `denyWrite`, `Read` deny rules to `denyRead`, and `WebFetch(domain:...)` allow and deny rules to the `network` domain lists.

Claude Code merges these lists across the settings files the session loads, apart from locked and excluded sources:

* **Managed-only locks**: the `allowManagedReadPathsOnly` setting limits `allowRead` to entries from managed settings, and `allowManagedDomainsOnly` does the same for allowed domains
* **Repository entries**: if you set `allowManagedDomainsOnly` to `true`, or set `allowUnsandboxedCommands` to `false` in managed settings or `--settings`, Claude Code can [ignore some entries](/docs/en/sandbox-admin-config) in a repository's settings files
* **Excluded sources**: if you exclude a source with [`--setting-sources`](/docs/en/cli-reference) or the Agent SDK's [`settingSources`](/docs/en/agent-sdk/claude-code-features) option, its `filesystem` entries, `Edit` rules, and `Read` deny rules don't apply to the sandbox

When you edit a list during a session, Claude Code [applies the change to the running session](/docs/en/settings).

#### Sandbox path prefixes

Paths in the `sandbox.filesystem` lists and in `credentials.files` resolve by their prefix:

| Prefix | Meaning | Example |
| :- | :- | :- |
| `/` | Absolute path from filesystem root | `/tmp/build` stays `/tmp/build` |
| `~/` | Relative to home directory | `~/.kube` becomes `$HOME/.kube` |
| `./` or no prefix | Relative to the project root for project settings, or to `~/.claude` for user settings | `./output` in `.claude/settings.json` resolves to `<project-root>/output` |

The `//path` prefix for absolute paths also works. If you use single-slash `/path` expecting project-relative resolution, switch to `./path`. This syntax differs from [Read and Edit permission rules](/docs/en/permissions), which use `//path` for absolute and `/path` for project-relative: sandbox filesystem paths use standard conventions, so `/tmp/build` is an absolute path.

In the `sandbox.filesystem` lists, Claude Code strips a trailing slash from a directory path, so `~/.aws` and `~/.aws/` match the same directory.

##### Where wildcards work in sandbox paths

The wildcards `*`, `?`, and `**` work in the following path lists on macOS and in fewer places on Linux and WSL2:

| `sandbox.filesystem` list | What works on Linux and WSL2 | Example that doesn't work on Linux and WSL2 | What to write instead |
| :- | :- | :- | :- |
| `denyRead`, `allowRead`, and `ask` for reads | A trailing `/**` works, so `~/build/**` covers the same directory as `~/build`. Any other wildcard works only after the first directory name of the entry's full path (section: Sandbox path prefixes). | `/**/*.pem` in `denyRead` covers nothing, so it blocks no reads | `/srv/**/*.pem`, with one entry for each top-level directory |
| `allowWrite`, `denyWrite`, and `ask` for writes | Only a trailing `/**` works, so `~/build/**` covers the same directory as `~/build` | `./src/*` covers only a file or directory in `src` that is itself named `*`, and nothing when there is none | `./src`, which covers everything under `src`, or one entry for each path |

In `~/keys/*.pem`, the wildcard comes after the first directory name, which is `home` for a home directory of `/home/alice`:

```text theme={null}
~/keys/*.pem              the entry
/home/alice/keys/*.pem    its full path
 ^^^^                     the first directory name, home
```

On Linux and WSL2, the **Config** tab of `/sandbox` in a session warns about `Edit` permission rules that contain a wildcard other than a trailing `/**`. Those wildcards don't work for sandboxed commands. Add each path the rule should cover, or the directory that holds them, to `allowWrite` for an allow rule or `denyWrite` for a deny rule.

##### Directory names with brackets, braces, or parentheses

To allow or block a directory whose name contains brackets, write the name as it is, such as `./app/[slug]`. In that entry, `[slug]` is the directory's real name, brackets included:

```text theme={null}
app/
└── [slug]/
    └── page.tsx
```

That entry covers everything under the directory, so leave off a trailing `/**`. On macOS and on Linux and WSL2, the `app/[slug]` directory has to exist when the sandboxed command starts.

* **Brackets such as `[slug]`**: in every list on macOS, and in `denyRead` and `allowRead` on Linux and WSL2, the brackets in `./app/[slug]` are also a pattern. The entry then also matches any path under `app` named with one character from `slug`, such as `app/s` or `app/g`. With that entry in `allowRead`, or in `allowWrite` on macOS, sandboxed commands can reach those paths as well. Rename any they shouldn't reach.
* **Brackets such as `[user-id]` or `[post-id]`, where the hyphen's left character sorts after its right**: `./app/[user-id]` covers only the directory with exactly that name, in every list on every platform.
* **Braces and parentheses**: these are ordinary characters, so `~/data/{keys,tokens}` covers one directory named `{keys,tokens}`, not two alternatives. To cover `~/data/keys` and `~/data/tokens`, add each as its own entry.

### `sandbox.filesystem.allowWrite`

Add paths where sandboxed commands can write, beyond the working directory, the per-user temp directory, and the directories you've added with `--add-dir`, `/add-dir`, or `permissions.additionalDirectories`. Use it when a subprocess such as `kubectl` or a build tool needs to write outside the project.

Avoid directories on `$PATH`, system configuration, and shell startup files, because code written there can run outside the sandbox later.

* **Scope**: `Any file`, with [limits on project and local settings](/docs/en/sandbox-admin-config)
* **Type**: array of path strings, using the sandbox path prefixes
* **Default**: unset, so sandboxed commands have the default write access

This lets a build write under `/tmp/build` and lets `kubectl` update your kubeconfig:

```json settings.json theme={null}
{
  "sandbox": {
    "filesystem": {
      "allowWrite": ["/tmp/build", "~/.kube"]
    }
  }
}
```

On Linux and WSL2, an entry for a path that doesn't exist yet has no effect, so create the path first.

Claude Code merges `allowWrite` entries and the paths from your `Edit(...)` allow permission rules across the settings scopes the session loads, excluding the ones from repository settings while the `permissions.blockReadsOutsideWorkingDirectories` (section: Sandboxed commands under the block) setting is on. If managed settings or `--settings` include [certain keys](/docs/en/sandbox-admin-config) or a read deny, such as a `denyRead` entry, Claude Code can also exclude a repository's entries. To change a file at a [protected path](/docs/en/sandbox-reference), edit it yourself.

### `sandbox.filesystem.denyWrite`

Block sandboxed commands from writing to specific paths, including paths inside a directory that is otherwise writable.

* **Scope**: `Any file`
* **Type**: array of path strings, using the sandbox path prefixes
* **Default**: unset

This keeps sandboxed commands from changing system configuration or installing binaries:

```json settings.json theme={null}
{
  "sandbox": {
    "filesystem": {
      "denyWrite": ["/etc", "/usr/local/bin"]
    }
  }
}
```

Claude Code merges entries across every settings scope the session loads.

### `sandbox.filesystem.denyRead`

Block sandboxed commands from reading specific paths, such as credential files that the default read policy would otherwise expose. To protect a credential file and keep it usable through the sandbox proxy, see `sandbox.credentials` instead.

* **Scope**: `Any file`
* **Type**: array of path strings, using the sandbox path prefixes
* **Default**: unset, so sandboxed commands keep the [default read access](/docs/en/sandbox-reference), which excludes [common credential locations](/docs/en/sandbox-reference)

```json settings.json theme={null}
{
  "sandbox": {
    "filesystem": {
      "denyRead": ["~/.pgpass"]
    }
  }
}
```

Claude Code merges entries across every settings scope the session loads. When `filesystem.disabled` is `true`, Claude Code doesn't enforce these entries. On Linux and WSL2, your working directory and the paths you grant write access to stay readable if they're at or inside a listed path.

### `sandbox.filesystem.allowRead`

Re-open reading for specific paths inside a region that `denyRead` blocks or that's [hidden by default](/docs/en/sandbox-reference). An exact or wildcard `denyRead` entry stays blocked inside a broader `allowRead` directory.

When a wildcard `denyRead` entry such as `~/**/.env` matches a directory, Claude Code blocks reads of its contents as well.

* **Scope**: `Any file`, with [limits on project and local settings](/docs/en/sandbox-admin-config). In project or local settings, Claude Code ignores an entry for a credential location that's [hidden by default](/docs/en/sandbox-reference) or for a path inside one.
* **Type**: array of path strings, using the sandbox path prefixes
* **Default**: unset

In project settings, this example limits what sandboxed commands can read in your home directory and keeps the project readable:

```json settings.json theme={null}
{
  "sandbox": {
    "filesystem": {
      "denyRead": ["~/"],
      "allowRead": ["."]
    }
  }
}
```

Claude Code resolves a `.` entry to the project root in project settings and to `~/.claude` in user settings. Claude Code merges entries across the settings files the session loads unless `allowManagedReadPathsOnly` is set, and excludes entries from repository settings while the `permissions.blockReadsOutsideWorkingDirectories` (section: Sandboxed commands under the block) setting is on.

Claude Code can also exclude a repository's `allowRead` entries in these cases:

* Managed settings or `--settings` include [certain keys](/docs/en/sandbox-admin-config) or a read deny, such as a `denyRead` entry.
* An `ask` entry in your user settings blocks reads. Claude Code then excludes some entries, such as those at or inside the blocked path.

### `sandbox.filesystem.ask`

List paths that you want to approve before sandboxed commands use them. If a blocked command's error names the path, you see a permission prompt after Claude finishes responding. Requires Claude Code v2.1.354 or later.

* **Scope**: `Any file`
* **Type**: array of path strings, using the sandbox path prefixes, or objects with a `path` field and these optional fields:
  * `access`: `"write"` to block only writes
  * `reason`: text to show in the permission prompt, ignored in project and local settings
  * `yesLasts`: `"session"` to remove the choice to save your approval for later sessions
* **Default**: unset

This example for your user settings blocks access to `~/Notes` and write access to `~/Reports` until you allow each path:

```json settings.json theme={null}
{
  "sandbox": {
    "filesystem": {
      "ask": [
        "~/Notes",
        { "path": "~/Reports", "access": "write", "yesLasts": "session" }
      ]
    }
  }
}
```

Your approval lasts for the current session. If the permission prompt offers **always**, choose it to save an allow rule that you can delete in [`/permissions`](/docs/en/permissions). What your approval allows depends on where the entry is:

* **User settings, managed settings, or `--settings`**: reads, plus writes as with `allowWrite`
* **Project or local settings**: the access that commands would have without the entry

Access to a listed path doesn't depend on your approval in these cases:

* **Not blocked**: cases include Claude's [file tools](/docs/en/permissions), [commands outside the sandbox](/docs/en/sandbox-reference), and reads that an applied `allowRead` entry at or inside the path allows
* **Readable on Linux and WSL2**: the session's starting folder or an added [working directory](/docs/en/permissions), if it's at or inside the path
* **Still blocked after you approve**: access that `denyRead` and `denyWrite` entries or `Read` and `Edit` deny rules block
* **Blocked with no permission prompt**: cases include `claude -p` runs and entries from the [Enterprise Admin Console](https://claude.com/docs/third-party/claude-desktop/admin-console-claude-code) or [parent settings](/docs/en/managed-settings)

### `sandbox.filesystem.allowManagedReadPathsOnly`

Honor only the `allowRead` entries that come from managed settings. Claude Code still merges `denyRead` entries from every settings scope the session loads. If your organization sets Claude Desktop's [`allowedWorkspaceFolders`](https://claude.com/docs/third-party/claude-desktop/configuration#allowedworkspacefolders) policy, Desktop turns this key on in the [settings it passes to Claude Code](/docs/en/managed-settings).

* **Scope**: `Managed`
* **Type**: Boolean
  * `true`: Claude Code honors only the `allowRead` entries from managed settings
  * `false`: `allowRead` entries from other settings files can merge in
* **Default**: `false`

This example limits what sandboxed commands can read in the home directory, re-opens `~/work`, and ignores `allowRead` entries from other settings files:

```json managed-settings.json theme={null}
{
  "sandbox": {
    "filesystem": {
      "denyRead": ["~/"],
      "allowRead": ["~/work"],
      "allowManagedReadPathsOnly": true
    }
  }
}
```

See [Limit which sandbox settings developers can change](/docs/en/sandbox-admin-config).

### `sandbox.filesystem.disabled`

Skip filesystem isolation while keeping network isolation. Sandboxed commands get unrestricted read and write access to the host filesystem.

> [!WARNING]
>
> With this key on, sandboxed commands can write anywhere you can, including shell startup files, executables on `$PATH`, and `~/.claude/settings.json`, and so widen their own access. That risk remains when the `allowManagedDomainsOnly` setting is on. Use this key only for workloads you trust.

* **Scope**: `User or managed`. When managed settings configure `sandbox.filesystem` at all, or list a `sandbox.credentials.files` entry with `"mode": "deny"`, or set `sandbox.credentials.preset` to `"standard"`, only managed settings can set it. Valid `mask` entries, `envVars` entries, and `Read` or `Edit` deny rules don't lock it. Claude Code ignores the key while [`CLAUDE_CODE_SUBPROCESS_ENV_SCRUB`](/docs/en/env-vars) is set to `1`.
* **Type**: Boolean
  * `true`: Claude Code skips filesystem isolation and keeps network isolation
  * `false`: filesystem isolation stays on
* **Default**: `false`, so filesystem isolation stays on

This leaves the filesystem open and pre-allows GitHub and npm:

```json settings.json theme={null}
{
  "sandbox": {
    "enabled": true,
    "filesystem": {
      "disabled": true
    },
    "network": {
      "allowedDomains": ["github.com", "*.npmjs.org"]
    }
  }
}
```

With filesystem isolation off, Claude Code doesn't enforce the following limits:

* `denyRead`, `denyWrite`, and `ask` entries
* Deny entries in `credentials.files`, including `mask` entries that fell back to denying
* The list of [locations hidden by default](/docs/en/sandbox-reference)

`credentials.envVars` entries and applied `mask` entries keep working.

### `sandbox.ignoreViolations`

Silence sandbox violation reports for paths you expect a command to probe and be refused, such as a tool that checks `/etc/hosts` on startup, so those denials don't show up as violations or in what Claude sees. The sandbox still blocks the access; only the report is suppressed. Keys are substrings to match against the command, with `*` matching every command, and values are substrings of the violation to ignore for that command, such as a filesystem path.

* **Scope**: `Any file`, with [limits on project and local settings](/docs/en/sandbox-admin-config)
* **Type**: object mapping a command substring to an array of violation substrings, usually paths
* **Default**: unset, so every violation is reported

```json settings.json theme={null}
{
  "sandbox": {
    "ignoreViolations": {
      "*": ["/etc/hosts"]
    }
  }
}
```

### `sandbox.enableWeakerNestedSandbox`

Run the Linux sandbox inside an unprivileged Docker container, where bubblewrap can't mount a fresh `/proc`. Instead the inner sandbox bind-mounts the container's existing `/proc`, which exposes process information that a fresh mount would hide. This reduces security; use it only when the outer container already provides the isolation you need.

* **Scope**: `Any file`, with [limits on project and local settings](/docs/en/sandbox-admin-config)
* **Type**: Boolean
  * `true`: the inner sandbox bind-mounts the container's existing `/proc` instead of mounting a fresh one
  * `false`: the sandbox mounts a fresh `/proc`, which doesn't work in an unprivileged Docker container
* **Default**: `false`

```json settings.json theme={null}
{
  "sandbox": {
    "enabled": true,
    "enableWeakerNestedSandbox": true
  }
}
```

Linux and WSL2 only. See [`Can't mount proc on /newroot/proc`](/docs/en/sandbox-troubleshooting).

### `sandbox.enableWeakerNetworkIsolation`

Let sandboxed commands on macOS reach the system TLS trust service, `com.apple.trustd.agent`. Go-based tools such as `gh`, `gcloud`, and `terraform` need it to verify TLS certificates when you use `network.httpProxyPort` with a MITM proxy and a custom CA. This reduces security by opening a potential data exfiltration path through the trust service.

* **Scope**: `Any file`, with [limits on project and local settings](/docs/en/sandbox-admin-config)
* **Type**: Boolean
  * `true`: sandboxed commands on macOS can reach `com.apple.trustd.agent`
  * `false`: sandboxed commands on macOS can't reach the system TLS trust service
* **Default**: `false`

```json settings.json theme={null}
{
  "sandbox": {
    "enabled": true,
    "enableWeakerNetworkIsolation": true
  }
}
```

If you don't use a MITM proxy, list the failing tools in `excludedCommands` instead; see [TLS verification failures on macOS](/docs/en/sandbox-troubleshooting).

### `sandbox.allowAppleEvents`

Let sandboxed commands on macOS send Apple Events, which `open`, `osascript`, and tools that open URLs in a browser need; without it they fail with error `-600`. With this key on, sandboxed commands can launch other applications unsandboxed with no user prompt. They can also send AppleScript commands to running applications such as Terminal, subject to the per-app macOS automation-consent prompt (TCC).

* **Scope**: `User or managed`
* **Type**: Boolean
  * `true`: sandboxed commands on macOS can send Apple Events
  * `false`: sandboxed commands on macOS can't send Apple Events, so `open` and `osascript` fail with error `-600`
* **Default**: `false`

```json settings.json theme={null}
{
  "sandbox": {
    "enabled": true,
    "allowAppleEvents": true
  }
}
```

To run one such tool outside the sandbox, add a pattern such as `open *` to the `excludedCommands` setting instead.

An excluded `open` command can launch any file or app, including one Claude wrote.

### `sandbox.allowNestedUserNamespaces`

Let sandboxed commands on Linux and WSL2 create user namespaces, which Chromium's and Electron's own sandbox, a nested bubblewrap, and `unshare` need. If you set this key to `true`, you loosen Bash sandboxing: code from a sandboxed command can end up running outside the sandbox. For rootless Podman or Buildah, use `excludedCommands` instead, because the sandbox stops them in other ways too. Requires Claude Code v2.1.305 or later.

* **Scope**: `User or managed`. A `true` counts from `~/.claude/settings.json`, JSON passed with `--settings`, or [managed settings](/docs/en/managed-settings). Claude Code ignores a `true` in a project's `.claude/settings.json` or `.claude/settings.local.json`. In a session with [`CLAUDE_CODE_SUBPROCESS_ENV_SCRUB`](/docs/en/env-vars) set to `1`, Claude Code ignores a `true` from every source. A `false` counts from any file, by [settings precedence](/docs/en/settings).
* **Type**: Boolean
  * `true`: sandboxed commands can create user namespaces
  * `false`: this key allows nothing extra, and the sandbox's default applies
* **Default**: `false`

```json settings.json theme={null}
{
  "sandbox": {
    "enabled": true,
    "allowNestedUserNamespaces": true
  }
}
```

Don't rely on any of the sandbox's restrictions, including [protected paths](/docs/en/sandbox-reference) and `credentials.files` entries, to stop a malicious command. In [auto-allow mode](/docs/en/sandbox-setup), that command can run without a permission prompt. If your organization has a security team, check with them before you turn the key on.

To find the fix for your tool, see [Chromium or rootless Podman fails on Linux](/docs/en/sandbox-troubleshooting).

### `sandbox.allowNewRepositories`

Let sandboxed commands on macOS clone or create a Git repository in a new folder up to two levels inside your working directory, such as `lib` or `vendor/lib`. A path that starts with a dot, such as `.build/lib`, stays blocked. Turning this key on weakens the sandbox. Requires Claude Code v2.1.346 or later.

* **Scope**: `User or managed`
* **Type**: Boolean
  * `true`: sandboxed commands on macOS can clone or create a repository in a new folder
  * `false`: on macOS, a sandboxed `git clone` into a new folder in your working directory can fail with `Operation not permitted`
* **Default**: `false`

```json settings.json theme={null}
{
  "sandbox": {
    "enabled": true,
    "allowNewRepositories": true
  }
}
```

### `sandbox.ripgrep`

Point the sandbox at a ripgrep binary of your own instead of the one Claude Code uses, for example when your platform needs a differently built `rg`.

* **Scope**: `User or managed`
* **Type**: object with `command`, the path to the ripgrep binary, and optional `args`, an array of arguments to prepend
* **Default**: unset, so the sandbox uses the same ripgrep binary as Claude Code. That is the bundled binary unless you set [`USE_BUILTIN_RIPGREP`](/docs/en/env-vars) to `0`

```json settings.json theme={null}
{
  "sandbox": {
    "ripgrep": {
      "command": "/usr/local/bin/rg"
    }
  }
}
```

### `sandbox.bwrapPath`

Point the sandbox at a bubblewrap binary installed outside `PATH`, such as a vendored copy on an air-gapped host. Claude Code uses the path both for the startup dependency check and when it wraps each sandboxed command.

* **Scope**: `Managed`
* **Type**: string, an absolute path; Claude Code drops a relative path and falls back to `PATH` lookup
* **Default**: unset, so Claude Code finds `bwrap` on `PATH`

```json managed-settings.json theme={null}
{
  "sandbox": {
    "enabled": true,
    "bwrapPath": "/opt/admin/bwrap"
  }
}
```

Linux and WSL2 only.

### `sandbox.socatPath`

Point the sandbox network proxy at a `socat` binary installed outside `PATH`.

* **Scope**: `Managed`
* **Type**: string, an absolute path; Claude Code drops a relative path and falls back to `PATH` lookup
* **Default**: unset, so Claude Code finds `socat` on `PATH`

```json managed-settings.json theme={null}
{
  "sandbox": {
    "enabled": true,
    "socatPath": "/opt/admin/socat"
  }
}
```

Linux and WSL2 only.

### `sandbox.credentials`

Declare the credential files and environment variables to [protect from sandboxed commands](/docs/en/sandbox-setup). Each entry names a file `path` or a variable `name`, plus a `mode`. `deny` hides a file's contents, or removes a variable from the environment Claude Code starts sandboxed commands with. `mask` replaces the value with a placeholder while the sandbox proxy substitutes the real value on outbound requests.

Claude Code also hides common credential locations by default. The `preset` key controls that list.

* **Scope**: `Any file`. Claude Code honors `mask` entries, `preset`, `allowPlaintextInject`, `awsPairs`, and `sigv4` only from user settings, managed settings, and the `--settings` flag.
* **Type**: object with `preset`, `files`, `envVars`, `allowPlaintextInject`, `awsPairs`, and `sigv4`
* **Default**: unset, so only the [locations hidden by default](/docs/en/sandbox-reference) are protected

This denies your PostgreSQL password file and the `GITHUB_TOKEN` variable:

```json settings.json theme={null}
{
  "sandbox": {
    "credentials": {
      "files": [{ "path": "~/.pgpass", "mode": "deny" }],
      "envVars": [{ "name": "GITHUB_TOKEN", "mode": "deny" }]
    }
  }
}
```

The `deny` file protection is part of the filesystem layer, so it doesn't apply when you disable filesystem isolation; `envVars` entries still do.

If you exclude a settings source with [`--setting-sources`](/docs/en/cli-reference), some or all of its entries stop applying:

* **Project or local settings**: none of the entries apply
* **User settings**: `deny` entries still apply and file masks become read blocks, but variable masks are dropped, so commands see the real value

#### Invalid credential entries in managed settings

When a managed `sandbox.credentials` entry fails validation, Claude Code keeps protecting the credential where it can:

* An entry in `files` or `envVars` that still has a valid `path` or `name` and a `mode` of `mask` or `deny` is degraded to `deny` until you fix it. An `extract` pattern with no capturing group is one example. A degraded `files` entry locks `filesystem.disabled` like an explicit `deny` entry, and isn't enforced if managed settings turn filesystem isolation off.
* An entry with an unknown `mode` or an invalid `path` or `name` is stripped.
* Each case warns; whether an entry is degraded or stripped, the remaining valid entries are still enforced.

For the other managed keys with per-field handling, see [Invalid entries in managed settings](/docs/en/managed-settings).

### `sandbox.credentials.preset`

Choose whether sandboxed commands can read common credential locations, such as `~/.ssh` and `~/.aws`. [Credentials hidden by default](/docs/en/sandbox-reference), in the Bash sandboxing reference, lists them. Requires Claude Code v2.1.341 or later.

* **Scope**: `User or managed`
* **Type**: string
  * `"standard"`: hides the locations. `filesystem.allowRead` can open one again
  * `"none"`: leaves them readable
* **Default**: `"standard"`. [Some Claude Desktop sessions](/docs/en/sandbox-reference) leave the locations readable even if you set `"standard"`.

This example leaves the locations readable, including Claude Code's sign-in token files:

```json ~/.claude/settings.json theme={null}
{
  "sandbox": {
    "credentials": {
      "preset": "none"
    }
  }
}
```

When managed settings set `"standard"`, only managed settings can set `filesystem.disabled`. When the `filesystem.allowManagedReadPathsOnly` setting is on, Claude Code honors `"none"` only from managed settings.

### `sandbox.credentials.files`

Protect credential files or directories from sandboxed commands. With `"mode": "deny"`, Claude Code blocks reads of the path inside the sandbox. With `"mode": "mask"`, sandboxed commands on Linux and WSL2 read a sentinel copy of the file. The sandbox proxy substitutes the real value on outbound requests. On macOS the file is unreadable inside the sandbox instead.

On Linux and WSL2, if you mask a file in a directory that's [hidden by default](/docs/en/sandbox-reference), the rest of that directory can become readable.

* **Scope**: `Any file`. Claude Code drops `mask` entries from project `.claude/settings.json` and local `.claude/settings.local.json`.
* **Type**: array of objects, each with `path` and a `mode` of `"deny"` or `"mask"`, plus the optional mask fields for files
* **Default**: unset

This hides your PostgreSQL password file and masks the `gh` hosts file, substituting the real value on requests to `api.github.com`:

```json settings.json theme={null}
{
  "sandbox": {
    "credentials": {
      "files": [
        { "path": "~/.pgpass", "mode": "deny" },
        { "path": "~/.config/gh/hosts.yml", "mode": "mask", "injectHosts": ["api.github.com"] }
      ]
    },
    "network": {
      "tlsTerminate": {},
      "allowedDomains": ["api.github.com"]
    }
  }
}
```

Paths use the same prefixes (section: Sandbox path prefixes) as the `sandbox.filesystem.*` settings, and Claude Code merges the arrays from every settings scope the session loads.

`mask` substitution runs only through the sandbox proxy, so set `sandbox.network.tlsTerminate`, or `allowPlaintextInject` for plain-HTTP test networks. List each credential file individually: a `mask` entry falls back to `deny` for paths such as a glob, a file over 8 MiB, or a non-UTF-8 file. Claude Code accepts but ignores the `mask` fields on a `deny` entry.

#### Mask fields for files

A `mask` entry accepts these optional fields. Without `extract` or `decode`, Claude Code replaces the entire file content with one sentinel. On macOS with filesystem isolation on, Claude Code applies a `mask` entry as `deny` before `extract` or `decode` runs.

| Field | Type | What it does |
| :- | :- | :- |
| `extract` | string, a regular expression with at least one capturing group | Mask only the text captured by group 1 of each match, so the rest of the file stays parseable. With `decode` also set, Claude Code checks each capture as a possible JWT instead of replacing it outright |
| `onExtractNoMatch` | `"warn"`, `"deny"`, or `"error"`; default `"warn"` | What happens when `extract` or `decode` finds nothing to mask. `warn` leaves the real file readable inside the sandbox, so set `deny` if the pattern might miss. `deny` makes the file unreadable, and `error` stops sandbox setup until you fix the configuration. Claude Code treats `deny` as `error` when the read block wouldn't be enforced, because you disable filesystem isolation or a `sandbox.filesystem.allowRead` entry re-opens the path |
| `decode` | the string `"jwt"` | Find JSON Web Tokens (JWTs) in the file with a built-in pattern or `extract`, and replace each verified one with a structurally valid fake token that code can still decode. When no candidate verifies, `onExtractNoMatch` governs the outcome |
| `maskClaims` | array of strings, at least one claim name; requires `decode` | Mask only the named top-level payload claims inside each verified JWT and rebuild the token around the modified payload, so the other claims stay readable. When no named claim matches, `onExtractNoMatch` governs the outcome |
| `maskDuplicates` | Boolean, default `false` | Also replace verbatim copies of each masked value elsewhere in the file, such as a secret pasted into a comment. Claude Code matches raw substrings, so reserve it for long, high-entropy secrets. Consulted only when `extract` or `decode` is set |
| `injectHosts` | array of strings, each a host that `sandbox.network.allowedDomains` also allows | Narrow the hosts where the sandbox proxy substitutes the real value. Set it on each entry, because otherwise the real value can go to any allowed host. Matching ignores ports |

This masks the `oauth_token` value and its copies in the `gh` hosts file, and makes the file unreadable if the pattern matches nothing:

```json settings.json theme={null}
{
  "sandbox": {
    "credentials": {
      "files": [
        {
          "path": "~/.config/gh/hosts.yml",
          "mode": "mask",
          "extract": "oauth_token:\\s*(\\S+)",
          "maskDuplicates": true,
          "onExtractNoMatch": "deny",
          "injectHosts": ["api.github.com"]
        }
      ]
    }
  }
}
```

### `sandbox.credentials.envVars`

Deny or mask environment variables for sandboxed commands. With `"mode": "deny"`, Claude Code removes the variable from the environment it starts sandboxed commands with. With `"mode": "mask"`, it sets the variable to a per-session sentinel value there. The sandbox proxy substitutes the real value on outbound requests, so tools such as `gh` and `npm` keep authenticating.

* **Scope**: `Any file`. Claude Code drops `mask` entries from project `.claude/settings.json` and local `.claude/settings.local.json`.
* **Type**: array of objects, each with `name` and a `mode` of `"deny"` or `"mask"`, plus the optional mask fields for environment variables
* **Default**: unset, so no environment variables are protected

This denies the `NPM_TOKEN` variable and masks `GITHUB_TOKEN`, substituting the real value on requests to `api.github.com`:

```json settings.json theme={null}
{
  "sandbox": {
    "credentials": {
      "envVars": [
        { "name": "NPM_TOKEN", "mode": "deny" },
        { "name": "GITHUB_TOKEN", "mode": "mask", "injectHosts": ["api.github.com"] }
      ]
    },
    "network": {
      "tlsTerminate": {},
      "allowedDomains": ["api.github.com"]
    }
  }
}
```

The `name` must start with a letter or underscore and contain only letters, digits, and underscores. Claude Code merges the arrays from every settings scope the session loads, and applies `deny` when the same variable appears with both modes.

`mask` substitution runs only through the sandbox proxy, so set `sandbox.network.tlsTerminate`, or `allowPlaintextInject` for plain-HTTP test networks. Claude Code accepts but ignores the `mask` fields on a `deny` entry.

#### Mask fields for environment variables

A `mask` entry accepts these optional fields. Without `extract` or `decode`, Claude Code replaces the entire value with one sentinel. `extract` and `decode` can't be combined on the same entry.

| Field | Type | What it does |
| :- | :- | :- |
| `extract` | string, a regular expression with at least one capturing group | Mask only the text captured by group 1 of each match, such as the password inside a `DATABASE_URL` connection string, so the rest of the value stays parseable |
| `onExtractNoMatch` | `"warn"`, `"deny"`, or `"error"`; default `"warn"`. On an entry with `decode`, only `"warn"` is accepted | What happens when `extract` matches nothing. `warn` passes the variable through unmasked, `deny` removes it from the environment sandboxed commands start with, and `error` stops sandbox setup until you fix the configuration |
| `decode` | the string `"jwt"` | Verify the whole value is a JWT and replace it with a structurally valid fake token that code can still decode. The proxy substitutes the whole real token on egress. A value that doesn't verify passes through unmasked with a warning |
| `maskClaims` | array of strings, at least one claim name; requires `decode` | Mask only the named top-level payload claims inside the decoded JWT and rebuild the token around the modified payload, so the other claims stay readable. When no named claim matches, the variable passes through unmasked with a warning |
| `injectHosts` | array of strings, each a host that `sandbox.network.allowedDomains` also allows | List the hosts where the sandbox proxy substitutes the real value. For most variables with no `injectHosts`, the proxy can substitute the real value on requests to any allowed host, so set it on each entry. Matching ignores ports. Write an IPv6 destination as the bare compressed address, such as `"::1"`, without brackets |

This masks only the password inside `DATABASE_URL`, unsets the variable if the pattern matches nothing, and masks a JWT in `SERVICE_JWT` while leaving every claim except `api_key` readable:

```json settings.json theme={null}
{
  "sandbox": {
    "credentials": {
      "envVars": [
        {
          "name": "DATABASE_URL",
          "mode": "mask",
          "extract": "://[^:]+:([^@]+)@",
          "onExtractNoMatch": "deny"
        },
        {
          "name": "SERVICE_JWT",
          "mode": "mask",
          "decode": "jwt",
          "maskClaims": ["api_key"]
        }
      ]
    }
  }
}
```

### `sandbox.credentials.allowPlaintextInject`

Allow `mask` substitution on plain HTTP requests as well as TLS-terminated HTTPS. On plain HTTP the upstream identity is unverified and the credential travels in cleartext, so leave this off outside trusted test networks.

* **Scope**: `User or managed`
* **Type**: Boolean
  * `true`: Claude Code allows `mask` substitution on plain HTTP requests as well as TLS-terminated HTTPS
  * `false`: Claude Code allows `mask` substitution only on TLS-terminated HTTPS
* **Default**: `false`

```json settings.json theme={null}
{
  "sandbox": {
    "credentials": {
      "allowPlaintextInject": true
    }
  }
}
```

### `sandbox.credentials.awsPairs`

Group masked environment variables that form one AWS credential, so the sandbox proxy can re-sign SigV4 requests. If you mask only the secret key, requests fail at AWS. Claude Code links the conventional `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, and `AWS_SESSION_TOKEN` trio automatically when you mask their whole values, so you need this key only for other names.

* **Scope**: `User or managed`
* **Type**: array of objects, each with `accessKeyIdVar`, `secretAccessKeyVar`, and optionally `sessionTokenVar`, naming `sandbox.credentials.envVars` entries
* **Default**: unset, so only the conventional trio is paired

This links three custom-named variables into one AWS credential for re-signing:

```json settings.json theme={null}
{
  "sandbox": {
    "credentials": {
      "awsPairs": [
        {
          "accessKeyIdVar": "MY_KEY_ID",
          "secretAccessKeyVar": "MY_SECRET_KEY",
          "sessionTokenVar": "MY_SESSION_TOKEN"
        }
      ]
    }
  }
}
```

Each named variable must be a whole-value `mask` entry in `sandbox.credentials.envVars`, without `extract` or `decode`, and can fill only one slot across all pairs. These rules also apply:

* The proxy can re-sign requests on the hosts listed in the access key ID entry's `injectHosts`
* For AWS STS and IAM, the proxy re-signs only `GetCallerIdentity` calls unless that `injectHosts` list has the host's exact name, such as `sts.us-east-1.amazonaws.com`. Other calls can return credentials the sandbox can't mask. Setting the list replaces the default, so keep the key's other hosts in it
* When `sessionTokenVar` is set, the proxy sends the real token as `x-amz-security-token` on re-signed requests
* Naming any of the conventional variables in a pair replaces the automatic pairing

### `sandbox.credentials.sigv4`

Choose what the sandbox proxy does with three AWS request forms it can't re-sign: `streaming` for aws-chunked streaming uploads, `presigned` for presigned URLs, and `sigv4a` for SigV4A asymmetric signatures. This applies only to requests signed with a masked pair's placeholder access key ID.

* **Scope**: `User or managed`
* **Type**: object with `streaming`, `presigned`, and `sigv4a`, each one of:
  * `"deny"`: the proxy fails the request
  * `"passthrough"`: the proxy forwards the request signed with the masked placeholder, so the tool receives AWS's own rejection
* **Default**: unset, so every form is `"deny"`

This forwards streaming uploads instead of failing them at the proxy:

```json settings.json theme={null}
{
  "sandbox": {
    "credentials": {
      "sigv4": {
        "streaming": "passthrough"
      }
    }
  }
}
```

### `sandbox.network`

Control which hosts, ports, and sockets sandboxed commands can reach. The sandbox routes outbound traffic through a proxy that applies these lists; see [how new hosts get approved](/docs/en/sandbox-reference).

* **Scope**: `Any file`. `strictAllowlist`, `allowManagedDomainsOnly`, and `tlsTerminate` are read from fewer sources, as their entries say.
* **Type**: object with the sub-keys below
* **Default**: unset, so no domains are pre-allowed and your permission mode decides [what happens to each new host](/docs/en/sandbox-reference)

This pre-allows GitHub and npm, blocks `uploads.github.com`, and lets commands bind to localhost:

```json settings.json theme={null}
{
  "sandbox": {
    "network": {
      "allowedDomains": ["github.com", "*.npmjs.org"],
      "deniedDomains": ["uploads.github.com"],
      "allowLocalBinding": true
    }
  }
}
```

Claude Code merges the array sub-keys across settings scopes, so a project can add domains to your user list unless Claude Code [ignores repository entries](/docs/en/sandbox-admin-config). Claude Code adds `WebFetch(domain:...)` allow and deny [permission rules](/docs/en/sandbox-reference) in your settings to the domain lists.

### `sandbox.network.allowUnixSockets`

List the Unix socket paths sandboxed commands can connect to on macOS. Claude Code ignores this list on Linux and WSL2, where the seccomp filter can't inspect socket paths; use `allowAllUnixSockets` there instead.

* **Scope**: `Any file`, with [limits on project and local settings](/docs/en/sandbox-admin-config)
* **Type**: array of strings, each a socket path
* **Default**: unset, so the macOS sandbox blocks every Unix socket

```json settings.json theme={null}
{
  "sandbox": {
    "network": {
      "allowUnixSockets": ["~/.ssh-agent.sock"]
    }
  }
}
```

A socket path can grant broad access: allowing `/var/run/docker.sock`, for example, lets a sandboxed command control the Docker daemon.

### `sandbox.network.allowAllUnixSockets`

Let sandboxed commands connect to every Unix socket, including the Docker socket, which can give control of the host. On Linux and WSL2, the sandbox's seccomp filter blocks `socket(AF_UNIX, ...)` calls, so use this key to permit Unix sockets there.

* **Scope**: `Any file`, with [limits on project and local settings](/docs/en/sandbox-admin-config)
* **Type**: Boolean
  * `true`: sandboxed commands can connect to every Unix socket. On Linux and WSL2 they can also connect to VM sockets, the `AF_VSOCK` address family
  * `false`: the sandbox blocks Unix-socket connections: on macOS except the paths in `allowUnixSockets`, and on Linux and WSL2 through the seccomp filter
* **Default**: `false`

```json settings.json theme={null}
{
  "sandbox": {
    "network": {
      "allowAllUnixSockets": true
    }
  }
}
```

On WSL2, `true` also reopens the interop socket that launches Windows binaries such as `cmd.exe` and `powershell.exe`.

### `sandbox.network.allowLocalBinding`

Let sandboxed commands on macOS listen on network ports, for example to start a dev server, and connect to any port on localhost. A command that listens on a non-loopback address accepts connections from other machines. A localhost service with no authentication, such as a debugger, can act for the command outside the sandbox.

The key has no effect on Linux and WSL2, where each sandboxed command has its own loopback interface. To reach a server on the host from Linux or WSL2, see [A sandboxed command can't reach a server on localhost](/docs/en/sandbox-troubleshooting).

* **Scope**: `Any file`, with [limits on project and local settings](/docs/en/sandbox-admin-config)
* **Type**: Boolean
  * `true`: sandboxed commands on macOS can listen on any local address and connect to any port on localhost
  * `false`: sandboxed commands on macOS can't listen on a port or connect directly to servers on localhost
* **Default**: `false`

```json settings.json theme={null}
{
  "sandbox": {
    "network": {
      "allowLocalBinding": true
    }
  }
}
```

### `sandbox.network.allowMachLookup`

List additional XPC and Mach service names the macOS sandbox may look up. Tools that communicate over XPC, such as the iOS Simulator or Playwright, need their services listed here. Sandboxed commands can reach outside the sandbox to each service that you list, and the sandbox doesn't confine what those services do for those commands.

* **Scope**: `Any file`, with [limits on project and local settings](/docs/en/sandbox-admin-config)
* **Type**: array of strings, each a service name; a single trailing `*` matches a prefix, and `"*"` alone matches every service
* **Default**: unset

This allows every service under the `com.apple.CoreSimulator.` prefix:

```json settings.json theme={null}
{
  "sandbox": {
    "network": {
      "allowMachLookup": ["com.apple.CoreSimulator.*"]
    }
  }
}
```

### `sandbox.network.allowedDomains`

Pre-allow domains for outbound traffic from sandboxed commands, so the sandbox doesn't prompt for them. Wildcards such as `*.example.com` match subdomains, and an optional `:port` suffix limits an entry to one port. An entry without a port matches every port, so a portless `localhost` or IP entry matches every service there.

A domain entry without a wildcard matches only the exact host it names, so `bitbucket.org` doesn't match `ssh.bitbucket.org`, Bitbucket Cloud's SSH host. To match a domain and its subdomains, list both `example.com` and `*.example.com`. A `*` inside or at the end of a name, as in `example.*`, matches nothing.

* **Scope**: `Any file`, with [limits on project and local settings](/docs/en/sandbox-admin-config). Only managed settings when `allowManagedDomainsOnly` is set.
* **Type**: array of strings, each a domain, wildcard pattern, or IP literal, with an optional `:port` suffix
* **Default**: unset, so your permission mode decides [what happens to each new host](/docs/en/sandbox-reference)

This pre-allows GitHub on every port, every npm subdomain, and one API host on port 443 only:

```json settings.json theme={null}
{
  "sandbox": {
    "network": {
      "allowedDomains": ["github.com", "*.npmjs.org", "api.example.com:443"]
    }
  }
}
```

Write IPv6 literals bracketed, with an optional port: `"[::1]"` allows every port and `"[::1]:443"` one port. If `claude doctor` reports `Sandbox network domain entries have unreliable spellings`, apply the fix it prints.

### `sandbox.network.deniedDomains`

Block domains for outbound traffic from sandboxed commands, using the same wildcard, port, and IPv6 syntax as `allowedDomains`. A denied domain stays blocked even when an `allowedDomains` entry matches it too. A domain entry without a wildcard blocks only the exact host it names, so `bitbucket.org` doesn't block `ssh.bitbucket.org`, Bitbucket Cloud's SSH host. To block both and every other subdomain, list `bitbucket.org` and `*.bitbucket.org`.

* **Scope**: `Any file`
* **Type**: array of strings, each a domain, wildcard pattern, or IP literal, with an optional `:port` suffix
* **Default**: unset

```json settings.json theme={null}
{
  "sandbox": {
    "network": {
      "deniedDomains": ["sensitive.cloud.example.com"]
    }
  }
}
```

Claude Code merges this list from every settings source the session loads even when `allowManagedDomainsOnly` is set.

An entry written with the trailing dot that marks a fully qualified domain name, such as `example.com.`, blocks the same connections as `example.com`.

### `sandbox.network.strictAllowlist`

Deny sandboxed commands access to hosts outside the allowlist instead of prompting for approval. The allowlist is `allowedDomains` plus domains from `WebFetch(domain:...)` allow rules in your settings, or only the managed settings entries when `allowManagedDomainsOnly` is set. With this key on, Claude Code ignores a repository's allowlist entries and auto mode's [per-command allowed domains](/docs/en/sandbox-reference).

* **Scope**: `User or managed`, and `--settings`. A repository can't turn it on or off.
* **Type**: Boolean
  * `true`: Claude Code denies sandboxed commands access to hosts outside the allowlist
  * `false`: Claude Code allows, asks you about, or refuses a host outside the allowlist [by permission mode](/docs/en/sandbox-reference), unless a setting such as `allowManagedDomainsOnly` refuses it first
* **Default**: `false`

```json settings.json theme={null}
{
  "sandbox": {
    "network": {
      "strictAllowlist": true
    }
  }
}
```

In-process tools such as `WebFetch` still follow their [permission rules](/docs/en/sandbox-reference). When any of the honored sources sets the `strictAllowlist` key to `true`, it stays on.

### `sandbox.network.allowManagedDomainsOnly`

Lock the network allowlist to what managed settings define. The sandbox then honors only managed allow entries, such as `allowedDomains` and `WebFetch(domain:...)` allow rules, and blocks a non-allowed domain automatically.

By default, the `WebFetch` tool doesn't read this key, so its own [permission rules](/docs/en/permissions) still apply.

* **Scope**: `Managed`
* **Type**: Boolean
  * `true`: the sandbox honors only managed allow entries and blocks a non-allowed domain automatically
  * `false`: domains from other settings files can merge into the allowlist
* **Default**: `false`

This locks the allowlist to GitHub and npm and ignores any domains developers add:

```json managed-settings.json theme={null}
{
  "sandbox": {
    "network": {
      "allowManagedDomainsOnly": true,
      "allowedDomains": ["github.com", "*.npmjs.org"]
    }
  }
}
```

While the key is `true`, Claude Code ignores [some repository settings](/docs/en/sandbox-admin-config) and auto mode's [per-command allowed domains](/docs/en/sandbox-reference), and only managed settings can set a proxy port.

Denied domains still merge from every source the session loads. See [Limit which sandbox settings developers can change](/docs/en/sandbox-admin-config).

### `sandbox.network.httpProxyPort`

Point the sandbox at your own HTTP proxy instead of the one Claude Code runs. Organizations do this to inspect HTTPS traffic, apply their own filtering rules, or log requests. Your proxy takes over filtering, and Claude Code stops applying its domain lists and network prompts to traffic sent there. When unset, Claude Code starts its own proxy for HTTP traffic.

* **Scope**: `Any file`. Only managed settings when `allowManagedDomainsOnly` is set. Claude Code ignores a port in project and local settings in these cases:
  * The [`allowUnsandboxedCommands`](/docs/en/sandbox-admin-config) key is `false` in managed settings, or in `--settings` unless managed settings set it to `true`
  * The `strictAllowlist` key is on
  * Managed settings or `--settings` deny a domain
* **Type**: number, a local TCP port
* **Default**: unset, so Claude Code runs its own proxy

```json settings.json theme={null}
{
  "sandbox": {
    "network": {
      "httpProxyPort": 8080
    }
  }
}
```

Set `socksProxyPort` too if your proxy should carry SOCKS traffic. Otherwise commands can use the built-in proxy for SOCKS traffic. If your network requires a corporate proxy, configure your proxy to forward to it.

For a proxy on another machine, set [`HTTPS_PROXY`](/docs/en/network-config) instead.

### `sandbox.network.socksProxyPort`

Point the sandbox at your own SOCKS5 proxy instead of the one Claude Code runs. Your proxy takes over filtering, and Claude Code stops applying its domain lists and network prompts to traffic sent there. When unset, Claude Code starts its own proxy for SOCKS traffic.

* **Scope**: `Any file`, with the same limits as `httpProxyPort`
* **Type**: number, a local TCP port
* **Default**: unset, so Claude Code runs its own proxy

```json settings.json theme={null}
{
  "sandbox": {
    "network": {
      "socksProxyPort": 8081
    }
  }
}
```

### `sandbox.network.tlsTerminate`

Make the sandbox proxy terminate TLS so it can read the contents of HTTPS requests. This is experimental, and `mask` credential substitution requires it. TLS termination doesn't add content filtering. Set `{}` to generate an ephemeral certificate authority for the session, or set `caCertPath` and `caKeyPath` to use your own.

* **Scope**: `User or managed`. A repository can't switch it on or supply a certificate authority.
* **Type**: object with optional `caCertPath` and `caKeyPath` strings, each a file path
* **Default**: unset, so the proxy doesn't terminate or inspect TLS

```json settings.json theme={null}
{
  "sandbox": {
    "network": {
      "tlsTerminate": {}
    }
  }
}
```

When more than one honored source sets it, Claude Code uses the value from the highest-precedence source: managed settings, then the `--settings` flag, then user settings.

## Memory and context

Control what Claude Code loads into context, how it compacts, and where it keeps memory and plans. See [Manage context](/docs/en/context-window) and [Memory](/docs/en/memory).

### `autoCompactEnabled`

Have Claude Code [compact the conversation automatically](/docs/en/context-window) when context approaches the auto-compact window (section: autoCompactWindow). Appears in `/config` as **Auto-compact**, and toggling it there writes this key to your user settings.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: Claude Code compacts the conversation automatically when context approaches the auto-compact window
  * `false`: Claude Code doesn't compact automatically
* **Default**: `true`
* **Per-session overrides**: [`DISABLE_AUTO_COMPACT`](/docs/en/env-vars) turns auto-compact off for one session; whichever of the two turns it off, the other can't turn it back on

```json settings.json theme={null}
{
  "autoCompactEnabled": false
}
```

The manual `/compact` command keeps working while auto-compact is off. If you turn auto-compact off, idle compaction (section: idleCompaction) turns off too.

### `autoCompactWindow`

Set how full the context window gets before Claude Code [compacts automatically](/docs/en/context-window).

* **Scope**: `Any file`
* **Type**: number of tokens, at least `100000`. Claude Code caps the value at your model's context window; the [models overview](https://platform.claude.com/docs/en/about-claude/models/overview) lists each model's window
* **Default**: unset, so Claude Code picks a [window tuned for your model](/docs/en/model-config)
* **Per-session overrides**: a size you pass to [`--autocompact`](/docs/en/cli-reference) takes precedence over this key for one session, and [`CLAUDE_CODE_AUTO_COMPACT_WINDOW`](/docs/en/env-vars) takes precedence over both unless Claude Code [ignores the variable's value](/docs/en/model-config)

```json settings.json theme={null}
{
  "autoCompactWindow": 500000
}
```

The [`/autocompact`](/docs/en/commands) command saves a window for the current model under `modelSettings`, which takes precedence over this key in the same file for that model. [Set the auto-compact window](/docs/en/model-config) covers how the command, flag, variable, and setting interact.

To change the current model's window from a terminal session, you can also run `/config` and pick a size in the **Auto-compact window** row. Claude Code saves your choice for that model under `modelSettings`. The row requires Claude Code v2.1.334 or later.

### `autoMemoryDirectory`

Store [auto memory](/docs/en/memory) in a directory of your choice instead of the per-project default.

* **Scope**: `Any file`
* **Type**: string, an absolute or `~/`-prefixed directory path
* **Default**: unset, so Claude Code uses `~/.claude/projects/<project>/memory/`

```json settings.json theme={null}
{
  "autoMemoryDirectory": "~/my-memory-dir"
}
```

From project or local settings, Claude Code honors this key under the same [workspace trust rule as hooks](/docs/en/permissions), since a cloned repository can supply those files.

### `autoMemoryEnabled`

Turn [auto memory](/docs/en/memory) on or off. When `false`, Claude doesn't read from or write to the auto memory directory. You can also toggle it with `/memory` during a session, which writes this key to your user settings.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: the same as unset; auto memory stays on unless something that outranks this key turns it off for the session, such as `--bare`, safe mode, or `CLAUDE_CODE_DISABLE_AUTO_MEMORY`
  * `false`: Claude doesn't read from or write to the auto memory directory
* **Default**: `true`
* **Per-session overrides**: [`CLAUDE_CODE_DISABLE_AUTO_MEMORY`](/docs/en/env-vars) takes precedence over this key for one session, in either direction

```json settings.json theme={null}
{
  "autoMemoryEnabled": false
}
```

### `bashOutputMaxChars`

Set how many characters of a successful Bash or PowerShell command's [output Claude receives inline](/docs/en/tools-reference). When output passes the limit, Claude Code saves it to a file and Claude receives a short preview plus the file's path. Raise the limit when command output, such as a verbose build or a full test-suite log, routinely overflows the default and you want Claude to read it without opening the file. Requires Claude Code v2.1.261 or later.

* **Scope**: `Any file`
* **Type**: number of characters, a positive integer. Claude Code clamps the value into the range `4000` to `128000`
* **Default**: unset, so Claude receives up to 30,000 characters inline

```json settings.json theme={null}
{
  "bashOutputMaxChars": 100000
}
```

When you set this key, Claude Code ignores the [`BASH_MAX_OUTPUT_LENGTH`](/docs/en/env-vars) environment variable.

### `claudeMd`

Inject CLAUDE.md-style instructions as organization-managed memory without deploying a separate file. Claude Code loads the text as a managed memory entry ahead of user and project CLAUDE.md files.

* **Scope**: `Managed`
* **Type**: string, the text of a CLAUDE.md file; write it as you would the file, Markdown included, with line breaks as `\n`
* **Default**: unset

This example deploys two rules as a short Markdown list:

```json managed-settings.json theme={null}
{
  "claudeMd": "# Engineering rules\n\n- Always run make lint before committing.\n- Never push directly to main."
}
```

See [Deploy organization-wide CLAUDE.md](/docs/en/memory).

### `claudeMdExcludes`

Skip specific `CLAUDE.md` files when Claude Code loads [memory](/docs/en/memory). In a large monorepo, use it to skip CLAUDE.md files from other teams that aren't relevant to your work; [Exclude irrelevant CLAUDE.md files](/docs/en/large-codebases) in the large-codebases guide walks through that case. Patterns match against absolute file paths.

* **Scope**: `Any file`
* **Type**: array of strings, each a glob pattern or absolute path
* **Default**: unset, so Claude Code loads every CLAUDE.md it finds

```json settings.json theme={null}
{
  "claudeMdExcludes": ["**/vendor/**/CLAUDE.md"]
}
```

Exclusions apply only to user, project, and local memory files; managed policy CLAUDE.md files can't be excluded.

### `env`

Set environment variables for every session and for the subprocesses Claude Code starts from it. Most variables in the [environment variables reference](/docs/en/env-vars) can go here, which is how you apply one to every session or roll it out to your team. Project and local settings can't set some of them (section: Variables Claude Code ignores in env).

* **Scope**: `Any file`
* **Type**: object mapping variable names to string values
* **Default**: unset

This example turns off automatic compaction and routes API requests through a proxy:

```json settings.json theme={null}
{
  "env": {
    "DISABLE_AUTO_COMPACT": "1",
    "ANTHROPIC_BASE_URL": "https://proxy.example.com"
  }
}
```

#### How `env` values interact with your shell

* A value here overwrites the same variable exported in your shell, and when more than one settings file sets a variable, the [highest-precedence](/docs/en/settings) one applies. Variables Claude Code ignores in `env` lists the exceptions.
* When the Claude Desktop app or a [self-hosted environment](/docs/en/self-hosted-environments) runner starts the session, the launch environment it builds takes precedence instead. Claude Code ignores an `env` value from a settings file for most variables that environment already sets. The [debug log](/docs/en/debug-your-config) can name an ignored variable.

  Managed settings from an [admin source](/docs/en/managed-settings) override the launch environment of local Code tab sessions for some TLS trust variables such as `CLAUDE_CODE_CERT_STORE`, `NODE_EXTRA_CA_CERTS`, and `NODE_TLS_REJECT_UNAUTHORIZED`. Requires Claude Code v2.1.314 or later.
* To cancel a shell export, set the variable to `""`. Claude Code treats an empty value as unset for provider selection, and subprocesses inherit the empty value.
* `NO_COLOR` and `FORCE_COLOR` set here reach only subprocesses. To change Claude Code's own interface colors, set them in your shell before launching `claude`.
* Values here are plain text in the settings file and reach every subprocess Claude Code starts. For an OTLP bearer token that rotates, use `otelHeadersHelper`; for API credentials, use `apiKeyHelper`.

#### When Claude Code applies `env` values

* From user settings and managed settings: at startup, and again in a running local session when a saved change alters the merged `env`.
* From `--settings`: at startup.
* From project and local settings: after you trust the workspace, or at startup in `-p` mode, which skips the trust dialog. A running [local session](/docs/en/glossary) reapplies the values when a saved change alters the merged `env`.
* Variables Claude Code classifies as safe, such as model selection, timeouts and limits, and feature toggles: at startup from every settings file, apart from the variables project and local settings can't set (section: Variables Claude Code ignores in env).
* After you [move the session with `/cd`](/docs/en/permissions) on v2.1.246 or later: the new directory's project and local `env` values, on top of the previous directory's.

#### Variables Claude Code ignores in `env`

* Project and local settings can't set variables that a checked-out repository shouldn't control; set those in your shell, user settings, or managed settings instead. Claude Code drops each one, apart from a few values that turn telemetry off, and logs a warning you can see with `claude --debug`. They include:

  * Variables that choose where Claude Code stores or writes its own files: `CLAUDE_CONFIG_DIR`, `CLAUDE_CODE_TMPDIR`, and the operating-system directory variables such as `HOME`, `TMPDIR`, `TMP`, `TEMP`, and the `XDG_*` family.
  * Windows variables that pick the programs and machine-wide configuration for the processes Claude Code starts, such as `SystemRoot`, `ComSpec`, `ProgramData`, `LOCALAPPDATA`, `PATHEXT`, `PSModulePath`, and the `ProgramFiles` family.
  * Variables that export session content: [`OTEL_LOG_RAW_API_BODIES`](/docs/en/env-vars) and the detailed beta tracing pair `ENABLE_BETA_TRACING_DETAILED` and `BETA_TRACING_ENDPOINT`.
  * The [OpenTelemetry exporter](/docs/en/monitoring-usage) variables that turn telemetry on, choose where it goes, or choose what content it captures:

    * `CLAUDE_CODE_ENABLE_TELEMETRY`, plus the enhanced telemetry beta pair `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA` and `ENABLE_ENHANCED_TELEMETRY_BETA`
    * The exporter selectors `OTEL_LOGS_EXPORTER`, `OTEL_METRICS_EXPORTER`, and `OTEL_TRACES_EXPORTER`
    * The content variables `OTEL_LOG_USER_PROMPTS`, `OTEL_LOG_ASSISTANT_RESPONSES`, `OTEL_LOG_TOOL_CONTENT`, and `OTEL_LOG_TOOL_DETAILS`
    * `OTEL_EXPORTER_OTLP_*` variables whose names end in `_ENDPOINT`, `_HEADERS`, `_PROTOCOL`, `_CERTIFICATE`, `_CLIENT_KEY`, or `_INSECURE`, in the generic and per-signal forms, such as `OTEL_EXPORTER_OTLP_ENDPOINT` and `OTEL_EXPORTER_OTLP_METRICS_HEADERS`
    * `OTEL_EXPORTER_PROMETHEUS_HOST` and `OTEL_EXPORTER_PROMETHEUS_PORT`
    * `OTEL_RESOURCE_INCLUDE_HOST`, which [adds the machine's name and ID](/docs/en/monitoring-usage)

    Only these values still apply from project and local settings, because they turn something off: `none` for the three exporter selectors, and an off value such as `0` for `OTEL_LOG_USER_PROMPTS`, `OTEL_LOG_TOOL_CONTENT`, and `OTEL_LOG_TOOL_DETAILS`. Such a value overrides the same variable in your user settings, but not one that the environment you start Claude Code from, a `--settings` file, or managed settings sets.

    When a project or local settings file sets a variable in this group, a local interactive session shows a notice at startup. Run `/status` or `claude doctor` to see which ones Claude Code ignored and which turned telemetry off; both list names, never values. A non-interactive run with `-p` or an Agent SDK session shows no notice, so check that your collector still receives data after you upgrade. If it doesn't, set the variables in your user settings, managed settings, the job's environment, or a file you pass with `--settings`.

    Ignoring this group in project and local settings requires Claude Code v2.1.282 or later.
  * Variables that change how Claude Code starts or syncs, such as `CLAUDE_CODE_PROCESS_WRAPPER`, `CLAUDE_CODE_SYNC_SKILLS`, `CLAUDE_CODE_SYNC_PLUGINS`, `CLAUDE_CODE_PLUGIN_CACHE_DIR`, and `CLAUDE_CODE_PLUGIN_SEED_DIR`.
  * Variables that set your claude.ai sign-in, such as [`CLAUDE_CODE_OAUTH_TOKEN`, `CLAUDE_CODE_OAUTH_REFRESH_TOKEN`, and `CLAUDE_CODE_OAUTH_SCOPES`](/docs/en/env-vars).
  * The [screen reader mode](/docs/en/accessibility) variable `CLAUDE_AX_SCREEN_READER` and the other variables whose names start with `CLAUDE_AX_`, such as [`CLAUDE_AX_STARTUP_QUIET_MS`](/docs/en/env-vars).
  * [`CLAUDE_CODE_USER_DIALOG_TIMEOUT_MS`](/docs/en/env-vars), which sets the timer on an unanswered dialog.
  * [`CLAUDE_CODE_DISABLE_ATTACHMENTS`](/docs/en/env-vars), which turns off attachment processing.
  * [`CLAUDE_CODE_DISABLE_FILE_MENTIONS`](/docs/en/env-vars), which stops Claude Code from expanding `@` mentions of files and directories.

  Before v2.1.251, project and local settings could also set the variables in this list that choose where Claude Code writes its files or that export session content, except `HOME` and `XDG_CONFIG_HOME`. Before v2.1.290, they could also set the dialog timer variables and `CLAUDE_CODE_DISABLE_ATTACHMENTS`.
* You can turn on [Code Mode](/docs/en/code-mode) with [`CLAUDE_CODE_EXPERIMENTAL_CODE_MODE`](/docs/en/env-vars) from your shell, user settings, or a `--settings` file, and not from managed, project, or local settings. With a `0` in any of the first three or in managed settings, Code Mode stays off whatever you set elsewhere. When managed settings contain a `1`, set your own `1` in user settings, because a `1` in your shell is ignored
* Identity variables that Claude Code's hosting environments own, such as `CLAUDE_CODE_REMOTE` and `CLAUDE_CODE_ACCOUNT_UUID`, are ignored from every file.
* [`CLAUDE_CODE_MESSAGING_SOCKET` and `CLAUDE_CODE_MESSAGING_TOKEN`](/docs/en/env-vars), which Claude Code exports itself, are ignored from every file. Ignoring the socket variable requires Claude Code v2.1.224 or later, and ignoring the token requires v2.1.228 or later.
* [`CLAUDE_CODE_PROJECT_DIR_NAME`](/docs/en/sessions), which Claude Code reads from the launch environment only, is ignored from every file; requires v2.1.234 or later.
* [`CLAUDE_CODE_RESTRICTED`](/docs/en/env-vars), which Claude Code reads from the launch environment only, is ignored from every file.
* [`CLAUDE_CODE_ATTRIBUTION_PROJECT`](/docs/en/env-vars), which Claude Code reads from the launch environment only, is ignored from every file; requires Claude Code v2.1.305 or later. To name a Project in a settings file, use `attributionProject`.
* [`CLAUDE_CODE_DISABLE_POWERSHELL_CMD_RM_DENY`](/docs/en/env-vars), which Claude Code reads from the launch environment only, is ignored from every file. The variable requires Claude Code v2.1.283 or later.
* [`CLAUDE_CODE_DISABLE_DANGEROUS_RM_TIMEOUT`, `CLAUDE_CODE_DISABLE_SUBSTITUTION_RM_PROMPT`, `CLAUDE_CODE_DISABLE_INLINE_SHELL_RM_PROMPT`, `CLAUDE_CODE_STRICT_INLINE_SHELL_RM_PROMPT`, `CLAUDE_CODE_DISABLE_MOUNTED_DRIVE_RM_PROMPT`, `CLAUDE_CODE_DISABLE_ULTRAREVIEW_TRUST_CHECK`, and `CLAUDE_CODE_DISABLE_UNCHECKED_ACTIONS_ERROR`](/docs/en/env-vars), which Claude Code reads from the launch environment only, are ignored from every file.
* [`CLAUDE_CODE_EVEN_MORE_DANGEROUSLY_SKIP_PERMISSIONS`](/docs/en/env-vars), which Claude Code reads from the launch environment only, is ignored from every file.
* [`CLAUDE_CODE_WARN_DISK_FREE_GIB` and `CLAUDE_CODE_WARN_MEMORY_FREE_GIB`](/docs/en/env-vars), which Claude Code reads from the launch environment only, are ignored from every file. The variables require Claude Code v2.1.304 or later.

### `fileCheckpointingEnabled`

Have Claude Code snapshot the files Claude edits so [`/rewind`](/docs/en/checkpointing) can restore them. Appears in `/config` as **Rewind code (checkpoints)**, and toggling it there writes this key to your user settings.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: Claude Code snapshots the files Claude edits so `/rewind` can restore them
  * `false`: in an interactive terminal session, Claude Code doesn't snapshot files, so `/rewind` can't restore them
* **Default**: `true`
* **Per-session overrides**: [`CLAUDE_CODE_DISABLE_FILE_CHECKPOINTING`](/docs/en/env-vars) turns checkpointing off for one session; whichever of the two turns it off, the other can't turn it back on

```json settings.json theme={null}
{
  "fileCheckpointingEnabled": false
}
```

In a `-p` run or an Agent SDK session, Claude Code ignores this key unless your organization's [managed settings](/docs/en/managed-settings) set it to `false`, and then checkpointing stays off. That exception requires Claude Code v2.1.331 or later. Without that `false`, turn checkpointing on with the SDK's `enableFileCheckpointing` option, or with `CLAUDE_CODE_ENABLE_SDK_FILE_CHECKPOINTING=true` in a bare `-p` run. See [File checkpointing in the Agent SDK](/docs/en/agent-sdk/file-checkpointing).

To stop snapshots in the VS Code extension's chat panel or the desktop app's Code tab, use `CLAUDE_CODE_DISABLE_FILE_CHECKPOINTING` instead of this key. The variable also stops them in the terminal.

Add the variable to the `env` block of your user settings on the machine where the session runs:

```json ~/.claude/settings.json theme={null}
{
  "env": {
    "CLAUDE_CODE_DISABLE_FILE_CHECKPOINTING": "1"
  }
}
```

### `idleCompaction`

Idle compaction [compacts](/docs/en/context-window) a long conversation that you've stepped away from. Your next message then sends a summary instead of the whole conversation. Once compacted, the conversation shows a notice:

* **Terminal**: a line that starts with `Compacted while idle, before the prompt cache expired`
* **VS Code chat panel (section: Idle compaction in VS Code and the desktop app)**: a notice that includes `a summary written while you were away`
* **Desktop app (section: Idle compaction in VS Code and the desktop app)**: the same notice, inside a row whose label includes `Claude Code notice`. If you don't see that row or its text, switch to the [Verbose view mode](/docs/en/desktop).

Idle compaction is on by default for conversations that meet all of these conditions:

* **Session**: you're in an interactive terminal session, in the VS Code extension's chat panel, or in the desktop app's Code tab when the session runs on your machine or over SSH
* **Auto-compaction**: `autoCompactEnabled` is on. In the VS Code chat panel and the desktop app, `precomputeCompactionEnabled` isn't set to `false`.
* **Prompt cache**: the conversation is on the [one-hour prompt cache TTL](/docs/en/prompt-caching)
* **Size**: the conversation's context has reached the token threshold, which you can change (section: Change the idle compaction threshold) from its default of 200,000
* **Idle time**: about an hour has passed since the last request, and your computer stays awake until then

If you see `Resumed from a summary to save usage`, Claude Code compacted the session you [resumed](/docs/en/sessions).

To turn off idle compaction and the automatic summary on resume, set this key to `false`.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: Claude Code compacts idle conversations that meet the conditions
  * `false`: Claude Code doesn't compact while your session is idle or automatically on resume
* **Default**: `true`
* **Per-session overrides**: [`DISABLE_AUTO_COMPACT`](/docs/en/env-vars) turns idle compaction off along with auto-compaction

```json settings.json theme={null}
{
  "idleCompaction": false
}
```

To turn idle compaction off or on from inside a terminal session, run `/config` and change the **Idle compaction** row. Your choice is saved to your user settings and applies right away. The row requires Claude Code v2.1.302 or later. If you run one of those versions and `/config` doesn't show the row, check for these causes:

* **Another settings source sets the key**: a value in managed settings, the `--settings` flag, or a project or local settings file overrides your user settings. Change the key in that source instead
* **Feature flags are unavailable on a version before v2.1.314**: where Claude Code can't [fetch feature flags from Anthropic](/docs/en/env-vars), idle compaction doesn't run, so there is nothing to turn off

The key requires Claude Code v2.1.290 or later. On an earlier version, which ignores this key, turn off `autoCompactEnabled` to stop idle compaction.

#### Change the idle compaction threshold

Set [`CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS`](/docs/en/env-vars) to the number of tokens a conversation's context must reach before idle compaction applies to it. Use a positive whole number. Values below `100000` are raised to `100000`, the lowest threshold.

At the default, a conversation on a 200K context window auto-compacts before it reaches 200,000 tokens. This example lowers the threshold to 150,000 so that those conversations qualify:

```json settings.json theme={null}
{
  "env": {
    "CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS": "150000"
  }
}
```

#### Idle compaction in VS Code and the desktop app

A notice like this one means Claude Code [replaced your earlier conversation with a summary](/docs/en/context-window) that Claude now works from:

```text theme={null}
Compacted using a summary written while you were away · turn off with "idleCompaction": false in settings.json
```

You don't need to do anything. To turn idle compaction off, set `idleCompaction` to `false` in `~/.claude/settings.json` on the machine or WSL distribution where the session runs, or in another [settings file](/docs/en/settings).

### `plansDirectory`

Choose where Claude Code stores the plan files it writes in [plan mode](/docs/en/permission-modes). Claude Code resolves the path relative to the project root.

* **Scope**: `Any file`
* **Type**: string, a path relative to the project root
* **Default**: unset, so Claude Code uses `~/.claude/plans`

```json settings.json theme={null}
{
  "plansDirectory": "./plans"
}
```

Claude Code stores plans in `~/.claude/plans` instead of the directory you set in cases such as these:

* **Outside the project root**: the path resolves outside the project root, as `"../plans"` does.
* **Backslash on macOS, Linux, and WSL**: the resolved path contains a backslash, as the Windows-style `"docs\\plans"` does. Write `"docs/plans"`, which works on Windows too.

### `precomputeCompactionEnabled`

With precompute compaction, Claude Code can summarize your conversation in the background before your context fills up, so that you wait less when [automatic compaction](/docs/en/context-window) runs. Precompute compaction can run on Pro, Max, Ultra, and Team plans, in interactive terminal sessions, in [background sessions](/docs/en/agent-view), and in the desktop app's [local, SSH, and WSL sessions](/docs/en/desktop). It requires [feature-flag fetching](/docs/en/env-vars).

Each background summary counts toward your usage. To turn precompute compaction off, set `precomputeCompactionEnabled` to `false`. If you see the **Precompute compaction** row in `/config` in a terminal session, you can turn it off there.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: Claude Code can write the summary in the background where precompute compaction is available
  * `false`: Claude Code writes the summary when the conversation compacts. Idle compaction (section: idleCompaction) also turns off in the VS Code extension's chat panel and the desktop app.
* **Default**: unset, so precompute compaction is on for Pro, Max, Ultra, and Team plans in the sessions where it's available. From v2.1.219 until v2.1.283, the default was `false`.

```json settings.json theme={null}
{
  "precomputeCompactionEnabled": false
}
```

### `skillListingBudgetFraction`

Each turn, Claude sees a [listing of your skills](/docs/en/skills) with their descriptions, and Claude Code caps that listing at a share of the context window. When the listing is over the cap, Claude Code keeps every skill's name but drops the descriptions of the least-used skills, so Claude can still invoke those skills but is less likely to choose one on its own. Raise this key to keep more descriptions visible at the cost of more context per turn.

* **Scope**: `Any file`
* **Type**: number, a fraction greater than `0` and at most `1`
* **Default**: `0.01`, which reserves 1% of the context window

```json settings.json theme={null}
{
  "skillListingBudgetFraction": 0.02
}
```

To see how much context the listing uses and which skills contribute most, run `/doctor`.

### `skillListingMaxDescChars`

Each turn, Claude sees a [listing of your skills](/docs/en/skills) that shows each skill's `description` and `when_to_use` text. This key caps how many characters of that text Claude Code shows per skill; longer text is cut at the cap.

* **Scope**: `Any file`
* **Type**: number of characters, a positive integer
* **Default**: `1536`

```json settings.json theme={null}
{
  "skillListingMaxDescChars": 2048
}
```

Raise it to keep long descriptions intact at the cost of more context per turn; lower it to fit more skills under `skillListingBudgetFraction`.

### `taskOutputMaxChars`

> [!WARNING]
>
> Removed in v2.1.277, together with the `TaskOutput` tool it sized. Setting it has no effect on current versions. Claude reads a background task's [output file](/docs/en/tools-reference) with `Read` instead.

Through v2.1.276, you set this key to the number of characters of a [background task's](/docs/en/tools-reference) output that Claude received inline when it read the task with the `TaskOutput` tool.

## Interface and terminal

Change how Claude Code looks and behaves in your terminal: theme, editor mode, status line, spinner, notifications inside the session, and accessibility. See [Terminal configuration](/docs/en/terminal-config).

### `askUserQuestionTimeout`

Let an unanswered [`AskUserQuestion`](/docs/en/tools-reference) dialog auto-continue after a period of idle time, submitting whatever options you had already selected. Set it when you step away and want Claude to continue without you. With the default, questions wait until you answer them. For when the timer pauses or never starts, see [Question auto-continue timeout](/docs/en/tools-reference).

* **Scope**: `User or managed`
* **Type**: string, one of `"60s"`, `"5m"`, `"10m"`, or `"never"`
* **Default**: `"never"`

```json settings.json theme={null}
{
  "askUserQuestionTimeout": "5m"
}
```

Appears in `/config` as **Question auto-continue timeout**, which writes this key to user settings; Claude Code hides the row while managed settings or the `--settings` flag set the key.

### `autoContinueAtUsageLimit`

After a claude.ai usage limit stops your session, wait in the open session and continue the task automatically after the reset. See [Turn automatic continue off](/docs/en/interactive-mode). Requires Claude Code v2.1.234 or later.

* **Scope**: `User or managed`. Read from user settings, `--settings`, and managed settings only. When none of those sets the key, a project or local settings file that sets it turns the feature off rather than being ignored.
* **Type**: Boolean
  * `true`: after a claude.ai usage limit stops your session, Claude Code waits in the open session and continues the task automatically after the reset
  * `false`: Claude Code doesn't start the wait on its own. You can still [start a wait yourself](/docs/en/interactive-mode) from the usage-limit options menu
* **Default**: `true`

```json settings.json theme={null}
{
  "autoContinueAtUsageLimit": false
}
```

Appears in `/config` as **Continue automatically at usage limit**, which writes this key to user settings; Claude Code hides the row while managed settings or the `--settings` flag set the key.

### `autoScrollEnabled`

Follow new output to the bottom of the conversation in [fullscreen rendering](/docs/en/fullscreen).

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: the conversation follows new output to the bottom
  * `false`: you stay where you scrolled while Claude keeps working; permission prompts still appear below the transcript
* **Default**: `true`

```json settings.json theme={null}
{
  "autoScrollEnabled": false
}
```

Appears in `/config` as **Auto-scroll** when fullscreen rendering is on, which writes this key to user settings.

### `axScreenReader`

Render screen-reader friendly output: flat text without decorative borders or animations. Screen-reader mode uses the classic renderer, so the `tui` setting has no effect while it is active; attached [background sessions](/docs/en/agent-view) still render fullscreen.

* **Scope**: `User or managed`. You can also set the key in a file you pass with `--settings`. Claude Code ignores the key in project and local settings, so neither a repository nor your own `.claude/settings.local.json` can turn screen-reader mode on or off.
* **Type**: Boolean
  * `true`: Claude Code renders flat text without decorative borders or animations, using the classic renderer
  * `false`: Claude Code renders normally
* **Default**: unset, so screen-reader mode is off
* **Per-session overrides**: [`--ax-screen-reader`](/docs/en/cli-reference) takes precedence over [`CLAUDE_AX_SCREEN_READER`](/docs/en/env-vars), and both take precedence over this key for one session

```json settings.json theme={null}
{
  "axScreenReader": true
}
```

### `bashEditDiffEnabled`

Choose whether Claude Code records which files changed in a Git repository while a Bash command runs. When it records them, you see their diff in the terminal after the command, and your [PostToolUse Bash hooks](/docs/en/hooks) receive the changed-file list.

A listed file isn't always one the command changed. A change that another program or another Bash call made while the command ran can appear there too.

Set the key to `true` to record them in every permission mode. Requires Claude Code v2.1.269 or later.

* **Scope**: `User or managed`. A `true` counts only from your user settings, JSON passed with `--settings`, or [managed settings](/docs/en/managed-settings), so a `true` in a repository's `.claude/settings.json` or `.claude/settings.local.json` can't turn the recording on. A `false` in either repository file still turns it off unless a [higher-precedence](/docs/en/settings) file sets `true`.
* **Type**: Boolean
* **Default**: unset, so Claude Code records changes in auto mode and `bypassPermissions` mode when it directs Claude to edit files through Bash
* **Per-session overrides**: [`CLAUDE_CODE_BASH_EDIT_DIFF`](/docs/en/env-vars) takes precedence over this key for one session

```json settings.json theme={null}
{
  "bashEditDiffEnabled": true
}
```

### `companyAnnouncements`

Show your organization's announcements to users at startup. If you list more than one, users can see a different entry, picked at random, at each launch after their first.

* **Scope**: `Any file`
* **Type**: array of strings
* **Default**: unset, so no announcement shows

```json settings.json theme={null}
{
  "companyAnnouncements": [
    "Welcome to Acme Corp! Review our code guidelines at docs.example.com"
  ]
}
```

### `defaultShell`

Choose whether Bash or PowerShell runs the shell commands you type with the [`!` prefix](/docs/en/interactive-mode) in the input box, the ones Claude Code runs directly and adds to the session.

`"powershell"` works only while the [PowerShell tool](/docs/en/tools-reference) is on. To turn it on, set `CLAUDE_CODE_USE_POWERSHELL_TOOL=1`.

* **Scope**: `Any file`
* **Type**: string, one of:
  * `"bash"`: Claude Code runs your `!` commands in Bash
  * `"powershell"`: Claude Code runs your `!` commands in PowerShell
* **Default**: `"bash"`, or `"powershell"` on Windows when Bash isn't available

```json settings.json theme={null}
{
  "defaultShell": "powershell"
}
```

If the shell you name isn't available, Claude Code uses the other one: `"powershell"` falls back to Bash when the PowerShell tool is off, and `"bash"` falls back to PowerShell when Bash isn't installed.

### `dialogExpiry`

Set the deadline for dialogs Claude Code [forwards to a remote client](/docs/en/remote-control), such as a Remote Control or SDK host, and for the approval dialog for a [held cross-session message](/docs/en/cross-session-messaging). Requires Claude Code v2.1.224 or later. On Claude Code v2.1.236 or later, the same deadline applies to the mid-session [Fable usage-credits consent prompt](/docs/en/model-config) in some sessions.

When no answer arrives before the deadline, Claude Code cancels the dialog and continues with its no-action default, or ends the turn for the Fable prompt.

* **Scope**: `User or managed`
* **Type**: string, one of `"60s"`, `"5m"`, `"10m"`, or `"never"`, which disables the deadline
* **Default**: `"5m"`
* **Per-session overrides**: [`CLAUDE_CODE_USER_DIALOG_TIMEOUT_MS`](/docs/en/env-vars) takes precedence over this key for one session

```json settings.json theme={null}
{
  "dialogExpiry": "10m"
}
```

Permission prompts and [`AskUserQuestion`](/docs/en/tools-reference) questions use their own flows and aren't governed by this deadline. Appears in `/config` as **Dialog expiry**, which writes this key to user settings; the row requires Claude Code v2.1.232 or later, and Claude Code hides it while managed settings or the `--settings` flag set the key.

### `editorMode`

Choose the key binding mode for the input prompt.

* **Scope**: `Any file`
* **Type**: string, one of:
  * `"normal"`: standard key bindings in the prompt input
  * `"vim"`: vim-style editing with NORMAL, INSERT, and VISUAL modes
* **Default**: `"normal"`

```json settings.json theme={null}
{
  "editorMode": "vim"
}
```

Appears in `/config` as **Editor mode**, which writes this key to user settings.

### `emojiCompletionEnabled`

Show emoji suggestions when you type `:` plus a shortcode in the prompt input, and replace a completed shortcode such as `:heart:` with its emoji. Set it to `false` to turn off both.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: Claude Code shows emoji suggestions after `:` and replaces a completed shortcode with its emoji
  * `false`: Claude Code neither suggests emoji nor replaces shortcodes
* **Default**: `true`

```json settings.json theme={null}
{
  "emojiCompletionEnabled": false
}
```

See [Emoji shortcodes](/docs/en/interactive-mode).

### `fileSuggestion`

Run your own command to supply `@` file path autocomplete instead of the built-in file suggestion. The built-in suggestion uses fast filesystem traversal; a large monorepo may do better with project-specific indexing such as a pre-built file index.

* **Scope**: `Any file`. Under the status line and file suggestion gates, Claude Code turns the command off or runs only a managed value, and skips yours without warning.
* **Type**: object with `type`, always `"command"`, and `command`, the shell command to run
* **Default**: unset, so Claude Code uses the built-in file suggestion

```json settings.json theme={null}
{
  "fileSuggestion": {
    "type": "command",
    "command": "~/.claude/file-suggestion.sh"
  }
}
```

After you save this, type `@` followed by part of a path in the prompt: the suggestions come from your command's output.

#### Command input and output

Claude Code runs the command with the same environment variables as [hooks](/docs/en/hooks), including `CLAUDE_PROJECT_DIR`, and stops waiting after five seconds. The command receives JSON on stdin with a `query` field holding what you've typed so far:

```json theme={null}
{"query": "src/comp"}
```

Print newline-separated file paths to stdout. Claude Code shows at most 15:

```text theme={null}
src/components/Button.tsx
src/components/Modal.tsx
src/components/Form.tsx
```

The following script reads the query and hands it to a repository file index:

```bash theme={null}
#!/bin/bash
query=$(cat | jq -r '.query')
# Replace your-repo-file-index with your own file search command
your-repo-file-index --query "$query" | head -20
```

### `footerLinksRegexes`

Render extra clickable badges in the footer below the input box when a regex matches turn output: tool results, including file contents and fetched pages, and Claude's own responses. Use it to turn IDs printed by project CLIs, such as review tools and issue trackers, into session links.

* **Scope**: `User or managed`
* **Type**: array of objects, each with `type` set to `"regex"`, a `pattern` regex, a `url` template, and an optional `label`; `{name}` placeholders in `url` and `label` are filled from named capture groups in `pattern`
* **Default**: unset, so no badges render

This example matches issue keys such as `PROJ-1234` and builds each link from the captured key:

```json settings.json theme={null}
{
  "footerLinksRegexes": [
    {
      "type": "regex",
      "pattern": "\\b(?<key>PROJ-\\d+)\\b",
      "url": "https://issues.example.com/browse/{key}",
      "label": "{key}"
    }
  ]
}
```

With this configured, when `PROJ-1234` appears in a tool result or in Claude's reply, a `PROJ-1234` badge appears in the footer linking to `https://issues.example.com/browse/PROJ-1234`.

#### Badge constraints

Each entry's URL, label, and badge count are bounded as follows:

| Constraint | Behavior |
| :- | :- |
| URL origin | Captured values are URL-encoded and the constructed URL must share the template's literal origin. A capture can fill a path segment or query value but can't change where the link points |
| URL length | Constructed URLs longer than 2048 characters are dropped |
| URL scheme | Must be `https`, `http`, or a recognized editor or workspace deep-link scheme: `vscode`, `vscode-insiders`, `cursor`, `windsurf`, `zed`, `jetbrains`, `idea`, `slack`, `linear`, `notion`, `figma` |
| Label | Defaults to the matched text and is truncated to 28 display columns |
| Badge count | At most 5 badges render. The oldest is displaced by newer matches and `/clear` removes them |

When a turn completes, Claude Code matches each entry's `pattern` regex against the turn output on the main thread, so a slow regex blocks the UI until it finishes. Nested quantifiers such as `(a+)+$` can take exponentially long against certain inputs and freeze the session, so keep each `pattern` linear and avoid nesting `+` or `*`.

Footer badges render alongside a [custom status line](/docs/en/statusline) when one is configured. Use a status line for a script-driven row that computes its own content from session data, and footer badges to turn IDs from the conversation into links without a script.

### `keybindingFlavor`

> [!WARNING]
>
> Deprecated since v2.1.261 and has no effect. The prompt's word-editing keys always [follow readline conventions](/docs/en/interactive-mode), as in Bash. Claude Code still accepts `keybindingFlavor`, so a settings file that sets it stays valid.

In v2.1.238 through v2.1.260, setting it to `"readline"` made `Ctrl+W` delete back to the previous whitespace instead of only the previous word.

* **Scope**: `Any file`
* **Type**: string, `"classic"` or `"readline"`
* **Default**: unset

### `maxProseWidth`

Cap the width of the prose in Claude's responses so lines stay readable in a wide terminal. Paragraphs, headings, lists, and blockquotes wrap within this many columns, while tables and code blocks keep the full terminal width. Requires Claude Code v2.1.282 or later.

* **Scope**: `Any file`
* **Type**: number of terminal columns, a whole number, minimum `40`. Claude Code ignores any other value
* **Default**: unset, so prose wraps at the terminal edge

```json settings.json theme={null}
{
  "maxProseWidth": 80
}
```

### `prefersReducedMotion`

Reduce or turn off interface animations such as the spinner, shimmer, and flash effects. Appears in `/config` as **Reduce motion**.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: Claude Code reduces or turns off interface animations such as the spinner, shimmer, and flash effects
  * `false`: the same as unset; Claude Code shows its animations
* **Default**: `false`

```json settings.json theme={null}
{
  "prefersReducedMotion": true
}
```

### `promptSuggestionEnabled`

Show or hide [prompt suggestions](/docs/en/interactive-mode), the grayed-out predictions that appear in your prompt input. Set it to `false`, or turn off **Prompt suggestions** in `/config`, to hide them.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: you see prompt suggestions in your prompt input
  * `false`: Claude Code hides prompt suggestions
* **Default**: `true`
* **Per-session overrides**: [`CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION`](/docs/en/env-vars) takes precedence over this key for one session

```json settings.json theme={null}
{
  "promptSuggestionEnabled": false
}
```

Prompt suggestions need a claude.ai or Console account with telemetry on. On Amazon Bedrock, Google Cloud's Agent Platform, and Microsoft Foundry, or with telemetry turned off, such as by [`DISABLE_TELEMETRY`](/docs/en/env-vars), this key has no effect and only `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=1` turns them on.

### `respectGitignore`

Control whether the `@` file picker leaves out files that match `.gitignore` patterns. Appears in `/config` as **Respect .gitignore in file picker**.

* **Scope**: `Any file`. When no settings file sets it, Claude Code falls back to `respectGitignore` in `~/.claude.json`, which the `/config` toggle writes.
* **Type**: Boolean
  * `true`: the `@` file picker leaves out files that match `.gitignore` patterns
  * `false`: the `@` file picker includes files that match `.gitignore` patterns
* **Default**: `true`

```json settings.json theme={null}
{
  "respectGitignore": false
}
```

### `respondToBashCommands`

Choose whether Claude responds after you run a shell command with the [`!` prefix](/docs/en/interactive-mode) in the input box. By default, Claude Code adds the command's output to the conversation and Claude replies to it. Set this key to `false` to add the output to context without a reply, so you can run several commands and ask about them together.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: Claude Code adds the command's output to the conversation and Claude replies to it
  * `false`: Claude Code adds the output to context without a reply
* **Default**: `true`

```json settings.json theme={null}
{
  "respondToBashCommands": false
}
```

See [Shell mode with `!` prefix](/docs/en/interactive-mode).

### `showClearContextOnPlanAccept`

When Claude finishes a plan in [plan mode](/docs/en/permission-modes), it shows an approval menu. Planning can use a lot of context, so this key adds a first option to that menu, **Yes, clear context and …**, that approves the plan, clears the conversation context, and starts implementing from the plan alone. The rest of the label names the permission mode the session continues in, and shows how much of your context the planning used.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: the plan approval menu gets a first option, **Yes, clear context and …**, that approves the plan and clears the conversation context
  * `false`: the plan approval menu shows no clear-context option
* **Default**: `false`

```json settings.json theme={null}
{
  "showClearContextOnPlanAccept": true
}
```

### `showTurnDuration`

Show or hide the turn duration message after each response, such as "Cooked for 1m 6s · done 6:05 PM". The clock after "done" shows when the turn finished; `timeFormat` and `timeZone` control its format and zone. Appears in `/config` as **Show turn duration**.

* **Scope**: `Any file`. A value in `~/.claude.json` from an older version applies when no settings file sets it.
* **Type**: Boolean
  * `true`: you see the turn duration message after each response
  * `false`: Claude Code hides the turn duration message
* **Default**: `true`

```json settings.json theme={null}
{
  "showTurnDuration": false
}
```

### `spellcheck`

Underline misspelled words in the prompt input as you type, using a spell checker you install. Claude Code checks only the text in the input box. [Check spelling as you type](/docs/en/interactive-mode) covers installing aspell, hunspell, or ispell and what the checker covers.

* **Scope**: `User or managed`. The block from the highest tier that sets it applies as a whole.
* **Type**: object with `enabled` (Boolean), `checker` (`"aspell"`, `"hunspell"`, `"ispell"`, or `"auto"`), `language` (string, passed to the checker as its dictionary name), and `color` (string, a terminal color name, `#rrggbb`, `rgb(r,g,b)`, `ansi256(n)`, or `ansi:<name>`)
* **Default**: unset, so spell checking is off; `checker` defaults to `"auto"`, the first of the three found on `PATH`; `language` defaults to the checker's own dictionary; `color` defaults to the theme's error color

```json settings.json theme={null}
{
  "spellcheck": { "enabled": true, "language": "en_GB" }
}
```

### `spinnerTipsEnabled`

While Claude works, the spinner line rotates through short tips about Claude Code features, such as "Use plan mode to prepare for a complex request before making changes." Set this key to `false` to hide them. Appears in `/config` as **Show tips**.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: you see tips in the spinner while Claude is working
  * `false`: Claude Code hides spinner tips
* **Default**: `true`

```json settings.json theme={null}
{
  "spinnerTipsEnabled": false
}
```

### `spinnerTipsOverride`

Add your own tips to the spinner tips (section: spinnerTipsEnabled) that Claude Code shows while Claude works, or replace the built-in tips with yours. Claude Code puts your tips in the same rotation as the built-in ones.

If you set `spinnerTipsEnabled` to `false`, Claude Code hides all tips.

* **Scope**: `Any file`. Claude Code honors tip objects, `tipsFile`, `label`, and `excludeDefault` from user settings, the `--settings` flag, and managed settings; from project and local settings it reads plain string tips only.
* **Type**: object with `tips`, `tipsFile`, `label`, and `excludeDefault` fields, each optional
* **Default**: unset, so Claude Code shows only the built-in tips

Tip objects, `tipsFile`, `label`, and the Scope line's rule that project and local settings contribute plain strings only require Claude Code v2.1.247 or later.

Each `tips` entry is a plain string or an object with these fields:

| Field | Required | Description |
| :- | :- | :- |
| `id` | Yes | Up to 64 letters, digits, `.`, `_`, or `-`. Claude Code keys the tip's show history on it, so the tip's cooldown survives reordering the list. Of two entries with the same id, Claude Code uses the first |
| `text` | Yes | The tip, one line of up to 500 characters. Claude Code strips ANSI escapes and control characters and collapses whitespace |
| `cooldownSessions` | No | Sessions Claude Code waits before showing the tip again, `0` to `1000`, default `0` |
| `priority` | No | Order among tips that have gone unshown equally long, higher first, `-10` to `10`, default `0` |

Claude Code reads a plain string as a tip with those defaults and a position-based id, so its show history resets when you reorder the list. Give a tip an `id` to keep its history across edits.

Claude Code reads at most 200 tips across `tips` and `tipsFile`, and drops an invalid entry with a debug warning instead of rejecting the settings file.

Use the remaining fields to name a tips file, set the prefix, and hide the built-in tips:

* `tipsFile`: an absolute or `~/` path to a local JSON file holding an array of the same entries, or an object with a `tips` array, up to 256 KB. Claude Code reads the file once per process, so it loads your edits at the next start. You can't set it through [server-managed settings](/docs/en/server-managed-settings); deploy inline `tips` there, or deploy the path in an on-disk `managed-settings.json`.
* `label`: the prefix Claude Code shows before tips from user, `--settings`, and managed settings, up to 40 characters. The default is `Tip`, the same prefix as the built-in tips, and tips from project and local settings always use it.
* `excludeDefault`: set it to `true` to hide the built-in tips and show only yours. When Claude Code can't load any of your tips, for example because `tipsFile` doesn't exist or every entry is invalid, it keeps the built-in rotation instead of an empty spinner.

When more than one settings file sets the key, Claude Code shows tips from all of them and takes `tipsFile`, `label`, and `excludeDefault` from whichever of managed settings, the `--settings` flag, and user settings is the highest-precedence one that sets each.

This example, in your user settings, adds a plain string tip and an object tip to the rotation under the `Acme tip` prefix:

```json settings.json theme={null}
{
  "spinnerTipsOverride": {
    "label": "Acme tip",
    "tips": [
      "Run /review before opening a PR",
      {
        "id": "gateway-errors",
        "text": "Seeing 5xx errors? Check the gateway status page first",
        "cooldownSessions": 5,
        "priority": 2
      }
    ]
  }
}
```

Each field in the example changes one thing about how Claude Code shows the tips:

* `label`: Claude Code shows both tips as `Acme tip: ...` instead of `Tip: ...`.
* The plain string: Claude Code gives it the defaults, so it can come up again in the very next session.
* `id`: Claude Code keys the second tip's show history on `gateway-errors`, so its cooldown still applies after you add or reorder tips.
* `cooldownSessions`: after Claude Code shows the `gateway-errors` tip, it doesn't show that tip again until five sessions later.
* `priority`: when the `gateway-errors` tip and another tip have gone unshown for the same number of sessions, for example when neither has been shown yet, Claude Code shows `gateway-errors` first. The plain string has the default priority, `0`.

While Claude works, Claude Code shows your tips in the spinner with your prefix, such as `Acme tip: Run /review before opening a PR`.

### `spinnerVerbs`

While a turn is in progress, the spinner shows a rotating verb such as "Accomplishing", "Architecting", or "Baking". Use this key to add your own verbs to that rotation or replace the built-in list with yours.

* **Scope**: `Any file`
* **Type**: object with a `verbs` array of strings and `mode`, one of:
  * `"append"`: Claude Code adds your verbs to the built-in set
  * `"replace"`: Claude Code shows only your verbs
* **Default**: unset, so Claude Code uses the built-in verbs

This example adds two verbs to the built-in set:

```json settings.json theme={null}
{
  "spinnerVerbs": {
    "mode": "append",
    "verbs": ["Pondering", "Crafting"]
  }
}
```

In `"replace"` mode with an empty `verbs` array, Claude Code keeps the built-in verbs.

### `statusLine`

Run your own command to render a [status line](/docs/en/statusline) below the prompt with context such as the model, cost, or git branch. Optional fields adjust spacing, add periodic re-runs, and hide the built-in vim mode indicator when your script renders `vim.mode` itself.

* **Scope**: `Any file`. When `allowManagedHooksOnly` is on, or `disableAllHooks` is set outside managed settings, only the managed settings value runs.
* **Type**: object with `type` set to `"command"` and a `command` string, plus optional `padding` as a number of characters, `refreshInterval` as a number of seconds, minimum `1`, and `hideVimModeIndicator` as a Boolean
* **Default**: unset, so no status line

This example prints the model name and context usage, and adds two characters of horizontal spacing:

```json settings.json theme={null}
{
  "statusLine": {
    "type": "command",
    "command": "jq -r '\"[\\(.model.display_name)] \\(.context_window.used_percentage // 0)% context\"'",
    "padding": 2
  }
}
```

The example needs [`jq`](https://jqlang.org/) installed and runs in a shell. For PowerShell and Git Bash equivalents, see [Windows configuration](/docs/en/statusline); for the full setup, see [Manually configure a status line](/docs/en/statusline).

### `syntaxHighlightingDisabled`

Claude Code colors code by language in the diffs, code blocks, and file previews it shows in the terminal, with its built-in highlighter. Set this key to `true` to show them as plain text instead, for example if the colors clash with your terminal theme or slow a screen reader.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: Claude Code turns off syntax highlighting in diffs, code blocks, and file previews
  * `false`: Claude Code highlights syntax
* **Default**: `false`

```json settings.json theme={null}
{
  "syntaxHighlightingDisabled": true
}
```

### `terminalProgressBarEnabled`

Some terminals can show a progress indicator on the tab or in the taskbar for the program running in them. While Claude is working, Claude Code reports an in-progress state to the terminal, so you can see from another tab or window whether the session is still busy. The indicator stays visible after the turn ends while [background subagents](/docs/en/sub-agents) or [dynamic workflows](/docs/en/workflows) are still running, and clears once the session is idle.

Claude Code reports it only in terminals that support the indicator: ConEmu, Ghostty 1.2.0 or later, and iTerm2 3.6.6 or later. Set this key to `false` to stop Claude Code from reporting it. Appears in `/config` as **Terminal progress bar**.

* **Scope**: `Any file`. A value in `~/.claude.json` from an older version applies when no settings file sets it.
* **Type**: Boolean
  * `true`: you see the terminal progress bar in terminals that support it
  * `false`: Claude Code hides the terminal progress bar
* **Default**: `true`

```json settings.json theme={null}
{
  "terminalProgressBarEnabled": false
}
```

### `terminalTitleFromRename`

Claude Code sets your terminal tab's title. By default it uses a title it generates from the conversation, and once you give the session a [name](/docs/en/sessions) with `/rename` or `--name`, the tab shows that name instead. Set this key to `false` to keep the generated title on the tab after you name the session. The name itself still applies, so `/resume <name>` and the session picker find it.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: the terminal tab title shows the session name you set
  * `false`: the tab keeps the title Claude Code generates from your conversation
* **Default**: `true`

```json settings.json theme={null}
{
  "terminalTitleFromRename": false
}
```

To stop Claude Code from updating the terminal title at all, set [`CLAUDE_CODE_DISABLE_TERMINAL_TITLE`](/docs/en/env-vars) to `1` instead.

### `theme`

Pick the color theme for the interface. Appears in `/config` as **Theme**.

* **Scope**: `Any file`. A value in `~/.claude.json` from an older version applies when no settings file sets it.
* **Type**: string, one of:
  * `"auto"`: matches your terminal's light or dark background
  * `"dark"`: the dark theme
  * `"light"`: the light theme
  * `"dark-daltonized"`: the dark theme with colorblind-friendly colors
  * `"light-daltonized"`: the light theme with colorblind-friendly colors
  * `"dark-ansi"`: the dark theme using only your terminal's ANSI color palette
  * `"light-ansi"`: the light theme using only your terminal's ANSI color palette
  * `"custom:<slug>"` or `"custom:<plugin-name>:<slug>"`: a custom theme from `~/.claude/themes/` or a plugin
* **Default**: `"auto"` until you finish first-run setup, which saves the theme you pick, and `"dark"` after that when no value is set

```json settings.json theme={null}
{
  "theme": "light-daltonized"
}
```

See [Create a custom theme](/docs/en/terminal-config).

### `timeFormat`

Choose how Claude Code writes the times it shows in the interface, such as the `done 6:05 PM` at the end of each turn duration message and the timestamps in the [transcript viewer](/docs/en/interactive-mode). To pick a preset, run `/config` and set **Time format**. Requires Claude Code v2.1.257 or later.

* **Scope**: `Any file`
* **Type**: string, one of:
  * `"auto"`: the same as unset; each time keeps its built-in format, which follows your locale on the turn duration message
  * `"12-hour"`: a 12-hour clock
  * `"24-hour"`: a 24-hour clock
  * `"24-hour-utc"`: a 24-hour clock in UTC with `Z` after the minutes, such as `18:05Z`; Claude Code ignores `timeZone` for this preset
  * A strftime pattern such as `"%H:%M"`: Claude Code writes each time with the pattern. Any value that contains a `%` is a pattern, and any other value outside the presets counts as `"auto"`
* **Default**: `"auto"`

```json settings.json theme={null}
{
  "timeFormat": "24-hour"
}
```

`/config` offers only the presets, so to use a strftime pattern, add the key to a settings file. This example shows each time as a two-digit 24-hour clock:

```json settings.json theme={null}
{
  "timeFormat": "%H:%M"
}
```

The turn duration message and the transcript viewer then show times such as `18:05`. In the transcript viewer, the pattern is the whole timestamp, so add date directives when you want the date there. This example puts the date in front of the clock:

```json settings.json theme={null}
{
  "timeFormat": "%Y-%m-%d %H:%M"
}
```

The same surfaces then show times such as `2026-09-01 18:05`.

### `timeZone`

Show the times in the interface in a time zone other than your system's. Set it to an [IANA time zone name](https://www.iana.org/time-zones), such as `"UTC"` or `"Europe/Dublin"`. The times that `timeFormat` controls then show in this zone. If `timeFormat` is `"24-hour-utc"`, times stay in UTC and Claude Code ignores this key. `/config` has no row for this key, so set it in a settings file. Requires Claude Code v2.1.257 or later.

* **Scope**: `Any file`
* **Type**: string, an IANA time zone name. When Claude Code doesn't recognize the name, it uses your system time zone
* **Default**: unset, so times show in your system time zone

```json settings.json theme={null}
{
  "timeZone": "Europe/Dublin"
}
```

### `tui`

Choose the terminal UI renderer. Use `"fullscreen"` for the flicker-free [alt-screen renderer](/docs/en/fullscreen) with virtualized scrollback, or `"default"` for the classic main-screen renderer. Running `/tui fullscreen` or `/tui default` writes this key for you.

* **Scope**: `Any file`
* **Type**: string, one of:
  * `"default"`: the classic main-screen renderer
  * `"fullscreen"`: the flicker-free alt-screen renderer with virtualized scrollback
* **Default**: unset, so Claude Code [picks the renderer for you](/docs/en/fullscreen)
* **Per-session overrides**: [`CLAUDE_CODE_NO_FLICKER`](/docs/en/env-vars) and [`CLAUDE_CODE_DISABLE_ALTERNATE_SCREEN`](/docs/en/env-vars) take precedence over this key for one session: `CLAUDE_CODE_NO_FLICKER=1` turns fullscreen on, and `CLAUDE_CODE_NO_FLICKER=0` or `CLAUDE_CODE_DISABLE_ALTERNATE_SCREEN=1` turns it off; when both are set, Claude Code turns it off

```json settings.json theme={null}
{
  "tui": "fullscreen"
}
```

Under tmux `-CC` or over SSH to Windows, Claude Code keeps the classic renderer unless you set `CLAUDE_CODE_NO_FLICKER=1`. Background sessions opened from [agent view](/docs/en/agent-view) always use the fullscreen renderer regardless of this setting.

### `verbose`

By default, the transcript collapses each tool call to a short summary, such as the command Claude ran and a line count of its output, and you press `Ctrl+O` to switch the whole transcript to the expanded view when you want the details. Set this key to `true` to show every tool call's full input and output inline as it happens, which is useful when you're debugging a hook, an MCP server, or a long shell command. Appears in `/config` as **Verbose output**.

* **Scope**: `Any file`. A value in `~/.claude.json` from an older version applies when no settings file sets it.
* **Type**: Boolean
  * `true`: you see full tool output
  * `false`: you see truncated summaries of tool output
* **Default**: `false`
* **Per-session overrides**: [`--verbose`](/docs/en/cli-reference) takes precedence over this key for one session

```json settings.json theme={null}
{
  "verbose": true
}
```

A `viewMode` value or a sticky `/focus` selection overrides this key every session.

### `viewMode`

Set the transcript view Claude Code starts in: `"default"`, `"verbose"`, or `"focus"`. When set, it overrides both the sticky `/focus` selection and the `verbose` setting.

* **Scope**: `Any file`
* **Type**: string, one of:
  * `"default"`: the normal transcript with truncated tool output
  * `"verbose"`: the transcript with full tool output
  * `"focus"`: only your last prompt, a one-line summary of tool calls with edit diffstats, and the final response. In the terminal, focus view needs the fullscreen renderer (section: tui)
* **Default**: unset, so the `verbose` setting and your last `/focus` choice apply
* **Per-session overrides**: [`--verbose`](/docs/en/cli-reference) takes precedence over this key for one session

```json settings.json theme={null}
{
  "viewMode": "focus"
}
```

### `vimInsertModeRemaps`

Map two-key INSERT-mode sequences to Escape in [vim editor mode](/docs/en/interactive-mode). Each key is exactly two printable characters typed in sequence, and `"<Esc>"` is the only supported target; Claude Code ignores other entries.

* **Scope**: `User or managed`. A repository can't remap your keystrokes.
* **Type**: object mapping a two-character sequence to `"<Esc>"`
* **Default**: unset

```json settings.json theme={null}
{
  "vimInsertModeRemaps": {
    "jj": "<Esc>"
  }
}
```

Has no effect unless `editorMode` is `"vim"`. See [Remap INSERT-mode key sequences](/docs/en/interactive-mode).

### `voice`

Turn on [voice dictation](/docs/en/voice-dictation) and choose how the dictation key behaves. Claude Code writes this object for you when you run `/voice`.

* **Scope**: `Any file`
* **Type**: object with `enabled` as a Boolean, `autoSubmit` as a Boolean that applies in hold mode only, and `mode`, one of:
  * `"hold"`: you hold the dictation key while speaking and release it to stop
  * `"tap"`: you tap the key once to start recording and again to send
* **Default**: unset, so dictation is off; when `enabled` is `true` and `mode` is unset, Claude Code uses `"hold"`

This example turns dictation on and makes the key tap once to start recording and again to send:

```json settings.json theme={null}
{
  "voice": {
    "enabled": true,
    "mode": "tap"
  }
}
```

`autoSubmit` sends the prompt when you release the key in hold mode. Voice dictation requires a claude.ai account.

### `voiceEnabled`

> [!WARNING]
>
> Deprecated since v2.1.92, when the `voice` object replaced it. Claude Code still reads it so older settings files keep working, but new configurations should set `voice.enabled`.

Turn voice dictation on with the single Boolean form that predates the `voice` object. When both are set, `voice.enabled` applies.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: voice dictation is on when you're logged in with a claude.ai account and your organization's policy allows voice, unless `voice.enabled` is set
  * `false`: voice dictation is off, unless `voice.enabled` is set
* **Default**: unset

```json settings.json theme={null}
{
  "voiceEnabled": true
}
```

### `wheelScrollAccelerationEnabled`

Accelerate mouse-wheel scroll speed during fast scrolls in [fullscreen rendering](/docs/en/fullscreen). Set it to `false` for a constant scroll rate per wheel notch.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: Claude Code accelerates mouse-wheel scroll speed during fast scrolls
  * `false`: Claude Code scrolls at a constant rate per wheel notch
* **Default**: `true`

```json settings.json theme={null}
{
  "wheelScrollAccelerationEnabled": false
}
```

## Git and attribution

Control the attribution Claude Code adds to commits and pull requests and how it works with git.

### `attribution`

Customize the attribution Claude Code adds to git commits and pull requests. Commits get a [git trailer](https://git-scm.com/docs/git-interpret-trailers) such as `Co-Authored-By` by default; pull request descriptions get plain text. Set each part separately with the sub-keys below.

* **Scope**: `Any file`
* **Type**: object with `commit` and `pr` strings and a `sessionUrl` Boolean, or `false` to turn off all three. The `false` value requires Claude Code v2.1.281 or later; earlier versions reject it and [skip the whole user, project, or local settings file](/docs/en/settings) that holds it
* **Default**: unset, so Claude Code uses the standard attribution shown under each sub-key

To turn off the commit trailer, pull request text, and session link that Claude Code adds, set `attribution` to `false`. In a settings file that earlier versions also read, set `commit` and `pr` to empty strings and `sessionUrl` to `false` instead.

For the text Claude Code adds, this example replaces the commit attribution, removes the pull request attribution, and drops the session link:

```json settings.json theme={null}
{
  "attribution": {
    "commit": "Generated with AI\n\nCo-Authored-By: AI <ai@example.com>",
    "pr": "",
    "sessionUrl": false
  }
}
```

Once you set `commit` or `pr`, Claude Code ignores the deprecated `includeCoAuthoredBy` setting and uses its default text for whichever of the two you left unset.

Claude Code tells Claude that your own instructions about attribution, such as a CLAUDE.md or [memory](/docs/en/memory) rule, take precedence over these commit and PR lines, unless the line is set in [managed settings](/docs/en/managed-settings).

### `includeCoAuthoredBy`

> [!WARNING]
>
> Deprecated since v2.0.62, when `attribution` replaced it. Claude Code still reads it, but new configurations should set `attribution`.

Claude Code still honors `includeCoAuthoredBy: false` from settings files that predate `attribution`, but ignores it once you set `attribution.commit` or `attribution.pr`.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: the same as unset; Claude Code adds the commit trailer and the pull request attribution text
  * `false`: Claude Code omits both the commit trailer and the pull request attribution text, unless `attribution` sets `commit` or `pr`, in which case the `attribution` rules apply
* **Default**: `true`

```json settings.json theme={null}
{
  "includeCoAuthoredBy": false
}
```

### `includeGitInstructions`

Claude Code gives Claude two git-related pieces of context: its built-in instructions for how to write commits and pull requests, in the Bash tool's description, and a git status snapshot of your repository. The snapshot holds the current branch, the main branch, `git status` output, and recent commits. Claude Code reads it when a conversation starts.

Set this key to `false` to leave both out, for example when you use your own git workflow skills.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: Claude Code includes its built-in commit and pull request workflow instructions and the git status snapshot. Cloud sessions never include the snapshot
  * `false`: Claude Code leaves both out
* **Default**: `true`
* **Per-session overrides**: [`CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS`](/docs/en/env-vars) takes precedence over this key for one session

```json settings.json theme={null}
{
  "includeGitInstructions": false
}
```

If you replace the system prompt in [non-interactive mode](/docs/en/headless) or the Agent SDK, the session starts without the snapshot even when this key is `true`:

* **`-p` runs**: you replace the prompt when you pass [`--system-prompt`](/docs/en/cli-reference) or `--system-prompt-file`. You also replace it when you run a custom agent with its own prompt, selected with [`--agent`](/docs/en/sub-agents) or the `agent` setting. Outside [bare mode](/docs/en/headless), to keep the snapshot, run without a custom agent and add your instructions with [`--append-system-prompt`](/docs/en/cli-reference) instead of replacing the prompt.
* **[Agent SDK](/docs/en/agent-sdk/modifying-system-prompts)**: you replace the prompt with a custom system prompt or a custom main-thread agent. If you set no system prompt, the SDK uses its minimal default and the session starts without the snapshot too. Outside [bare mode](/docs/en/headless), to keep the snapshot, use the `claude_code` preset without a custom `agent`.

### `prUrlTemplate`

Point the PR links Claude Code renders, in the footer badge and in tool-result summaries, at an internal code-review tool instead of `github.com`. Claude Code substitutes `{host}`, `{owner}`, `{repo}`, `{number}`, and `{url}` from the PR URL. [GitLab merge request](/docs/en/interactive-mode) links on both surfaces keep their GitLab URL.

* **Scope**: `Any file`
* **Type**: string, a URL template using any of the five placeholders
* **Default**: unset

```json settings.json theme={null}
{
  "prUrlTemplate": "https://reviews.example.com/{owner}/{repo}/pull/{number}"
}
```

Claude Code applies the template only to the links it renders itself; a PR number Claude writes in a message, such as `#123`, stays as Claude wrote it. A URL that doesn't have the `/pull/<number>` shape is left unchanged.

### `attribution.commit`

Set the attribution text Claude Code adds to git commits, including any trailers. Set it to an empty string to hide commit attribution.

* **Scope**: `Any file`
* **Type**: string
* **Default**: unset, so Claude Code adds `Co-Authored-By: <name> <noreply@anthropic.com>`. `<name>` is the model name, such as `Claude Sonnet 5`. When a [subagent](/docs/en/sub-agents) makes the commit, the trailer names the subagent's model.
  * When Claude Code recognizes the model as a Claude model but can't confirm its exact version, it writes `Claude` alone.
  * When it can't match the model ID to any Claude model, such as a third-party model served through a custom [`ANTHROPIC_BASE_URL`](/docs/en/env-vars), it writes `Claude Code`.

This example replaces the default trailer with a custom line and a custom `Co-Authored-By` trailer:

```json settings.json theme={null}
{
  "attribution": {
    "commit": "Generated with AI\n\nCo-Authored-By: AI <ai@example.com>"
  }
}
```

### `attribution.pr`

Set the attribution text Claude Code adds to pull request descriptions. Set it to an empty string to hide that text.

* **Scope**: `Any file`
* **Type**: string
* **Default**: unset, so Claude Code adds `🤖 Generated with [Claude Code](https://claude.com/claude-code)`

```json settings.json theme={null}
{
  "attribution": {
    "pr": ""
  }
}
```

### `attribution.sessionUrl`

Choose whether Claude Code tells Claude to add the claude.ai session link to commits and pull requests from a [cloud](/docs/en/claude-code-on-the-web) or [Remote Control](/docs/en/remote-control) session. The setting covers a `Claude-Session` trailer on commits and a URL in pull request descriptions. Set it to `false` to omit the link.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: Claude Code tells Claude to add the link
  * `false`: Claude Code omits the link
* **Default**: `true`

```json settings.json theme={null}
{
  "attribution": {
    "sessionUrl": false
  }
}
```

## Hooks and automation

Register hooks, restrict which hooks run, and control workflows. For hook events and payloads, see the [hooks reference](/docs/en/hooks).

### `allowedHttpHookUrls`

Limit which URLs [HTTP hooks](/docs/en/hooks) can target. Set this key in managed settings to cover hooks your organization deploys, or in any settings file to cover other hooks. Claude Code runs a covered hook only if its URL matches a pattern in the list merged across settings files.

* **Scope**: `Any file`. Arrays merge across settings files.
* **Type**: array of URL patterns, with `*` as a wildcard
* **Default**: unset, so any URL is allowed

This example allows any URL under `https://hooks.example.com/` and any `http://localhost` URL:

```json settings.json theme={null}
{
  "allowedHttpHookUrls": ["https://hooks.example.com/*", "http://localhost:*"]
}
```

Hostname matching is case-insensitive and treats `hooks.example.com.`, with the trailing dot that marks a fully qualified domain name, the same as `hooks.example.com`, which is how DNS treats them.

In the Agent SDK's `managedSettings` option, Claude Code ignores a list with entries, so pass it in the SDK's [`settings` option](/docs/en/agent-sdk/typescript) instead. See [what an empty list does in parent settings](/docs/en/claude-apps-gateway).

### `allowManagedHooksOnly`

Restrict hook execution to hooks your organization deploys.

* **Scope**: `Managed`
* **Type**: Boolean
  * `true`: only managed hooks run, plus Agent SDK hooks and hooks from plugins your managed settings force-enable. See What runs under `allowManagedHooksOnly`
  * `false`: hooks from every settings scope and plugin run
* **Default**: unset, so hooks from every settings scope and plugin run

```json managed-settings.json theme={null}
{
  "allowManagedHooksOnly": true
}
```

#### What runs under `allowManagedHooksOnly`

When you set it to `true`, Claude Code changes which hooks and hook-like commands load:

* **Managed and SDK hooks run**: hooks from managed settings and hooks the [Agent SDK](/docs/en/agent-sdk/overview) registers in process
* **Force-enabled plugin hooks run**: hooks from plugins your managed settings force-enable through `enabledPlugins`. Claude Code matches on the full `plugin@marketplace` ID, so a plugin with the same name from a different marketplace stays blocked. This lets you distribute vetted hooks through an organization marketplace while blocking everything else. A [mod](/docs/en/plugins/mods/overview) in such a plugin loads only when it [counts as your organization's](/docs/en/plugins/mods/admin)
* **Monitors from other plugins are blocked**: a plugin's [monitors](/docs/en/plugins/components) don't start unless the plugin is force-enabled. Requires Claude Code v2.1.310 or later
* **Everything else is blocked**: user, project, and local hooks, hooks and mods from other installed plugins, and hooks declared in agent frontmatter. [Mods built into Claude Code](/docs/en/plugins/mods/overview) keep running. To block only users' mods, set [`allowManagedModsOnly`](/docs/en/plugins/mods/admin) instead.
* **Command-sourced plugins are disabled**: Claude Code also disables plugins with a [`command` source](/docs/en/plugins/marketplace-reference), including plugins force-enabled in managed `enabledPlugins`, unless you set `disableCommandPluginSources` to `false` explicitly
* **Marketplace `headersHelper` commands are blocked**: Claude Code also blocks marketplace [`headersHelper` commands](/docs/en/plugins/host-marketplace) unless `disableCommandPluginSources` is explicitly set to `false`, except for a marketplace that managed settings themselves declare. Requires Claude Code v2.1.238 or later
* **Status line and file suggestion narrow to managed settings**: Claude Code reads [`statusLine`](/docs/en/statusline) and `fileSuggestion` from managed settings only, following the status line and file suggestion gates

The [`/goal`](/docs/en/goal) command can't run while this key is set, because it depends on hooks.

#### Make force-enabled plugin hooks harder to edit

If your managed settings force-enable a plugin, developers can edit its hooks when Claude Code runs it from [a copy in their `~/.claude/plugins` directory](/docs/en/plugins/loading). Plugins from a remote marketplace run from that copy. To make a hook harder to edit, choose one of these setups:

* **Move the hook to the managed settings where you set `allowManagedHooksOnly`**: it's then as hard to edit as those settings, which a developer with admin rights on the machine [can still change](/docs/en/managed-settings). If the hook runs a script, put the script on each machine in a directory that only an administrator can write to, parent directories included.
* **Keep the hook in a plugin**: on each machine, deploy the plugin's marketplace to a directory that only an administrator can write to, parent directories included. [Declare that directory](/docs/en/plugins/mods/admin) by absolute path in the managed `extraKnownMarketplaces` setting, and list the plugin in the marketplace by relative path so that Claude Code runs it from there.

If you keep the hook in a plugin that needs [Node.js packages](/docs/en/plugins/loading), install them yourself in the plugin's folder inside the marketplace directory. If you also restrict marketplaces with `strictKnownMarketplaces`, add the marketplace directory to that list, or Claude Code refuses to register the marketplace.

### `disableAllHooks`

Turn off [hooks](/docs/en/hooks), any custom [status line](/docs/en/statusline), and any custom file suggestion (section: fileSuggestion) command. Use it to turn all of these off temporarily without deleting them from your settings.

* **Scope**: `Any file`. Only managed settings can disable managed hooks.
* **Type**: Boolean
  * `true`: Claude Code turns off hooks, any custom status line, and any custom file suggestion command
  * `false`: hooks, the status line, and the file suggestion command run
* **Default**: unset, so hooks run

```json settings.json theme={null}
{
  "disableAllHooks": true
}
```

The reach depends on which file carries the key:

* **In managed settings**: Claude Code disables every configured hook, including managed ones, and keeps running the hooks the [Agent SDK](/docs/en/agent-sdk/overview) registers in process
* **In the Agent SDK's `managedSettings` option**: on a machine where an administrator deploys managed settings, Claude Code ignores this key unless the administrator [lets an embedding host add policy](/docs/en/managed-settings). Where the key takes effect, user, project, local, and plugin hooks stop, as do any in the SDK's `settings` option. An administrator's managed hooks, force-enabled (section: enabledPlugins) plugins' hooks, and your [SDK hook callbacks](/docs/en/agent-sdk/hooks) keep running. Requires Claude Code v2.1.309 or later.
* **In any other settings file**: Claude Code disables project and local hooks, and in most cases user and plugin hooks. Managed hooks, Agent SDK hooks, and hooks from plugins force-enabled in managed `enabledPlugins` keep running.

The key also stops [mods](/docs/en/plugins/mods/overview), which are plugins whose code registers hooks:

* **In managed settings**: the mods in every installed plugin stop, your organization's included
* **In any other settings file**: the mods you installed stop, and [your organization's mods](/docs/en/plugins/mods/admin) keep running

Mods built into Claude Code keep running in both cases. Each has [its own switch](/docs/en/plugins/mods/overview).

Keeping Agent SDK hooks running when managed settings set this key requires Claude Code v2.1.242 or later.

The [`/goal`](/docs/en/goal) command can't run while hooks are disabled, and the `/hooks` menu shows a notice instead of your hooks.

#### Status line and file suggestion gates

Claude Code makes two decisions for `statusLine` and `fileSuggestion`, in this order:

* **Off entirely**: when managed settings set `disableAllHooks`, or when the folder isn't trusted under the same [workspace trust rule as hooks in settings files](/docs/en/permissions)
* **Narrowed to managed settings**: when `allowManagedHooksOnly` is set, when `disableAllHooks` is `true` outside managed settings after [settings precedence](/docs/en/hooks) applies, or when you start Claude Code with `--safe-mode`

Under narrowing, Claude Code runs a managed value if one is deployed. Otherwise it skips your value without warning: the status line is disabled, and `@` autocomplete falls back to the built-in file suggestion.

### `disableWorkflows`

Turn off [dynamic workflows](/docs/en/workflows) and the bundled workflow commands for everyone your settings reach, such as an organization through managed settings. To turn workflows on or off just for yourself, use `enableWorkflows` instead, which the **Dynamic workflows** toggle in `/config` writes to your user settings.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: Claude Code turns off dynamic workflows and the bundled workflow commands for everyone your settings reach
  * `false`: the same as unset; whether workflows are on then follows `enableWorkflows` and your plan's default
* **Default**: `false`
* **Per-session overrides**: [`CLAUDE_CODE_DISABLE_WORKFLOWS`](/docs/en/env-vars) turns workflows off for one session; whichever of the two turns them off, the other can't turn them back on

```json settings.json theme={null}
{
  "disableWorkflows": true
}
```

### `enableWorkflows`

Turn [dynamic workflows](/docs/en/workflows) on or off for yourself when your plan's default isn't what you want. Appears in `/config` as **Dynamic workflows**, which writes this key to your user settings and removes it again when you toggle back to your plan's default. To turn workflows off for everyone from managed settings, use `disableWorkflows` instead.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: Claude Code turns dynamic workflows on for you
  * `false`: Claude Code turns dynamic workflows off for you
* **Default**: unset, so workflows are on unless you're on the Pro plan, where they're off
* **Per-session overrides**: [`CLAUDE_CODE_DISABLE_WORKFLOWS`](/docs/en/env-vars) turns workflows off for one session, and `true` here can't turn them back on while it's set

```json settings.json theme={null}
{
  "enableWorkflows": true
}
```

`disableWorkflows` and your organization's workflows policy also take precedence: `enableWorkflows: true` can't turn workflows back on while any source turns workflows off. Claude Code hides the `/config` row while a source other than your user settings sets `enableWorkflows`, or sets `disableWorkflows` to `true`.

### `hooks`

Run your own commands, prompts, agents, HTTP requests, or MCP tools as [hooks](/docs/en/hooks) at points in Claude Code's lifecycle, such as before a tool call or when a session starts; the [hooks reference](/docs/en/hooks) lists every event, its payload, and its exit codes. Each event maps to a list of matcher groups, and each group lists the handlers to run when the matcher applies.

* **Scope**: `Any file`. Hooks merge across files rather than replacing each other, and hooks from managed settings can't be removed from other files.
* **Type**: object keyed by [hook event](/docs/en/hooks); each value is an array of `{ "matcher", "hooks" }` groups whose `hooks` entries have a `type` of `"command"`, `"prompt"`, `"agent"`, `"http"`, or `"mcp_tool"`
* **Default**: unset, so no hooks run

This example runs a script before every Bash tool call:

```json settings.json theme={null}
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          { "type": "command", "command": "~/.claude/hooks/check-bash.sh" }
        ]
      }
    ]
  }
}
```

For every event, matcher pattern, and handler field, see the [hooks reference](/docs/en/hooks). To turn hooks off, see `disableAllHooks`; to limit hooks to the ones your organization deploys, see `allowManagedHooksOnly`.

### `httpHookAllowedEnvVars`

An [HTTP hook](/docs/en/hooks) can put the value of an environment variable into a request header, for example an `Authorization: Bearer $HOOK_TOKEN` header, but only for variables the hook lists in its own `allowedEnvVars`.

Set this key in managed settings to cover hooks your organization deploys, or in any settings file to cover other hooks. A covered hook can use a variable only if both its own `allowedEnvVars` and this key's list, merged across settings files, name it.

* **Scope**: `Any file`. Arrays merge across settings files.
* **Type**: array of environment variable names
* **Default**: unset, so each hook's own `allowedEnvVars` list applies

This example limits header interpolation to `MY_TOKEN` and `HOOK_SECRET`:

```json settings.json theme={null}
{
  "httpHookAllowedEnvVars": ["MY_TOKEN", "HOOK_SECRET"]
}
```

In the Agent SDK's `managedSettings` option, Claude Code ignores a list with entries, so pass it in the SDK's [`settings` option](/docs/en/agent-sdk/typescript) instead. See [what an empty list does in parent settings](/docs/en/claude-apps-gateway).

### `workflowKeywordTriggerEnabled`

Choose whether typing the keyword `ultracode` in a prompt triggers a [dynamic workflow](/docs/en/workflows). Set it to `false` to type the word without triggering one.

* **Scope**: `Any file`. Appears in `/config` as **Ultracode keyword trigger**.
* **Type**: Boolean
  * `true`: typing `ultracode` in a prompt triggers a dynamic workflow
  * `false`: you can type the word without triggering one
* **Default**: `true`

```json settings.json theme={null}
{
  "workflowKeywordTriggerEnabled": false
}
```

The `ultracode` effort setting, `/workflows`, and saved workflow commands are unaffected.

### `workflowSizeGuideline`

Set the [agent count Claude aims for](/docs/en/workflows) in the dynamic workflows it writes. Claude Code sends the value to Claude as advice, not an enforced cap: `"small"` asks for fewer than 5 agents, `"medium"` fewer than 10, and `"large"` fewer than 50. Choose `"small"` when you want to bound what a workflow spends.

* **Scope**: `Any file`. A value there takes precedence over the **Dynamic workflow size** choice in `/config`, which Claude Code stores in `~/.claude.json`, and Claude Code hides that row while a settings file sets the key.
* **Type**: string, one of:
  * `"unrestricted"`: no guideline, so Claude sizes the workflow to the task
  * `"small"`: Claude aims for fewer than 5 agents
  * `"medium"`: Claude aims for fewer than 10 agents
  * `"large"`: Claude aims for fewer than 50 agents
* **Default**: `"medium"`, or `"small"` when you're signed in on a Pro plan with Claude Code v2.1.271 or later

```json settings.json theme={null}
{
  "workflowSizeGuideline": "small"
}
```

## Plugins and skills

Enable plugins, register marketplaces, restrict which plugin sources an organization allows, and control which skills load. For installing and building plugins, see [Plugins](/docs/en/plugins/overview).

### `disableBundledSkills`

Turn off the [skills](/docs/en/skills) and workflows included with Claude Code. Claude Code removes bundled skills and workflows entirely, while built-in commands such as `/init` stay typable but are hidden from the model.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: Claude Code removes bundled skills and workflows and hides built-in commands such as `/init` from the model
  * `false`: bundled skills load
* **Default**: unset, so bundled skills load
* **Per-session overrides**: [`CLAUDE_CODE_DISABLE_BUNDLED_SKILLS`](/docs/en/env-vars) set to `1` turns bundled skills off for one session; whichever of the two turns them off, the other can't turn them back on

```json settings.json theme={null}
{
  "disableBundledSkills": true
}
```

Skills from plugins, `.claude/skills/`, and `.claude/commands/` are unaffected. `/doctor` stays typable like the built-in commands; to hide it, set [`DISABLE_DOCTOR_COMMAND`](/docs/en/env-vars) instead.

### `disableSkillShellExecution`

Turn off inline shell execution for `` !`...` `` and ` ```! ` blocks in [skills](https://code.claude.com/docs/en/skills.md) and custom commands from user, project, plugin, synced, or additional-directory sources. Claude Code replaces each command with `[shell command execution disabled by policy]` instead of running it.

* **Scope**: `Any file`. A `true` in managed settings can't be overridden by `false` elsewhere.
* **Type**: Boolean
  * `true`: Claude Code replaces each inline shell command with `[shell command execution disabled by policy]` instead of running it
  * `false`: inline shell can run
* **Default**: unset, so inline shell can run

```json settings.json theme={null}
{
  "disableSkillShellExecution": true
}
```

Bundled skills and skills deployed through managed settings are unaffected.

### `skillOverrides`

Hide or collapse a [skill](/docs/en/skills) without editing its `SKILL.md`. Claude Code applies the value under each skill's name to the skill list Claude sees and to your `/` autocomplete.

* **Scope**: `Any file`. The `/skills` menu writes to `.claude/settings.local.json`.
* **Type**: object mapping skill name to one of:
  * `"on"`: Claude sees the skill and you can type `/name`
  * `"name-only"`: Claude sees the skill by name without its description
  * `"user-invocable-only"`: Claude doesn't see the skill, but you can still type `/name`
  * `"off"`: Claude doesn't see the skill and `/name` is hidden from autocomplete
* **Default**: unset, so every skill is `"on"`

This example lists `legacy-context` to Claude by name only and hides `deploy` from Claude and from `/` autocomplete:

```json settings.json theme={null}
{
  "skillOverrides": {
    "legacy-context": "name-only",
    "deploy": "off"
  }
}
```

Overrides don't apply to skills from plugins installed from a marketplace, which you manage through `/plugin`.

In managed settings and files passed with `--settings`, a key on a bundled skill's alias, such as `checkup` for `/doctor`, also applies to the skill; see [how alias keys combine with keys on the skill's own name](/docs/en/skills).

### `syncClaudeAiSkills`

Turn off the download of the [skills enabled for your claude.ai account](/docs/en/skills) in [terminal sessions where you sign in with that account](/docs/en/skills).

* **Scope**: `User, local, or managed`, and files passed with `--settings`.
* **Type**: Boolean
  * `false`: Claude Code stops downloading synced skills and can move the ones already downloaded to a [`.trash/` folder](/docs/en/claude-directory)
  * `true`: the same as unset
* **Default**: unset, so sessions signed in with your claude.ai account sync your skills

This example stops terminal sessions from downloading the account's skills:

```json settings.json theme={null}
{
  "syncClaudeAiSkills": false
}
```

### `syncClaudeAiPlugins`

Turn off the download of the [plugins enabled for your claude.ai account](/docs/en/plugins/loading) in terminal sessions where you sign in with that account. Claude Code downloads them into `~/.claude/plugins/synced/` and loads each one as `<name>@synced`. Requires Claude Code v2.1.273 or later.

* **Scope**: `User, local, or managed`, and files passed with `--settings`.
* **Type**: Boolean
  * `false`: Claude Code stops downloading synced plugins and stops loading the ones already in `~/.claude/plugins/synced/`. In user or managed settings, it also moves them to `~/.claude/plugins/.trash/`
  * `true`: the same as unset
* **Default**: unset, so sessions signed in with your claude.ai account sync your plugins

To turn off one synced plugin that your organization doesn't require, set `"<name>@synced": false` in `enabledPlugins`.

This example stops terminal sessions from downloading the account's plugins:

```json settings.json theme={null}
{
  "syncClaudeAiPlugins": false
}
```

### `allowedChannelPlugins`

Choose which [channel](/docs/en/channels) plugins can push messages into sessions in your organization. When you set it, Claude Code uses your list in place of the default Anthropic allowlist; each entry names a plugin and the marketplace it comes from.

* **Scope**: `Managed`
* **Type**: array of objects, each with `marketplace` and `plugin` strings. An entry can instead be a `"plugin@marketplace"` string such as `"telegram@claude-plugins-official"`, which Claude Code treats as the equivalent object. The string form requires Claude Code v2.1.267 or later; earlier versions reject the whole `allowedChannelPlugins` value when it contains one
* **Default**: unset, so Claude Code uses the default Anthropic allowlist

This example turns channels on and allows only the Telegram plugin from the official Anthropic marketplace:

```json managed-settings.json theme={null}
{
  "channelsEnabled": true,
  "allowedChannelPlugins": [
    { "marketplace": "claude-plugins-official", "plugin": "telegram" }
  ]
}
```

An empty array blocks every channel plugin unless a user loads it with [`--dangerously-load-development-channels`](/docs/en/channels).

This key takes effect once channels pass the `channelsEnabled` gate for the account: on Team and Enterprise plans, and on Console accounts with managed settings, that means `channelsEnabled: true`. See [Restrict which channel plugins can run](/docs/en/channels).

### `blockedMarketplaces`

Block plugin marketplace sources for your organization. Claude Code checks the blocklist on marketplace add and on plugin install, update, refresh, and auto-update, so a marketplace someone added before you set the policy can't be used to fetch plugins either. Blocked sources are checked before download, so they never touch the filesystem.

If you set this key in the [claude.ai admin console](/docs/en/server-managed-settings), claude.ai also applies it when anyone in your organization adds a marketplace from a git repository on claude.ai, as [How restrictions work](/docs/en/plugins/org) describes.

* **Scope**: `Managed`
* **Type**: array of marketplace source objects, in the same forms as `strictKnownMarketplaces` (section: Allowed source types)
* **Default**: unset, so no marketplace is blocked

This example blocks one GitHub repository as a marketplace source:

```json managed-settings.json theme={null}
{
  "blockedMarketplaces": [
    { "source": "github", "repo": "untrusted/plugins" }
  ]
}
```

A `github` entry may use the owner-wildcard form (section: Owner wildcards) `"owner/*"` to block every repository under that GitHub owner, which requires Claude Code v2.1.223 or later. Add `{ "source": "skills-dir" }` to stop Claude Code loading [`@skills-dir` plugins](/docs/en/plugins/loading) from both `~/.claude/skills/` and a project's `.claude/skills/`, without restricting any marketplace. See [Managed marketplace restrictions](/docs/en/plugins/org).

### `channelsEnabled`

Allow [channels](/docs/en/channels) for your organization. On claude.ai Team and Enterprise plans, Claude Code blocks channels until you set this to `true`. For [Anthropic Console](/docs/en/authentication) accounts that authenticate with an API key, channels are allowed by default. If your organization deploys managed settings, Claude Code blocks channels on those accounts too until you set this key to `true`.

* **Scope**: `Managed`
* **Type**: Boolean
  * `true`: Claude Code allows channels for your organization
  * `false`: the same as unset; whether channels are blocked depends on your plan, as the Default says
* **Default**: unset; channels are blocked on Team and Enterprise plans and on Console accounts with managed settings, and allowed on Pro, Max, and Ultra plans and on Console accounts without managed settings

```json managed-settings.json theme={null}
{
  "channelsEnabled": true
}
```

To restrict which plugins can register as channels once they're enabled, set `allowedChannelPlugins`. See [Enterprise controls](/docs/en/channels).

### `disableCommandPluginSources`

Block the [`command` plugin source](/docs/en/plugins/marketplace-reference), which installs a plugin by running a marketplace-declared command on the user's machine. When you set it to `true`, Claude Code never runs the command, doesn't install or update command-sourced plugins, and stops loading the ones already installed. Set it to `false` to allow them explicitly. Whenever it blocks command sources, whether you set it to `true` or leave it unset under `allowManagedHooksOnly`, it also blocks marketplace [`headersHelper` commands](/docs/en/plugins/host-marketplace), except for a marketplace that managed settings themselves declare. Requires Claude Code v2.1.229 or later, and the `headersHelper` block requires v2.1.238 or later.

* **Scope**: `Managed`
* **Type**: Boolean
  * `true`: Claude Code never runs the marketplace-declared command, doesn't install or update command-sourced plugins, and stops loading the ones already installed
  * `false`: Claude Code allows command-sourced plugins explicitly
* **Default**: unset, so Claude Code follows `allowManagedHooksOnly`: an organization that restricts hook execution to managed settings gets command sources disabled too. An application that passes `disableAllHooks: true` in the Agent SDK's `managedSettings` option doesn't by itself disable command sources.

```json managed-settings.json theme={null}
{
  "disableCommandPluginSources": true
}
```

Requires Claude Code v2.1.229 or later.

### `pluginSuggestionMarketplaces`

Name the marketplaces whose plugins can appear as contextual install suggestions, in spinner tips and pinned at the top of the `/plugin` **Discover** tab. The built-in first-party frontend-design tip is unaffected. Suggestions come from each plugin's `relevance` declaration in its marketplace entry.

* **Scope**: `Managed`
* **Type**: array of marketplace names
* **Default**: unset, so no marketplace-declared suggestions surface

```json managed-settings.json theme={null}
{
  "pluginSuggestionMarketplaces": ["acme-corp-plugins"]
}
```

A name takes effect only when the marketplace is registered on the machine and its registered source is also declared in the same managed settings, either as the `extraKnownMarketplaces` entry for that name or as an entry of `strictKnownMarketplaces`. Claude Code ignores a marketplace registered from a different source under an allowlisted name. The official marketplace is exempt from the source requirement: allowlisting its name alone suffices, since that name can only register from the official Anthropic source. See [Suggest plugins by context](/docs/en/plugins/relevance).

### `pluginTrustMessage`

Add your organization's own text to the plugin trust warning in the `/plugin` details pane, for example to confirm that plugins from your internal marketplace are vetted. On v2.1.339 or later, users who [type `/plugin install`](/docs/en/plugins/install) with `name@marketplace` or a [git address](/docs/en/plugins/install) see your text after the install succeeds.

* **Scope**: `Managed`
* **Type**: string
* **Default**: unset, so Claude Code shows the standard warning alone

```json managed-settings.json theme={null}
{
  "pluginTrustMessage": "All plugins from our marketplace are approved by IT"
}
```

### `strictKnownMarketplaces`

Restrict which plugin marketplace sources people in your organization can add and install plugins from. Claude Code enforces the allowlist on marketplace add and on plugin install, update, refresh, and auto-update, before any network or filesystem operation, so a marketplace someone added before you set the policy can't be used to fetch plugins once its source no longer matches. Blocked users see an error naming the managed policy.

If you set this key in the [claude.ai admin console](/docs/en/server-managed-settings), claude.ai also applies it when anyone in your organization adds a marketplace from a git repository on claude.ai, as [How restrictions work](/docs/en/plugins/org) describes.

* **Scope**: `Managed`
* **Type**: array of marketplace source objects; see Allowed source types
* **Default**: unset, so users can add any marketplace. An empty array is a complete lockdown that blocks every marketplace source, including the official Anthropic marketplace

This example allows two GitHub repositories, one pinned to the `v2.0` ref, and one hosted `marketplace.json` URL:

```json managed-settings.json theme={null}
{
  "strictKnownMarketplaces": [
    { "source": "github", "repo": "acme-corp/approved-plugins" },
    { "source": "github", "repo": "acme-corp/security-tools", "ref": "v2.0" },
    { "source": "url", "url": "https://plugins.example.com/marketplace.json" }
  ]
}
```

You can also write this key as `allowedMarketplaces`; Marketplace key aliases describes how Claude Code treats the alias and which version accepts it. This key is a policy gate: it controls what users may add but registers nothing. To restrict and pre-register in one file, see Combine with `extraKnownMarketplaces`. For the user-facing view, see [Managed marketplace restrictions](/docs/en/plugins/org).

#### Allowed source types

Each entry below shows one allowlist entry per source type and the fields it accepts. Most types match exactly; `hostPattern` and `pathPattern` match by regex, and `github` entries can use an owner wildcard (section: Owner wildcards).

| Source | Example entry | Fields |
| :- | :- | :- |
| `github` | `{ "source": "github", "repo": "acme-corp/plugins", "ref": "main", "path": ".claude-plugin/marketplace.json" }` | `repo` required; `ref` is a branch, tag, or commit SHA; `path` is the [marketplace file's path](/docs/en/plugins/marketplace-reference) in the repository |
| `git` | `{ "source": "git", "url": "https://gitlab.example.com/tools/plugins.git", "ref": "production" }` | `url` required; `ref` and `path` as for `github` |
| `url` | `{ "source": "url", "url": "https://plugins.example.com/marketplace.json" }` | `url` required. For authenticated access, set the `headers` field in the marketplace's `source` object under `extraKnownMarketplaces` |
| `file` | `{ "source": "file", "path": "/opt/acme-corp/plugins/marketplace.json" }` | `path` required, the absolute path to a `marketplace.json` file |
| `directory` | `{ "source": "directory", "path": "/opt/acme-corp/approved-marketplaces" }` | `path` required, the absolute path to a directory containing `.claude-plugin/marketplace.json` |
| `hostPattern` | `{ "source": "hostPattern", "hostPattern": "^github\\.example\\.com$" }` | `hostPattern` required, a regex matched anywhere in the marketplace host; anchor it with `^` and `$` to match the whole host |
| `pathPattern` | `{ "source": "pathPattern", "pathPattern": "^/opt/approved/" }` | `pathPattern` required, a regex matched anywhere in the `path` of `file` and `directory` sources; start it with `^` to pin a prefix |
| `skills-dir` | `{ "source": "skills-dir" }` | No fields |

Some source types carry rules beyond the table:

* **`url`**: a URL marketplace downloads only the `marketplace.json` file, and Claude Code doesn't fetch plugin files by relative path from that server, so its plugins must use a [plugin source](/docs/en/plugins/marketplace-reference) other than a relative path, such as an archive URL, which can be on the same host. For plugins with relative paths, use a Git-based marketplace instead. See [Plugins with relative paths fail in URL-based marketplaces](/docs/en/plugins/troubleshooting).
* **`hostPattern`**: use it to allow every marketplace on an internal GitHub Enterprise or GitLab server without listing each repository. Claude Code matches `github` sources against `github.com`, takes the hostname from `url` sources, and takes it from `git` sources depending on the [git URL](https://git-scm.com/docs/git-clone#_git_urls)'s form:

  * A URL with a scheme, such as `https://` or `ssh://`: the hostname in the URL.
  * An SSH address without a scheme, in git's `user@host:path` form, such as `git@git.example.com:tools/plugins.git`: the host between `@` and `:`, which is the host git connects to.
  * Any other form without a scheme: no host, so no `strictKnownMarketplaces` `hostPattern` entry matches it. For a `blockedMarketplaces` `hostPattern`, Claude Code takes a host from a wider set of forms, so a blocklist entry can still match such a form. Before v2.1.234, a `strictKnownMarketplaces` `hostPattern` also matched some forms that git doesn't treat as SSH addresses.

  `file` and `directory` sources have no host and never match a `hostPattern` entry.
* **`pathPattern`**: use it to allow filesystem marketplaces alongside `hostPattern` entries for network sources. A pattern such as `"^/opt/approved/"` matches paths that start with `/opt/approved/`.
* **`skills-dir`**: any allowlist, even an empty one, stops Claude Code loading [`@skills-dir` plugins](/docs/en/plugins/loading) from both `~/.claude/skills/` and a project's `.claude/skills/`. To keep loading them, add the `{ "source": "skills-dir" }` entry and leave `strictPluginOnlyCustomization` unset. The entry has no meaning outside this key and `blockedMarketplaces`.

#### Owner wildcards

A `github` entry whose `repo` value is `"<owner>/*"` matches every repository under that GitHub owner. Owner wildcards require Claude Code v2.1.223 or later and work only in `strictKnownMarketplaces` and `blockedMarketplaces`. Everywhere else a `github` source appears, such as `extraKnownMarketplaces` or `/plugin marketplace add`, the `repo` value must name a single repository. Before v2.1.223, Claude Code compared the entry literally, so an allowlist entry matched no repository and a blocklist entry blocked nothing; single-repository entries are enforced on every version.

This entry allows any marketplace repository in the `acme-corp` organization:

```json managed-settings.json theme={null}
{
  "strictKnownMarketplaces": [
    { "source": "github", "repo": "acme-corp/*" }
  ]
}
```

Only the whole repository-name position can be a wildcard. Claude Code ignores entries such as `*`, `*/plugins`, or `acme-corp/tools-*` as invalid, so they match no repository.

The matching rules differ between the two settings:

| Rule | `strictKnownMarketplaces` | `blockedMarketplaces` |
| - | - | - |
| Matching source spellings | `owner/repo` form only. A git URL that clones the same repository doesn't match | Any spelling, including git URLs that resolve to the same github.com repository |
| Owner case | Case-sensitive | Case-insensitive |
| `ref` | Follows the exact-entry rules: an entry with a `ref` matches only sources with that exact ref, and an entry without one matches only sources that don't specify a ref | An entry without a `ref` blocks all refs of the repositories it matches |
| `path` | Looser than the exact-entry rules: an entry with a `path` requires that exact value, while an entry without one matches any path inside the repository | An entry without a `path` blocks all paths of the repositories it matches |

#### Exact matching

For every source type except owner-wildcard `github` entries and the regex-matched `hostPattern` and `pathPattern` entries, Claude Code allows a user's addition only when the marketplace source matches an entry exactly. For the git-based sources `github` and `git`, exact matching includes the optional fields:

* The `repo` or `url` must match exactly
* The `ref` field must match exactly, or both must be undefined
* The `path` field must match exactly, or both must be undefined

For example, Claude Code treats each pair below as two different sources:

* `{ "source": "github", "repo": "acme-corp/plugins" }` and `{ "source": "github", "repo": "acme-corp/plugins", "ref": "main" }`
* `{ "source": "github", "repo": "acme-corp/plugins", "path": ".claude-plugin/marketplace.json" }` and `{ "source": "github", "repo": "acme-corp/plugins" }`

#### Allow only the official marketplace

To allow the official Anthropic marketplace and nothing else, list its repository:

```json managed-settings.json theme={null}
{
  "strictKnownMarketplaces": [
    { "source": "github", "repo": "anthropics/claude-plugins-official" }
  ]
}
```

With this entry, Claude Code keeps an already-registered official marketplace available and, on a fresh machine, registers the marketplace automatically the first time you start an interactive terminal session. Automatic registration most commonly misses:

* Non-interactive environments that run before the machine's first interactive terminal session.
* Machines where Claude Code has only run through the VS Code extension.
* Machines where Claude Code already ran an interactive terminal session under a policy that blocked the marketplace, such as the empty-array lockdown. Claude Code records the blocked attempt and doesn't retry after the policy changes.

On these machines, add the marketplace to `extraKnownMarketplaces` in the same `managed-settings.json` so Claude Code registers it automatically, or run `claude plugin marketplace add anthropics/claude-plugins-official`.

#### Combine with `extraKnownMarketplaces`

The two keys do different jobs. This table compares them:

| Aspect | `strictKnownMarketplaces` | `extraKnownMarketplaces` |
| - | - | - |
| Purpose | Organizational policy enforcement | Team convenience |
| Settings file | Managed settings only | Any settings file |
| Behavior | Blocks non-allowlisted additions | Registers missing marketplaces |
| When enforced | Before network and filesystem operations | Immediately from user or managed settings; after the workspace trust dialog for a repository's files |
| Can be overridden | No, highest precedence | Yes, by higher-precedence settings |
| Source format | Direct source object | Named marketplace with a nested `source` object |

To both restrict and pre-register a marketplace for all users, set both in `managed-settings.json`:

```json managed-settings.json theme={null}
{
  "strictKnownMarketplaces": [
    { "source": "github", "repo": "acme-corp/plugins" }
  ],
  "extraKnownMarketplaces": {
    "acme-tools": {
      "source": { "source": "github", "repo": "acme-corp/plugins" }
    }
  }
}
```

With only `strictKnownMarketplaces` set, users can still add an allowed marketplace themselves with `/plugin marketplace add`. The official Anthropic marketplace is the only one Claude Code registers automatically, and only when the allowlist allows it. Allow only the official marketplace lists the machines it misses.

### `strictPluginOnlyCustomization`

Block skills, agents, hooks, and MCP servers from user and project sources. Combine it with `strictKnownMarketplaces` to choose which marketplaces users can install plugins from. Add `disableSideloadFlags` to reject the CLI flags that sideload plugins, agents, and MCP servers for a single run.

* **Scope**: `Managed`
* **Type**: `true` to lock all of them, or an array naming the ones to lock, from `"skills"`, `"agents"`, `"hooks"`, and `"mcp"`
* **Default**: unset, so nothing is locked

This example locks skills and hooks and leaves agents and MCP servers unlocked:

```json managed-settings.json theme={null}
{
  "strictPluginOnlyCustomization": ["skills", "hooks"]
}
```

If you lock any surface, Claude Code also stops loading [skills-directory plugins](/docs/en/plugins/loading), the plugin folders that users keep under `~/.claude/skills/` or `.claude/skills/`.

The four sub-key entries below list what else each surface blocks and what still loads. Claude Code ignores surface names it doesn't recognize rather than failing the settings file, so you can add new surface names before every client has updated.

### `strictPluginOnlyCustomization.skills`

Lock the `skills` surface. Claude Code stops loading skills from `~/.claude/skills/` and `.claude/skills/`, custom commands from `~/.claude/commands/` and `.claude/commands/`, and skills and commands under `--add-dir` directories. It keeps loading bundled skills, skills in the managed policy directory, and skills from plugins other than [skills-directory plugins](/docs/en/plugins/loading).

The lock also blocks [skills from MCP servers](/docs/en/mcp) that users, projects, and `--mcp-config` add. Skills from claude.ai connectors still load.

* **Scope**: `Managed`
* **Type**: the string `"skills"` in the `strictPluginOnlyCustomization` array
* **Default**: not locked

```json managed-settings.json theme={null}
{
  "strictPluginOnlyCustomization": ["skills"]
}
```

### `strictPluginOnlyCustomization.agents`

Lock the `agents` surface. Claude Code stops loading agents from `~/.claude/agents/`, `.claude/agents/`, and `--add-dir` directories. It keeps loading built-in agents, agents in the managed policy directory, and agents from plugins other than [skills-directory plugins](/docs/en/plugins/loading).

* **Scope**: `Managed`
* **Type**: the string `"agents"` in the `strictPluginOnlyCustomization` array
* **Default**: not locked

```json managed-settings.json theme={null}
{
  "strictPluginOnlyCustomization": ["agents"]
}
```

### `strictPluginOnlyCustomization.hooks`

Lock the `hooks` surface:

* **Stops running**:
  * Hooks from user, project, and local `settings.json`
  * Frontmatter hooks in personal and project skills, custom commands, and agents, and in those under `--add-dir` directories
* **Keeps running**: hooks in managed settings, and hooks from plugins other than [skills-directory plugins](/docs/en/plugins/loading)

Skills, custom commands, and agents whose frontmatter hooks stop running still load while their own surface isn't locked.

A personal or project [skill](/docs/en/skills) that declares `hooks` in its frontmatter also loses its [`allowed-tools`](/docs/en/skills) pre-approval, so your users get permission prompts for the tools that field lists. When such a skill runs in a subagent through [`context: fork`](/docs/en/skills), it keeps the pre-approval. A skill that declares no `hooks` keeps its pre-approval too.

* **Scope**: `Managed`
* **Type**: the string `"hooks"` in the `strictPluginOnlyCustomization` array
* **Default**: not locked

```json managed-settings.json theme={null}
{
  "strictPluginOnlyCustomization": ["hooks"]
}
```

### `strictPluginOnlyCustomization.mcp`

Lock the `mcp` surface. Claude Code stops loading MCP servers from `~/.claude.json` and `.mcp.json`. It keeps loading [`managed-mcp.json`](/docs/en/managed-mcp) servers, servers from `managedMcpServers`, and MCP servers from plugins other than [skills-directory plugins](/docs/en/plugins/loading).

* **Scope**: `Managed`
* **Type**: the string `"mcp"` in the `strictPluginOnlyCustomization` array
* **Default**: not locked

```json managed-settings.json theme={null}
{
  "strictPluginOnlyCustomization": ["mcp"]
}
```

### `enabledPlugins`

Turn individual [plugins](/docs/en/plugins/overview) on or off, keyed by `plugin-name@marketplace-name`.

A marketplace plugin with no entry at any scope stays off, and when you install one, Claude Code writes its entry from [`defaultEnabled`](/docs/en/plugins/manifest-reference). For a plugin loaded another way, such as with `--plugin-dir`, see [how each plugin origin turns on or off](/docs/en/plugins/loading). When you enable or disable a plugin with `/plugin` or `claude plugin enable`, Claude Code writes this key for you.

* **Scope**: `Any file`
* **Type**: object mapping `plugin-name@marketplace-name` to a Boolean
* **Default**: unset

This example enables two plugins from the `team-tools` marketplace and disables one from `personal`:

```json settings.json theme={null}
{
  "enabledPlugins": {
    "code-formatter@team-tools": true,
    "deployment-tools@team-tools": true,
    "experimental-features@personal": false
  }
}
```

Each scope serves a different purpose:

* **User settings**: your personal plugin preferences
* **Project settings**: plugins turned on for everyone in the repository. This doesn't install them, so each user [installs them](/docs/en/plugins/org).
* **Local settings**: per-machine overrides, gitignored when Claude Code saves a setting there
* **Managed settings**: organization-wide policy. A plugin set to `false` here is blocked from installation at every scope and hidden from the marketplace

Project settings take precedence over user settings, so setting a plugin to `false` in `~/.claude/settings.json` doesn't disable a plugin that the project's `.claude/settings.json` enables. To opt out of a project-enabled plugin on your machine, set it to `false` in `.claude/settings.local.json` instead. Plugins force-enabled by managed settings can't be disabled this way, since managed settings override local settings.

### `extraKnownMarketplaces`

Register additional plugin marketplaces by name, so that people who open the repository, or everyone your managed settings reach, get the marketplace without adding it themselves. Claude Code registers each marketplace it doesn't already know. Whether a plugin that `enabledPlugins` names from it installs depends on the plugin's source and which file enables it; [Enabled in project settings but not installed](/docs/en/plugins/loading) has the rules.

* **Scope**: `Any file`. Claude Code honors entries in a repository's `.claude/settings.json` or `.claude/settings.local.json` only after you accept the workspace trust dialog for that folder; in a folder you haven't trusted, including a `-p` run there, it ignores them without a message.
* **Type**: object mapping a marketplace name to an object with a `source` object and an optional `autoUpdate` Boolean
* **Default**: unset

This example registers a GitHub marketplace and a marketplace from a self-hosted git URL:

```json settings.json theme={null}
{
  "extraKnownMarketplaces": {
    "acme-tools": {
      "source": {
        "source": "github",
        "repo": "acme-corp/claude-plugins"
      }
    },
    "security-plugins": {
      "source": {
        "source": "git",
        "url": "https://git.example.com/security/plugins.git"
      }
    }
  }
}
```

[What runs before you trust a folder](/docs/en/permissions) compares the trust gate with the other content a repository can supply. You can also write this key as `additionalMarketplaces`; see Marketplace key aliases.

Set `"autoUpdate": true` alongside `source` to include that marketplace and its installed plugins in [background auto-update](/docs/en/plugins/loading). When omitted, `claude-plugins-official` and most other official Anthropic marketplaces default to `true`, and third-party marketplaces default to `false`. See [Configure auto-updates](/docs/en/plugins/install).

When more than one settings file defines a marketplace entry under the same name, Claude Code uses the entry from the [highest-precedence file](/docs/en/settings) whole. That entry replaces the lower-precedence entry and inherits none of its fields, so a redefinition can't combine one file's `source.headers` credential with a URL another file controls. Before v2.1.228, Claude Code merged same-name entries field by field, so an entry in a higher-precedence file could inherit fields it didn't set, including another file's `headers`.

#### Marketplace source types

The `source` object takes one of these forms:

* **`github`**: a GitHub repository, with `repo`
* **`git`**: a git repository, with `url`
* **`url`**: a direct URL to a `marketplace.json` file, with `url` and optional `headers` and `headersHelper` for authenticated access. `headersHelper` names a command that prints headers whose values are too short-lived to list in `headers`, and requires Claude Code v2.1.238 or later
* **`file`**: a local path to a `marketplace.json` file, with `path`
* **`directory`**: a local filesystem path, with `path`. Use it for development, or for a marketplace your organization [deploys to each machine](/docs/en/plugins/mods/admin).
* **`settings`**: an inline marketplace declared directly in the settings file without a hosted repository, with `name` and `plugins`

The `git` source type works with any git hosting service, including self-hosted GitLab and Bitbucket. Claude Code clones the repository with git's prompts turned off, using the machine's configured credential helpers or SSH keys. A provider token such as `GITHUB_TOKEN` takes effect through a credential helper that reads it. See [Private repositories](/docs/en/plugins/host-marketplace) for setup details.

For `github` and `git` sources, Claude Code skips [Git LFS](https://git-lfs.com) content when it clones the marketplace repository to add or update it. LFS-tracked files are checked out as pointer files.

The `skipLfs` field inside the `source` object is accepted and has no effect. Before v2.1.274, Claude Code downloaded LFS content unless you set `"skipLfs": true`.

For a `url` source, set `headersHelper` inside the `source` object when the credential in `headers` expires and a command has to produce a fresh one. Requires Claude Code v2.1.238 or later. For what the command must print and where Claude Code runs it, see [Write the headersHelper command](/docs/en/plugins/host-marketplace), and for the cases where Claude Code doesn't run it, see [When Claude Code skips a headersHelper command](/docs/en/plugins/host-marketplace). Once you set `headersHelper` on an `https://` marketplace URL, Claude Code runs the command at two points, reusing one run's output for up to 60 seconds:

* Before each fetch of that marketplace's `marketplace.json`, including a later refresh. Claude Code sends the printed headers with that fetch.
* Before each plugin archive download on the marketplace URL's origin, meaning the same scheme, host, and port. Claude Code sends the output with that download, and no other download gets the headers.

Claude Code ignores any `headersHelper` set in the `.claude/settings.json` or `.claude/settings.local.json` of a directory you add with [`--add-dir`](/docs/en/permissions), on a `url` source and on an inline plugin entry alike, and sends only the fixed `headers` set in that file. [How users accept a headersHelper command](/docs/en/plugins/host-marketplace) covers the other settings files.

Plugins listed in a `settings` source must reference external sources such as GitHub or npm, and the `name` must match the marketplace key. You still enable each plugin separately in `enabledPlugins`. This example declares one plugin inline:

```json settings.json theme={null}
{
  "extraKnownMarketplaces": {
    "team-tools": {
      "source": {
        "source": "settings",
        "name": "team-tools",
        "plugins": [
          {
            "name": "code-formatter",
            "source": {
              "source": "github",
              "repo": "acme-corp/code-formatter"
            }
          }
        ]
      }
    }
  }
}
```

A plugin entry under `source: 'settings'` whose own `source` is an [`archive`](/docs/en/plugins/marketplace-reference) can set `headers` for the archive download. If the value you would put in `headers` is short-lived, such as a token your registry mints on request, set a `headersHelper` command instead. An entry may set both. Both fields require Claude Code v2.1.238 or later.

Claude Code sends the entry's `headers`, and whatever the command prints, with that plugin's archive download and with no other download. Claude Code runs the command only when a user [installs or updates that one plugin by itself](/docs/en/plugins/host-marketplace). Three further rules depend on which file holds the entry:

* **`strict`**: unlike an entry in a marketplace's `marketplace.json`, an entry in settings doesn't need `"strict": false`, because a settings file carries no manifest fields to inline. See [Strict mode](/docs/en/plugins/marketplace-reference).
* **Folder trust**: for an entry in a project's `.claude/settings.json` or `.claude/settings.local.json`, Claude Code runs the command only after the user has also [trusted that folder](/docs/en/permissions).
* **Header filter**: Claude Code drops [request-routing and client-identity header names](/docs/en/plugins/host-marketplace) from an entry in a project's `.claude/settings.json` or `.claude/settings.local.json`, because a repository can supply those files. Claude Code applies the same filter to a catalog entry and to an entry in an `--add-dir` directory's settings, and no filter to an entry in your user settings, a `--settings` file, or managed settings.

#### Marketplace key aliases

On Claude Code v2.1.232 or later, you can write `extraKnownMarketplaces` as `additionalMarketplaces` and `strictKnownMarketplaces` as `allowedMarketplaces`. Claude Code treats each alias as follows:

* Earlier versions ignore the alias, so keep the canonical spelling in a file that older versions also read, such as a managed settings file for a fleet with mixed Claude Code versions.
* In any settings file that accepts the canonical key, Claude Code reads the alias exactly as it reads the canonical key.
* Claude Code may rewrite `additionalMarketplaces` to `extraKnownMarketplaces` when it updates the file.
* If you set both spellings in one file, Claude Code uses the canonical value and ignores the alias.

### `pluginConfigs`

Store the non-sensitive answers you give a plugin's [`userConfig`](/docs/en/plugins/manifest-reference) configuration dialog, keyed by plugin ID. Claude Code writes this key to your user settings when you fill in the dialog, so you don't need to edit it by hand. Claude Code stores sensitive options in the macOS Keychain instead, falling back to `~/.claude/.credentials.json` when the Keychain rejects the write; on platforms without a supported keychain, it stores them in `~/.claude/.credentials.json`.

* **Scope**: `User or managed`
* **Type**: object mapping a plugin ID to an object with an `options` field, mapping each option name to a string, number, Boolean, or array of strings, and an optional `mcpServers` field holding per-server user configuration values in the same shape
* **Default**: unset

This example stores the `api_endpoint` option for the `deployer` plugin from `acme-tools`:

```json settings.json theme={null}
{
  "pluginConfigs": {
    "deployer@acme-tools": {
      "options": {
        "api_endpoint": "https://api.example.com"
      }
    }
  }
}
```

Built-in plugins store their options under the same key with an `@builtin` suffix. For example, the [**Project instructions**](/docs/en/memory) setting that controls whether Claude Code reads `AGENTS.md` files is `pluginConfigs["cc-plugin-agents-md@builtin"].options.instructionFiles`. Before v2.1.285, the plugin's ID was `agents-md@builtin`. Later versions read an entry under either ID.

Claude Code ignores project and local entries because it substitutes these values into plugin hook, MCP, and LSP configurations, and a cloned repository must not be able to supply them.

### `prependPlugins`

List the managed plugins whose [mods](/docs/en/plugins/mods/overview) run before every mod a user installs, in the listed order. When you set this key in managed settings, name `sec-default@builtin` in the list to keep the built-in guard. In managed settings, Claude Code skips an id whose plugin doesn't count as your organization's. See [Install your organization's mods and set the order](/docs/en/plugins/mods/admin) for those conditions and for how the two ordering keys work together.

* **Scope**: `User or managed`. Claude Code reads the key from managed settings. It reads the key from user settings only on a machine with no managed settings or `managed-mcp.json` file, in a session whose credential isn't a Team or Enterprise `/login`. It ignores the key in project and local settings and in a `--settings` file.
* **Type**: array of `plugin-name@marketplace-name` strings
* **Default**: unset

```json managed-settings.json theme={null}
{
  "extraKnownMarketplaces": {
    "acme-tools": {
      "source": { "source": "directory", "path": "/opt/acme/claude-plugins" }
    }
  },
  "enabledPlugins": { "acme-guard@acme-tools": true },
  "prependPlugins": ["acme-guard@acme-tools", "sec-default@builtin"]
}
```

### `appendPlugins`

List the managed plugins whose [mods](/docs/en/plugins/mods/overview) run after every mod a user installs, in the listed order. An id listed in both `prependPlugins` and `appendPlugins` is prepended. In managed settings, Claude Code skips an id whose plugin doesn't [count as your organization's](/docs/en/plugins/mods/admin).

* **Scope**: `User or managed`. Claude Code reads the key from managed settings. It reads the key from user settings only on a machine with no managed settings or `managed-mcp.json` file, in a session whose credential isn't a Team or Enterprise `/login`. It ignores the key in project and local settings and in a `--settings` file.
* **Type**: array of `plugin-name@marketplace-name` strings
* **Default**: unset

```json managed-settings.json theme={null}
{
  "extraKnownMarketplaces": {
    "acme-tools": {
      "source": { "source": "directory", "path": "/opt/acme/claude-plugins" }
    }
  },
  "enabledPlugins": { "acme-audit@acme-tools": true },
  "appendPlugins": ["acme-audit@acme-tools"]
}
```

## MCP

Control which MCP servers Claude Code connects to and which an organization allows. See [Connect to external tools with MCP](/docs/en/mcp) and [Managed MCP configuration](/docs/en/managed-mcp).

### `allowAllClaudeAiMcps`

Load the [claude.ai connectors](/docs/en/mcp) Claude Code fetches itself alongside a deployed `managed-mcp.json`. Without this key, `managed-mcp.json` takes exclusive control of MCP servers and suppresses those connectors.

* **Scope**: `Managed`. Users can't re-enable connectors that exclusive control suppressed.
* **Type**: Boolean
  * `true`: Claude Code loads the claude.ai connectors alongside a deployed `managed-mcp.json`
  * `false`: a deployed `managed-mcp.json` takes exclusive control of MCP servers and suppresses the claude.ai connectors [Claude Code fetches itself](/docs/en/mcp)
* **Default**: `false`, so a deployed `managed-mcp.json` suppresses the claude.ai connectors Claude Code fetches itself

```json managed-settings.json theme={null}
{
  "allowAllClaudeAiMcps": true
}
```

`allowedMcpServers` and `deniedMcpServers` still apply to the connectors this key loads. Connectors delivered to a [cloud session](/docs/en/claude-code-on-the-web) whose host carries a `managed-mcp.json`, such as a self-hosted runner, stay suppressed. See [Allow claude.ai connectors alongside the managed set](/docs/en/managed-mcp).

### `allowClaudeInChromeWithManagedMcp`

Let the built-in [Claude in Chrome](/docs/en/chrome) server run alongside a deployed `managed-mcp.json`. Without this key, a deployed `managed-mcp.json` blocks Claude in Chrome in terminal sessions. Requires Claude Code v2.1.282 or later.

* **Scope**: `Managed`, from the device's own managed settings only: an MDM-deployed plist or HKLM registry key, or a system `managed-settings.json` file. Claude Code ignores it in server-managed settings, in the user-writable HKCU registry, and in user or project settings.
* **Type**: Boolean
  * `true`: the built-in Claude in Chrome server can run alongside a deployed `managed-mcp.json`
  * `false`: a deployed `managed-mcp.json` blocks Claude in Chrome in terminal sessions
* **Default**: `false`, so a deployed `managed-mcp.json` blocks Claude in Chrome in terminal sessions

```json managed-settings.json theme={null}
{
  "allowClaudeInChromeWithManagedMcp": true
}
```

A `deniedMcpServers` entry for `claude-in-chrome` still blocks the server with this key on. See [Allow Claude in Chrome alongside the managed set](/docs/en/managed-mcp).

### `allowedMcpServers`

Allowlist the MCP servers people can add. Claude Code blocks any server that doesn't match an entry wherever it's defined, including plugin servers, servers a user passes with `--mcp-config`, and servers from claude.ai. For the servers it doesn't block, see [Servers that skip the allowlist check](/docs/en/managed-mcp).

[Some servers skip the allowlist](/docs/en/managed-mcp), such as `managedMcpServers` entries. A [Claude Tag](/docs/en/claude-tag) session's Slack tools skip it on v2.1.268 or later. A matching denylist entry in managed or user settings still blocks a `managedMcpServers` entry or those Slack tools.

* **Scope**: `Any file`. For servers users add, entries from every file merge into one allowlist unless `allowManagedMcpServersOnly` is set. To keep users from adding entries, deploy both keys in managed settings.
* **Type**: array of objects, each with exactly one key. Use `serverName`, a string limited to letters, numbers, hyphens, and underscores; `serverCommand`, an array of the command and its arguments matched exactly; or `serverUrl`, a URL pattern with `*` wildcards
* **Default**: unset, so the `deniedMcpServers` setting and [other MCP restrictions](/docs/en/managed-mcp) decide which servers are blocked; an empty merged list blocks every server users add

This example allows only the stdio server that the listed `npx` command starts:

```json settings.json theme={null}
{
  "allowedMcpServers": [
    { "serverCommand": ["npx", "-y", "@modelcontextprotocol/server-filesystem"] }
  ]
}
```

Once the allowlist contains any `serverCommand` entry, a stdio server must match a `serverCommand` entry. Once the allowlist contains any `serverUrl` entry, a remote server must match a `serverUrl` entry. See [Policy-based control with allowlists and denylists](/docs/en/managed-mcp).

### `allowManagedMcpServersOnly`

Make the managed allowlist the only one that applies. Users can still block servers with `deniedMcpServers` entries in their user settings.

* **Scope**: `Managed`
* **Type**: Boolean
  * `true`: Claude Code reads `allowedMcpServers` from managed settings alone and ignores allowlists in user, project, and local settings
  * `false`: allowlists from every settings scope merge
* **Default**: `false`

This example locks the allowlist to managed settings and allows only the server named `github`:

```json managed-settings.json theme={null}
{
  "allowManagedMcpServersOnly": true,
  "allowedMcpServers": [
    { "serverName": "github" }
  ]
}
```

Users can still add MCP servers of their own; only servers that match the managed allowlist load. See [Restrict the allowlist to managed settings only](/docs/en/managed-mcp).

### `deniedMcpServers`

Block specific MCP servers. An entry in managed or user settings blocks a matching server that Claude Code [loads itself](/docs/en/managed-mcp). The entry can block servers from `managed-mcp.json` or `managedMcpServers`, and the claude.ai connectors [Claude Code fetches itself](/docs/en/mcp).

* **Scope**: `Any file`. For servers users add, entries from every file merge into one denylist. Deploy entries in managed settings to enforce them.
* **Type**: array of objects, each with exactly [one key](/docs/en/managed-mcp): `serverName`, `serverCommand`, or `serverUrl`. Denylist `serverName` entries also accept a claude.ai connector's display name, such as `"claude.ai Slack"`
* **Default**: unset, so no server is blocked; an empty array also blocks nothing

```json settings.json theme={null}
{
  "deniedMcpServers": [
    { "serverName": "filesystem" }
  ]
}
```

A denied server stays blocked even if it matches an `allowedMcpServers` entry. See [Policy-based control with allowlists and denylists](/docs/en/managed-mcp).

### `desktopMcpServersListScope`

Choose where the desktop app checks the [MCP servers that users add to it](/docs/en/managed-mcp) against your managed `allowedMcpServers` and `deniedMcpServers` lists. Requires Claude Desktop v6.28899.2 or later.

* **Scope**: `Managed`. Set it, with the same value, in each source that contains your lists, apart from a [Claude apps gateway policy](/docs/en/claude-apps-gateway-config), and nowhere else
* **Type**: string
  * `"code"`: both lists, in local Code tab sessions
  * `"all"`: both lists, in local Code tab sessions. Also in Chat and Cowork, for servers in `claude_desktop_config.json` but not desktop extensions. In Claude Desktop v7.37095.0 or later, also in SSH sessions
  * `"off"`: the denylist only, in local Code tab sessions
* **Default**: unset, which counts as `"code"`

To use `"off"`, set it in server-managed settings or in an MDM or OS-level policy. Use a managed settings file only on a device with no MDM or OS-level policy and no [Claude Code value in the HKCU registry](/docs/en/managed-settings). If you set it elsewhere, or set `managedSourcesBehavior` to `"merge"` in any managed source, Claude Desktop can read `"off"` as `"all"`.

This example also checks `claude_desktop_config.json` servers in Chat and Cowork against your allowlist:

```json managed-settings.json theme={null}
{
  "allowedMcpServers": [{ "serverName": "tickets" }],
  "desktopMcpServersListScope": "all"
}
```

### `disableDirectMcpSkills`

Turn [skills from MCP servers](/docs/en/mcp) on or off for your organization. This key covers every server except claude.ai connectors. For connectors, an Owner uses the **Skills over MCP** switch in [**Organization settings > Connectors**](https://claude.ai/admin-settings/connectors) instead. Skills from MCP servers require Claude Code v2.1.331 or later, or v2.1.347 or later for connectors.

On January 21, 2027, MCP skills [turn on by default for Team and Enterprise plans](/docs/en/mcp). To keep MCP skills off for servers other than connectors, set this key to `true` before that date.

* **Scope**: `Managed`. If you use several [managed sources](/docs/en/managed-settings), set `false` in the highest-ranked one. Claude Code ignores a `false` in the Windows HKCU registry
* **Type**: Boolean
  * `true`: turns off skills from these servers. The servers keep their tools, and claude.ai connectors keep their skills
  * `false`: on Team and Enterprise plans, allows these skills. They stay off for servers you lock out with `strictPluginOnlyCustomization`, and if your organization isn't [eligible](/docs/en/mcp). On other plans, `false` is the same as unset
  * `false` on a cloud provider: allows these skills in Claude Code v2.1.347 or later. Read the [endpoint and compliance checks](/docs/en/mcp) first
* **Default**: unset. These skills are off on cloud providers and for Team and Enterprise members who sign in to claude.ai with `/login`. For other sign-ins, see [MCP skill availability](/docs/en/mcp)

This example allows these skills:

```json managed-settings.json theme={null}
{
  "disableDirectMcpSkills": false
}
```

If any [admin source](/docs/en/managed-settings) sets `true`, the skills stay off.

Anthropic doesn't scan these skills. They can contain instructions or code that cause Claude to take unintended actions, including through [prompt injection](/docs/en/security). Set this to `false` only if you trust the servers your members add.

### `disableClaudeAiConnectors`

Turn off the [claude.ai MCP connectors](/docs/en/mcp) [Claude Code fetches itself](/docs/en/mcp). A `true` in any settings file applies, so a project-level `false` can't override a user- or managed-level `true`.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: Claude Code turns those connectors off
  * `false`: the same as unset; Claude Code fetches your connectors unless another settings file or `ENABLE_CLAUDEAI_MCP_SERVERS` turns them off
* **Default**: `false`, so Claude Code fetches your connectors
* **Per-session overrides**: [`ENABLE_CLAUDEAI_MCP_SERVERS`](/docs/en/env-vars) set to `false` turns connectors off for one session; whichever of the two turns them off, the other can't turn them back on

```json settings.json theme={null}
{
  "disableClaudeAiConnectors": true
}
```

Servers you pass explicitly with `--mcp-config` are unaffected. To block individual connectors instead of all of them, use `deniedMcpServers`. See [Disable claude.ai connectors](/docs/en/mcp).

### `disabledMcpjsonServers`

Reject specific servers defined in a project's `.mcp.json` file so Claude Code never connects them or asks you to approve them. A rejection in any settings file applies, including a project `.claude/settings.json` checked into the repository.

* **Scope**: `Any file`
* **Type**: array of strings, the server names as they appear in `.mcp.json`
* **Default**: unset

```json settings.json theme={null}
{
  "disabledMcpjsonServers": ["filesystem"]
}
```

When you reject a server in the approval dialog, Claude Code writes this key to `.claude/settings.local.json`, and the server's [status](/docs/en/mcp) shows as rejected. Rejection takes precedence over `enabledMcpjsonServers` and `enableAllProjectMcpServers`.

### `enableAllProjectMcpServers`

Approve every MCP server defined in project `.mcp.json` files without a prompt. Claude Code writes this key to `.claude/settings.local.json` when you choose to approve all servers in the approval dialog.

* **Scope**: `Any file`. In a folder whose trust dialog you haven't accepted, Claude Code honors it from user settings, managed settings, and `--settings` and ignores it in the shared project file, both in the session and for `claude mcp list` and `claude mcp get`; [Project server approvals and workspace trust](/docs/en/mcp) says when an untracked `.claude/settings.local.json` counts too.
* **Type**: Boolean
  * `true`: Claude Code approves every MCP server defined in project `.mcp.json` files without a prompt
  * `false`: interactive terminal sessions ask you to approve each [pending](/docs/en/mcp) server. See [Project scope](/docs/en/mcp) for some sessions that connect it without asking and how to keep it out. In a trusted folder, a `false` in a higher-precedence file overrides a `true` in a lower one; in a folder you haven't trusted, a `true` in any honored file is enough
* **Default**: unset, so interactive terminal sessions ask the same way

```json settings.json theme={null}
{
  "enableAllProjectMcpServers": true
}
```

A `disabledMcpjsonServers` entry still rejects a server.

### `enabledMcpjsonServers`

Approve specific servers defined in project `.mcp.json` files so Claude Code connects them without asking. Claude Code writes this key to `.claude/settings.local.json` when you approve a server in the approval dialog.

* **Scope**: `Any file`. In a folder whose trust dialog you haven't accepted, Claude Code honors it from user settings, managed settings, and `--settings` and ignores it in the shared project file, both in the session and for `claude mcp list` and `claude mcp get`; [Project server approvals and workspace trust](/docs/en/mcp) says when an untracked `.claude/settings.local.json` counts too.
* **Type**: array of strings, the server names as they appear in `.mcp.json`
* **Default**: unset

This example approves the `memory` and `github` servers from the project's `.mcp.json`:

```json settings.json theme={null}
{
  "enabledMcpjsonServers": ["memory", "github"]
}
```

A `disabledMcpjsonServers` entry still rejects a server.

### `managedMcpServers`

Provide remote MCP servers to every user from managed settings. Users keep the servers they add themselves and can't edit or remove the ones you provide. Requires Claude Code v2.1.259 or later.

* **Scope**: `Managed`. Claude Code drops the key with a warning in user, project, and local settings, and doesn't read it in the Claude Desktop app's Code tab on a third-party deployment or in the app's Cowork sessions, where Claude Desktop supplies and locks those sessions' MCP servers itself.
* **Type**: object keyed by server name. Each entry has the `.mcp.json` shape for an `http` or `sse` server: a required `https://` `url`, and optionally `headers`, `oauth`, and the other HTTP and SSE options. Claude Code drops entries that fail validation, and [What an entry can contain](/docs/en/managed-mcp) lists the conditions
* **Default**: unset, so managed settings provide no servers

This example provides one HTTP server named `search`:

```json managed-settings.json theme={null}
{
  "managedMcpServers": {
    "search": {
      "type": "http",
      "url": "https://search.example.com/mcp"
    }
  }
}
```

For precedence, how provided servers combine with `managed-mcp.json` and the allow and deny lists, and what users see, see [Provide servers through managed settings](/docs/en/managed-mcp).

## Agents, sessions, and worktrees

Set the default agent, control teammates and cross-session messaging, and configure worktrees. See [Subagents](/docs/en/sub-agents) and [Worktrees](/docs/en/worktrees).

### `agent`

Run the main thread as a named [subagent](/docs/en/sub-agents), so Claude Code applies that subagent's system prompt, tool restrictions, and model to your session. The same key sets the default agent for sessions you dispatch from `claude agents`.

* **Scope**: `Any file`
* **Type**: string, the name of a built-in or custom agent
* **Default**: unset
* **Per-session overrides**: `--agent` takes precedence over this key for one session

```json settings.json theme={null}
{
  "agent": "code-reviewer"
}
```

### `crossSessionInbound`

Choose what this session does with [messages arriving from your other Claude Code sessions](/docs/en/cross-session-messaging).

* **Scope**: `Any file`. A project or local value applies only when it's stricter than the value managed settings, the `--settings` flag, or user settings give.
* **Type**: string, one of:
  * `"accept"`: Claude Code delivers the message to Claude
  * `"hold"`: Claude Code shows a notice for the message without delivering it
  * `"refuse"`: Claude Code drops the message
* **Default**: unset, so Claude Code [decides per message](/docs/en/cross-session-messaging)

```json settings.json theme={null}
{
  "crossSessionInbound": "hold"
}
```

The trusted sources are managed settings, the `--settings` flag, and user settings. Claude Code reads them in that order and applies the first value found. `refuse` is stricter than `hold`, and `hold` is stricter than `accept`. When none of the trusted sources sets a value, a project or local `hold` or `refuse` still applies, replacing the per-message default.

Claude Code [warns](/docs/en/errors) when you set a value it doesn't recognize. While that value is present in a user, project, local, or `--settings` file, Claude Code holds inbound messages, even when a source that takes precedence sets `accept`. A `refuse` that another source sets still applies. Fix or remove the value to clear the hold.

When the unrecognized value is in [managed settings](/docs/en/managed-settings), Claude Code instead treats it as `refuse` until an administrator fixes it. Before v2.1.248, Claude Code ignored an unrecognized value without warning.

### `disableAgentView`

Turn off [background agents and agent view](/docs/en/agent-view): `claude agents`, `--bg`, `/background`, and the on-demand supervisor. Set it in [managed settings](/docs/en/managed-settings) to enforce it for an organization.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: Claude Code turns off `claude agents`, `--bg`, `/background`, and the on-demand supervisor
  * `false`: agent view is available
* **Default**: unset, so agent view is available
* **Per-session overrides**: [`CLAUDE_CODE_DISABLE_AGENT_VIEW`](/docs/en/env-vars) turns agent view off for one session; whichever of the two turns it off, the other can't turn it back on

```json settings.json theme={null}
{
  "disableAgentView": true
}
```

### `isolatePeerMachines`

Require your explicit approval before Claude's `SendMessage` reaches one of your sessions beyond this machine; see [Require approval for cross-machine messages](/docs/en/cross-session-messaging). The approval prompt appears even in [`bypassPermissions` mode](/docs/en/permission-modes).

* **Scope**: `Any file`. A `true` from any scope applies, so a checked-in project file can turn the requirement on but not off.
* **Type**: Boolean
  * `true`: Claude Code asks for your approval before Claude's `SendMessage` reaches one of your sessions beyond this machine
  * `false`: cross-machine messages don't prompt
* **Default**: unset, so cross-machine messages don't prompt

```json settings.json theme={null}
{
  "isolatePeerMachines": true
}
```

The cross-machine `SendMessage` approval requires Claude Code v2.1.224 or later.

### `processWrapper`

On macOS and Linux, place a corporate launcher command in front of the [background processes Claude Code starts](/docs/en/corporate-launcher). Claude Code runs the launcher with its own command line appended, so the launcher must exec into Claude Code; see [Run Claude Code behind a corporate launcher](/docs/en/corporate-launcher) for the launcher contract. Requires Claude Code v2.1.210 or later.

* **Scope**: `User or managed`
* **Type**: string, the launcher command as an argv prefix, such as an absolute path with optional arguments
* **Default**: unset, so background processes start unwrapped
* **Per-session overrides**: [`CLAUDE_CODE_PROCESS_WRAPPER`](/docs/en/env-vars) takes precedence over this key for one session

```json settings.json theme={null}
{
  "processWrapper": "/opt/corp/launcher --profile claude"
}
```

Claude Code ignores the launcher on Windows and starts every process unwrapped. Requires Claude Code v2.1.210 or later.

### `teammateMode`

Choose where Claude Code shows [agent team](/docs/en/agent-teams) teammates: inside your main terminal pane, or in split panes when your terminal supports them. See [Choose a display mode](/docs/en/agent-teams).

* **Scope**: `Any file`. Claude Code also reads a value left in `~/.claude.json` by older versions.
* **Type**: string, one of:
  * `"in-process"`: teammates run inside your main terminal pane
  * `"auto"`: split panes when you're running inside tmux, or inside iTerm2 with `it2` on your `PATH` or tmux installed; in-process otherwise
  * `"tmux"`: on macOS, Linux, or WSL, split panes using tmux or iTerm2, detected from your terminal
  * `"iterm2"`: iTerm2 native split panes through the `it2` CLI
* **Default**: `"in-process"`
* **Per-session overrides**: `--teammate-mode` takes precedence over this key for one session

```json settings.json theme={null}
{
  "teammateMode": "auto"
}
```

### `worktree`

Configure how Claude Code creates and manages [git worktrees](/docs/en/worktrees) for `--worktree`, the `EnterWorktree` tool, and isolated subagents and background sessions.

* **Scope**: `Any file`, except `location`
* **Type**: object with `baseRef`, `symlinkDirectories`, `sparsePaths`, `bgIsolation`, and `location`
* **Default**: unset

This example branches new worktrees from your current `HEAD` and symlinks `node_modules` into each one:

```json settings.json theme={null}
{
  "worktree": {
    "baseRef": "head",
    "symlinkDirectories": ["node_modules"]
  }
}
```

To copy gitignored files like `.env` into new worktrees, add a [`.worktreeinclude` file](/docs/en/worktrees) to your project root instead of a setting.

### `worktree.baseRef`

Choose which ref new worktrees branch from. `"fresh"` branches from `origin/<default-branch>` for a clean tree matching the remote; `"head"` branches from your current local `HEAD`, so unpushed commits and feature-branch state are present in the worktree.

* **Scope**: `Any file`
* **Type**: string, one of:
  * `"fresh"`: new worktrees branch from `origin/<default-branch>`
  * `"head"`: new worktrees branch from your current local `HEAD`, including unpushed commits
* **Default**: `"fresh"`

```json settings.json theme={null}
{
  "worktree": {
    "baseRef": "head"
  }
}
```

Inside a linked worktree, `"head"` resolves to that worktree's `HEAD`, not the main checkout's.

### `worktree.symlinkDirectories`

Symlink directories from the main repository into git worktrees that the `--worktree` flag, `EnterWorktree` tool, [isolated subagents](/docs/en/worktrees), and background sessions create, so you don't duplicate large directories on disk.

* **Scope**: `Any file`
* **Type**: array of strings, directory paths relative to the repository root
* **Default**: unset, so Claude Code symlinks no directories

This example symlinks `node_modules` and `.cache` from the main repository:

```json settings.json theme={null}
{
  "worktree": {
    "symlinkDirectories": ["node_modules", ".cache"]
  }
}
```

### `worktree.sparsePaths`

Check out the listed directories through git sparse-checkout, in the git worktrees that the `--worktree` flag, the `EnterWorktree` tool, [isolated subagents](/docs/en/worktrees), and background sessions create. Claude Code writes those directories plus root-level files to disk, which is faster in large monorepos; see [Check out only the directories you need](/docs/en/large-codebases).

* **Scope**: `Any file`
* **Type**: array of strings, directory paths relative to the repository root
* **Default**: unset, so each worktree checks out the whole tree

Include `.claude` in the list so that each worktree also has the repository's `.claude/settings.json` and `.claude/rules/`.

This example checks out `.claude`, `packages/my-app`, and `shared/utils`, plus root-level files:

```json settings.json theme={null}
{
  "worktree": {
    "sparsePaths": [".claude", "packages/my-app", "shared/utils"]
  }
}
```

While a sparse worktree exists, git enables `extensions.worktreeConfig` in the repository's shared `.git/config`.

### `worktree.bgIsolation`

Choose how [background sessions](/docs/en/agent-view) isolate their file edits. If you moved a session to the background with `←` or `/background`, that session edits files in place whatever this key says. Set `"none"` for a repository where git worktrees are impractical.

* **Scope**: `Any file`
* **Type**: string, one of:
  * `"worktree"`: Claude Code blocks `Edit` and `Write` under the session's current directory in the main checkout until the session calls the `EnterWorktree` tool
  * `"none"`: background jobs edit the working copy directly
* **Default**: `"worktree"`

```json settings.json theme={null}
{
  "worktree": {
    "bgIsolation": "none"
  }
}
```

Outside a git repository, a [`WorktreeCreate` hook](/docs/en/worktrees) that fails releases the block so the session can edit the working directory in place.

### `worktree.location`

Choose the folder on a remote machine where [Desktop SSH sessions](/docs/en/desktop-ssh) create their worktrees, instead of `<project-root>/.claude/worktrees/`. Only the desktop app reads this key: `--worktree`, the `EnterWorktree` tool, isolated subagents, and background sessions ignore it. Requires Claude Desktop v1.44121.0 or later.

* **Scope**: `User`, in `~/.claude/settings.json` on the remote machine
* **Type**: string, an absolute path or one that starts with `~/`
* **Default**: unset, so worktrees go inside the project

This example sets the folder to `~/worktrees`:

```json settings.json theme={null}
{
  "worktree": {
    "location": "~/worktrees"
  }
}
```

A **Worktree folder** set on the SSH connection in Desktop takes precedence. If your organization restricts which folders sessions may use, Desktop keeps worktrees inside the project.

## Remote, desktop, and notifications

Configure Remote Control, cloud environments, the desktop app, and the notifications Claude Code sends when it needs you. See [Remote Control](/docs/en/remote-control).

### `agentPushNotifEnabled`

Allow Claude to send a push notification to your phone when it decides one is worth sending, for example when a long task finishes. In a local session, Claude can send one while [Remote Control](/docs/en/remote-control) is connected. Appears in `/config` as **Push when Claude decides**.

* **Scope**: `Any file`. Claude Code also reads a value left in `~/.claude.json` by older versions.
* **Type**: Boolean
* **Default**: unset, so Claude Code uses the value saved to your account, or `false` if none is saved

```json settings.json theme={null}
{
  "agentPushNotifEnabled": true
}
```

You don't receive notifications with this key alone. To set them up, follow the steps in [Mobile push notifications](/docs/en/remote-control).

If you run sessions under a [`claude remote-control`](/docs/en/remote-control) server, they follow the value saved to your account rather than this key. To change that value, run `/config` in a Claude Code session in your terminal and turn **Push when Claude decides** on or off. If the toggle already shows the value you want, change it and change it back so that Claude Code saves that value to your account.

### `awaySummaryEnabled`

Show a one-line session recap when you return to the terminal after a few minutes away. Set it to `false`, or turn off **Session recap** in `/config`, to stop the recap.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: you see a one-line session recap when you return after a few minutes away
  * `false`: Claude Code shows no recap
* **Default**: unset, so the recap is on
* **Per-session overrides**: [`CLAUDE_CODE_ENABLE_AWAY_SUMMARY`](/docs/en/env-vars) takes precedence over this key for one session, in either direction

```json settings.json theme={null}
{
  "awaySummaryEnabled": false
}
```

Claude Code never shows the recap in non-interactive mode.

### `disableArtifact`

> [!WARNING]
>
> Deprecated, and replaced by `enableArtifact`. Claude Code still honors `disableArtifact: true` as equivalent to `enableArtifact: false`, and ignores `disableArtifact: false`.

Use `enableArtifact` instead to turn off the [Artifact](/docs/en/artifacts) tool, which publishes session output as a private web page on claude.ai. When you turn the **Artifacts** row off in `/config`, Claude Code writes `enableArtifact` to your user settings and clears this key.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: Claude Code turns the Artifact tool off for every session the file applies to, and no other file turns it back on
  * `false`: ignored; to leave the tool on, remove the key
* **Default**: unset, so the tool follows your account's [availability](/docs/en/artifacts)
* **Per-session overrides**: [`CLAUDE_CODE_DISABLE_ARTIFACT`](/docs/en/env-vars) set to `1` turns the tool off for one session

```json settings.json theme={null}
{
  "disableArtifact": true
}
```

[Disable artifacts](/docs/en/artifacts) lists every way to turn the tool off.

### `disableDeepLinkRegistration`

Stop Claude Code from registering the `claude-cli://` protocol handler with the operating system. [Deep links](/docs/en/deep-links) let external tools open a Claude Code session with a pre-filled prompt. Set this in environments where protocol handler registration is restricted or managed separately.

* **Scope**: `Any file`
* **Type**: the string `"disable"`
* **Default**: unset, so Claude Code registers the handler

```json settings.json theme={null}
{
  "disableDeepLinkRegistration": "disable"
}
```

### `disableDesktopLocalSessions`

Turn off Code sessions that run on the device in the [desktop app](/docs/en/desktop), for deployments where developers should work on remote machines over SSH. With the key set to `true`, users see this in the Code tab:

* **Environment selector**: the entry for the user's computer is grayed out and unselectable, with the tooltip **Disabled by your organization**. On Windows the WSL entry is grayed out the same way, though whether WSL sessions run on a managed device at all is [governed separately](/docs/en/admin-setup).
* **New sessions**: default to the first [SSH connection](/docs/en/desktop-ssh) if one is configured
* **Sessions on the device**: the app refuses to start or resume a session on the device, including an SSH connection back to the same machine
* **SSH sessions to other hosts and cloud sessions**: unaffected

The desktop app reads this key; the terminal CLI ignores it. Requires Claude Desktop v1.37937.0 or later.

* **Scope**: `Managed`. If you deliver server-managed settings, [set it there and on each computer](/docs/en/desktop). Otherwise, the desktop app reads the key from [one managed source](/docs/en/managed-settings) by default.
* **Type**: Boolean. Use the JSON Boolean `true`.
  * `true`: the desktop app offers no on-device Code sessions; existing local sessions stay listed but can't continue
  * `false`: local sessions stay available, though `true` in the other place can turn them off
* **Default**: unset, so local sessions are available

```json managed-settings.json theme={null}
{
  "disableDesktopLocalSessions": true
}
```

Pair it with `sshConfigs` so users have a working connection, and with `sshHostAllowlist` to limit which hosts they can reach.

Claude Desktop supplies Code sessions with policy derived from your desktop configuration, for example the egress allowlist, filesystem sandbox, and MCP restrictions in third-party deployments. Claude Code ignores those parent settings whenever an [admin source](/docs/en/managed-settings) is present: server-managed settings, an MDM or OS-level policy, or a managed settings file. Deploying this key through one of those on a device that had none before, as in third-party deployments, therefore stops the desktop-derived policies from applying. [Let an embedding host add policy](/docs/en/managed-settings) covers when parent settings can still merge; this holds for any key you deploy that way, not only this one.

### `disableRemoteControl`

Turn off [Remote Control](/docs/en/remote-control): Claude Code then refuses `claude remote-control`, the `--remote-control` flag, auto-start, and the in-session toggle. Place it in [managed settings](/docs/en/managed-settings) for per-device MDM enforcement.

* **Scope**: `Any file`. A `true` from any scope applies even when a higher scope sets `false`, on Claude Code v2.1.339 or later.
* **Type**: Boolean
  * `true`: Claude Code refuses `claude remote-control`, the `--remote-control` flag, auto-start, and the in-session toggle
  * `false`: Remote Control stays available unless another settings source turns it off
* **Default**: `false`

```json settings.json theme={null}
{
  "disableRemoteControl": true
}
```

If you deploy `disableRemoteControl` only to employees' computers, [Desktop SSH sessions](/docs/en/desktop) can still connect to Remote Control, because Claude Code runs on the remote machine and reads that machine's settings.

### `disableRemotePreviewScripts`

Keep scripts from running when people [open an HTML file](/docs/en/desktop) in an SSH or WSL session, in the desktop app's Browser pane or [**Files** pane](/docs/en/desktop). With the key set to `true`, the file pane shows the file as code. External browsing in the Browser pane is unaffected.

The desktop app reads this key; the terminal CLI ignores it. Requires Claude Desktop v5.1231.0 or later for the Browser pane, and v7.37095.0 or later for the file pane. To stop scripts in the Browser pane's HTML previews on versions before v5.1231.0, also set `disableBrowserExternalNavigation`, which turns off external browsing too. Before you set `disableBrowserExternalNavigation`, check [how it affects Cowork and chat](/docs/en/desktop).

* **Scope**: `Managed`. The desktop app doesn't read the key from the remote machine or the WSL distribution.
* **Type**: Boolean; only the JSON Boolean `true` takes effect
  * `true`: in SSH and WSL sessions, HTML previews in the Browser pane don't run scripts. The file pane opens those sessions' HTML files as code.
  * `false`: the key doesn't turn scripts off
* **Default**: unset, so the key has no effect

If the computer that runs the desktop app receives no other Claude Code managed settings, also set `parentSettingsBehavior` to `"merge"` in the managed settings that you create. On Windows, if you create a managed settings file, users also lose WSL sessions until you [allow them](/docs/en/admin-setup). [Turn off scripts in SSH and WSL previews for your organization](/docs/en/desktop) explains both and says where to set the key.

This example shows the key alone, as you'd add it to managed settings that a computer already receives:

```json managed-settings.json theme={null}
{
  "disableRemotePreviewScripts": true
}
```

The desktop app ignores any other value, and a value that isn't a Boolean, such as the string `"true"` or `1`, also logs a warning.

### `enableArtifact`

Turn off the [Artifact](/docs/en/artifacts) tool, which publishes session output as a private web page on claude.ai. When you turn the **Artifacts** row off in `/config`, Claude Code writes this key to your user settings, so you don't usually edit it by hand.

* **Scope**: `Any file`. Every file can turn the tool off, and none can turn it back on.
* **Type**: Boolean
  * `false`: Claude Code turns the Artifact tool off for every session the file applies to
  * `true`: the same as leaving the key unset, because it never overrides a `false` from another file, from [`CLAUDE_CODE_DISABLE_ARTIFACT`](/docs/en/env-vars), or from your organization's [admin setting](/docs/en/artifacts)
* **Default**: unset, so the tool follows your account's [availability](/docs/en/artifacts)

```json settings.json theme={null}
{
  "enableArtifact": false
}
```

While a source other than your own user settings keeps the tool turned off, Claude Code hides the **Artifacts** row in `/config`, because turning it on there wouldn't change anything. [Disable artifacts](/docs/en/artifacts) lists every way to turn the tool off.

### `inputNeededNotifEnabled`

Get a push notification on your phone when a permission prompt or question is waiting for your input. In a local session, Claude Code sends these only while [Remote Control](/docs/en/remote-control) is connected. Appears in `/config` as **Push when actions required**.

* **Scope**: `Any file`. Claude Code also reads a value left in `~/.claude.json` by older versions.
* **Type**: Boolean
* **Default**: unset

```json settings.json theme={null}
{
  "inputNeededNotifEnabled": true
}
```

If you set this key in `~/.claude/settings.json`, the **Push when actions required** row in `/config` shows that value. To save a value to your account, which notifications follow, change the row. If it already shows the value you want, change it and change it back. To set up notifications, follow the steps in [Mobile push notifications](/docs/en/remote-control).

### `preferredNotifChannel`

Choose how Claude Code notifies you when a task completes or a permission prompt is waiting. A [mod's notifications](/docs/en/plugins/mods/api) use the same setting. Appears in `/config` as **Local notifications**.

* **Scope**: `Any file`. Claude Code also reads a value left in `~/.claude.json` by older versions.
* **Type**: string, one of:
  * `"auto"`: Claude Code sends a desktop notification when it detects iTerm2, Ghostty, or Kitty, rings the bell in Terminal.app only when its audible bell is off, and does nothing elsewhere
  * `"terminal_bell"`: Claude Code rings the bell character in any terminal
  * `"iterm2"`: Claude Code sends an iTerm2 desktop notification
  * `"iterm2_with_bell"`: Claude Code sends an iTerm2 desktop notification and rings the bell
  * `"kitty"`: Claude Code sends a Kitty desktop notification
  * `"ghostty"`: Claude Code sends a Ghostty desktop notification
  * `"notifications_disabled"`: Claude Code sends no notification
* **Default**: `"auto"`

```json settings.json theme={null}
{
  "preferredNotifChannel": "terminal_bell"
}
```

With `"auto"`, Claude Code sends a desktop notification when it detects iTerm2, Ghostty, or Kitty. In Terminal.app it rings the bell character only when you have turned Terminal's audible bell off, and in other terminals it does nothing. Set `"terminal_bell"` to ring the bell character in any terminal. See [Get a terminal bell or notification](/docs/en/terminal-config).

### `remote.defaultEnvironmentId`

Pick the default [cloud environment](/docs/en/cloud-environments) for cloud sessions you create from the CLI, such as with `claude --cloud`. Claude Code writes this key to your user settings when you pick an environment with [`/remote-env`](/docs/en/cloud-environments).

* **Scope**: `Any file`. For a self-hosted environment ID, user or managed settings, or the `--settings` flag only.
* **Type**: string, an environment ID such as `env_...` or `ccpool_...`
* **Default**: unset, so Claude Code uses the Anthropic-hosted environment when your list has one, and otherwise the first environment in your list that isn't a [Remote Control bridge environment](/docs/en/cloud-environments), or the first environment when every one is a bridge environment
* **Per-session overrides**: `--environment` with a `ccpool_` ID takes precedence over this key for the one cloud session it creates

```json settings.json theme={null}
{
  "remote": {
    "defaultEnvironmentId": "env_0123abcd"
  }
}
```

An Anthropic-hosted environment ID, which starts with `env_`, follows the standard settings precedence, so a value in a repository's project settings overrides your user-level pick. A [self-hosted environment](/docs/en/self-hosted-environments) ID, which starts with `ccpool_`, is honored only from user settings, managed settings, and the `--settings` flag; Claude Code ignores one in a repository's project or local settings, and `/remote-env` shows which value it ignored, so a checked-in file can't steer sessions onto a self-hosted environment you didn't choose.

### `remoteControlAtStartup`

Connect [Remote Control](/docs/en/remote-control) automatically when each interactive session starts, instead of waiting for `/remote-control`. Set it to `true` to turn auto-connect on, `false` to turn it off. Appears in `/config` as **Enable Remote Control for all sessions**.

* **Scope**: `Any file`. Claude Code also reads a value left in `~/.claude.json` by older versions.
* **Type**: Boolean
  * `true`: Claude Code connects Remote Control automatically when each interactive session starts, depending on [where you set the key](/docs/en/remote-control)
  * `false`: Claude Code waits for `/remote-control`
* **Default**: unset, so the [auto-connect default](/docs/en/remote-control) applies
* **Per-session overrides**: the `--remote-control` flag turns Remote Control on for one session even when this key is `false`

```json settings.json theme={null}
{
  "remoteControlAtStartup": true
}
```

Claude Code ignores a `true` from project or local settings, so a repository can turn auto-connect off for its checkout but can't turn it on. For the full per-scope behavior, see [Enable Remote Control for all sessions](/docs/en/remote-control) and the [security keys where the stricter value applies](/docs/en/settings).

### `sshConfigs`

Add SSH connections to the [Desktop](/docs/en/desktop-ssh-admin) environment selector. Administrators use `sshConfigs` to distribute shared connections to a team. Users can select a managed connection and [set their own **Worktree folder**](/docs/en/desktop-ssh) for it. They can't edit its other fields or delete it in the app.

* **Scope**: `User or managed`. The desktop app reads this key. By default, it reads managed connections from [one managed source](/docs/en/managed-settings).
* **Type**: array of objects, each with required `id`, `name`, and `sshHost` and optional `sshPort` and `sshIdentityFile`
* **Default**: unset

This example adds one connection named `Dev VM` that connects to `dev.example.com`:

```json settings.json theme={null}
{
  "sshConfigs": [
    {
      "id": "dev-vm",
      "name": "Dev VM",
      "sshHost": "dev.example.com"
    }
  ]
}
```

### `sshHostAllowlist`

Limit the hosts a [Desktop SSH session](/docs/en/desktop-ssh-admin) can connect to. Only the Desktop app reads this key; the CLI doesn't. Patterns are case-insensitive: `*` matches any host, `*.example.com` matches `example.com` and every subdomain, and anything else is an exact match against the hostname after `~/.ssh/config` resolution. An empty array turns SSH sessions off.

With Claude Desktop v3.1623.0 or later, a session's [jump hosts](/docs/en/desktop-ssh-admin) have to match a pattern too.

* **Scope**: `Managed`. If you deliver server-managed settings, set the same list there and on each computer: see [Which SSH host allowlists apply](/docs/en/desktop). Without server-managed settings, Desktop reads the key from [one managed source](/docs/en/managed-settings) by default. Desktop doesn't read this key from a policy helper, so set it in the policy or file that names the helper (section: Keys that only Claude Desktop uses).
* **Type**: array of hostname patterns
* **Default**: unset, so any host is allowed. With a [third-party provider](/docs/en/third-party-integrations), SSH sessions are off by default. To turn them on, see [Enable SSH remote sessions](https://claude.com/docs/third-party/claude-desktop/ssh-remote-sessions#enable-ssh-remote-sessions).

This example allows `devboxes.example.com` and its subdomains, plus the exact host `bastion.example.com`:

```json managed-settings.json theme={null}
{
  "sshHostAllowlist": ["*.devboxes.example.com", "bastion.example.com"]
}
```

A value that Desktop can't read as a list of hosts, such as `true` or an object, counts as an empty array until you correct it, except `null`, which counts as unset. Requires Claude Desktop v2.26454.0 or later.

If you set `managedSourcesBehavior` to `"merge"` in your highest-ranked source, Desktop combines the lists from every [admin source](/docs/en/managed-settings) and can allow a host that matches only one of them. If you set an empty array in one source, SSH sessions can stay on for the hosts another source lists.

### `sshHostCommands`

Add SSH connections whose host comes from a command to the [Desktop](/docs/en/desktop-ssh-admin) environment selector. When you create a connection or create another machine for it, Desktop runs the entry's command on your computer and connects to the host that the command prints.

Requires Claude Desktop v3.6556.0 or later on macOS or Linux, or v4.16336.0 or later on Windows, signed in with a Claude account. On Windows, Desktop also has to [connect through the OpenSSH client](/docs/en/desktop-ssh).

* **Scope**: `User or managed`. Only the desktop app reads this key. It reads managed entries from [one managed settings file or MDM policy](/docs/en/desktop-ssh-admin) on the computer, and ignores the key in [server-managed settings](/docs/en/server-managed-settings).
* **Type**: array of objects, each with required `id`, `name`, and `command` and optional `sshIdentityFile` and `startDirectory`. Desktop doesn't read `command` as shell syntax, so pipes and variables don't work: [write it as a program and its arguments](/docs/en/desktop-ssh-admin).
  * `id`: up to 64 ASCII letters, digits, `.`, `_`, and `-`, starting with a letter or digit. Use an `id` that no other entry in `sshHostCommands` or `sshConfigs` has. Desktop keeps the connection's host under it, so if you change it, the connection starts over with no host, its machines keep running, and Desktop can [still connect to them](/docs/en/desktop-ssh-admin).
  * `name`: the connection's name in the environment selector, up to 200 characters on one line
  * `sshIdentityFile`: path to your private key, such as `~/.ssh/id_ed25519`. Omit it to use your SSH configuration or SSH agent.
  * `startDirectory`: the default folder on the remote machine. Start it with `/` or `~/`, or use `~`.
* **Default**: unset

This example adds one connection named `Dev box`, where `acme-dev create` stands for your own tool:

```json settings.json theme={null}
{
  "sshHostCommands": [
    {
      "id": "devbox",
      "name": "Dev box",
      "command": "acme-dev create"
    }
  ]
}
```

On Windows, [start the command with the program's full path](/docs/en/desktop-ssh-admin).

Before Claude Code v2.1.307, the Edit tool refused a change that added this key to a valid settings file, with the error `Unrecognized field: sshHostCommands`. On those versions, add the key in a text editor instead; Claude Code loads a file that holds the key. In Desktop, the version that counts is the [Code tab's Claude Code version](/docs/en/desktop), not your terminal's.

## Authentication and providers

Supply credentials through helper scripts and, for organizations, force a login method or organization. See [Authentication](/docs/en/authentication).

### `allowedAdminConsoleOrgUUIDs`

List the [Enterprise Admin Console](https://claude.com/docs/third-party/claude-desktop/admin-console-claude-code) organizations whose settings a managed machine accepts when a developer signs in. Claude Code refuses a sign-in to any other Enterprise Admin Console organization. Requires Claude Code v2.1.336 or later.

If developers in the listed organizations use `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, or `apiKeyHelper`, set this key and remove `forceLoginOrgUUID` and `forceLoginMethod`, which [block those credentials](/docs/en/authentication). The `allowedAdminConsoleOrgUUIDs` key doesn't limit claude.ai or Claude Console logins. On v2.1.337 or later, also list each claude.ai or Claude Console organization whose [server-managed settings](/docs/en/server-managed-settings) should apply in full on the machine.

* **Scope**: `Managed`. Set it in the MDM policy if the machine has one, otherwise in a managed settings file. Claude Code ignores the key in HKCU, in server-managed settings, in `policyHelper` output, and in a source that also sets `forceLoginOrgUUID`.
* **Type**: string, one UUID, or array of strings, several UUIDs
* **Default**: unset

This example accepts settings from one organization:

```json managed-settings.json theme={null}
{
  "allowedAdminConsoleOrgUUIDs": ["xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"]
}
```

### `allowedProviders`

List the services a machine may reach Claude through, such as the Anthropic API, Amazon Bedrock, or an LLM gateway. A session on a provider that isn't listed is refused at startup, at login, and when it next contacts the API, so switching to an unlisted provider mid-session is refused too. The [refusal message](/docs/en/errors) names what selected the provider and the steps to continue. Requires Claude Code v2.1.285 or later.

* **Scope**: `Managed`. A list that the machine's own admin sources set, MDM policies and managed settings files, keeps applying when server-managed settings also deliver one: a session may then use only the providers on both lists, so a server-managed list can narrow what the machine allows but never widen it. Which machine source's `allowedProviders` counts follows [how Claude Code combines managed sources](/docs/en/managed-settings). A list delivered through server-managed settings alone reaches only the sessions that [fetch server-managed settings](/docs/en/server-managed-settings).
* **Type**: array of strings, each one of:
  * `"anthropic"`: the Anthropic API on Anthropic's own host, through a claude.ai or Console sign-in or an API key. Pair it with `forceLoginMethod` or `forceLoginOrgUUID` to also restrict the sign-in. Desktop's Cowork [on the user's machine](/docs/en/managed-settings) counts as `"anthropic"` when signed in to claude.ai, so without it in the machine's list, Cowork [is refused at start](/docs/en/errors). To let Cowork start, add it, which also opens this list to direct Anthropic sessions.
  * `"bedrock"`: [Amazon Bedrock](/docs/en/amazon-bedrock)
  * `"vertex"`: [Google Cloud's Agent Platform](/docs/en/google-vertex-ai), formerly Vertex AI
  * `"foundry"`: [Microsoft Foundry](/docs/en/microsoft-foundry)
  * `"anthropicAws"`: [Claude Platform on AWS](/docs/en/claude-platform-on-aws)
  * `"anthropicGoogleCloud"`: [Claude Models on Google Cloud (Anthropic managed)](/docs/en/claude-models-on-google-cloud-anthropic-managed)
  * `"mantle"`: the Amazon Bedrock [Mantle endpoint](/docs/en/amazon-bedrock). A session that [runs Mantle alongside the Invoke API](/docs/en/amazon-bedrock) uses both providers, so list `"bedrock"` and `"mantle"` together for it
  * `"customEndpoint"`: the Anthropic API or a cloud provider's API sent to another host, such as an [LLM gateway](/docs/en/llm-gateway) named by `ANTHROPIC_BASE_URL` or by a provider's endpoint variable such as `ANTHROPIC_BEDROCK_BASE_URL`. Claude Code admits it only for the exact value a managed `env` block pins
  * `"gateway"`: a [Cloud gateway](/docs/en/claude-apps-gateway) sign-in
* **Default**: unset, so any provider can be used

```json managed-settings.json theme={null}
{
  "allowedProviders": ["anthropic", "bedrock"]
}
```

Each cloud provider's entry means that provider's own service, including its regional, FIPS, and private endpoints.

An entry Claude Code doesn't recognize as a provider name is dropped and reported, and the rest of the list stays enforced. With an empty list, or one whose every entry is unrecognized, Claude Code refuses every provider and doesn't start on the machine.

#### Endpoints that need a pin in managed `env`

A pin is an endpoint variable's value set in a managed `env` block. When a session sends a provider's traffic somewhere other than that provider's own service, Claude Code admits it only if the session's value is the same as the pin. These endpoints need one:

* **`"customEndpoint"` sessions**: the variable that names the host, such as `ANTHROPIC_BASE_URL`
* **Amazon Bedrock**: the AWS SDK's `AWS_ENDPOINT_URL`, `AWS_ENDPOINT_URL_BEDROCK`, and `AWS_ENDPOINT_URL_BEDROCK_RUNTIME` variables when they point outside Bedrock's own service. The session stays under `"bedrock"` rather than `"customEndpoint"`
* **A gateway sign-in's URL**: the `forceLoginGatewayUrl` value in the machine's own managed settings also counts as the pin

Which `env` blocks count as pins depends on where the list is set:

* **An administrator source on the machine sets a list**: only the `env` blocks of the machine's own administrator sources count
* **Only server-managed settings set a list**: an `env` value in those server-managed settings counts too

The list doesn't judge a cloud provider's credential and tenancy variables or the network path, such as `HTTPS_PROXY` and certificate settings. Set those for the fleet in the managed `env` block.

### `allowNestedModelAccessUnderForceLogin`

Let `claude -p` commands in a self-hosted runner's sessions use [`--nested-model-access`](/docs/en/self-hosted-environments-reference) on a host whose managed settings set `forceLoginOrgUUID`, or set `forceLoginMethod` to `"claudeai"`. Requires Claude Code v2.1.327 or later.

Set this key on runner hosts only. Any program on the machine can pose as the runner, so with this key set to `true`, `forceLoginOrgUUID` and `forceLoginMethod` aren't a security boundary.

* **Scope**: `Managed`. Set it in the MDM policy if the machine has one, otherwise in a managed settings file. If a `policyHelper` supplies the machine's settings, set it in the helper's output. Claude Code ignores the key in server-managed settings and the [HKCU registry](/docs/en/managed-settings).
* **Type**: Boolean
* **Default**: unset

This example allows nested model access on a host that restricts login to one organization:

```json managed-settings.json theme={null}
{
  "forceLoginOrgUUID": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
  "allowNestedModelAccessUnderForceLogin": true
}
```

### `apiKeyHelper`

Run your own command to produce the credential Claude Code sends with model requests. Claude Code runs the command through the system shell, `/bin/sh` on macOS and Linux and `cmd` on Windows, and sends its output as both the `X-Api-Key` and `Authorization: Bearer` headers. Use it for dynamic or rotating credentials, such as short-lived tokens fetched from a vault.

* **Scope**: `Any file`
* **Type**: string, a shell command line
* **Default**: unset, so Claude Code doesn't run a helper

```json settings.json theme={null}
{
  "apiKeyHelper": "/bin/generate_temp_api_key.sh"
}
```

Claude Code caches the value and reruns the command in these cases:

* After the cache lifetime, five minutes by default or the interval you set with [`CLAUDE_CODE_API_KEY_HELPER_TTL_MS`](/docs/en/env-vars).
* When a request to the Anthropic API, directly or through an [LLM gateway](/docs/en/llm-gateway), fails with `401` or `403`.
* When a request through an LLM gateway fails with `401`, but not `403`, and you set [`CLAUDE_CODE_SKIP_VERTEX_AUTH`](/docs/en/env-vars) for Google Cloud's Agent Platform, `CLAUDE_CODE_SKIP_ANTHROPIC_AWS_AUTH` for Claude Platform on AWS, or `CLAUDE_CODE_SKIP_MANTLE_AUTH` for Amazon Bedrock Mantle. Requires Claude Code v2.1.318 or later.
* Before sending a request to the Anthropic API, directly or through an LLM gateway, when the cached output is a JWT that expired after the helper produced it. Requires Claude Code v2.1.246 or later.

The last three cases apply only when the helper's output is the credential Claude Code sends and `ANTHROPIC_AUTH_TOKEN` isn't set.

In interactive sessions, when the command comes from project or local settings, Claude Code doesn't run it until you accept the workspace trust prompt. See [Credential management](/docs/en/authentication).

### `awsAuthRefresh`

Run your own command, such as `aws sso login`, to refresh the credentials in your `.aws` directory when the ones Claude Code has for [Amazon Bedrock](/docs/en/amazon-bedrock) stop working. Claude Code checks the current credentials against STS first and runs the command only when that check fails, then reads the refreshed `.aws` directory.

When the check fails at the same time in several Claude Code processes that use the same command and credentials, such as separate terminals or IDE windows, one process runs the command and the rest wait for that run instead of starting their own. A process that has waited 60 seconds with a request pending runs the command itself. To turn this off, set [`CLAUDE_CODE_DISABLE_AUTH_REFRESH_LOCK`](/docs/en/env-vars) to `1`.

* **Scope**: `Any file`
* **Type**: string, a shell command line
* **Default**: unset, so Claude Code doesn't refresh AWS credentials for you

```json settings.json theme={null}
{
  "awsAuthRefresh": "aws sso login --profile myprofile"
}
```

Use this key when your refresh flow writes to `.aws`; use `awsCredentialExport` when it prints credentials instead. See [advanced credential configuration](/docs/en/amazon-bedrock).

### `awsCredentialExport`

Run your own command that prints AWS credentials as JSON, so Claude Code can call [Amazon Bedrock](/docs/en/amazon-bedrock) with credentials that don't live in your `.aws` directory. Claude Code accepts the `aws sts` output shape and the flat `aws configure export-credentials` shape, and scopes the credentials to its own Bedrock client. The shell commands Claude runs can still see your ambient credentials.

* **Scope**: `Any file`
* **Type**: string, a shell command line
* **Default**: unset, so Claude Code uses the ambient AWS credential chain

```json settings.json theme={null}
{
  "awsCredentialExport": "/bin/generate_aws_grant.sh"
}
```

Unlike `awsAuthRefresh`, Claude Code always runs this command when it's set, without checking the ambient credentials first. See [advanced credential configuration](/docs/en/amazon-bedrock).

### `customHeadersHelper`

Run your own command to generate HTTP headers, for a gateway that requires a short-lived token in an extra header. The command must print a JSON object of string values, such as `{"X-Workspace-Token": "abc123"}`. Sessions that get their provider from [Claude Desktop's configuration](https://claude.com/docs/third-party/claude-desktop/configuration) or the [Enterprise Admin Console](https://claude.com/docs/third-party/claude-desktop/admin-console-claude-code) ignore this key. Requires Claude Code v2.1.341 or later.

Claude Code adds the headers to model requests, including ones that don't go to your gateway. If you set the key in a [managed settings file or MDM policy](/docs/en/managed-settings), they also go on [Claude apps gateway](/docs/en/claude-apps-gateway) requests such as sign-in. Other traffic, such as MCP, WebFetch, plugin marketplace, and telemetry requests, doesn't carry the headers. Requests that carry them don't follow redirects.

* **Scope**: `User or managed`. If managed settings set [`ANTHROPIC_CUSTOM_HEADERS`](/docs/en/env-vars), Claude Code ignores this key outside managed settings. A command you set in the same managed settings file or MDM policy as `forceLoginGatewayUrl` takes precedence over [server-managed settings](/docs/en/server-managed-settings).
* **Type**: string, an absolute executable path or a shell command line
* **Default**: unset

```json settings.json theme={null}
{
  "customHeadersHelper": "/usr/local/bin/gateway-headers.sh"
}
```

#### When the `customHeadersHelper` command reruns

Claude Code caches the headers and reruns the command for a request in these cases:

* The headers are older than five minutes, or the interval you set with the [`CLAUDE_CODE_CUSTOM_HEADERS_HELPER_TTL_MS`](/docs/en/env-vars) environment variable
* A JSON Web Token (JWT) in the headers expires within 30 seconds, and had more than 30 seconds left when the command printed it
* The request fails with `401` or `403`. If the new headers differ, Claude Code resends the request once.

#### When the `customHeadersHelper` command fails

Your command fails if, for example, it exits with a nonzero code, takes longer than 30 seconds, or sets an `Authorization`, `Host`, `x-api-key`, `If-*`, or `anthropic-*` header.

What happens to requests depends on why the command ran:

* **A rerun after five minutes or the interval you set (section: When the customHeadersHelper command reruns)**: requests keep the previous headers
* **The first run, or a rerun for an expiring JWT, `401`, or `403`**: requests go out without the command's headers, and `/status` shows the error

### `enforceAnthropicSignIn`

Require a claude.ai login on Anthropic's API, or an [Enterprise Admin Console](https://claude.com/docs/third-party/claude-desktop/admin-console-claude-code) sign-in. An Enterprise Admin Console sign-in meets the requirement only when you list your organization in `forceLoginOrgUUID` or `allowedAdminConsoleOrgUUIDs` and leave `policyHelper` unset. Requires Claude Code v2.1.329 or later.

The key also stops Claude Desktop sessions that run on a cloud provider or gateway, so read [Require the sign-in with managed settings](https://claude.com/docs/third-party/claude-desktop/admin-console-claude-code#require-the-sign-in-with-managed-settings) first.

* **Scope**: `Managed`. Set it in a managed settings file, where it applies even beneath server-managed settings. If the machine also has an MDM policy, set it there. Claude Code ignores the key in server-managed settings, HKCU, and policy helper output.
* **Type**: Boolean
* **Default**: unset

```json managed-settings.json theme={null}
{
  "forceLoginOrgUUID": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
  "enforceAnthropicSignIn": true
}
```

### `forceLoginMethod`

Restrict which kind of account people can log in with: `"claudeai"` for claude.ai sign-in or `"console"` for Claude Console sign-in. Set `"gateway"` to send people to a [cloud gateway](/docs/en/claude-apps-gateway) instead of a first-party login. Administrators set it in managed settings and pair it with `forceLoginOrgUUID` to keep developers' claude.ai logins inside one organization.

If you set it to `"claudeai"` in any settings file, Claude Code also stops offering the [keyless Console sign-in](/docs/en/authentication) in the sessions that file applies to. With `"console"` alone, people can still reach the keyless sign-in after a failed login. To stop Claude Code offering it, see [Stop offering the keyless sign-in on managed machines](/docs/en/authentication), which also lists what else `forceLoginOrgUUID` changes.

* **Scope**: `Any file`. Claude Code honors `"gateway"` from the same sources as `forceLoginGatewayUrl` and treats it as unset everywhere else.
* **Type**: string, one of:
  * `"claudeai"`: claude.ai sign-in
  * `"console"`: Claude Console sign-in. For Claude Desktop's own sign-in, see [Restrict sign-in to Claude Console](/docs/en/desktop).
  * `"gateway"`: Claude Code sends people to a cloud gateway instead of a first-party login
* **Default**: unset, so developers pick a login method

```json settings.json theme={null}
{
  "forceLoginMethod": "claudeai"
}
```

Every first-party login path applies the restriction, including the [VS Code extension](/docs/en/vs-code), the Agent SDK, `claude setup-token`, and `/install-github-app`, except the terminal's interactive login screen, reached by `/login` or first-run onboarding, which can pre-select the method without enforcing it. Before v2.1.212, only terminal logins applied the restriction. See [Restrict login to your organization](/docs/en/authentication) for how each login path, environment credentials, and third-party providers are handled.

When a managed source on the machine sets `"gateway"`, Claude Code doesn't accept a leftover login, API key, or `apiKeyHelper` credential as a sign-in. See [Administrator policy requires a Cloud gateway sign-in](/docs/en/errors) for the message each one produces. If you select a cloud provider through `CLAUDE_CODE_USE_BEDROCK` or a similar environment variable, the session doesn't need the gateway sign-in. Before v2.1.261, Claude Code used a leftover login on these machines.

### `forceLoginGatewayUrl`

Set the gateway URL the `/login` Cloud gateway screen connects to, so people reach your [cloud gateway](/docs/en/claude-apps-gateway) without typing its address. The screen has no URL field: with this key set, it shows your gateway URL and connects when the person presses Enter; without it, it tells them to contact their IT administrator.

In managed settings, either this key or `forceLoginMethod: "gateway"` makes the machine gateway-only, except for sessions that select a cloud provider with `CLAUDE_CODE_USE_*`. `/login` then opens on the Cloud gateway screen with no login-method picker. See [Administrator policy requires a Cloud gateway sign-in](/docs/en/errors) for what happens to a leftover first-party login or API key. Set both keys so the screen connects instead of showing an error.

* **Scope**: `User or managed`. Read from a managed source on the machine: `managed-settings.json`, the macOS plist or Windows HKLM registry, or a policy helper. On a machine with none of those, Claude Code v2.1.295 or later also reads it from [user settings](/docs/en/claude-apps-gateway). Claude Code ignores it in HKCU and server-managed settings.
* **Type**: string, a full URL including the scheme
* **Default**: unset, so the Cloud gateway screen shows an error telling developers to contact their IT administrator

```json managed-settings.json theme={null}
{
  "forceLoginGatewayUrl": "https://claude-gateway.example.com"
}
```

If the value isn't a valid URL, the sign-in screen reports it, and the rest of the managed settings file still applies. See [Set the gateway URL](/docs/en/claude-apps-gateway).

### `forceLoginOrgUUID`

From a managed source, require claude.ai account logins to belong to one Anthropic organization, given as a single UUID, or to any of several organizations, given as an array. From any settings file, Claude Code also uses a single UUID to pre-select that organization during a claude.ai or Claude Console login, and pre-selects nothing for an array.

If you set the key in any settings file, Claude Code stops offering the [keyless Console sign-in](/docs/en/authentication) in the sessions that file applies to.

* **Scope**: `Any file`. In a settings file that isn't a managed source, Claude Code doesn't check which organization a login belongs to, and a single UUID pre-selects the organization during login.
* **Type**: string, one UUID, or array of strings, several UUIDs
* **Default**: unset, so any organization can log in

This example accepts logins from either of two organizations without pre-selecting one:

```json managed-settings.json theme={null}
{
  "forceLoginOrgUUID": ["xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx", "yyyyyyyy-yyyy-yyyy-yyyy-yyyyyyyyyyyy"]
}
```

If a managed source sets an empty array, or a value that isn't a string or an array of strings, users who sign in with an Anthropic account can't start Claude Code or complete a login. They see a message that names `forceLoginOrgUUID` and tells them to contact their administrator. A `policyHelper` that emits a value of the wrong type fails its run (section: Helper failures) instead.

See [Restrict login to your organization](/docs/en/authentication) for how Claude Code treats Claude Console logins, the other login paths, and environment credentials.

### `gatewayInternalNetworks`

Declare the public IPv4 blocks that your organization numbers its internal network from, so `/login` accepts a [cloud gateway](/docs/en/claude-apps-gateway) there. Requires Claude Code v2.1.268 or later.

Without this key, `/login` connects to any gateway on a private address and nothing else. With it, `/login` also accepts a gateway inside a listed block, over a direct connection only. The machine's own address on that connection must also be inside the same block.

* **Scope**: `Managed`. Read only from a source on the machine: `managed-settings.json`, the macOS plist or Windows HKLM registry, or a policy helper. Claude Code ignores it in HKCU and server-managed settings.
* **Type**: array of strings, at most four IPv4 CIDR blocks, each `/8` to `/32`, not overlapping one another, and none overlapping private space.
* **Default**: unset, so `/login` accepts only gateways on private addresses

```json managed-settings.json theme={null}
{
  "gatewayInternalNetworks": ["203.0.113.0/24"]
}
```

Replace the documentation range in the example with your own block. Claude Code refuses the documentation ranges, the ranges that VPN and NAT64 clients use locally, and reserved space that no network is numbered from, such as multicast.

If an entry is invalid, or the value isn't a list of strings, `/login` names the problem and refuses new gateway sign-ins on the machine until you fix the value. See [Allow a gateway on public address space you own](/docs/en/claude-apps-gateway) for the full rules and what developers see.

### `gcpAuthRefresh`

Run your own command to refresh Application Default Credentials for a Google Cloud provider, such as [Google Cloud's Agent Platform](/docs/en/google-vertex-ai), when Claude Code finds they've expired or can't be loaded.

When several Claude Code processes that use the same command and credentials, such as separate terminals or IDE windows, find them expired at the same time, one process runs the command and the rest wait for that run instead of starting their own. A process that has waited 60 seconds with a request pending runs the command itself. To turn this off, set [`CLAUDE_CODE_DISABLE_AUTH_REFRESH_LOCK`](/docs/en/env-vars) to `1`.

* **Scope**: `Any file`
* **Type**: string, a shell command line
* **Default**: unset, so you refresh the credentials yourself

```json settings.json theme={null}
{
  "gcpAuthRefresh": "gcloud auth application-default login"
}
```

See [advanced credential configuration](/docs/en/google-vertex-ai).

### `inferenceIdpOidc`

Have developers sign in to your [LLM gateway](/docs/en/llm-gateway) with their company accounts. See [Set up sign-in with company accounts](/docs/en/llm-gateway-rollout). Requires Claude Code v2.1.347 or later.

* **Scope**: `Managed`. Read only from a source on the machine: `managed-settings.json`, the macOS plist, or the Windows HKLM registry. Claude Code ignores it in a per-user registry policy, in server-managed settings, and in policy helper (section: policyHelper) output.
* **Type**: object
* **Default**: unset, so developers authenticate with a [gateway credential](/docs/en/llm-gateway-connect)

This example sets the key together with the gateway's address, which must start with `https`:

```json managed-settings.json theme={null}
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://llm-gateway.example.com"
  },
  "inferenceIdpOidc": {
    "clientId": "YOUR_CLIENT_ID",
    "issuer": "https://login.microsoftonline.com/YOUR_TENANT_ID/v2.0"
  }
}
```

This table lists the fields of the object.

| Field | Type | Description |
| :- | :- | :- |
| `clientId` | string | Required. The client ID that your identity provider gave you |
| `issuer` | string | Your identity provider's issuer URL. Required unless you set both `authorizationUrl` and `tokenUrl` |
| `authorizationUrl` | string | Your identity provider's authorization endpoint |
| `tokenUrl` | string | Your identity provider's token endpoint |
| `bearerTokenType` | string | Which token Claude Code sends to the gateway: `"id_token"`, the default, whose audience is your client ID, or `"access_token"`, whose audience is your gateway |
| `scopes` | string | The scopes to request, separated by spaces. Required when `bearerTokenType` is `"access_token"`. The default is `openid profile email offline_access` |
| `appendOfflineAccess` | Boolean | Whether to add `offline_access` to `scopes` when `bearerTokenType` is `"access_token"`. The default is `true` |
| `resource` | string | The gateway that the access token is for, sent as an RFC 8707 resource indicator |
| `redirectHost` | string | The host in the [redirect address](/docs/en/llm-gateway-rollout): `"127.0.0.1"`, the default, or `"localhost"` |
| `redirectPort` | number | The port in the redirect address. By default, Claude Code picks a free port for each sign-in |

In a session that uses company sign-in, Claude Code sends the gateway only that sign-in's token, and not the developer's own API key, auth token, `apiKeyHelper` output, or claude.ai login.

Claude Desktop ignores this key, and reads [one of the same name](https://claude.com/docs/third-party/claude-desktop/configuration#inferenceidpoidc) from its own configuration. If you select a cloud provider through a variable such as `CLAUDE_CODE_USE_BEDROCK`, Claude Code ignores `inferenceIdpOidc`.

### `otelHeadersHelper`

Run your own command to generate the headers Claude Code sends with OpenTelemetry exports over `http/protobuf` or `http/json`, for backends whose tokens rotate. Claude Code runs it at startup and periodically after that, and expects a JSON object of string header values on stdout.

* **Scope**: `Any file`
* **Type**: string, an executable path or a shell command line
* **Default**: unset

```json settings.json theme={null}
{
  "otelHeadersHelper": "/bin/generate_otel_headers.sh"
}
```

Set the refresh interval with [`CLAUDE_CODE_OTEL_HEADERS_HELPER_DEBOUNCE_MS`](/docs/en/env-vars). See [Dynamic headers](/docs/en/monitoring-usage) for the script requirements and what happens when the helper fails.

## Updates and versioning

Choose an update channel. If you manage Claude Code for an organization, you can also pin the versions that developers can run. See [Update Claude Code](/docs/en/setup).

### `autoUpdatesChannel`

Choose which [release channel](/docs/en/setup) background auto-updates and `claude update` follow. Set `"stable"` for a version that is typically about one week old and skips releases with major regressions, or `"latest"` for the most recent release.

* **Scope**: `Any file`. Set it in managed settings to enforce one channel across your organization.
* **Type**: string, one of:
  * `"latest"`: updates follow the most recent release
  * `"stable"`: updates follow a version that is typically about one week old and skips releases with major regressions
* **Default**: unset, so Claude Code follows `"latest"`

```json settings.json theme={null}
{
  "autoUpdatesChannel": "stable"
}
```

Claude Code writes `"stable"` to your user settings when you pick it under **Auto-update channel** in `/config`, and removes the key when you switch back to latest there. `claude install stable` and `claude install latest` also save the channel you name. Switching from `"latest"` to `"stable"` in `/config` asks whether to allow a downgrade or stay on your current version; staying sets `minimumVersion`. Homebrew installs ignore this key: the `claude-code` cask tracks stable and `claude-code@latest` tracks latest, and `claude update` defers to `brew upgrade`. To turn auto-updates off entirely, set [`DISABLE_AUTOUPDATER`](/docs/en/setup) in `env`.

### `minimumVersion`

Keep background auto-updates and `claude update` from installing any version below the one you set. Claude Code writes this key for you when you choose to stay on your current version while switching channels in `/config`. Claude Code clears the key when you switch back to `"latest"` in `/config`.

* **Scope**: `Any file`. Set this key in managed settings to pin an organization-wide minimum that user and project settings can't override.
* **Type**: string, a version number such as `"2.1.323"`; a value that isn't a valid version is ignored
* **Default**: unset

This example follows the stable channel and refuses to install any version below 2.1.323:

```json settings.json theme={null}
{
  "autoUpdatesChannel": "stable",
  "minimumVersion": "2.1.323"
}
```

This key only constrains updates. To make Claude Code refuse to start below a version, use `requiredMinimumVersion` instead. See [Pin a minimum version](/docs/en/setup).

### `requiredMaximumVersion`

Set the newest Claude Code version your organization allows to start. When the running version is newer, Claude Code exits at startup and tells the user to install an approved version through your organization's approved method; `claude install <version>` may also work. Requires Claude Code v2.1.163 or later.

* **Scope**: `Managed`. Claude Code gives no warning when it ignores the key elsewhere.
* **Type**: string, a version number such as `"2.1.150"`; a value that isn't a valid version is ignored
* **Default**: unset, so no ceiling applies

```json managed-settings.json theme={null}
{
  "requiredMaximumVersion": "2.1.150"
}
```

On native and npm installs, background auto-updates and `claude update` skip versions above the ceiling. `claude update`, `claude install`, and `claude doctor` keep working above the ceiling so users can recover. Pair it with `requiredMinimumVersion` to enforce a range.

When the desktop app updates, its own copy of Claude Code can be newer than the ceiling, and [local sessions in the Code tab then don't start](/docs/en/desktop). To keep that copy from changing on macOS and Windows, [turn off the desktop app's auto-updates](/docs/en/desktop). The Microsoft Store still updates an install that came from it.

### `requiredMinimumVersion`

Set the oldest Claude Code version your organization allows to start. When the running version is older, Claude Code exits at startup and tells the user to update through your organization's approved method. The check runs at startup only, so a session that's already running continues. Requires Claude Code v2.1.163 or later.

* **Scope**: `Managed`. Claude Code gives no warning when it ignores the key elsewhere.
* **Type**: string, a version number such as `"2.1.150"`; a value that isn't a valid version is ignored
* **Default**: unset, so no floor applies

```json managed-settings.json theme={null}
{
  "requiredMinimumVersion": "2.1.150"
}
```

`claude update`, `claude install`, and `claude doctor` keep working below the floor so users can recover. Unlike `minimumVersion`, which only prevents downgrades, this key blocks startup. Pair it with `requiredMaximumVersion` to enforce a range.

## Tools

Control specific tools in the [Claude Code desktop app](/docs/en/desktop). The terminal CLI ignores these keys. For the tools themselves, see [Tools available to Claude](/docs/en/tools-reference).

### `allowMobileSimulatorToolsOutsideSandbox`

Let Claude use its tools for the desktop app's iOS Simulator pane where you require the [sandbox](/docs/en/sandboxing) in managed settings, with `sandbox.enabled` set to `true` and `sandbox.allowUnsandboxedCommands` set to `false`. The desktop app reads this key; the terminal CLI ignores it. Requires Claude Desktop v5.1231.0 or later.

Builds and apps that Claude starts with these tools run outside the sandbox. See [Keep simulator tools on with a required sandbox](/docs/en/desktop-ios-simulator) for where to set the key.

* **Scope**: `Managed`
* **Type**: Boolean; only the Boolean `true` takes effect
* **Default**: unset, so Claude's simulator tools can be off where managed settings require the sandbox

```json managed-settings.json theme={null}
{
  "allowMobileSimulatorToolsOutsideSandbox": true
}
```

### `browserExternalPageTools`

Stop Claude from using its tools to read or act on external pages in the desktop app's [Browser pane](/docs/en/desktop). People in your organization can still open external sites themselves, and local dev server previews in the Code tab keep working with Claude's tools. The desktop app reads this key; the terminal CLI ignores it.

In the desktop app's [Cowork and chat](/docs/en/desktop), Claude can't use its tools on pages in the built-in browser, including localhost pages.

* **Scope**: `Managed`
* **Type**: string, `"disabled"`; the desktop app also accepts `"disable"`, in either case
* **Default**: unset, so Claude's tools work on external pages

```json managed-settings.json theme={null}
{
  "browserExternalPageTools": "disabled"
}
```

Any other value leaves Claude's tools on, and a non-empty string that isn't one of the two accepted values logs a warning. To block external sites for people and Claude alike, set `disableBrowserExternalNavigation` instead. See [Restrict external browsing for your organization](/docs/en/desktop).

### `disableBrowserExternalNavigation`

Turn off external browsing in the desktop app's [Browser pane](/docs/en/desktop) for people and Claude alike. Localhost dev server previews in the Code tab keep working. In the desktop app's [Cowork and chat](/docs/en/desktop), the built-in browser is off for people and Claude. The Browser pane's HTML previews in SSH and WSL sessions still open, but they [don't run scripts](/docs/en/desktop). The desktop app reads this key; the terminal CLI ignores it.

With the key set to `true`, in SSH and WSL sessions, the [**Files** pane](/docs/en/desktop) opens HTML files as code, which requires Claude Desktop v7.37095.0 or later.

* **Scope**: `Managed`
* **Type**: Boolean; only the JSON Boolean `true` takes effect
  * `true`: the desktop app turns off external browsing in the Browser pane for people and Claude alike; localhost previews in the Code tab keep working
  * `false`: external browsing stays on
* **Default**: unset, so external browsing is on

```json managed-settings.json theme={null}
{
  "disableBrowserExternalNavigation": true
}
```

The desktop app ignores any other value, and a value that isn't a Boolean, such as the string `"true"` or `1`, also logs a warning. To leave external browsing on but keep Claude's tools off external pages, set `browserExternalPageTools` instead. See [Restrict external browsing for your organization](/docs/en/desktop).

If the computer that runs the desktop app receives no other Claude Code managed settings, also set `parentSettingsBehavior` to `"merge"` in the managed settings that you create. On Windows, if you create a managed settings file, users also lose WSL sessions until you [allow them](/docs/en/admin-setup). See [Turn off scripts in SSH and WSL previews for your organization](/docs/en/desktop) for the reasons.

### `disableMobileSimulatorTools`

Block Claude's tools for the desktop app's [iOS Simulator pane](/docs/en/desktop-ios-simulator). People keep manual use of the pane; only Claude's access is removed, and nobody can turn it back on from inside the app. The desktop app reads this key; the terminal CLI ignores it.

* **Scope**: `Managed`
* **Type**: Boolean; only the JSON Boolean `true` takes effect
  * `true`: the desktop app blocks Claude's tools for the iOS Simulator pane
  * `false`: Claude's simulator tools follow each person's settings toggle in the desktop app, unless [another organization setting](/docs/en/desktop-ios-simulator) turns them off
* **Default**: unset, so Claude's simulator tools follow each person's settings toggle unless another organization setting turns them off

```json managed-settings.json theme={null}
{
  "disableMobileSimulatorTools": true
}
```

The desktop app ignores any other value, and a value that isn't a Boolean, such as the string `"true"` or `1`, also logs a warning.

## Privacy and telemetry

Control how long Claude Code keeps session data and what it sends. The switches that turn off usage metrics and error reports are environment variables: set `DISABLE_TELEMETRY`, `DISABLE_ERROR_REPORTING`, or `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` in the `env` key or in the shell. [Telemetry services](/docs/en/data-usage) says what each one stops. To turn off the session survey from a settings file, use the `feedbackSurveyRate` key.

### `attributionProject`

Set this key so that your organization's usage reports group your Claude Code usage under a claude.ai Project. Requires Claude Code v2.1.305 or later. To report usage by Project, your organization needs a Claude Enterprise plan and must be [eligible for Project tags](https://support.claude.com/en/articles/18251257-track-spend-by-cost-code-with-project-tags).

Claude Code sends this key's Project to Anthropic only in a session that meets all of these:

* You signed in with your claude.ai account
* Claude Code uses the Anthropic API provider itself, not an LLM gateway, a [Claude apps gateway](/docs/en/claude-apps-gateway), or a custom `ANTHROPIC_BASE_URL`. It also isn't set to use Amazon Bedrock, Claude Platform on AWS, Google Cloud's Agent Platform, or Microsoft Foundry
* The session isn't a [cloud session](/docs/en/claude-code-on-the-web), which has its own rule (section: Which source sets the Project)
* [`CLAUDE_CODE_ATTRIBUTION_HEADER`](/docs/en/env-vars) isn't set to `0`

For a Project whose address has a UUID after `/project/`, such as `https://claude.ai/project/<uuid>`, set the key to that UUID.

For a Project whose address has an ID that starts with `chan_` after `/project/`, use that ID, stopping at any question mark. Requires Claude Code v2.1.318 or later.

For a Project at `https://claude.ai/project/4b1d7e2a-9c3f-4e8a-b6d1-2f5a7c9e0b13`, add this to `~/.claude/settings.json` to use it for your own sessions by default:

```json ~/.claude/settings.json theme={null}
{
  "attributionProject": "4b1d7e2a-9c3f-4e8a-b6d1-2f5a7c9e0b13"
}
```

The next time you start an interactive session, a line at startup names the Project and the file it came from:

```text theme={null}
This session names claude.ai Project 4b1d7e2a-9c3f-4e8a-b6d1-2f5a7c9e0b13 for usage reports (~/.claude/settings.json)
```

If the line shows a UUID, check that it matches the address of a Project you can open. No startup line appears in any `claude -p` or SDK run.

* **Scope**: `Any file`
* **Type**: string, a Project UUID or a Project ID, or a billing group on a Claude apps gateway
* **Default**: unset, so your usage is reported under a Project only if another source (section: Which source sets the Project) names one, such as your organization's default from `attributionProjectPolicy`

To use the key from a repository's own settings files, [trust the repository's folder](/docs/en/permissions), or a folder above it whose trust covers it. `claude -p` and SDK runs read this key from a repository's files only if that trust is already in place, directly or through a folder above it.

#### Set the claude.ai Project for a session

To report this session's usage under a claude.ai Project, run `/project` with the Project's address or ID, such as `/project https://claude.ai/project/4b1d7e2a-9c3f-4e8a-b6d1-2f5a7c9e0b13`. Run `/project` alone to see the current Project. The Project you set applies until Claude Code restarts, unless another source takes precedence (section: Which source sets the Project). On v2.1.347 or later, a [background session](/docs/en/agent-view) keeps that Project across restarts. Before v2.1.347, the Project stopped applying when you moved the session to the background.

Requires Claude Code v2.1.345 or later, [feature-flag fetching](/docs/en/env-vars), and a session that meets the requirements for sending the Project (section: attributionProject). Available on Enterprise plans, depending on your organization's [data and compliance setup](https://support.claude.com/en/articles/18251257-track-spend-by-cost-code-with-project-tags).

You can save or clear a Project you set with `/project`:

* **Save it**: in the terminal, run `/project <id> --save` to keep the Project for later sessions started in the same folder. Sessions in other folders of the repository can use it too. The command's confirmation says which ones do.
* **Clear it**: run `/project clear` to stop using the Project. If you saved it, run `/project clear --save` in the same folder.

To apply a Project to a one-shot `claude -p` run or to [teammates in split panes](/docs/en/agent-teams), set the `CLAUDE_CODE_ATTRIBUTION_PROJECT` environment variable to the Project's ID before you start Claude Code.

#### Usage through a Claude apps gateway

Usage reports can't show Claude apps gateway usage by Project. If your administrator set `admin.billing_group_tag`, set `attributionProject` to one of your IdP groups to log your spend under that billing group. Requires v2.1.327 or later on the gateway and your machine.

The gateway gets the value even when `CLAUDE_CODE_ATTRIBUTION_HEADER` is `0`, and removes it before forwarding the request. In a gateway session, Claude Code skips the Project ID check.

#### Which source sets the Project

In a [cloud session](/docs/en/claude-code-on-the-web), Claude Code sends only the Project that Anthropic's servers assign. Sending it requires Claude Code v2.1.332 or later in the session's environment. If the session doesn't meet the sign-in, Anthropic API, or `CLAUDE_CODE_ATTRIBUTION_HEADER` requirement (section: attributionProject), Claude Code might not send a Project.

In other sessions, when more than one place names a Project, Claude Code sends the first of these with a valid value:

1. For a [Remote Control](/docs/en/remote-control) session running a claude.ai [Project's thread](/docs/en/claude-projects), the Project that Anthropic's servers assign
2. The [`CLAUDE_CODE_ATTRIBUTION_PROJECT`](/docs/en/env-vars) environment variable
3. A Project you set with `/project`, unless your administrator set `attributionProject` in managed settings
4. The highest-precedence [settings file](/docs/en/settings) that sets `attributionProject`. If that value isn't a valid Project ID, Claude Code skips the lower files and goes to the organization default.
5. Your organization's default from `attributionProjectPolicy`

If you start Claude Code in a subfolder of your Git checkout, a Project set in that subfolder's `.claude/settings.json` takes precedence over any set in the checkout's root folder. If the subfolder sets none, Claude Code can use one from `.claude/settings.json` in the folders above, up to that root folder, unlike with other keys. Requires Claude Code v2.1.339 or later.

On Linux and macOS, Claude Code skips the repository's settings files above the subfolder you started in if another operating system account owns the repository.

#### Fix startup line problems in an interactive session

Use the following fixes when the startup line shows a warning or doesn't appear:

* **The line also says `ignored the invalid`**: the value it names isn't valid, so Claude Code used the next source in the order of sources (section: Which source sets the Project). Correct that value.
* **The line starts with `No claude.ai Project for usage reports`**: the value it names isn't a Project UUID or Project ID. Copy the ID from the Project's address again, the part after `/project/` and before any question mark. If the line says to ask your administrator, ask them to correct the value in managed settings or the organization default.
* **No line appears**: the session can't send a Project, or nothing names one. Check your Claude Code version and the requirements for sending the Project (section: attributionProject), then check that one of the sources (section: Which source sets the Project) holds a value that isn't empty.

### `attributionProjectPolicy`

Set your organization's default Project for usage reports. Claude Code sends the default under the same conditions as `attributionProject`, unless an earlier source (section: Which source sets the Project) has a valid value. Requires Claude Code v2.1.305 or later.

* **Scope**: `Managed`. Claude Code ignores the key in user, project, and local settings and in `--settings`. On Windows, Claude Code also ignores the key in the user-writable HKCU registry.
* **Type**: object with one field:
  * `default`: string, the Project's UUID or ID
* **Default**: none

```json managed-settings.json theme={null}
{
  "attributionProjectPolicy": {
    "default": "0189c4f2-7d3a-7b1e-9c5d-2f6a8b0e1d34"
  }
}
```

Usage by Project is [self-reported](https://support.claude.com/en/articles/18251257-track-spend-by-cost-code-with-project-tags#h_b16fc7dd98): developers can choose the Project, and Anthropic doesn't check that their work belongs to it. If Claude Code sends a Project that someone can't open in claude.ai, their usage might be reported with no Project.

To stop developers from choosing a different Project with their settings files or `--settings`, set `attributionProject` in managed settings. They can still choose one by setting [`CLAUDE_CODE_ATTRIBUTION_PROJECT`](/docs/en/env-vars) before they start Claude Code.

### `cleanupPeriodDays`

Set how many days Claude Code keeps [session transcripts and other application data](/docs/en/claude-directory) before deleting them. Claude Code runs the deletion as a background sweep after a session starts, as long as it can safely determine the retention period. The sweep deletes transcripts without showing a message, so a session you haven't used for longer than the retention period no longer appears in the [`/resume`](/docs/en/sessions) picker.

By default, Claude Code keeps transcripts of sessions you started or last continued in Claude Desktop or Cowork past this period, whatever you set for this key outside managed settings. This period [still applies to them in some cases](/docs/en/claude-directory), such as under the HIPAA configuration.

* **Scope**: `Any file`
* **Type**: number of days, a whole number, minimum `1`
* **Default**: `30`

```json settings.json theme={null}
{
  "cleanupPeriodDays": 20
}
```

Setting `0` fails validation, so pick a large value such as `3650` for long retention. To stop Claude Code from writing transcripts at all, see [Plaintext storage](/docs/en/claude-directory).

### `desktopSessionCleanupPeriodDays`

Set an age limit in days for the transcripts of sessions you started or last continued in Claude Desktop's Code tab. By default, Claude Code [keeps those transcripts at any age](/docs/en/claude-directory), except in cases such as when you delete a session in Claude Desktop. For the limit to cover sessions that the Code tab still lists, you need Claude Desktop v4.16336.0 or later.

Claude Code deletes each transcript once its modification time is older than both this limit and `cleanupPeriodDays`. With `cleanupPeriodDays` at its default of 30, a value of `7` still keeps transcripts for 30 days. For the cases where the `cleanupPeriodDays` setting applies instead, see [Code tab transcript retention](/docs/en/claude-directory). For Cowork, see [Cowork transcript retention](/docs/en/claude-directory).

* **Scope**: `User or managed`. Claude Code also reads the key from a file you pass with `--settings`, and ignores it in project and local settings.
* **Type**: number of days, a whole number, minimum `0`
* **Default**: `0`, which sets no age limit

```json settings.json theme={null}
{
  "desktopSessionCleanupPeriodDays": 90
}
```

From the day the limit takes effect, transcripts of old sessions that the Code tab already lists can stay for up to that limit or `cleanupPeriodDays`, whichever is longer.

### `feedbackDrafts`

> [!WARNING]
>
> Removed on December 7, 2026, together with [Claude-drafted feedback](/docs/en/tools-reference).

### `feedbackSurveyRate`

Set the probability that the [session quality survey](/docs/en/data-usage) appears when a session is eligible for it. Set `0` to keep the survey from appearing.

* **Scope**: `Any file`
* **Type**: number between `0` and `1`
* **Default**: unset, so Claude Code uses the rate Anthropic sets remotely, or its built-in rate of `0.005` on Amazon Bedrock, Google Cloud's Agent Platform, and Microsoft Foundry, which don't receive remote configuration
* **Per-session overrides**: [`CLAUDE_CODE_DISABLE_FEEDBACK_SURVEY`](/docs/en/env-vars) set to `1` turns the survey off for one session whatever rate this key sets

```json settings.json theme={null}
{
  "feedbackSurveyRate": 0.05
}
```

The same rate applies to the survey in the VS Code extension.

### `skipWebFetchPreflight`

Skip the [WebFetch domain safety check](/docs/en/data-usage), which sends each requested hostname to `api.anthropic.com` before fetching. Set `true` in environments that block traffic to Anthropic, such as Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry deployments with restrictive egress.

* **Scope**: `Any file`
* **Type**: Boolean
  * `true`: Claude Code skips the WebFetch domain safety check
  * `false`: the check runs before the first fetch to each hostname in a session, and again for a hostname whose earlier check was blocked or failed
* **Default**: unset, so the check runs before the first fetch to each hostname in a session

```json settings.json theme={null}
{
  "skipWebFetchPreflight": true
}
```

With the check skipped, WebFetch attempts any URL without consulting the blocklist, so pair it with [`WebFetch` permission rules](/docs/en/permissions) if you need to restrict which domains Claude can reach.

## Enterprise and managed settings

Keys an organization uses to compute, refresh, and combine managed settings. See [Deploy managed settings](/docs/en/managed-settings).

### `disableSideloadFlags`

Reject the `--plugin-dir`, `--plugin-url`, `--agents`, and `--mcp-config` CLI flags at startup, which users could otherwise pass to bypass `strictKnownMarketplaces` for a single run. Claude Code exits with an error naming the rejected flags. Requires Claude Code v2.1.193 or later.

* **Scope**: `Managed`
* **Type**: Boolean
  * `true`: Claude Code rejects `--plugin-dir`, `--plugin-url`, `--agents`, and `--mcp-config` at startup and exits with an error naming them. In [cloud sessions](/docs/en/claude-code-on-the-web), it instead starts the session and drops server-delivered `--mcp-config` entries, with exceptions such as in-process `type: "sdk"` entries and a [Claude Tag](/docs/en/claude-tag) session's Slack tools. On v2.1.301 or later, [a self-hosted runner's repository tools](/docs/en/self-hosted-environments-configuration) stay too
  * `false`: Claude Code accepts those flags
* **Default**: `false`

```json managed-settings.json theme={null}
{
  "disableSideloadFlags": true
}
```

Claude Code still accepts a `--mcp-config` whose servers are all in-process `type: "sdk"` entries, so the VS Code extension keeps working. Users can still add servers with `claude mcp add` or a `.mcp.json` file; for per-server control, set [`allowedMcpServers`](/docs/en/managed-mcp) as well. Requires Claude Code v2.1.193 or later.

`disableSideloadFlags` also rejects plugin folders from these sources:

* **The [`CLAUDE_CODE_PLUGIN_DIRS`](/docs/en/env-vars) environment variable**: when the variable names a plugin folder, Claude Code exits at startup with an error that names the variable and says to unset it. Requires Claude Code v2.1.280 or later
* **The Agent SDK [`addPlugins`](/docs/en/agent-sdk/typescript) option**: when an application passes plugin folders to `reloadPlugins()` in `addPlugins`, that call fails with an error. The session keeps running with the plugins it already had. Requires Claude Code v2.1.301 or later

In cloud sessions, Claude Code also ignores server-delivered mid-session MCP updates, the path behind cloud session configuration and SDK `setMcpServers()` calls that reach those sessions. The entries that stay at startup stay exempt there too. Before v2.1.268, both this drop and the startup drop also removed a Claude Tag session's Slack tools. Before v2.1.239, a server-delivered `--mcp-config` blocked a cloud session from starting.

The desktop app manages some plugins itself, including plugins synced from claude.ai and plugins your organization deploys through the app. If you deploy this key to a device through MDM, OS-level policy, or a managed settings file, the desktop app doesn't pass those plugins to the following sessions on that device:

* **[Code sessions on the user's machine](/docs/en/desktop)**: they also start without the skills enabled for the user's claude.ai account. Plugins that Claude Code installs from marketplaces in your managed settings still load. In [Claude Desktop on 3P](https://claude.com/docs/third-party/claude-desktop/overview), MCP servers from plugins you deploy to the device's `org-plugins` directory stay available too, because the desktop app connects to them itself. Before Claude Desktop v1.37937.0, these sessions failed at startup instead.
* **[Cowork sessions on the user's machine](/docs/en/managed-settings)**: the skills inside those plugins and the skills enabled for the user's claude.ai account stay available. In [Claude Desktop on 3P](https://claude.com/docs/third-party/claude-desktop/overview), MCP servers from plugins you deploy to the device's `org-plugins` directory stay available too, because the desktop app connects to them itself. Before Claude Desktop v1.44121.0, these sessions failed at startup instead.

### `disableWindowsBashCommandSplit`

On Windows, stop Claude Code from splitting a long [Bash command](/docs/en/tools-reference) into multiple arguments on the Git Bash command line. Set this key to `true` if your endpoint security tools match text in process command lines. A security tool can miss text in a split command, such as text that spans two arguments. Requires Claude Code v2.1.319 or later.

* **Scope**: `Managed`
* **Type**: Boolean
  * `true`: Claude Code passes a long command as a single argument, where it can be truncated
  * `false`: the key doesn't stop the split. When Claude Code splits a long command, Git Bash reassembles it before running it.
* **Default**: `false`

```json managed-settings.json theme={null}
{
  "disableWindowsBashCommandSplit": true
}
```

Without the split, Bash commands of about 7,000 characters or more can be truncated, as can shorter commands with many quotes.

A truncated command usually fails with a syntax error in the Bash tool's output, such as `unexpected EOF while looking for matching`. If a long command fails with a syntax error, have the developer ask Claude to break it into shorter commands.

### `forceRemoteSettingsRefresh`

Block CLI startup until Claude Code has freshly fetched [server-managed settings](/docs/en/server-managed-settings). If the fetch fails, Claude Code exits instead of continuing with cached or no settings. Set it when your environment can't accept even a brief window in which a session runs without its managed policy.

When you leave the key unset, developers might start a session before the fetch succeeds. On a saved Team or Enterprise claude.ai login, [Anthropic usually requires the settings](/docs/en/server-managed-settings), and then a session with no recent cached copy can't start until the settings load. A Cloud gateway session waits, and exits if the gateway can't be reached.

* **Scope**: `Managed`. Claude Code honors a `true` from any admin-controlled managed source, even one that isn't the highest-priority source.
* **Type**: Boolean
  * `true`: Claude Code blocks startup until it has freshly fetched server-managed settings, and exits if the fetch fails
  * `false`: developers might start a session before the fetch succeeds
* **Default**: `false`

```json managed-settings.json theme={null}
{
  "forceRemoteSettingsRefresh": true
}
```

Set it in an MDM profile or the managed settings file to enforce fail-closed startup before the first server payload arrives. Claude Code applies the check only in sessions that fetch server-managed settings, so a session that [doesn't fetch them](/docs/en/server-managed-settings) starts without waiting. The `claude auth` subcommands are exempt, so users can re-authenticate when expired credentials are why the fetch fails. See [Enforce fail-closed startup](/docs/en/server-managed-settings).

### `managedSourcesBehavior`

Choose whether Claude Code applies only the highest-priority [managed source](/docs/en/managed-settings) your organization delivers, or combines every admin source it delivers. By default Claude Code takes the highest-priority source that carries a [policy key](/docs/en/managed-settings) and ignores the rest. A policy key is any settings key other than this one and `wslInheritsWindowsSettings`. Under that default, once server-managed settings or an MDM policy deliver a policy key, a `managed-settings.json` file contributes only the [keys Claude Code reads from every admin source](/docs/en/managed-settings). With `"merge"`, every admin source you deliver contributes its keys to one combined policy. Requires Claude Code v2.1.242 or later.

Set `"merge"` only where every source [ranked](/docs/en/managed-settings) below your highest one is under an administrator's control, because Claude Code then adds entries from a lower source, such as `permissions.allow` rules, to the policy.

* **Scope**: `Managed`. Claude Code reads this key from the highest-priority source that carries either this key or a policy key, and ignores this key in every source ranked lower, so a lower source can't opt itself into combining with the source above it. Neither the Windows HKCU registry nor [parent settings from an embedding host](/docs/en/managed-settings) take part in the merge.
* **Type**: string, one of:
  * `"first-wins"`: the highest-priority source that carries a policy key supplies the policy, and lower sources contribute only the [keys Claude Code reads from every admin source](/docs/en/managed-settings)
  * `"merge"`: every admin source you deliver contributes its keys, combined by the rules below
* **Default**: `"first-wins"`

Deliver the key in the highest-priority source you deploy. A machine that never receives server-managed settings needs the key in its MDM profile too, because Claude Code reads the key from the highest-priority source that carries it or a policy key. A `managed-settings.json` file is the lowest-ranked admin source, so `"merge"` set there has no source below it to combine with. In server-managed settings, the key looks like this:

```json theme={null}
{
  "managedSourcesBehavior": "merge"
}
```

This table shows how Claude Code combines keys under `"merge"`. The restriction allowlist row lists every key it covers, and the other rows give examples:

| Kind of key | How Claude Code combines it | Keys |
| :- | :- | :- |
| Lists | Combines entries from every source | `permissions.allow`, `sandbox.network.allowedDomains`, and other list keys |
| Locks | Applies the strictest value any source sets. When no source sets a strict value, applies a looser value only from the highest source | `allowManagedPermissionRulesOnly`, `permissions.disableBypassPermissionsMode`, and other boolean or enum locks |
| Restriction allowlists | Takes the list whole from the highest source that sets it, without adding entries from lower sources. When the highest source doesn't set one, takes it whole from the next source down | `availableModels`, `allowedMcpServers`, `allowedProviders`, `strictKnownMarketplaces`, `allowedChannelPlugins`, and the `fallbackModel` chain |
| Values taken whole | Takes the value whole from the highest source that sets it, without combining entries or fields from lower sources. When the highest source doesn't set it, takes it whole from the next source down | `sandbox.credentials.awsPairs`, `sandbox.ripgrep` |
| Provided MCP servers | Combines the server names from every source. When two sources set the same name, applies the higher source's whole entry | `managedMcpServers` |
| Read from the highest-priority source only | Reads the key only from the highest-priority source that carries a policy key, so a lower source's value is ignored even when the highest source sets none | `apiKeyHelper`, `awsAuthRefresh`, `awsCredentialExport`, `gcpAuthRefresh`, `otelHeadersHelper`, `proxyAuthHelper`, `parentSettingsBehavior`, `modelPicker`, `policyHelper`, `permissions.defaultMode`, `customHeadersHelper`. The `customHeadersHelper` Scope note gives an exception for a command set in the same source as `forceLoginGatewayUrl`. |
| `env` | [Merges per variable across admin sources](/docs/en/managed-settings), under both `"first-wins"` and `"merge"` | `env` |
| Other strings, numbers, and Booleans | Takes the value from the highest source that sets it | `cleanupPeriodDays`, `model` |

Taking `sandbox.credentials.awsPairs` and `sandbox.ripgrep` whole requires Claude Code v2.1.257 or later.

A few keys add a condition that the table doesn't show:

* **`policyHelper`**: Claude Code honors it only when the highest source that carries a policy key is an MDM policy or a managed settings file, so under server-managed settings it doesn't apply.
* **`modelOverrides`**: pairs with `availableModels`. Claude Code takes `modelOverrides` from the highest source that sets it, unless a higher source sets `availableModels` without `modelOverrides`. In that case it ignores `modelOverrides` from every source.
* **`forceLoginGatewayUrl`, `gatewayInternalNetworks`, and the `"gateway"` value of `forceLoginMethod`**: Claude Code never reads any of them from server-managed settings, so a value there neither applies nor hides one set in an MDM policy or managed settings file. Among the admin sources on the machine, only the highest-ranked one that carries a policy key supplies them, whether or not server-managed settings are also present.
* **`forceLoginOrgUUID` and the `"claudeai"` and `"console"` values of `forceLoginMethod`**: look up which value applies in [Which managed source supplies login keys](/docs/en/managed-settings) rather than in the table.
* **`enforceAnthropicSignIn`, `allowedAdminConsoleOrgUUIDs`, and `allowNestedModelAccessUnderForceLogin`**: each entry's Scope note says which sources supply the key.
* **`allowedProviders`**: after the table's rule, the machine's own list still limits the result, as its entry's Scope note states.

To confirm which sources combined on a machine, run `/status` and [read the `Setting sources` line](/docs/en/managed-settings).

### `parentSettingsBehavior`

Choose whether Claude Code applies managed settings supplied by an embedding host process, such as the Agent SDK or an IDE extension, when an admin-deployed managed tier is also present. Set `"merge"` when a host needs to pass its own restrictions to the sessions it launches, for example Claude Desktop delivering a gateway's egress allowlist.

* **Scope**: `Managed`. Claude Code reads it from the highest-priority admin-controlled managed source.
* **Type**: string, one of:
  * `"first-wins"`: Claude Code drops the host-supplied settings when an admin-deployed managed tier is present
  * `"merge"`: Claude Code applies the host-supplied settings under the admin tier through a filter that keeps restrictive keys. Unless you [set the `allowManaged*Only` locks](/docs/en/claude-apps-gateway), permission allow rules and sandbox allowlists pass too
* **Default**: `"first-wins"`

```json managed-settings.json theme={null}
{
  "parentSettingsBehavior": "merge"
}
```

This key has no effect when no admin-deployed managed tier exists: the host's settings then apply as the only managed tier, still filtered. For the filter's limits and how the managed sources interact, see [Parent settings from embedding hosts](/docs/en/managed-settings) and [Restrict parent settings](/docs/en/claude-apps-gateway).

### `policyHelper`

Run an executable you deploy that computes managed settings at startup, so you can derive policy from device posture, identity, or a remote service instead of a static file. Claude Code runs the helper before it accepts the first prompt and treats the settings it emits as the managed settings for the session.

* **Scope**: `Managed`. Read from the macOS plist, the Windows HKLM registry, or the managed settings file. Claude Code reads the key from the highest-priority managed source that carries a [policy key](/docs/en/managed-settings) and runs the helper only when that source is one of those three; it ignores the key in server-managed settings, the HKCU registry, and host-supplied parent settings.
* **Type**: object with `path`, `timeoutMs`, and `refreshIntervalMs`
* **Default**: unset, so no helper runs

When server-managed settings deliver the policy at launch, they take precedence over the helper's source and the helper doesn't run.

If a later settings fetch reports the server-managed settings removed, Claude Code runs the helper at that point rather than waiting for the next launch. Its output governs the rest of the session, and a run that fails ends the session with the same message as a failed startup run (section: Helper failures).

This example runs the helper with a 5-second timeout and re-runs it every five minutes:

```json managed-settings.json theme={null}
{
  "policyHelper": {
    "path": "/usr/local/bin/claude-policy",
    "timeoutMs": 5000,
    "refreshIntervalMs": 300000
  }
}
```

#### Write the helper output

Claude Code runs the helper with no arguments, sets `CLAUDE_CODE_VERSION` in its environment, and reads a JSON envelope from stdout, capped at 1 MiB.

Put the settings under a `managedSettings` key. A bare settings object with no `managedSettings` key parses with `managedSettings` undefined and applies nothing, and Claude Code reports no error:

```json theme={null}
{
  "managedSettings": {
    "permissions": { "deny": ["Read(//etc/secrets/**)"] }
  }
}
```

When the helper emits `managedSettings`, that object becomes the managed settings source for the run. Claude Code reads the [cross-source keys](/docs/en/managed-settings) from it and doesn't merge [parent settings](/docs/en/managed-settings). It ignores the MDM, file, and HKCU sources, apart from keys such as these:

* **`forceRemoteSettingsRefresh`**: the startup check runs before the helper and reads any admin source
* **`enforceAnthropicSignIn`**: Claude Code reads it from the MDM policy or managed settings file
* **`inferenceIdpOidc`**: Claude Code reads it, and the gateway address that goes with it, from the MDM policy or managed settings file that names the helper

A helper that exits `0` with an envelope that omits `managedSettings` contributes no managed settings, and the other sources apply as usual.

#### Keys that only Claude Desktop uses

Claude Desktop reads the keys that only it uses, such as `sshHostAllowlist` and `disableDesktopLocalSessions`, without running the helper, so it treats a key that only the helper emits as unset. Set those keys in the MDM policy or managed settings file that names the helper.

#### Helper failures

A helper run fails when:

* `path` breaks the rules in `policyHelper.path`.
* No regular file is at `path`. Claude Code checks for the file before starting the helper, within the same `timeoutMs` budget, so an unresponsive network mount can cause the run to fail.
* The helper exits non-zero, is still running when `timeoutMs` elapses, or doesn't start at all, for example because it isn't executable.
* The helper writes more than 1 MiB to stdout or to stderr.
* stdout isn't a single JSON object, or its `managedSettings` has a [schema violation Claude Code can't repair](/docs/en/managed-settings).

When the startup run fails, Claude Code prints the reason and refuses to start. After a non-zero exit, the reason includes the helper's stderr, or its stdout when stderr is empty. After a timeout, the reason names the `timeoutMs` limit and includes none of the helper's output. The refusal covers interactive sessions, `claude -p`, Agent SDK sessions, [background sessions](/docs/en/agent-view), and most subcommands.

The refusal is deliberate, so a helper that needs outage resilience should serve from its own cache and exit `0`.

When a background refresh fails, Claude Code keeps the last successful policy in effect, and `/status` shows the failing refresh with its reason until a refresh succeeds. Each refresh runs under the same `timeoutMs` and failure rules as the startup run.

With `--debug`, Claude Code writes the helper's stderr from every run to the [debug log](/docs/en/debug-your-config).

Claude Code reports an invalid `policyHelper` value as a [dropped entry](/docs/en/managed-settings) and starts the session on the remaining managed settings without running a helper. Invalid values include a bare path string and a `timeoutMs` below its minimum.

To turn a helper off, remove the key from the source that sets it.

### `policyHelper.path`

Name the helper executable Claude Code runs. For what happens when the path breaks the rules below, see Helper failures.

* **Scope**: `Managed`. Read from the macOS plist, the Windows HKLM registry, or the managed settings file, wherever `policyHelper` is read.
* **Type**: string, an absolute path in normalized form, without `.` or `..` segments; on Windows, a drive-letter or UNC path that ends in `.exe`
* **Default**: none; required when `policyHelper` is set

```json managed-settings.json theme={null}
{
  "policyHelper": {
    "path": "/usr/local/bin/claude-policy"
  }
}
```

### `policyHelper.timeoutMs`

Set how long Claude Code waits for the helper before treating the run as failed. A timed-out run fails the same way as a non-zero exit, so at startup Claude Code refuses to start.

* **Scope**: `Managed`. Read from the macOS plist, the Windows HKLM registry, or the managed settings file, wherever `policyHelper` is read.
* **Type**: integer, milliseconds, minimum `1000`
* **Default**: `10000`

```json managed-settings.json theme={null}
{
  "policyHelper": {
    "path": "/usr/local/bin/claude-policy",
    "timeoutMs": 5000
  }
}
```

### `policyHelper.refreshIntervalMs`

Have Claude Code re-run the helper in the background on an interval so policy changes reach a running session. When a refresh succeeds, its output replaces the previous managed settings without a restart; when a refresh fails, Claude Code keeps the policy it already has.

* **Scope**: `Managed`. Read from the macOS plist, the Windows HKLM registry, or the managed settings file, wherever `policyHelper` is read.
* **Type**: integer, milliseconds: `0` to disable refresh, otherwise at least `60000`
* **Default**: unset, so Claude Code runs the helper once at startup

This example re-runs the helper every five minutes:

```json managed-settings.json theme={null}
{
  "policyHelper": {
    "path": "/usr/local/bin/claude-policy",
    "refreshIntervalMs": 300000
  }
}
```

### `wslInheritsWindowsSettings`

Have Claude Code on WSL read managed settings from the Windows policy chain, with HKLM and the Windows managed settings file taking priority over `/etc/claude-code` and HKCU below it. While the chain is on, Claude Code reads `/etc/claude-code` only when [no Windows admin document is present](/docs/en/managed-settings) in the HKLM registry value or the `C:\Program Files\ClaudeCode\` folder. Set it to extend the policy you already deploy on Windows to WSL sessions on the same machine, so they follow the same rules as host sessions. Claude Code honors it only when set in the HKLM registry key or in a managed settings file or drop-in under `C:\Program Files\ClaudeCode\`, both of which require Windows admin to write.

* **Scope**: `Managed`. In an admin-controlled Windows source.
* **Type**: Boolean
  * `true`: Claude Code on WSL reads managed settings from the Windows policy chain, and reads `/etc/claude-code` only when no Windows admin document is present
  * `false`: WSL reads only `/etc/claude-code`
* **Default**: `false`, so WSL reads only `/etc/claude-code`

```json managed-settings.json theme={null}
{
  "wslInheritsWindowsSettings": true
}
```

Once an admin source turns the chain on, HKCU policy joins it on WSL only when HKCU also sets the key to `true`. A Windows source that contains only this key, set to `true` or `false`, doesn't count as a policy source, so a lower-priority source still supplies the policy. This key has no effect on native Windows.

Claude Code reads `true` and `false` with or without quotes and reads `null` as removing the key. Requires Claude Code v2.1.282 or later. On those versions, Claude Code also skips `/etc/claude-code` in these cases:

* **An admin-controlled Windows source sets this key to a value other than `true`, `false`, or `null`**: it counts as a [present admin document](/docs/en/managed-settings) with the chain turned on. Claude Code skips HKCU too, and a startup warning names the key.
* **A managed settings file under `C:\Program Files\ClaudeCode\` exists but can't be read, or the HKLM value is too large to read**: the skip applies with the chain on or off.

## Global config settings

Save these keys in `~/.claude.json`, not in a settings file. Claude Code ignores them anywhere else. Claude Code and `/config` write most of them for you, and you can also edit them by hand.

### `autoConnectIde`

Connect to a running IDE automatically when you start Claude Code from an external terminal. Appears in `/config` as **Auto-connect to IDE (external terminal)** when you run Claude Code outside a VS Code or JetBrains terminal.

* **Scope**: `Global config`
* **Type**: Boolean
  * `true`: Claude Code connects to a running IDE automatically when you start it from an external terminal
  * `false`: Claude Code doesn't connect automatically from an external terminal; inside a VS Code or JetBrains terminal, or with `--ide`, it still connects
* **Default**: `false`
* **Per-session overrides**: [`CLAUDE_CODE_AUTO_CONNECT_IDE`](/docs/en/env-vars) takes precedence over this key for one session, in either direction

```json ~/.claude.json theme={null}
{
  "autoConnectIde": true
}
```

Claude Code ignores this key in `settings.json`.

### `autoInstallIdeExtension`

Let [`/ide`](/docs/en/commands) install the Claude Code IDE extension in a running VS Code, Cursor, or Devin Desktop when you run the command from an external terminal. Claude Code doesn't install or update the extension when you start `claude`. Before v2.1.318, Claude Code installs or updates the extension when you start `claude` in one of those editors' terminals, unless this key is `false`.

Appears in `/config` as **Auto-install IDE extension** when you run Claude Code inside a VS Code or JetBrains terminal.

* **Scope**: `Global config`
* **Type**: Boolean
  * `true`: `/ide` installs the extension
  * `false`: `/ide` doesn't install the extension
* **Default**: `true`
* **Per-session overrides**: [`CLAUDE_CODE_IDE_SKIP_AUTO_INSTALL`](/docs/en/env-vars) set to `1` skips the install for one session even when this key is `true`

```json ~/.claude.json theme={null}
{
  "autoInstallIdeExtension": false
}
```

Claude Code ignores this key in `settings.json`.

### `claudeInChromeDefaultEnabled`

Start every interactive CLI session with [Chrome integration](/docs/en/chrome) on, without passing `--chrome` each time. If you run [`claude remote-control`](/docs/en/remote-control), a session it starts for one of your [project](/docs/en/claude-projects) threads follows this key too, except in `bypassPermissions` mode. With Claude Code v2.1.287 or later, this key also applies to sessions in the [VS Code extension](/docs/en/vs-code-guide): see [Enable Chrome by default](/docs/en/chrome).

You set this key when you turn Chrome on by default from `/chrome` or answer the ["Claude in Chrome extension detected" dialog](/docs/en/chrome). Appears in `/config` as **Claude in Chrome enabled by default**.

* **Scope**: `Global config`
* **Type**: Boolean
  * `true`: Claude Code turns on Chrome integration when an interactive CLI session starts, as it does when you pass `--chrome`. In the VS Code extension, sessions connect to the browser as they start
  * `false`: interactive CLI sessions start with Chrome integration off, and Claude Code stops [offering to set it up](/docs/en/chrome). Pass `--chrome` to turn it on for one interactive session. In the VS Code extension, a session connects when you type `@browser`, as when the key is unset
* **Default**: unset, so Chrome integration is off and Claude Code can still offer to set it up
* **Per-session overrides**: `--chrome` and [`--no-chrome`](/docs/en/cli-reference) take precedence over this key for one interactive session

```json ~/.claude.json theme={null}
{
  "claudeInChromeDefaultEnabled": true
}
```

Claude Code ignores this key in `settings.json`.

### `copyFullResponse`

Make [`/copy`](/docs/en/commands) copy the full response every time, without showing the picker. Selecting **Always copy full response** in that picker sets this key to `true`. Appears in `/config` as **Skip the /copy picker**.

* **Scope**: `Global config`
* **Type**: Boolean
  * `true`: `/copy` copies the full response without showing the picker
  * `false`: when the response contains code blocks or blockquotes, `/copy` shows a picker where you choose one block or the full response
* **Default**: `false`

```json ~/.claude.json theme={null}
{
  "copyFullResponse": true
}
```

Claude Code ignores this key in `settings.json`.

### `copyOnSelect`

Copy text to your clipboard automatically when you finish selecting it with the mouse in [fullscreen rendering](/docs/en/fullscreen) or [agent view](/docs/en/agent-view). Appears in `/config` as **Copy on select** while fullscreen rendering is on.

* **Scope**: `Global config`
* **Type**: Boolean
  * `true`: Claude Code copies text to your clipboard when you finish selecting it
  * `false`: selecting text leaves your clipboard unchanged, and you [copy the selection with a keyboard shortcut](/docs/en/fullscreen) instead
* **Default**: `true`

```json ~/.claude.json theme={null}
{
  "copyOnSelect": false
}
```

Claude Code ignores this key in `settings.json`.

### `defaultToAgentsView`

Open [agent view](/docs/en/agent-view) instead of a new conversation when you run `claude` with no arguments. Appears in `/config` as **Open agents view by default** unless agent view is turned off (section: disableAgentView).

* **Scope**: `Global config`
* **Type**: Boolean
  * `true`: `claude` with no arguments opens agent view, unless agent view is turned off (section: disableAgentView)
  * `false`: `claude` with no arguments starts a new conversation
* **Default**: `false`

```json ~/.claude.json theme={null}
{
  "defaultToAgentsView": true
}
```

Claude Code ignores this key in `settings.json`.

### `diffTool`

Choose where Claude Code shows the diff of an `Edit` or `Write` change that it asks you to approve when a [VS Code](/docs/en/vs-code) or [JetBrains](/docs/en/jetbrains) IDE is connected. Appears in `/config` as **Diff tool** only while Claude Code is connected to a VS Code or JetBrains IDE.

* **Scope**: `Global config`
* **Type**: string, one of:
  * `"auto"`: Claude Code opens a diff awaiting your approval in a connected VS Code or JetBrains IDE's diff viewer
  * `"terminal"`: Claude Code keeps the diff in the terminal
* **Default**: `"auto"`

```json ~/.claude.json theme={null}
{
  "diffTool": "terminal"
}
```

Claude Code ignores this key in `settings.json`.

### `externalEditorContext`

When you press `Ctrl+G`, Claude Code opens the prompt you're typing in your [external editor](/docs/en/interactive-mode). With this key on, the editor buffer starts with Claude's previous response as `#` comment lines, so you can read it while you write, and Claude Code strips those lines when you save. Appears in `/config` as **Show last response in external editor**.

* **Scope**: `Global config`
* **Type**: Boolean
  * `true`: the editor buffer starts with Claude's previous response as `#` comment lines, which Claude Code strips when you save
  * `false`: the editor buffer opens with only your prompt
* **Default**: `false`

```json ~/.claude.json theme={null}
{
  "externalEditorContext": true
}
```

With it on, the buffer Claude Code opens looks like this, and only the text below the marker line is sent as your prompt:

```text theme={null}
# ─── Claude's last response (for reference; removed on save) ───
# I added the retry loop to fetchUser in src/api.ts and a test
# for the timeout case. Want me to wire the same retry into
# fetchOrders?
# ─── Write your reply below this line ──────────────────────────

Yes, and cap it at three attempts.
```

Claude Code keeps the last 50 lines of the response and marks the cut with `# … (earlier output truncated)`.

Claude Code ignores this key in `settings.json`.

### `leftArrowOpensAgents`

Press `←` on an empty prompt to [background the session and open agent view](/docs/en/agent-view). Set this key to `false` to turn the shortcut off. Appears in `/config` as **← opens agents** when agent view is available.

* **Scope**: `Global config`
* **Type**: Boolean
  * `true`: pressing `←` on an empty prompt in a session you started in the terminal backgrounds it and opens agent view
  * `false`: Claude Code turns the shortcut off; in a session you [attached to from agent view](/docs/en/agent-view), `←` on an empty prompt still detaches
* **Default**: `true`

```json ~/.claude.json theme={null}
{
  "leftArrowOpensAgents": false
}
```

Claude Code ignores this key in `settings.json`.

### `permissionExplainerEnabled`

> [!WARNING]
>
> Removed in v2.1.257, together with the `Ctrl+E` command explanation on Bash and PowerShell permission prompts. Setting it has no effect on current versions.

Through v2.1.256, you could press `Ctrl+E` on a Bash or PowerShell permission prompt to see a model-generated explanation of the command, and set this key to `false` to turn that shortcut off.

* **Scope**: `Global config`. On v2.1.256 and earlier.
* **Type**: Boolean
* **Default**: `true`

### `prStatusFooterEnabled`

Show a badge in the prompt footer for the current branch's open pull request or merge request, with a colored underline that shows its [status](/docs/en/interactive-mode). Appears in `/config` as **Show PR status footer**.

* **Scope**: `Global config`
* **Type**: Boolean
  * `true`: the footer shows the badge under the conditions in [PR review status](/docs/en/interactive-mode)
  * `false`: Claude Code skips the footer's pull request and merge request check and doesn't show that badge. A session you [attached to from agent view](/docs/en/agent-view) can still show a plain link to a pull request [linked to it](/docs/en/agent-view)
* **Default**: `true`

```json ~/.claude.json theme={null}
{
  "prStatusFooterEnabled": false
}
```

Claude Code ignores this key in `settings.json`.

### `showNotificationPreviews`

Choose whether [desktop notifications from your terminal](/docs/en/terminal-config) preview the conversation. Previews are rolling out gradually. When the rollout reaches you, `/config` lists the **Show previews in local notifications** row. Requires Claude Code v2.1.348 or later.

* **Scope**: `Global config`
* **Type**: Boolean
  * `true`: a notification can show the session's name and the start of Claude's reply or question
  * `false`: a notification shows a generic message, such as `Claude is waiting for your input`
* **Default**: `true`

```json ~/.claude.json theme={null}
{
  "showNotificationPreviews": false
}
```

Claude Code ignores this key in `settings.json`.

### `teammateDefaultModel`

> [!WARNING]
>
> Removed in v2.1.234, together with its `/config` row **Default teammate model**. Setting it has no effect on current versions.

Through v2.1.233, you set this key to the model for [agent team](/docs/en/agent-teams) teammates your prompt didn't name a model for: an alias such as `"sonnet"`, or `null` to follow the lead's model. For the model Claude Code picks for such teammates now, see [specify teammates and models](/docs/en/agent-teams).

* **Scope**: `Global config`. On v2.1.233 and earlier.
* **Type**: string, a model alias or full model ID, or `null`
* **Default**: unset

## See also

* [Configure permissions](/docs/en/permissions): rule syntax, permission modes, and workspace trust
* [Environment variables](/docs/en/env-vars): variables that control Claude Code
* [Tools available to Claude](/docs/en/tools-reference): the built-in tools and how each one behaves
* [Example settings files](/docs/en/settings-example): a personal file, a team file, and an organization's managed file
* [Set up Claude Code for your organization](/docs/en/admin-setup): how organizations decide what to enforce
* [Deploy managed settings](/docs/en/managed-settings): delivery mechanisms, precedence within the managed tier, and invalid entries in managed settings
* [Debug your configuration](/docs/en/debug-your-config): find invalid settings files with the `claude doctor` command


Source: https://code.claude.com/docs/en/settings-example

# Example settings files

> Realistic settings.json files for a developer, a team, and an organization: copy one, keep the keys you want, and change the values.

This page holds three example `settings.json` files, one for each place you save a setting:

* A developer's `~/.claude/settings.json`
* A team's `.claude/settings.json`, committed to the repository
* An organization's `managed-settings.json`

Each one is a plausible file for that reader, so you can see the shape and copy the parts you want. None of them is a recommended baseline. Every value comes from the key's entry on the [settings reference](/docs/en/settings-reference), which has its type, default, and where it can be set.

Each example has two tabs. **Copyable settings file** is the file as you'd save it. **What each key does** is the same file with a comment above each key; Claude Code doesn't accept comments in a settings file, so copy from the first tab.

## Your own settings

One developer's personal settings. It picks a model and effort, adjusts the terminal, and pre-approves one file read. Everything not listed keeps its default. A file like this goes in `~/.claude/settings.json`, where it applies to every project you open.

> [tab] Copyable settings file
>
> Save this as `~/.claude/settings.json`. It's valid JSON with no comments, so you can paste it as is and delete the keys you don't want.
>
> ```json ~/.claude/settings.json theme={null}
> {
>   "model": "claude-sonnet-5",
>   "modelSettings": {
>     "claude-sonnet-5": { "effortLevel": "xhigh" }
>   },
>   "editorMode": "vim",
>   "theme": "light-daltonized",
>   "statusLine": {
>     "type": "command",
>     "command": "jq -r '\"[\\(.model.display_name)] \\(.context_window.used_percentage // 0)% context\"'",
>     "padding": 2
>   },
>   "spinnerTipsEnabled": false,
>   "preferredNotifChannel": "terminal_bell",
>   "permissions": {
>     "allow": [
>       "Read(~/.zshrc)"
>     ]
>   },
>   "autoUpdatesChannel": "stable",
>   "cleanupPeriodDays": 20
> }
> ```

> [tab] What each key does
>
> The same file with a comment above each key. Read it here; copy from the other tab, because Claude Code doesn't accept comments in a settings file.
>
> ```jsonc ~/.claude/settings.json theme={null}
> {
>   // Start every session on Sonnet 5
>   "model": "claude-sonnet-5",
>   // Run Sonnet 5 above its default high level; /effort saves a level per model, and --effort sets one for a single session
>   "modelSettings": {
>     "claude-sonnet-5": { "effortLevel": "xhigh" }
>   },
>   // Vim keybindings in the prompt
>   "editorMode": "vim",
>   // The colorblind-friendly light theme
>   "theme": "light-daltonized",
>   // A status line below the prompt: model name and context used
>   "statusLine": {
>     "type": "command",
>     "command": "jq -r '\"[\\(.model.display_name)] \\(.context_window.used_percentage // 0)% context\"'",
>     "padding": 2
>   },
>   // Hide the tips that rotate under the spinner
>   "spinnerTipsEnabled": false,
>   // Ring the terminal bell for notifications, such as a finished task or a waiting permission prompt
>   "preferredNotifChannel": "terminal_bell",
>   // Let Claude Code read your .zshrc without asking
>   "permissions": {
>     "allow": [
>       "Read(~/.zshrc)"
>     ]
>   },
>   // Take updates from the stable channel
>   "autoUpdatesChannel": "stable",
>   // Delete session transcripts and other local session data older than 20 days
>   "cleanupPeriodDays": 20
> }
> ```

## A team's shared settings

One team's shared settings, committed to the repository so everyone who clones it gets the same permissions, hooks, and plugin marketplace. Save a file like this at `.claude/settings.json` at the top of the repository. What to know before you commit one:

* **Cloud sessions outside a [project](/docs/en/claude-projects)'s threads read it too.** A [cloud session](/docs/en/settings) with one repository starts inside the clone, so the committed file applies there as well.
* **Telemetry goes in managed or personal settings.** Claude Code ignores the [OpenTelemetry exporter variables](/docs/en/settings-reference) in a repository's settings files, apart from some values that turn telemetry off. Set them in [managed settings](/docs/en/monitoring-usage) for your organization, or in each person's `~/.claude/settings.json`.
* **Allow rules wait for trust.** Allow rules and `extraKnownMarketplaces` entries take effect after each person [trusts this folder itself](/docs/en/permissions), not only a parent folder; deny and ask rules apply in every session, trusted or not.
* **The hook is a script in the repo.** This file's hook runs `.claude/hooks/block-rm.sh`; [How a hook resolves](/docs/en/hooks) walks through writing it.
* **Rules match the command and path as written.** `Bash(git push *)` doesn't match [`git -C . push`](/docs/en/permissions). Some Bash commands [can still read a file that a `Read` deny rule covers](/docs/en/permissions), such as `grep -r` run from the directory that contains the file.

> [tab] Copyable settings file
>
> Save this as `.claude/settings.json` at the top of the repository and commit it. It's valid JSON with no comments, so you can paste it as is and delete the keys you don't want.
>
> ```json .claude/settings.json theme={null}
> {
>   "permissions": {
>     "allow": [
>       "Bash(npm run *)"
>     ],
>     "ask": [
>       "Bash(git push *)"
>     ],
>     "deny": [
>       "Read(./.env)",
>       "Read(./.env.*)",
>       "Read(./secrets/**)"
>     ]
>   },
>   "hooks": {
>     "PreToolUse": [
>       {
>         "matcher": "Bash",
>         "hooks": [
>           {
>             "type": "command",
>             "command": "\"${CLAUDE_PROJECT_DIR}\"/.claude/hooks/block-rm.sh"
>           }
>         ]
>       }
>     ]
>   },
>   "extraKnownMarketplaces": {
>     "acme-tools": {
>       "source": {
>         "source": "github",
>         "repo": "acme-corp/claude-plugins"
>       }
>     }
>   },
>   "enabledPlugins": {
>     "code-formatter@acme-tools": true
>   },
>   "sandbox": {
>     "enabled": true,
>     "filesystem": {
>       "allowWrite": [
>         "/tmp/build"
>       ]
>     },
>     "network": {
>       "allowedDomains": [
>         "registry.npmjs.org",
>         "*.example.com"
>       ]
>     }
>   },
>   "plansDirectory": "./plans"
> }
> ```

> [tab] What each key does
>
> The same file with a comment above each key. Read it here; copy from the other tab, because Claude Code doesn't accept comments in a settings file.
>
> ```jsonc .claude/settings.json theme={null}
> {
>   "permissions": {
>     // Run npm scripts without asking
>     "allow": [
>       "Bash(npm run *)"
>     ],
>     // Confirm before git push commands
>     "ask": [
>       "Bash(git push *)"
>     ],
>     // Deny reads of env files and the secrets folder by the file tools and file commands Claude Code recognizes, such as cat
>     "deny": [
>       "Read(./.env)",
>       "Read(./.env.*)",
>       "Read(./secrets/**)"
>     ]
>   },
>   // Before every Bash tool call, run a script in the repo that can block it
>   "hooks": {
>     "PreToolUse": [
>       {
>         "matcher": "Bash",
>         "hooks": [
>           {
>             "type": "command",
>             "command": "\"${CLAUDE_PROJECT_DIR}\"/.claude/hooks/block-rm.sh"
>           }
>         ]
>       }
>     ]
>   },
>   // Register the team's plugin marketplace on every clone
>   "extraKnownMarketplaces": {
>     "acme-tools": {
>       "source": {
>         "source": "github",
>         "repo": "acme-corp/claude-plugins"
>       }
>     }
>   },
>   // Enable one plugin from that marketplace; a plugin from an external source such as a GitHub repository still needs each person to install it once
>   "enabledPlugins": {
>     "code-formatter@acme-tools": true
>   },
>   // Sandbox commands: writable build dir; npm and example.com pre-allowed
>   "sandbox": {
>     "enabled": true,
>     "filesystem": {
>       "allowWrite": [
>         "/tmp/build"
>       ]
>     },
>     "network": {
>       "allowedDomains": [
>         "registry.npmjs.org",
>         "*.example.com"
>       ]
>     }
>   },
>   // Keep plan files inside the repo
>   "plansDirectory": "./plans"
> }
> ```

## An organization's managed settings

A `managed-settings.json` file that shows the shape of the managed keys, with one plausible value for each. It isn't a recommended policy: pick the keys that match your own requirements and set your own values. The example sets these keys:

* `forceLoginMethod` and `forceLoginOrgUUID` pin the login method and organization
* `availableModels` and `enforceAvailableModels` restrict which models sessions can use
* `permissions.deny` lists two [file read rules](/docs/en/permissions) and denies `curl` commands [as Claude writes them](/docs/en/permissions)
* `disableBypassPermissionsMode` removes the bypass permission mode
* The [`allowManagedPermissionRulesOnly`](/docs/en/settings-reference) key limits which permission rules from developers' settings apply, and [`allowManagedMcpServersOnly`](/docs/en/settings-reference) makes the managed MCP allowlist the only one that applies
* `allowedMcpServers` pins the MCP server by URL
* `strictKnownMarketplaces` allows one plugin marketplace
* `sandbox` sandboxes commands with a fixed network allowlist and no unsandboxed retry. Its `failIfUnavailable` key [stops Claude Code from starting where the sandbox can't run](/docs/en/sandbox-admin-config), except in an Anthropic-hosted environment
* `requiredMinimumVersion` sets a minimum Claude Code version
* `cleanupPeriodDays` shortens retention of session transcripts and other local data to seven days
* `companyAnnouncements` shows a message at startup

Administrators deploy a file like this as `managed-settings.json`, or the same JSON through MDM or [server-managed settings](/docs/en/server-managed-settings). One deployed file applies to every machine or account it reaches. To give a group different values, deploy a different file or profile to that group. On an Enterprise plan, you can instead [give the group its own configuration](/docs/en/server-managed-settings) in server-managed settings.

> [tab] Copyable settings file
>
> Deploy this as `managed-settings.json`, or the same JSON through MDM or the claude.ai console. It's valid JSON with no comments; replace the example organization UUID, server URL, and marketplace with your own and delete the keys you don't want.
>
> ```json managed-settings.json theme={null}
> {
>   "forceLoginMethod": "claudeai",
>   "forceLoginOrgUUID": [
>     "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
>   ],
>   "availableModels": [
>     "opus",
>     "sonnet"
>   ],
>   "enforceAvailableModels": true,
>   "permissions": {
>     "deny": [
>       "Bash(curl *)",
>       "Read(./.env)",
>       "Read(./secrets/**)"
>     ],
>     "disableBypassPermissionsMode": "disable"
>   },
>   "allowManagedPermissionRulesOnly": true,
>   "allowedMcpServers": [
>     {
>       "serverUrl": "https://api.githubcopilot.com/*"
>     }
>   ],
>   "allowManagedMcpServersOnly": true,
>   "strictKnownMarketplaces": [
>     {
>       "source": "github",
>       "repo": "acme-corp/approved-plugins"
>     }
>   ],
>   "sandbox": {
>     "enabled": true,
>     "failIfUnavailable": true,
>     "allowUnsandboxedCommands": false,
>     "network": {
>       "allowedDomains": [
>         "registry.npmjs.org",
>         "github.com"
>       ],
>       "allowManagedDomainsOnly": true
>     }
>   },
>   "requiredMinimumVersion": "2.1.150",
>   "cleanupPeriodDays": 7,
>   "companyAnnouncements": [
>     "Welcome to Acme Corp! Review our code guidelines at docs.example.com"
>   ]
> }
> ```

> [tab] What each key does
>
> The same file with a comment above each key. Read it here; copy from the other tab, because Claude Code doesn't accept comments in a settings file.
>
> ```jsonc managed-settings.json theme={null}
> {
>   // Only claude.ai logins, and only in this organization
>   "forceLoginMethod": "claudeai",
>   "forceLoginOrgUUID": [
>     "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
>   ],
>   // Only Opus and Sonnet models; with enforceAvailableModels, the Default option obeys the list too
>   "availableModels": [
>     "opus",
>     "sonnet"
>   ],
>   "enforceAvailableModels": true,
>   "permissions": {
>     // On every machine, deny curl commands, and deny reads of the project's .env file and secrets folder by the file tools and file commands Claude Code recognizes
>     "deny": [
>       "Bash(curl *)",
>       "Read(./.env)",
>       "Read(./secrets/**)"
>     ],
>     // Remove the bypass-permissions mode from every session
>     "disableBypassPermissionsMode": "disable"
>   },
>   // Limit which permission rules from user, project, and local settings apply
>   "allowManagedPermissionRulesOnly": true,
>   // Only the GitHub MCP server, matched by URL rather than by name, since a user can
>   // name any server "github". User-added servers that don't match don't load, including
>   // every stdio server when the list has only URL entries. The allowManagedMcpServersOnly
>   // key below makes this managed list the only allowlist that applies
>   "allowedMcpServers": [
>     {
>       "serverUrl": "https://api.githubcopilot.com/*"
>     }
>   ],
>   "allowManagedMcpServersOnly": true,
>   // Plugins can come only from this marketplace
>   "strictKnownMarketplaces": [
>     {
>       "source": "github",
>       "repo": "acme-corp/approved-plugins"
>     }
>   ],
>   // Turn on the sandbox, refuse to start if it can't be
>   // set up, and never let a blocked command retry outside the sandbox; network
>   // limited to npm and GitHub, and users can't add domains
>   "sandbox": {
>     "enabled": true,
>     "failIfUnavailable": true,
>     "allowUnsandboxedCommands": false,
>     "network": {
>       "allowedDomains": [
>         "registry.npmjs.org",
>         "github.com"
>       ],
>       "allowManagedDomainsOnly": true
>     }
>   },
>   // Refuse to start on versions older than 2.1.150
>   "requiredMinimumVersion": "2.1.150",
>   // Delete session transcripts and other local session data after 7 days
>   "cleanupPeriodDays": 7,
>   // A message every user sees at startup
>   "companyAnnouncements": [
>     "Welcome to Acme Corp! Review our code guidelines at docs.example.com"
>   ]
> }
> ```
