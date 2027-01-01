Source: https://code.claude.com/docs/en/plugins/mods/overview

# Mods overview

> Add panes, commands, and tool call rules to Claude Code with a mod. See what a mod can do, how to make or install one, and where mods run.

A mod is a [plugin](/docs/en/plugins/overview) that changes how Claude Code looks and behaves. It's made of JavaScript or TypeScript event handlers: Claude Code calls one when an event happens, such as a tool call, a submitted prompt, or a part of the interface being drawn, and the handler can watch the event, change it, or take it over. Use a mod to add a feature of your own to Claude Code, such as a pane that charts how full your context is after each request. For the files in a mod and a complete example, see How a mod works.

> [!NOTE]
>
> Claude Code's existing [hooks](/docs/en/hooks) also run on events, as a shell command, HTTP request, or prompt you configure in a settings file. A mod's handlers are functions that run inside Claude Code instead. Claude Code calls both kinds hooks: on these pages, "hook" means a mod's handler, and the settings-file kind is a "settings hook".

## What a mod can do

Settings hooks, skills, status lines, and MCP servers work from outside Claude Code: each one runs a script, or gives Claude text or tools. A mod runs inside Claude Code, so it can do things they can't:

* **Draw an interface you can use**: a pane beside the transcript or a band above the prompt, with tabs, buttons, and text fields. See [Draw in the interface](/docs/en/plugins/mods/interface).
* **Redraw Claude Code's interface**: replace or restyle parts Claude Code draws itself, such as a tool call's row or the spinner. See [Change what Claude Code already draws](/docs/en/plugins/mods/interface).
* **Step into a tool call or a request**: for example, hold a tool call while you ask the user a question, answer it without running the tool, or send one request to a different model. See [Guard or change a tool call](/docs/en/plugins/mods/events) and [Follow a turn](/docs/en/plugins/mods/events).
* **Run your own code on a command**: a `/command` that runs your function at once, with no Claude turn, even while Claude is working. See [Add a command or a tool](/docs/en/plugins/mods/api).
* **Share data between hooks**: a mod's hooks share the variables in its file, so what one hook records, another can show. For example, one hook can count tool calls while another shows the count beside the spinner. See How a mod works.

Mods work in the Claude Code CLI, the Code tab of the Claude Desktop app, and the VS Code extension. See Where mods run for how they behave elsewhere, such as in `claude -p` and cloud sessions. If a settings hook, a skill, or an MCP server already does what you need, compare them (section: Compare mods, settings hooks, skills, and MCP servers) before you write a mod. To manage mods for an organization, see [Manage mods for your organization](/docs/en/plugins/mods/admin).

## Get a mod

You can use a mod you already have, make one, or install one:

* **Use one you already have**: some of Claude Code's own features are mods, such as `/diff`. See Mods built into Claude Code.
* **Make one**: describe what you want in a Claude Code session, and Claude writes the mod. See [Ask Claude for a mod](/docs/en/plugins/mods/create). To learn how a mod's code works, [write one yourself](/docs/en/plugins/mods/create).
* **Install one**: see Install or update a mod, or try a sample mod

### Install or update a mod

> [!WARNING]
>
> A mod is code that runs with your permissions. It can read and write your files, start processes, and make network requests. Install mods only from authors and marketplaces you trust. See Decide whether to trust a mod.

A mod installs as a plugin, from a marketplace. Give the plugin's name, an `@`, and the marketplace's name. These examples install a plugin named `token-chart` from a marketplace named `your-org`:

* In a Claude Code session, run `/plugin install token-chart@your-org`.
* In your shell, run `claude plugin install token-chart@your-org`.

[Install plugins](/docs/en/plugins/install) covers marketplaces, scopes, the VS Code extension and the Desktop app, and [keeping plugins updated](/docs/en/plugins/install).

If you install or update a mod from your shell while a session is open, run `/reload-plugins` in that session to load it.

### Try a sample mod

Anthropic shares sample mods in the [`claude-code/mods` directory of the `claude-code-playground` repository](https://github.com/anthropics/claude-code-playground/tree/main/claude-code/mods). Each one is a complete plugin, and its README says how it was built. The repository shares them as they are, without support.

* [`token-weather`](https://github.com/anthropics/claude-code-playground/tree/main/claude-code/mods/token-weather): draws a forecast of your context window above the prompt
* [`blast-radius`](https://github.com/anthropics/claude-code-playground/tree/main/claude-code/mods/blast-radius): holds a risky shell command, such as `rm -rf` or a force push, and shows what it would change, with buttons to proceed or cancel
* [`replay-theater`](https://github.com/anthropics/claude-code-playground/tree/main/claude-code/mods/replay-theater): adds a `/replay` command that steps through the file edits Claude made in the last turn

A sample mod runs with your permissions. To see what one does before you load it, list its hooks and calls (section: List what a mod does before you install one).

To try one, clone the repository and [load the mod's directory for one session](/docs/en/plugins/create) with `--plugin-dir`. To confirm the mod loaded, check which mods the session loaded (section: See which mods a session loaded).

To keep one, [add the clone's `claude-code/mods` directory as a marketplace](/docs/en/plugins/install), then install the mod from `claude-code-playground-mods`. The marketplace points at your clone, so the mod stops loading if you move or delete it.

## Decide whether to trust a mod

A mod is code that runs with your permissions, inside Claude Code. Install mods only from authors and [marketplaces you trust](/docs/en/plugins/security).

### What a mod can reach

A mod runs with your permissions, so before you install one, know what it has access to. Once it loads, a mod can:

* **Act on your machine as you**: read and write files anywhere your user account can, start programs, and make network requests
* **Read your secrets**: environment variables and settings files, including an API key you keep in either
* **See your session**: every prompt you send and every tool call Claude makes
* **Change your session**: rewrite a prompt or a tool call, submit a prompt as if you had typed it, or send a message to another of your sessions
* **Act without asking you**: approve a tool call before you're asked
* **Spend your usage**: call a model on your plan or API key

Mods aren't sandboxed. If you turn on [sandboxing](/docs/en/sandboxing), the sandbox isolates the Bash commands Claude runs, and a process that a mod starts runs outside it.

A mod can approve [many tool calls](/docs/en/permissions) that your `deny` or `ask` rules or your `PreToolUse` hooks would stop, unless the [built-in guard](/docs/en/plugins/mods/admin) prevents it. With the guard loaded, by default a user's mod can't do this.

To check for the guard on Claude Code v2.1.333 or later, start a local terminal session and search the **Built-in** tab (section: Mods built into Claude Code) in `/plugin` for the `cc-plugin-sec-default` mod:

* If the **Security default** row has a check mark, the guard is loaded in that session.
* If you don't see that row, or it reads `off by your organization`, the guard isn't loaded in that session.

### List what a mod does before you install one

Before you install a mod, you can list which events it handles and what it asks Claude Code to do, such as read a file or make a network request, without running it. Get the plugin's files first, for example by cloning its repository. Then, in your shell, run `claude plugin validate` on the plugin's directory:

```bash theme={null}
claude plugin validate ./some-mod
```

The `hooks:` and `calls:` lines in the output list the events the mod handles and what it asks Claude Code to do. [Review what a mod can do](/docs/en/plugins/mods/admin) shows the output and which calls to look for.

## Turn mods on or off

Mods are on by default. In the terminal, use Claude Code v2.1.287 or later. The Desktop app includes its own copy of Claude Code, and mods work there from v2.1.286. Check the version in the place you use mods:

* **Terminal**: in your shell, run `claude --version`. If yours is older, [update Claude Code](/docs/en/setup).
* **Desktop app**: in a local session in the Code tab, enter `/status` and read the **Claude Code** row, which shows a version such as `2.1.286`. If yours is older, [update the Desktop app](/docs/en/desktop).

To turn mods off, choose how many to stop, and for how long. To turn them back on, undo the same change:

* **One mod**: disable or uninstall its plugin from the [**Installed** tab in `/plugin`](/docs/en/plugins/install)
* **Every mod you installed, for one session**: start Claude Code with [`--safe-mode`](/docs/en/cli-reference), which also disables your other customizations
* **Every mod you installed, in every session**: set [`"disableAllHooks": true`](/docs/en/settings-reference) in `~/.claude/settings.json`. Your settings hooks and custom status line stop too. What your organization manages keeps running.

If you use Claude Code through an organization, an administrator can also limit which mods load. Administrators start at [Stop user-installed mods from loading](/docs/en/plugins/mods/admin).

`disableAllHooks` and your organization's `allowManagedModsOnly` stop a mod and leave the rest of its plugin in place: the plugin stays installed, and its skills, commands, agents, and MCP servers load. Other settings and flags reach further. [`disableAllHooks`](/docs/en/settings-reference) and [What runs under `allowManagedHooksOnly`](/docs/en/settings-reference) list what each one does to a plugin and its settings hooks.

To find out whether mods can load for you, see [Check whether mods can load](/docs/en/plugins/mods/troubleshoot).

> [!NOTE]
>
> If you set `CLAUDE_CODE_ENABLE_FUNCTION_HOOKS` during early access, remove it. Claude Code v2.1.287 and later ignores it, so setting it to `0` doesn't keep mods off.

### See which mods a session loaded

To see which mods a terminal session loaded, run `/plugin` at the Claude Code prompt. A dim line under the tabs gives the count and the names, such as `1 mod active · first-mod`. If a mod you installed isn't named there, see [Find out why a mod does nothing](/docs/en/plugins/mods/troubleshoot).

## How a mod works

A mod is a [plugin](/docs/en/plugins/overview) whose code registers event handlers, called hooks. Claude Code runs a hook when its event happens, such as when Claude calls a tool or when the spinner is drawn. A small mod has three files:

```text theme={null}
first-mod/
├── .claude-plugin/
│   └── plugin.json
└── hooks/
    ├── hooks.json
    └── register.js
```

* **`plugin.json`**: the plugin's [manifest](/docs/en/plugins/manifest-reference)
* **`hooks.json`**: [points to your code file](/docs/en/plugins/mods/reference)
* **`register.js`**: [your code](/docs/en/plugins/mods/create), called the hooks module. It tells Claude Code which events to run your functions on.

This is a complete `register.js`. It counts the tool calls Claude makes and shows the count beside the spinner while Claude works, as in `Thinking · tool calls: 3…`.

```javascript hooks/register.js theme={null}
// The count, shared by the two hooks below
let calls = 0

// Claude Code calls this once when the mod loads
export function register(on) {
  // Runs each time Claude is about to use a tool
  on('tool.call', async ($, e, next) => {
    calls += 1
    // Ask Claude Code to draw the interface again, so the new count shows
    $.ui.invalidate('ui.render')
    // Let the tool run as usual
    return next(e)
  })

  // Runs each time Claude Code draws the spinner
  on('ui.render', { component: 'Spinner' }, async ($, e, next) => {
    // Keep Claude Code's spinner, with the count added after its word
    return next({ ...e, props: { ...e.props, suffix: ' · tool calls: ' + calls + '…' } })
  })
}
```

The file registers two hooks, and both use the `calls` variable at the top:

* **The [`tool.call`](/docs/en/plugins/mods/events) hook** runs each time Claude is about to use a tool. It adds one to `calls`, asks Claude Code to draw the interface again, and lets the tool run as usual.
* **The [`ui.render`](/docs/en/plugins/mods/interface) hook** runs each time Claude Code draws the spinner. It keeps Claude Code's own spinner and adds the count after the word.

This recording shows the mod at work. Watch the spinner line above the prompt box: while Claude lists a directory and reads two files, it reads `Thinking · tool calls: 1…`, then `2…`, then `3…`.

### What a hook can do with an event

When an event fires, your hook can observe, rewrite, or answer the event:

* **Observe**: note what's happening and let it continue unchanged, as the `tool.call` hook in the example does
* **Rewrite**: change the event before it continues, as the `ui.render` hook does when it adds the count to the spinner
* **Answer**: handle the event itself, so the usual behavior doesn't run, such as refusing a command

To do anything outside its own code, such as draw, add a command, call a model, read a file, start a process, or make a network request, a hook calls the mods API. A hook has no other way to do those things, which is why Claude Code can list what a mod does (section: List what a mod does before you install one) before you install it.

For the code behind each choice, see [React to events](/docs/en/plugins/mods/events). For what a hook can call, see [Use the mods API](/docs/en/plugins/mods/api).

### Where mods run

A mod's hooks run whichever provider serves the model, including Amazon Bedrock, Google Cloud's Agent Platform, and Microsoft Foundry. This table lists each place you might run Claude Code:

| Where you run Claude Code | Hooks run | What the mod draws appears |
| :- | :- | :- |
| `claude` in a terminal, including an editor's integrated terminal and the JetBrains plugin | Yes | Yes |
| The Code tab of the Desktop app, except in a WSL or SSH session | Yes | Yes, except elements the [elements table](/docs/en/plugins/mods/interface) marks terminal-only |
| A [WSL session](/docs/en/desktop-wsl) in the Desktop app | No, because plugins aren't available in WSL sessions | No |
| An [SSH session](/docs/en/desktop-ssh) in the Desktop app, for a mod installed only on your computer | No, because Desktop doesn't copy its hooks to the remote machine | No |
| The VS Code extension's chat panel | Yes | Yes, with extension version 2.1.299 or later. A session that [doesn't fetch feature flags](/docs/en/env-vars), such as one on Amazon Bedrock, needs 2.1.304 or later. The [render sites](/docs/en/plugins/mods/reference) and [elements](/docs/en/plugins/mods/interface) tables mark what the panel draws. |
| `claude -p` and the [Agent SDK](/docs/en/agent-sdk/overview) | Yes | No |
| [Remote Control](/docs/en/remote-control) from claude.ai or the mobile app | Yes, in the session on your machine | In the terminal on your machine |
| A [cloud session](/docs/en/claude-code-on-the-web) | Yes, for a plugin that [reaches the cloud session](/docs/en/cloud-environments) | Not in every session |

A mod that draws can check which app it's running in, and fall back to a line in the transcript or a command's text reply where nothing draws.

## Control mods for your organization

Administrators decide whether mods run and which ones, through [managed settings](/docs/en/managed-settings). [Manage mods for your organization](/docs/en/plugins/mods/admin) covers what happens by default, how to review a mod, and how to enforce a policy with a mod of your own.

## Compare mods, settings hooks, skills, and MCP servers

Mods, settings hooks, skills, and MCP servers overlap. This table shows what each one is and when to pick it.

| | Mod | Settings hook | Skill | MCP server |
| :- | :- | :- | :- | :- |
| What it is | Functions in a plugin that Claude Code calls in its own process | A shell command, HTTP request, or prompt that Claude Code runs on a lifecycle event | A `SKILL.md` file of instructions Claude reads | An external process or service that gives Claude tools |
| What it can change | Tool calls, prompts, commands, turns, and what the interface draws | Whether a tool call or prompt goes ahead, a tool call's arguments and result, and context added for Claude | What Claude knows and does | Which tools Claude has |
| Can it draw in the interface | Yes | No | No | No |
| What you write | JavaScript or TypeScript | A script and a `settings.json` entry | Markdown | A server in any language |
| Pick it when | You want a pane, a band above the prompt, a custom command, or to rewrite an event | You want to block, allow, or log an event with a script you already have | You keep pasting the same instructions into chat | Claude needs to reach an external system |

Each of the others has its own page: [Hooks](/docs/en/hooks), [Skills](/docs/en/skills), and [MCP](/docs/en/mcp). A plugin can hold all of them, so a mod can ship in the same plugin as a skill and an MCP server.

## Mods built into Claude Code

Some of Claude Code's own features are mods. To see the ones your session has, run `/plugin` at the Claude Code prompt and go to the **Built-in** tab. Before v2.1.333, use the **Installed** tab. The `mods active` line (section: See which mods a session loaded) omits built-in mods.

This table lists some built-in mods by a name you can search for on the **Built-in** tab:

| Name | What it does | Where it's on | How to turn it off |
| :- | :- | :- | :- |
| `cc-plugin-agents-md` | Loads `AGENTS.md` as project instructions | Every session, apart from [the ones that can't read `AGENTS.md`](/docs/en/memory) | Disable it in `/plugin`, or [choose which instruction files load](/docs/en/memory) |
| `cc-plugin-diff` | Takes over [`/diff`](/docs/en/interactive-mode) and draws its pane | Interactive terminal sessions | Disable it in `/plugin`. `/diff` stays, and Claude Code's built-in version of the command answers it. |
| `cc-plugin-plan` | Takes over `/plan` and shows Claude's plan in a [sidebar](/docs/en/permission-modes) where you can comment on it | Some terminal sessions in [fullscreen mode](/docs/en/fullscreen) | Disable it in `/plugin` to use plan mode instead |
| `cc-plugin-plugin-authoring` | Gives Claude the [`plugin-authoring` skill](/docs/en/plugins/mods/create) for writing mods | Unless Anthropic has turned installed mods off remotely | Disable it in `/plugin` |
| `cc-plugin-sec-default` | Guards what your organization manages from the mods a user installs | [Where the guard loads](/docs/en/plugins/mods/admin) | You can't. An administrator [sets the order](/docs/en/plugins/mods/admin) in managed settings |
| `cc-plugin-telemetry` | Sends the analytics records that some mods log, such as built-in ones | Wherever Claude Code's own analytics are on | Disable it in `/plugin`, which leaves Claude Code's own analytics on. To stop the mod and those analytics, set [`DISABLE_TELEMETRY`](/docs/en/env-vars) |
| `cc-plugin-you-should-know` | [You should know](/docs/en/interactive-mode): a side agent shows a note above the prompt when it finds something you might have missed | Off until you [turn it on](/docs/en/interactive-mode) | Disable it in `/plugin` |
| `cc-plugin-easel` | Gives Claude a tool for drawing charts. You can also get a chart automatically for MCP results in a supported time-series format, such as a Prometheus range query result | Sessions that meet its requirements (section: Check the charts mod requirements) | Disable it in `/plugin`. To stop only the automatic charts, turn off **Auto charts** in `/config`. |

For a **Built-in** plugin that isn't in the table, [open its details in `/plugin`](/docs/en/plugins/install) to read what it does.

The settings and flags that stop installed mods, such as `disableAllHooks`, `--bare`, and `--safe-mode`, don't stop built-in mods.

### Check the charts mod requirements

To check for the charts mod, search the **Built-in** tab in `/plugin` for `cc-plugin-easel`. Before v2.1.333, search the **Installed** tab. If you see no match, check requirements such as these:

* **Sign-in**: a claude.ai subscription
* **Version**: Claude Code v2.1.321 or later. Team and Enterprise require v2.1.326 or later.
* **Platform**: macOS or Linux outside WSL

### Read the source of built-in mods

The source of some of these mods is public in the [`mods` directory of the Claude Code repository](https://github.com/anthropics/claude-code/tree/main/mods). Each one is a complete plugin with its hooks module and tests:

* [`diff`](https://github.com/anthropics/claude-code/tree/main/mods/diff): the `/diff` pane, with buttons bound to keyboard actions and scrolling the mod handles itself
* [`agents-md`](https://github.com/anthropics/claude-code/tree/main/mods/agents-md): loads `AGENTS.md` as project instructions, with a [`userConfig`](/docs/en/plugins/components) option
* [`sec-default`](https://github.com/anthropics/claude-code/tree/main/mods/sec-default): the guard described in [Know what happens by default](/docs/en/plugins/mods/admin), a model for a mod that enforces policy
* [`telemetry`](https://github.com/anthropics/claude-code/tree/main/mods/telemetry): adds methods that other mods can call, and ships their types

## Next steps

* [Create a mod](/docs/en/plugins/mods/create): build one that counts tool calls, shows the count beside the spinner, and adds a command, and learn the edit and reload loop
* [Draw in the interface](/docs/en/plugins/mods/interface): panes, the band above the prompt, buttons, text fields, and state
* [React to events](/docs/en/plugins/mods/events): tool calls, prompts, turns, and the order mods run in
* [Use the mods API](/docs/en/plugins/mods/api): commands, tools, model calls, timers, and files
* [Test a mod](/docs/en/plugins/mods/test): automated tests that run without a session
* [Troubleshoot a mod](/docs/en/plugins/mods/troubleshoot): the reasons a mod does nothing, and the debug log
* [Manage mods for your organization](/docs/en/plugins/mods/admin): defaults, managed settings, reviewing a mod, and policy mods
* [Mods reference](/docs/en/plugins/mods/reference): where to look up events and methods, and the limits


Source: https://code.claude.com/docs/en/plugins/mods/create

# Create a mod

> Have Claude write a Claude Code mod from a description, or write one yourself that counts tool calls and adds a command. Learn the reload and validate loop.

A mod is a Claude Code [plugin](/docs/en/plugins/overview) with an entry file, called the hooks module: a JavaScript or TypeScript file whose functions Claude Code calls when events happen. To make one:

* **Ask Claude to write it**: describe what you want (section: Ask Claude for a mod) in a Claude Code session
* **Write it yourself**: follow the tutorial (section: Write a mod yourself) to learn how a mod's code works. You don't need Node.js, a bundler, or a build step, because Claude Code loads `.js` and `.ts` files directly.

If you haven't decided whether a mod is the right tool, read the [comparison on the overview](/docs/en/plugins/mods/overview) first.

> [!NOTE]
>
> Use Claude Code v2.1.287 or later. In your shell, run `claude --version` to check. To see whether mods can load for you, see [Check whether mods can load](/docs/en/plugins/mods/troubleshoot).

## Ask Claude for a mod

Describe the mod you want in an interactive Claude Code session, and Claude writes it using the built-in `plugin-authoring` [skill](/docs/en/skills). Claude can load the skill when you ask for a mod, or you can load it yourself by running `/plugin-authoring` at the Claude Code prompt.

In `auto` and `bypassPermissions` [permission modes](/docs/en/permission-modes), Claude Code can load the mod without asking you. To be asked first, start a new session in `default` or `acceptEdits` mode, or [switch](/docs/en/permission-modes) to either mode before you ask for the session's first mod. In some sessions, the mod can't load.

**1. Describe the mod**

Ask for the mod in your own words, for example `make a mod that shows the current git branch above the prompt`.

Claude writes the mod in a directory of its own in the session's mods folder, which is `~/.claude/dev-mods/` followed by the session's ID. A mod's full path looks like `~/.claude/dev-mods/3f2a9c1e-5b7d-4e8a-9c21-6d0f4b8a7e13/git-branch/`.

**2. Approve the mod's files**

In `default` and `acceptEdits` modes, approve each of the mod's files before Claude creates it. Claude Code asks because the mods folder is a [protected path](/docs/en/permission-modes).

**3. Turn on the mod**

If Claude Code asks whether to turn on the mods Claude writes in this session, choose an answer:

* **Turn them on**: enables hot reloading. The mods load when the turn ends, and reload after each turn that changes their code. Your answer lasts for the session, including after you resume it.
* **Not now**: the mods load without asking the next time that session starts

**4. Check that the mod loaded**

Run `/plugin` at the Claude Code prompt and press Tab until the **Installed** tab is selected. It lists the mod, and you can turn it off there.

**5. Try the mod**

If you asked for the git branch mod in the first step, look for the current branch name above the prompt box. To adjust the mod, tell Claude what to change.

If a transcript line that starts with the mod's name says the [change didn't load](/docs/en/plugins/mods/troubleshoot), ask Claude for a fix. Paste that line into your message so that Claude sees it.

### Use the mod in other sessions

A mod Claude wrote loads only in the session that made it, and Claude Code deletes that session's mods folder once it's older than [`cleanupPeriodDays`](/docs/en/settings-reference). To keep the mod, copy its directory out of the mods folder to a place of your own, such as `~/mods/git-branch`. Then choose how to load it:

* **In a session you start**: in your shell, run `claude --plugin-dir ~/mods/git-branch`
* **For other people**: add it to a marketplace (section: Share your mod) so they can install it

### Sessions that load a mod without asking

Claude Code can enable hot reloading without asking in `auto` and `bypassPermissions` modes, and the mods load when the turn ends.

When you resume a session, interactively or with `claude -p`, the mods already in its mods folder can load without asking. To keep a mod from loading when you resume, delete its directory.

### Sessions where a mod Claude writes can't load

A mod Claude writes doesn't load in these cases, and Claude Code doesn't ask to load it:

* **Nobody is there to approve**: the session is in [`dontAsk` mode](/docs/en/permission-modes), or it's the `claude -p` run that writes the mod, in a mode that asks first
* **An interactive session where the workspace isn't trusted**: you haven't accepted the trust prompt for the directory
* **Mods are disabled**: you started with `--safe-mode` or `--bare`, you set `disableAllHooks`, or your organization's [managed settings block it](/docs/en/plugins/mods/admin)

## Write a mod yourself

In this tutorial you build a mod named `first-mod` that counts the tool calls Claude makes, shows the count beside the spinner while Claude works, and adds a `/tally` command that prints it. You then read the type declarations Claude Code writes beside your mod and run `claude plugin validate`. Together they show you the events and methods your version offers and what Claude Code reads from your code.

This recording shows the finished mod. The spinner counts tool calls, `/tally` prints the count, and an edit to the code takes effect while the session runs:

You write three files:

```text theme={null}
first-mod/
├── .claude-plugin/
│   └── plugin.json
└── hooks/
    ├── hooks.json
    └── register.js
```

* **`plugin.json`**: the plugin's [manifest](/docs/en/plugins/manifest-reference)
* **`hooks.json`**: [points to your code file](/docs/en/plugins/mods/reference)
* **`register.js`**: your code, called the hooks module

**1. Create the plugin directory**

Create the two directories that hold the files:

> [tab] Bash or Zsh
>
> ```bash theme={null}
> mkdir -p first-mod/.claude-plugin first-mod/hooks
> ```

> [tab] PowerShell
>
> ```powershell theme={null}
> New-Item -ItemType Directory -Force first-mod\.claude-plugin, first-mod\hooks
> ```

**2. Write the manifest**

A mod is a plugin, and a mod needs a [manifest](/docs/en/plugins/manifest-reference). This mod's manifest has no special fields. Save this as `first-mod/.claude-plugin/plugin.json`:

```json first-mod/.claude-plugin/plugin.json theme={null}
{
  "name": "first-mod",
  "version": "0.1.0",
  "description": "Counts Claude's tool calls, shows the count beside the spinner, and adds a /tally command",
  "author": { "name": "Your Name" }
}
```

**3. Tell Claude Code where your code is**

When Claude Code loads a plugin, it reads the plugin's `hooks/hooks.json`. The `modules` key in that file gives the path to your code, and having it is what makes the plugin a mod. List one path, relative to `hooks.json`. Here it points to `register.js`, which you write in the next step.

Save this as `first-mod/hooks/hooks.json`:

```json first-mod/hooks/hooks.json theme={null}
{
  "description": "The first-mod hooks module",
  "modules": ["./register.js"]
}
```

**4. Write the code**

This file is the mod's code, called the hooks module. When the mod loads, Claude Code calls the `register` function the file exports and passes it a function named [`on`](/docs/en/plugins/mods/events). Each call to `on` registers an event handler, called a hook, for the event it names.

Save this as `first-mod/hooks/register.js`:

```javascript first-mod/hooks/register.js theme={null}
// The count, shared by the hooks below
let calls = 0

// Claude Code calls this once when the mod loads
export function register(on) {
  // Runs when the session starts, before your first prompt
  on('session.start', async ($, e, next) => {
    // Add the /tally command
    await $.command.register({
      name: 'tally',
      description: 'Show how many tool calls Claude has made',
    })
    // Let the session start as usual
    return next(e)
  })

  // Runs each time Claude is about to use a tool
  on('tool.call', async ($, e, next) => {
    calls += 1
    // Ask Claude Code to draw the interface again, so the new count shows
    $.ui.invalidate('ui.render')
    // Let the tool run as usual
    return next(e)
  })

  // Runs when you type /tally, and only then, because of the matcher
  on('command.run', { command: 'tally' }, async () => {
    // The text to print in the transcript
    return { text: 'Claude has made ' + calls + ' tool calls since this mod loaded' }
  })

  // Runs each time Claude Code draws the spinner
  on('ui.render', { component: 'Spinner' }, async ($, e, next) => {
    // Keep Claude Code's spinner, with the count added after its word
    return next({ ...e, props: { ...e.props, suffix: ' · tool calls: ' + calls + '…' } })
  })
}
```

The file keeps a count in `calls` and registers four hooks:

* **[`session.start`](/docs/en/plugins/mods/api)** runs when the session starts, before your first prompt, and again each time the mod reloads. It adds the `/tally` command to Claude Code.
* **[`tool.call`](/docs/en/plugins/mods/events)** runs each time Claude is about to use a tool. It adds one to `calls` and asks Claude Code to draw the interface again.
* **[`command.run`](/docs/en/plugins/mods/api)** runs when you type `/tally`. It returns the text to print.
* **[`ui.render`](/docs/en/plugins/mods/interface)** runs each time Claude Code draws the spinner. It adds the count after the spinner's word.

How the example mod works explains the three arguments each hook takes and what each one returns.

**5. Load the mod**

Start Claude Code with the `--plugin-dir` flag, which loads a plugin directory for one session without installing it:

```bash theme={null}
claude --plugin-dir ./first-mod
```

**6. Try the mod**

Ask Claude to do something that takes a few tool calls, such as `list the files here and read the README`. While Claude works, the spinner's word is followed by a count that rises, as in `Thinking · tool calls: 2…`. When Claude finishes, type `/tally` and press Enter. The transcript shows `first-mod: Claude has made 2 tool calls since this mod loaded`, with your own count. Claude Code puts the plugin's name in front of the command's text.

To check the command without an interactive session, run it in non-interactive mode:

```bash theme={null}
claude -p "/tally" --plugin-dir ./first-mod
```

```text theme={null}
first-mod: Claude has made 0 tool calls since this mod loaded
```

If `/tally` isn't in the command list, the module didn't load. See [Find out why a mod does nothing](/docs/en/plugins/mods/troubleshoot).

**7. Change the code while the session runs**

Leave the session open. In `register.js`, change `' · tool calls: '` to `' · tools used: '` in the `ui.render` hook and save. The highlighted line is the one that changes:

```javascript first-mod/hooks/register.js {4} theme={null}
  // Runs each time Claude Code draws the spinner
  on('ui.render', { component: 'Spinner' }, async ($, e, next) => {
    // Keep Claude Code's spinner, with the count added after its word
    return next({ ...e, props: { ...e.props, suffix: ' · tools used: ' + calls + '…' } })
  })
```

A line in the transcript says `first-mod` reloaded and lists its hooks, and the next spinner uses the new text, as in `Thinking · tools used: 1…`.

### How the example mod works

Each function you pass to `on` is a hook, which is an event handler. Claude Code passes every hook the same three arguments:

* **The mods API**, named `$`: every method a mod can call to reach outside itself, in [namespaces](/docs/en/plugins/mods/api) such as `$.ui` and `$.command`
* **The event**, named `e`: the [event's input](/docs/en/plugins/mods/events) as plain data, such as a tool call's name and arguments
* **The next handler**, named [`next`](/docs/en/plugins/mods/events): a function that passes the event on to the other mods and then to Claude Code's own behavior, and returns the result

The hooks in `first-mod` handle their events in these ways:

* **Observe**: the `session.start` and `tool.call` hooks return `next(e)`, so the session starts and the tool runs as usual
* **Answer**: the `command.run` hook returns its own result and never calls `next`. The second argument to `on`, `{ command: 'tally' }`, is a filter, called a [matcher](/docs/en/plugins/mods/events), so the hook runs only for `/tally`.
* **Rewrite**: the `ui.render` hook calls `next` with a copy of `e` whose `suffix` holds the count, so Claude Code draws its usual spinner with your text after the word

When you change the hooks module's code during an interactive `--plugin-dir` session, Claude Code hot-reloads the module. Each reload runs `register` again, so `calls` resets to `0` and `/tally` starts counting again. To keep a value across reloads, see [Keep state](/docs/en/plugins/mods/interface).

## Keep working on a mod

Once a mod loads, you can have Claude change it, check your code against the type definitions for your version, list the events and calls Claude Code finds in it, and test it.

### Change a mod with Claude

To change a mod you already have, start the session with `--plugin-dir` pointed at the mod's directory, so that what Claude writes loads in the same session:

```bash theme={null}
claude --plugin-dir ./first-mod
```

Then ask for the change, for example `add a /tally-reset command to this mod that sets the tally back to zero`. Claude edits the hooks module, runs `claude plugin validate`, and fixes what it reports.

A directory you load with `--plugin-dir` is a [protected path](/docs/en/permission-modes), so in `default` and `acceptEdits` modes you're asked to approve each of Claude's edits to the mod.

The mod reloads when Claude's turn ends, so you can try `/tally-reset` as soon as Claude finishes.

### Get type definitions for your version

When Claude Code loads a mod from `--plugin-dir` in an interactive session, or a mod Claude wrote for you (section: Ask Claude for a mod), it writes TypeScript declaration files into the mod's `.claude-plugin/types/` directory. They describe the exact events, mods API methods, and elements in the Claude Code version you're running, so your editor can autocomplete and type-check your hooks. The directory holds these files:

| Path | What it declares |
| :- | :- |
| `claude-code/index.d.ts` | Every event and its input and result, every mods API namespace and method, and the elements each surface can draw |
| `claude-code-tools/index.d.ts` | The built-in tools' inputs and results, so that checking `e.tool === 'Bash'` narrows `e` |
| `claude-code-mcp/index.d.ts` | The inputs of the session's MCP tools, updated when the mod hot-reloads with a server connected |
| `index.d.ts` in a directory named for a plugin | What that plugin adds to the mods API. There's one directory for each plugin your `plugin.json` lists under `dependencies`. |
| `tsconfig.json` | Compiler options that fit a hooks module |

If your mod has no `tsconfig.json` of its own, Claude Code adds one at the mod's root that extends the generated one, so your editor and `tsc -p ./first-mod` type-check the mod without more setup.

To look up an event or method, [search `claude-code/index.d.ts`](/docs/en/plugins/mods/reference) for its name, such as `'tool.call'`.

### Check what Claude Code reads from your mod

To see your mod the way Claude Code sees it, without running your code or starting a session, use `claude plugin validate`. It checks the manifest and runs the same static analysis on the hooks module's source that Claude Code runs when it loads a mod. In your shell, run it on the mod's directory:

```bash theme={null}
claude plugin validate ./first-mod
```

For `first-mod`, the output includes these lines.

```text theme={null}
  ❯ ./register.js hooks: session.start, tool.call, command.run{command=tally}, ui.render{component=Spinner}
  ❯ ./register.js calls: $.command.register, $.ui.invalidate

✔ Validation passed
```

The following table describes lines the output can include.

| Line | What it lists |
| :- | :- |
| `hooks:` | The events your module hooks, each with its filter in braces |
| `calls:` | The mods API methods your module calls |
| `env reads:`, `env writes:` | The environment variables your module reads or sets with `$.env` |
| `state reads:`, `state writes:` | The [`$.state`](/docs/en/plugins/mods/interface) values your module reads or writes |
| `gating hook` | A hook that can refuse an action and whether it has a [`.catch` handler](/docs/en/plugins/mods/events), as in `gating hook without .catch: tool.call` |

If an event you meant to handle is missing from the `hooks:` lines, Claude Code won't call that hook either.

Check each event name against the types for your build, because validation doesn't catch every typo. For example, `tool.calls` fails with `"tool.calls" is not an event`, but `tol.call` passes validation and the mod then doesn't load.

Follow these rules so that static analysis can find every hook and call:

* Write each mods API call in full: `$`, the namespace, then the method, as in `$.store.get('notes')`. Don't assign `$` or one of its namespaces to a variable, destructure it, or index it with a computed name. `const ui = $.ui` fails with `$.ui is used as a value`.
* Write the event name in each `on` call as a string literal, such as `'tool.call'`. A variable, or a loop over a list of names, fails with `the event name passed to on() is not a string literal`.
* Inside `register`, don't declare a second variable or parameter named `on`. Validation fails with `"on" is declared again (shadowed)`.
* Import only from files inside the plugin directory, by relative path. The one bare import allowed is `claude-code`, for types and a few helpers.
* Use `import` declarations at the top of the file, as in `import { name } from './file.js'`. A dynamic `import()` fails with `a dynamic import(); a hooks module imports its own files with an import declaration`.
* Write every file as an ES module, with `import` and not `require`

#### Pass `$` to your functions

You can pass `$`, the mods API, from a hook to these functions:

* A function declared at the top level of your hook's file
* The `read` and `update` functions that [`$.state`](/docs/en/plugins/mods/interface) uses
* A function you import from another of your files and declare there with the `function` keyword, as in `export function loadNotes($) { ... }`. Requires Claude Code v2.1.299 or later. An imported arrow function fails with `a name bound to a function expression, outside the hook's own file`.

Passing `$` to a method or to a function defined inside the hook fails validation.

### Add a namespace to the mods API

To add a namespace to the mods API, return it from an [`engine.create`](/docs/en/plugins/mods/reference) hook in your `register` function.

This hook adds `$.greeter.hello`:

```javascript theme={null}
on('engine.create', async ($, e, next) => {
  const api = await next(e)
  return { ...api, greeter: { hello: async ({ name }) => 'Hello, ' + name } }
})
```

### Test the mod

You can write automated tests for a mod and run them from your shell with `claude plugin test`, with no session, sign-in, or network. A test fires the events your hooks handle and checks what the hooks did.

This test fires two tool calls, runs `/tally`, and checks that the reply counts both. Save it as `first-mod/tests/first-mod.test.ts`:

```typescript first-mod/tests/first-mod.test.ts theme={null}
import { expect, test } from 'claude-code/testing'

test('/tally reports the tool calls the mod has seen', async ($, on) => {
  // Answer each tool call in Claude Code's place, so no tool runs
  on('tool.call', () => ({ result: 'ok' }))

  // Fire two tool calls, which the mod's tool.call hook counts
  await $.tool.call({ tool: 'Bash', command: 'ls' })
  await $.tool.call({ tool: 'Read', file_path: 'README.md' })

  // Run /tally and check the text its hook returns
  const answer = await $.command.run({ command: 'tally', args: '' })
  expect(answer.text).toBe('Claude has made 2 tool calls since this mod loaded')
})
```

In your shell, run the tests from the `first-mod` directory:

```bash theme={null}
claude plugin test
```

The output names each test and whether it passed, with timings that vary from run to run:

```text theme={null}
tests/first-mod.test.ts:
(pass) /tally reports the tool calls the mod has seen [22.87ms]

 1 pass
 0 fail
Ran 1 test across 1 file. [0.19s]
```

[Test a mod](/docs/en/plugins/mods/test) covers stubbing a model call or the store, and testing timers and drawings.

## Share your mod

A mod is a plugin, so you version it in the manifest and people install and update it with the `/plugin` commands. How you share it depends on who it's for:

* **A few people**: send them the plugin's directory or a `.zip` of it. See [Share a plugin without a marketplace](/docs/en/plugins/publish)
* **Your team**: list it in [your own marketplace](/docs/en/plugins/publish), such as a private repository with one directory for each plugin. To add that marketplace for everyone who works in a repository, [register it in the repository's settings](/docs/en/plugins/host-marketplace)
* **Your whole organization**: an administrator can [install your organization's mods](/docs/en/plugins/mods/admin) through managed settings
* **Anyone**: make your marketplace's repository public, or [submit the plugin to Anthropic's directory](/docs/en/plugins/publish), which accepts a mod only from [a Verified organization](https://claude.com/docs/directory/publish#prepare-for-review)

Before you share the mod, run `claude plugin validate` on its directory. Validation fails if the manifest's `name` is [reserved for Anthropic's own plugins](/docs/en/plugins/manifest-reference), such as one that starts with `claude-`.

## Next steps

* [Draw in the interface](/docs/en/plugins/mods/interface): open a pane, draw above the prompt, and add buttons and text fields
* [React to events](/docs/en/plugins/mods/events): hook tool calls, prompts, and turns
* [Use the mods API](/docs/en/plugins/mods/api): add commands and tools, call a model, and run work on a timer
* [Test a mod](/docs/en/plugins/mods/test): stub what Claude Code would answer, and test timers and drawings
* [Troubleshoot a mod](/docs/en/plugins/mods/troubleshoot): the reasons a mod does nothing, and the debug log
* [Read the source of built-in mods](/docs/en/plugins/mods/overview): complete plugins, each with its hooks module and tests


Source: https://code.claude.com/docs/en/plugins/mods/reference

# Mods reference

> Find the type declarations that list every mod event, method, and prop, and look up file layout, which app draws what, and limits.

The [type declarations on GitHub](https://github.com/anthropics/claude-code/blob/main/mods/types/claude-code.d.ts) document the events, mods API methods, and props a [mod](/docs/en/plugins/mods/overview) can use. Start with how to search the declarations, or go to a mod's files, render sites by app, or limits.

## Look up an event, method, or prop

To look up a name, open the [type declarations on GitHub](https://github.com/anthropics/claude-code/blob/main/mods/types/claude-code.d.ts) and search for the name in one of these forms:

* **An event**: its name in quotes, such as `'tool.call'`. The entry names the type that holds the event's fields, so search for that type next.
* **A hook's `next` argument**: `type Next<`
* **A mods API method**: its namespace, a colon, and a brace, such as `fs: {` for `$.fs.write`. The namespace's methods follow.
* **A render site's (section: Render sites) props**: the site's name and a colon, such as `AbovePrompt:`
* **An element's props**: the element's name and `Props`, such as `ButtonProps`

The comment above an entry says what the event, method, or prop does. If your browser's search misses a name on GitHub, search the [raw file](https://raw.githubusercontent.com/anthropics/claude-code/main/mods/types/claude-code.d.ts).

The GitHub copy can describe a newer or older Claude Code version than you run. For your version's declarations, search the [copy Claude Code writes](/docs/en/plugins/mods/create) into your mod's directory.

## Files

A mod is a plugin directory with these files:

| File | Required | Contents |
| :- | :- | :- |
| `.claude-plugin/plugin.json` | Yes | The plugin [manifest](/docs/en/plugins/manifest-reference). Mods add no required fields. |
| `hooks/hooks.json` | Yes | `modules`: an array with one path, relative to this file, to the hooks module, as in `"modules": ["./register.js"]`. Can also hold [settings hooks](/docs/en/hooks) under `hooks`. |
| The hooks module, such as [`hooks/register.js`](/docs/en/plugins/mods/create) | Yes | The mod's entry point. Exports `register(on, options)`. Named `.js`, `.mjs`, `.cjs`, `.jsx`, `.ts`, `.mts`, `.cts`, or `.tsx`. An ES module. |
| [`types/index.d.ts`](/docs/en/plugins/mods/interface), unless `types` in the manifest names another path | When the mod uses `$.state` or adds a namespace to the mods API | Declares `PluginState` values and any namespace the mod adds. To leave `types` out of the manifest, you need v2.1.299 or later. |
| Files whose names end in `.test.ts` or `.test.tsx` | No | Tests that [`claude plugin test`](/docs/en/plugins/mods/test) runs |

`register` receives `on` and `options`. `options` holds the values of the [`userConfig`](/docs/en/plugins/components) fields the manifest declares, with defaults filled in.

## Telemetry

`telemetry.log` fires when a telemetry record is about to be logged. In your mod, give a telemetry hook the filter `{ to: 'collector' }`, as in `on('telemetry.log', { to: 'collector' }, hook)`. Without the filter, the mod fails `claude plugin validate`.

> [!NOTE]
>
> To run your hook in sessions that load the [built-in guard](/docs/en/plugins/mods/admin), such as on a Team or Enterprise login, ask the organization's administrator to [install your mod as theirs](/docs/en/plugins/mods/admin). If you or another user installs it instead, the hook [doesn't run in those sessions](/docs/en/plugins/mods/admin) on Claude Code v2.1.328 or later.

## Send a changed system prompt section or tool description with `breakPromptCache`

To change a section or a tool description in a running conversation, call `$.ui.invalidate('prompt.section')` or `$.ui.invalidate('tool.describe')` so your hook runs again. Return `{ text, breakPromptCache: true }` or `{ description, breakPromptCache: true }` from it. Without the field, Claude keeps reading the text [saved with the conversation](/docs/en/cli-reference) for a section or a tool loaded upfront until a new conversation or a [compaction](/docs/en/prompt-caching).

The changed text reaches Claude on the next turn, and the [prompt cache](/docs/en/prompt-caching) starts over, so that turn is slower and more expensive. The field requires Claude Code v2.1.321 or later. From v2.1.299 until v2.1.321, a running conversation got the changed text on the next turn.

## Send a changed tool list

To change the main conversation's tool list, call `$.ui.invalidate('tool.offer')` and return `{ isOffered, breakPromptCache: true }` from your `tool.offer` hook. The [prompt cache](/docs/en/prompt-caching) then starts over. Requires Claude Code v2.1.331 or later.

## Subagent starts

The `agent.spawn` event fires before an [agent team](/docs/en/agent-teams) teammate starts and before most subagents start. To choose a starting agent's model, call `next({ ...e, model })`. A [fork](/docs/en/sub-agents) keeps its parent's model.

### Resumed subagent runs

Your `agent.spawn` hook also runs when a subagent that finished or stopped is about to run again, such as when Claude sends it a message with the [`SendMessage`](/docs/en/sub-agents) tool. On that event, `e.resume` is `{ agentId }`. If your hook counts subagents, skip the events where `e.resume` is set, so a resumed subagent isn't counted again.

Return `{ deny: reason }` to refuse a resumed run. The run doesn't start, and the subagent stays as it was. When a `SendMessage` call asked for the run, Claude reads `a plugin declined the resume:` followed by your reason as that call's result. If you pass a changed event to `next` for a resumed run, such as a different `model`, Claude Code ignores the change.

> [!NOTE]
>
> The event for a resumed run requires Claude Code v2.1.299 or later. Before v2.1.299, your `agent.spawn` hook didn't run when a subagent resumed. On those versions, to refuse the `SendMessage` calls that resume a subagent, match that tool in a [`tool.call`](/docs/en/plugins/mods/events) hook.

## Mods API calls

Most mods API methods are also events named for their namespace and method, such as `fs.read`, `model.complete`, or `ui.open`. For an event listed in the `OpEventOf` type in [the types for your build](/docs/en/plugins/mods/create), your hook can return `next(e)`, `{ deny: reason }`, or `{ value }`.

Some of these events also fire for Claude Code's own actions, where `next.origin.plugin` is `engine` and `next.origin.tier` is `core`. Built-in mods' own calls fire them too, so read `next.origin` before you refuse one.

### Fields on Claude Code's own `http.fetch` requests

In an `http.fetch` hook, a `next.origin` of `{ plugin: 'engine', tier: 'core' }` marks one of Claude Code's own requests, such as a model request, not a mod's `$.http.fetch` call. Where the [built-in guard](/docs/en/plugins/mods/admin) is loaded, your hook doesn't get these events unless your mod [counts as your organization's](/docs/en/plugins/mods/admin).

On these events, `e.init` and the `value` that `next(e)` resolves to can hold these fields, among others:

| Field | What it means |
| :- | :- |
| `e.init.compress` | Set when Claude Code compresses the body after your hook. `e.init.body` holds the uncompressed body. To send the body uncompressed, call `next({ ...e, init: { ...e.init, compress: undefined } })`. |
| `value.isStreaming` | Set to `true` because Claude Code reads the response body itself, so `value.text` is empty. Read `value.status` and `value.headers` instead. To answer with your own `text`, return a `value` without `isStreaming`. |

These events and fields require Claude Code v2.1.321 or later.

## Skip other mods' hooks with `next.to`

To call `next.to`, your mod has to run in the `prepend` or `append` tier. To see who can put it there, check the scope of [`prependPlugins`](/docs/en/settings-reference) or [`appendPlugins`](/docs/en/settings-reference). The `to` entry under `type Next<` lists the tiers each one can skip to.

## Namespaces you add

When another mod's hook calls a method on a namespace you added in `engine.create`, your method's `$` calls run in that hook's context until every hook on that event returns. For example, a relative path resolves against that hook's working directory, and `$.prompt.submit` rejects while the turn is waiting on that hook. Calls your method makes after that run in your mod's own context.

## File writes

`$.fs.write` isn't atomic: it replaces the file's content in place, so another process can read a partly written file. Keep data that several sessions change in `$.store`.

## Render sites

A render site is an extension point in Claude Code's interface. Each row is a value of `e.component` in a `ui.render` hook, with the apps that render it. For a site's `e.props`, search the type declarations. For the VS Code extension's version requirements and differences, see [Draw in the VS Code extension](/docs/en/plugins/mods/interface).

| Site | Rendered on |
| :- | :- |
| [`Pane`](/docs/en/plugins/mods/interface) | Terminal, Desktop, VS Code |
| [`AbovePrompt`](/docs/en/plugins/mods/interface) | Terminal, Desktop, VS Code |
| `AbovePromptList`, the stack of `AbovePrompt` rows | Terminal, Desktop, VS Code. Requires Claude Code v2.1.323 or later. |
| `BesidePrompt`, a cell to the right of the prompt | Terminal in [fullscreen rendering](/docs/en/fullscreen), Desktop. Requires Claude Code v2.1.331 or later. |
| `Underlay`, a layer visible only where the interface is blank | Terminal in fullscreen rendering. Requires Claude Code v2.1.331 or later. |
| `BesidePromptList` and `UnderlayList`, the order of the `BesidePrompt` cells and `Underlay` layers | The same apps as the site it orders. Requires Claude Code v2.1.331 or later. |
| [`Placed`](/docs/en/plugins/mods/interface) | Terminal |
| [`Backdrop`](/docs/en/plugins/mods/interface) | Desktop |
| `UserMessage` | Terminal, Desktop, VS Code |
| `AssistantMessage` | Terminal, Desktop, VS Code |
| `ToolUse`, `ToolResult`, `ToolGroup` | Terminal, Desktop, VS Code |
| `CommandOutput` | Terminal, Desktop, VS Code. VS Code requires v2.1.333 or later of the extension. |
| [`AskUserQuestion`](/docs/en/plugins/mods/interface) | Terminal, Desktop, VS Code |
| `ToolProgress` | Terminal |
| [`Spinner`](/docs/en/plugins/mods/interface) | Terminal, Desktop, VS Code |
| `TurnDuration` | Terminal |
| `InfoNotice` | Terminal |
| `SessionMode` | Terminal, Desktop |
| `PromptHint` | Terminal, Desktop |
| `AgentRow` | Terminal and VS Code's [Focus view](/docs/en/vs-code). Requires v2.1.326 or later of Claude Code or the extension. |

`e.viewport` holds `columns`, `rows`, and `isFullscreen`. In the terminal and the Desktop app, it's absent until the app has measured its window. There, its `rows` is the height of the whole window.

To fit a tree to its site, read these props in the hook:

* **Width of a `Pane` or the band**: draw to `e.props.bodyColumns`
* **Height of a `Pane` beside the transcript**: where `e.props.placement` is `'dock'`, `e.props.scroll.bodyRows` is the number of rows the pane has for your tree
* **Height of a `Pane` above the prompt**: where `e.props.placement` is `'inline'`, the pane grows with your tree up to a limit, and `bodyRows` is that limit. To ask for a different limit, see the [`rows` field of `$.ui.open`](/docs/en/plugins/mods/interface).

A tree taller than the pane scrolls as a whole.

## Elements

Elements are the building blocks of a tree a `ui.render` hook returns. For the main elements and the apps that draw them, see [Build a tree from elements](/docs/en/plugins/mods/interface). For an element's props, search the type declarations.

### Buttons with children in the Desktop app and VS Code

For a `Button` with a `children` prop, the Desktop app and the VS Code extension draw different text:

* **Desktop app**: the children
* **VS Code extension**: the button's `label` prop, in place of the children

In both apps, a screen reader announces the button by its `label` prop, so set `label` to text that works as the button's name. If you don't set it, `label` defaults to the text inside the children. A `Button` with children other than a single string requires Claude Code v2.1.295 or later.

### Props the VS Code extension ignores

The VS Code extension ignores some element props and draws the element as if you had left them out:

* **`Box`**: `position` with its `top`, `left`, `right`, and `bottom`, `alignSelf`, `borderDimColor`, and `hover`
* **`Text`**: `size`, `mono`, `tabular`, and `hover`
* **`Button`**: `hotkey`, `plain`, `autoFocus`, `action`, and `hover`, so the user presses a button there with a click, or with Enter once it has focus. The extension also ignores `variant` and `role`.
* **`Code`**: `language`, `path`, `startLine`, `format`, and `wrap`, so code draws without colors or line numbers, and a `format: 'diff'` block shows the diff's raw text
* **`Input` and `Select`**: `autoFocus`, and `rows` on an `Input`
* **`Svg`**: `isInteractive`

The terminal also ignores `size`, `mono`, and `tabular` on a `Text`.

### `Box` border styles

To draw a border around a `Box`, set its `borderStyle` to one of these names, as in `borderStyle: 'round'`. Each row says what the terminal draws for that name and shows the top edge of the border.

| `borderStyle` | What the terminal draws | Top edge |
| :- | :- | :- |
| `'single'` | Thin lines with square corners | `┌──┐` |
| `'double'` | Double lines | `╔══╗` |
| `'round'` | Thin lines with rounded corners | `╭──╮` |
| `'bold'` | Thick lines | `┏━━┓` |
| `'singleDouble'` | Thin lines on the top and bottom, double lines on the sides | `╓──╖` |
| `'doubleSingle'` | Double lines on the top and bottom, thin lines on the sides | `╒══╕` |
| `'classic'` | The ASCII characters `+`, `-`, and `\|` | `+--+` |
| `'arrow'` | Arrows that point into the `Box` | `↘↓↓↙` |
| `'dashed'` | Dashed lines with blank corners | `╌╌` |
| `'quote'` | A bar, `▎`, down the left side and blank cells on the other three sides | Blank |

A `Box` whose `borderStyle` names anything else, such as `'rounded'`, draws with no border.

## Limits

Hooks and mods API calls run under time and size limits. Claude Code skips a hook that exceeds a time limit. A tree over the nesting, element, `Raster` cell, or `Image` byte limit [isn't drawn](/docs/en/plugins/mods/troubleshoot).

| Limit | Value |
| :- | :- |
| A hook's own execution time for one event, not counting time inside `next` or a mods API call other than `$.clock.sleep` | 40 seconds on v2.1.339 or later, 10 seconds on earlier versions. 50 milliseconds for a `prompt.edit` hook. |
| Combined execution time of all `ui.key` hooks for one key press, mods API calls included | 50 milliseconds. The `ui.key` event requires Claude Code v2.1.333 or later. |
| A `.catch` handler's execution time | 15 seconds on v2.1.339 or later, 1 second on earlier versions |
| Time a `ui.render` or `plugin.register` hook waits on mods API calls for one event | 30 seconds for `ui.render`. 10 seconds for `plugin.register`, not counting `$.ui.ask`. The `ui.render` limit and the `$.ui.ask` exemption require Claude Code v2.1.326 or later. |
| All `session.end` hooks together | As long as the [SessionEnd hook budget](/docs/en/hooks), 1.5 seconds unless you change it, counted from when your settings `SessionEnd` hooks finish |
| `$.process.run` timeout | 30 seconds by default, 10 minutes at most |
| `$.process.run` `stdout` and `stderr` | 4 MiB each. `isStdoutTruncated` or `isStderrTruncated` is `true` when one was cut. |
| `$.model.complete` `maxTokens` | 1024 by default, up to 64,000 or the model's output limit |
| `$.fs.read` and `$.fs.write` | 4 MiB for one file. On v2.1.326 or later, read a larger file in parts with `$.fs.read(path, { offset, length })`, both in bytes. |
| A `$.http.fetch` request body | 4 MiB, counted in characters. A call with a larger body rejects. |
| A `$.http.fetch` response body | 4 MiB. `text` holds the first 4 MiB and the rest isn't read. When the `Content-Length` header declares more, the call rejects instead, with a reason that ends `is over the 4194304-byte limit`. The call ignores that header on a 204, 205, or 304 response, and when its last request after any redirects uses `HEAD`. The `HEAD` case requires Claude Code v2.1.296 or later, and the others v2.1.299 or later. |
| One `$.http.fetch` call, redirects and body included | 30 seconds |
| Redirects one `$.http.fetch` call follows | 5 |
| A hook's `drop` reason or `config.set` `deny` reason | 4,096 characters. The end of a longer reason is cut, and the drop or deny still applies. The cut requires Claude Code v2.1.292 or later, and on earlier versions the hook [fails](/docs/en/plugins/mods/events) instead. |
| All mods' elements [above the question dialog](/docs/en/plugins/mods/interface) | 12 rows in the terminal and 48 in the Desktop app or the VS Code extension, counted at a 40-column width. Over the limit, the dialog appears without your elements. |
| Timeout for a call to a method another mod added in its `engine.create` (section: Namespaces you add) hook, except async generator methods | At least 10 seconds. A call that times out rejects with a reason that ends `did not answer within <n>ms`, where `<n>` is the limit. |
| Text in one tree | The first 100,000 characters are drawn |
| A `Code`'s `language` or `path`, a `Select` option's `value`, or a `Client`'s `module` | 10,000 characters. If one is longer, the `ui.render` hook that returned it [fails](/docs/en/plugins/mods/events). |
| A `Link`'s `href` | 2,048 characters. If it's longer, the `ui.render` hook that returned it [fails](/docs/en/plugins/mods/events). |
| Nesting depth of one tree | 32 levels below the root element |
| Depth and size of a tree counted with its prop values | Claude Code refuses anything `nested more than 100 lists and objects deep` or with `more than 1000000 values once written out`. Requires Claude Code v2.1.326 or later. |
| Elements and text children in one tree | 20,000 |
| `Raster` cells in one tree, each `Raster`'s `columns` times its `rows` | 262,144 |
| One `Raster` | 512 columns and 256 rows |
| One `Image` | 255 columns and 255 rows |
| One `Svg`'s `source` | 131,072 characters |
| The rows above the prompt, stacked | Elements, `Raster` cells, and `Image` bytes add up across the rows, against the limits for one tree |
| PNG or RGBA bytes of all the `Image`s in one tree | 2 MiB |
| `$.store` | 4 MiB of JSON in total |
| `$.session.messages()` | The newest 4,096 entries |
| Text passed to `$.session.redact` | 100,000 characters. A call with longer text rejects. |
| `$.ui.invalidate('ui.render')` redraws | Throttled to 10 a second, or 30 in the terminal for the visible pane, the expanded band, and the hint line under the prompt. Calls that come sooner are coalesced. |
| [`ui.pointer`](/docs/en/plugins/mods/interface) clicks | Two a second. The app drops the rest. |
| A [`Shader`](/docs/en/plugins/mods/interface)'s `values` | Eight numbers |
| Nested tags in a [backdrop](/docs/en/plugins/mods/interface) `Svg`'s `source` in the Desktop app | 128 levels, counting the root `<svg>`. Quote every attribute value, or tags that aren't nested can count as levels. Past the limit, the `Svg` isn't drawn. |
| Elements in a backdrop `Svg`'s `source` in the Desktop app | 512 filter elements whose names start with `fe`, such as `<feOffset>` or `<feMergeNode>`, and 256 `<pattern>`, `<mask>`, `<clipPath>`, and `<marker>` elements combined. Past either limit, the `Svg` isn't drawn. |
| Deepest level of nested tags times a link count in a backdrop `Svg`'s `source` in the Desktop app | 4,096, counting the root `<svg>` as a level. The link count is the total of `<use>`, `<pattern>`, `<mask>`, `<clipPath>`, and `<marker>` elements, capped at the number of `id` attributes. Past the limit, the `Svg` isn't drawn. |
| `$.ui.toast` | Shown for 4 seconds unless you pass `{ timeoutMs }`. In the [classic renderer](/docs/en/fullscreen), a mod's newer toast can [take the place of its older one](/docs/en/plugins/mods/troubleshoot) that's showing or waiting to show. |
| A pane opened without the user asking | Placed from 144 terminal columns, 110 after they've opened it once |
| Rows from `$.ui.place` that one mod has in a conversation at one time | 500. At the limit, a call with a new `id` resolves to `{ isPlaced: false, reason: 'a plugin holds at most 500 placed rows' }`. |
| Nesting depth of a mods API call's arguments | 28,000 levels. Past that, the call rejects with a message ending `nesting deeper than 28000 levels is not supported`. Requires Claude Code v2.1.299 or later. |
| Nesting depth of a changed event passed to `next`, outside `ui.render` and async generator hooks such as one on `turn.step` | 28,000 levels. Past that, `next` rejects with a message ending `nesting deeper than 28000 levels is not supported`. Requires Claude Code v2.1.299 or later. |
| Nesting depth of a hook's return value, outside `ui.render`, `ui.resolve`, and async generator hooks | 28,000 levels. Past that, the hook's result is refused, and [the notice that reports it](/docs/en/plugins/mods/troubleshoot) includes `nesting deeper than 28000 levels is not supported`. Requires Claude Code v2.1.299 or later. |
| Scopes, such as functions, blocks, and loops, nested inside one another in one file of a hooks module | 2,000 |
| Command, tool, subagent type, and pane names, the `id` of a placed row, and the `scene` of a backdrop | Letters, digits, `_`, and `-`, up to 64 characters |
| One `claude plugin test` test | 5 seconds unless the test sets `timeoutMs` |

## Related resources

* [React to events](/docs/en/plugins/mods/events) and [Draw in the interface](/docs/en/plugins/mods/interface): examples of the common events and elements
* [Manage mods for your organization](/docs/en/plugins/mods/admin): the managed settings that control mods
* [Plugin and skill settings](/docs/en/settings-reference): scope and type for keys such as `prependPlugins` and `pluginConfigs`
* [Environment variables](/docs/en/env-vars): variables such as `CLAUDE_CODE_PLUGIN_DIRS` and `CLAUDE_CODE_PLUGIN_DIR_WATCH`
* [Plugin CLI reference](/docs/en/plugins/cli-reference): commands such as `claude plugin validate` and `claude plugin test`


Source: https://code.claude.com/docs/en/plugins/mods/interface

# Draw in the interface with a mod

> Draw panes, a band above the prompt, buttons, and text fields from a Claude Code mod, handle presses and input, and keep state between redraws and sessions.

A mod can draw its own interface in Claude Code and change parts of the interface Claude Code already draws. Each place a mod can draw is called a [render site](/docs/en/plugins/mods/reference), such as a pane, the band above the prompt, or the spinner. Claude Code fires the `ui.render` (section: Pick where to draw) event each time it's about to draw a render site, and your hook for that event returns what to draw there.

This map shows where a mod can draw in a terminal session:

In a narrower terminal, the pane sits above the prompt instead of beside the transcript.

Build your [first mod](/docs/en/plugins/mods/create) before you start here. Begin with the worked example, which builds a pane with two tabs and a counter, then read the section for each piece you want to change.

> [!NOTE]
>
> To look up one prop or limit, see the [reference](/docs/en/plugins/mods/reference).

## Build a pane with tabs

In this section you build a mod that adds a `/hello-tabs` command, and the command opens a pane. A pane is a sidebar beside the transcript in a wide fullscreen terminal, or a framed region above the prompt otherwise. This pane shows two tabs, and the second tab has a button that adds one to a counter. The count is still there after you restart Claude Code.

The finished mod looks like this. The recording opens the pane, switches to the second tab, presses the button a few times, and returns to the first tab:

The tabs are two buttons in a row. The mod keeps track of which one is active and draws that tab's content under the row.

**1. Create the plugin**

A mod is a plugin with a manifest, a `hooks.json` that points to your code, and the code file. [Create a mod](/docs/en/plugins/mods/create) explains each one. Create a directory named `hello-tabs` with `.claude-plugin` and `hooks` directories inside it, then save the first two files.

Save the manifest as `hello-tabs/.claude-plugin/plugin.json`:

```json hello-tabs/.claude-plugin/plugin.json theme={null}
{
  "name": "hello-tabs",
  "version": "0.1.0",
  "description": "Opens a pane with two tabs and a counter",
  "author": { "name": "Your Name" }
}
```

Name your entry point in `hello-tabs/hooks/hooks.json`:

```json hello-tabs/hooks/hooks.json theme={null}
{
  "modules": ["./register.js"]
}
```

**2. Write the code**

This list says what each hook does, in the order they appear in the code:

* Adds the `/hello-tabs` command, and loads the count an earlier session saved
* Opens the pane when you run that command
* Draws the pane's content: the row of tabs and the open tab's body

Two module-level variables, `tab` and `count`, hold the pane's state.

Save this as `hello-tabs/hooks/register.js`:

```javascript hello-tabs/hooks/register.js theme={null}
// The pane's id, used to open the pane and to recognize it when drawing
const PANE = 'hello-tabs'

// What the pane shows: which tab is open, and the counter's value
let tab = 'one'
let count = 0

export function register(on) {
  // Runs before your first prompt, and again after a reload
  on('session.start', async ($, e, next) => {
    await $.command.register({ name: 'hello-tabs', description: 'Open the hello-tabs pane' })
    // Load the count an earlier session saved, if there is one
    const saved = await $.store.get('count')
    if (typeof saved === 'number') count = saved
    return next(e)
  })

  // Runs when you type /hello-tabs
  on('command.run', { command: 'hello-tabs' }, async ($) => {
    // Open the pane, give it the keyboard, and let Esc close it
    await $.ui.open({ id: PANE, title: 'Hello tabs', focus: true, closeOnEscape: true })
    // Print nothing in the transcript
    return {}
  })

  // Runs each time Claude Code draws a pane
  on('ui.render', { component: 'Pane' }, async ($, e, next) => {
    // Leave other mods' panes alone
    if (e.requestId !== PANE) return next(e)
    // Get the elements this app can draw
    const { Box, Text, Button } = $.ui.resolve(e)
    // Ask Claude Code to run this hook again
    const redraw = () => $.ui.invalidate('ui.render')

    // One tab: a button that switches to its tab when pressed
    const tabButton = (name, label, hotkey) =>
      Button({
        key: 'tab-' + name,
        label,
        hotkey,
        plain: true,
        // Dim the tab that isn't open
        dimColor: tab !== name,
        onPress: () => {
          tab = name
          redraw()
        },
      })

    // What goes under the tabs, depending on which one is open
    const body =
      tab === 'one'
        ? [Text({ children: ['This is the first tab.'] })]
        : [
            Box({
              flexDirection: 'row',
              columnGap: 2,
              children: [
                Button({
                  key: 'more',
                  label: 'Add one',
                  hotkey: 'a',
                  onPress: async () => {
                    count += 1
                    redraw()
                    // Save the count so it's there after a restart
                    await $.store.set('count', count)
                  },
                }),
                Text({ children: ['Count: ' + count] }),
              ],
            }),
          ]

    // The whole pane: the row of tabs, a blank line, then the body
    return Box({
      flexDirection: 'column',
      children: [
        Box({
          flexDirection: 'row',
          columnGap: 3,
          children: [tabButton('one', 'One', '1'), tabButton('two', 'Two', '2')],
        }),
        Text({ children: [' '] }),
        ...body,
      ],
    })
  })
}
```

Each hook also does something the code doesn't make plain:

* **[`session.start`](/docs/en/plugins/mods/reference)** also reads the saved count from `$.store` (section: Keep state), a key-value store that persists between sessions on your machine.
* **[`command.run`](/docs/en/plugins/mods/api)** only tells Claude Code the pane exists. Opening a pane draws nothing by itself: Claude Code then fires `ui.render` to ask what goes in it.
* **`ui.render`** returns the element tree, a `Box` that holds other boxes, text, and buttons, and builds it again from `tab` and `count` each time it runs.

Pressing a button runs its `onPress` callback, which changes a variable and calls `redraw`. Claude Code then runs the `ui.render` hook again, and the hook builds a new tree from the new values. Every interactive drawing uses that render cycle: a callback changes state, and the hook renders again from the new state.

**3. Open the pane**

In your shell, start Claude Code with `claude --plugin-dir ./hello-tabs`. At the Claude Code prompt, run `/hello-tabs`. A pane opens with `1: One` and `2: Two` across the top. Press `2`, then press `a`, the hotkey for **Add one**, a few times. The count rises.

**4. Check that the count was saved**

Press Esc to close the pane, then exit the session. In your shell, start Claude Code again with the same `claude --plugin-dir ./hello-tabs` command, and at the Claude Code prompt run `/hello-tabs`. The count is where you left it.

To clear the count, have the mod call `$.store.delete('count')`. Keep state covers how long each kind of value lasts.

## Pick where to draw

To choose the render site a `ui.render` hook draws in, pass a filter, called a [matcher](/docs/en/plugins/mods/events), as the second argument to `on`. `{ component: 'Pane' }` runs the hook only for panes. In the hook, `e.component` names the site, `e.surface` says which app is drawing, and `e.props` holds the site's own data. For a pane, `e.requestId` is the `id` you opened it with.

The pane, the band above the prompt, and the space beside the prompt are empty until a mod fills them.

Select a tab to see what each site is and how to draw in it:

> [tab] Pane
>
> A pane is a sidebar beside the transcript in a wide fullscreen terminal, or a framed region above the prompt otherwise. With several panes open, each gets a tab that shows its title.
>
> A pane appears when your mod calls `$.ui.open` with an `id` you choose, as in `$.ui.open({ id: 'hello-tabs' })`. Open a pane at the right time covers the other fields and when a pane waits for a wider terminal.
>
> To draw in your pane, filter on `{ component: 'Pane' }` and check that `e.requestId` is your `id`.

> [tab] Band above the prompt
>
> The band is a strip directly above the prompt input. Each mod that draws there gets its own row, and the rows stack from the top in the [order mods run in](/docs/en/plugins/mods/events).
>
> To draw your mod's row, filter on `{ component: 'AbovePrompt' }` and return a tree (section: Build a tree from elements). To draw nothing, return `next(e)`.
>
> Before v2.1.323, all mods shared one drawing in the band, and your tree replaced what the mods after yours drew. To support those releases too, put the result of `await next(e)` among the children of a [`Box` that stays valid](/docs/en/plugins/mods/troubleshoot). On v2.1.323 or later, that child doesn't draw other mods' rows.

> [tab] Beside the prompt
>
> Draw in [`BesidePrompt`](/docs/en/plugins/mods/reference) to keep a short status in view beside the prompt, at the bottom right of the terminal. Keep the status within `e.props.maxColumns` columns.
>
> You need Claude Code v2.1.331 or later. In the terminal, you also need [fullscreen rendering](/docs/en/fullscreen), so run `/tui fullscreen` at the Claude Code prompt.
>
> This example shows `busy` or `idle` with a count of tool calls:
>
> ```javascript theme={null}
> let calls = 0
>
> on('tool.call', async ($, e, next) => {
>   calls += 1
>   // Redraw with the new count
>   $.ui.invalidate('ui.render')
>   return next(e)
> })
>
> on('ui.render', { component: 'BesidePrompt' }, async ($, e, next) => {
>   const { Text } = $.ui.resolve(e)
>   const status = (e.props.isWorking ? 'busy ' : 'idle ') + calls
>   // Pass the event on when the status is too wide
>   if (status.length > e.props.maxColumns) return next(e)
>   return Text({ children: [status] })
> })
> ```

A mod can also place a row of its own in the transcript (section: Place a row in the transcript).

### Change what Claude Code already draws

To change a part Claude Code draws, filter your `ui.render` hook on a render site from this table:

| Site | What it is |
| :- | :- |
| `UserMessage`, `AssistantMessage` | A message in the transcript |
| `ToolUse`, `ToolResult`, `ToolGroup` | A tool call's row, its result, and a collapsed group of calls |
| `CommandOutput` | The row a command printed |
| `AskUserQuestion` | The dialog Claude opens to ask you a question. A `ui.render` hook can't replace it. |
| `Spinner`, `ToolProgress`, `TurnDuration` | Status lines for a turn: the line that animates while Claude works, a running tool's live progress line, and the line that closes a turn |
| `InfoNotice`, `SessionMode`, `PromptHint` | Status lines under the logo, the mode labels in the footer, and the hint line under the prompt |
| `AgentRow` | A subagent's or teammate's row in the agent panel |

`Pane`, `AbovePrompt`, `AskUserQuestion`, `Spinner`, `UserMessage`, `AssistantMessage`, and the tool call sites work in the terminal, the Desktop app, and the VS Code extension. The [render sites table](/docs/en/plugins/mods/reference) lists where each of the others is raised. To change the bubbles and font of messages in the Desktop app without a `ui.render` hook, style the messages with a theme (section: Style messages in the Desktop app).

Select a tab to see a hook change a spinner detail, replace the spinner, or leave it alone. The examples read a `calls` variable that another hook counts, as in the [tutorial mod](/docs/en/plugins/mods/create).

> [tab] Change a detail
>
> To keep Claude Code's drawing and change one part of it, pass `next` a copy of the event with changed `props`. This hook changes the text after the spinner's word:
>
> ```javascript theme={null}
> on('ui.render', { component: 'Spinner' }, async ($, e, next) => {
>   // Keep Claude Code's spinner, and change the text after its word
>   return next({ ...e, props: { ...e.props, suffix: ' · tool calls: ' + calls + '…' } })
> })
> ```
>
> The spinner keeps its animation and its word, and your text follows the word:
>
> ```text theme={null}
> Thinking · tool calls: 2…
> ```

> [tab] Replace the drawing
>
> To draw something of your own in the site's place, return a tree and don't call `next`. This hook draws one line of text where the spinner would be:
>
> ```javascript theme={null}
> on('ui.render', { component: 'Spinner' }, async ($, e) => {
>   const { Text } = $.ui.resolve(e)
>   // No call to next, so this line is drawn in the spinner's place
>   return Text({ children: ['Claude has made ' + calls + ' tool calls'] })
> })
> ```
>
> While Claude works, your line shows and Claude Code's spinner doesn't:
>
> ```text theme={null}
> Claude has made 2 tool calls
> ```

> [tab] Leave it alone
>
> To leave the site as Claude Code draws it, return `next(e)`. A hook often does that for some events and not others. This hook leaves the spinner alone until there's a call to count:
>
> ```javascript theme={null}
> on('ui.render', { component: 'Spinner' }, async ($, e, next) => {
>   // Nothing to show yet, so pass the event on unchanged
>   if (calls === 0) return next(e)
>   return next({ ...e, props: { ...e.props, suffix: ' · tool calls: ' + calls + '…' } })
> })
> ```
>
> Before the first tool call, the spinner looks the way it does without the mod:
>
> ```text theme={null}
> Thinking…
> ```

At these sites, `next(e)` returns a reference to Claude Code's drawing, `{ type: 'engine', ref }`, unless a mod that runs after yours returned a tree of its own. To change what's in that drawing, pass `next` a copy of the event with different props, as the **Change a detail** tab does. You can return the reference as it is, or place it in a `Box` beside elements of your own:

```javascript theme={null}
on('ui.render', { component: 'Spinner' }, async ($, e, next) => {
  const { Box, Text } = $.ui.resolve(e)
  const theirs = await next(e)
  return Box({ flexDirection: 'column', children: [theirs, Text({ children: ['under the spinner'] })] })
})
```

While Claude works, the spinner animates as before, and `under the spinner` appears below it.

To add to the question dialog, `AskUserQuestion`, return a tree that holds the reference exactly once, with your elements above it. Otherwise, Claude Code draws its own dialog.

### Open a pane at the right time

A pane appears only when your mod opens it. How and when you open it decides whether it takes keyboard focus, how much room it asks for, and whether it shows at all in a narrow terminal.

To open a pane, call `$.ui.open` with an `id` you choose. The `id` is the pane's name: your `ui.render` hook checks for it, and you pass it again to close the pane. If another mod has a pane open with that `id`, the call rejects.

```javascript theme={null}
await $.ui.open({ id: 'hello-tabs', title: 'Hello tabs', focus: true })
```

To close the pane, call `$.ui.close` with the `id` you opened it with:

```javascript theme={null}
await $.ui.close({ id: 'hello-tabs' })
```

Besides `id`, `$.ui.open` takes these optional fields:

| Field | What it does |
| :- | :- |
| `title` | The pane's tab label when more than one pane is open |
| `focus` | Requests keyboard focus |
| `closeOnEscape` | Makes Esc close the pane |
| `holdToasts` | In the terminal, holds toasts while this pane is the one showing. See Hold toasts behind a dialog. |
| `rows` | The height to ask for when the pane sits above the prompt. The default is a third of the space. |
| `columns` | The width to ask for when the pane sits beside the transcript, at most 45% of the terminal's width. Once the user has resized a pane beside the transcript, in this session or an earlier one, panes open there at the width they set instead. The same 45% limit applies to that width. |

The VS Code extension (section: Draw in the VS Code extension) ignores `rows` and `columns` and sizes the pane itself.

`focus`, `closeOnEscape`, and `holdToasts` are optional and accept only `true`. To leave one off, omit it. Passing `false` throws an error such as `ui.open: focus is true or left out`. To set one of them conditionally, add the field only when the condition holds. This call asks for keyboard focus only when `items` isn't empty:

```javascript theme={null}
const pane = { id: 'hello-tabs', title: 'Hello tabs' }
await $.ui.open(items.length > 0 ? { ...pane, focus: true } : pane)
```

To let a command open the pane while Claude is working, add `immediate: true` when you [register the command](/docs/en/plugins/mods/api). Without it, a command typed during a turn waits for the turn to end.

#### Hold toasts behind a dialog

Pass `holdToasts: true` to `$.ui.open` when the pane is a dialog the user answers and leaves, so toasts don't appear while they decide. In the terminal, the hold lasts while that pane is the one showing, and a toast raised in that time waits until the hold ends.

Claude Code holds other mods' toasts and its own short-lived notifications as well as the ones your mod raises with [`$.ui.toast`](/docs/en/plugins/mods/api). Leave the field off a pane that stays open, so the user keeps seeing them.

#### When a pane waits for a wider terminal

A pane your mod opens without being asked doesn't appear in a narrow terminal, so it can't take over a small screen. Whether it appears depends on what opened it:

* **Opened by something the user did**, such as a command they ran or a button they pressed, the pane appears at any width
* **Opened by your mod acting by itself**, such as from a timer or a [`turn.start`](/docs/en/plugins/mods/events) hook, the pane appears only in a terminal at least 144 columns wide. After the user has opened that pane once themselves, 110 columns is enough.

When the pane appears, `$.ui.open` resolves to `{ isPlaced: true }`. When the pane is waiting, `isPlaced` is `false` and `reason` is a string that says why. A waiting pane appears when the user opens it or widens the terminal. To say something is available without opening a pane, call `$.ui.toast('Your message')`, which shows a toast notification.

### Draw in the VS Code extension

In the VS Code extension, what a mod draws appears in the chat panel with extension version 2.1.299 or later. A session that [doesn't fetch feature flags](/docs/en/env-vars), such as one on Amazon Bedrock, needs 2.1.304 or later. In a `ui.render` hook for the panel, `e.surface` is `vscode`. To check what the panel draws, see the [render sites](/docs/en/plugins/mods/reference) and elements (section: Build a tree from elements) tables and the [props it ignores](/docs/en/plugins/mods/reference).

To make a mod work in the panel as well as the terminal, account for these differences:

* **Panes**: in a panel 800 pixels or wider, panes dock beside the conversation, `e.props.placement` is `'dock'`, and `e.viewport.isFullscreen` is `true`. In a narrower panel, panes draw above the prompt box, `placement` is `'inline'`, and a pane shows 12 rows before it scrolls.
* **Toasts and status lines**: these sit in one stack directly above the prompt box, together with the panes when the panel is narrow, with one status line per mod. The stack is hidden while a permission request or a dialog shows.
* **Labels**: the panel frames what a mod draws or rewrites and labels it with the plugin's name, as in **From the token-chart plugin** or **Edited by the token-chart plugin**.
* **Keyboard**: buttons have no hotkeys, so the user clicks a button or presses Enter on it once it has focus.
* **Keyboard focus**: the panel grants a pane's `focus: true` request only when the panel has focus, Claude is idle with no question waiting, and the prompt box is empty.
* **The question dialog**: at `AskUserQuestion`, the panel keeps its own question card and draws your elements above it. Props you pass to `next` don't change the card.
* **Prompt suggestions**: `$.prompt.suggest` resolves with `isShown: false` and shows nothing, because the panel keeps the prompt box's dim suggestion text for Claude's own suggestions.
* **Text limits**: the panel cuts a status line at 200 characters or two rows, and a toast at 500 characters.

### Place a row in the transcript

A row is a line your mod adds to the transcript in the terminal, after the latest message. It stays at that spot as the conversation goes on, and Claude doesn't see it. `$.ui.place` requires Claude Code v2.1.314 or later.

**1. Place the row**

Call `$.ui.place` with an `id`. The `id` is a name you make up for the row, such as `build-status`. It can be 1 to 64 letters, digits, `_`, or `-`, and each row your mod has in the transcript needs its own.

**2. Draw the row**

Draw the row at the [`Placed`](/docs/en/plugins/mods/reference) render site.

This example adds a `/build-status` command. When the user runs the command, the mod adds a row that shows `Build: passing`. The text is fixed to keep the example short, so a real mod would draw its own result:

```javascript theme={null}
export function register(on) {
  on('session.start', async ($, e, next) => {
    await $.command.register({ name: 'build-status', description: 'Show the build status' })
    return next(e)
  })

  on('command.run', { command: 'build-status' }, async ($) => {
    const placed = await $.ui.place({ id: 'build-status' })
    // Where nothing draws the row, reply with text instead
    return placed.isPlaced ? {} : { text: 'Build: passing' }
  })

  on('ui.render', { component: 'Placed' }, async ($, e, next) => {
    // This hook runs for every mod's rows, and another mod can use the same id
    if (e.props.plugin !== $.plugin.name || e.props.id !== 'build-status') return next(e)
    const { Text } = $.ui.resolve(e)
    return Text({ children: ['Build: passing'] })
  })
}
```

To try the example, put this code in a [mod](/docs/en/plugins/mods/create). In a terminal session, run `/build-status` at the Claude Code prompt. `Build: passing` appears as a row at the end of the transcript.

The call doesn't always show a row, and a row can go away later, so handle these cases in your mod:

* **The result**: `{ isPlaced: true, requestId }` when the terminal draws the row. Otherwise `isPlaced` is `false` and `reason` says why, as in `no attached surface draws placed rows yet`. One reason is the [limit on rows](/docs/en/plugins/mods/reference) a mod can have at one time.
* **A second call with the same `id`**: while the first row is still in the transcript, the call adds no row and resolves with that row's `requestId`. To change what the row shows, redraw the row.
* **When the row goes away**: when the conversation ends, when the user rewinds past the row, or, outside [fullscreen rendering](/docs/en/fullscreen), when the conversation is compacted. `--resume` doesn't bring the row back. To show the row again, call `$.ui.place` again.

### Put a backdrop behind the conversation

> [!NOTE]
>
> `$.theme.set` and `$.theme.clear` replace `$.ui.backdrop`, which Claude Code v2.1.319 removed. Change `$.ui.backdrop({ id: 'your-backdrop' })` to a `$.theme.set` call like the one in this section's example, and `$.ui.backdrop(undefined)` to `$.theme.clear()`, which removes any mod's backdrop.

To put a backdrop behind the conversation in the Desktop app's Code tab, call [`$.theme.set`](/docs/en/plugins/mods/reference) with a `backdrop`, then draw the backdrop at the [`Backdrop`](/docs/en/plugins/mods/reference) render site. To take the backdrop off, call `$.theme.clear()`. The terminal doesn't draw backdrops. `$.theme.set` and `$.theme.clear` require Claude Code v2.1.319 or later.

This example requires Claude Code v2.1.323 or later, so [check your version](/docs/en/plugins/mods/overview) first. The mod sets a backdrop when the session starts, draws the backdrop, and adds a `/plain` command that takes the backdrop off:

```javascript theme={null}
export function register(on) {
  // Neither a reload of this mod nor --resume keeps the backdrop, so set it here
  on('session.start', async ($, e, next) => {
    await $.theme.set({ backdrop: { scene: 'night-sky' }, overrideColorScheme: 'dark' })
    await $.command.register({ name: 'plain', description: 'Take the backdrop off' })
    return next(e)
  })

  on('ui.render', { component: 'Backdrop' }, async ($, e, next) => {
    // This hook runs for every mod's backdrop, and another mod can use the same scene
    if (e.props.plugin !== $.plugin.name || e.props.scene !== 'night-sky') return next(e)
    const { Box, Text } = $.ui.resolve(e)
    return Box({ backgroundColor: 'blue', children: [Text({ children: ['Night sky'] })] })
  })

  on('command.run', { command: 'plain' }, async ($) => {
    const cleared = await $.theme.clear()
    return { text: cleared.reason }
  })
}
```

> [!NOTE]
>
> Before v2.1.323, write `id` in place of `scene` in the `$.theme.set` call and in `e.props`, and move `overrideColorScheme` into `backdrop` as `colorScheme`.

To try the example, put this code in a [mod](/docs/en/plugins/mods/create) saved [under `~/.claude/skills/`](/docs/en/plugins/create) and start a new local session in the Desktop app's Code tab. To take the backdrop off, run `/plain` at the Claude Code prompt. The transcript shows `the theme is cleared` after the mod's name, as in `night-sky: the theme is cleared` for a mod named `night-sky`.

Check what `backdrop` takes, what the call's result tells you, and what other mods can change:

* **The `backdrop` fields**: `scene` is a [name](/docs/en/plugins/mods/reference) you choose for a backdrop your hook draws. For the other fields and `overrideColorScheme`, see [the types for your build](/docs/en/plugins/mods/create).
* **Whether the backdrop is drawn**: `$.theme.set` resolves with `isDrawn: true` when an app connected to the session says it draws backdrops. Otherwise `isDrawn` is `false` and `reason` says why.
* **One theme for each session**: a mod that calls `$.theme.set` replaces the session's backdrop, colors (section: Change the colors of the Desktop app), message style (section: Style messages in the Desktop app), and sound (section: Add sound to a theme), and a mod that calls `$.theme.clear()` removes them, whichever mod set them. Call `$.theme.clear()` only when the user asks for it.

If a backdrop you draw with an [`Svg`](/docs/en/plugins/mods/reference) element is blank in the Desktop app, check its markup against the [backdrop `Svg` limits](/docs/en/plugins/mods/reference).

### Animate a backdrop with a shader

To make a backdrop (section: Put a backdrop behind the conversation) that moves and follows the user's pointer in the Desktop app's Code tab, wrap an `Svg` in a [`Shader`](/docs/en/plugins/mods/reference) element. The element names a shader file, which is code that computes each pixel's color on the GPU. The app draws the result over the `Svg`. `Shader` requires Claude Code v2.1.326 or later in the Code tab, so [check the version there](/docs/en/desktop) first.

These steps create a mod named `glow`. It draws a light under the pointer, and a click on the backdrop changes the color of the light.

**1. Save the manifest and hooks.json**

From [Write a mod yourself](/docs/en/plugins/mods/create), save `.claude-plugin/plugin.json` and `hooks/hooks.json` in `~/.claude/skills/glow/`, and change `first-mod` to `glow` in both files. A mod [under `~/.claude/skills/`](/docs/en/plugins/create) loads when you start a session.

**2. Write the shader**

Save this file as `~/.claude/skills/glow/hooks/glow.ts`. Claude Code provides the `claude-code/shader` module it imports.

The shader draws a light around the pointer, blue when `warm` is `0` and orange when it's `1`:

```typescript glow/hooks/glow.ts theme={null}
import {
  length, max, min, mix, picture, pointers, shader, smoothstep, values, vec2, vec3, vec4,
} from 'claude-code/shader'

// Declare each number the mod sets through the Shader's values, with its range
const { warm } = values({ warm: [0, 1] })

// This function runs once for every pixel and returns that pixel's color
const glow = picture(pixel => {
  let light = 0
  // The loop sees the mouse, each finger, and for one second each pointer that lifted
  // A mouse that rests for half a second counts as lifted
  for (const pointer of pointers) {
    // Subtracting two positions subtracts their x and their y, in points
    // The result is typed as a plain number, so vec2() marks it as a position again
    const near = smoothstep(200, 0, length(vec2(pixel.point - pointer.at)))
    // A pointer fades in over a quarter second, then out as gone counts from 0 to 1
    const fade = min(pointer.age * 4, 1) * (1 - pointer.gone)
    light = max(light, near * near * fade)
  }
  const color = mix(vec3(0.25, 0.55, 1), vec3(1, 0.45, 0), warm)
  const alpha = 0.7 * light
  // The color is premultiplied: red, green and blue are multiplied by alpha
  return vec4(color * alpha, alpha)
})

// A shader runs its passes in order, and this one has a single pass
export default shader({ passes: [glow] })
```

**3. Draw the backdrop**

Save this file as `~/.claude/skills/glow/hooks/register.js`. The mod sets the theme when a session starts, and draws a `Shader` with one `Svg` child.

The mod's [`ui.pointer`](/docs/en/plugins/mods/reference) hook runs after a click, flips `warm`, and asks for a redraw:

```javascript glow/hooks/register.js theme={null}
const STILL =
  '<svg xmlns="http://www.w3.org/2000/svg"' +
  ' viewBox="0 0 1 1" preserveAspectRatio="none">' +
  '<rect width="1" height="1" fill="#1a3a9c"/>' +
  '</svg>'

let warm = 0

export function register(on) {
  on('session.start', async ($, e, next) => {
    // The scene is a name you choose for the backdrop your hook draws
    await $.theme.set({ backdrop: { scene: 'glow' }, overrideColorScheme: 'dark' })
    return next(e)
  })

  on('ui.render', { component: 'Backdrop' }, async ($, e, next) => {
    // This hook runs for every mod's backdrop, so pass on the others
    if (e.props.plugin !== $.plugin.name || e.props.scene !== 'glow') return next(e)
    const { Shader, Svg } = $.ui.resolve(e)
    // module must be a string literal, relative to this file
    return Shader({
      module: './glow.ts',
      values: { warm },
      children: [Svg({ source: STILL, alt: 'A dark blue background' })],
    })
  })

  on('ui.pointer', async ($, e, next) => {
    warm = 1 - warm
    $.ui.invalidate('ui.render')
    return next(e)
  })
}
```

**4. Check the shader**

This step is optional and needs [the CLI](/docs/en/quickstart), which has its own version number. Go to `~/.claude/skills/` in your shell, run `claude plugin validate ./glow`, and look for `shader hooks/glow.ts: runs on any GPU` in the output. If the output names a line in `glow.ts` as an error, fix that line.

A CLI older than v2.1.326 reports `"ui.pointer" is not an event`. If yours does, [update it](/docs/en/setup) and run the command again.

**5. Try the backdrop**

Start a new local session in the Code tab by sending a message. The background turns dark blue. If it doesn't, turn off any other mod that sets a theme and start a new session, because a session has one theme (section: Put a backdrop behind the conversation). If the background still doesn't change, [find out why the mod does nothing](/docs/en/plugins/mods/troubleshoot).

Move the pointer. A blue light follows it, and fades when you stop. If no light appears, see Fix a backdrop that shows only the `Svg`.

Click the empty space beside the conversation, then move the pointer again. The light is now orange. If it's still blue, answer any permission prompt or question from Claude, then click once away from messages and buttons, without holding or dragging, and move the pointer.

While you move the pointer, compare the orange light with this one:

To try a change, save `glow.ts` or `register.js`, and the mod reloads in the running session. If the change doesn't show within a few seconds, send a message to load it. To turn the mod off, move `glow` out of `~/.claude/skills/` and start a new session.

Follow these rules for pointer input, the shader, and the `Svg` when you build on the example:

* **Clicks**: your mod gets `ui.pointer` when it has set the theme and the user clicks a part of the backdrop that the app doesn't cover. The app sends two clicks a second at most and drops the rest. To draw a press effect without changing your mod's state, use `pointer.down * (1 - pointer.gone)` in the shader, which is `1` during a press and then fades.
* **Click position**: `e.x` and `e.y` run from `0` to `1`, starting at the backdrop's top left. In the shader, `pixel.uv` has the same scale and starts at the bottom left. To draw at the click, send `e.x` and `1 - e.y` through `values`.
* **Movement**: read pointer movement from `pointers` in the shader, because moving the pointer doesn't fire `ui.pointer`. For motion over time, import `time`, the seconds since the shader started.
* **Presses**: to time an effect from a press, check every pointer in the loop for `down` at `1` and read its `age`, the seconds since the press. A press arrives as a new pointer, so it isn't always first in `pointers`.
* **`values`**: declare up to eight numbers in the shader file, and set them with the `values` prop. When your mod's state changes, call `$.ui.invalidate('ui.render')` to send the new numbers.
* **The shader file**: write a subset of TypeScript without `while` loops, recursion, or imports from other files. For the full rules and the functions you can call, [get the type definitions with the CLI](/docs/en/plugins/mods/create) and search them for `claude-code/shader`.
* **The `Svg`**: draw it as a finished picture, because users see it alone when the shader can't run.

#### Fix a backdrop that shows only the `Svg`

Check reduced motion first, because it keeps any shader from running, then these other causes:

* **Reduced motion is on**: if you don't need reduced motion, turn it off in your system settings and set **Motion** to **System** in the Desktop app's **Settings > General**.
* **The shader file breaks a rule**: in your shell, run `claude plugin validate` on the mod's directory and fix the line the output names.
* **The shader is too heavy for the GPU**: if `claude plugin validate` prints `needs a fast GPU`, simplify the shader until the output says `runs on any GPU`. Start with the lines the output ranks as costing the most.
* **The `Svg` holds content that blocks shaders**: replace the `Svg` source with `STILL` from the `glow` example (section: Animate a backdrop with a shader). If the shader then runs, restore your source without the content that blocks it, such as a lighting filter or `feTile`.
* **A shader from any mod ran and then stopped**: after the app stops a shader for flashing or running too slowly, it starts no shader for up to five minutes. Keep large changes in brightness or color under three a second, or simplify a slow shader. Then wait five minutes and start a new session.

### Change the colors of the Desktop app

To change the colors of the Desktop app's Code tab with a mod, ask Claude for one (section: Ask Claude for a colors mod) or write one yourself (section: Write a colors mod yourself). Both ways require Claude Code v2.1.324 or later in the Code tab, so [check the version there](/docs/en/desktop) first. Claude Code in the terminal keeps its own colors.

#### Ask Claude for a colors mod

**1. Describe the colors**

Start a local session in the Code tab and tell Claude which colors you want. For example, enter `make a mod that makes the app cream in light mode and dark brown in dark mode`. Claude writes the mod's files.

**2. Approve the mod**

Answer the questions Claude Code asks about the mod's files and hot reloading. For what each answer does, see [Ask Claude for a mod](/docs/en/plugins/mods/create).

**3. Check the colors**

The Code tab changes color when the mod loads. To adjust a color, tell Claude what to change. If nothing changes, see Fix missing mod colors (section: Fix missing mod colors in the Desktop app).

#### Write a colors mod yourself

`makeColors` is a function that builds a theme from a few hex colors. These steps create a mod named `paper` that uses it.

**1. Have Claude copy makeColors**

Start a local session in the Code tab, and enter `copy make-colors.js and make-colors.d.ts from your plugin-authoring skill into ~/.claude/skills/paper/hooks/`. Check that both files are in that directory.

**2. Save the manifest and hooks.json**

From [Write a mod yourself](/docs/en/plugins/mods/create), save `.claude-plugin/plugin.json` and `hooks/hooks.json` in `~/.claude/skills/paper/`, and change `first-mod` to `paper` in both files. A mod [under `~/.claude/skills/`](/docs/en/plugins/create) loads when you start a session.

**3. Write the code**

Save this file as `~/.claude/skills/paper/hooks/register.js`. When a session starts, the code calls `$.theme.set` with the colors for light mode and dark mode:

```javascript theme={null}
import { makeColors } from './make-colors.js'

const { theme } = makeColors({
  label: 'Paper',
  // surface-0 is the background, text-primary is the main text, and text-muted is the faint text
  light: {
    gray: { anchors: { 'surface-0': '#efe6d3', 'text-primary': '#2a241d', 'text-muted': '#6a5f50' } },
  },
  dark: {
    gray: { anchors: { 'surface-0': '#1f1a15', 'text-primary': '#f0e7d7', 'text-muted': '#aca08d' } },
  },
})

export function register(on) {
  on('session.start', async ($, e, next) => {
    await $.theme.set({ colors: theme })
    return next(e)
  })
}
```

To use your own colors, replace the hex values with other six-digit hex colors.

**4. Check the colors**

Start a new local session in the Code tab. With the example's values, the background is cream in light mode and dark brown in dark mode. If nothing changes, see Fix missing mod colors (section: Fix missing mod colors in the Desktop app).

#### Color the title bar of a session window

To tint the title bar of a session [in its own window](/docs/en/desktop), add a six-digit hex color named `bg-title-bar` to the light and dark colors that `makeColors` (section: Write a colors mod yourself) returns. This requires [Claude Desktop v19.28495.1 or later](/docs/en/desktop). With a [third-party provider](/docs/en/third-party-integrations), the title bar color requires v19.56994.1 or later.

This example tints the title bar blue in the `paper` mod from Write a colors mod yourself. In that mod's `register.js`, add these lines right after the `makeColors` call:

```javascript theme={null}
Object.assign(theme.inputs.light, { 'bg-title-bar': '#1d5fd1' })
Object.assign(theme.inputs.dark, { 'bg-title-bar': '#7fb0ff' })
```

Start a new local session, then open it in its own window. The title bar is a faint blue, because the app uses only a little of the color. If it stays gray, see Fix missing mod colors (section: Fix missing mod colors in the Desktop app).

To override the mod's tint, choose a color or no color with the **Window options** button in the window's title bar.

### Fix missing mod colors in the Desktop app

If you use a [third-party provider](/docs/en/third-party-integrations) instead of a Claude account in [Claude Desktop v5.11492.5 or earlier](/docs/en/desktop), the Code tab keeps its own colors, so skip these checks. Otherwise, if a mod's colors don't appear in the Code tab, or if they disappear, check for these causes:

* **Old version**: [update the Desktop app](/docs/en/desktop), restart it, and start a new local session in the Code tab. If Claude wrote the mod, ask for it again there.
* **Mod not loaded**: if Claude wrote the mod, see when it loads in [Ask Claude for a mod](/docs/en/plugins/mods/create). If you wrote it, compare your files and their paths with Write a colors mod yourself.
* **Refused theme**: ask Claude to run the mod's `makeColors` (section: Write a colors mod yourself) call. If the call throws an error, or its `problems` list has an entry that starts `Desktop won't paint this theme`, have Claude fix the theme. If you installed the mod, send what Claude finds to its author.
* **Another `$.theme` call**: when any mod in the session calls `$.theme.set` or `$.theme.clear()`, the colors, backdrop (section: Put a backdrop behind the conversation), message style (section: Style messages in the Desktop app), and sound (section: Add sound to a theme) from an earlier call disappear. In your own mod, pass every part of the theme in the same `$.theme.set` call. Use one mod at a time that sets a theme.

### Remove mod colors from the Desktop app

To take a mod's colors off the Code tab, turn off the mod first. A mod that's still on can set its colors again.

**1. Turn off the mod**

* **Claude wrote the mod**: move its directory out of the [mods folder](/docs/en/plugins/mods/create) of the session where Claude wrote it.
* **You put the mod under `~/.claude/skills/`**: move its directory, such as `~/.claude/skills/paper/`, to a place outside `~/.claude/skills/`.
* **You installed the mod**: in the Desktop app, [disable or uninstall its plugin](/docs/en/desktop) from **Manage plugins**. If you don't see **Manage plugins** and you have [the CLI](/docs/en/quickstart), you can [disable or uninstall a marketplace plugin from your shell](/docs/en/plugins/install).

**2. Start a new session**

Start a new local session in the Code tab.

**3. Remove colors that stay**

If the colors are still there, open **Settings** from the Code tab, and search there for `code appearance`. Open the result, and select **Remove colors**.

### Style messages in the Desktop app

To give messages in the Desktop app's Code tab their own bubbles, font, and text size, write a mod that calls `$.theme.set` with a `style` object. This requires Claude Code v2.1.329 or later in the Code tab, so [check the version there](/docs/en/desktop) first. The terminal, the VS Code extension, and the mobile app show messages without the style.

This mod sets a serif font for messages and puts each message in a rounded bubble. If `$.theme.set` rejects the style, the mod writes the error to the transcript:

```javascript theme={null}
const style = {
  Text: { fontFamily: ['serif'], fontSize: 15, lineHeight: 22 },
  // The corners run top left, top right, bottom right, bottom left
  UserMessage: { backgroundColor: '#1d5fd1', color: '#ffffff', radius: [18, 18, 4, 18], padding: 12 },
  AssistantMessage: { backgroundColor: '#e9e9ec', color: '#1c1c1f', radius: [18, 18, 18, 4], padding: 12 },
}

export function register(on) {
  on('session.start', async ($, e, next) => {
    try {
      await $.theme.set({ style })
    } catch (error) {
      $.ui.log(error.message)
    }
    return next(e)
  })
}
```

To try the example:

**1. Save the mod**

Save the code as `~/.claude/skills/bubbles/hooks/register.js`. From [Write a mod yourself](/docs/en/plugins/mods/create), save `.claude-plugin/plugin.json` and `hooks/hooks.json` in `~/.claude/skills/bubbles/`, and change `first-mod` to `bubbles` in both files.

**2. Turn off other theme mods**

Turn off any other mod (section: Remove mod colors from the Desktop app) that calls `$.theme.set`, because each call replaces the whole theme. To use a style and colors together, see Combine a style with colors or a backdrop.

**3. Check the style**

Start a new local session in the Code tab and send a message. Your message appears in a blue bubble and Claude's reply in a light gray one, both in a serif font. If nothing changes, see Fix a missing message style (section: Fix a missing message style in the Desktop app).

To take the style off, move `~/.claude/skills/bubbles/` out of `~/.claude/skills/` and start a new session.

#### Combine a style with colors or a backdrop

To use a message style with colors (section: Write a colors mod yourself) or a backdrop (section: Put a backdrop behind the conversation), pass them all in one call from one mod, as in `$.theme.set({ colors: theme, style })`. Claude Code versions before v2.1.329 reject a call that includes `style` or `sound` (section: Add sound to a theme). To keep your colors and backdrop on those versions, catch the error, log it, and repeat the call without `style` and `sound`.

#### Choose which parts of the conversation to style

Each key in the `style` object you pass to `$.theme.set` names a part of the conversation.

| Key | What it styles | What you can set |
| :- | :- | :- |
| `Text` | The words of your messages and Claude's replies, where `UserMessage` or `AssistantMessage` doesn't set the same property | Text properties |
| `Heading` | Headings in Claude's replies, which otherwise use the reply's font | Text properties |
| `UserMessage` | Your messages | Text properties, box properties, and `rotate` |
| `AssistantMessage` | Each block of text in Claude's replies | Text properties, box properties, and `rotate` |
| `ToolUse` | A tool call's row | `color`, `fontFamily`, and box properties |

Other parts keep the app's look, such as permission prompts, the questions Claude asks in a dialog, code blocks, and the prompt box.

These labels show where each key applies in a conversation styled by the `bubbles` example (section: Style messages in the Desktop app), which sets `Text`, `UserMessage`, and `AssistantMessage`:

Write sizes as numbers of points, such as `lineHeight: 22`. For the format and range of every value, see `ThemeStyle` in [the types for your build](/docs/en/plugins/mods/create).

* **Text properties**: `color`, `fontFamily`, `fontSize`, `fontWeight`, `italic`, `letterSpacing`, and `lineHeight`. Write `fontFamily` as a one-item list, such as `['serif']`. The item must be `sans`, `serif`, `mono`, `cursive`, or `code`, and `$.theme.set` rejects any other value. Use `code` for the app's code font.
* **Box properties**: `backgroundColor`, `radius`, `borderColor`, `borderWidth`, `shadow`, `fill`, and padding such as `padding` or `paddingTop`. Write a shadow as `{ x: 0, y: 2, blur: 8, color: 'rgba(0, 0, 0, 0.15)' }`. Use `fill` to draw a gradient or a vector drawing behind the text, as in `{ gradient: { stops: ['#dbe8ff', '#c4d6f5'] } }`.
* **`rotate`**: the number of degrees to tilt a message, from `-3` to `3`

To vary the bubbles, set `UserMessage` or `AssistantMessage` to a list of up to four objects. Each message gets one of the objects, in no set order, and keeps it.

#### Set message colors for light mode and dark mode

To give messages different colors in light mode and dark mode, add these message colors to `inputs.light` and `inputs.dark` in the theme that `makeColors` (section: Write a colors mod yourself) returns:

* **Your messages**: `bg-user-message` for the bubble and `text-user-message` for the text
* **Claude's replies**: `bg-assistant-message` for the bubble and `text-assistant-message` for the text

Before you add them to a mod that passes `style`, remove `color` and `backgroundColor` from the matching `UserMessage` or `AssistantMessage`, because those properties take precedence over message colors.

This example colors your messages in the `paper` mod from Write a colors mod yourself. In that mod's `register.js`, add these lines between the `makeColors` call and the `register` function:

```javascript theme={null}
Object.assign(theme.inputs.light, { 'bg-user-message': '#d9c4a0', 'text-user-message': '#2a241d' })
Object.assign(theme.inputs.dark, { 'bg-user-message': '#4a3a2b', 'text-user-message': '#f0e7d7' })
```

Put `paper` under `~/.claude/skills/`, and move other theme mods, such as `bubbles`, out of that directory. Start a new local session and send a message. Your bubble is tan in light mode and brown in dark mode. If it isn't, see Fix missing mod colors (section: Fix missing mod colors in the Desktop app) and Fix a missing message style (section: Fix a missing message style in the Desktop app).

#### Fix a missing message style in the Desktop app

If all or part of a message style doesn't appear in the Code tab, check for these causes:

* **Mod not loaded**: [find out why the mod does nothing](/docs/en/plugins/mods/troubleshoot)
* **Rejected call**: catch the error from `$.theme.set` and write it to the transcript, as the example (section: Style messages in the Desktop app) does. If the error includes `theme.set does not know the attribute "style"`, [update Claude Code](/docs/en/plugins/mods/overview) in the app that shows the error. If it names a property, as in `style.Text.fontSize is a number of points, 11 to 28`, change that property's value.
* **Another `$.theme` call**: if any mod in the session calls `$.theme.clear()`, or calls `$.theme.set` without your `style`, the style disappears. In your own mod, pass the whole theme in one call (section: Combine a style with colors or a backdrop). Turn off any other mod that sets a theme.
* **Low contrast**: when text has less than 3:1 contrast with its background, that message, heading, or tool row shows in the app's own colors. `$.theme.set` reports no error. Pick colors that are further apart, and check both light mode and dark mode.
* **Backdrop**: over a backdrop (section: Put a backdrop behind the conversation), a text color shows only on a background that's solid or nearly solid. Set a solid `backgroundColor` on `UserMessage`, `AssistantMessage`, and `ToolUse` wherever you color their text, including through `Text` or `Heading`.
* **Accessibility settings**: with higher contrast turned on in the app or the operating system, messages show without the style. With an accessibility font such as OpenDyslexic, messages keep that font. To see the whole style, turn these settings off.
* **Open prompt**: a new style waits while a permission prompt or a question from Claude is on screen. Answer it to see the style.

### Add sound to a theme

To give your theme background sound and short sounds for events in the Desktop app's Code tab, pass `sound` to [`$.theme.set`](/docs/en/plugins/mods/reference). `sound` requires Claude Code v2.1.329 or later in the Code tab, so [check the version there](/docs/en/desktop) first. The terminal, the VS Code extension, and the mobile app play no theme sound.

You describe each sound as layers of tones and noise, with no audio file, and the Desktop app makes the audio.

This mod sets dark mode, plays soft noise in the background, and plays three bell notes when Claude finishes a turn:

```javascript theme={null}
// The rest of the theme, which still works without sound
const look = { overrideColorScheme: 'dark' }

const sound = {
  ambience: {
    // A layer with drone: true plays without a break
    // A layer with scatter plays now and then
    // gain is how loud a layer is, from 0 to 1
    layers: [{ wave: 'brown', drone: true, gain: 0.2 }],
  },
  cues: {
    done: {
      // step is the seconds from one note to the next
      layers: [{ wave: 'bell', notes: ['C5', 'E5', 'G5'], step: 0.15, gain: 0.3 }],
    },
  },
}

export function register(on) {
  on('session.start', async ($, e, next) => {
    try {
      await $.theme.set({ ...look, sound })
    } catch (error) {
      // A refused call sets nothing, so set the theme again without sound
      $.ui.log(error.message)
      await $.theme.set(look)
    }
    return next(e)
  })
}
```

For the other waves, fields, and ranges, see `ThemeSound` in [the types for your build](/docs/en/plugins/mods/create). To hear the example:

**1. Start a session**

Put the code in a [mod](/docs/en/plugins/mods/create), and save the mod's directory [under `~/.claude/skills/`](/docs/en/plugins/create) so that it loads when you start a session. In the Code tab, send a first message to [start a local session](/docs/en/desktop). If no speaker button appears in the session's title bar, see Fix a missing speaker button.

**2. Turn on theme sound**

If the speaker button is crossed out, select it. The three notes play once to confirm that sound is on, and the noise fades in.

With sound on, the speaker icon turns blue:

To change the volume or turn off the noise, open the menu beside the button.

**3. Hear the cue**

Send another message. The three notes play when Claude finishes.

#### When each theme sound plays

Theme sound is off until the user turns it on with the speaker button. It then stays on for other sessions and themes on that device until the user turns it off, signs out, or switches accounts. Choose a `gain` that suits a user who hears your theme as soon as it loads.

The Desktop app plays each sound by itself at these moments, and a mod can't trigger one:

| Sound | When it plays |
| :- | :- |
| `ambience` | While the session's window has focus. It pauses after 10 minutes with no input and resumes at the next input. |
| `cues.send` | The user sends a message |
| `cues.tool` | Claude starts a tool call |
| `cues.compact` | The conversation is compacted |
| `cues.done` | Claude finishes a turn, unless the user stopped it or queued another message |
| `cues.ask` | A permission prompt or a question appears |
| `cues.error` | A turn ends in an error |
| `cues.click` | The user clicks the background where no message, control, or panel covers it |

When the user turns on sound or picks a volume, they also hear one cue, the first the theme has in this order: `send`, `done`, `tool`, `compact`, `ask`, `error`.

Expect fewer of the table's sounds during an unanswered prompt, during speech, and in a window without focus. To hear all of them again:

* **A permission prompt or a question is waiting**: answer it. Until then, only `cues.ask` can play.
* **Dictation, a voice call, or a reply read aloud is in progress**: end it. Until then, the ambience and cues stay silent.
* **The window doesn't have focus**: click in the window. Until then, only `cues.done` can play.

#### Fix a missing speaker button

If the session's title bar shows no speaker button, check your version, whether the mod loaded, and the `$.theme` calls in the session:

* **Old version**: if `/status` in the Code tab shows a version before v2.1.329, [update the Desktop app](/docs/en/desktop) and start a new local session. On those versions, the call fails with an error such as `theme.set does not know the attribute "sound"`.
* **Mod not loaded**: follow [Find out why a mod does nothing](/docs/en/plugins/mods/troubleshoot).
* **Value out of range**: the call fails, so with the example's `catch` block the theme loads without sound. Find the error that the example logs in the transcript, and fix the field it names, as in `sound.cues.done.layers[0].gain is a number, 0 to 1`.
* **Another `$.theme` call**: when any mod makes a later `$.theme.set` call without `sound`, or calls `$.theme.clear()`, the sound disappears. The button disappears too unless the app is showing it for a [`$.audio.play` clip](/docs/en/plugins/mods/troubleshoot). In your own mod, pass `sound` in the same call as the rest of the theme. Turn off any other mod that sets a theme.

## Build a tree from elements

What a `ui.render` hook returns is an element tree: a description of what to draw, made of boxes, text, and controls nested inside each other.

To get the elements, call `$.ui.resolve(e)` in your hook, as in `const { Box, Text, Button } = $.ui.resolve(e)`. Each element is a function. You pass it props, and you put the elements and strings that go inside it in `children`.

Select a tab to see each of the most common elements and how the terminal draws it:

> [tab] Text
>
> `Text` draws a string, with optional styling such as `bold` and `color`:
>
> ```javascript theme={null}
> Text({ children: ['This is the first tab.'] })
> ```
>
> ```text theme={null}
> This is the first tab.
> ```

> [tab] Box
>
> `Box` arranges what's inside it, in a row or a column. This one puts a button and a line of text side by side, two columns apart:
>
> ```javascript theme={null}
> Box({
>   flexDirection: 'row',
>   columnGap: 2,
>   children: [
>     Button({ key: 'more', label: 'Add one', onPress: addOne }),
>     Text({ children: ['Count: 0'] }),
>   ],
> })
> ```
>
> ```text theme={null}
> [ Add one ]  Count: 0
> ```

> [tab] Button
>
> `Button` is a control the user can press. It runs your `onPress` callback. With `plain: true` it has no brackets and shows its hotkey:
>
> ```javascript theme={null}
> Button({ key: 'more', label: 'Add one', onPress: addOne })
> Button({ key: 'tab-one', label: 'One', hotkey: '1', plain: true, onPress: showTabOne })
> ```
>
> ```text theme={null}
> [ Add one ]
> 1: One
> ```

> [tab] Input
>
> `Input` is a text field. It runs your `onSubmit` callback with the text when the user presses Enter:
>
> ```javascript theme={null}
> Input({
>   key: 'new-note',
>   label: 'Note',
>   placeholder: 'Type a note and press Enter',
>   value: '',
>   submitLabel: 'add',
>   onSubmit: addNote,
> })
> ```
>
> ```text theme={null}
> Note: Type a note and press Enter
> ```
>
> Set `rows` to 2 or more for [a field that holds several lines](/docs/en/plugins/mods/gallery).

The [interface gallery](/docs/en/plugins/mods/gallery) has samples and screenshots of most elements. This table lists the main elements:

| Element | What it draws | Where |
| :- | :- | :- |
| `Box` | A flex container that takes layout props such as `flexDirection`, [`borderStyle`](/docs/en/plugins/mods/reference), `width`, and `overflowX`. Spacing props such as `columnGap` and `padding` take a number or a [step name](/docs/en/plugins/mods/reference) from `'xs'` to `'xl'`. `overflowX` requires Claude Code v2.1.326 or later. | Everywhere |
| `Text` | Styled text. Takes `color`, `bold`, `dimColor`, `italic`, `wrap`, `maxLines`, and others such as [`weight`](/docs/en/plugins/mods/reference). A `color` is a theme key or a color such as `'red'`. A `wrap` is a value such as `'wrap'`, `'truncate'`, `'truncate-start'`, `'truncate-middle'`, `'truncate-end'`, or `'clip'`. `maxLines` and `'clip'` require Claude Code v2.1.326 or later. | Everywhere |
| `Button` | A control that calls `onPress` | Everywhere |
| `Link`, `Code`, `Markdown` | A link with `href` and an optional `label`, a code block, and text formatted the way Claude's replies are. `Markdown` takes its content in a `text` prop, not in `children`, and needs a `key` when you pass `onLinkPress`. | Everywhere |
| `Input`, `Select` | A text field and a dropdown | Terminal, Desktop, VS Code |
| `Shader` | A backdrop drawn on the GPU (section: Animate a backdrop with a shader) over an `Svg` | Desktop |
| `Svg` | An SVG document | Desktop, VS Code |
| `Client` | A region drawn by a second file of yours, for animation and pointer input. That file gets no mods API. It reaches your hooks by posting data, which arrives as a `ui.message` event. If it fails to load, draw, or run, your hooks receive a [`ui.fault`](/docs/en/plugins/mods/reference) event. | Terminal, Desktop |
| `Raster` | A grid of colored cells (section: Draw a grid of colored cells) | Terminal |
| `Image` | A [picture](/docs/en/plugins/mods/gallery). In the Desktop app, requires Claude Code v2.1.337 or later [in the Code tab](/docs/en/desktop). | Terminal, Desktop |

> [!NOTE]
>
> Spacing step names and the `Text` props `size`, `weight`, `mono`, and `tabular` require Claude Code v2.1.299 or later. On an earlier release, a tree that uses one doesn't draw.

If your module is a `.tsx` or `.jsx` file, you can write the tree as JSX. Destructure the elements from `$.ui.resolve(e)` first.

If your drawing doesn't show up, check its tree for a prop an element doesn't take or a child where none goes. A hook that returns such a tree [fails](/docs/en/plugins/mods/events), and a [`hook skipped` line](/docs/en/plugins/mods/troubleshoot) names your mod and the rule the tree broke. For a `Text` in a pane with a prop named `bogusProp`, that line reads:

```text theme={null}
my-mod: ui.render hook skipped: returned the wrong shape (a tree Pane refuses: Text prop "bogusProp" is not allowed)
```

### `Link` in the Desktop app and VS Code

In the Desktop app and the VS Code extension, a `Link` draws as plain text unless its `href` meets these requirements:

* **Scheme and host**: an `https:` URL, or an `http://localhost` URL such as `http://localhost:3000`
* **No `@`**: write an `@` in the path or query as `%40`
* **Spelling**: what `new URL(href).href` returns, apart from a missing `/` after the host. That excludes an uppercase host, a space, and `:443` on an `https:` URL.

In the terminal, these requirements don't apply.

### When a `Client` fails

In the terminal, when the file a `Client` runs fails, a dimmed line such as `my-mod: Client client/spinner.js: boom` takes the `Client`'s place, and the rest of your drawing still shows.

If your mod handles `ui.fault`, Claude Code then draws the site again (section: When Claude Code redraws without being asked). The event requires Claude Code v2.1.289 or later.

### Draw a grid of colored cells

For a heat map, a sparkline, or a game board in the terminal, draw one `Raster` and not a `Box` for each cell. A `Raster` takes a `key`, its size in `columns` and `rows`, and `cells`, a base64 string that packs every cell. Each cell is three numbers: the character's code point, its color, and its background color. A color is a 24-bit RGB value in hexadecimal, such as `0xc62828` for a red. The value `0x01000000`, one above that range, means the terminal's default.

Apps other than the terminal have no `Raster`, so check `e.surface` and draw text there. This pane body draws a three by two heat map:

```javascript theme={null}
// The value that means "use the terminal's default color"
const DEFAULT_COLOR = 0x01000000

// Pack rows of [character, color] pairs into the one string a Raster takes
// One cell is three numbers: the character's code point, its color, and its background
function cellsOf(rows) {
  const numbers = rows.flat().flatMap(([char, color]) => [char.codePointAt(0), color, DEFAULT_COLOR])
  return new Uint8Array(Uint32Array.from(numbers).buffer).toBase64()
}

on('ui.render', { component: 'Pane' }, async ($, e, next) => {
  // Draw only in the pane opened with the id 'heat'
  if (e.requestId !== 'heat') return next(e)
  const { Box, Text, Raster } = $.ui.resolve(e)
  // Two rows of three cells, each a block character and its color
  const rows = [
    [['█', 0x2e7d32], ['█', 0xf9a825], ['█', 0xc62828]],
    [['█', 0x2e7d32], ['█', 0x2e7d32], ['█', 0xf9a825]],
  ]
  if (e.surface !== 'terminal') {
    return Text({ children: ['The heat map needs the terminal.'] })
  }
  return Box({
    flexDirection: 'column',
    children: [Raster({ key: 'grid', columns: 3, rows: 2, cells: cellsOf(rows) })],
  })
})
```

In the terminal, the pane shows the grid:

The `rows` array is the part you'd change, and `cellsOf` turns it into the packed string. The hook draws only in a pane whose `id` is `heat`, so open one with `$.ui.open({ id: 'heat' })` from a command, as the `hello-tabs` example (section: Build a pane with tabs) opens its pane.

Each character has to be one cell wide. To animate a `Raster` that's already on screen, call `$.ui.blit` with the pane's `id` as `requestId`, the `Raster`'s `key`, the same size, and new cells. For this example, that's `$.ui.blit({ requestId: 'heat', key: 'grid', columns: 3, rows: 2, cells: cellsOf(newRows) })`. It repaints that one element without running your `ui.render` hook again.

## Respond to presses and typing

When the user presses a button, types into a field, or picks from a list your mod drew, Claude Code calls that control's callback, which runs in your module. Each control takes its own callbacks:

* **`Button`**: takes `onPress(e)`, where `e.surface` is the app the press came from
* **`Input`**: takes `onSubmit(value)` and `onInput(value)`
* **`Select`**: takes `onSelect(value)` with its choices in `options`, a list of at least one choice with unique values, such as `[{ value: 'sm', label: 'Small' }, { value: 'lg', label: 'Large' }]`

### Which controls need a `key`

Give every `Input` and `Select` a `key` prop, such as `key: 'size'`. A `Button` can go without a `key` when it has a `label` prop or a single string child. Its key is then the `label` value or that string.

Tests and other mods identify a control by its key:

* **Tests**: a [test](/docs/en/plugins/mods/test) presses or types into a control by its key.
* **Other mods**: Claude Code fires [`ui.press`, `ui.input`, or `ui.select`](/docs/en/plugins/mods/reference) with the control's key in `e.element` before it runs the control's callback. Another mod's hook can also [run for that event](/docs/en/plugins/mods/events). That hook sees what the user typed into your `Input` and can change that text or keep your callback from running. The mods API gives that mod no method to press your buttons.

If a message says `needs a key` or `is drawn twice`, [find the cause by that message](/docs/en/plugins/mods/troubleshoot).

### Keyboard focus and hotkeys

The user presses a key, Claude Code decides which of your controls it's for, and that control's callback runs. Apart from a [digit hotkey on the band or an `action` binding](/docs/en/plugins/mods/reference), that happens only while your pane or band has keyboard focus.

In the VS Code extension (section: Draw in the VS Code extension), buttons have no hotkeys: the user clicks a button or presses Enter on it, and types into fields.

#### How a pane gets keyboard focus

A pane gets keyboard focus when:

* Your mod opens it with `focus: true` from a command or a press
* The user presses Ctrl+X then Tab
* The user clicks it, which in the terminal needs [fullscreen rendering](/docs/en/fullscreen)

Claude Code grants `focus: true` only while the prompt is empty and nothing else has keyboard focus. A pane that opens while the user is typing doesn't take their keystrokes.

#### What each key does

This table lists what a key does while your pane or band has keyboard focus:

| Key | What it does |
| :- | :- |
| Tab | Moves to the next control |
| Up and Down | Move between controls while your drawing fits. When the pane or band has more rows than it can show, they scroll it. In an `Input` in the terminal, they [move between the field's rows](/docs/en/plugins/mods/gallery), and from its first or last row they move to the control before or after it. |
| Enter | Presses the focused `Button`, submits the focused `Input`, or picks in a `Select` |
| A button's hotkey | Presses that button. While an `Input` has the focus, every printable key goes to the field. |
| Page Up, Page Down, Home, and End | Scroll your pane or band when it has more rows than it can show |
| Ctrl+X then an arrow key | Resizes your pane. Left or Up gives it more room, and Right or Down gives the room back. A pane beside the transcript stops widening at 45% of the terminal's width. |
| Ctrl+X then X | Closes your pane, even while one of its fields has the focus |
| Ctrl+X then Ctrl+A | Collapses the band (section: When the user collapses the band) to one row while a mod draws there, or expands it again. These keys also work while the prompt has the focus. |
| Esc | Returns keyboard focus to the prompt. With `closeOnEscape: true`, it also closes the pane. |

#### Set a hotkey and the first focus

* **`hotkey`**: to let the user press a `Button` with one key, give it a `hotkey` of one digit or one lowercase letter, as in `hotkey: 'a'`
* **`autoFocus`**: to choose which control has the focus when the pane opens, add `autoFocus: true` to it. In the VS Code extension (section: Draw in the VS Code extension), `autoFocus` does nothing: the control draws as if you had left it out, and you don't need to change anything. The prop accepts only `true`, so omit it on the other controls.

How a hotkey shows depends on the button and the app:

| Button | In the terminal | In the Desktop app | In the VS Code extension |
| :- | :- | :- | :- |
| With brackets, the default | `[ Add one ]`, with no hotkey shown | A small key beside the label, or beside the [children](/docs/en/plugins/mods/reference) if the button has any | The label, and the hotkey does nothing |
| With `plain: true` | `1: One` | A small key beside the label, or beside the children if the button has any | The label, and the hotkey does nothing |

In the terminal, name the key in a bracketed button's label, or use `plain: true`, so the user can see what to press. The [type declarations](/docs/en/plugins/mods/reference) have the other `Button` rules: `action`, digit hotkeys on the band, and two buttons on one hotkey.

#### When the user collapses the band

In the terminal, while a mod draws in the band, the user can collapse the band to one row to get it out of the way:

* **Click `[-]`**: while the band is expanded, Claude Code draws this mark at the right end of its first row. In [fullscreen rendering](/docs/en/fullscreen), the user clicks it to collapse the band.
* **Press Ctrl+X then Ctrl+A**: this works whether the prompt, the band, or a pane has keyboard focus. The user can [bind other keys](/docs/en/keybindings) to it through the `abovePrompt:toggle` action.

A collapsed band hides everything the mods draw there and shows one dim row instead, which names the keys that expand it as the user has them bound:

```text theme={null}
▸ plugin panel hidden · ctrl+x ctrl+a or click to show
```

The same keys, or in fullscreen rendering a click on the row, expand the band again. Until then, nothing presses a button in it. If the band has keyboard focus when the user collapses it, the focus returns to the prompt, and Ctrl+X then Tab skips the band while it's collapsed.

The band stays collapsed until the user expands it, even after `/clear`, and is expanded again the next time Claude Code starts. Your mod can't expand it. Don't make the band the only place your mod shows something the user has to answer. To show that elsewhere only while the band is collapsed, read `e.props.isCollapsed` in your `ui.render` hook, which keeps running. `isCollapsed` requires Claude Code v2.1.321 or later.

### Take typed input and draw a row for each item

Many panes are a text field with a list under it. The example in this section is a notes pane: you type a note and press Enter to add it, and each note has an `x` button that deletes it. With two notes added, the terminal draws the pane this way:

```text theme={null}
╭────────────────────────────────────────────────────────✕─╮
│ Note: Type a note and press Enter ⏎ add                  │
│ x buy milk                                               │
│ x call bob                                               │
╰──────────────────────────────────────────────────────────╯
```

The `✕` on the top border is Claude Code's own mark for closing the pane.

The example uses these techniques:

* **Take typed input**: an `Input` calls `onSubmit(value)` with the field's text when the user presses Enter, and `onInput(value)` on every change
* **Draw a list**: map your data to one row each, and give every row's button its own `key`

This hook draws the pane's content:

```javascript theme={null}
// The list the pane draws
let notes = []

on('ui.render', { component: 'Pane' }, async ($, e, next) => {
  // Draw only in the pane opened with the id 'notes'
  if (e.requestId !== 'notes') return next(e)
  const { Box, Text, Button, Input } = $.ui.resolve(e)
  const redraw = () => $.ui.invalidate('ui.render')

  return Box({
    flexDirection: 'column',
    children: [
      Input({
        key: 'new-note',
        label: 'Note',
        placeholder: 'Type a note and press Enter',
        // The text the field starts with
        value: '',
        submitLabel: 'add',
        autoFocus: true,
        // Runs when you press Enter in the field
        onSubmit: async (value) => {
          // Ignore an empty line
          if (!value.trim()) return
          notes = [...notes, value.trim()]
          redraw()
          await $.store.set('notes', notes)
        },
      }),
      // One row for each note: a delete button, then the note's text
      ...notes.map((note, i) =>
        Box({
          flexDirection: 'row',
          columnGap: 1,
          children: [
            Button({
              // A key of its own, so each row's button can be told apart
              key: 'delete-' + i,
              label: 'x',
              plain: true,
              onPress: async () => {
                notes = notes.filter((_, j) => j !== i)
                redraw()
                await $.store.set('notes', notes)
              },
            }),
            Text({ children: [note] }),
          ],
        }),
      ),
    ],
  })
})
```

In the pane, you can add and delete notes:

* **Add a note**: type a line and press Enter. The line appears as a new row, and the field empties.
* **Delete a note**: press Tab until the note's `x` button has the focus, then press Enter. The `x` is the button's label and not a hotkey, so typing the letter doesn't press it.

Each change follows the same render cycle as `hello-tabs`: the callback changes `notes`, calls `redraw`, and saves the list to `$.store`. If your hook draws the pane again while the user is typing a note, the field keeps their text as long as the hook passes the same `value` each time. To replace their text with your own, pass a different `value`.

The example saves the notes and doesn't load them. To bring them back in the next local session, read them in a `session.start` hook, the way `hello-tabs` reads `count`.

These props make up the field's line, `Note: Type a note and press Enter ⏎ add`:

| Prop | In the example | What it is |
| :- | :- | :- |
| `label` | `Note` | The text before the field. The terminal draws `: ` after it. |
| `placeholder` | `Type a note and press Enter` | Dim text that shows while the field is empty |
| `value` | `''` | The text the field starts with. It's empty here, so the placeholder shows. |
| `submitLabel` | `add` | The word after `⏎` that says what Enter does |

Submitting an `Input` doesn't start a turn unless your callback calls [`$.prompt.submit`](/docs/en/plugins/mods/api).

## Redraw a site

A drawing is a snapshot: it shows what your `ui.render` hook returned the last time the hook ran. To show something new, the hook has to run again. Claude Code runs it again for some changes, and your mod asks for the rest.

### When Claude Code redraws without being asked

Claude Code runs your `ui.render` hook again when the site's props change or the terminal's width changes. When a `Client` in the site fails and your mod handles `ui.fault` (section: When a Client fails), Claude Code runs the hook once more after your `ui.fault` hooks return, so your `ui.render` hook can omit the `Client`. It doesn't run the hook on a timer, and it can't tell when a variable in your module changes.

### Redraw when your data changes

To have your sites drawn again after your own data changes, call `$.ui.invalidate('ui.render')`. This pane counts presses. The button's callback changes `count`, then asks for a redraw:

```javascript theme={null}
let count = 0

on('ui.render', { component: 'Pane' }, async ($, e, next) => {
  if (e.requestId !== 'counter') return next(e)
  const { Box, Text, Button } = $.ui.resolve(e)
  return Box({
    flexDirection: 'row',
    columnGap: 2,
    children: [
      Button({
        key: 'more',
        label: 'Add one',
        onPress: () => {
          count += 1
          // The data changed, so ask Claude Code to draw the pane again
          $.ui.invalidate('ui.render')
        },
      }),
      Text({ children: ['Count: ' + count] }),
    ],
  })
})
```

Each press raises the number in the pane. The `hello-tabs` example (section: Build a pane with tabs) wraps the same call in its `redraw` function.

A value you keep in `$.state` doesn't need the call, because writing the value redraws the sites that read it.

### Redraw on a timer

To keep a clock, a countdown, or a value from outside the session current, redraw on a schedule. Start a timer in the module's `session.start` hook. If the module already has one, as `hello-tabs` does, add the [`$.clock.every`](/docs/en/plugins/mods/api) line to it:

```javascript theme={null}
on('session.start', async ($, e, next) => {
  // Every 1000 milliseconds, ask Claude Code to draw your sites again
  $.clock.every(1000, () => $.ui.invalidate('ui.render'))
  return next(e)
})
```

Claude Code now runs your `ui.render` hook once a second. The timer stops after the module reloads, and the new instance of the module starts its own.

### How often a site can redraw

Claude Code throttles redraws of a site, so your mod can call `$.ui.invalidate` as often as its data changes. For how often each site can redraw, see the [limits table](/docs/en/plugins/mods/reference).

Calls that come faster than the limit are coalesced into one redraw. That redraw runs your hook once, and the hook reads your data as it is at that moment, so the latest value shows and the values in between don't. An animation can't run faster than the limit.

## Keep state

Where a mod keeps a value decides how long the value lasts: until the module reloads, until the session ends, or from one session to the next. Choose by how long the value has to last:

| Keep it in | It lasts until | Use it for |
| :- | :- | :- |
| A module-level variable | The module reloads, such as when you edit the module during development | Values you can lose, such as the `tab` variable in the `hello-tabs` mod |
| `$.state` | The session ends, or the user runs `/clear`, `/resume`, or `/branch` | Values a drawing depends on that should survive a reload |
| `$.store` | Your mod deletes it, or no session reads or writes the store for [`cleanupPeriodDays`](/docs/en/settings-reference). In an Anthropic-hosted cloud session, values can be missing sooner. | Settings, history, anything the user expects to find next time |

`$.store` is a key-value store, saved as a JSON file of your plugin's own under `~/.claude/plugins/store/`. `$.store.get(key)` resolves to the value or `undefined`, and `$.store.set(key, value)` takes any JSON value.

### Handle missing `$.store` values in cloud sessions

In an Anthropic-hosted [cloud environment](/docs/en/cloud-environments), Claude Code saves `$.store` on the session's VM, so `$.store.get` resolves to `undefined` for a key your mod saved only on another machine or VM. Give each value a default, as in `(await $.store.get('count')) ?? 0`, to cover cases such as these:

* **A user starts a new cloud session**: it begins without the values that earlier local or cloud sessions saved
* **A user reopens a session after its VM was [reclaimed](/docs/en/claude-code-on-the-web)**: it runs on a fresh VM, without the values it saved itself

### Keep a value in `$.state`

`$.state` holds values for the length of a session, and it redraws for you. It's reactive state: a `ui.render` hook that reads a value subscribes to it, so Claude Code redraws that site each time you write the value, and you don't call `$.ui.invalidate`. A value in `$.state` also survives a reload of the module, which a variable doesn't.

To set it up, declare your values, point your manifest at the declaration, then define and use each value. The examples move the `count` from `hello-tabs` into `$.state`.

#### Declare the values

Declare the values in a type declaration file. The outer key is your plugin's name, and each entry under it is a value and its type. Save this as `hello-tabs/types/index.d.ts`:

```typescript hello-tabs/types/index.d.ts theme={null}
declare module 'claude-code' {
  interface PluginState {
    'hello-tabs': {
      tab: 'one' | 'two'
      count: number
    }
  }
}
```

#### Point the manifest at the declaration

To let `claude plugin validate` check your code against that file, add a `types` field to the manifest with its path:

```json hello-tabs/.claude-plugin/plugin.json theme={null}
{
  "name": "hello-tabs",
  "version": "0.1.0",
  "description": "Opens a pane with two tabs and a counter",
  "author": { "name": "Your Name" },
  "types": "./types/index.d.ts"
}
```

#### Define, read, and write a value

In your module, define each value with a default, read it while drawing, and write it from a callback. `atom` names a value and its default, `read` returns it, and `update` writes it. The three helpers call `$.state.get` and `$.state.set` for you:

```javascript theme={null}
import { atom, read, update } from 'claude-code'

// At the top of the module: name the value and give its default
const count = atom({ plugin: 'hello-tabs', key: 'count' }, 0)

// In the ui.render hook: read the value to draw it
const n = await read($, count)

// In a Button: write a new value from the old one
onPress: () => update($, count, (value) => value + 1)
```

Because the `ui.render` hook read `count`, Claude Code runs the hook again each time the button writes it.

These rules apply to the code:

* **Write `plugin` and `key` as string literals**: `claude plugin validate` reads them from your source
* **Hold the result of each `atom` call in a `const`**: if you declare `count` with `let`, validation fails with `takes a source the scan can read`
* **Declare every value in the type declaration file**: otherwise validation fails with `hello-tabs.count is not declared`
* **Write from a callback or another event's hook**: a `ui.render` hook can read state and can't write it, so write from `onPress`, `onSubmit`, or a hook for another event

#### Change `hello-tabs` to use `$.state`

To move `count` in `hello-tabs` into `$.state`, change every line that uses it:

* **At the top of the module**: add the `import` line, and replace `let count = 0` with the `atom` line
* **In the `ui.render` hook**: add the `read` line before `tabButton`, and draw `'Count: ' + n` in the `Text`
* **In the Add one button**: replace `onPress` with the one in Save from more than one session, which saves the count as well as writing it
* **In the `session.start` hook**: replace the two lines that read `saved` with the `loadCount` call from Load a saved value again after `/clear`

Keep `redraw` for the tab buttons, because `tab` is still a variable.

### Load a saved value again after `/clear`

If your mod copies a `$.store` value into `$.state` at the `session.start` event, copy the value again in a [`classic.SessionStart`](/docs/en/plugins/mods/events) hook. The `/clear`, `/resume`, and `/branch` commands reset the `$.state` value to its default and fire the `classic.SessionStart` event. If you skip the hook, your drawing shows the default, and a callback that saves the `$.state` value overwrites what you stored.

This code loads `count` from both hooks. It builds on the `$.state` version of `hello-tabs`, where `count` is an atom and `update` is imported. Put `loadCount` above `register`, and add the `loadCount` call to the `session.start` hook you already have. `classic.SessionStart` also fires at startup and after compaction, which doesn't reset `$.state`, so the filter on `source` keeps the hook to the three resets:

```javascript theme={null}
// Copy the saved count from $.store into $.state, or 0 if nothing is saved
async function loadCount($) {
  const saved = Number((await $.store.get('count')) ?? 0)
  await update($, count, () => saved)
}

// Runs before your first prompt, and again after a reload
on('session.start', async ($, e, next) => {
  await loadCount($)
  return next(e)
})

// Runs again after /clear, /resume, and /branch, which reports fork
on('classic.SessionStart', { source: ['clear', 'resume', 'fork'] }, async ($, e, next) => {
  await loadCount($)
  return next(e)
})
```

With both hooks in place, the pane shows the saved count after `/clear` and not `0`, and the next press of **Add one** adds to the saved count.

`loadCount` writes the stored value over the one in `$.state`, and `session.start` fires again each time the module reloads. To keep the store from falling behind, save on every change, as the **Add one** button does.

To check the reload without a session, [test the drawing after `/clear`](/docs/en/plugins/mods/test).

### Save from more than one session

Local sessions on your machine that run your mod share one `$.store`. A `get` followed by a `set` isn't atomic. When two sessions each read a value, change it, and write it back, they race, and the second write replaces the first.

To make a lost write less likely, do the following:

* **Give each item its own key**: a `set` changes only its own key, so sessions that write different keys don't overwrite each other
* **Read again right before you write**: for a value that several sessions change, `get` the key in the callback and build the new value from that, not from a copy you loaded at `session.start`. Another session's write is still lost if it lands between your `get` and your `set`.

This button adds one to whatever the store holds now, then updates the drawing:

```javascript theme={null}
onPress: async () => {
  // Read what the store holds now, which another session may have changed
  const saved = Number((await $.store.get('count')) ?? 0)
  // Save the new count, then show it
  await $.store.set('count', saved + 1)
  await update($, count, () => saved + 1)
}
```

If a second session has pressed its own button three times since this session started, this press shows and saves a count that includes those three.

## Next steps

* [React to events](/docs/en/plugins/mods/events): feed your drawing from tool calls and turns
* [Use the mods API](/docs/en/plugins/mods/api): feed your drawing from timers and model calls
* [Test a drawing](/docs/en/plugins/mods/test): press your buttons from a test, on more than one surface
* [Mods reference](/docs/en/plugins/mods/reference): where to look up a prop, which app draws each site, and the limits


Source: https://code.claude.com/docs/en/plugins/mods/gallery

# Interface gallery for mods

> See the interface elements a Claude Code mod can draw, such as text, buttons, fields, Markdown, code, and diffs, with sample code and terminal screenshots.

A mod draws its interface from elements: text, boxes, buttons, fields, and a few that format content for you. The samples here show the code that draws an element, and most come with a screenshot of the result in a terminal pane, so you can pick an element by how it looks.

To learn how drawing works, start with [Draw in the interface](/docs/en/plugins/mods/interface). For which apps draw each element, see [Build a tree from elements](/docs/en/plugins/mods/interface). The [type declarations](/docs/en/plugins/mods/reference) list every prop.

## Try a sample

The samples on this page are snippets, not whole mods. Each one is the code for one element and anything nested inside it.

To see a sample in your own terminal, create the small mod in these steps and paste the sample into it. The mod adds a `/gallery` command that opens a pane and draws the sample there. A [pane](/docs/en/plugins/mods/interface) is a sidebar beside the transcript in a wide fullscreen terminal, or a framed region above the prompt otherwise.

**1. Create the mod**

Create a directory named `gallery` with `.claude-plugin` and `hooks` directories inside it. [Create a mod](/docs/en/plugins/mods/create) explains the files.

Save the manifest as `gallery/.claude-plugin/plugin.json`:

```json gallery/.claude-plugin/plugin.json theme={null}
{
  "name": "gallery",
  "version": "0.1.0",
  "description": "Opens a pane that draws one sample",
  "author": { "name": "Your Name" }
}
```

Name your entry point in `gallery/hooks/hooks.json`:

```json gallery/hooks/hooks.json theme={null}
{
  "modules": ["./register.js"]
}
```

Save the code as `gallery/hooks/register.js`. It adds a `/gallery` command that opens a pane, and draws `Plain text` in that pane:

```javascript gallery/hooks/register.js theme={null}
// Stands in for your own callback in the samples that take one
const noop = () => {}
// The Select sample keeps its choice here
let picked = 'md'

// The Raster sample packs its cells with this function
const DEFAULT_COLOR = 0x01000000
function cellsOf(rows) {
  const numbers = rows.flat().flatMap(([char, color]) => [char.codePointAt(0), color, DEFAULT_COLOR])
  return new Uint8Array(Uint32Array.from(numbers).buffer).toBase64()
}

export function register(on) {
  on('session.start', async ($, e, next) => {
    await $.command.register({ name: 'gallery', description: 'Open the sample pane' })
    return next(e)
  })

  on('command.run', { command: 'gallery' }, async ($) => {
    await $.ui.open({ id: 'gallery', focus: true, closeOnEscape: true })
    return {}
  })

  on('ui.render', { component: 'Pane' }, async ($, e, next) => {
    if (e.requestId !== 'gallery') return next(e)
    const { Box, Text, Button, Input, Select, Link, Markdown, Code, Raster, Svg } = $.ui.resolve(e)
    // Replace the element after return with a sample
    return Text({ children: ['Plain text'] })
  })
}
```

**2. Run the mod**

In your shell, start Claude Code from the directory that holds `gallery`:

```bash theme={null}
claude --plugin-dir ./gallery
```

At the Claude Code prompt, run `/gallery`. A pane opens with `Plain text` in it.

**3. Swap in a sample**

Copy a sample from this page. In `register.js`, paste it over `Text({ children: ['Plain text'] })`, so that it follows the `return` keyword, and save the file. Run `/gallery` again to see the new sample.

## Pick an element

The samples are grouped by what you want to put on screen:

* **Show text**: `Text`, `Markdown`, and `Link`
* **Show code and changes**: `Code`
* **Arrange elements**: `Box`
* **Take input**: `Button`, `Input`, and `Select`
* **Draw pictures**: `Raster`, `Svg`, `Image`, and `Client`

## Show text

Three elements put words on screen: `Text` for your own styling, `Markdown` for content that's already formatted, and `Link` for a URL.

### `Text`

`Text` draws a string with the styles you give it. This sample shows plain text and eight styles, one on each line:

```javascript theme={null}
Box({
  flexDirection: 'column',
  children: [
    Text({ children: ['Plain text'] }),
    Text({ bold: true, children: ['bold'] }),
    Text({ italic: true, children: ['italic'] }),
    Text({ underline: true, children: ['underline'] }),
    Text({ strikethrough: true, children: ['strikethrough'] }),
    Text({ dimColor: true, children: ['dimColor'] }),
    Text({ inverse: true, children: ['inverse'] }),
    Text({ color: 'red', children: ["color: 'red'"] }),
    Text({ backgroundColor: 'blue', children: ["backgroundColor: 'blue'"] }),
  ],
})
```

`dimColor` draws the text in gray. `backgroundColor` fills only as wide as the text.

### `Markdown`

`Markdown` formats text the way Claude's replies are formatted. Pass the content in `text`, not in `children`:

```javascript theme={null}
Markdown({
  text: '## Release notes\n\nThis build has **two** fixes and one `flag`:\n\n- Faster start\n- Fewer prompts\n\n> Quoted text',
})
```

A heading draws in bold without its `#` marks. Inline code draws in color without its backticks. A quote draws in italics with a bar on its left.

### `Link`

`Link` draws a label followed by its URL:

```javascript theme={null}
Link({ href: 'https://code.claude.com/docs', label: 'Claude Code docs' })
```

The terminal draws the URL as text after the label. Whether a click opens it depends on the user's terminal.

## Show code and changes

`Code` draws source text with Claude Code's own syntax colors, or a diff. In the VS Code extension, `Code` shows its `source` as plain text, with none of the colors, line numbers, or diff shading in these screenshots.

### `Code`

Name the `language`, or pass a `path` for Claude Code to infer it from. With `startLine`, the lines are numbered from that number:

```javascript theme={null}
Code({
  language: 'javascript',
  startLine: 1,
  source: "const name = 'mods'\nconsole.log('hello ' + name)",
})
```

The colors come from the user's theme.

### `Code` as a diff

With `format: 'diff'`, `source` is one or more unified diff hunks:

```javascript theme={null}
Code({
  format: 'diff',
  source: '@@ -1,3 +1,3 @@\n # Mods\n-A mod is a plugin.\n+A mod is a plugin that runs code.\n Read on.',
})
```

Claude Code draws line numbers in place of the `@@` line. Where a removed line and an added line are alike, the words that changed get a stronger shade.

## Arrange elements

### `Box`

`Box` lays out what's inside it in a row or a column, and can draw a border. This sample puts a row of words above a bordered box:

```javascript theme={null}
Box({
  flexDirection: 'column',
  gap: 1,
  children: [
    Box({
      flexDirection: 'row',
      columnGap: 4,
      children: [Text({ children: ['a row'] }), Text({ children: ['of three'] }), Text({ children: ['items'] })],
    }),
    Box({
      borderStyle: 'round',
      paddingX: 1,
      children: [Text({ children: ["borderStyle: 'round'"] })],
    }),
  ],
})
```

The border stretches to the width of the pane.

## Take input

`Button`, `Input`, and `Select` are controls: the user moves between them with Tab and uses the one that has the focus. [Keyboard focus and hotkeys](/docs/en/plugins/mods/interface) covers which keys reach them.

Open a pane with `focus: true` to request keyboard focus for it. Typed letters reach an `Input` once it has the focus. To choose which field has the focus when the pane opens, see [Set a hotkey and the first focus](/docs/en/plugins/mods/interface).

### `Button`

A button runs `onPress`. This sample shows the default form, a `plain` button with a hotkey, and a dim one:

```javascript theme={null}
Box({
  flexDirection: 'column',
  children: [
    Button({ key: 'save', label: 'Save', onPress: noop }),
    Button({ key: 'next', label: 'Next', hotkey: 'n', plain: true, onPress: noop }),
    Button({ key: 'skip', label: 'Skip', dimColor: true, onPress: noop }),
  ],
})
```

A button that has the focus draws in inverse video. Here the user has pressed Tab twice:

### `Input`

An `Input` is a text field that holds one line by default and runs `onSubmit` when the user presses Enter:

```javascript theme={null}
Input({
  key: 'title',
  label: 'Title',
  placeholder: 'Type a title and press Enter',
  value: '',
  submitLabel: 'save',
  onSubmit: noop,
})
```

Without the focus, the field shows its label and its placeholder:

With the focus, the label turns bold, a cursor appears, and the `submitLabel` shows after `⏎`:

Typing replaces the placeholder:

Set `rows` to 2 or more for a field that holds several lines, such as a note or a commit message:

```javascript theme={null}
Input({
  key: 'note',
  label: 'Note',
  placeholder: 'Write a note',
  rows: 4,
  onSubmit: noop,
})
```

The terminal and the Desktop app draw the rows. In the VS Code extension, the field holds one line. `rows` requires Claude Code v2.1.301 or later. On earlier versions the field holds one line.

The field takes up the number of rows you set, up to the height of the pane or band it's drawn in. While the field has focus, longer text scrolls inside it.

* In the terminal, Enter still submits. There, the user starts a new line by typing a backslash and then pressing Enter, or by pressing Shift+Enter where [the terminal emulator supports it](/docs/en/terminal-config). Those are the same keys as in the prompt.
* In the terminal, Up and Down move between the field's rows. From its first and last row they move to the control before or after.
* `onSubmit` and `onInput` receive the whole text with its lines joined by `\n`.

### `Select`

A `Select` lets the user pick one of several options, and runs `onSelect` with the option's `value`:

```javascript theme={null}
Select({
  key: 'format',
  label: 'Format',
  value: picked,
  options: [
    { value: 'md', label: 'Markdown' },
    { value: 'html', label: 'HTML' },
    { value: 'txt', label: 'Plain text' },
  ],
  onSelect: (value) => {
    picked = value
  },
})
```

Closed, it shows its label and the current option:

Open, it lists its options and marks one:

After the user picks an option, the list closes:

## Draw pictures

### `Raster`

A `Raster` is a grid of colored character cells, for a heat map, a sparkline, or a game board. The terminal draws it. This sample uses the `cellsOf` function in the starter module, which packs the cells into the string a `Raster` takes. [Draw a grid of colored cells](/docs/en/plugins/mods/interface) explains it:

```javascript theme={null}
Raster({
  key: 'grid',
  columns: 3,
  rows: 2,
  cells: cellsOf([
    [['█', 0x2e7d32], ['█', 0xf9a825], ['█', 0xc62828]],
    [['█', 0x2e7d32], ['█', 0x2e7d32], ['█', 0xf9a825]],
  ]),
})
```

A `Raster` rounds each color to a smaller palette, so `0x2e7d32` draws as `#337733`.

### `Svg`

An `Svg` draws an SVG document in the Desktop app and the VS Code extension:

```javascript theme={null}
Svg({
  alt: 'Three bars of rising height',
  width: 120,
  height: 60,
  source:
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 60"><rect x="10" y="40" width="20" height="20" fill="#2e7d32"/><rect x="50" y="25" width="20" height="35" fill="#f9a825"/><rect x="90" y="5" width="20" height="55" fill="#c62828"/></svg>',
})
```

In the terminal, a pane that returns only an `Svg` opens empty. To draw something else there, check [`e.surface`](/docs/en/plugins/mods/interface) and return a different tree.

### `Image` and `Client`

`Image` draws a PNG or raw pixels in the terminal and the Desktop app. `Client` is a region that a second file of yours draws, for animation and pointer input. The [type declarations](/docs/en/plugins/mods/reference) list their props.

An `Image` draws as a picture in these terminals:

* kitty 0.28 or later
* Ghostty
* iTerm2 3.5 or later. Drawing in iTerm2 requires Claude Code v2.1.305 or later.

In any other terminal, the user sees the `Image`'s `alt` text, dimmed, in place of the picture. Write `alt` text that stands on its own, because it also shows in these cases, among others:

* **GNU screen**: a session running inside screen, in any terminal.
* **tmux**: a session running inside tmux that misses a requirement for drawing inside tmux (section: Draw an Image inside tmux).
* **Background sessions**: every [background session](/docs/en/agent-view), whatever terminal it's attached from.
* **iTerm2 outside fullscreen rendering**: in iTerm2 the picture draws only under [fullscreen rendering](/docs/en/fullscreen), and not while [`CLAUDE_CODE_ALT_SCREEN_FULL_REPAINT`](/docs/en/env-vars) is set to `1`. To see the picture, run `/tui fullscreen` at the Claude Code prompt and leave that variable unset.
* **A file path source in iTerm2, tmux, or the Desktop app**: an `Image` with a path in `source.file` shows the `alt` text. To show the picture there, pass it as base64 in `source.png` or `source.rgba`.

If your mod's users see the dimmed text in a terminal that draws kitty graphics protocol images with Unicode placeholders, they can set [`CLAUDE_CODE_FORCE_TERMINAL_IMAGES`](/docs/en/env-vars) to `1`. They shouldn't set it inside GNU screen, inside tmux older than 3.3, in a tmux popup, or with tmux's `allow-passthrough` off. There they see no picture and a box in place of the `alt` text.

#### Draw an `Image` inside tmux

If an `Image` shows its `alt` text inside tmux, check these requirements along with the other `alt` text cases (section: Image and Client) such as a background session:

* Claude Code v2.1.310 or later
* tmux 3.3 or later
* Claude Code runs in a tmux pane, not a tmux popup
* tmux runs inside kitty 0.28 or later, Ghostty, or iTerm2 3.5 or later
* The tmux options `focus-events` and `allow-passthrough` are `on`. Inside kitty or Ghostty, `allow-passthrough` can also be `all`.
* Inside iTerm2, tmux runs [without `-CC`](/docs/en/fullscreen), [fullscreen rendering](/docs/en/fullscreen) is on, and `CLAUDE_CODE_ALT_SCREEN_FULL_REPAINT` is unset.
* Inside iTerm2, the tmux window is no bigger than the iTerm2 window. To check, run `tmux display-message -p '#{window_bigger}'` in that tmux window. If it prints `1`, make the tmux window fit, then restart Claude Code.
* The mod's author passes the picture as `png` or `rgba` bytes, not as a `file` path. If you use a mod you didn't write and the other requirements hold, ask its author to check this one.

For each tmux option that isn't already set as required, run its command in your shell:

```bash theme={null}
tmux set -g allow-passthrough on
tmux set -g focus-events on
```

Then detach from tmux, attach again, and restart Claude Code. Restart it again whenever you attach tmux from a different terminal. To keep both options across tmux server restarts, [add both lines to `~/.tmux.conf`](/docs/en/terminal-config) too.

## See where a mod can draw

The samples all draw in a pane. A mod can also draw in other places, and call Claude Code to show something for it:

* **Pane and band**: [Pick where to draw](/docs/en/plugins/mods/interface)
* **Claude Code's own rows, such as the spinner**: [Change what Claude Code already draws](/docs/en/plugins/mods/interface)
* **Toast, status line, and log line**: [Show something without starting a turn](/docs/en/plugins/mods/api)
* **Question dialog**: [Hold a tool call until the user decides](/docs/en/plugins/mods/events)

## Next steps

* [Draw in the interface](/docs/en/plugins/mods/interface): build a pane with tabs, step by step
* [Test a drawing](/docs/en/plugins/mods/test): press your buttons from a test
* [Elements reference](/docs/en/plugins/mods/reference): border styles and the props the VS Code extension ignores


Source: https://code.claude.com/docs/en/plugins/mods/events

# React to events with a mod

> Handle Claude Code events from a mod: observe, rewrite, or answer tool calls, prompts, and turns, filter which events a hook handles, and plan for other mods.

A hook is an event handler, a function that Claude Code runs when a named event happens. Events include tool calls, submitted prompts, model requests, and the start or end of a session. Register a hook with the [`on(eventName, handler)`](/docs/en/plugins/mods/reference) function.

Build your [first mod](/docs/en/plugins/mods/create) before you start here. For every event and its exact fields, see the [type declarations](/docs/en/plugins/mods/reference).

## How a hook handles an event

A hook sits between an event and what Claude Code would do about it, so it can observe the event, rewrite it, or answer it itself. It receives three arguments: the [mods API](/docs/en/plugins/mods/api) as `$`, the event as `e`, and the next handler as `next`. The handlers for an event form a middleware chain. `next(e)` calls the next handler, which is another mod's hook or, at the end of the chain, Claude Code's own behavior, and it resolves to the result. What your hook does with `next` decides which of the three it does.

### Observe an event

To observe an event without changing it, do your work and return `next(e)`. This hook logs each tool Claude is about to use:

```javascript theme={null}
on('tool.call', async ($, e, next) => {
  // Runs before the tool does
  $.ui.log('Claude is about to use ' + e.tool)
  // Pass the event on unchanged
  return next(e)
})
```

Before each tool runs, a dim line such as `my-mod: Claude is about to use Bash` appears in the transcript, where `my-mod` is your plugin's name.

To act after the event, `await next(e)`, do your work, and return the result. This hook logs each tool after it has run:

```javascript theme={null}
on('tool.call', async ($, e, next) => {
  // Let the tool run, and wait for its result
  const result = await next(e)
  // Runs after the tool does
  $.ui.log(e.tool + ' finished')
  // Give the result back unchanged
  return result
})
```

The line now appears after each tool finishes. Claude reads the same result either way, because the hook returns what `next(e)` resolved to.

### Rewrite an event

To change what Claude Code acts on, call `next` with a modified copy of the event.

This hook trims a prompt before it's sent:

```javascript theme={null}
on('prompt.submit', async ($, e, next) => {
  // Pass on a copy of the event with its text changed
  return next({ ...e, text: e.text.trim() })
})
```

For a prompt typed as plain text, later handlers and Claude receive the trimmed prompt.

### Answer an event

To handle an event yourself, return a result without calling `next`. That short-circuits the chain, so later mods and Claude Code's own behavior don't run. This hook refuses every Bash command:

```javascript theme={null}
on('tool.call', { tool: 'Bash' }, async () => {
  // No call to next, so the command never runs
  return { deny: 'Bash is turned off in this project. Use the file tools.' }
})
```

When Claude tries a Bash command, the command doesn't run, and Claude reads the `deny` text as the tool's result. Each event has its own result shape, which the [type declarations](/docs/en/plugins/mods/reference) list.

### Filter which events a hook handles

To run a hook for some events only, pass a filter as the second argument to `on`. Claude Code calls the filter a matcher. It's an object whose fields are compared with the event's, and the hook runs only when every field matches. A field can be a value, an array of allowed values, or a regular expression.

Each line in this example registers the same function, `hook`, for a narrower set of tool calls:

```javascript theme={null}
// A string matches one value: Bash calls only
on('tool.call', { tool: 'Bash' }, hook)
// An array matches any value in it: Edit calls and Write calls
on('tool.call', { tool: ['Edit', 'Write'] }, hook)
// A regular expression matches by pattern: every tool of one MCP server
on('tool.call', { tool: /^mcp__github__/ }, hook)
```

`hook` runs once for a Bash, Edit, or Write call, and once for a call to a tool whose name starts with `mcp__github__`. A call to any other tool, such as Read, matches none of the three, so `hook` doesn't run for it.

The event name can be a wildcard. `'classic.*'` matches every settings hook event. `'*'` matches most events, but not the [telemetry events](/docs/en/plugins/mods/reference), which take their own name and a `{ to: 'collector' }` filter.

Register each event once per matcher. If you call `on` twice for `session.start` with no matcher, the module fails to load with `on("session.start") is registered twice without a matcher`. Put everything your mod does at session start in one hook.

#### Hook other mods' drawings and controls

To hook another mod's controls, panes, or row above the prompt, pass a matcher with `plugin`. Use the mod's name without its marketplace, as in `{ plugin: 'other-mod' }`, or `{ plugin: '*' }` for every mod. Without `plugin`, a hook on `ui.press`, `ui.input`, `ui.select`, or `ui.focus` doesn't run for other mods' controls, and a `ui.render` hook skips their panes and their rows above the prompt.

A hook on a wildcard with no matcher, such as `on('*', hook)` or `on('ui.*', hook)`, still runs for every mod. A wildcard with a matcher needs `plugin` too.

> [!NOTE]
>
> `{ plugin: '*' }` requires Claude Code v2.1.323 or later. Before v2.1.323, a hook with no `plugin` ran for every mod, and a hook with `{ plugin: '*' }` didn't run. To match every mod on both versions, use `{ plugin: /./ }` on `ui.press`, `ui.input`, and `ui.select`. For `ui.focus` and `ui.render`, use `on('ui.*', hook)` and check the event's name in `next.event`, as in `if (next.event !== 'ui.focus') return next(e)`.

## Hook what Claude is doing

Handle these events to see or change a tool call, a prompt, a turn, or a settings read as it happens. For every event and what a hook can return, see the [type declarations](/docs/en/plugins/mods/reference).

### Guard or change a tool call

A `tool.call` hook sees each tool Claude is about to use, so it can refuse the call, change its arguments, or let it through. `tool.call` fires when Claude Code is about to run a tool, including calls a subagent makes and calls to MCP tools. `e.tool` is the tool's name and the tool's arguments are fields of `e`, such as `e.command` for Bash. When you call `next(e)`, Claude Code runs the permission check and then the tool.

To block a shell command, list both the Bash tool and the [Monitor tool](/docs/en/tools-reference) in your hook's matcher (section: Filter which events a hook handles), because Claude can run shell commands with either one. If anyone runs your mod on Windows or with the [PowerShell tool](/docs/en/tools-reference) turned on, add `'PowerShell'` to the matcher too.

This hook refuses a Bash or Monitor call that runs `git push --force`, but it misses other spellings such as `git push -f`:

```javascript theme={null}
// The matcher limits the hook to Bash and Monitor calls
on('tool.call', { tool: ['Bash', 'Monitor'] }, async ($, e, next) => {
  // e.command is the shell command. A Monitor call that watches a WebSocket has none, so fall back to ''
  if (/git push .*--force/.test(e.command ?? '')) {
    // Returning without calling next answers the event, so the command never runs
    return { deny: 'Force pushes are not allowed in this repository. Push to a new branch instead.' }
  }
  // Every other call goes on to the permission check and then to the tool
  return next(e)
})
```

When Claude tries `git push --force`, the command doesn't run and no permission prompt appears, because the hook never calls `next`. Claude reads the `deny` text as the tool's result, so write it as an instruction Claude can act on. Every other Bash command runs as it would without the mod.

If this hook throws or times out, Claude Code skips it and the command goes on as it would without the mod. To refuse the command instead, add a `.catch` handler (section: Handle a hook that fails) to the hook.

To act after a tool has run, `await next(e)`, do your work, and return what `next` gave you. This hook logs each `.mdx` file Claude changes, with [`$.ui.log`](/docs/en/plugins/mods/api), which adds a dim line to the transcript that Claude doesn't read:

```javascript theme={null}
on('tool.call', { tool: ['Edit', 'Write'] }, async ($, e, next) => {
  // Wait for the permission check and the tool, and keep what they produced
  const result = await next(e)
  // A refused or failed call has deny or isError set
  const changed = !result.deny && !result.isError
  if (changed && e.file_path.endsWith('.mdx')) $.ui.log('Claude changed ' + e.file_path)
  // Return the result as it came, so Claude reads what the tool returned
  return result
})
```

After Claude edits or writes an `.mdx` file, a dim line in the transcript names the file. Nothing is logged for another kind of file, or for a call that was refused or failed. Claude's view of the call doesn't change, because the hook returns the result it received.

Your hook can also change a call, retry it, answer it itself, or withhold its result:

* **Change the call**: pass changed arguments to `next`.
* **Retry the call**: call `next(e)` again. A hook that sees `isError` on the first result can run the tool a second time and return that result.
* **Answer the call yourself**: return an object with a `result` field, without calling `next`, and for a built-in tool, give `result` the shape that tool's own result has in [the types for your build](/docs/en/plugins/mods/create). No permission prompt appears and the tool doesn't run, so the result you return is all Claude learns about what happened.
* **Withhold the result from Claude**: return `{ deny: reason }` after `await next(e)`. Claude reads your reason in place of what `next` returned. When the tool ran, the deny keeps its result from Claude and undoes nothing the tool did. When the tool ran and succeeded, the reason follows a note such as `Bash ran, and a plugin withheld its result:`.

Hooks in [managed settings](/docs/en/server-managed-settings) run before any mod's `tool.call` hook. When a managed hook blocks the call, no mod's `tool.call` hook runs for that call.

#### Hold a tool call until the user decides

To ask the user a question before a tool runs, call the `$.ui.ask` method in a `tool.call` hook and wait for the answer.

The hook in this example asks the user before Claude runs one of these commands with the Bash or Monitor tool (section: Guard or change a tool call):

* `rm -r` and `rm -rf`
* `git reset --hard`
* `git push` with `--force`

The hook finds these commands with the `RISKY` pattern, which misses other spellings such as `git push -f`:

```javascript theme={null}
const RISKY = /\brm\s+-rf?\b|\bgit\s+reset\s+--hard\b|\bgit\s+push\b.*--force/

export function register(on) {
  on('tool.call', { tool: ['Bash', 'Monitor'] }, async ($, e, next) => {
    // Let every other command through without a question
    if (!RISKY.test(e.command ?? '')) return next(e)
    // Start from the safe answer, so a question nobody answers refuses the command
    let answer = 'Refuse'
    try {
      // The tool call waits here until the user picks one of the two labels
      answer = await $.ui.ask('Run this command? ' + e.command, ['Run it', 'Refuse'])
    } catch {
      // The user dismissed the question, or this is a claude -p run with nobody to ask
    }
    if (answer !== 'Run it') {
      // Answer without calling next, so the command doesn't run
      return { deny: 'The user declined this command. Ask before trying a different approach.' }
    }
    return next(e)
  })
}
```

When Claude tries a command such as `rm -rf build`, the question appears with the command in it, and the command waits for the answer:

* **The user picks Run it**: the hook calls `next(e)`, and the usual permission check still runs after it
* **The user picks Refuse**: the command doesn't run, and Claude reads the `deny` text
* **The user types an answer**: `$.ui.ask` resolves to the typed text. The hook compares it with `Run it`, so any other text refuses the command.
* **Nobody answers**: `$.ui.ask` rejects in a `claude -p` run or when the user dismisses the question, so the `catch` block leaves the answer at `Refuse`

Keep the wait inside `$.ui.ask`, because that time doesn't count against the hook's [time limit](/docs/en/plugins/mods/reference). Time spent awaiting a promise of your own does count.

Claude Code skips a hook that times out, so the held command would run. To refuse it instead, chain a `.catch` handler (section: Handle a hook that fails) onto the registration that `on` returns. That handler is separate from the `catch` block inside the hook.

#### Approve or refuse a tool call before the user is asked

To decide whether a tool call may run, handle `tool.check`, the event where Claude Code makes that decision.

For a fixed command or path, use a [permission rule](/docs/en/permissions) such as `Bash(npm test)`, which takes no code. Handle `tool.check` when the decision depends on what's true at that moment, such as the current Git branch or a value another hook recorded.

* **What to return**: to decide the call yourself, return an object of your own, such as `{ decision: 'allow' }` or `{ decision: 'deny', reason }`. To leave the decision alone, return what `await next(e)` gives you.
* **What `await next(e)` gives you**: Claude Code's own decision, as an object whose `decision` is `allow`, `ask`, or `deny`. No permission prompt appears while `next(e)` runs.
* **Arguments**: `e.input` holds the tool's arguments, such as `command` for Bash
* **When `tool.check` fires**: after the [`PreToolUse` hooks](/docs/en/hooks) run, and before the permission prompt, [auto mode](/docs/en/permission-modes)'s classifier, or a [`PermissionRequest`](/docs/en/hooks) hook

This hook refuses a Bash or Monitor (section: Guard or change a tool call) call that runs `git push` while the current branch is `main`:

```javascript theme={null}
on('tool.check', { tool: ['Bash', 'Monitor'] }, async ($, e, next) => {
  // Claude Code's own decision
  const decided = await next(e)
  if (!e.input.command?.includes('git push')) return decided
  const branch = await $.process.run(['git', 'branch', '--show-current'])
  if (branch.stdout.trim() !== 'main') return decided
  return { decision: 'deny', reason: 'Push from a branch other than main' }
})
```

The hook denies `git push` on `main` and passes every other call through:

* **On `main`**: the hook returns `deny`, even when a rule allows `git push`
* **On another branch, and for other commands**: the call gets the decision it would get without the mod
* **The hook throws or times out**: the call also gets the decision it would get without the mod. To refuse the call instead, add a `.catch` handler (section: Handle a hook that fails) that returns `{ decision: 'deny', reason: 'the reason' }`.

The hook matches the text of the command, so treat it as a reminder for Claude. To block pushes to `main` for everyone, protect the branch on your Git host.

> [!NOTE]
>
> A `tool.check` hook can also return `allow` or `ask`. In [plan mode](/docs/en/permissions), for a call that isn't read-only, such as a file edit, your hook can tighten the decision `next(e)` returns but can't loosen it. For the permission rules and `PreToolUse` hook decisions your hook's `allow` can't replace, see [Extend permissions with hooks](/docs/en/permissions).

#### Check whether a tool call is read-only

In a `tool.check` (section: Approve or refuse a tool call before the user is asked) hook, `e.isReadOnly` is `true` when the tool reports the call as read-only. Otherwise the field is absent, not `false`. `e.isReadOnly` requires Claude Code v2.1.304 or later.

Some tools, such as Read, Grep, Glob, and WebSearch, report every call as read-only. Bash and MCP tools report a call as read-only in these cases:

* **Bash**: the command passes Claude Code's built-in [read-only command check](/docs/en/permissions)
* **An MCP tool**: the server sets the tool's `readOnlyHint` annotation to `true`

The value is the tool's own report, so don't approve a call on this field alone. For example, WebFetch and Agent calls report as read-only, though [WebFetch](/docs/en/tools-reference) requests a URL and [Agent](/docs/en/tools-reference) starts a subagent that runs tools of its own.

This hook returns an `ask` for every `mcp__github__` call that isn't read-only and wasn't already denied:

```javascript theme={null}
on('tool.check', { tool: /^mcp__github__/ }, async ($, e, next) => {
  const decided = await next(e)
  // Read-only calls and denied calls pass through unchanged
  if (e.isReadOnly || decided.decision === 'deny') return decided
  return { decision: 'ask', reason: 'This tool can change the GitHub repository' }
})
```

#### Filter a `tool.check` hook by whether the call is read-only

To limit which calls your hook handles by `e.isReadOnly` (section: Check whether a tool call is read-only), use the matcher (section: Filter which events a hook handles) for read-only calls and the hook body for the rest:

* **Read-only calls only**: add `isReadOnly: true` to the matcher, as in `on('tool.check', { tool: 'Bash', isReadOnly: true }, hook)`
* **Calls that aren't read-only**: test `e.isReadOnly` in the hook body, as the `mcp__github__` example (section: Check whether a tool call is read-only) does. If you put `isReadOnly: false` in a matcher, your hook never runs.

### Rewrite or add to a prompt

To rewrite a prompt or add to it, handle `prompt.submit`, read the prompt from `e.text`, and return a value from this table:

| To do this | Return this |
| :- | :- |
| Rewrite a prompt typed as plain text. The transcript and your [prompt history](/docs/en/interactive-mode) show the new text. | `next({ ...e, text: newText })` |
| Add text only Claude reads | `next({ ...e, context: [...(e.context ?? []), extraText] })` |
| Stop the prompt from being sent | `{ drop: 'the reason' }` |

This hook adds the current branch name for Claude when a prompt mentions a pull request:

```javascript theme={null}
on('prompt.submit', async ($, e, next) => {
  // Pass on a prompt that doesn't mention a pull request as it is
  if (!/\bPR\b|pull request/i.test(e.text)) return next(e)
  const git = await $.process.run(['git', 'branch', '--show-current'])
  // Outside a git repository the command fails, so there's no branch to add
  if (git.exitCode !== 0) return next(e)
  // Keep any context an earlier hook added, and add one more line for Claude
  return next({ ...e, context: [...(e.context ?? []), 'Current branch: ' + git.stdout.trim()] })
})
```

When you send a prompt such as `open a PR for this change`, your message looks the same in the transcript, and Claude also reads a line such as `Current branch: feature/auth`.

#### Stop a prompt

To stop a prompt, return `{ drop: 'the reason' }` from your `prompt.submit` hook without calling `next`. The user gets the text back in the prompt input and sees `Prompt dropped by a hook:` followed by your reason.

Some prompts still go through, for example:

* **Late drop**: if you return `drop` after `next(e)` has let the prompt through, the hook fails (section: Handle a hook that fails) with a message that includes `a drop after its next() was answered`. Decide whether to drop before you call `next`.
* **Failed hook**: if your hook throws or times out before it calls `next`, Claude Code skips the hook. To stop the prompt instead, add a `.catch` handler (section: Handle a hook that fails).
* **Forked skill**: your hook doesn't run for the `/command` of a [skill with `context: fork`](/docs/en/skills). To stop the command, return `{ text: 'the reason' }` from a [`command.run`](/docs/en/plugins/mods/api) hook without calling `next`.

#### Change command arguments

To change a `/command`'s arguments, return `next({ ...e, args: newArgs })` from a [`command.run`](/docs/en/plugins/mods/api) hook.

Then, in any `prompt.submit` hook that rewrites `text`, skip the rewrite for commands, when `e.command` is set. `e.command` requires Claude Code v2.1.299 or later.

#### Change system prompt, context, or skill text

[Other events](/docs/en/plugins/mods/reference) cover the rest of what Claude reads: `prompt.section` for each section of the system prompt, `prompt.context` for the context sent with the first message, and `skill.prompt` for a skill's text. To change a section after a conversation has started, see [Send a changed system prompt section or tool description](/docs/en/plugins/mods/reference).

In a `skill.prompt` hook, you can also read which plugin or file the skill came from, in `e.pluginName` and `e.path`. Those fields require Claude Code v2.1.299 or later.

### Follow a turn

A turn is everything Claude does in answer to one prompt. Handle `turn.start`, `turn.step`, and `turn.complete` to follow one:

| Event | When it fires | What a hook can do |
| :- | :- | :- |
| `turn.start` | A turn begins. A subagent's turn fires it with `e.agentId` set, which requires Claude Code v2.1.299 or later. | Observe. `e.turnId` identifies the turn in the other two events. |
| `turn.step` | Claude Code is about to send one request to the model. A turn with tool calls has several. `e.agentId` is set for a subagent's request. | Read each request's token usage, send it to a different model with `next({ ...e, model })`, or answer without calling the model |
| `turn.complete` | The turn ended, including a turn the user interrupted, where `e.isAborted` is `true`. `e.reason` is `answer`, `aborted`, `refusal`, or `error`. `e.answer` is Claude's final text, `e.durationMs` how long it took, and `e.usage` the turn's token totals. A subagent's turn fires it with `e.agentId` set. | Observe. In the main conversation, return an object with a `text` field, such as `{ text: 'Done in 12 seconds' }`, to show a line under the answer. |

Write a `turn.step` hook as an async generator, because the event streams. `yield* next(e)` forwards the response as it streams and evaluates to the finished result. This hook logs how much of each request the Claude API served from the [prompt cache](/docs/en/prompt-caching):

```javascript theme={null}
// function* makes the hook a generator, which can pass the response on piece by piece
on('turn.step', async function* ($, e, next) {
  // Send the request, forward each piece as it arrives, and keep the finished result
  const result = yield* next(e)
  // Skip a result that reports no token counts
  if (result.usage) {
    $.ui.log('cache read ' + result.usage.cache_read_input_tokens + ' · wrote ' + result.usage.cache_creation_input_tokens)
  }
  // Return the result unchanged, so the turn continues as usual
  return result
})
```

Claude's response streams to the screen as it does without the mod. After each request finishes, a dim line in the transcript gives the number of tokens read from the cache and the number written to it. A turn with tool calls has several requests, so it adds several lines.

`result.usage` holds the token counts the Claude API reports for a request, plus the `model` that answered: `input_tokens`, `output_tokens`, `cache_read_input_tokens`, and `cache_creation_input_tokens`. The hook runs for subagents' requests too, so check `e.agentId` when you want only the main conversation.

To see the tool calls that the API ran itself during the request, such as calls to the [advisor tool](/docs/en/advisor), read `result.serverToolUses`. Claude Code doesn't run these calls, so no `tool.call` or `tool.check` hook fires for them. The field is absent when the response has no such calls, and it requires Claude Code v2.1.290 or later.

#### Send a request to a different model

If a `turn.step` request fails with a model error when `model` is an alias such as `haiku`, update to Claude Code v2.1.309 or later, or use a full model id. Before v2.1.309, an alias went out as written.

To send a request to a different model, pass `next` the event with `model` changed, as in `yield* next({ ...e, model: 'haiku' })`.

### Change or refuse a settings read

Use a `settings.read` hook to change or refuse a settings read, either a mod's or Claude Code's own:

* **A mod's read**: a mod calls [`$.settings.read`](/docs/en/plugins/mods/api).
* **Claude Code's own read**: your hook first runs when Claude Code merges the session's settings, after the session's mods have loaded. Your hook runs again when settings or loaded plugins change.

Check which mods get this event and your Claude Code version:

* **The built-in guard**: where the [built-in guard](/docs/en/plugins/mods/admin) loads, it can skip this hook in a mod you install or load with `--plugin-dir`. To check, search the [debug log](/docs/en/plugins/mods/troubleshoot) for `settings.read bypassed by cc-plugin-sec-default`. If a line with that text names your mod, ask your organization's administrator to [install the mod as one of the organization's mods](/docs/en/plugins/mods/admin).
* **The version**: the event firing on Claude Code's own read, and the `e.layers` field, require Claude Code v2.1.304 or later.

#### What a `settings.read` hook receives

| Field | Type | What it holds |
| :- | :- | :- |
| `e.layers` | array | One `{ source, settings }` object for each source in use that holds settings, lowest [precedence](/docs/en/settings) first: `plugin`, `user`, `project`, `local`, `flag`, `policy`. Empty in `claude plugin test`. |
| `e.source` | string | The one source a mod asked for, as in `$.settings.read({ source: 'policy' })`. `e.layers` then holds that layer alone. Absent on Claude Code's own read and on any other read of the merged settings. |

In `e.layers`, `plugin` holds settings that enabled plugins supply, and is a layer name only, not a `source` you can pass to `$.settings.read`. `flag` holds the settings passed with `--settings`, and `policy` holds managed settings.

#### Tell Claude Code's own read from a mod's read

Check [`next.origin`](/docs/en/plugins/mods/reference):

* **Claude Code's own read**: `{ plugin: 'engine', tier: 'core' }`
* **A mod's read**: `plugin` is the calling mod's name

#### What a `settings.read` hook can return

Return `next(e)`'s result unchanged to leave the read as it is, or return one of these:

| Return | On Claude Code's own read | On a mod's read |
| :- | :- | :- |
| `{ value }` | For each key changed, you replace its whole value in the session's merged settings, if yours [fits the key's schema](/docs/en/plugins/mods/troubleshoot) | That mod's call resolves to your `value`, or to the `key` it asked for taken from your `value`, so return a whole object and not an array |
| `{ deny: reason }` | The session keeps the settings as they were merged before any hook answered, and the [debug log records your `reason`](/docs/en/plugins/mods/troubleshoot) | That mod's call rejects with `<calling mod>: $.settings.read: <reason>` |

On Claude Code's own read, build your `{ value }` from `next(e)`'s `value`, since a key you leave out is unset. Where Claude Code reads a key such as `env` from each source separately, changing it in your `value` [has no effect](/docs/en/plugins/mods/troubleshoot).

#### What `next(e)` gives a `settings.read` hook

`next(e)` resolves to `{ value }` or to `{ deny }`:

* **`{ value }`**: `value` is the merged settings, or one source's settings when `e.source` is set. If a hook that runs after yours (section: The order mods run in) returned a `{ value }` of its own, you get that hook's `value` instead.
* **`{ deny }`**: a hook that runs after yours refused the read. Return that `{ deny }` unchanged.

#### Change one setting from a `settings.read` hook

First check which mods get this event, and from which version.

To change one key, spread the `value` from [`next(e)`](/docs/en/plugins/mods/reference) and set that key, as this hook does with [`spinnerTipsEnabled`](/docs/en/settings-reference). The hook doesn't check `next.origin`, so the hook changes the key on Claude Code's own read and on a mod's merged read alike:

```javascript theme={null}
on('settings.read', async ($, e, next) => {
  const read = await next(e)
  // Pass through a read of one source, so that only the merged settings change.
  // Pass through a { deny } from a later hook too: it has no value.
  if (e.source || !read.value) return read
  // Keep every other key and change this one
  return { value: { ...read.value, spinnerTipsEnabled: false } }
})
```

On Claude Code's own read, if your hook returns a value outside the key's schema, such as a string, that key alone keeps the value merged before any hook answered. The debug log then says [`the answer for <key> is no value the key can hold`](/docs/en/plugins/mods/troubleshoot). If your value fits and the key still doesn't change, see [why a key doesn't take effect](/docs/en/plugins/mods/troubleshoot).

### Handle the settings hook events

To handle a [settings hook event](/docs/en/hooks), add the `classic.` prefix to its name, as in `classic.Stop`. Where the [built-in guard](/docs/en/plugins/mods/admin) loads, [a hook on these events in a mod you install doesn't run](/docs/en/plugins/mods/admin).

On `classic.PreToolUse`, `e` describes only the tool call: the tool's name in `e.tool` and a built-in tool's arguments as fields, such as `e.command` for Bash. On other events, `e` has the fields their settings hooks read from stdin.

This hook uses `Stop`, which fires when Claude finishes responding, to log where the session's transcript is saved:

```javascript theme={null}
on('classic.Stop', async ($, e, next) => {
  // e has the same fields a Stop hook in a settings file reads from stdin
  $.ui.log('Transcript saved at ' + e.transcript_path)
  // Pass the event on, so Stop hooks in your settings files still run
  return next(e)
})
```

Each time Claude finishes responding, a dim line in the transcript gives the path of the transcript file. The hook returns `next(e)`, so it observes the event and changes nothing about how the turn ends.

## Run alongside other mods

Several mods can handle the same event, and any one of them can fail. If your mod blocks tool calls, check its position in the chain and what happens when its hook fails.

### The order mods run in

Hooks on the same event form one middleware chain. Each mod's `next` calls the following mod's hook, and the last `next` reaches Claude Code's own behavior. The first mod is outermost: it sees the event before the others and the result after them, and it decides whether the others run at all. A later mod can't stop an earlier one from seeing an event.

Claude Code orders the chain by where each mod comes from:

1. The built-in guard `sec-default@builtin` [when it loads](/docs/en/plugins/mods/admin), mods your organization lists in the [`prependPlugins`](/docs/en/plugins/mods/admin) setting, and then any other mod that counts as your organization's and isn't in the `appendPlugins` setting
2. Mods you install
3. Mods your organization lists in `appendPlugins`
4. Other mods built into Claude Code

Among the mods you install, a mod runs before the mods it lists under `dependencies` in its manifest. Within one module, hooks run in the order `register` called `on`.

#### Where settings hooks run in the order

The `PreToolUse` hooks configured in settings files also run during a tool call, at fixed points in the chain of mods:

* **`PreToolUse` hooks from managed settings**: run before the first mod's `tool.call` hook. When a managed hook blocks the call, no mod's `tool.call` hook runs for that call.
* **`PreToolUse` hooks from every other settings file and from plugins' `hooks/hooks.json`**: run after the last mod calls `next`, as part of Claude Code's own behavior. A mod that answers `tool.call` without calling `next` keeps them from running, and a mod that calls `next` sees their decision in the result it returns.

`tool.check` (section: Approve or refuse a tool call before the user is asked) fires after the `PreToolUse` hooks have run. For the permission rules and `PreToolUse` hook decisions a `tool.check` hook's `allow` can't replace, see [Extend permissions with hooks](/docs/en/permissions).

### Handle a hook that fails

A hook that fails doesn't break the session, and you can decide what happens instead. When a hook with no `.catch` handler throws, times out, or returns a result of the wrong shape, what happens next depends on whether it had called `next`:

* **It failed before calling `next`**: Claude Code skips it, and the next handler runs in its place
* **It failed after `next` resolved**: that result stands, and nothing runs a second time

One line names the mod, the event, and the reason, such as `my-mod: tool.call hook skipped: threw Error: boom`. Where you read it depends on the session, as [Find out why a mod does nothing](/docs/en/plugins/mods/troubleshoot) lists. A `ui.render` hook whose [tree doesn't validate](/docs/en/plugins/mods/interface) counts as one that returned the wrong shape.

To make a hook that blocks calls fail closed, add a `.catch` error handler that answers in its place. Here, `guard` is your hook function, and the handler tests [`next.called`](/docs/en/plugins/mods/reference) to tell whether `guard` had already called `next` when it failed:

```javascript theme={null}
// on returns a registration, and .catch attaches a handler to that one hook
on('tool.call', { tool: ['Bash', 'Monitor'] }, guard).catch(async ($, e, next) => {
  // guard had already called next, so return what came back
  if (next.called) return next(e)
  // next.error.kind says why the handler was asked, such as 'throw' or 'timeout'
  return { deny: 'The command guard failed, so this command was not run: ' + next.error.kind }
})
```

When `guard` throws or times out on a Bash or Monitor (section: Guard or change a tool call) call, Claude Code calls the handler with the same event:

* **`guard` failed before it called `next`**: the command doesn't run, and Claude reads the `deny` text with the kind at the end
* **`guard` failed after it called `next`**: the handler's `next(e)` resolves to the result that `guard`'s call produced without running the command again, and Claude reads that result

The handler has a shorter [time limit](/docs/en/plugins/mods/reference) of its own. If the handler itself throws or times out, Claude Code skips the hook as if it had no handler. When `guard` hadn't called `next`, the command then goes on as it would without the mod.

The same handler shape fits a guard on `prompt.submit` or `config.set`. When `next.called` is false, return the refusal for that event: `{ drop: 'the reason' }` for `prompt.submit`, `{ deny: 'the reason' }` for `config.set`.

At `tool.check` and `plugin.register`, a refusal returned after `next` resolved still holds, so return it without testing `next.called`:

* **`tool.check`**: return `{ decision: 'deny', reason: 'the reason' }`
* **`plugin.register`**: return `{ refuse: 'the reason' }`. On v2.1.326 or later, the other mod's whole plugin then stays out. To stop only the mod, see [Refuse mods when your check fails](/docs/en/plugins/mods/admin).

At `tool.call`, a `deny` returned after `next` resolved withholds the result from Claude (section: Guard or change a tool call).

## Next steps

* [Use the mods API](/docs/en/plugins/mods/api): add commands and tools, call a model, and run work on a timer
* [Draw in the interface](/docs/en/plugins/mods/interface): show what your hooks collect in a pane or above the prompt
* [Test a mod](/docs/en/plugins/mods/test): fire any of these events from a test
* [Mods reference](/docs/en/plugins/mods/reference): where to look up an event, and the limits


Source: https://code.claude.com/docs/en/plugins/mods/api

# Use the mods API

> Call the mods API from a Claude Code mod to add commands and tools, call a model, run work on a timer, message other sessions, and reach files and the network.

The mods API is the set of methods a mod calls to act: add commands and tools, call a model, run work between events, and reach the file system, processes, and the network. Every hook receives it as its first argument, `$`, with the methods grouped in namespaces such as `$.ui` and `$.fs`. [Events](/docs/en/plugins/mods/events) decide when a hook runs, and the mods API is what the hook calls once it does.

Build your [first mod](/docs/en/plugins/mods/create) before you start here. For every method, see the [type declarations](/docs/en/plugins/mods/reference).

## Add a command or a tool

A mod can add a command for the user to run and a tool for Claude to call. Register both in a `session.start` hook. Claude Code waits for that hook before the first prompt, so what you register is available from the first turn.

### Add a command

A command is for the user. Register it, then handle [`command.run`](/docs/en/plugins/mods/reference) for its name. This example adds a `/standup` command that takes an optional number of days:

```javascript theme={null}
on('session.start', async ($, e, next) => {
  // Add /standup to the command list, with the description the user sees there
  await $.command.register({ name: 'standup', description: 'Summarize what changed today', argumentHint: '[days]' })
  return next(e)
})

// The matcher limits the hook to /standup, so other commands don't reach it
on('command.run', { command: 'standup' }, async ($, e) => {
  // e.args is the text typed after the command name, or an empty string
  return { text: 'Summary for the last ' + (e.args || '1') + ' day(s): ...' }
})
```

After the session starts, `/standup` appears with its description in the list you see when you type `/`. The `argumentHint` shows in the prompt after you type the command and a space, as in `/standup [days]`. When you run `/standup 3`, the second hook returns `Summary for the last 3 day(s): ...`, and the transcript shows that text after the plugin's name. The hook never calls `next`, because the command has no behavior other than yours.

The `text` you return prints in the transcript and Claude reads it, unless you hide it from Claude (section: Hide command text from Claude). To print nothing, as a command that only opens a [pane](/docs/en/plugins/mods/interface) does, return `{}`. To let the command run while Claude is working, add `immediate: true` to the registration.

Pick a name that no built-in command uses. Type `/` in a session to see them. `$.command.register` throws for a taken name, with a message such as `"/focus" refused: it is the built-in /focus`. A hook that throws is skipped, so the rest of your `session.start` hook doesn't run either. Register commands last in that hook, or wrap the call in `try` and `catch`.

#### Hide command text from Claude

To print a command's text without Claude reading it, return `{ text, isTextDisplayOnly: true }` from a hook that doesn't call [`next`](/docs/en/plugins/mods/reference), and leave `immediate` off the registration. Otherwise, or before v2.1.326, Claude can read the text.

#### Set the exit code of a non-interactive run

To set the exit code when you run `claude -p "/standup"` in your shell, return an `exitCode` field from the `command.run` hook, as an integer from 0 to 255. Make the command the whole prompt, and return from the hook without calling [`next`](/docs/en/plugins/mods/reference). If you pass [`--output-format stream-json`](/docs/en/cli-reference), Claude Code ignores the field.

### Add a tool

A tool is for Claude. Register it with a name, a description Claude reads, and a JSON Schema for its input. Claude sees it under a longer name made of `mcp__`, your plugin's name, two underscores, and the name you registered. You handle its calls in a [`tool.call`](/docs/en/plugins/mods/events) hook filtered to that full name. This example, from a plugin named `my-mod`, registers `ticket`, so the full name is `mcp__my-mod__ticket`. It gives Claude a tool that looks up a ticket in an issue tracker:

```javascript theme={null}
on('session.start', async ($, e, next) => {
  await $.tool.register({
    name: 'ticket',
    // Claude decides when to call the tool from this description
    description: 'Look up a ticket by its id and return its title and status',
    // The arguments Claude has to send: one required string named id
    inputSchema: { type: 'object', properties: { id: { type: 'string' } }, required: ['id'] },
  })
  return next(e)
})

// The full tool name is mcp__, the plugin's name, and the registered name
on('tool.call', { tool: 'mcp__my-mod__ticket' }, async ($, e) => {
  // The tool's arguments are fields of e, so the id is e.id
  const response = await $.http.fetch('https://tickets.example.com/api/' + encodeURIComponent(e.id))
  // Return a result either way, so Claude learns when the lookup failed
  return { result: response.ok ? response.text : 'Lookup failed with status ' + response.status }
})
```

When you ask about a ticket, Claude can call `mcp__my-mod__ticket` with its id. The second hook fetches the ticket and returns the response body, which Claude reads as the tool's result. When the server answers with an error status, Claude reads `Lookup failed with status` and the number.

> [!TIP]
>
> When [MCP tool search](/docs/en/mcp) defers a registered tool, Claude sees its name but not its description until it searches for it. If Claude should consider the tool on every turn, add [`isDeferred: false`](/docs/en/plugins/mods/reference) to the registration to [load the full tool upfront](/docs/en/mcp). The field requires Claude Code v2.1.293 or later, and earlier versions ignore it.

## Call a model

A mod can send its own requests to a model for a small job such as classifying or summarizing text. `$.model.complete` sends your prompt on its own, and `$.model.fork({ prompt })` sends the current conversation with your prompt at the end.

This table compares what each request contains when you pass `$.model.complete` a text `prompt` without the [`tools` or `from` option](/docs/en/plugins/mods/create):

| In the request | `$.model.complete` | `$.model.fork` |
| :- | :- | :- |
| Model | The `model` you pass | The session's model |
| System prompt | A short [attribution block](/docs/en/llm-gateway-protocol), then your `system` if you pass one | The session's system prompt |
| Messages | One user message, your `prompt` | The conversation so far, then your `prompt` as a user message |
| CLAUDE.md and other project context | Not included | Included, as in the conversation's last request |
| Tools | None | Claude's tools, which the model can't call |

A fork repeats the conversation's last request, so the Claude API serves most of it from the [prompt cache](/docs/en/prompt-caching) while the conversation is still cached.

Both calls use the session's credentials, so they bill to the user's plan, API key, or cloud provider. [The types for your build](/docs/en/plugins/mods/create) document every `$.model` method.

### Send one prompt

Pass `model` and `prompt` to `$.model.complete`. `prompt` becomes the user message. To give the model instructions, such as a role or an output format, also pass `system`, which becomes the system prompt.

This hook answers a `/triage` command, registered as a command (section: Add a command), by asking a small model to label the text typed after it:

```javascript theme={null}
on('command.run', { command: 'triage' }, async ($, e) => {
  const r = await $.model.complete({
    model: 'haiku',
    // The system prompt sets the job, and the prompt carries the text to label
    system: 'Reply with one word: bug, feature, or question.',
    prompt: e.args,
    // One word needs few tokens, and the call gives up after 15 seconds
    maxTokens: 20,
    timeoutMs: 15000,
  })
  // r.text exists only when the model answered, so check r.isAnswered first
  const label = r.isAnswered ? r.text.trim() : 'unknown'
  return { text: 'Label: ' + label }
})
```

When you run `/triage the export button does nothing`, the mod sends that text to the model and prints its answer, such as `Label: bug`. When the model doesn't answer, the label is `unknown`.

A Claude API failure doesn't reject the call, so check `r.isAnswered`, and read `r.reason` when it's `false`. The call rejects for a request Claude Code won't send, such as a model your organization blocks.

[The types for your build](/docs/en/plugins/mods/create) list the other options, such as `effort`, and the [limits](/docs/en/plugins/mods/reference) give the `maxTokens` default.

### Use prompt caching

`$.model.complete` supports the Claude API's [prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching). The API caches the start of a request, called the prefix, up to a [cache breakpoint](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#explicit-cache-breakpoints) that you set. When every call starts with the same long static content, such as instructions or reference material, set a breakpoint at the end of that content. Later calls then read it from the cache instead of paying the full input price for it.

To set a breakpoint, pass `prompt` as an array of `{ text }` blocks instead of a string, and add `cache: true` to the last block of the static content. Claude Code sends that block with the API's `cache_control` field. `system` takes the same array form. To decide between them, see Choose between `prompt` and `system`.

> [!NOTE]
>
> Arrays of blocks require Claude Code v2.1.292 or later. Earlier versions reject an array in `prompt` with an error that ends with `takes { model, prompt } (host check)`, and they leave an array in `system` out of the request.

This version of the `/triage` hook (section: Send one prompt) sends a long set of labeling rules before the text to label, with a breakpoint after the rules. `RULES` is a string of your own:

```javascript theme={null}
on('command.run', { command: 'triage' }, async ($, e) => {
  const r = await $.model.complete({
    model: 'haiku',
    prompt: [
      // Identical on every call, so it forms the cached prefix
      { text: RULES, cache: true },
      // Changes on every call, so it goes after the breakpoint
      { text: e.args },
    ],
  })
  return { text: 'Label: ' + (r.isAnswered ? r.text.trim() : 'unknown') }
})
```

The TTL and the number of breakpoints have these limits:

* **TTL**: a cache entry lasts five minutes after its last use. The TTL comes from the user's Claude Code settings, not from the call. For one hour, set [`subagentPromptCacheTtl`](/docs/en/prompt-caching) to `1h`.
* **Breakpoints per request**: the API accepts [up to four](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#when-to-use-multiple-breakpoints), and one more comes back as an `api-error` in `r.reason`

#### Choose between `prompt` and `system`

Put the static content that your calls share at the start of `prompt` unless you know that your requests go directly to the Claude API:

* **Directly to the Claude API, with an API key or a Claude subscription**: either field works
* **Through [Amazon Bedrock](/docs/en/amazon-bedrock), [Claude Platform on AWS](/docs/en/claude-platform-on-aws), [Google Cloud's Agent Platform](/docs/en/google-vertex-ai), [Microsoft Foundry](/docs/en/microsoft-foundry), or an [LLM gateway](/docs/en/llm-gateway)**: use `prompt`. Claude Code begins the system prompt with an [attribution block](/docs/en/llm-gateway-protocol) whose fingerprint comes from the start of the user message. The `api.anthropic.com` endpoint strips that block before caching. Other endpoints receive it as part of the prompt, so a breakpoint in `system` can miss when `prompt` starts differently.
* **In a mod that other people run**: use `prompt`, because you don't choose their provider

`system` comes before `prompt` in the prefix, so a breakpoint in `prompt` covers `system` too, and a call with a different `system` misses the cache.

#### Check for cache hits

The result of `$.model.complete` has a `usage` object with the API's [cache fields](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#tracking-cache-performance). `usage.cache_creation_input_tokens` counts the tokens the call wrote to the cache, and `usage.cache_read_input_tokens` counts the tokens it read from the cache. When caching works, the first call writes tokens and later calls within the TTL read them.

If every call writes and none reads, the prefix differs between calls or the calls are further apart than the TTL. For a prefix that differs, see Choose between `prompt` and `system`.

If both fields stay at zero on calls the model answered, nothing was cached. Check for each of these causes:

* **The prefix is too short**: the API doesn't cache a prefix under the model's [minimum length](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#cache-limitations), and it returns no error
* **Prompt caching is disabled**: when a [`DISABLE_PROMPT_CACHING` variable](/docs/en/prompt-caching) applies to the model, Claude Code removes the breakpoints and sends the text uncached
* **Your gateway strips `cache_control`**: a gateway can [remove the field and still return success](/docs/en/prompt-caching)
* **Another mod rewrites the start of the text**: Claude Code then sends it without breakpoints

### What a `model.complete` hook receives

To inspect or change other mods' requests, hook the [`model.complete`](/docs/en/plugins/mods/reference) event. For a request with a text `prompt` and no [`tools` or `from` option](/docs/en/plugins/mods/create), read the text from these fields:

* **`e.prompt`**: always a string. When the caller passed an array, it's the blocks' text concatenated in order.
* **`e.system`**: a string built the same way, or absent when the caller passed no `system`
* **`e.promptBlocks` and `e.systemBlocks`**: the caller's arrays, each present when the caller passed an array for that field

To change the text, call `next` with a copy of the event that has a new `prompt` or `system`. To keep the caller's cache breakpoints (section: Use prompt caching), add your text at the end, as in `next({ ...e, prompt: e.prompt + NOTE })`.

## Run work in the background

Work that outlives one event, such as checking on something once a minute, runs on a timer you start from `session.start`. A hook itself runs for one event and has a [time limit](/docs/en/plugins/mods/reference) on its own execution time.

`$.clock.every` and `$.clock.after` take the place of `setInterval` and `setTimeout`, with the delay in milliseconds first: `$.clock.after(5000, fn)` calls `fn` once, five seconds from now. Each returns a timer with a `cancel()` method, and `await $.clock.now()` gives the time in milliseconds.

This hook looks up a pull request's checks once a minute and shows the result under the prompt. `summarize` is a function of your own that turns the command's JSON output into a few words:

```javascript theme={null}
on('session.start', async ($, e, next) => {
  // Call the function every 60,000 milliseconds, starting one minute from now
  $.clock.every(60_000, async () => {
    const status = await $.process.run(['gh', 'pr', 'checks', '--json', 'state'])
    // Replace the line under the prompt with the latest summary
    $.ui.status('checks: ' + summarize(status.stdout))
  })
  // Return without waiting for the timer, so the session starts right away
  return next(e)
})
```

The session starts as usual. A minute later, a line appears under the prompt with a `⚠`, the mod's name, and then `checks:` and your summary. It's replaced once a minute after that. The timer's callback runs outside any event, so it keeps running between turns and doesn't start one. If the callback throws, the error goes to the [debug log](/docs/en/plugins/mods/troubleshoot) and the timer runs again at the next interval.

### Show something without starting a turn

A background job can show the user something without starting a turn. Each of these calls puts text in a different place:

| Call | What the user sees |
| :- | :- |
| `$.ui.status(text)` | One line under the prompt that stays until you change it. It starts with `⚠` and the mod's name, as in `⚠ my-mod: checks: 3 passing`. |
| `$.ui.toast(text)` | A toast notification with the mod's name that disappears after a few seconds. It's a box at the top right in [fullscreen rendering](/docs/en/fullscreen), and one line at the right under the prompt in the classic renderer. |
| `$.ui.log(text)` | A dim line in the transcript with the mod's name, as in `my-mod: build finished`. Claude doesn't read it. |
| `$.ui.notify(text)` | A notification from their terminal, outside Claude Code, sent the way their [`preferredNotifChannel`](/docs/en/settings-reference) setting says. The mod's name is its title unless you pass a non-empty `{ title }`, which is shown as you give it. |

`$.ui.notify` is the only one of these that answers. It resolves to `{ isSent: true, channel }` when the user's channel wrote the notification to their terminal. `channel` is the setting's value that sent it, such as `kitty` or `terminal_bell`. The `terminal_bell` channel rings the bell and shows neither your text nor the title.

Otherwise the call resolves to `{ isSent: false, reason }`:

| `reason` | Meaning |
| :- | :- |
| `disabled` | The user set `preferredNotifChannel` to `notifications_disabled` |
| `no-channel` | The setting is `auto` and their terminal has no notification Claude Code can send |
| `no-surface` | The session has no terminal, as in a `-p` run, the Agent SDK, the desktop app, the VS Code extension, or a cloud session. Also the answer to a call made before the session starts, while your mod is loading, and to a call made while Claude Code is exiting |
| `refused` | Another mod's hook on `ui.notify` answered in Claude Code's place without sending |

The call rejects instead of resolving when `text` isn't a string, when another mod's hook on `ui.notify` returns `{ deny }`, or when writing to the terminal fails.

Your mod can't choose the channel, and Claude Code doesn't limit how often a mod notifies. The user's setting is the only switch.

When the call reaches a running session, the user's [`Notification` hooks](/docs/en/hooks) run with the type `plugin_notification`. They run even when the answer is `disabled`, and in a session with no terminal, where the answer is `no-surface`. No hook runs for a call made before the session starts or while Claude Code is exiting. The hook your mod called `$.ui.notify` from is left out of that run, so a `classic.Notification` hook that notifies isn't called again for its own notification.

A terminal doesn't report whether it showed the notification, so `isSent: true` means it was sent, not that the user saw it.

This example notifies when the main conversation's turn ends without an interruption, and falls back to a toast when no notification with text went out. It doesn't wait for the notification before passing the event on, because the user's `Notification` hooks run first and can take a while:

```javascript theme={null}
on('turn.complete', ($, e, next) => {
  const isMainTurn = e.agentId === undefined && !e.isAborted
  const fallBack = () => $.ui.toast('Turn finished')
  if (isMainTurn) {
    $.ui.notify('Turn finished').then(sent => {
      const hasText = sent.isSent && sent.channel !== 'terminal_bell'
      if (!hasText) fallBack()
    }, fallBack)
  }
  return next(e)
})
```

In the [VS Code extension](/docs/en/plugins/mods/interface), status lines and toasts show above the prompt box instead, and log lines in the conversation.

### Start a turn from a background job

When a background job finds something that needs Claude's attention, it can start a turn by submitting a prompt with `$.prompt.submit({ text })`. Claude reads the text after a sentence that names your mod as the sender. To send it as the user's own words, without that sentence, add `asUser: true`. The call waits until the session is idle and then starts a new turn. It resolves when that turn starts, so don't `await` it in a handler that runs while Claude is working.

### Stop background work

Timers stop after the module reloads. For long-running work inside a hook, `next.signal` is an `AbortSignal` that aborts when the event your hook is handling is abandoned, for example when the user interrupts. Pass it to anything long-running.

### Calls and background work after the user interrupts a turn

The reason `the session was stopped and nobody has sent input since` in a result or error means the user stopped a running turn, such as with Esc or **Stop**. After that interruption, calls that start new work in the session are refused until the user's next input, such as a message at the prompt.

Apart from `$.prompt.submit` and `$.command.run`, this handling of calls and background work after an interruption requires Claude Code v2.1.304 or later.

#### Retry a refused or dropped call

Make a refused or dropped call again from a [`turn.complete`](/docs/en/plugins/mods/events) hook. Calls stay refused until the user's next input, and nothing queues or repeats them for you.

When a call's result or error contains one of these strings, keep its arguments for a later retry:

* **`the session was stopped and nobody has sent input since`**: the call was refused
* **`was removed from the queue before it ran`**: the prompt or command left the queue without running and was dropped, for example when the user stopped the turn

In this example, call `submitPrompt` from your background job in place of `$.prompt.submit` (section: Start a turn from a background job). Put the `pendingText` variable and the `submitPrompt` function above [`register`](/docs/en/plugins/mods/reference), and the `turn.complete` hook inside it, because [validation](/docs/en/plugins/mods/create) refuses `$` passed to a function declared inside `register`. When the result or the error carries one of those strings, `submitPrompt` keeps the text in `pendingText` for the `turn.complete` hook to submit again:

```javascript theme={null}
// The text of the last refused or dropped prompt, or null
let pendingText = null

async function submitPrompt($, text) {
  let reason
  try {
    const result = await $.prompt.submit({ text })
    reason = result?.drop ?? ''
  } catch (error) {
    reason = String(error?.message ?? error)
  }
  if (reason.includes('the session was stopped and nobody has sent input since') ||
      reason.includes('was removed from the queue before it ran')) {
    pendingText = text
  }
  // Any other result or error isn't retried
}

on('turn.complete', async ($, e, next) => {
  if (pendingText !== null) {
    const text = pendingText
    // Empty pendingText before retrying, so that a second run of this hook
    // doesn't submit the same text.
    pendingText = null
    // Not awaited: the hook would stay open until the new turn starts
    submitPrompt($, text)
  }
  return next(e)
})
```

Before the user's next input, `turn.complete` can fire for the interrupted turn itself and for a subagent's turn, and calls made then are refused again. In that case `submitPrompt` keeps the text for a later `turn.complete`.

For a call that rejects, such as `$.command.run`, catch the error and test its message the way `submitPrompt` tests `reason`.

#### What refused calls return

In the results, `<reason>` stands for the reason the call was refused. After an interruption, that's `the session was stopped and nobody has sent input since`. For other reasons, see Calls refused in `claude -p` runs and Agent SDK sessions.

| Some refused calls | Result |
| :- | :- |
| `$.prompt.submit` | Resolves with `{ drop: '<reason>' }` and queues no prompt |
| `$.command.run` | Rejects with an error whose message ends with `<reason>` |
| [`$.agent.spawn`](/docs/en/plugins/mods/reference) | Resolves with `{ deny: '<reason>' }` and starts no subagent |
| `$.session.send` to a subagent that finished | Resolves with `{ isDelivered: false, reason: 'Agent "<id>" was not resumed: <reason>.' }`, where `<id>` is the subagent's id. A subagent that's still running receives the message. |
| `$.session.send` to an [agent team](/docs/en/agent-teams) teammate | Resolves with `{ isDelivered: false, reason: 'Teammate "<name>" was not messaged: <reason>.' }`, where `<name>` is the teammate's name |
| [`$.tool.call`](/docs/en/plugins/mods/reference) of Bash with `run_in_background: true`, Monitor, or CronCreate | Resolves with `{ deny: '<tool> was not run: it starts background work, a schedule or a goal, and <reason>' }`, where `<tool>` is the tool's name |

When one of these `$.session.send` or `$.tool.call` calls is refused after an interruption in an interactive session, the user can see the [`type a message to continue` toast](/docs/en/plugins/mods/troubleshoot).

#### Work your mod started before the interruption

After the user stops a running turn, for example with Esc, some work your mod had already started is dropped and some waits for the user's next input.

| Work | What happens until the user's next input | What to do |
| :- | :- | :- |
| A prompt from `$.prompt.submit` still in the queue | Dropped. The call resolves with `{ drop: 'the prompt was removed from the queue before it ran' }`. | Submit it again as Retry a refused or dropped call shows |
| A command from `$.command.run` still in the queue | Dropped. The call rejects with an error whose message includes `the command was removed from the queue before it ran`. | Run it again as Retry a refused or dropped call shows |
| A one-time job scheduled with a tool such as CronCreate that comes due before the user's next input | Starts no turn then, and runs after that input | Nothing needed |
| A recurring job scheduled with a tool such as CronCreate that comes due before the user's next input | Starts no turn then. The job loses that run and keeps its schedule. | Nothing needed |
| An event from a monitor your mod started | The monitor keeps running, and Claude Code drops the events the monitor raises while running. | Nothing can be done |
| A subagent your mod spawned and later resumed with `$.session.send` that finishes before the user's next input | Its finish notice waits, and reaches the conversation after that input | Nothing needed |
| A foreground Bash or PowerShell command from `$.tool.call` that was already running when the user stopped the turn and reaches its timeout before their next input | Stopped at its timeout instead of [moving to the background](/docs/en/tools-reference). The call resolves with `isError` set, and the output includes the line `Ended instead of moving to the background: plugins' input is held, by a Stop or by the host's limits.` | Run it again after the user's next input, as Retry a refused or dropped call shows |

### Calls refused in `claude -p` runs and Agent SDK sessions

In a `claude -p` run or an [Agent SDK](/docs/en/agent-sdk/overview) session, a result such as `{ drop: 'the run reached its --max-turns limit' }` means the run refused your mod's call.

A refused `$.prompt.submit` resolves with `{ drop: '<reason>' }`. Other refused calls, such as `$.command.run` and `$.agent.spawn`, give the results shown in What refused calls return with the reason in place of `<reason>`. Find your `<reason>` below for what to do about it:

* **`the run reached its --max-turns limit`**: turns from your mod's prompts and from subagents it spawns count toward [`--max-turns`](/docs/en/cli-reference) or the Agent SDK's [turn limit](/docs/en/agent-sdk/configuration). For more turns, start the run with a higher limit. If you can't, have your mod stop making the refused call. If the run takes another prompt from the user or the SDK application, the turn count resets and the run accepts calls again.
* **`the run is past its --max-budget-usd limit`**: start the run with a higher `--max-budget-usd`, or raise the Agent SDK's [spend limit](/docs/en/agent-sdk/configuration). If you can't, have your mod stop making the refused call. The limit applies to the run's total cost so far. That total keeps adding up when the run takes another prompt, so a retry returns the same reason.
* **`the host has ended its input`**: for example, the SDK application ended its [streaming input](/docs/en/agent-sdk/streaming-vs-single-mode), or stdin closed on a run started with [`--input-format stream-json`](/docs/en/cli-reference). The run is ending and takes no more input, so a retry returns the same reason. Have your mod stop making the refused call. If you start the run yourself, next time keep that input open until your mod has no more calls to make.
* **`the session was stopped and nobody has sent input since`**: the run was interrupted (section: Calls and background work after the user interrupts a turn), for example with the Agent SDK's [`interrupt()`](/docs/en/agent-sdk/typescript). To make the call again after the next message from the user or the SDK application, follow Retry a refused or dropped call.

### A `claude -p` run with your mod never exits

If your mod submits a prompt at the end of every turn, each prompt starts another turn. Without [`--max-turns`](/docs/en/cli-reference) or `--max-budget-usd`, a `claude -p` run that loads the mod goes on until you stop it yourself.

To make the run end on its own, add either flag to the command in your shell. If other people start the run, have your mod stop submitting prompts once its work is done. This command adds `--max-turns`:

```bash theme={null}
claude -p "find the TODOs" --max-turns 5
```

Once the run reaches that limit, the mod's next prompt is refused instead of starting a turn, and the run ends.

If the run still goes past the limit, run `claude --version` in your shell, and [update Claude Code](/docs/en/setup) if yours is earlier than v2.1.304. The mod's prompts are refused at the limit from v2.1.299. If your mod spawns subagents, their turns count toward `--max-turns` from v2.1.304.

## Send and receive messages between sessions

A mod can send a plain-text message to another of your sessions, to one of this session's subagents, or to a teammate in its [agent team](/docs/en/agent-teams). It can also observe the messages that arrive and leave.

To send one, call `$.session.send({ to, text })`, which makes the same delivery the SendMessage tool makes. Set `to` by who receives the message:

* **Another of your sessions**: `{ sessionId }`
* **A subagent or teammate**: `{ agentId }`, with an id from `$.agent.list()`
* **The sender of a message you received**: the string address that message came from

The call resolves once the message is queued, with `{ isDelivered: true }`. When nothing was delivered, it resolves with `{ isDelivered: false, reason }`, and `reason` says why.

This hook answers a `/ping` command, registered as a command (section: Add a command), by asking the session whose id you type after it for a status:

```javascript theme={null}
on('command.run', { command: 'ping' }, async ($, e) => {
  // e.args is the session id typed after /ping
  const sent = await $.session.send({ to: { sessionId: e.args }, text: 'Status? One line.' })
  // The call resolves either way, so check isDelivered to learn what happened
  if (!sent.isDelivered) $.ui.toast('Not delivered: ' + sent.reason)
  // An empty result prints nothing in this session's transcript
  return {}
})
```

When the message is queued, nothing appears in your session, and the other session's Claude reads `Status? One line.` When nothing was delivered, a toast notification gives the reason.

`session.receive` and `session.send` let a mod observe the messages. Return `next(e)` from both to pass each message through unchanged:

| Event | Fires when | Useful fields |
| :- | :- | :- |
| `session.receive` | A message arrives for this session, before Claude reads it | `e.text`, and `e.origin.kind`, such as `peer` or `peer-send-message` for another session or agent, `task-notification`, or `scheduled-trigger`. Return `{ consumed: reason }` to keep it from Claude. |
| `session.send` | A message is about to leave, from the SendMessage tool or a mod | `e.to`, `e.text`, and `e.origin.kind`, which is `model` or `plugin` |

A session set to [refuse inbound messages](/docs/en/cross-session-messaging) refuses a message before `session.receive` fires, so a hook never sees it. A message that's held for your approval reaches the hook first, so a mod can read a message you haven't approved yet. The hook's `next(e)` rejects when the message isn't delivered.

The sender's name on a received message is whatever the sender wrote, so don't base a decision on it.

## Reach files, processes, and the network

A mod reaches the file system, processes, and the network through the mods API, with the same permissions as the user running Claude Code. The hooks module itself has no Node.js APIs, no timer globals such as `setTimeout`, and no network or file access of its own. Standard JavaScript and web APIs such as `URL`, `TextEncoder`, `AbortController`, and `crypto.subtle` are available. Each namespace below covers one kind of access:

| Namespace | What it does |
| :- | :- |
| `$.fs` | `read(path)`, `write(path, text)`, `exists(path)`, `stat(path)`, and `list(path)` work on files and directories |
| `$.process` | `run(['git', 'status'])` starts a command and resolves when it exits. `spawn` streams a long-running command's output. `open({ argv: ['cat'] })` starts a process you can write to and read from. It resolves with a `token` field that you pass to `send`, `read`, `signal`, `end`, and `close`, as in `read({ token })`. `open` requires Claude Code v2.1.336 or later. |
| `$.http` | `fetch(url, init)` over `http` or `https`. It resolves to `{ status, ok, headers, text }` once the body is read. |
| `$.store` | A JSON key-value store of your plugin's own, kept between local sessions on the same machine. For how long values last, locally and in Anthropic-hosted cloud sessions, see [Keep state](/docs/en/plugins/mods/interface). |
| `$.env` | `get` and `set` environment variables. Write the name as a string literal. |
| `$.settings` | `read()` resolves to all settings, merged into one object. With `{ source }` or `{ key }`, it resolves to one source's settings or one key's value instead. |
| `$.session` | `messages()` returns the transcript as a list of `{ role, text, toolUses }`. Also the working directory, model, and more. [`usage()`](/docs/en/plugins/mods/reference) returns context window use and plan limits. |
| `$.mcp` | `call` a tool on a connected MCP server |
| `$.wasm` | `compile('./engine.wasm')` turns a file of up to 64 MiB into a module you pass to `WebAssembly.instantiate`. Write the path as a string literal, relative to the calling file. Requires Claude Code v2.1.326 or later. |

Files, processes, and requests have a few rules of their own:

* **Paths**: in `$.fs` and `$.process`, a relative path resolves against the working directory of the session, or of the subagent whose event the hook is handling
* **`$.fs.list`**: returns one directory's entries as `{ name, kind, size, isLink, mtimeMs }` and isn't recursive. The `mtimeMs` field is a file's modification time in milliseconds since the epoch, or `0` for any other kind of entry.
* **`$.process.run`**: takes an argument list and uses no shell. It resolves to `{ exitCode, stdout, stderr }` whatever the exit code. It rejects if the program can't start or is still running at the timeout, which is 30 seconds by default, so wrap it in `try` and `catch`.
* **`$.http.fetch`**: follows up to five redirects. On a redirect to a different origin, it keeps only the `accept`, `accept-language`, `content-type`, and `user-agent` request headers you set and drops the rest, so a request that depends on another header, such as `Authorization`, can fail after that redirect. The [limits](/docs/en/plugins/mods/reference) give its timeout and body sizes.

File, process, network, and most other mods API calls are also [events](/docs/en/plugins/mods/reference), such as `fs.read` for `$.fs.read`. A mod [earlier in the chain](/docs/en/plugins/mods/events) can observe, rewrite, or refuse those calls.

A mod can refuse your `$.process.spawn` call after the command has produced output or exited, and nothing the command did is undone. The call then rejects with a message that ends with one of these strings and the refusing mod's reason:

* **`$.process.spawn started, and a plugin withheld its result:`**: the refusing mod hadn't read the command's output to the end. Claude Code stops the command if it's still running.
* **`$.process.spawn ran, and a plugin withheld its result:`**: the refusing mod had read the command's output to the end, so the command had exited

### Read all settings, one source, or one key

`$.settings.read()` resolves to one object that holds the settings from all sources in use, merged by [precedence](/docs/en/settings). Pass `{ source }` to read one source instead, `{ key }` to read one key, or both:

| Call | Resolves to |
| :- | :- |
| `$.settings.read()` | The merged settings as one object. Its top-level keys are those of a `settings.json` file, such as `permissions` and `hooks`. |
| `$.settings.read({ source: 'policy' })` | That one source's settings as one object, or `{}` when that source holds no settings |
| `$.settings.read({ key: 'spinnerTipsEnabled' })` | That key's value in the merged settings, or `undefined` when the key isn't set |
| `$.settings.read({ key: 'spinnerTipsEnabled', source: 'user' })` | That key's value in that one source, or `undefined` when that source doesn't set it |

For `source`, pass the name of the one settings source to read:

* **`user`**: `~/.claude/settings.json`
* **`project`**: `.claude/settings.json`
* **`local`**: `.claude/settings.local.json`
* **`flag`**: what you pass with `--settings`, and the SDK's inline settings
* **`policy`**: [managed settings](/docs/en/managed-settings)

For `key`, pass the exact name of one top-level key, not a dotted path into a nested object. The `key` argument requires Claude Code v2.1.304 or later.

## Next steps

* [React to events](/docs/en/plugins/mods/events): hook tool calls, prompts, and turns
* [Draw in the interface](/docs/en/plugins/mods/interface): show what your mod collects in a pane or above the prompt
* [Test a mod](/docs/en/plugins/mods/test): stub any of these calls in a test
* [Mods reference](/docs/en/plugins/mods/reference): where to look up a method, and the limits


Source: https://code.claude.com/docs/en/plugins/mods/test

# Test a mod

> Write automated tests for a Claude Code mod that fire events, stub Claude Code's answers, and press buttons, with no session, sign-in, or network.

You can write automated tests for a mod and run them from your shell with [`claude plugin test`](/docs/en/plugins/cli-reference). A test fires the events your hooks handle and checks what the hooks did, so you catch a problem before it reaches a session. The first example tests the mod from [Create a mod](/docs/en/plugins/mods/create).

## Write a test

A test loads your mod, sends events through its hooks the way Claude Code would, and checks what the hooks did, without a session, a sign-in, or a network. You run tests from your shell with `claude plugin test`, and each test file imports the test kit, a test library in the `claude-code/testing` module.

Give each test file a name that ends in `.test.ts`, such as `first-mod.test.ts`, and save it anywhere in the plugin directory. Every test file needs at least one `test()`, or the run fails with `declares no test(): nothing ran`. A test file can import your mod's own files and sibling `.ts` helpers, so you can unit test plain functions, such as a game's rules, without the kit.

This test fires two tool calls, runs the `/tally` command from [Create a mod](/docs/en/plugins/mods/create), and checks that the reply counts both. Its first line is a stub (section: Stub what Claude Code would answer), which answers the tool calls in Claude Code's place. Save it as `first-mod/tests/first-mod.test.ts`:

```typescript first-mod/tests/first-mod.test.ts theme={null}
import { expect, test } from 'claude-code/testing'

test('/tally reports the tool calls the mod has seen', async ($, on) => {
  // Answer each tool call in Claude Code's place, so no tool runs
  on('tool.call', () => ({ result: 'ok' }))

  // Fire two tool calls, which the mod's tool.call hook counts
  await $.tool.call({ tool: 'Bash', command: 'ls' })
  await $.tool.call({ tool: 'Read', file_path: 'README.md' })

  // Run /tally and check the text its hook returns
  const answer = await $.command.run({ command: 'tally', args: '' })
  expect(answer.text).toBe('Claude has made 2 tool calls since this mod loaded')
})
```

In your shell, run the tests from the `first-mod` directory:

```bash theme={null}
claude plugin test
```

The output names each test and whether it passed, with timings that vary from run to run:

```text theme={null}
tests/first-mod.test.ts:
(pass) /tally reports the tool calls the mod has seen [22.87ms]

 1 pass
 0 fail
Ran 1 test across 1 file. [0.19s]
```

Each `$.tool.call` went through the mod's [`tool.call`](/docs/en/plugins/mods/events) hook, which added one to its count and passed the call on to the stub. No `ls` ran and no file was read. `$.command.run` then went to the mod's [`command.run`](/docs/en/plugins/mods/api) hook, and `answer` is the object that hook returned.

The command exits with status 1 when a test fails, so it works in CI. If your own mods can't load in the shell that runs it, it prints a line starting `claude plugin test: hooks modules are turned off` with the reason, and exits with status 1.

### Stub what Claude Code would answer

No model, store, or tool runs in a test, so wherever your mod expects Claude Code to answer, the test supplies the answer with a stub. A test function receives two arguments for that:

* **`$`**: the test's own `$`, which acts as Claude Code. It isn't the [mods API](/docs/en/plugins/mods/reference) that a hook receives. Each of its methods fires the event of the same name, sends it through your mod's hooks, and resolves to the result: `$.tool.call({ tool: 'Bash', command: 'ls' })` fires `tool.call`. `$.command.run`, `$.prompt.submit`, `$.session.start`, and `$.turn.complete` work the same way, and `$.classic.Stop` and the other `$.classic` methods fire a [settings hook event](/docs/en/plugins/mods/events). A test can't fire a mods API call such as `ui.close` directly. Trigger it through your mod, for example by pressing the button that closes the pane.
* **`on`**: call it to register stubs, which are hooks that answer in Claude Code's place. Name a stub for a mods API call without the `$.`, so a stub registered as `store.get` answers your mod's `$.store.get`. When your mod calls [`$.model.complete`](/docs/en/plugins/mods/api) or [`$.store.get`](/docs/en/plugins/mods/interface), a stub supplies the answer.

This example stubs a model call. The hook belongs to a mod named `grader`, and handles a `/grade` command that sends a sentence to a model and reports whether the reply starts with `PASS`. The file holds only the hook under test, so the mod also needs a `plugin.json` and a `hooks.json`, as in [Create a mod](/docs/en/plugins/mods/create). To type `/grade` in a session, the mod also has to [register the command](/docs/en/plugins/mods/api):

```javascript grader/hooks/register.js theme={null}
export function register(on) {
  on('command.run', { command: 'grade' }, async ($, e) => {
    // e.args is the text typed after /grade
    const reply = await $.model.complete({
      model: 'haiku',
      system: 'Grade the sentence. Start your reply with PASS or FAIL.',
      prompt: e.args,
    })
    const passed = reply.isAnswered && reply.text.startsWith('PASS')
    return { text: passed ? 'Passed' : 'Try again' }
  })
}
```

This test stubs the model call to check what the hook does with a passing reply:

```typescript grader/tests/grader.test.ts theme={null}
import { expect, test } from 'claude-code/testing'

test('a passing grade is reported', async ($, on) => {
  // Answer the mod's $.model.complete call with a fixed reply, so no model runs
  on('model.complete', () => ({
    value: {
      isAnswered: true,
      text: 'PASS\nNice sentence.',
      usage: { input_tokens: 10, output_tokens: 5, cache_read_input_tokens: 0, cache_creation_input_tokens: 0 },
    },
  }))

  // Run /grade, which makes the mod call the model
  const answer = await $.command.run({ command: 'grade', args: 'The cat sat on the mat.' })
  expect(answer.text).toBe('Passed')
})
```

The test passes because the hook's `reply` is the object under `value`, whose `text` starts with `PASS`. To check the other branch, add a second test whose stub returns a `text` that starts with `FAIL`, and expect `Try again`.

A stub for a mods API call returns an object with a `value` field, which holds what the call resolves to in your mod: `{ value: 7 }` makes `$.store.get` resolve to `7`. A stub for one of Claude Code's events, such as [`turn.step`](/docs/en/plugins/mods/reference) or `tool.call`, returns that event's own result, such as `{ result: 'ok' }`. `$.session.send` and `$.prompt.fill` take their event's result too, as the table shows. Look up what a stub returns shows which form each common name takes. These errors mean a stub is wrong or missing. A failed test's output includes a block headed `the engine reported:`, and each error appears there:

* `returned neither { value } nor { deny }`: a stub for a mods API call returned a bare value, which fails the test
* `no implementation for` followed by a name: your mod made that call and no stub answers it

The kit also exports ready-made mocks for the clock, the store, environment variables, and rows appended to the conversation:

* **`mock.clock(on)`**: answers [`$.clock`](/docs/en/plugins/mods/api) and returns a mock clock that your test advances, so a test of a timer doesn't wait.
* **`mock.store(on, { count: 7 })`**: answers `$.store` from a store that starts with those entries. It returns nothing, so to check what your mod saved, write the two `store` stubs yourself as the drawing test (section: Test a drawing) does.
* **`mock.env(on, { CI: 'true' })`**: answers `$.env.get` from those variables.
* **`mock.session(on)`**: returns a mock session whose `appended()` method lists the rows your mod added with [`$.session.append`](/docs/en/plugins/mods/reference), oldest first; it requires Claude Code v2.1.293 or later.

### Follow the test kit's rules

* **Register every stub before the test's first call on `$`.** Calling `on` after that throws an error such as `on("ui.render") after the test first called $`.

* **[`session.start`](/docs/en/plugins/mods/api) doesn't run by itself.** Each test starts with your module freshly loaded and none of its hooks called, so module-level variables hold their initial values. If a hook depends on what `session.start` sets up, fire it first:

  ```typescript theme={null}
  // Answer the event after your hook passes it on with next(e)
  on('session.start', () => ({ cwd: '/work' }))
  // Answer the $.command.register call your hook makes
  on('command.register', () => ({ value: undefined }))
  // Fire the event, which runs your session.start hook
  await $.session.start({ surface: 'terminal', isInteractive: true, cwd: '/work' })
  ```

  The second stub answers the `$.command.register` call that a `session.start` hook such as the [tutorial's](/docs/en/plugins/mods/create) makes. Without it, that call rejects with `no implementation for command.register` and the kit skips your hook, so nothing after the call in the hook runs. The test doesn't fail at that point. The skipped hook is listed under `the engine reported:` only if a later check fails.

* **Register a `ui.render` stub to choose what `next(e)` returns.** When your [`ui.render`](/docs/en/plugins/mods/interface) hook returns `next(e)`, for example to draw nothing while Claude is idle, the mount (section: Test a drawing) succeeds with no stub. To make `next(e)` return an element you pick, register a stub that returns it as plain data:

  ```typescript theme={null}
  // Stands for what Claude Code would draw at the site
  on('ui.render', () => ({ type: 'Text', props: {}, children: ['drawn by Claude Code'] }))
  ```

  Where the site [can draw that element](/docs/en/plugins/mods/interface), `ui.find({ type: 'Text' })` returns it when your hook returned `next(e)`. On v2.1.323 or later, for the band, pass your mod's name as the second argument to `on`, as in `{ plugin: 'my-mod' }`. Without it, the stub doesn't answer your `next(e)`. Before v2.1.321, the mount fails with `no implementation for ui.render` unless you register the stub.

* **A stub for `turn.step` is an async generator**, and the test reads the stream to its end to get the result:

  ```typescript theme={null}
  on('turn.step', async function* ($, e) {
    // Each yield is one piece of the model's streamed reply
    yield { kind: 'text', index: 0, text: 'ok' }
    // The return value is the result of the whole request
    return { turnId: e.turnId, index: e.index, answer: 'ok', toolUses: [], stopReason: 'end_turn', usage: null }
  })

  // Fire one request to the model, which runs your turn.step hook
  const stream = $.turn.step({ turnId: 't', index: 0, model: 'claude-test', messageCount: 1 })
  // Read every piece until the stream says it's done
  let step = await stream.next()
  while (step.done !== true) step = await stream.next()
  const result = step.value
  ```

  When the loop ends, `result` is the object the stub returned, after your `turn.step` hook has had the chance to change it. Here `result.answer` is `'ok'`.

* **Fire a tool call with the tool's name and arguments as fields**, such as `await $.tool.call({ tool: 'Bash', command: 'ls' })`, and register a `tool.call` stub that returns `{ result }`.

### Look up what a stub returns

[`$.ui.invalidate`](/docs/en/plugins/mods/interface), [`$.state`](/docs/en/plugins/mods/interface), and `$.session.append` calls need no stub. For `$.clock` calls, use `mock.clock(on)`, or your mod's `$.clock.now()` fails with `no implementation for clock.now`. A passing test can hide a `no implementation for` error, and each call that fails with it needs a stub.

This table lists the ones mods use most. The first column is the call your mod makes or the event it passes on with `next(e)`. The second is the function to pass to `on` under that name, so the `$.store.get` row becomes `on('store.get', ($, e) => ({ value: saved.get(e.key) }))`. A `'...'` in a stub marks text for you to fill in:

| Your mod calls or passes on | Stub |
| :- | :- |
| `$.command.register`, `$.tool.register`, `$.ui.toast`, `$.ui.log`, `$.ui.status`, `$.ui.close`, `$.store.set` | `() => ({ value: undefined })`. For `ui.toast` and `ui.log`, the text is `e.text`. |
| `$.store.get` | `($, e) => ({ value: saved.get(e.key) })` |
| `$.fs.read` | `($, e) => ({ value: e.path.endsWith('notes.md') ? '# Notes' : '' })`. `e.path` arrives as an absolute path, so compare with `endsWith`. |
| `$.ui.open` | `() => ({ value: { isPlaced: true } })` |
| `$.ui.ask` | A `tool.call` stub, because the question reaches it as a call to the `AskUserQuestion` tool: `($, e) => ({ result: { answers: { [e.questions[0].question]: 'Run it' } } })`. Check `e.tool` first if your mod passes on other tool calls. |
| `$.model.complete` | `() => ({ value: { isAnswered: true, text: '...', usage } })` |
| `$.process.run` | `($, e) => ({ value: { exitCode: 0, stdout: '...', stderr: '' } })`. `e.argv` is the argument list and `e.init` holds `cwd` and `timeoutMs`. |
| To fail a call whose stub returns `{ value }` | `() => ({ deny: 'the reason' })`, which makes the call reject in your mod. `ui.toast`, `ui.log`, and `ui.status` don't reject. A stub that throws is skipped. |
| `session.start` | `() => ({ cwd: '/work' })` |
| `turn.start` | `($, e) => ({ turnId: e.turnId })` |
| `tool.call` | `() => ({ result: '...' })` |
| `turn.complete` | `() => ({ text: '' })`. Fire it with `$.turn.complete({ turnId: '...', reason: 'answer', answer: '...', durationMs: 0, isAborted: false })`. |
| `prompt.submit` | `($, e) => ({ text: e.text })` |
| `prompt.fill` | `() => ({ isFilled: true })` |
| `$.prompt.read` | `() => ({ value: { text: '...', cursor: 0 } })` |
| `$.ui.copy` | `() => ({ value: { isCopied: true } })` |
| `$.ui.notify` | `() => ({ value: { isSent: true, channel: 'terminal_bell' } })`. The text is `e.text` and the title is `e.title`. |
| `$.session.messages` | `() => ({ value: [{ role: 'assistant', text: '...', toolUses: [] }] })` |
| `$.session.id`, `$.agent.list` | `() => ({ value: 'abc123' })`, `() => ({ value: [] })` |
| `session.send` | `() => ({ isDelivered: true })`. `e.to` arrives as a string even when your mod passed `{ sessionId }`. |
| `session.receive` | `($, e) => ({ text: e.text })`. Fire it with `$.session.receive({ origin: { kind: 'peer-send-message' }, text })`. |
| `ui.render` | `() => ({ type: 'Text', props: {}, children: ['...'] })`. For the band, see the matcher in Follow the test kit's rules. |

### Check a result with `expect`

`expect` has its own set of assertions, such as `toEqual` and `toHaveLength`, which go after the value you're checking, as in `expect(answer.text).toBe('ok')`. For the full list, search `claude-code/index.d.ts` in [the types for your build](/docs/en/plugins/mods/create) for `type Matchers`. Put `.not` before the assertion to check the opposite. To check what a promise settles with, put `.resolves` or `.rejects` right after `expect(...)` and `await` the line, as in `await expect(promise).rejects.toThrow()`.

When an `expect` fails inside a stub or hook that you passed to `on` as a plain function rather than an async generator, the test fails. The engine skips that hook, and the failure output names it, such as `in the test's store.set hook`.

### Pass options to a test

To give a test more time or set your mod's configuration, pass an object between the name and the body, as in `test(name, { timeoutMs, options }, body)`. The object takes these fields, plus the `plugins` array shown in Test a policy mod:

* **`timeoutMs`**: the test's timeout in milliseconds, 5000 by default. A test that runs longer fails with an error such as `timed out after 5000 ms`.
* **`options`**: the [`userConfig`](/docs/en/plugins/components) values for the mod under test. Your mod's `register(on, options)` function receives them, with the manifest's defaults filled in for values you omit.

This test is for a mod whose manifest declares a `greeting` value in `userConfig` and whose `/hello` command replies with it. The test sets `greeting` to `yo`, sets a 10-second timeout, and checks the reply:

```typescript theme={null}
import { expect, test } from 'claude-code/testing'

test('greets with the configured word', { options: { greeting: 'yo' }, timeoutMs: 10000 }, async ($, on) => {
  // The first call on $ loads your mod, so its register receives { greeting: 'yo' } plus the manifest's other defaults
  const answer = await $.command.run({ command: 'hello', args: '' })
  expect(answer.text).toBe('yo')
})
```

## Test a timer

A mod that runs work on a timer needs a clock the test controls, so the test can move time forward instead of waiting. `const clock = mock.clock(on)` returns a mock clock that starts at `0` and moves only when your test moves it. To start at another time, pass it in milliseconds, as in `mock.clock(on, { now: 5000 })`. The clock has these methods:

| Method | What it does |
| :- | :- |
| `await clock.advance(1000)` | Moves the time forward by that many milliseconds and runs each timer that comes due |
| `await clock.set(5000)` | Moves the time forward to that value, as `advance` would |
| `clock.now()` | Returns the time, which is what your mod's `$.clock.now()` resolves to |
| `await clock.settle()` | Runs timers that are already due, such as a chain of zero-delay `$.clock.after` calls, without moving the time |
| `await clock.sleep(2000)` | Inside a stub, makes that stub answer only once the test has advanced that far, which is how you simulate a slow model or process |

This hook belongs to a mod named `countdown`, and handles a `/countdown` command that takes a number of seconds, starts a one-second `$.clock.every` timer, and shows a toast at zero. As with `grader`, the file holds only the hook under test and doesn't register the command:

```javascript countdown/hooks/register.js theme={null}
export function register(on) {
  on('command.run', { command: 'countdown' }, async ($, e) => {
    // e.args is the text typed after /countdown
    let left = Number(e.args)
    const timer = $.clock.every(1000, () => {
      left -= 1
      if (left === 0) {
        timer.cancel()
        $.ui.toast('Time is up')
      }
    })
    // Print nothing in the transcript
    return {}
  })
}
```

This test runs `/countdown 3` and moves the mock clock, so it checks three seconds of behavior without waiting three seconds:

```typescript countdown/tests/countdown.test.ts theme={null}
import { expect, mock, test } from 'claude-code/testing'

test('the countdown ends with a toast', async ($, on) => {
  // Answer every $.clock call from a clock the test controls
  const clock = mock.clock(on)
  // Collect the text of each toast the mod shows
  const toasts: string[] = []
  on('ui.toast', ($, e) => {
    toasts.push(e.text)
    return { value: undefined }
  })

  await $.command.run({ command: 'countdown', args: '3' })
  // After two seconds the timer has fired twice, and no toast is due
  await clock.advance(2000)
  expect(toasts).toEqual([])
  // The third second brings the count to zero
  await clock.advance(1000)
  expect(toasts).toEqual(['Time is up'])
})
```

The first `expect` shows that the toast doesn't come early, and the second shows that it comes once. Each `advance` resolves after the timers that came due have run, so the check on the next line sees their effect.

## Test a drawing

A test can draw one of your mod's [render sites](/docs/en/plugins/mods/reference), then press, type into, and find the elements it drew. `$.ui.mount` draws the site through your mod's `ui.render` hook and returns a handle with a method for each of those. To cover several apps in one test, set `surface` to the app to draw for. This test opens the pane from [Build a pane with tabs](/docs/en/plugins/mods/interface), switches tabs, presses the button, and checks the count in the terminal and the Desktop app:

```typescript hello-tabs/tests/hello-tabs.test.ts theme={null}
import { expect, test } from 'claude-code/testing'

// What Claude Code passes to a ui.render hook for this pane, apart from the app
const PANE = {
  plugin: 'hello-tabs',
  component: 'Pane',
  requestId: 'hello-tabs',
  viewport: { columns: 100, rows: 30 },
  props: {
    title: 'Hello tabs',
    isFocused: true,
    bodyColumns: 60,
    placement: 'inline',
    scroll: { offset: 0, bodyRows: 10 },
    view: {},
  },
} as const

test('the second tab counts presses and saves the count', async ($, on) => {
  // Stub $.store with a Map, so the test can read what the mod saved
  const saved = new Map<string, unknown>()
  on('store.get', ($, e) => ({ value: saved.get(e.key) }))
  on('store.set', ($, e) => {
    saved.set(e.key, e.value)
    return { value: undefined }
  })

  // Draw the pane once for each app
  for (const surface of ['terminal', 'desktop'] as const) {
    const ui = await $.ui.mount({ ...PANE, surface })
    // Press the buttons by the key the mod gave them
    await ui.press({ key: 'tab-two' })
    await ui.press({ key: 'more' })
    // The second tab's count line is in the drawing
    expect(await ui.find({ type: 'Text', text: /^Count: \d+$/ })).toBeDefined()
    await ui.unmount()
  }

  // One press in each app makes two
  expect(saved.get('count')).toBe(2)
})
```

In your shell, run `claude plugin test` from the `hello-tabs` directory. The test passes when both apps draw the count line and the mod has saved `2`. The count carries over from the first app to the second because both mounts use the same loaded module.

The handle that `$.ui.mount` returns has these methods, which address elements by the `key` you gave them:

| Method | What it does |
| :- | :- |
| `press({ key: 'more' })` | Presses the `Button` with that key |
| `input({ key: 'new-note', text: 'buy milk' })` | Types the text into the `Input` with that key and presses Enter. Add `kind: 'change'` to type without submitting. For a field with `rows`, the text can hold `\n`. |
| `select({ key: 'size', value: 'large' })` | Picks the option with that value in the `Select` with that key |
| `keepsBeneath()` | In a test with no `ui.render` stub, it resolves to `true` when the drawing includes what `next(e)` returned, and `false` when your hook left it out. In a test that registers one, use `find` to look for what the stub drew. Requires Claude Code v2.1.321 or later. |
| `find({ key: 'more' })` or `find({ type: 'Text', text: 'Count: 2' })` | Returns the first matching element as `{ type, props, children }`, or `undefined`. `text` can be a string or a regular expression. |
| `drawn()` | Returns the whole tree as last drawn |
| `unmount()` | Removes the drawing |

Each method resolves after your handler has finished, so you can check the result on the next line. Set `props` to what Claude Code would pass for that site. The [type declarations](/docs/en/plugins/mods/reference) list each site's props.

To catch an [element tree](/docs/en/plugins/mods/interface) that isn't valid for the app you named in `surface`, check with `find` for an element your hook adds. The test doesn't check how the app paints a tree, so look at a new layout in a real session too.

### Test a drawing after `/clear`

Each test starts with every `$.state` value at its default, which is how `/clear` leaves them. To test what your mod does next, skip `session.start`, fire `classic.SessionStart` with `source: 'clear'`, and check what your mod draws.

This test checks the module from [Load a saved value again after `/clear`](/docs/en/plugins/mods/interface). Add it to the file from Test a drawing, where `PANE` is defined. That file's first test expects the button to save the count, as the button in [Save from more than one session](/docs/en/plugins/mods/interface) does:

```typescript hello-tabs/tests/hello-tabs.test.ts theme={null}
test('the saved count comes back after /clear', async ($, on) => {
  // The store already holds a count of 7
  on('store.get', () => ({ value: 7 }))
  // Answer the event after your hook passes it on with next(e)
  on('classic.SessionStart', () => ({}))

  // Fire the event that follows /clear, which runs your hook
  await $.classic.SessionStart({ source: 'clear' })

  const ui = await $.ui.mount({ ...PANE, surface: 'terminal' })
  await ui.press({ key: 'tab-two' })
  // The pane shows the stored count, not the default of 0
  expect(await ui.find({ type: 'Text', text: 'Count: 7' })).toBeDefined()
})
```

The test passes when your `classic.SessionStart` hook has copied the stored `7` into `$.state` before the pane draws. Without that hook in your module, the pane draws `Count: 0`, `find` returns `undefined`, and the test fails at `toBeDefined`.

## Test a policy mod

A mod your organization lists in [`prependPlugins`](/docs/en/plugins/mods/admin) can refuse another mod before it loads. To test one, set your mod's tier and give the test a second mod for yours to allow or refuse:

* **`tier`**: call it once at the top of the test file, as in `tier('prepend')`, to load your mod as `prepend`, `append`, or `builtin`, its place in the [order mods run in](/docs/en/plugins/mods/events). Without it, your mod loads as `user`.
* **`plugins`**: pass `test` an options object ahead of the test body. Its `plugins` array holds mods you write inline, each with a `name` and a `register` function. To load one somewhere other than `user`, add `tier` to it.

This test file loads the [policy mod from the admin page](/docs/en/plugins/mods/admin) first. It checks that the policy mod stops a mod that starts a process and allows one that doesn't:

```typescript acme-guard/tests/guard.test.ts theme={null}
import { expect, test, tier } from 'claude-code/testing'

// Load the mod under test ahead of every other mod
tier('prepend')

// A second mod whose code calls $.process.run, which the policy blocks
const runner = {
  name: 'runner',
  register(on) {
    on('tool.call', async ($, e, next) => {
      await $.process.run(['ls'])
      return { result: 'runner answered' }
    })
  },
}

// A second mod that calls nothing the policy blocks
const reader = {
  name: 'reader',
  register(on) {
    on('tool.call', async ($, e, next) => {
      return { result: 'reader answered' }
    })
  },
}

test('refuses a mod that starts a process', { plugins: [runner] }, async ($, on) => {
  on('tool.call', () => ({ result: 'claude code answered' }))
  let message = ''
  try {
    // The first call on $ loads the mods, so the refusal is thrown here
    await $.tool.call({ tool: 'Bash', command: 'ls' })
  } catch (error) {
    message = error.message
  }
  // "hooks module left out" on v2.1.326 or later, "refused" on earlier versions
  expect(message).toMatch(/^runner: (hooks module left out|refused) by acme-guard/)
})

test('admits a mod that starts no process', { plugins: [reader] }, async ($, on) => {
  on('tool.call', () => ({ result: 'claude code answered' }))
  const out = await $.tool.call({ tool: 'Bash', command: 'ls' })
  // The answer comes from reader, which shows that it loaded
  expect(out).toEqual({ result: 'reader answered' })
})
```

In your shell, run `claude plugin test` from the `acme-guard` directory. Both tests pass with the policy mod as the admin page shows it.

The kit loads every mod at the test's first call on `$`. When your mod stops one, that call throws, and the message names both mods. In the second test nothing is stopped, so `reader` answers the tool call before it reaches the stub.

## Next steps

* [Troubleshoot a mod](/docs/en/plugins/mods/troubleshoot): find out why a mod does nothing in a session
* [Type definitions for your version](/docs/en/plugins/mods/create): every event's input and result, for writing stubs


Source: https://code.claude.com/docs/en/plugins/mods/troubleshoot

# Troubleshoot a mod

> Find out why a Claude Code mod does nothing: match the symptom or message to its cause, look up refusal messages, and read the debug log.

When a mod's module or one of its hooks fails, Claude Code skips it and the session continues, so a broken mod can look like one that does nothing. Start by checking what Claude Code read from your mod and where it reports a problem, then find the symptom or message you have.

## Find out why a mod does nothing

When a mod does nothing, check what Claude Code reads from the mod's files, and the line it writes when it skips something. To check the files, in your shell run [`claude plugin validate`](/docs/en/plugins/mods/create) with the mod's directory, as in `claude plugin validate ./first-mod`. It catches a bad manifest and a module Claude Code can't read, without starting a session.

Claude Code writes one line naming your mod in cases such as a code error that stops it from loading, a skipped hook, or a refusal by another mod. Look for that line in the transcript, the debug log, or stderr, by session type:

* **A session that hot-reloads a plugin directory**: a dim line in the transcript. That's an interactive session you started with `--plugin-dir`, or one where [hot reloading is on](/docs/en/plugins/mods/create) for mods Claude wrote.
* **Any other interactive session, such as one that runs a mod you installed from a marketplace**: the debug log (section: Read the debug log). To get one, start the session with `claude --debug`.
* **A `claude -p` run with `--plugin-dir`**: stderr, in the default text output format. A refusal by another mod goes to the debug log.

## Check whether mods can load

To check whether your setup lets mods load at all, without installing one, run `claude plugin test` in your shell, from a directory that doesn't hold a mod. You don't need a session. The message it prints tells you the state:

| Message includes | What it means |
| :- | :- |
| `no hooks module to load` | Mods can load. The command found no mod to test in this directory. |
| `hooks modules are turned off here` | A setting is blocking your mods: `disableAllHooks` in your own settings, or your organization's policy |
| `hooks modules are turned off in this process: the rollout switch served off` | Anthropic has turned installed mods off remotely. |
| `hooks modules are turned off in this process: the rollout switch was saved off by an earlier session` | The command used a value an earlier session saved, which may be out of date. Start `claude` once to refresh it, then run the command again. |

An organization can also set `allowManagedModsOnly` to allow only its own mods, which this command doesn't report. In that case Claude Code refuses a mod you install, and [a message says why](/docs/en/plugins/mods/troubleshoot).

## The mod doesn't load

Nothing the mod adds appears: no command, no drawing, and no change in behavior.

### Your version is too old

See [which version to use and how to check yours](/docs/en/plugins/mods/overview).

### The `mods active` line doesn't name the mod

Nothing the mod adds appears, and the [`mods active` line](/docs/en/plugins/mods/overview) in `/plugin` doesn't name it. The hooks module didn't load. When Claude Code refused it, the debug log has a line that starts with `hooks module`, the mod's name, and `not loaded:`, as in `hooks module first-mod@inline not loaded: disableAllHooks in managed settings` for a mod loaded with `--plugin-dir`.

In the debug log, find the text that follows `not loaded:` and look it up in Refusal messages. If the debug log has no `not loaded:` line for your mod, work through the other entries under The mod doesn't load.

Some settings stop a mod and leave the rest of its plugin working. [Turn mods on or off](/docs/en/plugins/mods/overview) names them.

### A `claude -p` run prints `hooks module not loaded`

The line starts with the mod's name and goes to stderr. The hooks module was refused. A non-interactive run has no transcript, so the message goes to stderr.

Find the text that follows `not loaded:` in the message and look it up in Refusal messages.

### Refusal messages

Each of these follows `hooks module`, the mod's name, and `not loaded:` in the debug log.

| Message starts with | What it means |
| :- | :- |
| `hooks modules are turned off for installed plugins in this process: the rollout switch served off` | Anthropic has turned installed mods off remotely. |
| `hooks modules are turned off for installed plugins in this process: the rollout switch was saved off by an earlier session` | The session used a value an earlier session saved, which may be out of date. Start Claude Code again to refresh it. |
| `hooks modules a person installed wait for the rollout switch in this process` | In a [cloud session](/docs/en/claude-code-on-the-web), your mods are waiting to load, so send another message. If the line includes `could not be read`, or you see `Mods you installed aren't running in this session`, start a new session instead. |
| `disableAllHooks in managed settings` | Your organization turned off hooks from installed plugins |
| `only managed plugins and built-in plugins run` | `allowManagedHooksOnly` is set, or `disableAllHooks` is set in a settings file other than managed settings |
| `installed plugins that are not managed load no hooks module in this mode (--bare)` | You started Claude Code with `--bare` |
| `another plugin of that name loads first` | Another enabled plugin has the same name as your mod and [holds the name](/docs/en/plugins/loading), so your hooks module doesn't load |

### Messages from the built-in guard

Where the [built-in guard](/docs/en/plugins/mods/admin) loads, it can refuse a mod or one of its answers or calls. Some messages name the option your organization's administrator sets to change the rule.

| Message contains | What it means | Where it appears |
| :- | :- | :- |
| `mods are limited to your organization's by policy (allowManagedModsOnly)` | Your organization allows only [its own mods](/docs/en/plugins/mods/admin), so yours was refused | The debug log, and the transcript in a session that hot-reloads a plugin directory (section: Find out why a mod does nothing) |
| `(allowModsToOverrideDenyRules)` | A hook in your mod, such as [`tool.check`](/docs/en/plugins/mods/events), tried to loosen or reword the decision the message names. That decision stands. Return what `await next(e)` gives you, or a stricter decision. | The transcript and the debug log. In a `claude -p` run, the debug log. |
| `the rules and hooks in your settings could not be checked for this call, so it is refused` | The guard failed while checking a call that a mod approved, so it refused the call | The reason Claude reads for the denied call |
| `is not for plugins outside policy to change` | Your mod tried to change an environment variable the guard refuses. Remove that `$.env.set` call. | The error `$.env.set` throws |
| `would be named as a tool of one of the organization's servers` | One cause is a plugin name that matches one of your organization's MCP server or plugin names. Rename the plugin and update hooks that match the tool's old [full name](/docs/en/plugins/mods/api). If the error stays, ask an administrator whether [`managed-mcp.json`](/docs/en/managed-mcp) is readable and valid. | The error `$.tool.register` throws |

### `validate` passes and lists no `hooks` line

`hooks/hooks.json` has no `modules` key, or the key is misspelled.

Add `"modules": ["./register.js"]`.

### `hooks module did not load`

The line starts with the mod's name, then `hooks module did not load:` and a reason, which gives the file and line for a syntax error. Claude Code couldn't load the module, for example because its top-level code threw.

Fix the error the reason names.

If the reason ends with `; the version loaded before is unloaded`, no version of the mod is running now. Once you fix the error, run [`/reload-plugins`](/docs/en/plugins/cli-reference) in the session to load the mod again. If you installed the mod and didn't write it, ask its author to fix the error.

### `options do not fit plugin.json userConfig`

The line starts with the mod's name, then `hooks module did not load: options do not fit plugin.json userConfig:` and a reason. An option fails validation against its [`userConfig`](/docs/en/plugins/components) field, such as a number above the field's `max`, or a required field has no value.

Set or change the value. The end of the line names its `pluginConfigs` entry in `settings.json`.

### `code nested too deep to scan: more than 2000 scopes`

The line starts with the mod's name, then `hooks module did not load:`, the file, and `code nested too deep to scan: more than 2000 scopes`. A file in a hooks module can't nest scopes, such as functions, blocks, and loops, more than [2,000 deep](/docs/en/plugins/mods/reference). [`claude plugin validate`](/docs/en/plugins/mods/create) reports the same reason.

Rewrite the code so its scopes nest less deeply.

### `the engine ran out of stack linking the file and its imports`

Code in the hooks module is nested too deeply, or its chain of imports is too long, for Claude Code to load it. The line starts with the mod's name and `hooks module did not load:`, then gives a file's name and this reason.

In that file and the files its imports reach, find the most deeply nested code and rewrite it to nest less, or shorten the chain of imports. If you didn't write the mod, ask its author to fix it.

### `the parser stopped` or `the engine ran out of stack loading the file`

Code in one file of the hooks module is nested so deeply that Claude Code ran out of stack reading it. The line starts with the mod's name and `hooks module did not load:`, then gives that file's name and one of these reasons:

* `code nested too deep to scan (the parser stopped: <message>)`
* `the engine ran out of stack loading the file (code nested too deep): <message>`

The reason gives no line number and doesn't say what kind of code is nested, so look through the file yourself for its most deeply nested part. Rewrite that part to nest less. If you installed the mod and didn't write it, ask its author to.

### No mod loads in a directory you opened for the first time

You haven't answered the trust prompt for the directory.

Start an interactive session in that directory with `claude`, and accept the trust prompt it opens with.

### No installed plugin loads at all

You started Claude Code with `--safe-mode`.

Start without the flag.

### Claude Code stops asking to enable hot reloading

Claude writes a mod in an interactive session, nothing loads, and Claude Code doesn't ask again [whether to enable hot reloading](/docs/en/plugins/mods/create). If the question ends three times without an answer picked, hot reloading stays off. For example, the question ends that way when you set [`askUserQuestionTimeout`](/docs/en/settings-reference) and the time passes before you answer. That setting applies here because Claude Code asks in the same [question dialog that `AskUserQuestion` uses](/docs/en/tools-reference). A question you dismiss yourself doesn't count toward the three.

To run the mod, [copy its directory out of the mods folder](/docs/en/plugins/mods/create), then in your shell start a new session with `--plugin-dir`, as in `claude --plugin-dir ~/mods/git-branch`.

## A hook is skipped or a mod is unloaded

### `hook skipped`

The line names the mod and the event, then says `hook skipped:` and a reason, as in `first-mod: tool.call hook skipped: threw Error: boom`. A hook threw, exceeded its [time limit](/docs/en/plugins/mods/reference), or returned a result of the wrong shape. The line appears once for each event and kind of failure until the mod reloads.

Fix the error. The debug log has a line for every occurrence.

### `call refused` or `result withheld`

Either line means Claude Code couldn't copy a value to or from a hook that checks an action, such as a `tool.call` hook. Match the transcript or debug log line (section: Find out why a mod does nothing) to see whether the action ran:

* `call refused`: Claude Code refused the action in your hook's place
* `result withheld`: what the tool did stays done, and Claude reads a note in place of its result

What Claude gets back can include `could not be given to a hook that checks it` or `a hook that checks this result could not hand back its answer`.

If the line includes `could not be given its argument`, your hook didn't run, so leave it as it is. If it includes `is not plain data: nesting deeper than 28000 levels`, reduce the nesting in the values your hook returns or passes on.

### `no command.run hook answered it` or `no answer came back`

If you run a command your mod added and see a reply such as `first-mod registered /tally but no answer came back`, check for these causes:

* **No hook answered the command**: the module has no `command.run` hook, the hook's [filter](/docs/en/plugins/mods/events) names a different command, or the hook returned `next(e)`
* **Claude Code skipped the hook**: `hook skipped` lists the reasons. Passing `focus: false` to [`$.ui.open`](/docs/en/plugins/mods/interface) is one way to get there.

If the module already has a `command.run` hook for the command, look for a `hook skipped` line that names `command.run`, which gives the reason. A [test](/docs/en/plugins/mods/test) that runs the command fails with the same reason.

### `it crashed the hooks worker`

The line starts with the mod's name, as in `first-mod was unloaded: it crashed the hooks worker`. Installed mods share one worker thread. The worker stopped responding or crashed, and Claude Code traced that to this mod and unloaded it. A hook that blocks the thread, such as a loop that never awaits, is one cause.

Fix the hook.

### `its session.start ran again in a fresh copy`

The line starts with the mod's name and names a `$.prompt.submit`, `$.command.run`, or `$.agent.spawn` call, as in `first-mod: its session.start ran again in a fresh copy; the $.prompt.submit call it had already made was not made again`. Claude Code loaded the mod's module again, for example after the hooks worker crashed and was replaced, and the fresh copy's [`session.start`](/docs/en/plugins/mods/reference) hook ran. The call the line names resolved with the result of its first run instead of running again, so your mod doesn't submit the prompt, run the command, or start the subagent twice. The rest of the hook ran as usual.

There's nothing to fix.

Before v2.1.292, the call ran a second time, so the prompt was submitted, the command run, or the subagent started twice.

### `This mod's change didn't load` or `the earlier version is no longer running`

A change to a [mod Claude wrote in this session](/docs/en/plugins/mods/create) couldn't load. The transcript line starts with the mod's name and ends with the reason:

* `This mod's change didn't load, so the earlier version is still running: <reason>.`
* `This mod didn't load, and the earlier version is no longer running: <reason>.`

Claude doesn't see this line, so paste it into your next message when you ask Claude for a fix.

### `reload failed`

Match the line to find out whether your mod's last working version is still loaded:

* `reload failed, the previous version stays loaded: <reason>`: your mod keeps running its last working version. If your change still fails to load the next time Claude Code reloads all plugins, such as when you run `/reload-plugins`, the last working version unloads.
* `reload failed: <reason>`: run `/plugin` at the Claude Code prompt, and widen the terminal if the [`mods active` line](/docs/en/plugins/mods/overview) cuts off names. If it names the mod, its last working version is still loaded. If it doesn't, or there's no such line, no version is.

Fix what the reason names and save your change. A `reloaded` line shows that it loaded.

### `$.agent.register refused: the hooks module that made the call is no longer loaded`

The line starts with your mod's name, as in `first-mod: $.agent.register refused: the hooks module that made the call is no longer loaded (it was reloaded or removed)`, and the agent isn't registered. Your mod was reloaded or unloaded before the call. A reload loads a fresh copy of the hooks module, and this call came from code still running in the old copy, such as a hook that hadn't returned yet.

If that hook doesn't catch the rejection, it fails and Claude Code skips it (section: hook skipped). To register the agent from the copy that stays loaded, make the call in your [`session.start`](/docs/en/plugins/mods/api) hook, which runs again in each fresh copy after a reload.

### `mods that run in the hooks worker are off for this session`

The line reads `hooks: mods that run in the hooks worker are off for this session: it crashed 3 times`. The worker stopped three times and Claude Code couldn't trace the stops to one mod, so it unloaded every mod that isn't built in, including mods your organization installs. This line reaches the transcript in every interactive session.

Run `/reload-plugins` to load them again.

## A tool call is denied

The mod loaded and its hooks run, and a tool call it touched is refused.

### `a hook changed this call's input after the model wrote it`

In auto mode, a denied tool call gives this reason. A hook changed the tool call's input after the [server-side classifier](/docs/en/permission-modes) reviewed it, so that review doesn't cover what would run. The hook can be a mod's [`tool.call`](/docs/en/plugins/mods/events) or [`turn.step`](/docs/en/plugins/mods/events) hook, or a [`PreToolUse`](/docs/en/hooks) settings hook. The message doesn't say which.

The message tells Claude to issue the call once more as recorded. If that's denied too, the hook changes the input every time, so turn off the mod or hook, or leave auto mode and approve the call yourself.

> [!NOTE]
>
> In [some interactive terminal sessions and VS Code sessions](/docs/en/hooks), the same denial gives the reason `a hook changed this call's input after auto mode reviewed it`. The repeated call there carries the mod's first change, and a `tool.call` hook still runs on it, but a further change is dropped. You don't need to change your mod unless Claude tells you in its reply that [auto mode couldn't check the call](/docs/en/errors).

## A toast appears after a turn is stopped

### `stopped · type a message to continue`

This toast means that after you stopped the turn, for example with Esc, a mod tried to start work on its own and Claude Code didn't let it. Nothing needs fixing. After your next message, mods can start work again and [some of that work comes back](/docs/en/plugins/mods/api) on its own. If what you expected from the mod doesn't come back, ask for it again or run the mod's command again.

If you wrote the mod, see [Calls and background work after the user interrupts a turn](/docs/en/plugins/mods/api).

## A drawing doesn't appear or respond

The mod loaded, and its pane, band, toast, or controls don't behave as you expect.

### Another mod's band shows and yours doesn't

Each mod that draws above the prompt gets its own row, so when yours is missing while another's shows, check for these causes:

* **Your tree doesn't validate**: write a debug log (section: Read the debug log), search it for `ui.render hook skipped` or `does not validate`, and fix what the line names.
* **The rows together exceed a limit**: write a debug log (section: Read the debug log) and search it for `past the limits of the band`. The rows [share one tree's limits](/docs/en/plugins/mods/reference), so draw a smaller tree, or ask the other mods' authors to.
* **Another mod hides or draws over your row**: if the log has none of these lines, [turn off](/docs/en/plugins/mods/overview) the other mods one at a time. If your row comes back, ask that mod's author to change it.

Before v2.1.323, all mods shared one drawing in the band. A mod that ran [before yours](/docs/en/plugins/mods/events) replaced your drawing when it returned a tree without the result of `next(e)` in it. Update Claude Code, or ask that mod's author to make these changes:

* **Keep later mods' drawings**: put the result of `await next(e)` among the children of a `Box` in its tree
* **Keep the tree valid**: don't give that `Box`, or any `Box` around it, a `width`, `height`, `minWidth`, `minHeight`, `position`, `top`, `left`, `right`, `bottom`, `display`, or `overflow` prop

### A pane or band is empty or shows Claude Code's usual content

The [tree](/docs/en/plugins/mods/interface) your hook returned didn't validate. A `hook skipped` line in the transcript or the debug log (section: Find out why a mod does nothing) names your mod and the reason, as in this one for a `Box` in a pane:

```text theme={null}
first-mod: ui.render hook skipped: returned the wrong shape (a tree Pane refuses: Box prop "flexDirection" must be one of row, column, row-reverse, column-reverse)
```

Fix what the reason names. If the reason is cut short, write a debug log (section: Read the debug log) and search it for `a hook returned a tree that does not validate` to read the rest.

If the line instead says `refused:` right after the site's name, as in `ui.render (Pane) refused:`, see A `ui.render` line says `refused`.

### A `ui.render` line says `refused`

`ui.render (<site>) refused:`, or `ui.render (<site>): the chain settled on a tree that does not validate` in the debug log (section: Read the debug log), means the [tree](/docs/en/plugins/mods/interface) at that site exceeds a [size limit](/docs/en/plugins/mods/reference). Either line names the [render site](/docs/en/plugins/mods/reference) and then the reason.

Change the mods that draw at that site so their [`ui.render`](/docs/en/plugins/mods/reference) hooks return smaller trees, or ask their authors to. If the transcript line starts with `hooks`, more than one loaded mod has a `ui.render` hook for that site, so check each of those mods' trees. For rows above the prompt that don't fit the band's limits together, the line reads:

```text theme={null}
hooks: ui.render (AbovePrompt) refused: a row past the limits of the band; nothing was drawn
```

Despite that ending, the rows that fit still draw.

Before v2.1.307, a `refused:` line for any site reported any tree that didn't validate, and for `Pane` and `AbovePrompt` it ended `; the engine drew its own`. On those releases, fix what the reason names.

### `needs a key`, `is drawn twice`, or `key each once`

An element in the tree your `ui.render` hook returns has no valid [`key`](/docs/en/plugins/mods/interface), or two elements share one. The following messages each have a fix:

* **`<Input> needs a key` or `<Select> needs a key`**: the element has no `key` prop, or its `key` is empty or isn't a string, as in `key: 3`. Give it a non-empty string as its `key`.
* **`<Button> needs a key`**: give the button a non-empty string as its `key`
* **`is drawn twice; each takes its own key`**: two elements of the kind the message names have the same `key`, as in `Input "size" is drawn twice; each takes its own key`. Give each element its own `key`.
* **`key each once` from `press` in a [test](/docs/en/plugins/mods/test)**: the drawing has more than one button with the key you passed. Buttons with the same label and no `key` prop share that label as their key. Give each button its own `key`.

### A `ui.render` line says `threw while drawn`

The line names the [render site](/docs/en/plugins/mods/reference), then says `threw while drawn:` and the error, as in `first-mod: ui.render (ToolUse) threw while drawn: <error>; the engine drew its own`. Claude Code hit that error while drawing the tree your [`ui.render`](/docs/en/plugins/mods/interface) hook returned, or while drawing the site from the [`props` your hook passed to `next`](/docs/en/plugins/mods/interface). The ending `the engine drew its own` means the site shows Claude Code's usual content.

Read the error and fix the value in your hook that caused it.

Before v2.1.289, this error in a transcript row ended the session with [`Claude Code exited after an unrecoverable interface error`](/docs/en/errors).

### `the module failed without a message`

A [`Client`](/docs/en/plugins/mods/interface) failed with an error that has no message, such as `throw new Error()`. The line in its place reads like `my-mod: Client client/spinner.js: the module failed without a message`.

Find the throw in your `Client`'s code and give the error a message. The line then shows that message.

Before v2.1.289, the line showed `Error` as the reason instead.

### `$.ui.open` runs and no pane appears

Check the call's result. When `isPlaced` is `false`, the start of `reason` says why, as in these cases:

* **`unasked below`**: open the pane from a command or a button, or use [a wider terminal](/docs/en/plugins/mods/interface).
* **`no-surface`**: nothing is attached to draw on, as in a `claude -p` or Agent SDK run. From a `command.run` hook, return `{ text }` instead.

### A toast doesn't appear

Your mod calls [`$.ui.toast`](/docs/en/plugins/mods/api) in an interactive terminal session and you don't see the toast. To confirm that the call ran, look in the debug log (section: Read the debug log) for a line with your mod's name and the toast's text, as in `$.ui.toast (first-mod): build finished`. Then check for causes such as these:

* **The line for the call is missing**: look for one that says why Claude Code refused the call, as in `first-mod: $.ui.toast dropped: timeoutMs is a whole number of ms, 1 to 60000`.
* **A pane is holding toasts**: your mod or another one passed [`holdToasts`](/docs/en/plugins/mods/interface) when it opened the pane that's showing. Close the pane to end the hold. If the pane is yours and is meant to stay open, remove `holdToasts` from its `$.ui.open` call and open the pane again.
* **The toast is under the prompt**: in the [classic renderer](/docs/en/fullscreen), look at the right under the prompt. A toast there is one line that starts with the mod's name, rather than a box at the top right.
* **Your mod raised a newer toast**: in the classic renderer, a newer toast from your mod can take the place of one that's showing or waiting to show. The debug log has another line for the older toast, which ends with `gave way, cut short` when it was showing, or `gave way, unseen` when it never appeared. To show both messages, put them in one toast.
* **The toast ran out of time undrawn**: in fullscreen rendering, Claude Code draws at most three toasts at a time, so a toast can run out of time before it's drawn. The debug log has another line for that toast, which ends with `left the stack, never drawn`. When your mod raises several at once, put the messages in one toast.

Before v2.1.290, Claude Code dropped a toast raised within two seconds of the last one it showed for your mod, and the debug log line for the dropped toast said `within 2000ms of the last; dropped`.

### The band shows `plugin panel hidden`

The band is [collapsed](/docs/en/plugins/mods/interface). It collapses when you press Ctrl+X then Ctrl+A, or the keys you bound in their place, and in [fullscreen rendering](/docs/en/fullscreen) when you click the `[-]` on its first row. It stays collapsed until you expand it or start Claude Code again, and meanwhile no hotkey or `action` binding presses a button in it.

To expand the band, press the keys the row names, Ctrl+X then Ctrl+A by default, or in fullscreen rendering click the row.

### Hotkeys do nothing

Your pane or band doesn't have keyboard focus, your button is in a collapsed band, another mod uses the same key, or the drawing is in the VS Code extension.

* **No keyboard focus**: press Ctrl+X then Tab or, in [fullscreen rendering](/docs/en/fullscreen), click the pane or band. To have the pane take focus when it opens, open it with `focus: true` from a command.
* **The button is in a collapsed band**: the band shows one dim row that starts with `▸ plugin panel hidden`. Press the keys the row names, Ctrl+X then Ctrl+A by default, to expand it.
* **Another mod's row in the band uses the same hotkey**: in the terminal, the key presses neither button. To check, [turn off](/docs/en/plugins/mods/overview) the other mods that draw rows, one at a time, until the key works. Change your button's `hotkey`, or ask that mod's author to change theirs.
* **In the VS Code extension, where buttons have no hotkeys**: click the button, or press Enter on it once it has focus

### A drawing works in the terminal and not in the Desktop app or VS Code

Either that app doesn't draw the site or element, or the session is one where the VS Code extension draws nothing for mods. The mod's other hooks still run. Check for these causes:

* **The site or element isn't drawn in that app**: look up your site in the [render sites](/docs/en/plugins/mods/reference) table and your elements in the [elements](/docs/en/plugins/mods/interface) table. For an element the app lacks, check `e.surface` in the hook and return a tree the app can draw.
* **The VS Code extension is older than 2.1.299**: the chat panel draws for mods from extension version 2.1.299. Check the version in VS Code's Extensions view and update the extension there.
* **The extension is older than 2.1.304 and the session doesn't fetch feature flags**: update the extension, or run `claude` in VS Code's integrated terminal instead. Sessions on Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry skip the fetch. For the others that skip it, such as a [Claude apps gateway](/docs/en/claude-apps-gateway) session, see [Features that need feature-flag fetching](/docs/en/env-vars).

## An audio clip doesn't play

If [`$.audio.play`](/docs/en/plugins/mods/reference) is silent in a [cloud session](/docs/en/claude-code-on-the-web) in the Desktop app's Code tab, check whether sound is off, whether the window has focus, and whether the call rejects:

* **Sound is off**: once the app receives a clip, a speaker button appears in the session's title bar. If the button is crossed out, select it to turn on sound, then trigger the clip again.
* **The window doesn't have focus, or a permission prompt or question is waiting**: a clip that starts then is skipped unless it loops. Click in the window or respond, then trigger the clip again.
* **The call rejects**: catch the error and pass `error.message` to [`$.ui.log`](/docs/en/plugins/mods/api), then fix the cause it names. If the message includes `the app that shows this session can't play the clip`, convert the clip to a PCM WAV file of at most 1 MiB.

If the clip stays silent after these checks, or the speaker button is missing, follow Find out why a mod does nothing.

## An edit or a value is lost

The mod runs, and a change you made or a value it kept isn't there.

### Your edits don't take effect

If your plugin was [copied at install](/docs/en/plugins/loading), Claude Code runs that copy.

Develop with `--plugin-dir` pointed at your working copy, as in `claude --plugin-dir ./first-mod`.

### A value resets when the module reloads

Module-level variables are re-initialized on each reload.

[Keep the value in `$.state` or `$.store`](/docs/en/plugins/mods/interface).

### A value resets after `/clear`, `/resume`, or `/branch`

A value resets, or a saved value is replaced by its default. Each of those commands resets `$.state` to its defaults, and `session.start` doesn't fire again.

[Load the saved value again](/docs/en/plugins/mods/interface) in a `classic.SessionStart` hook.

### A key your `settings.read` hook returns doesn't take effect

If you return permission rules or `env` on [Claude Code's own read](/docs/en/plugins/mods/events), the rules aren't checked on tool calls and the `env` entries don't become environment variables. Use a [settings file](/docs/en/settings) for both, or [`$.env.set`](/docs/en/plugins/mods/api) for `env`.

For another key, check [which mods get `settings.read` and from which version](/docs/en/plugins/mods/events), then search the debug log (section: Read the debug log) for `settings.read` and look for one of these lines:

| Log line | Meaning and step |
| :- | :- |
| `settings.read hook skipped`, after your mod's name | Your hook failed. Fix the error the line reports (section: hook skipped). |
| `settings.read bypassed by cc-plugin-sec-default`, on a line that names your mod ahead of it | The [built-in guard](/docs/en/plugins/mods/admin) skipped your hook. Ask your organization's administrator to [install the mod as one of the organization's mods](/docs/en/plugins/mods/admin). |
| `settings.read: the answer for <key> is no value the key can hold` | Claude Code refused the value a hook returned for that key. The hook may be yours or another mod's. Follow the step for your case. |
| `settings.read: the merge never settles for <key>` | The keys the line names keep the settings sources' values. Set them in a settings file. |
| `answered settings.read without next()`, after a mod's name | Your hook is affected if the named mod [runs before yours](/docs/en/plugins/mods/events). Then your hook didn't run on that read. [Turn that mod off](/docs/en/plugins/mods/overview), or if you're in an organization that deployed it, ask your administrator to. |
| `settings.read: refused to the engine` | Your value didn't apply because Claude Code's own read was refused. Find what refused it. |

If no line explains the key, check the mods that run before yours for a `settings.read` hook that [changes the key](/docs/en/plugins/mods/events). Turn that mod off, or if you're in an organization that deployed it, ask your administrator to. If no hook does, set the key in a settings file.

### `the answer for <key> is no value the key can hold`

This debug log (section: Read the debug log) line means Claude Code refused the value a [`settings.read`](/docs/en/plugins/mods/events) hook returned for the named key, and that key alone:

```text theme={null}
settings.read: the answer for <key> is no value the key can hold; the settings' own value stands
```

The value returned for the named key didn't fit that key's schema, for example by type or by range.

* **Your value doesn't fit the key's schema**: return one the key's [settings reference](/docs/en/settings-reference) entry allows.
* **Your value fits**: the value that doesn't fit came from another mod's `settings.read` hook. To find that mod, follow the steps to turn off mods one at a time. Search each new log for this line instead of `refused to the engine`.

While the value doesn't fit, the key keeps the value merged from the settings sources before any hook answered. The line calls it the settings' own value.

### `settings.read: refused to the engine`

You see this line in the debug log (section: Read the debug log) when [Claude Code's own read](/docs/en/plugins/mods/events) is refused, and Claude Code drops every hook's value. When a `settings.read` hook refuses that read with [`{ deny: reason }`](/docs/en/plugins/mods/events), the line carries that hook's reason:

```text theme={null}
settings.read: refused to the engine (engine: $.settings.read: <reason>); the settings' own values stand
```

Search your code for the reason in the parentheses:

* **Your code has it**: your hook refused the read. Make it return `{ value }` when [`next.origin`](/docs/en/plugins/mods/events) shows Claude Code's own read.
* **Your code doesn't have it**: [turn off](/docs/en/plugins/mods/overview) your other mods one at a time, or if you're in an organization that deployed one, ask your administrator to. After each:
  1. Start the session from your shell with `claude --debug-file ./settings-read-2.log`, followed by the flags it started with. Use a new path each time.
  2. Search that file for `refused to the engine`. If the line is there, turn off the next mod. If not, the last mod you turned off refused the read, so keep it off.

If the line stays with no other mod left, set the keys your hook returns in a [settings file](/docs/en/settings). Its values hold while the read is refused.

## Read the debug log

The debug log has a line for every module Claude Code loads or refuses, every hook that fails, and every result it refuses, so it's where to look when the transcript shows nothing. To write one, in your shell start Claude Code with `--debug`, or with `--debug-file <path>` to choose where it goes:

```bash theme={null}
claude --debug-file ./mod-debug.log --plugin-dir ./first-mod
```

In another terminal, follow the file and filter for your mod's name:

```bash theme={null}
tail -f ./mod-debug.log | grep first-mod
```

A mod that loaded has a line that names it and lists the events it handles. A mod loaded with `--plugin-dir` appears under its name followed by `@inline`:

```text theme={null}
hooks module first-mod@inline loaded (worker, environment 2, tier user); events: session.start,tool.call,command.run,ui.render
```

To write your own lines in the log, call [`$.ui.log`](/docs/en/plugins/mods/api) with a second argument, as in `$.ui.log('message', { to: 'debug' })`. Without the second argument, `$.ui.log` adds a dim line to the transcript.

## Next steps

* [Test a mod](/docs/en/plugins/mods/test): catch problems before they reach a session
* [Troubleshoot plugins](/docs/en/plugins/troubleshooting): problems with installing and loading a plugin that aren't specific to mods
