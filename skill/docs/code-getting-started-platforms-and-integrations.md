Source: https://code.claude.com/docs/en/platforms

# Platforms and integrations

> Choose where to run Claude Code and what to connect it to. Compare the CLI, Desktop, VS Code, JetBrains, web, mobile, and integrations like Chrome, Slack, and CI/CD.

Claude Code runs the same underlying engine everywhere, but each surface is tuned for a different way of working. This page helps you pick the right platform for your workflow and connect the tools you already use.

## Where to run Claude Code

Choose a platform based on how you like to work and where your project lives. If your code is on a remote machine, run the CLI there or start an [SSH session](/docs/en/desktop-ssh) from Desktop.

| Platform | Best for | What you get |
| :- | :- | :- |
| [CLI](/docs/en/quickstart) | Terminal workflows, scripting, remote servers | Full feature set, [Agent SDK](/docs/en/headless), [computer use](/docs/en/computer-use) on macOS with a [supported plan](/docs/en/feature-availability), third-party providers |
| [Desktop](/docs/en/desktop) | Visual review, parallel sessions, managed setup | Diff viewer, app preview, [computer use](/docs/en/desktop) with a supported plan |
| [VS Code](/docs/en/vs-code) | Working inside VS Code without switching to a terminal | Inline diffs, integrated terminal, file context |
| [JetBrains](/docs/en/jetbrains) | Working inside IntelliJ, PyCharm, WebStorm, or other JetBrains IDEs | Diff viewer, selection sharing, terminal session |
| [Web](/docs/en/claude-code-on-the-web) | Long-running tasks that don't need much steering, or work that should continue when you're offline | Cloud, Anthropic-managed by default; continues after you disconnect |
| [Mobile](/docs/en/mobile) | Starting and monitoring tasks while away from your computer | Cloud sessions from the Claude app for iOS and Android, [Remote Control](/docs/en/remote-control) for local sessions |

The CLI is the most complete surface for terminal-native work: scripting and the Agent SDK are CLI-only. Desktop and the IDE extensions trade some CLI-only features for visual review and tighter editor integration. You can mix surfaces on the same project. Local sessions in the CLI, Desktop, and the IDE extensions read the same settings, `CLAUDE.md`, and `.mcp.json` files.

Third-party providers work in the CLI, [VS Code](/docs/en/vs-code), and [JetBrains](/docs/en/feature-availability), which runs the CLI in your IDE's terminal. [Desktop](/docs/en/desktop) can [connect through an LLM gateway](/docs/en/llm-gateway-connect). To run Desktop's Code tab on a supported cloud provider, such as [Amazon Bedrock](/docs/en/amazon-bedrock) or [Claude Platform on AWS](/docs/en/claude-platform-on-aws), use [Claude Desktop on 3P](https://claude.com/docs/third-party/claude-desktop/overview).

## Connect your tools

Integrations let Claude work with services outside your codebase.

| Integration | What it does | Use it for |
| :- | :- | :- |
| [Chrome](/docs/en/chrome) | Controls your browser with your logged-in sessions | Testing web apps, filling forms, automating sites without an API |
| [GitHub Actions](/docs/en/github-actions) | Runs Claude in your CI pipeline | Automated PR reviews, issue triage, scheduled maintenance |
| [GitLab CI/CD](/docs/en/gitlab-ci-cd) | Same as GitHub Actions for GitLab | CI-driven automation on GitLab |
| [Code Review](/docs/en/code-review) | Reviews every PR automatically | Catching bugs before human review |
| [Claude Tag](https://claude.com/docs/claude-tag) | Runs `@Claude` as your organization's shared identity with admin-configured access | Shared team access on Team and Enterprise plans |

For integrations not listed here, [MCP servers](/docs/en/mcp) and [connectors](/docs/en/desktop) let you connect almost anything: Linear, Notion, Google Drive, or your own internal APIs.

## Work when you are away from your terminal

Claude Code offers several ways to work when you're not at your terminal. They differ in what triggers the work, where Claude runs, and how much you need to set up.

| | Trigger | Claude runs on | Setup | Best for |
| :- | :- | :- | :- | :- |
| [Remote Control](/docs/en/remote-control) | Start or drive a session from [claude.ai/code](https://claude.ai/code) or the Claude mobile app | Your machine (CLI, Desktop, or VS Code) | Run [`claude remote-control` or `/remote-control`](/docs/en/remote-control) | Steering in-progress work from another device |
| [Channels](/docs/en/channels) | Push events from a chat app like Telegram or Discord, or your own server | Your machine (CLI) | [Install a channel plugin](/docs/en/channels) or [build your own](/docs/en/channels-reference) | Reacting to external events like CI failures or chat messages |
| [Self-hosted environments](/docs/en/self-hosted-environments) | Start a [cloud session](/docs/en/claude-code-on-the-web) and pick your organization's environment | Your organization's infrastructure | [Deploy runners](/docs/en/self-hosted-environments-quickstart), on Team and Enterprise plans | Cloud sessions that must run inside your network |
| [SSH sessions](/docs/en/desktop-ssh) | Start a session from the **Code** tab in [Claude Desktop](/docs/en/desktop) and pick your remote machine | A machine that you can log in to with `ssh`, such as a dev box or a cloud VM | [Add an SSH connection](/docs/en/desktop-ssh) | Code on a remote machine, or tasks that [can keep running](/docs/en/desktop-ssh) after you close your laptop |
| [Scheduled tasks](/docs/en/scheduled-tasks) | Set a schedule | [CLI](/docs/en/scheduled-tasks), [Desktop](/docs/en/desktop-scheduled-tasks), or [cloud](/docs/en/routines) | Pick a frequency | Recurring automation like daily reviews |

If you're not sure where to start, [install the CLI](/docs/en/quickstart) and run it in a project directory. If you'd rather not use a terminal, [Desktop](/docs/en/desktop-quickstart) gives you the same engine with a graphical interface.

## Related resources

### Platforms

* [CLI quickstart](/docs/en/quickstart): install and run your first command in the terminal
* [Desktop](/docs/en/desktop): visual diff review, parallel sessions, and computer use
* [VS Code](/docs/en/vs-code): the Claude Code extension inside your editor
* [JetBrains](/docs/en/jetbrains): the extension for IntelliJ, PyCharm, and other JetBrains IDEs
* [Web](/docs/en/claude-code-on-the-web): cloud sessions from your browser at claude.ai/code that keep running when you disconnect
* [Projects](/docs/en/claude-projects): one conversation where Claude coordinates many cloud sessions for a body of work and reports back
* [Mobile](/docs/en/mobile): the Claude app for [iOS](https://apps.apple.com/us/app/claude-by-anthropic/id6473753684) and [Android](https://play.google.com/store/apps/details?id=com.anthropic.claude) for starting and monitoring tasks while away from your computer

### Integrations

* [Chrome](/docs/en/chrome): automate browser tasks with your logged-in sessions
* [Computer use](/docs/en/computer-use): let Claude open apps and control your screen on macOS
* [GitHub Actions](/docs/en/github-actions): run Claude in your CI pipeline
* [GitLab CI/CD](/docs/en/gitlab-ci-cd): the same for GitLab
* [Code Review](/docs/en/code-review): automatic review on every pull request
* [Claude Tag](https://claude.com/docs/claude-tag): run `@Claude` as your organization's shared identity on Team and Enterprise plans

### Remote access

* [Remote Control](/docs/en/remote-control): drive a running session from your phone or browser
* [SSH sessions](/docs/en/desktop-ssh): run Claude Code on a remote machine from the desktop app
* [Channels](/docs/en/channels): push events from chat apps or your own servers into a session
* [Scheduling options](/docs/en/scheduled-tasks): run prompts on a recurring schedule


Source: https://code.claude.com/docs/en/remote-control

# Continue local sessions from any device with Remote Control

> Continue a local Claude Code session from your phone, tablet, or any browser using Remote Control. Works with claude.ai/code and the Claude mobile app.

Remote Control connects [claude.ai/code](https://claude.ai/code) or the Claude app for [iOS](https://apps.apple.com/us/app/claude-by-anthropic/id6473753684) and [Android](https://play.google.com/store/apps/details?id=com.anthropic.claude) to a Claude Code session running on your machine. Start a task at your desk, then pick it up from your phone on the couch or a browser on another computer.

When you start a Remote Control session on your machine, Claude keeps running locally the entire time, so your code execution and filesystem access stay on your machine. With Remote Control you can:

* **Use your full local environment remotely**: your filesystem, [MCP servers](/docs/en/mcp), tools, and project configuration all stay available. At claude.ai/code, typing `@` autocompletes file paths from your local project.
* **Work from both surfaces at once**: the conversation and the progress of [subagents](/docs/en/sub-agents) and [dynamic workflows](/docs/en/workflows) stay in sync across all connected devices, so you can send messages from your terminal, browser, and phone interchangeably.
* **Send images and files from your phone or browser**: attach a photo or file in the Claude app or at claude.ai/code, with or without a caption. Claude sees attached photos directly as part of your message. Claude Code downloads other files to your machine and passes them to Claude as `@` file references.
* **Survive interruptions**: if your laptop sleeps or your network drops, Claude Code reconnects automatically when your machine comes back online, except in the cases under Limitations.

Unlike [cloud sessions](/docs/en/claude-code-on-the-web), which run on cloud infrastructure, Remote Control sessions run directly on your machine and interact with your local filesystem. The web and mobile interfaces are a window into that local session, so your computer has to stay on and the `claude` process has to keep running.

> [!NOTE]
>
> Remote Control is a Claude Code feature. For conversations in other Claude products, see the [Claude Help Center](https://support.claude.com).

## Requirements

Before using Remote Control, confirm that your environment meets these conditions:

* **Subscription**: available on Pro, Max, Ultra, Team, and Enterprise plans. API keys are not supported. On Team and Enterprise, an Owner must first enable the Remote Control toggle in [Claude Code admin settings](https://claude.ai/admin-settings/claude-code).
* **Custom roles**: if your Enterprise organization manages your access with [custom roles](https://support.claude.com/en/articles/13930452), your roles must give you both the cloud sessions permission and the **Claude Code remote control** permission. If either is missing, `/remote-control` shows `Remote Control is disabled by your organization's policy` (section: "Remote Control is disabled by your organization's policy"). Ask an Owner to check your roles and add what's missing at [**Organization settings > Roles**](https://claude.ai/admin-settings/roles).
* **Authentication**: run `claude` and use `/login` to sign in through claude.ai if you haven't already. Without an eligible login, `claude remote-control` exits with an error, while `claude --remote-control` starts an interactive session with Remote Control off.
* **API endpoint**: not available in any of these configurations:
  * You use Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry.
  * You point [`ANTHROPIC_BASE_URL`](/docs/en/env-vars) at a host other than `api.anthropic.com`, such as an [LLM gateway](/docs/en/llm-gateway) or proxy. Unset the variable to use Remote Control.
  * You sign in through an enterprise [Claude apps gateway](/docs/en/claude-apps-gateway).
* **Feature-flag evaluation**: if you set an [environment variable that turns off feature-flag evaluation](/docs/en/env-vars), whether Remote Control is available depends on which one:
  * If you set `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` or [`CLAUDE_CODE_DISABLE_FEATURE_FLAGS`](/docs/en/env-vars), Remote Control is unavailable. Unset the variable wherever it's set, in your shell environment or in the `env` block of a [`settings.json` file](/docs/en/settings-reference), to use Remote Control.
  * If you set only `DISABLE_TELEMETRY` or `DO_NOT_TRACK`, Remote Control stays available unless your organization requires Trusted Devices. If it does, unset the variable to use Remote Control. Using Remote Control with either variable set requires Claude Code v2.1.283 or later, or v2.1.304 or later in the Claude Desktop app.
* **Workspace trust**: in a directory you haven't trusted yet, `claude remote-control` prints what trusting it turns on and asks `Trust <directory>? [y/N]` before it starts. Answering `y` saves the choice, except in your home directory. When its standard input or output isn't a terminal, the command can't ask and exits with a [`Workspace not trusted`](/docs/en/errors) error.

## Start a Remote Control session

You can start a Remote Control session from the CLI, the [Claude Desktop app](/docs/en/desktop), or the VS Code extension. The CLI offers three invocation modes; the Desktop app and VS Code use the `/remote-control` command.

> [tab] Server mode
>
> In your project directory, run:
>
> ```bash theme={null}
> claude remote-control
> ```
>
> `claude rc` is an alias for this command.
>
> Until you accept Remote Control's one-time confirmation, `claude remote-control` explains what it does and asks `Enable Remote Control? (y/n)` before starting the server. Answer `y` to accept and start the server. If you decline, Claude Code exits without starting the server and asks again the next time you run the command.
>
> The process stays running in your terminal in server mode, waiting for remote connections. It displays a URL you can use to connect from another device, and you can press spacebar to show a QR code for quick access from your phone. While a remote session is active, the terminal shows connection status and tool activity.
>
> Pass any of these flags after `remote-control`:
>
> | Flag | Description |
> | - | - |
> | `--name "My Project"` | Set a custom session title visible in the session list at claude.ai/code. |
> | `--remote-control-session-name-prefix <prefix>` | Prefix for auto-generated session names when no explicit name is set. Defaults to your machine's hostname, producing names like `myhost-graceful-unicorn`. Set `CLAUDE_REMOTE_CONTROL_SESSION_NAME_PREFIX` for the same effect. |
> | `-c`, `--continue` | Bring back the session that the last server in this directory started with, instead of creating a new one. See Resume sessions after stopping the server. Can't be combined with `--session-id`, `--spawn`, `--capacity`, or `--create-session-in-dir`. Requires Claude Code v2.1.200 or later. |
> | `--session-id <id>` | Bring back one session by its ID. See Resume sessions after stopping the server. Can't be combined with `--continue`, `--spawn`, `--capacity`, or `--create-session-in-dir`. Requires Claude Code v2.1.200 or later. |
> | `--spawn <mode>` | How the server creates sessions. • `same-dir` (default when no mode is saved): sessions share one copy of your files, so their edits can conflict. • `worktree`: each on-demand session gets its own [git worktree](/docs/en/worktrees). Requires a git repository or a [`WorktreeCreate` hook](/docs/en/hooks). • `session`: single-session mode. Serves exactly one session and rejects additional connections. Set at startup only. To save a default, see Set the default spawn mode (section: Set the default spawn mode for a project). |
> | `--capacity <N>` | Maximum number of concurrent sessions. Default is 32. Cannot be used with `--spawn=session`. |
> | `--[no-]create-session-in-dir` | Pre-create one session in the current directory when the server starts, so you have somewhere to type immediately. In `worktree` mode this session stays in the current directory while on-demand sessions get isolated worktrees. On by default. If you pass `--no-create-session-in-dir` to start with none, Claude Code archives the server's sessions when you stop it, so there's nothing to resume (section: Resume sessions after stopping the server). |
> | `--permission-mode <mode>` | Set the starting [permission mode](/docs/en/permission-modes), such as `acceptEdits`. Accepts `manual` as an alias for `default`; an unrecognized mode stops the server at startup and lists the valid modes. To set a project thread's permission mode, see [Run a thread on your own computer](/docs/en/claude-projects). |
> | `--settings <file>` | Apply a JSON settings file to the server's sessions, at the same [precedence](/docs/en/settings) as `claude --settings`. Give a file path, not a JSON string. Requires Claude Code v2.1.321 or later. |
> | `--chrome` / `--no-chrome` | Turn [Chrome integration](/docs/en/chrome) on or off in the sessions the server creates, so Claude can use Chrome on your machine while you work from another device. Without either flag, the session the server pre-creates and any session you start yourself from claude.ai/code or the Claude app begin with Chrome off, even if you [enabled Chrome by default](/docs/en/chrome). A session the server starts for one of your [project](/docs/en/claude-projects) threads follows that setting instead, except in `bypassPermissions` mode. Requires Claude Code v2.1.273 or later. |
> | `-d`, `--debug[=<filter>]` | Turn on debug logging for the server, optionally filtered by category. Pass a filter only in the `=` form, such as `--debug=api,hooks`. Requires Claude Code v2.1.282 or later. |
> | `--debug-file <path>` | Write debug logs to the given file. |
> | `--verbose` | Show detailed connection and session logs. |
> | `--sandbox`, `--no-sandbox` | Removed in v2.1.300. If you pass either flag, the server [exits with an error](/docs/en/errors) instead of starting. |
>
> If you pass a global `claude` flag before `remote-control`, or a wrapper script adds one, Claude Code doesn't carry the flag over to the sessions the server creates. The server still starts with some flags, such as `--verbose` or `--model`. With any other flag, the server [doesn't start](/docs/en/errors). To pass a settings file, put `--settings` after `remote-control`.
>
> To sandbox the sessions the server starts, turn on [sandboxing](/docs/en/sandboxing) in a settings file.
>
> To print the `remote-control` flags in your terminal, run `claude remote-control --help`. Before v2.1.302, without an eligible sign-in the command returned one of the errors under Troubleshooting instead.

> [tab] Interactive session
>
> To start a normal interactive Claude Code session with Remote Control enabled, use the `--remote-control` flag (or `--rc`):
>
> ```bash theme={null}
> claude --remote-control
> ```
>
> Optionally pass a name for the session:
>
> ```bash theme={null}
> claude --remote-control "My Project"
> ```
>
> You can type messages locally while the session is also available remotely.

> [tab] From an existing session
>
> If you're already in a Claude Code session and want to continue it remotely, use the `/remote-control` (or `/rc`) command:
>
> ```text theme={null}
> /remote-control
> ```
>
> Pass a name as an argument to set a custom session title:
>
> ```text theme={null}
> /remote-control My Project
> ```
>
> This starts a Remote Control session that carries over your current conversation history.
>
> Until you accept Remote Control's one-time confirmation, a dialog appears before `/remote-control` connects. Select **Enable Remote Control** to accept and connect. If you select **Never mind** or press Esc, Claude Code doesn't connect and asks again the next time you run `/remote-control`.
>
> The `--verbose` flag is not available with this command.

> [tab] VS Code
>
> In the [Claude Code VS Code extension](/docs/en/vs-code), type `/remote-control` or `/rc` in the prompt box.
>
> ```text theme={null}
> /remote-control
> ```
>
> While Remote Control is on, Claude Code shows a **Remote Control** indicator in the prompt box footer. Once the session connects, click the indicator to go directly to the session, or find it in the session list at [claude.ai/code](https://claude.ai/code). Claude Code also posts the session URL in the conversation. To disconnect, run `/remote-control` again.
>
> Unlike the CLI, the VS Code command does not accept a name argument or display a QR code. The session title is derived from your conversation history or first prompt.

> [tab] Desktop app
>
> In a local session in the [Claude Desktop app's](/docs/en/desktop) Code tab, type `/remote-control` or `/rc` in the prompt box.
>
> ```text theme={null}
> /remote-control
> ```
>
> Once the session connects, find it in the session list at [claude.ai/code](https://claude.ai/code). To disconnect, run `/remote-control` again.
>
> To turn Remote Control on for every session by default instead, see Enable Remote Control for all sessions.

### Check connection status

While Remote Control is connected, an interactive terminal session shows an `/rc` indicator that links to the session on claude.ai. Look for it in the footer. In [fullscreen rendering](/docs/en/fullscreen), scroll to the top of the conversation to find it. The indicator is hidden when the terminal is too narrow to fit it.

To see the session URL and a QR code for connecting from another device (section: Connect from another device), run `/remote-control` again to open the status panel. The panel also lets you disconnect Remote Control while your local session keeps running.

If the connection fails in an interactive session, the indicator changes to show the failure, and Claude Code shows the reason in a notification and adds it to the conversation. Run `/remote-control` to reconnect, unless the reason says the session changed somewhere else:

* **Another connection took over this session**: another device or Claude Code session has it now. Run `/remote-control` only if you want to take it back.
* **This session was ended or archived from another device or app**: run `/remote-control` only if you want the session back. Claude Code reopens an archived session.
* **The server no longer reports this session**: it may have been deleted from another device or app.

If `/remote-control` opens a dialog that says `Remote Control isn't connected.`, follow the step the dialog gives, such as running `/login` or selecting **Continue** and trying again.

### Start a new session from your phone or browser

To start a session on your computer from your phone or browser, first make a folder on that computer available:

* **Desktop app**: set the [Remote Control dropdown](/docs/en/desktop) to **Continue and start new sessions** or **Only start new sessions**. If you don't see the dropdown, use the terminal. If your folder isn't in the **Folders** list in Desktop's settings and you [trust it](/docs/en/permissions), add the folder to the list. When you add a folder, Desktop marks it as trusted. Leave the app open.
* **Terminal**: run `claude remote-control` in the folder and leave it running.

With the computer awake, pick the folder on your other device and send your first message:

* **At [claude.ai/code](https://claude.ai/code)**: open the [environment selector](/docs/en/cloud-environments) and select your computer or folder under **Remote Control**, or your computer under **Other machines**. If you selected a computer, click the folder shown beside the selector to choose a different folder.
* **In the Claude app**: open the **Code** tab, tap your computer in the **Devices** list, and choose the folder.

### Connect from another device

Once a Remote Control session is active, you have a few ways to connect from another device:

* **Open the URL Claude Code displays** in any browser to go to [claude.ai/code](https://claude.ai/code).
* **Scan the QR code** shown alongside the URL to open it in the Claude app. With `claude remote-control`, press spacebar to toggle the QR code display.
* **Open [claude.ai/code](https://claude.ai/code) or the Claude app** and find the session by name in the session list. In the Claude mobile app, open the [Code tab](/docs/en/mobile) to reach the session list.

When you connect, the device shows any subagents and workflows the session already has running in the background. Stop one of them from the device, and Claude Code stops that task on your machine.

The remote session title is chosen in this order:

1. The name you passed to `--name`, `--remote-control`, or `/remote-control`
2. The title you set with `/rename`
3. The last meaningful message in existing conversation history
4. An auto-generated name like `myhost-graceful-unicorn`, where `myhost` is your machine's hostname or the prefix you set with `--remote-control-session-name-prefix`

If you didn't set an explicit name, Claude Code updates the title to reflect your prompt once you send one. When you rename a session from claude.ai or the Claude app, Claude Code also updates the local title shown in `claude --resume`.

If you don't have the Claude app yet, run `/mobile` inside Claude Code to show a QR code for [claude.ai/mobile](https://claude.ai/mobile), which opens the right app store for your phone.

### What connected devices see

A connected device shows the conversation in your terminal as it happens. These cases go beyond ordinary messages:

* **Compaction and `/clear`**: while Claude Code [compacts the conversation](/docs/en/context-window), connected devices show the progress and then where the conversation was compacted. When you run `/clear`, the conversation resets on connected devices too.
* **Disconnecting after `/resume` or `/teleport`**: if the connected session has a [share link](/docs/en/share-sessions), or Claude Code can't check for one, Remote Control disconnects when either command opens another conversation. People with the link would otherwise see that conversation. To connect the new conversation, run `/remote-control` in your terminal. The share link check requires Claude Code v2.1.324 or later.
* **Switching conversations with `/resume`**: the connected device doesn't receive the switched-to conversation's title or earlier history, but new messages in both directions go to and from whichever conversation is open in your terminal. To work on the original conversation from the device again, run `/resume` in your terminal and switch back to it.
* **Pulling a session with `/teleport`**: when you pull a [cloud session](/docs/en/claude-code-on-the-web) into your terminal with `/teleport`, the connected device doesn't receive the pulled conversation's earlier history. New messages in both directions go to and from the pulled conversation, which is now the one open in your terminal.
* **Messages from your other sessions**: with [cross-session messaging](/docs/en/cross-session-messaging), the same connection carries messages between your own sessions on different machines.
* **Diff of your changes**: when the session's directory is in a git repository, a connected device's diff pane shows your changes. On a branch that split from the repository's default branch and has commits ahead of it, the pane shows the changes since the split, including your uncommitted edits. On the default branch itself, or on a branch that isn't ahead of it, the pane shows only your uncommitted changes.
* **Model**: when you pick a [model](/docs/en/model-config) from a connected device, Claude Code runs the session on that model. Requires Claude Code v2.1.238 or later. A model you pick from the device's model control applies to the current session only. When you send `/model <name>` from the device to an interactive session, Claude Code also sets your default for new sessions.
* **Effort level**: when you set the [effort level](/docs/en/model-config) from a connected device, with `/effort` or the device's effort control, Claude Code applies it to the session on your machine. If you pinned a level with `CLAUDE_CODE_EFFORT_LEVEL`, the session keeps that level. Picking a level from the effort control requires Claude Code v2.1.234 or later on your machine.
* **Reconnecting after a connection failure**: run `/remote-control` to reconnect. If compaction rewrote the conversation or you switched conversations with `/resume` in the meantime, Claude Code archives the server session it was using. You can still find that session among your [archived sessions](/docs/en/claude-code-on-the-web) at claude.ai/code.

### Fork a session from your browser

To try a different direction without interrupting a session, open it at [claude.ai/code](https://claude.ai/code) and select **Fork** in the session's menu, or fork from an earlier message in the transcript. The fork opens as a new session in your session list and continues the conversation from that point while the original keeps running. Forking requires Claude Code v2.1.277 or later on your machine.

A `claude remote-control` server started with `--spawn session` has room only for its one session, so it can't run a fork.

Claude Code declines the fork in cases such as these:

* The session is busy. Fork when it's idle.
* The session is hosted by the VS Code extension or another app built on the [Agent SDK](/docs/en/agent-sdk/overview).

### Enable Remote Control for all sessions

To auto-connect every interactive session to Remote Control, run `/config` inside Claude Code and set the **Enable Remote Control for all sessions** option to one of three values:

* **`on`**: connect automatically when an interactive session starts.
* **`off`**: turn auto-connect off in your user settings.
* **`default`**: clear your choice and follow your organization's admin default if one is set, otherwise Claude Code's own default. When the default that applies to you is on, Claude Code asks you in a terminal session before it turns auto-connect on. If you set `DISABLE_TELEMETRY` or `DO_NOT_TRACK`, see Auto-connect with `DISABLE_TELEMETRY` or `DO_NOT_TRACK` set.

The VS Code extension and the Desktop app also have an auto-connect setting:

* **VS Code extension**: **Enable Remote Control for all sessions** in the [command menu's](/docs/en/vs-code-settings) Settings section.
* **Desktop app**: see [Control which sessions appear on your other devices](/docs/en/desktop).

To turn auto-connect on from settings instead, set [`remoteControlAtStartup`](/docs/en/settings-reference) to `true`. For terminal sessions, the result depends on where you set the key:

* **User settings** (`~/.claude/settings.json`): auto-connect turns on unless a [higher-precedence source](/docs/en/settings) sets `false`.
* **[MDM policy or managed settings file that Claude Code applies](/docs/en/managed-settings)**: auto-connect turns on, even for developers who chose `off`.
* **[Server-managed settings](/docs/en/server-managed-settings)**: if an administrator sets `true` only in these settings, developers who chose `off` keep auto-connect off. Before it turns auto-connect on, Claude Code asks developers who haven't chosen `on` or `off`. Requires Claude Code v2.1.339 or later.
* **Project or local settings** (`.claude/settings.json`, `.claude/settings.local.json`): Claude Code ignores a `true`, so you can't use a checked-in file to turn on Remote Control for everyone who opens the repository. It honors a `false` and turns auto-connect off for that repository, even over a managed `true`.

Auto-connect signs in with your own claude.ai account, so a session it starts appears only in your own account's Claude apps and grants no one else access.

#### Auto-connect with `DISABLE_TELEMETRY` or `DO_NOT_TRACK` set

With only `DISABLE_TELEMETRY` or `DO_NOT_TRACK` set, your sessions don't auto-connect through your organization's admin default or Claude Code's own default. If something else makes Remote Control unavailable for you, such as [`CLAUDE_CODE_DISABLE_FEATURE_FLAGS`](/docs/en/env-vars) or an LLM gateway, start with Requirements instead.

Before you turn auto-connect on with only `DISABLE_TELEMETRY` or `DO_NOT_TRACK` set, confirm that your Claude Code version meets the requirement for these variables (section: Requirements). Then check whether your organization requires Trusted Devices:

* **Not required**: turn on **Enable Remote Control for all sessions** in `/config`.
* **Required**: Remote Control isn't available while `DISABLE_TELEMETRY` or `DO_NOT_TRACK` is set. Unset whichever of the two variables you set. If your sessions still don't auto-connect, turn on **Enable Remote Control for all sessions** in `/config`.

### Resume sessions after stopping the server

When you stop `claude remote-control` with Ctrl+C, the sessions it was serving stop responding from your phone or browser. As long as you weren't running another `claude remote-control` in the same directory and didn't start this one with `--no-create-session-in-dir`, Claude Code doesn't archive them. To bring them back, run one of these commands in the same directory:

* **`claude remote-control`**: brings back every session the server was serving.
* **`claude remote-control --continue`**: brings back only the session the server started with, and exits when that session ends. If this directory has no record, Claude Code uses the newest one from this repository's other git worktrees.
* **`claude remote-control --session-id <id>`**: brings back only the session whose ID you pass, and exits when that session ends. The ID is the part of the session's URL at claude.ai/code between `/code/` and any `?`.

These commands work for about four hours after the server stopped. After that, run `claude remote-control` to start a new session. If you archived a session in the meantime, `--continue` and `--session-id` unarchive it on Claude Code v2.1.228 or later.

To bring back a session you left connected with `claude --remote-control` or `/remote-control`, resume the conversation where you started it:

* **Desktop app or VS Code**: if Remote Control is off after you resume, run `/remote-control` to reattach the conversation to its existing claude.ai session.
* **Terminal**: run `claude --continue` or `claude --resume`. For the permission mode that the resumed conversation starts in, see [permission mode on resume](/docs/en/sessions). If Remote Control doesn't reconnect, see Couldn't reconnect to your Remote Control session (section: "Couldn't reconnect to your Remote Control session").

If you resume the conversation in a second terminal while the first still has Remote Control on, you see a `Remote Control not started here` notice. Run `/remote-control` in the second terminal to move Remote Control to it.

### Set the default spawn mode for a project

If `claude remote-control` prints a `Spawn mode` line with `saved for this folder` at startup, the server is starting in a spawn mode saved earlier for this project.

The saved mode comes from a choice you made in your own terminal. If `claude remote-control` asked `Spawn mode for this project:` there, Claude Code kept what you answered: `1` for `same-dir` or `2` for `worktree`. If you pressed `w` while it ran, Claude Code kept the mode you switched to, even on a run you started with `--spawn same-dir` or `--spawn worktree`.

* While the server runs in `same-dir` or `worktree` mode, press `w` in the server's terminal to switch to the other one. Switching requires a git repository or a `WorktreeCreate` hook.
* To use a different mode for one run, pass `--spawn <mode>`.

## Connection and security

Your local Claude Code session makes outbound HTTPS requests only and never opens inbound ports on your machine. When you start Remote Control, it registers with the Anthropic API and polls for work. When you connect from another device, the server routes messages between the web or mobile client and your local session over a streaming connection.

Messages on that connection travel through the Anthropic API over TLS, the same transport security as any Claude Code session. The connection uses multiple short-lived credentials, each scoped to a single purpose and expiring independently.

While Remote Control is connected, the session transcript, including your messages, Claude's responses, and tool activity, is stored on Anthropic servers. The stored transcript keeps the conversation in sync across your devices and lets the session reconnect after a network drop. Execution and filesystem access stay on your machine, and stored transcripts are retained under the [Data usage](/docs/en/data-usage) policy.

### Remote Control availability

Organizations with [Zero Data Retention](/docs/en/zero-data-retention) enabled can't enable Remote Control. Organizations with the [HIPAA configuration](/docs/en/hipaa-setup) applied can enable it once they have the [unified HIPAA configuration](/docs/en/hipaa-setup). To turn Remote Control off, use the [`disableRemoteControl`](/docs/en/settings-reference) setting.

## Trusted Devices

> [!NOTE]
>
> Trusted Devices is available on Pro, Max, Ultra, Team, and Enterprise plans and is off by default. On Team and Enterprise plans, an Owner turns it on for the organization. On Pro, Max, and Ultra plans, you turn on **Require trusted devices** yourself in your settings, on the Cowork or Account page.

Trusted Devices requires a verified device before you can view or steer Remote Control sessions from claude.ai, the Claude mobile apps, or Claude Desktop. The requirement applies to each member of your organization, or you alone on a Pro, Max, or Ultra plan.

When the setting is on, interacting with a Remote Control session requires both of the following:

* **An enrolled device**: each browser, phone, or desktop app a member uses for Remote Control enrolls its own credential.
* **A recent sign-in**: the member's sign-in must be no more than 18 hours old, unless claude.ai accepts a device-bound sign-in (section: Device-bound sign-ins). To refresh their sign-in, members can sign in again or confirm presence with Face ID, Touch ID, Windows Hello, or a passkey. To confirm in a browser or the desktop app, they need a [passkey on their account](https://claude.ai/settings/account#passkey) that works on that device.

Biometric checks run on the device through the operating system or browser, the same mechanism as passkey sign-in. Anthropic never receives or stores fingerprints, face data, or any other biometric information. Only the device's public key and basic metadata such as display name, platform, and enrollment time are stored.

The setting applies to Remote Control in Claude Code and to Computer access in [Cowork](https://claude.com/docs/cowork/overview). This page covers the Claude Code side. Regular Claude chat, Claude Code in the terminal, and API usage are unaffected.

### Enable Trusted Devices for a Team or Enterprise organization

An Owner can require trusted devices for every member of a Team or Enterprise organization with the **Require trusted devices** toggle. Before you turn it on, tell members how it affects their Remote Control sessions:

* **New sessions**: members need an enrolled browser, phone, or desktop app (section: What members see) to connect to a session that starts after the toggle is on.
* **Running sessions**: sessions that were already running aren't fully protected, and they can disconnect from Remote Control. Members who see the `Trusted devices now required` message start a new Remote Control session.

After you tell members, go to [**Organization settings > Capabilities > Remote sessions**](https://claude.ai/admin-settings/capabilities) and turn on the **Require trusted devices** toggle.

### What members see

If claude.ai accepts a browser's device-bound sign-in (section: Device-bound sign-ins), the member might not be prompted in that browser.

* **First use on each device**: the member might be prompted to sign in again through your normal flow, including SSO if configured. That sign-in enrolls the device.
* **Day to day**: members with an enrolled device and a recent sign-in see no verification prompts. When the sign-in ages past 18 hours, the next Remote Control interaction shows a single Face ID, Touch ID, Windows Hello, or passkey prompt. In a browser or the desktop app, members without a passkey that works there sign in again instead. On a phone, members without biometrics also sign in again.
* **No platform authenticator**: in Claude Desktop, members without Face ID, Touch ID, or Windows Hello sign in again when prompted. In a browser, they can sign in again or use a hardware security key they already [added as a passkey](https://claude.ai/settings/account#passkey).
* **Enrollment without asking**: Claude Desktop and the mobile apps can enroll the device when the member signs in. A browser can enroll when the member opens a Remote Control session within minutes of signing in.
* **Enrollment email**: when a device enrolls, the member gets an email with the subject `Security alert: new trusted device added to your Claude account`. If the sign-in wasn't theirs, they should revoke the device (section: Revoke a lost or stolen device). Some browsers with a device-bound sign-in (section: Device-bound sign-ins) don't trigger the email.
* **In the terminal**: the machine running Claude Code receives its own credential automatically when the developer signs in to the CLI.

### Device-bound sign-ins

Some browsers, such as Chrome, can tie a sign-in to a key stored on the computer, using Device Bound Session Credentials (DBSC). If claude.ai accepts that key for Trusted Devices, the member might not be prompted to sign in or enroll while the browser keeps proving it has the key:

* **Recent sign-in**: the member can keep working past 18 hours without confirming presence. The key doesn't show who is using the computer.
* **Enrollment**: the browser can enroll in the background for that sign-in. A browser enrolled this way might not appear in the member's **Trusted devices** list (section: Manage enrolled devices) or trigger an enrollment email.

To end access for a browser enrolled in the background, the member logs it out from the **Where you're logged in** list in [account settings](https://claude.ai/settings/account).

### Manage enrolled devices

Members can review and revoke their own devices from account settings.

Open [claude.ai/settings/account](https://claude.ai/settings/account#trusted-devices) and find the **Trusted devices** section to see enrolled devices with their name, platform, and enrollment date. Removing a device revokes its credential immediately, and the device can re-enroll later. Credentials also expire on their own if not renewed, so an unused device drops off the trusted list automatically.

#### Revoke a lost or stolen device

For a lost or stolen device, the member selects **Log out of all devices** in [account settings](https://claude.ai/settings/account). They then sign in again and remove the device from the **Trusted devices** section if it's still listed.

If the member cannot sign in, an admin can use **Sign out everywhere** in the admin console to revoke every session and enrolled device for that member. The member then re-enrolls the devices they still have.

## Remote Control vs cloud sessions

Remote Control and [cloud sessions](/docs/en/claude-code-on-the-web) both use the claude.ai/code interface. The key difference is where the session runs: Remote Control executes on your machine, so your local MCP servers, tools, and project configuration stay available. A cloud session executes on cloud infrastructure, Anthropic-managed by default.

Use Remote Control when you're in the middle of local work and want to keep going from another device. Use a cloud session when you want to start a task without any local setup, work on a repo you don't have cloned, or run multiple tasks in parallel. A [project](/docs/en/claude-projects) combines the two: its threads run in the cloud, and it uses Remote Control to [run a thread on your computer](/docs/en/claude-projects) when you ask for one there.

Claude Code offers several ways to work when you're not at your terminal. They differ in what triggers the work, where Claude runs, and how much you need to set up.

| | Trigger | Claude runs on | Setup | Best for |
| :- | :- | :- | :- | :- |
| [Remote Control](/docs/en/remote-control) | Start or drive a session from [claude.ai/code](https://claude.ai/code) or the Claude mobile app | Your machine (CLI, Desktop, or VS Code) | Run [`claude remote-control` or `/remote-control`](/docs/en/remote-control) | Steering in-progress work from another device |
| [Channels](/docs/en/channels) | Push events from a chat app like Telegram or Discord, or your own server | Your machine (CLI) | [Install a channel plugin](/docs/en/channels) or [build your own](/docs/en/channels-reference) | Reacting to external events like CI failures or chat messages |
| [Self-hosted environments](/docs/en/self-hosted-environments) | Start a [cloud session](/docs/en/claude-code-on-the-web) and pick your organization's environment | Your organization's infrastructure | [Deploy runners](/docs/en/self-hosted-environments-quickstart), on Team and Enterprise plans | Cloud sessions that must run inside your network |
| [SSH sessions](/docs/en/desktop-ssh) | Start a session from the **Code** tab in [Claude Desktop](/docs/en/desktop) and pick your remote machine | A machine that you can log in to with `ssh`, such as a dev box or a cloud VM | [Add an SSH connection](/docs/en/desktop-ssh) | Code on a remote machine, or tasks that [can keep running](/docs/en/desktop-ssh) after you close your laptop |
| [Scheduled tasks](/docs/en/scheduled-tasks) | Set a schedule | [CLI](/docs/en/scheduled-tasks), [Desktop](/docs/en/desktop-scheduled-tasks), or [cloud](/docs/en/routines) | Pick a frequency | Recurring automation like daily reviews |

## Mobile push notifications

When Remote Control is active, Claude can send push notifications to your phone.

A push can arrive when a long-running task finishes or when Claude needs a decision from you. You can also request a push in your prompt, for example `notify me when the tests finish`. Beyond the two on/off toggles below, there is no per-event configuration.

To set up mobile push notifications:

**1. Install the Claude mobile app**

Download the Claude app for [iOS](https://apps.apple.com/us/app/claude-by-anthropic/id6473753684) or [Android](https://play.google.com/store/apps/details?id=com.anthropic.claude).

**2. Sign in with your Claude Code account**

Use the same account and organization you use for Claude Code in the terminal.

**3. Allow notifications**

Accept the notification permission prompt from the operating system.

**4. Enable push in Claude Code**

In your terminal, run `/config` and enable **Push when Claude decides** for proactive notifications, **Push when actions required** for permission prompts and questions, or both.

If notifications don't arrive:

* If `/config` shows **No mobile registered**, open the Claude app on your phone so it can refresh its push token. The warning clears the next time Remote Control connects.
* On iOS, Focus modes and notification summaries can suppress or delay pushes. Check Settings → Notifications → Claude.
* On Android, aggressive battery optimization can delay delivery. Exempt the Claude app from battery optimization in system settings.

While you type in the connected terminal, Claude Code skips mobile push notifications. Outside server mode, set the [`CLAUDE_CLIENT_PRESENCE_FILE`](/docs/en/env-vars) variable to a marker file path to skip pushes for permission prompts and questions any time you are at the machine. Configure a screen-lock listener or similar tool to create the file when your screen unlocks and delete it when your screen locks.

## Limitations

* **One remote session per interactive process**: outside of server mode, each Claude Code instance supports one remote session at a time. Use server mode (section: Start a Remote Control session) to run multiple concurrent sessions from a single process.
* **Local process must keep running**: Remote Control runs as a local process. If you close the terminal, quit the Desktop app or VS Code that runs the session on your machine, or otherwise stop the `claude` process, the session goes offline until you bring it back (section: Resume sessions after stopping the server). If you run `claude` from a terminal on a remote machine, start it inside `tmux` or `screen` to keep the session running after you disconnect from SSH.
* **Crashed sessions in server mode**: if a session served by `claude remote-control` crashes, send it a message from a connected device. Claude Code serves it again. Requires Claude Code v2.1.238 or later. If you started the server with `--spawn=session`, `--continue`, or `--session-id`, the server exits instead, so restart it (section: Resume sessions after stopping the server).
* **HTTP 403 refusals on a connected session**: once an interactive session is connected, Claude Code keeps retrying for up to three minutes when something between your machine and Anthropic's servers answers with HTTP 403, as can happen after a VPN or network change. If the refusals last longer, Claude Code disconnects, and the reason names what refused: a network edge, or a proxy, VPN, or firewall on your own network.
* **Extended network outage**: if your machine is awake but can't reach the network, what you do next depends on the mode:
  * **Server mode**: Claude Code gives up after roughly 10 minutes and the `claude remote-control` process exits. To restart the server, see Resume sessions after stopping the server.
  * **Interactive session**: keep working locally. Until your terminal shows a Remote Control failure, Claude Code keeps retrying and reconnects on its own when the network returns. If your terminal shows a failure, wait until the network is back, then follow the steps to reconnect after a failure.
* **Attachments that don't download**: if a file you attach from your phone or browser can't be downloaded to your machine, Claude still receives your message and the files that were downloaded. In place of the missing files, Claude Code adds a note such as `[1 of 3 attachments did not arrive]` to the message.
* **Presence heartbeats failing**: if an interactive session disconnects with `could not reach the Remote Control server for about 30 minutes`, run `/remote-control` to reconnect.
* **Forwarded dialogs expire**: Claude Code keeps forwarded permission prompts and `AskUserQuestion` questions open until you answer them. Some other forwarded dialogs, such as the model-choice prompt shown after a safety refusal, close after five minutes by default, and Claude Code continues with the dialog's no-action default. Set [`dialogExpiry`](/docs/en/settings-reference) to adjust or disable the deadline. Requires Claude Code v2.1.224 or later.
* **Unanswered Fable usage-credits prompts can end the turn**: the [consent prompt](/docs/en/model-config) can close at the [`dialogExpiry`](/docs/en/settings-reference) deadline. Claude Code then [ends the turn](/docs/en/errors) without sending the request.
* **Some commands are local-only**: commands such as `/resume` and `/claude-api` don't work when you type them from mobile or web. Claude can still [load the `/claude-api` skill automatically](/docs/en/skills) there. The following work from mobile and web:
  * Text-output commands: `/compact`, `/clear`, `/context`, `/usage`, `/exit`, `/usage-credits`, `/recap`, and `/reload-plugins`. The `/exit` and `/reload-plugins` commands work only when the session runs in an interactive terminal.
  * `/model`, `/effort`, `/fast`, `/color`, and `/rename`: pass the value as an argument, for example `/model sonnet` or `/effort high`. From mobile and web, `/model` and `/effort` take the argument in place of the terminal picker or slider.
  * `/fast on`: if the session runs in server mode or the Desktop app, use the **Fast mode** switch in the model menu at claude.ai/code instead. Check the [cost](/docs/en/fast-mode) first, since the switch applies right away. The switch requires the session to run Claude Code v2.1.340 or later.
  * `/mcp`: from the mobile app, returns a text summary of server status instead of opening the picker. On the web, `/mcp` on its own opens a directory of [claude.ai connectors](/docs/en/mcp) instead of returning the summary. The `reconnect`, `enable`, and `disable` [subcommands](/docs/en/commands) work from both when the session runs in an interactive terminal. `/mcp reconnect` with no server name retries every server that has failed or needs authentication. To authorize a claude.ai connector without the picker, see Authorize a connector again from your shell.
  * `/config`: from the mobile app, pass `key=value` to set a setting, or run it with no argument to list the keys you can set. On the web, `/config` opens **Settings > Code** instead.
  * If you're a Team or Enterprise member without billing access, `/usage-credits` from mobile or web doesn't send a [usage-credits request to your admin](/docs/en/costs). Sending requires a confirmation that appears only in the interactive CLI, so the command tells you to run it there instead.
  * `/autocompact`, from v2.1.221: pass the window size as an argument, for example `/autocompact 500k`. With no argument, it prints the current window size as text instead of opening the dialog the command shows in a terminal session.
  * `/advisor`, from v2.1.260: pass the model as an argument, for example `/advisor opus`, or pass `off` to turn the advisor off. Both forms apply to the current session only and leave your saved default unchanged. With no argument, it prints the current advisor as text instead of opening the picker.
  * `/output-style`, from v2.1.269: pass the style name as an argument, for example `/output-style concise`, or run it with no argument to list the styles. From mobile and web, you can list and select only [built-in styles](/docs/en/output-styles). To use a [custom style](/docs/en/output-styles), select it in the session itself.
  * `/focus`, from v2.1.281: pass `on` or `off` as an argument, for example `/focus on`, or run it with no argument to toggle the [focus view](/docs/en/commands). Both forms apply to the current session only and leave your saved selection unchanged.
  * `/plan` and `/subtask`, from v2.1.345 with [feature-flag fetching](/docs/en/env-vars) on: pass the task as an argument, for example `/plan fix the auth bug`.
  * [`/autofix-pr`](/docs/en/claude-code-on-the-web), from v2.1.345 with feature-flag fetching on: select **Start auto-fix** when the app asks, then give your instructions in the cloud session that starts.
  * [`/ultrareview`](/docs/en/ultrareview), from v2.1.345 with feature-flag fetching on: select **Run ultrareview** when Claude Code asks.

## Authorize a connector again from your shell

When a claude.ai connector needs authentication in a session you drive over Remote Control, the `/mcp` panel isn't available from the mobile app or the web. Get the authorization link from a terminal on the machine where the session runs, then open the link on the device you're using. You can't run the command from the mobile app or the web. A line you send from there that starts with `!` goes to Claude as a message and doesn't run in [shell mode](/docs/en/interactive-mode).

**1. Get the authorization link**

In a terminal on the machine where the session runs, such as over SSH, run `claude mcp login` with the connector's name in quotes. A connector's name starts with `claude.ai`, such as `claude.ai Slack` for the Slack connector. The following command gets the link for the Slack connector:

```bash theme={null}
claude mcp login "claude.ai Slack" --no-browser
```

The command prints a claude.ai link and exits. Open the link in your browser and finish authorizing on claude.ai. `--no-browser` keeps the command from opening a browser on that machine, which might not be the device you're using.

**2. Use the connector in a session**

Start a new session, or reconnect the connector in the session that's already running:

* **New session**: a session you start after authorizing connects to the connector without any further step.
* **Running session**: run `/mcp reconnect` with the same name and no quotes, at the Claude Code prompt or from the mobile app or the web. To check that your session accepts the command from there, see the `/mcp` entry under which commands work from mobile and web (section: Limitations).

The following command reconnects the Slack connector:

```text theme={null}
/mcp reconnect claude.ai Slack
```

In the terminal, Claude Code says it reconnected to `claude.ai Slack`. From the mobile app or the web, the reply is `Reconnected "claude.ai Slack".`

## Troubleshooting

### "Remote Control disconnected" or "Can't reach"

At [claude.ai/code](https://claude.ai/code) or in the Desktop app, **Remote Control disconnected** or a **Can't reach** message means your browser or app lost contact with Claude Code on your computer. Neither message tells you whether Claude or a subagent you were watching is still working on your computer. On that computer, check the state Claude Code is in and follow the matching step to reconnect:

* **An interactive session shows `Remote Control disconnected`**: follow the reconnect steps for the reason that line gives
* **Claude Code is running and shows no failure**: an interactive session reconnects by itself once the machine is awake and online, so you don't need to act. If you used `claude remote-control`, see **Extended network outage** under Limitations
* **Claude Code isn't running**: start it again and bring the session back (section: Resume sessions after stopping the server)

### "Remote Control requires a claude.ai subscription"

You're not signed in with a claude.ai account, or another credential is taking precedence over your login. The message takes one of these forms:

* Signed out, from `/remote-control`: `Remote Control requires a claude.ai subscription.` or `/remote-control requires a claude.ai subscription.`
* Signed out, from `claude remote-control`: `You must be logged in to use Remote Control. Remote Control is only available with claude.ai subscriptions.`
* Signed in, but an API key or token is in use: `Remote Control requires claude.ai subscription auth.` followed by the credential in use, such as `ANTHROPIC_API_KEY is set, so this session is using API-key auth`. An `apiKeyHelper` setting and `ANTHROPIC_AUTH_TOKEN` are named the same way.

In your shell, run `claude auth login`. If the message names another credential, remove it and restart Claude Code:

* **`ANTHROPIC_API_KEY` or `ANTHROPIC_AUTH_TOKEN`**: remove it wherever it's set, in your shell environment or the [`env` block](/docs/en/settings-reference) of a settings file
* **`apiKeyHelper`**: remove that setting

### "Remote Control requires a full-scope login token"

You're authenticated with a long-lived token from `claude setup-token` or the `CLAUDE_CODE_OAUTH_TOKEN` environment variable. These tokens can't establish Remote Control sessions. Remove `CLAUDE_CODE_OAUTH_TOKEN` from your shell environment or the `env` block of your [settings file](/docs/en/settings-reference), run `claude auth login`, then restart Claude Code.

### "Unable to determine your organization for Remote Control eligibility"

Your cached account information is stale or incomplete. Run `claude auth login` to refresh it.

### "Remote Control isn't enabled for this account"

Claude Code checked Remote Control availability for the account you're signed in with and the check came back off. The usual cause is cached entitlements that are out of date after a plan change. Run `claude auth logout` then `claude auth login` to refresh them, and update Claude Code if you're on an old version.

Run `claude doctor` to see which individual eligibility check failed.

Before v2.1.239, this message read "Remote Control is not yet enabled for your account".

### "Couldn't verify Remote Control eligibility"

Claude Code could not reach the feature-flag service to check whether Remote Control is enabled for your account, typically because you are offline or a proxy is blocking the request. Retry once you have network access, or run `claude doctor` for details. The related message "Couldn't verify your organization's Remote Control policy" means Claude Code hit an error reading that policy, and has the same fix.

### "Remote Control requires feature-flag evaluation"

An [environment variable](/docs/en/env-vars) that turns off feature-flag evaluation is set, and the full message names the variable Claude Code found. On versions before 2.1.154, the same configuration produces "Remote Control is not yet enabled for your account" instead. What to do depends on the variable the message names:

* **`CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`, `CLAUDE_CODE_DISABLE_FEATURE_FLAGS`, or `DISABLE_GROWTHBOOK`**: unset the variable wherever it's set, in your shell environment or in the `env` block of a [`settings.json` file](/docs/en/settings-reference).
* **`DISABLE_TELEMETRY` or `DO_NOT_TRACK`**: on a Pro, Max, Ultra, Team, or Enterprise plan with `CLAUDE_CODE_DISABLE_FEATURE_FLAGS` and `DISABLE_GROWTHBOOK` unset, Remote Control stays available with these variables set, unless your organization requires Trusted Devices. If it does, unset the variable wherever it's set to use Remote Control. On v2.1.154 through v2.1.282, you see this message with either variable set, so update Claude Code to a version that meets the requirement for these variables (section: Requirements).

### "Remote Control is only available when using Claude via api.anthropic.com"

The session isn't talking to the Anthropic API directly, which Remote Control requires. This happens on Amazon Bedrock, Google Cloud's Agent Platform, and Microsoft Foundry. It also happens when [`ANTHROPIC_BASE_URL`](/docs/en/env-vars) points at a host other than `api.anthropic.com`, such as an [LLM gateway](/docs/en/llm-gateway) or proxy, even if you sign in with claude.ai. See the [error reference](/docs/en/errors) for the full cause list.

The message names what routed the session away from the Anthropic API, such as `CLAUDE_CODE_USE_BEDROCK` or a custom `ANTHROPIC_BASE_URL`. If you have an eligible claude.ai login, unset the named variable, remove it from the `env` key in [settings](/docs/en/settings) if you set it there, and restart the session.

### "Remote Control is disabled by your organization's policy"

A policy blocks Remote Control. Check these causes in order:

* **The error mentions `disableRemoteControl`**: remove the key from your settings files. If it's in [managed settings](/docs/en/managed-settings), ask your administrator. Changing your sign-in or the organization toggle won't help.
* **Your claude.ai plan is Pro, Max, or Ultra**: Claude Code is still signed in under a Team or Enterprise organization from an earlier login, so it checks that organization's Remote Control policy. Run `/status` to see which plan and organization your sign-in uses. Run `claude auth logout` then `claude auth login` to sign in again under your current plan.
* **The message doesn't say to contact your organization admin**: with the [HIPAA configuration](/docs/en/hipaa-setup) applied, Remote Control is off by default, and an Owner can turn it on once the unified HIPAA configuration is applied. Before v2.1.267, this case showed "Remote Control isn't available for your organization due to its compliance policy" instead.
  * **To check**: run `/status` and look for `HIPAA` on the `Organization configuration` line
  * **To turn it on**: ask an Owner to follow [Cloud sessions and Remote Control under the HIPAA configuration](/docs/en/hipaa-setup), then restart Claude Code
* **Remote Control works for others in your organization but not for you**: if your Enterprise organization manages your access with [custom roles](https://support.claude.com/en/articles/13930452), your roles can be the cause. Remote Control needs both the cloud sessions permission and the **Claude Code remote control** permission. Ask an Owner to check whether your roles include both and add what's missing at [**Organization settings > Roles**](https://claude.ai/admin-settings/roles).
* **An Owner sees a [Zero Data Retention](/docs/en/zero-data-retention) banner in [admin settings](https://claude.ai/admin-settings/claude-code)**: Remote Control isn't available for your organization, and an Owner can't turn it on.
* **Otherwise, an Owner hasn't enabled it for your organization**: Remote Control is off by default on Team and Enterprise plans. An Owner can enable it at [claude.ai/admin-settings/claude-code](https://claude.ai/admin-settings/claude-code) by turning on the **Remote Control** toggle. This toggle is a server-side organization setting.

Before v2.1.281, this message also appeared when Claude Code hadn't loaded your organization's policy on this machine, for example after starting offline. Later versions report that state as `Couldn't verify your organization's policy for remote control` (section: "Couldn't verify your organization's policy for remote control") instead.

### "Remote Control was turned off by your organization's policy"

Your organization's policy stopped allowing Remote Control while a session was connected, so Claude Code disconnected it. What happens to the session depends on how you started Remote Control:

* **With `/remote-control`, `claude --remote-control`, or auto-connect (section: Enable Remote Control for all sessions)**: the session keeps running without Remote Control, and Claude Code archives it at claude.ai
* **With `claude remote-control`**: the server stops and archives the sessions it was serving, then exits

To find one of these sessions again, open your [archived sessions](/docs/en/claude-code-on-the-web) at claude.ai/code.

Remote Control doesn't reconnect on its own. To turn it back on after your organization allows it again, run `/remote-control` in the session or `claude remote-control` in your shell. Either command can fail with `Remote Control is disabled by your organization's policy` (section: "Remote Control is disabled by your organization's policy") until Claude Code on this machine has fetched the changed policy. An open session fetches it about once an hour.

### "Couldn't verify your organization's policy for remote control"

Claude Code couldn't fetch your organization's policy and has no saved copy on this machine to use instead, so it keeps Remote Control off until it can confirm that your organization allows it. This usually happens when you start Claude Code offline or before a VPN connects, or when a proxy interferes with the request. On a slow connection it can also appear while the first request is still in flight.

The message takes one of these forms:

* From `/remote-control` or `claude remote-control`: `Couldn't verify your organization's policy for remote control.` followed by what to do next
* From auto-connect (section: Enable Remote Control for all sessions) when a session starts: `couldn't verify your organization's policy — check your network connection and try again`, prefixed with `Remote Control failed` in the notification and `Remote Control disconnected` in the conversation. The session then leaves Remote Control off.

Restore your network connection first. Restart Claude Code if the message says to, then run `/remote-control` or run the command again. If the message keeps appearing, run `claude doctor` and read its `Organization policy` line, which says why the policy didn't load.

Before v2.1.281, this state showed `Remote Control is disabled by your organization's policy` instead.

### "Remote credentials fetch failed"

Claude Code couldn't obtain a short-lived credential from the Anthropic API to establish the connection. To see the full error, start a session from your shell with a debug log, then search the log for `code-session`:

```bash theme={null}
claude --remote-control --debug-file claude-debug.log
```

Common causes:

* Network or proxy issue: a firewall or proxy may be blocking the outbound HTTPS request. Remote Control requires access to the Anthropic API on port 443.
* Session creation failed: if you also see `Session creation failed — see debug log`, the failure happened earlier in setup. Run the same search to find the error.

### "working folder not found"

In the terminal running `claude remote-control` (section: Start a Remote Control session), `Session failed: working folder not found:` followed by a quoted path means a session couldn't start because no folder exists at that path.

* **The server is still running**: restore the folder and start the session again, or stop the server
* **The server has exited**: run `claude remote-control` again from a folder that exists

Before v2.1.318, a session that failed this way showed `Session failed: spawn error:` and an `ENOENT` message that named a program file instead of the missing folder.

### "The program file this Remote Control started from is gone"

This warning in the terminal running `claude remote-control` (section: Start a Remote Control session) means the program file the server started from is missing, and new sessions run the newer version that replaced it. To move the server to that version too, stop it and run `claude remote-control` again. If Claude Code is installed on network storage, restart the server now and follow [Install on network storage](/docs/en/setup). Otherwise, new sessions start without a restart.

When the program file is gone and Claude Code finds no newer version to run, new sessions fail. The terminal shows an error such as `Session failed: program not found:`, or `Session failed: spawn error:` with `ENOENT`. Stop the server, [install Claude Code](/docs/en/setup) again if `claude` doesn't run in your shell, and run `claude remote-control` again. Before v2.1.318, new sessions failed this way even with a newer version installed.

### "Couldn't reconnect to your Remote Control session"

When you resume a conversation with `claude --resume` or `claude --continue`, Claude Code reconnects to the Remote Control session recorded in that conversation. This message means the reconnection failed for a reason that may be temporary, such as a network interruption or a server error, so Claude Code can't confirm whether the remote session still exists.

The full message looks like this:

```text theme={null}
Couldn't reconnect to your Remote Control session. Retry, or start a fresh session without --resume.
```

Run `/remote-control` to retry the connection, or start a new session with `claude --remote-control` to create a new Remote Control session. Your local session keeps running without Remote Control in the meantime.

If the server reports that the previous session is gone, you don't see this message. Claude Code starts a new session in its place or shows `Previous session is unavailable — run /remote-control to start a new one`.

### "Previous session is unavailable — run /remote-control to start a new one"

Claude Code couldn't bring back the previous Remote Control session and stopped instead of starting a new one on its own. You can see this message after you resume a conversation with `claude --resume` or `claude --continue`, or after Claude Code [reconnects on its own following a disconnect](/docs/en/errors).

Run `/remote-control` to start a new Remote Control session under the current login; your local session keeps running without Remote Control in the meantime. The related message `Remote Control could not verify the signed-in account — run /remote-control to reconnect` has the same fix. If you run `/remote-control` after `Previous session is unavailable` without restarting Claude Code first, Claude Code leaves the conversation's earlier messages out of the new session.

### "Remote Control got an unexpected server response"

The Remote Control server accepted a request but replied in a form this version of Claude Code couldn't read, while creating the remote session or fetching its credentials. Exit Claude Code, run `claude update`, and resume the conversation with `claude --continue`. Then run `/remote-control` to reconnect.

### "Trusted devices now required — run /remote-control to start a new session"

This message means your Remote Control session started without the Trusted Devices requirement, and the requirement now applies to you. Your local session keeps running without Remote Control.

If you set `DISABLE_TELEMETRY` or `DO_NOT_TRACK`, check the Remote Control requirement for these variables (section: Requirements) before you start a new session. At the Claude Code prompt in your terminal, run `/remote-control` to start a new Remote Control session. Then open the new session (section: Connect from another device) from your phone or browser. The new session has a different URL, and your phone or browser might not show the conversation's earlier messages.

### "Your organization requires Trusted Devices for Remote Control, but this device is not enrolled"

Your organization has Trusted Devices enabled and this machine has not enrolled yet. Run `/login` in Claude Code. Enrollment happens as part of sign-in.

### "session expired for trusted-device check"

Your sign-in is more than 18 hours old. Run `/login` in Claude Code, or confirm with Face ID, Touch ID, Windows Hello, or a passkey when claude.ai or the mobile app prompts you. See Trusted Devices.

## Related resources

* [Use Claude Code in the cloud](/docs/en/claude-code-on-the-web): run sessions in the cloud instead of your machine, configured through [cloud environments](/docs/en/cloud-environments)
* [Cross-session messaging](/docs/en/cross-session-messaging): let Claude message your sessions on other machines or your [cloud sessions](/docs/en/claude-code-on-the-web)
* [Channels](/docs/en/channels): forward Telegram, Discord, or iMessage into a session so Claude reacts to messages while you're away
* [Authentication](/docs/en/authentication): set up `/login` and manage credentials for claude.ai
* [CLI reference](/docs/en/cli-reference): full list of flags and commands including `claude remote-control`
* [Security](/docs/en/security): how Remote Control sessions fit into the Claude Code security model
* [Data usage](/docs/en/data-usage): what data flows through the Anthropic API during local, Remote Control, and cloud sessions


Source: https://code.claude.com/docs/en/claude-projects

# Let Claude coordinate ongoing work with Projects

> Hand Claude a stream of related tasks in one conversation and let it run them as parallel cloud sessions that share repositories, instructions, and memory.

> [!NOTE]
>
> Projects are in public beta on Pro, Max, Ultra, Team, and Enterprise plans. Look for the **Projects** item in the sidebar at [claude.ai/code](https://claude.ai/code) or in the Code tab of the [desktop app](/docs/en/desktop). If you don't see it there, check the **More** menu or the tabs in **Your library**.
>
> * **Pro, Max, and Ultra**: if you don't see the **Projects** item, Anthropic might not have turned Projects on for your account.
> * **Team and Enterprise**: if you don't see the **Projects** item, ask an [Owner](/docs/en/server-managed-settings) to turn Projects on (section: Turn Projects on for your organization). If you see "Project coordinator is off for your organization" or "Projects aren't available to you right now", do the same. If you're on a custom role, ask the Owner to check the permissions your role needs (section: Give custom roles access to Projects).
> * **Enterprise Standard and Chat seats**: select **Projects** in the sidebar at [claude.ai](https://claude.ai). Your seat doesn't include Claude Code, so the Code tab isn't available to you.
>
> To run work in parallel without Projects, see [Run agents in parallel](/docs/en/agents).

A project is one ongoing conversation where Claude coordinates a stream of related work for you. You tell it what needs doing and it starts a thread for each task.

Threads run in parallel, and you can check on them and steer them from your phone. Each one is a [cloud session](/docs/en/claude-code-on-the-web) unless you let Claude run it on your computer (section: Run a thread on your own computer). Cloud threads keep going after you close your laptop.

## What you can do with a project

If you already know the work you want a project to run, go straight to Create a project.

With a project, you send work to Claude as it comes up and check back on the results:

* **Send work to one place**: paste a bug report, a stack trace, or a list of tasks into the project conversation whenever one comes up. Claude starts a thread for each piece of work or passes it to the thread already working in that area, and answers quick questions in place.
* **Set context once**: every new thread starts with the project's instructions, so a rule you state once, such as which branch to target, reaches all of them.
* **Walk away and come back to finished work**: the Overview pane (section: See what needs you in Overview) shows which threads finished, which pull requests are ready for review, and which thread is waiting for your answer.

Classic projects are the earlier kind of project in claude.ai chat and Cowork. They group conversations and reference files but have no threads.

## When to use a project

A project is worth creating when the work has a goal that outlasts one session and keeps producing tasks. These kinds of work suit a project well:

* **One goal across many repositories**: "Bring every service up to the new lint config." Claude can run a thread per repository, each with its own pull request, and the Overview pane (section: See what needs you in Overview) shows which ones are ready for review.
* **An area you keep feeding**: the bugs, stack traces, and review requests for one service, pasted into the conversation as they reach you. A pitfall you tell Claude to remember after one fix is in project memory (section: Give a project standing context) for the next.
* **A build or migration bigger than a session**: "Build what `docs/spec.md` describes" or "Move the app off the deprecated ORM." The work splits into threads that each take a part, decisions you ask Claude to remember early on reach the later cloud threads, and the spec changes and bugs you find during the build go into the same conversation.
* **Work that isn't code**: a folder of contracts or a support-ticket export you keep coming back to with new questions, such as "find the ten most common integration mistakes in these tickets." Upload the documents instead of adding a repository, and threads deliver each write-up as a file in the project's **Context** tab (section: See what needs you in Overview).

In any of them you can send a batch of tasks, tell Claude to start without asking you to confirm, and walk away. When you're back, you can find the threads that need you under **Waiting on you** (section: See what needs you in Overview). You can also ask Claude to put part of the work on a schedule as a [cloud scheduled task](/docs/en/routines). If one of these is your situation, create a project.

### When something else fits better

A project still fits when only some tasks need your machine. Cloud threads work on GitHub repositories and on the files, folders, and Google Drive folders you upload to the project, and for the occasional task that needs a local database or a tool on your computer, you can ask Claude to run that task's thread on your computer (section: Run a thread on your own computer). Something other than a project fits better in these cases:

* **One task that fits in a session**: "Fix the flaky login test." Start a [cloud session](/docs/en/claude-code-on-the-web) yourself.
* **Work where every task needs your machine**: a local database, a device emulator, or an API behind your VPN. Use a local session, or [agent view](/docs/en/agent-view) to run several at once. If the work only needs local files, upload them to the project instead.
* **One task that repeats on a schedule with no conversation around it**: "Post a dependency report every Monday." Create a [cloud scheduled task](/docs/en/routines) on its own.
* **Several people giving Claude work and steering it together in a Slack channel**: see [Claude Tag](https://claude.com/docs/claude-tag/overview).

A project uses your plan faster than a single session does. Usage and cost covers what draws on your plan and how to keep it down.

## How a project is organized

A project is one coordinating conversation with Claude plus the threads it starts to do the work. These are its parts:

* **The project conversation**: one long-running session where Claude acts as the Project coordinator. In that role, Claude takes what you send, decides what becomes a thread, and keeps track of every thread it started. It sees what threads report back, not every step they take.
* **Threads**: the workers. Each is a separate session with its own context window that does one piece of work and reports back to the conversation when it finishes. A cloud thread works on its own branch and opens a pull request when the work calls for one.
* **What a cloud thread starts with**:
  * The project's repositories and files, plus its instructions and memory (section: Give a project standing context)
  * The `CLAUDE.md` in each of the project's repositories (section: What threads pick up from your repositories), but not the repositories' `.mcp.json` servers or `.claude/settings.json` hooks, permission rules, and `env`
  * The connectors (section: Get skills, plugins, connectors, and tools into threads) on your claude.ai account that its environment's [network access](/docs/en/cloud-environments) allows
  * A cloud environment (section: Choose an environment for threads) that sets its network access, environment variables, network secrets, and installed tools
* **The Overview pane**: where you see all the threads at once (section: See what needs you in Overview) and which of them need you.

Cloud threads don't pick up anything from the Claude Code setup on your own machine. Get skills, plugins, connectors, and tools into threads covers how to give them what they'd otherwise be missing.

Here is how those parts connect, from you through the conversation to the threads doing the work, with Overview tracking their state:

## Create a project

You create and use projects at [claude.ai/code](https://claude.ai/code), in the Code tab of the desktop app, or in the Claude mobile app for [iOS](https://apps.apple.com/us/app/claude-by-anthropic/id6473753684) and [Android](https://play.google.com/store/apps/details?id=com.anthropic.claude). In the browser and the desktop app, you can start a project in these ways:

* **From scratch**, when you know the stream of work you want Claude to run: open the **New project** dialog and name it. Start a new project from scratch walks through the dialog.
* **From a cloud session that's already doing the work**: bring the session's work into a project.

Check the prerequisites first.

### Prerequisites

Before you create a project, check your plan, your GitHub setup, and what the work needs to reach:

* **Plan**: you're on a Pro, Max, Ultra, or Team plan, or you have an Enterprise seat other than **Lite**. Then check that you see a **New project** or **New** button:
  * **Pro, Max, and Ultra**: open [claude.ai/code/projects/browse](https://claude.ai/code/projects/browse) in a browser and look for the button. If you see "Page not found", Anthropic might not have turned Projects on for your account.
  * **Team and Enterprise**: Projects must be on for your organization (section: Turn Projects on for your organization). On the **Projects** page in claude.ai chat or Cowork, a **New project** button isn't a sign that Projects are on, because it also creates classic projects. To check, open [claude.ai/code/projects/browse](https://claude.ai/code/projects/browse) in a browser. That page opens on Enterprise **Standard** and **Chat** seats too. If you don't see the **New project** button there, ask an Owner.
* **GitHub, if the project will work on code**: your code is on github.com rather than GitHub Enterprise Server, GitLab, or Bitbucket. Your connected GitHub account has push access to the repository, and the Claude GitHub App is installed on it. Set up GitHub access has the steps.
* **Network access, secrets, and tools**: for cloud threads, these come from the project's cloud environment (section: Choose an environment for threads). The default environment already reaches [common package registries](/docs/en/cloud-environments), so check this only if the work needs other domains, a secret, or a tool that isn't preinstalled. If the work needs an MCP server, check that it shows as connected in your [claude.ai connectors](https://claude.ai/customize/connectors).

### Start a new project from scratch

Starting a project from scratch means opening the **New project** dialog, naming the stream of work, and optionally giving it a goal and the repositories and files it works on.

**1. Open Projects**

In a browser, go to [claude.ai/code/projects/browse](https://claude.ai/code/projects/browse). In the Code tab of the desktop app, select **Projects** in the left sidebar, in its **More** menu, or in the tabs of **Your library**.

On that page, select **New project** or **New**.

**2. Fill in the New project dialog**

Scope the project to one stream of work you'll keep adding to, such as everything it takes to keep one API under its latency target. When to use a project has more examples. Then fill in the dialog's fields:

* **Name**: how the project appears in the **Projects** list.
* **What do you want to work on?** (optional): one line that becomes the project's goal, such as "Hold p95 API latency under 200 ms". Claude in the conversation works toward it. You can add a goal later in **Project settings > Memory**.
* **Context** (optional): the GitHub repositories this project works on, plus any files, folders, or Google Drive folders threads should read. Click **+** for each. Add the repositories most tasks need rather than every one the work might touch; Decide which repositories to add covers the choice, and you can add more later in **Project settings > Environment**.
* **Project coordinator**: if you see this toggle, leave it on. If you turn it off, you create a classic project (section: Classic projects).

Standing rules for how threads should work go in project instructions (section: Give a project standing context), which you set after the project exists.

**3. Create the project**

Click **Create project**. The project's conversation opens with a message box at the bottom, where you describe work for Claude.

On your first project, Claude takes a turn of its own as soon as the project is created, unless you send a message first. That turn uses your plan. In it, Claude may:

* Start one thread that explores the repository and proposes next steps, if the project has a repository it can read.
* Post **Setup recommendations**: repositories to add and scheduled tasks to create. Each recommended repository and scheduled task is on by default. Turn off the ones you don't want, then click **Update setup** to add the rest, or ignore the recommendations and describe work yourself.

The project is now in the sidebar, and its conversation is open. Your first batch covers what to set up before you send it work.

### Start from an existing session

On Team and Enterprise plans, you don't see a **Continue in project** option in a session's sidebar menu. On a Team plan, use **Move to project** for a cloud session instead. On an Enterprise plan, bring the session's work into a project yourself.

To bring a session's work into a project, look for the **Continue in project** or **Move to project** option in the session's sidebar menu or its **Move** submenu. If you see the **Move to project** option for a cloud session, move the session into a project.

If you see the **Continue in project** option for a session you started yourself, choose it, then pick from its submenu:

* Choose **Continue as new project** to create a new project from the session. The project opens, and Claude reads the session and posts **Setup recommendations** in the project conversation for you to confirm. The original session stays in your session list. If it was in the middle of a turn it keeps running, so stop it yourself if you don't want both working at once.
* Choose one of your existing projects to bring the session's work into that project. That project opens, and a message sent on your behalf asks Claude to read the session and pick up where it left off. The original session stays in your session list, unchanged.

A session on your own machine gets the same sidebar menu at claude.ai/code once you connect it through [Remote Control](/docs/en/remote-control). From a project, Claude can't read the transcript of a session that connected while the [**Require trusted devices**](/docs/en/remote-control) setting was on for your account. If that setting is off:

1. If the session isn't connected yet, run `/remote-control` in it. If it connected while that setting was on, disconnect it and connect it again first.
2. In a browser, find the session's row in the sidebar at [claude.ai/code](https://claude.ai/code), open its menu, and pick from the **Move > Continue in project** submenu.

#### Bring a session's work into a project yourself

If you don't see the **Continue in project** or **Move to project** option for a session, start a project from scratch (section: Start a new project from scratch) or open an existing one. Then either describe the session's work in the project conversation, or push the session's branch, add its repository to the project, and tell Claude the branch name.

Do the same for a session on your own machine if you don't see the **Move to project** option and one of these applies:

* The [**Require trusted devices**](/docs/en/remote-control) setting is on for your account.
* You don't use Remote Control.

### Move a chat or cloud session into a project

You can move a claude.ai chat or a cloud session into a project, where it continues as a thread. Open the chat's or session's menu, choose **Move to project**, pick a project, and confirm if you're asked to. **Move to project** is available on Pro, Max, Ultra, and Team plans if you have Projects. It isn't available on Enterprise plans.

If you don't see the **Move to project** option in a cloud session's sidebar menu, check the **Move** submenu. To move the session into a new project, choose **Move to project**, type a name for the project, select **Create**, and confirm.

#### Find or delete a moved chat or session

The new thread starts from a copy, and the original is archived:

* **A chat**: the thread includes the chat's messages and files. You find the original under **Archived** in your chats list, where you can delete it but can't unarchive it.
* **A cloud session**: the thread includes the session's messages and the files you attached, but not files Claude made. You find the original with your [archived sessions](/docs/en/claude-code-on-the-web), where you can delete or unarchive it.

> [!WARNING]
>
> The archived original is deleted automatically, 14 days after the move at the earliest, and the thread stays in the project. Some originals aren't deleted automatically, including anything you moved before you first saw a 14-day notice in the move dialog.
>
> You can't stop the 14-day deletion for a chat. To keep a cloud session, unarchive the original within 14 days of the move.

If you delete the project, or choose **Delete** in the thread's menu, the archived chat or cloud session is usually deleted too. If it's still in your archive, delete it there. If you delete only the original, the thread and its files stay in the project.

If you delete the thread, the project conversation and other threads keep what Claude already read from it.

#### Move a local session from the desktop app

To move a local session into a project as a thread, use the session's menu in the desktop app. If the session has a worktree, first see [Keep uncommitted changes when a session is archived](/docs/en/desktop). Then open the menu and choose the **Move to project** option if you see it there or in the **Move** submenu.

When you move a local session, the app copies part of it and archives the original:

* **What moves**: your messages, including anything you pasted, Claude's replies, and details such as the session's title, folder path, remote host, and tool names. Files that you attached can move too, apart from code and text files in the session's folder. The app also sends the repository's address and any remote host name to Anthropic when you open the menu and when you move the session.
* **What doesn't move**: tool output and the folder's code and text files. To bring your code, push the branch and add the repository before you move the session. After the move, tell Claude the branch name.
* **The original session**: the app archives it, but can leave it open if part of it couldn't be moved. Deleting the thread or project doesn't delete it.

### Set up GitHub access

Most GitHub setup happens once, not per project. You connect your GitHub account to Claude once, and the Claude GitHub App is installed once per repository, or once for a whole GitHub organization if you give it all repositories. You come back to these steps when you add a repository the Claude GitHub App doesn't cover yet or one in a GitHub organization that enforces SSO.

**1. Connect your GitHub account**

If you haven't used claude.ai/code before, your first visit walks you through connecting GitHub; see [Connect GitHub](/docs/en/web-quickstart). Otherwise use one of the [GitHub authentication options](/docs/en/claude-code-on-the-web).

**2. Install the Claude GitHub App on the project's repositories**

Install the [Claude GitHub App](https://github.com/apps/claude) and grant it the repositories the project will use. On a repository owned by a GitHub organization, only an organization owner can complete the install; if you aren't one, GitHub sends the owner an install request and the project can't use the repository until they approve it.

**3. Authorize SSO for organizations that enforce it**

If a GitHub organization enforces SAML SSO, reconnect GitHub and authorize the Claude app for that organization. Until you do, that organization's private repositories don't appear in the **New project** dialog or **Project settings > Environment**.

When one of these steps is incomplete, the **New project** dialog and the project page name the missing step and link to where you finish it. Finish the step there, then click **Check again** if the dialog offers it. If a repository is still missing from the list afterward, open the Claude GitHub App's installation on GitHub, at [github.com/settings/installations](https://github.com/settings/installations) for a personal account, and confirm the repository is listed under **Repository access**. For the error messages a thread or the project reports when access is still wrong, see Repository access errors.

## Work in a project

Give Claude work through the project conversation: tasks one at a time or several at once, plus updates and loose thoughts as they come up. Claude routes each message, and threads do the work and report back.

### Your first batch

Before you send a new project a batch of work, set it up so the first threads come back the way you want:

1. Write project instructions: the brief every thread starts from, such as which branch to target, how a thread checks its work, and what needs your go-ahead.
2. Send one small piece of the real work, or start one of the threads Claude suggested if it offered any, and open the thread when it finishes to see how it reports back and what it did on its branch. If it assumed something wrong or couldn't reach what it needed, Threads guessed or stalled instead of asking covers where to fix that.
3. Check the model and effort for new threads in the **Threads** setting in **Project settings > General**. To use a different model for one task or thread, see Choose models and let Claude manage context.
4. Ask Claude to propose threads before starting them and to run a few at a time (section: Tune how Claude runs a project), and drop those limits once a few threads come back the way you want.

### Send work and read results

Claude decides where each message you send in the conversation goes:

* A quick question usually gets an answer in the conversation.
* New work goes to a new thread or to a thread already working in that area, and Claude tells you which. Each new thread shows up in the conversation, and you click it to open the thread.
* Several unrelated tasks in one message become separate threads.

If Claude routes something differently than you wanted, say so. Tune how Claude runs a project lists things you can tell it, such as reusing an existing thread for follow-ups or answering in place instead of starting a thread.

A thread's full results stay in the thread, so open the thread to read them. Files a thread produced are also in the project's **Context** tab (section: See what needs you in Overview).

Sometimes Claude proposes threads instead of starting them, in a **Suggested threads** list. Click the arrow on a suggestion to start that thread. When several are listed, a button under the list starts all of them.

### Review a thread's pull request

When a cloud thread changes code, this is what it does unless you tell it otherwise:

* **Branch**: works on a new branch, started from the repository's default branch.
* **Pull request**: opens one when you ask, and can open one on its own for a bug fix or another concrete change.
* **After it opens**: watches the pull request with [auto-fix](/docs/en/claude-code-on-the-web) turned on, whether or not auto-fix is on for your other cloud sessions. It pushes fixes when CI fails, addresses review comments, and replies in the thread when checks pass and the pull request is ready for you.

To change when threads open pull requests, for example only when you ask, or which branch they start from, say so in the task or in project instructions (section: Write project instructions).

### See what needs you in Overview

The Overview pane beside the conversation tracks the project's threads. It's already open the first time you open a new project. To reopen it after you close it, click the side panel button at the top right of the project. While the pane is closed, the button shows a dot when a thread is waiting on you.

In the desktop app, a notification appears by default when Claude posts in the conversation, a thread hits an error, or a thread needs your input. None appears while you're viewing the project. To also get one each time a thread finishes a turn, or to turn them off for a project, choose **Notifications** in the project's sidebar menu. In a browser, check the dot on that side panel button.

The pane's **Threads** tab groups threads by state:

| Group | What's in it |
| :- | :- |
| **Ready for review** | Threads whose pull request is open and awaiting review |
| **Waiting on you** | Threads that need your reply or approval, or that failed |
| **Working** | Threads still running |
| **Landing** | Threads whose pull request is queued to merge, or approved with auto-merge on |
| **Idle** | Threads that finished and aren't waiting on anything |
| **Resolved** | Threads marked done: by you from the thread's menu, by Claude once you've taken the last step, such as merging its pull request, or automatically after a week with no activity. You can reopen one from the same menu |

Open the project's files and scheduled tasks in the pane:

* **Context**: the files and folders you added and the files that threads produced. Click the **Context** tab beside **Threads**.
* **Scheduled tasks**: the [cloud scheduled tasks](/docs/en/routines) Claude set up from this project. Select it from the **+** after the tabs.

### Open a thread when you need control

Click a thread in the conversation or its row in the **Threads** tab to open the thread in the Overview pane. From there you can:

* Read Claude's messages and see what the thread is working on now.
* Steer the task by writing in the thread's own message box. A message there goes straight to that thread, while a follow-up in the project conversation reaches it only when Claude matches the follow-up to that thread.
* Answer a permission prompt the thread is waiting on.
* Interrupt the thread with **Stop**, which replaces the send button while the thread is working.

### Choose models and let Claude manage context

Set the model and [effort level](/docs/en/model-config) for new threads, and the model for the project conversation, in **Project settings > General**:

* **Threads**: the model and effort for new threads. To use a different model for one task, ask for it in the task; for a thread already running, use that thread's model picker.
* **Coordinator**: the model for Claude in the project conversation.

Threads [compact](/docs/en/glossary) automatically, and the conversation works from recent messages, recent threads, and project memory rather than its full history. Put anything Claude should remember in project memory (section: Give a project standing context). If one thread outgrows its context, it shows Claude ran out of context on this turn.

### Tune how Claude runs a project

Tell Claude in the conversation how many threads to run at once, when to post updates, and when to open pull requests. If Claude is coordinating in a way you don't want, say so. For example, you can say:

* "Propose threads and wait for my go-ahead before starting them" or "Start these now without asking me to confirm"
* "Run at most two threads at a time" or "Reuse an existing thread for follow-ups in the same area"
* "Post shorter updates" or "Only post when something finishes or is blocked"
* "Give me a status update on every thread"
* "Do this task with a smaller model"
* "Don't open a pull request until I've seen the plan"
* "Tell me what's wrong in these repositories and don't fix anything yet", when you want to go through the findings before any of them becomes a thread
* "Answer that here instead of starting a thread", when Claude starts a thread for something you meant as a quick question

Claude saves preferences like these to project memory (section: Give a project standing context) on its own and follows them in later cloud threads. They're instructions Claude keeps to, not enforced settings, so a thread limit you give this way isn't a hard cap. Add one to project instructions when you want it worded exactly and applied to every thread from the start.

### Unblock a thread waiting on approval

When a thread needs your approval, the prompt is inside that thread and the thread waits until you answer it. If you tell Claude in the project conversation to proceed, the thread keeps waiting.

Threads run in [auto mode](/docs/en/permission-modes) when it's available, so most tool calls run without asking you. Cloud threads don't read [permission rules](/docs/en/permissions) from a repository's `.claude/settings.json`, so you rely on auto mode and on the approvals you give.

### Run a thread on your own computer

Some tasks need something only your computer has, such as a local database, a device emulator, or an API behind your VPN. For a task like that, ask Claude to run its thread on your computer. When Claude starts it as a [Remote Control](/docs/en/remote-control) session, that thread is a Claude Code session in a folder on your computer.

Compared with a cloud thread, a thread that runs through Remote Control:

* Works with the files, tools, MCP servers, and Claude Code settings on that machine, including its hooks and permission rules, instead of the project's cloud environment
* Starts with the project's instructions, but not with its memory files loaded
* Runs only while that computer is awake with Remote Control turned on

On Team and Enterprise plans, [Remote Control must be on for the organization](/docs/en/remote-control), and an [Owner](/docs/en/server-managed-settings) turns it on.

**1. Connect the folder**

On the computer that has the folder the task needs, make it available through Remote Control in one of two ways. Both need Claude Code v2.1.302 or later on that computer.

* **In the Claude desktop app**: set the [Remote Control dropdown](/docs/en/desktop) to **Continue and start new sessions** or **Only start new sessions**. Add the folder to the **Folders** list in the app's settings. Threads can run on this computer while the app is open. If you don't see the dropdown, connect from a terminal instead.
* **In a terminal**: run `claude remote-control` in the folder and leave it running. In a git repository, add `--spawn worktree` to give each thread there its own [worktree](/docs/en/worktrees) instead of the folder itself.

**2. Ask for the task**

In the project conversation, choose **Work locally** from the **+** menu, or **Work in a local folder** in the desktop app, and write what you want done. Saying in the message that the task should run on your computer works too.

**3. Allow the folder if Claude asks**

For a folder outside **Folders Claude can use without asking** in **Project settings > Environment**, Claude answers with an **Allow Claude to work in a folder on your computer** card. If the card lists several folders, pick one.

Two threads working in one folder at the same time can overwrite each other's changes. If the folder is a git repository, you can turn on **Worktree** in the folder's options to give this thread its own worktree instead. Then click **Allow once** on the card.

The thread runs in [auto mode](/docs/en/permission-modes), so Claude runs commands and edits files in that folder without asking you each time. If auto mode is unavailable or turned off in that computer's Claude Code, the thread runs without it, and any permission prompt it raises waits for your answer in the thread, as Unblock a thread waiting on approval describes.

To run the thread in another mode, start `claude remote-control` with [`--settings`](/docs/en/remote-control) and a file that sets [`disableAutoMode`](/docs/en/settings-reference) to `"disable"`. Then [`permissions.defaultMode`](/docs/en/permission-modes), in that file or in that computer's settings, can pick another mode, such as `default`, `plan`, or `dontAsk`.

While the thread runs, a laptop icon in its header shows whether your computer is connected. Click it to see which folder the thread is using or to turn the connection off. The thread pauses while that computer is asleep, and stops if the desktop app or `claude remote-control` quits.

* **To get the thread going again**: see Lost contact with your folder
* **To keep the computer from sleeping on its own**: in the desktop app, set the **Keep computer awake for Claude Code** dropdown to **While Remote Control is on** in **Settings > Code** or **Settings > Claude Code**

### Message another project

Claude in one project can message Claude in another of your projects, to pass on a decision, ask a question, or hand over work. Messages between projects are available on Pro, Max, and Ultra plans. On Team and Enterprise plans, an [Owner](/docs/en/server-managed-settings) first needs to turn on the **Messages between projects** setting at [**Organization settings > Projects**](https://claude.ai/admin-settings/projects).

In the project conversation, say what to send and name the project it goes to. For example:

* "Tell my Payments API project that the v2 endpoint is live"
* "Ask my Docs site project which pages still mention the old endpoint"
* "Send this stack trace to my Mobile app project and ask for a fix"

The first time you message a project, Claude shows you the message and asks before sending it:

* **Allow once**: sends this message
* **Always allow**: sends this message and lets the two projects message each other from then on.
* **Deny**: doesn't send the message

If Claude in the other project replies, the reply appears in the conversation you sent the message from.

#### Stop messages between projects

At claude.ai/code or in the desktop app, open **Project settings > General** and turn off **Let this project and other projects message each other**. This also clears the project's **Always allow** choices for messages.

### Let Claude read another project

If you turn on access to one of your projects, Claude in all your other projects can read its project conversation (section: How a project is organized), threads, files, and instructions. In some cases it can also read the project memory (section: Give a project standing context). Claude can stop, rename, archive, or restore the project's threads too. Access is available on Pro, Max, and Ultra plans and is off for each project by default.

To have Claude read another project, name it in the project conversation and say what you need, such as "Check my Payments API project for how it handles retries". Claude then asks for access. If you select **Always allow**, you turn on that project's **Let Claude access this project from elsewhere** setting. Claude in all your other projects can then access that project until you turn the setting off.

#### Turn Claude's access to a project on or off

At claude.ai/code or in the desktop app, open **Project settings > General** in the project you want Claude to read, and turn **Let Claude access this project from elsewhere** on or off. When it's on, [Claude Duet](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet) can access the project too.

If you allow access to a project in Claude Duet, Claude in your other projects can access it too, unless you turned that project's setting off. If you turn on **Access all my projects** in Claude Duet's settings, all your projects open to each other, except any whose setting you turned off. If you turn that switch off later, the projects it opened stay open.

## Give a project standing context

Project memory, project instructions, and the project's repositories, files, and environment carry context across threads. You set each one once.

| Context | What it carries | How you set it |
| :- | :- | :- |
| Project memory | Notes Claude keeps about the project, such as requirements, decisions, and pitfalls, stored as files. Every cloud thread reads the index file `MEMORY.md` when it starts and opens the other files when it needs them | Ask Claude in the project conversation or any cloud thread to remember a requirement, a decision, or a pitfall, or to forget one. Read the files, or delete any except `MEMORY.md`, in **Project settings > Memory** |
| Project instructions | Text sent to each new thread and to Claude in the project conversation, up to 16,000 characters. Write project instructions covers what to put in it | **Project settings > General > Project instructions**, or ask Claude to change the instructions |
| Repositories, files, and environment | The repositories every cloud thread clones, the folders and files it can read under `/mnt/project-files`, and the cloud environment it runs in | Repositories and environment in **Project settings > Environment**, or ask Claude in the conversation to add a repository to the project. Files and folders (section: Add files and folders) in the project's **Context** tab (section: See what needs you in Overview) |

> [!NOTE]
>
> Project memory is separate from the [auto memory](/docs/en/memory) of your local sessions. Its files appear under **Auto memory** in **Project settings > Memory**.

Each cloud thread also reads the `CLAUDE.md` files in the project's repositories when it starts. Put instructions about a repository in its `CLAUDE.md`, and notes about the project in project memory.

If memory is off in your [claude.ai settings](https://claude.ai/settings/capabilities?highlight=memory), Claude can't read or save project memory. Turn it on there, then restart Claude and start a new thread.

### Write project instructions

Project instructions are the brief every new thread starts from. Click the gear in the project header to open **Project settings**, then go to **General > Project instructions**. A useful brief covers:

* What the project is for
* Where the work happens: which repositories, which branch to start from, how to name pull requests
* How a thread checks its own work before calling it done
* What to do when something it needs is missing
* What needs your go-ahead first

For example:

```text theme={null}
This project holds p95 latency for the payments API under 200 ms: profiling, query and caching fixes, and the dependency upgrades that come with them, in the payments-api repository.

- Branch from main and open one draft pull request per thread.
- Before you call work done, run `make test` and `make lint` and paste the summary lines in your final message.
- If you can't reach something you need, such as a repository, a secret, an API, or a connector, say exactly what's missing in your first message and stop. Don't substitute, mock, or guess.
- Don't merge, force-push, or change CI configuration without asking me in the thread.
```

Rules about one repository, such as its build commands, belong in that repository's `CLAUDE.md`, which every cloud thread reads when the repository is part of the project. Once work is underway, when you correct a thread, also tell Claude to remember the correction: it goes into project memory (section: Give a project standing context) and later cloud threads start with it.

### Decide which repositories to add

Every cloud thread starts with the code and `CLAUDE.md` of the repositories you add to the project, but not their `.mcp.json` servers or `.claude/settings.json` hooks, permission rules, and `env` (section: What threads pick up from your repositories). Repositories you don't add are still within reach: a cloud thread can add one to itself when its task needs it. Most projects use both:

* **Add it to the project**, in the **New project** dialog, in **Project settings > Environment**, or by asking Claude in the conversation to add it to the project. Every cloud thread from then on clones it and starts with its `CLAUDE.md` loaded, whether or not the task touches it.
* **Leave it off and let threads add it when needed.** A cloud thread whose task needs a repository the project doesn't have can add it to itself, and a note in the thread says it was added to this thread only. The clone happens partway through the task, so that repository's `CLAUDE.md` wasn't there when the thread started. The next thread starts without it. A repository added this way needs the same prerequisites as a project repository: the Claude GitHub App installed on it and push access from your GitHub account.

A project doesn't need a repository at all. Its cloud threads can still research, write documents, and write and run code in their own sandbox. They deliver files to the project's **Context** tab. Any of its cloud threads can still add a repository to itself when a task calls for one.

For a project that spans many repositories, such as one feature with server, web, mobile, and desktop code, add the one or two repositories nearly every task touches and name the others in project instructions (section: Write project instructions) so Claude knows where the rest of the code lives. Cloud threads then start small and pull in the other repositories only for the tasks that need them.

### Add files and folders

To give threads files and folders to read, add them in the **New project** dialog's **Context** field, or afterward in the project's **Context** tab (section: See what needs you in Overview). These limits apply to what you add:

* **Files you upload at claude.ai/code or in the desktop app**: up to 1,000 files and 2 GB at a time, with a single file up to 480 MB.
* **Folders you upload**: hidden files and `node_modules` aren't added. A project holds up to 10 folders and Google Drive folders combined, and single files don't count toward that limit.
* **Changes after upload**: uploads are copies, so a change you make on your computer afterward doesn't reach the project until you upload the file again and choose **Replace** when asked about the existing name.

### What threads pick up from your repositories

Cloud threads can load each repository's skills, agents, and commands. A cloud thread starts with each repository's `CLAUDE.md` instructions, but not the repositories' `.mcp.json` servers or `.claude/settings.json` hooks, permission rules, and `env`.

| In each repository | In a cloud thread |
| :- | :- |
| `CLAUDE.md`, `.claude/CLAUDE.md`, and `.claude/rules/` at the repository root | Loaded from every repository when the thread starts. [Path-specific rules](/docs/en/memory) don't load at the start |
| Skills, agents, and commands under `.claude/` | Loaded from every repository, except in threads that skip them (section: Threads that skip repository skills) |
| MCP servers in `.mcp.json` | Not loaded. Use the connectors on your claude.ai account instead, as Get skills, plugins, connectors, and tools into threads describes |
| Permission rules in `.claude/settings.json` | Not applied. Approve tool calls inside the thread, as Unblock a thread waiting on approval describes, or run the thread as a Remote Control session (section: Run a thread on your own computer) |
| Hooks in `.claude/settings.json` | Not run. To use your hooks, run the thread as a Remote Control session (section: Run a thread on your own computer) |
| `env` in `.claude/settings.json` | Not applied. Set environment variables in the cloud environment (section: Choose an environment for threads) |

#### Threads that skip repository skills

A cloud thread doesn't load its repositories' skills, agents, or commands in cases such as these:

* **Older thread**: if the thread started before October 1, 2026, ask Claude to start a new one
* **Repository name that starts with a dot**: if the thread started before December 8, 2026 and a repository name other than `.github` or `.permissions` starts with a dot, ask Claude to start a new thread
* **Self-hosted environment**: [add your skills, agents, and commands to the runner image](/docs/en/self-hosted-environments-configuration)

### Choose an environment for threads

Every new cloud thread starts in the project's [cloud environment](/docs/en/cloud-environments). The environment sets which domains threads can reach, which environment variables they have, which network secrets are added to their requests, and what the setup script installs before Claude starts. Cloud threads use a default environment until you pick one in **Project settings > Environment**.

If cloud threads need to reach an internal API or a private package registry, or need a token your machine normally holds, change the environment rather than the project: see [Network access](/docs/en/cloud-environments), [Add network secrets](/docs/en/cloud-environments), and [Setup scripts](/docs/en/cloud-environments).

### Get skills, plugins, connectors, and tools into threads

Cloud threads don't have the skills, MCP servers, plugins, and tools installed only on your machine. A thread that Claude runs on your machine through [Remote Control](/docs/en/remote-control) uses what's installed there. To make skills, plugins, MCP servers, and tools available to cloud threads, do the following:

* Skills: enable them for your claude.ai account, and cloud threads load the [skills you enable there](/docs/en/skills), apart from [some threads in a self-hosted environment](/docs/en/self-hosted-environments-configuration). For skills committed to a repository, see What threads pick up from your repositories.
* Plugins: enable them for your claude.ai account at [claude.ai/customize/plugins](https://claude.ai/customize/plugins), and the cloud threads that Claude starts load them.
* MCP servers: cloud threads get their MCP tools from the connectors on your claude.ai account, which are MCP servers you connect once at [claude.ai/customize/connectors](https://claude.ai/customize/connectors). [How connectors reach Claude Code](/docs/en/mcp) lists the rules for cloud sessions and the settings that turn connectors off.
* Command-line tools and packages: install them in the environment's [setup script](/docs/en/cloud-environments).

To see which connectors a running cloud thread has at claude.ai/code, open the thread and select **Connectors** from the **+** menu beside its message box. Turning a connector off there removes it from that thread and saves that as your account default, so new threads and claude.ai chats start without it until you turn it back on. A cloud thread picks up a connector you add or reconnect after the next message you send it.

## Project settings reference

You change project settings at claude.ai/code or in the desktop app, not in `settings.json`. Open **Project settings** from **Settings** in the project's sidebar menu or from the gear in the project header.

Settings save as you change them; a text field you're editing, such as the goal or instructions, shows **Save changes** and **Discard** until you leave it. Changes to instructions, repositories, and environment in **Project settings** reach new threads, not threads already running.

| Setting | Section | What it controls |
| :- | :- | :- |
| Name and icon | General | The project's name and icon in the sidebar |
| Initial goal | Memory | The project's one-line goal |
| Coordinator | General | The model for Claude in the project conversation |
| Threads | General | The model and [effort level](/docs/en/model-config) for new threads |
| Project instructions | General | Standing rules (section: Give a project standing context) every new thread receives |
| Repositories in every thread | Environment | The repositories new cloud threads clone |
| Cloud environment | Environment | The cloud environment (section: Choose an environment for threads) new cloud threads run in |
| Usage | Usage | Token use (section: Usage and cost) by thread |
| Memory | Memory | The project's memory files (section: Give a project standing context) |
| Continue threads automatically when usage limits reset | General | Whether a thread or the project conversation that stops at a usage limit continues on its own when the limit resets. On by default. |
| Let Claude access this project from elsewhere | General | Whether Claude in your other projects can read this project and manage its threads. Off by default, unless you allowed access in Claude Duet. |
| Let this project and other projects message each other | General | Whether this project can message your other projects (section: Message another project) and receive messages from them. On by default. |
| Restart Claude | Advanced | Restarts the project conversation when Claude stops responding there |
| Pause | Advanced | Pauses the project; see Pause, archive, or delete a project |

### Pause, archive, or delete a project

Use the **Pause** button in **Project settings > Advanced**, and the **Archive** and **Delete** options in the project's sidebar menu:

* **Pause**: interrupts the project conversation and every running cloud thread, and blocks new threads, scheduled task runs, and messages until you resume it. Click **Resume** in the same place or on the banner that replaces the project's message box; a paused thread continues when you send it a message after that.
* **Archive**: hides the project from the sidebar and archives its cloud threads, which stops any that were running or watching a pull request. Scheduled tasks in the project don't run while it's archived. To bring the project back, open it from the Projects page and click **Unarchive**, then tell Claude in the project conversation which work to pick up.
* **Delete**: permanently removes the project along with its threads, its memory, and its files, and turns off the project's scheduled tasks. This can't be undone. Branches and pull requests the threads pushed to GitHub aren't affected.

After you pause or archive the project, a thread on your computer (section: Run a thread on your own computer) keeps running. To stop that thread, click the laptop icon in its header and select **Disconnect**.

## Turn Projects on for your organization

To turn Projects on for a Team or Enterprise organization, an [Owner](/docs/en/server-managed-settings) needs to turn on three settings in this order: **Cloud sessions**, **Chat and Cowork unified**, and **Project coordinator**. On a Team plan, the **Project coordinator** setting can be on by default, and you can turn it off (section: Turn Projects off). Some organizations can't use Projects, so check the organization and seat requirements before you start.

**1. Turn on Cloud sessions**

Go to [**Organization settings > Claude Code**](https://claude.ai/admin-settings/claude-code) and turn on the **Cloud sessions** setting.

**2. Turn on Chat and Cowork unified**

Go to [**Organization settings > Capabilities**](https://claude.ai/admin-settings/capabilities) and turn on **Chat and Cowork unified**, the setting for the [unified Claude experience](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude).

**3. Turn on Project coordinator**

Go to [**Organization settings > Projects**](https://claude.ai/admin-settings/projects) and turn on the **Project coordinator** setting. Project coordinator (section: How a project is organized) is the role Claude takes in a project.

To confirm Projects are on, go to [claude.ai/code/projects/browse](https://claude.ai/code/projects/browse) and check that it has a **New project** button.

For billing and data exports, see the Help Center article [Turn on the new version of projects for your Team or Enterprise organization](https://support.claude.com/en/articles/18672918-turn-on-the-new-version-of-projects-for-your-team-or-enterprise-organization).

### Organization and seat requirements

Projects aren't available to some organizations, including those that have:

* [HIPAA enabled](/docs/en/hipaa-setup)
* [Zero Data Retention](/docs/en/zero-data-retention)
* Customer-managed encryption keys (CMEK)
* Some [custom data retention](https://support.claude.com/en/articles/10440198-configure-custom-data-retention-controls-for-enterprise-plans) settings. If yours is one of them, you see "Projects isn't available for organizations with a custom data retention period" when you turn on the **Project coordinator** setting.

On Enterprise, members need a [seat type](https://support.claude.com/en/articles/13393991-purchase-and-manage-seats-on-enterprise-plans) other than **Lite**, such as **Standard** or **Chat**. To change a member's seat type, go to [**Organization settings > Members**](https://claude.ai/admin-settings/members).

### Give custom roles access to Projects

If your Enterprise organization uses [custom roles](https://support.claude.com/en/articles/13930452), a member on a custom role needs six permissions to use Projects. Turn the permissions on in the role at [**Organization settings > Roles**](https://claude.ai/admin-settings/roles):

* **Chat section**: **Chat**, **Code execution and file creation**, **Chat and Cowork unified**, and **Projects**
* **Claude Code section**: **Claude Code** and **Claude Code cloud sessions**. A member on a **Standard** or **Chat** seat needs these two permissions too.

When a custom role is missing one of the six permissions, you see an **On for some roles** caption beside the **Project coordinator** toggle at [**Organization settings > Projects**](https://claude.ai/admin-settings/projects). To add the missing permissions, select **Edit role access** beside the toggle.

If a role uses the **All generally available** option, also turn on the **Projects** permission in that role, because Projects are in beta.

### Members keep classic projects

After you turn Projects on, members keep their classic projects, the kind they already have in claude.ai chat and Cowork.

A member can upgrade a classic project they created, from that project's page. Some projects can't be upgraded, such as a shared or archived project.

After an upgrade, the member has two projects, the new one and the original:

* **The new project**: has copies of the original's instructions, files, and memory. Its `UPGRADE-NOTES.md` file lists anything that was skipped.
* **The original**: archived. The member can restore it from its page with the **Restore** button. The new project stays, and what they added to it isn't copied back.

### Turn Projects off

To turn Projects off, go to [**Organization settings > Projects**](https://claude.ai/admin-settings/projects) and turn off the **Project coordinator** setting. While it's off, members can still open, read, pause, archive, and delete their projects, but they can't send messages or start threads. In place of the message box, they see a message such as "Project coordinator is off for your organization. Ask your admin to turn it on."

[Cloud scheduled tasks](/docs/en/routines) in a project skip their runs while the **Project coordinator** setting is off.

#### Stop threads that are already running

When you turn the **Project coordinator** setting off, threads that are already running aren't interrupted. To stop them, ask members to do this:

* **Cloud threads**: pause their projects (section: Pause, archive, or delete a project), then resume them after you turn the **Project coordinator** setting back on.
* **Threads on their own computer**: quit the desktop app or `claude remote-control` (section: Run a thread on your own computer), whichever they connected the folder with.

## Usage and cost

A thread that stops at your plan's limit waits and by default continues on its own when the limit resets. Its work then counts against your next usage window. To keep threads from continuing, see A thread hit the usage limit.

If you need more usage than your plan includes, [add usage credits to your subscription](/docs/en/costs). If you manage a Team or Enterprise organization, see [Manage costs for your organization](/docs/en/costs) and the [Claude Enterprise consumption guide](https://support.claude.com/en/articles/14782391-claude-enterprise-consumption-guide).

### What draws on your plan

You reach your usage limits sooner with a project than with a single session, especially on a Pro plan.

Running threads, the project conversation, and threads watching a pull request each use your plan:

* **Running threads**: each is a full session, and several can run at once.
* **The conversation**: Claude uses tokens of its own reading what threads report and deciding what to do next.
* **Threads watching a pull request**: an idle thread wakes up and uses your plan again when CI fails or a review comment arrives on its pull request. To stop that, ask in the thread for it to stop watching the pull request.

An idle project uses your plan only when something wakes it, such as a scheduled task, a watched pull request, or a thread waiting on a limit.

### See and reduce a project's usage

Open **Usage** in **Project settings** to see token use by thread and how much went to the project conversation. You can bring usage down in the following ways:

* When a thread has been idle longer than the [cache lifetime](/docs/en/prompt-caching), ask Claude to start a fresh thread for new work. The idle thread re-reads its whole conversation when a follow-up reaches it, so a fresh thread can use less.
* For work that doesn't need the largest model, choose a smaller model (section: Choose models and let Claude manage context), or a lower effort level for threads.
* Ask Claude in the project conversation to run fewer threads at a time, or to answer small questions itself instead of starting a thread.

## How projects relate to other Claude Code features

Several Claude Code features let more than one session work at the same time, so running work in parallel is not by itself what a project is for. In a project, Claude starts and tracks the sessions instead of you, and each one starts from the same instructions. This is how each neighboring feature connects to a project:

* **Claude Tag**: [Claude Tag](https://claude.com/docs/claude-tag/overview) is Claude in your team's Slack channels, on Team and Enterprise plans. Anyone in a channel can give it work, everyone in the channel sees and steers it, and it uses connections an admin set up for that channel.

  You give a project its work, and it uses your own GitHub access and connectors. [How Claude Tag differs from Cowork and Claude Code](https://claude.com/docs/claude-tag/concepts/how-it-works#how-claude-tag-differs-from-cowork-and-claude-code) has the side-by-side.
* **Cloud sessions**: every thread is a [cloud session](/docs/en/claude-code-on-the-web) unless you let Claude run it on your machine. Either way, Claude starts and tracks it instead of you. You can also bring the work of a cloud session you started yourself into a project.
* **Scheduled tasks**: when you ask for scheduled work in a project, Claude creates a [cloud scheduled task](/docs/en/routines) that runs as threads in that project and appears in its **Scheduled tasks** view. Scheduled tasks you create outside a project keep working on their own.
* **Remote Control**: [Remote Control](/docs/en/remote-control) connects claude.ai to a Claude Code session running on your machine. A project uses it to run a thread on your computer (section: Run a thread on your own computer).
* **Local sessions and agent view**: a session you start yourself in your terminal or IDE stays outside your projects, though you can bring its work into one. [Agent view](/docs/en/agent-view) is a screen for tracking several local sessions side by side, and you still start each one and give it its task yourself.
* **Worktrees**: a [worktree](/docs/en/worktrees) gives each local session its own working copy of a repository. Cloud threads don't need them: each clones its repositories into its own cloud sandbox and works on its own branch.
* **Agent teams**: an [agent team](/docs/en/agent-teams) is one terminal session that starts teammate sessions for a single task.
* **Subagents**: a [subagent](/docs/en/sub-agents) runs inside one session, does a side task in its own context window, and returns a summary to that session. A project's threads are whole sessions that Claude starts and that report back to the project conversation, and a thread can still use subagents for its own side tasks.

[Run agents in parallel](/docs/en/agents) compares these options side by side.

### Classic projects

A classic project is the earlier kind of project in claude.ai chat and Cowork. It groups conversations and reference files, without threads or a Project coordinator (section: How a project is organized). To use or upgrade one, see [What are projects?](https://support.claude.com/en/articles/9517075-what-are-projects). If you're an Owner, see Members keep classic projects.

## Limitations

* With a Claude account, projects are available at claude.ai/code, in the desktop app, and in the Claude mobile app. They aren't available in the terminal CLI, the VS Code extension, or the JetBrains plugin.
* Project threads are [cloud sessions](/docs/en/claude-code-on-the-web), or sessions on your own machine connected through [Remote Control](/docs/en/remote-control). [Security](/docs/en/security) and [Data usage](/docs/en/data-usage) cover how cloud sessions are isolated and what's retained, and [Connection and security](/docs/en/remote-control) covers how a thread on your machine connects and what's stored.
* A cloud thread's sandbox pauses between turns and resumes when the thread continues. If the sandbox can't be resumed, the thread continues from a fresh clone, so uncommitted changes can be lost. On long tasks, ask Claude to commit and push work in progress.
* A project belongs to one user. You can't share a project with another user.
* A thread belongs to one project. You can't move or copy a thread to another project, or move it out to stand alone. To bring work in, choose **Move to project** for a chat or cloud session, or **Continue in project** where a session's menu shows that instead. You can't merge two projects into one.

## Troubleshooting

For the GitHub setup prompts in the **New project** dialog, see Set up GitHub access.

### A thread looks stuck

Claude doesn't post each step a thread takes, so a thread that shows as running with no new messages in the project conversation is usually still working. A new cloud thread also provisions its [cloud environment](/docs/en/cloud-environments) before Claude begins, so its first update takes a moment. Open the thread to see what it's working on. If the thread is waiting on a permission prompt, answer it there.

### Threads guessed or stalled instead of asking

When several threads come back having assumed something wrong, worked around missing access, or stopped with "blocked", the cause is usually the same gap in the project's setup rather than a problem with each task. Sort out which threads are sound before you fix anything:

1. Ask Claude in the conversation: "For every open thread, list what you asked it to do, what it assumed or couldn't reach, and what it's waiting on." Claude reads each thread and answers in the conversation.
2. For threads that started from a wrong assumption, open the thread from the **Threads** tab and mark it resolved from its menu, or tell it what to do instead. Its branch and any pull request stay on GitHub until you delete them.
3. Fix the gap once, in project instructions (section: Give a project standing context) or the environment (section: Choose an environment for threads), then send one thread before sending the rest of the work again as new threads.

### Claude's replies aren't getting through

If the project conversation shows a "Claude's replies aren't getting through" banner, click **Restart Claude** on it. You can also go to **Project settings > Advanced** and click **Restart** in the **Restart Claude** row. Claude reconnects to the conversation; any reply it was in the middle of writing is lost, and threads aren't affected.

### Repository access errors

These messages mean a thread or the project can't reach one of its repositories:

* **"Couldn't start the session — Claude doesn't have GitHub access to this project's repository"**, reported before the thread starts, when the Claude GitHub App isn't installed on that repository, is suspended, or isn't linked to the GitHub account you connected.
* **"Unable to access your repository"**, reported by a thread when its clone fails: GitHub rejected the clone, the repository wasn't found under the name the project has, or the branch the thread was asked to start from doesn't exist.

To fix GitHub access, click the button the message offers, such as **Install on GitHub** or **Select repositories**. If there's no button, follow Set up GitHub access. After the fix, ask Claude in the project conversation to start a new thread for the same work.

### A thread hit the usage limit

When a thread or the project conversation stops at your plan's five-hour or weekly limit, it waits and by default continues on its own when the limit resets.

To keep a thread or conversation from continuing, turn off **Continue threads automatically when usage limits reset** in **Project settings > General** (section: Project settings reference) before the reset. The setting is for the whole project. To continue with the setting off, send the thread or conversation a message after the reset. [Usage limit errors](/docs/en/errors) explain the limits and when they reset.

### Additional usage credits are required

A thread or the project conversation made a request your plan covers only with usage credits, and usage credits aren't turned on. For example, it asked for a model or context size your plan doesn't include. [Add usage credits to your subscription](/docs/en/costs) covers who can turn them on or buy them on each plan. Once credits are available, send another message to retry.

### Lost contact with your folder

A thread running on your computer shows this when the Claude Code session there stopped responding, usually because the computer went to sleep or the desktop app or `claude remote-control` quit. Wake the computer. If the desktop app or `claude remote-control` is no longer running there, start it again:

* **Desktop app**: reopen the app and confirm the [Remote Control dropdown](/docs/en/desktop) is still set to **Continue and start new sessions** or **Only start new sessions**
* **Terminal**: run `claude remote-control` again in the same folder

### Other messages

These messages name their own cause. The table gives the next step for each.

| Message | What to do |
| :- | :- |
| "Unable to connect to repository" with "Claude couldn't reach GitHub to fetch your repository" | Wait a moment, then ask Claude in the project conversation to start a new thread for the same work |
| "Unable to connect to repository" with "Claude couldn't access your repository or environment" | Your GitHub account needs push access to the repository, and the environment must still exist. Check both in **Project settings > Environment**, then retry |
| "Couldn't show the setup proposal" | The app you have open is older than the **Setup recommendations** Claude sent. Refresh the page or restart the desktop app, or ask Claude to propose the setup again |
| "The project's environment was removed" | Choose a different environment in **Project settings > Environment**; the change applies to new threads |
| "Setup script failed" | [Setup script failed](/docs/en/web-quickstart) lists common causes. Fix the script in the environment, then ask Claude in the project conversation to run the task in a new thread, so the script runs again |
| "Claude ran out of context on this turn" | The thread filled its context window. If the message says the thread continues in a fresh session, it carries on by itself; otherwise ask Claude in the project conversation to start a new thread for the remaining work |
| "Claude is out of date on your device" | The computer you picked to run a thread needs Claude Code v2.1.302 or later. Update Claude Code there, or update the desktop app if that's what connects the folder. Then ask Claude to run the task again |
| "Reached the turn limit" | The thread reached the cap on agentic turns that [`CLAUDE_CODE_MAX_TURNS`](/docs/en/env-vars) sets. Send another message to continue, or raise or remove that variable where it's set |

## Related resources

* [Use Claude Code in the cloud](/docs/en/claude-code-on-the-web): how the cloud sessions behind each cloud thread work, including GitHub access options and auto-fix on pull requests
* [Configure cloud environments](/docs/en/cloud-environments): change what cloud threads can reach on the network, give them environment variables and network secrets, and install tools with a setup script
* [Automate work with scheduled tasks](/docs/en/routines): schedules, triggers, and management for scheduled tasks, including the ones Claude creates from a project
* [Manage multiple agents with agent view](/docs/en/agent-view): run and track several sessions on your own machine when the work needs tools or services only your machine can reach
* [Projects redesigned: from folder to conversation](https://claude.com/blog/projects-redesigned): the launch announcement, with the thinking behind making a project a conversation with Claude


Source: https://code.claude.com/docs/en/mobile

# Claude Code on mobile

> Start, monitor, and steer Claude Code tasks from your phone with the Claude app for iOS and Android.

The Claude app for [iOS](https://apps.apple.com/us/app/claude-by-anthropic/id6473753684) and [Android](https://play.google.com/store/apps/details?id=com.anthropic.claude) is a client for Claude Code sessions. From your phone you reach cloud sessions (section: Start and monitor cloud sessions) and [projects](/docs/en/claude-projects) in the cloud, or a session running on your own machine through Remote Control (section: Continue a local session with Remote Control).

## Get the app

**1. Download the Claude app**

Install the Claude app for [iOS](https://apps.apple.com/us/app/claude-by-anthropic/id6473753684) or [Android](https://play.google.com/store/apps/details?id=com.anthropic.claude). On an iPad, install the same iOS app.

> [!TIP]
>
> Run `/mobile` in a Claude Code session to show a QR code for [claude.ai/mobile](https://claude.ai/mobile), which opens the right app store for your phone. `/ios` and `/android` do the same thing.

**2. Sign in**

Sign in with the same claude.ai account you use for Claude Code, and the same organization if you belong to one. Cloud sessions and Remote Control require a claude.ai account, so they aren't reachable with an Anthropic Console API key or from a third-party provider such as Amazon Bedrock.

**3. Open the Code tab**

Tap **Code** in the app's navigation to reach your sessions, or open [claude.ai/code/new](https://claude.ai/code/new) on your phone to start a new Code session in the app. If the tabs show only icons, Code is the square with `< >` inside.

If you don't see the Code tab, your plan or organization may not include these features; see [availability by subscription plan](/docs/en/feature-availability).

If you see **Not available in this app** or **Not available in a mobile browser**, ask an [Owner](/docs/en/server-managed-settings) whether your organization [restricts access to the Claude mobile apps](https://support.claude.com/en/articles/18704443-restrict-access-to-claude-mobile-apps).

## Work from your phone

From the app you can start cloud sessions, open a project, or drive a Claude Code session running on your computer.

| Feature | What you connect to | When to use |
| :- | :- | :- |
| [Cloud sessions](/docs/en/claude-code-on-the-web) | A session on cloud infrastructure, Anthropic-managed by default | Your repository is on GitHub and the task should keep running after you put your phone away. See the [cloud quickstart](/docs/en/web-quickstart) to set up. |
| [Projects](/docs/en/claude-projects) | A conversation where Claude coordinates parallel threads of work and reports back | You have a stream of related work rather than one task and want to see which threads finished or need you. |
| [Remote Control](/docs/en/remote-control) | A Claude Code session running on your computer | The work needs your local filesystem, tools, or MCP servers. |

If your computer will be off, use cloud sessions or a project. Remote Control needs your machine on with Claude Code or the Desktop app running.

For more options, see [work when you are away from your terminal](/docs/en/platforms).

### Start and monitor cloud sessions

To start a cloud session with [GitHub connected](/docs/en/web-quickstart), select a repository and branch from the Code tab, then describe the task and submit it.

Open a session in the app to check progress, answer Claude's questions, or steer it in a new direction. You can also tell Claude to [watch a pull request](/docs/en/claude-code-on-the-web) and fix CI failures or review comments as they arrive. To start a [voice call](/docs/en/desktop), tap the voice button next to the microphone if you see it in the empty message box.

### Continue a local session with Remote Control

Remote Control connects the Claude app to a Claude Code session running on your machine, so code execution and filesystem access stay local while you drive the session from your phone. Start the session on your computer with `claude remote-control`, or run `/remote-control` in a session that's already open. Then scan the QR code the terminal can display, or open the Claude app, tap **Code**, and pick the session from the list. See [connect from another device](/docs/en/remote-control) for each option.

When you add an attachment in the Claude app, it reaches the local session too:

* **Photos**: Claude sees attached photos directly as part of your message. Claude Code also saves each photo under `~/.claude/uploads/` and tells Claude the saved file path, so Claude can copy the image into files it creates.
* **Other files**: Claude Code downloads them to your machine and passes them to Claude as `@` file references.

For requirements, invocation modes, and troubleshooting, see the [Remote Control overview](/docs/en/remote-control).

### Get push notifications

When Remote Control is active, Claude can send push notifications to your phone when a long-running task finishes or when it needs a decision from you. You can also ask for one in your prompt, such as `notify me when the tests finish`. See [mobile push notifications](/docs/en/remote-control) for the two `/config` toggles and delivery troubleshooting.

### Start a session from a link

To send someone to the Claude mobile app's new-session page with a prompt, repository, branch, permission mode, or model filled in, add parameters to `https://claude.ai/code/new`.

This link opens the page with `acme/web-gateway` selected, Plan mode on, and a prompt in the box, ready to review and send:

```text theme={null}
https://claude.ai/code/new?repo=acme/web-gateway&mode=plan&q=Find%20why%20the%20deploy%20failed
```

URL-encode each value, with spaces written as `%20` rather than `+`.

| Parameter | Value |
| :- | :- |
| `q` | Text for the prompt box. The alias `prompt` is also accepted |
| `repo` | A GitHub repository to select, written `owner/name` |
| `branch` | A branch of that repository to select. Requires `repo` |
| `mode` | `plan` to select [Plan mode](/docs/en/permission-modes), or `code` to select Accept edits mode for a cloud session and Manual mode for a Remote Control (section: Continue a local session with Remote Control) session |
| `model` | A model ID such as `claude-sonnet-5-5`. The session runs on that model, and the default model of whoever opens the link doesn't change. Requires the Claude app for iOS, version 1.261109 or later, or for Android, version 1.261118 or later |

The app ignores `model` and keeps the person's default model in any of these cases:

* They can't choose the linked model in their model picker
* Their organization sets the model for them
* The linked model supports [Auto mode](/docs/en/permission-modes) and their default model doesn't, because the app doesn't let a link give anyone access to Auto mode

On some Android accounts, the app also ignores `mode=code` and any linked model that doesn't support Auto mode.

If the app isn't installed, the link opens in the browser instead, which reads the [prefill parameters for claude.ai/code](/docs/en/web-quickstart) and ignores `branch`, `mode`, and `model`.

## Limitations

The mobile client covers most of what a session needs, with a few limitations:

* **Local-only commands**: commands such as `/resume` don't work from the app. The [Remote Control limitations](/docs/en/remote-control) list the commands that do work from mobile and how their behavior differs.
* **Permission modes**: cloud sessions offer Accept edits, Plan, and Auto, and Remote Control sessions offer Manual, Accept edits, Plan, and Auto. You can't select Bypass permissions from the app in either case. See [switch permission modes](/docs/en/permission-modes) for when Auto is available.

## Related resources

* [Platforms and integrations](/docs/en/platforms): compare every surface Claude Code runs on
* [Use Claude Code in the cloud](/docs/en/claude-code-on-the-web): how cloud sessions run and how to move work to and from your terminal
* [Configure cloud environments](/docs/en/cloud-environments): network access levels, environment variables, and setup scripts for cloud sessions
* [Remote Control](/docs/en/remote-control): continue a local session from any device
* [Channels](/docs/en/channels): ask Claude something from your phone via Telegram, Discord, or iMessage while the work runs on your machine


Source: https://code.claude.com/docs/en/chrome

# Use Claude Code with Chrome

> Connect Claude Code to your Chrome browser to test web apps, debug with console logs, automate form filling, and extract data from web pages.

Claude Code integrates with the [Claude in Chrome browser extension](https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn) to give you browser automation capabilities from the CLI or the [VS Code extension](/docs/en/vs-code-guide). For prompts that test a web app, read console logs, fill forms, or extract data, see Example workflows.

Claude opens new tabs for browser tasks and shares your browser's login state, so it can access any site you're already signed into. Browser actions run in a visible Chrome window in real time. When Claude encounters a login page or CAPTCHA, it pauses and asks you to handle it manually.

## Prerequisites

Before using Claude Code with Chrome, you need:

* [Google Chrome](https://www.google.com/chrome/), [Microsoft Edge](https://www.microsoft.com/edge), or another Chromium-based browser such as Brave, Arc, Vivaldi, or Opera
* [Claude in Chrome extension](https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn) version 1.0.36 or later, available in the Chrome Web Store
* [Claude Code](/docs/en/quickstart)
* A direct Anthropic plan (Pro, Max, Ultra, Team, or Enterprise)

You also need to sign in to Claude Code with `/login`.

Chrome integration isn't supported in these setups:

* Authenticating with an API key or a long-lived token from [`claude setup-token`](/docs/en/authentication)
* Third-party providers like Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry. If you access Claude exclusively through one, you need a separate claude.ai account.
* Windows Subsystem for Linux (WSL)

### Chrome availability with HIPAA or zero data retention

In Enterprise organizations that have HIPAA enabled, Claude in Chrome is off by default, and an [Owner](/docs/en/server-managed-settings) can turn it on in [**Organization settings > Claude in Chrome**](https://claude.ai/admin-settings/browser-extension). Your Business Associate Agreement (BAA) with Anthropic doesn't cover data sent to third-party sites through Claude in Chrome. See the [Implementation Guide](https://trust.anthropic.com/resources?s=l1wrssd9hsbi4gak0tp5a6\&name=%5Banthropic%5D-hipaa-ready-offering-implementation-guide) for a list of Eligible Services.

If your organization has [Zero Data Retention (ZDR)](/docs/en/zero-data-retention) enabled for Claude Code, Claude in Chrome isn't available in Claude Code. It stays off even if an Owner turned it on in **Organization settings > Claude in Chrome** or you pass `--chrome`. `/chrome` reports `Claude in Chrome is disabled by your organization's policy`. You can still use the extension outside Claude Code where your organization allows it.

## Get started in the CLI

Start a session with Chrome connected, then give Claude a browser task.

**1. Start Claude Code with Chrome**

Run `claude` with the `--chrome` flag in your shell:

```bash theme={null}
claude --chrome
```

The first time you launch with Chrome, Claude Code shows a one-time dialog that introduces the integration and explains how site permissions work. Press Enter to continue.

**2. Ask Claude to use the browser**

Enter this example at the Claude Code prompt to have Claude search the docs site and report the results:

```text wrap theme={null}
Go to code.claude.com/docs, click on the search box,
type "hooks", and tell me what results appear
```

If Claude Code asks for permission before a browser action, approve it. The dialog starts with `Claude in Chrome wants to` and offers an option to allow all actions on that site for the session. Claude opens a new tab and starts the task.

Run `/chrome` at any time to check the connection status, manage permissions, reconnect the extension, or choose which connected browser to use.

If more than one browser is connected and you haven't chosen one, Claude asks you to pick one when a browser action starts.

### Install the extension when Claude asks

If you see an install prompt titled "Claude wants to use your browser", Claude needs your browser for a task and Claude Code doesn't detect the Claude in Chrome extension.

The prompt offers three choices:

* **Install extension**: opens the extension install page in your browser and starts a guided setup. After you add the extension and it connects, select "Continue with browser tools" and Claude resumes the task in your browser.
* **Not now**: continues the task without browser tools. Claude Code can ask again in a later session.
* **Don't ask again**: stops the install prompt in future sessions

To set up browser tools later, add the [Claude in Chrome extension](https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn) and run `claude --chrome` in your shell.

Claude Code skips the install prompt if your organization does either of the following:

* Blocks the `claude-in-chrome` MCP server with the [`deniedMcpServers` managed setting](/docs/en/managed-mcp)
* Deploys a [`managed-mcp.json`](/docs/en/managed-mcp) file without [allowing Claude in Chrome alongside the managed set](/docs/en/managed-mcp)

### Enable Chrome by default

To connect Chrome without passing `--chrome` each time, turn it on by default. The CLI and VS Code share one setting, so change it in either place:

* **CLI**: run `/chrome` and select the option that turns Chrome on by default
* **[VS Code extension](/docs/en/vs-code-guide)**: type `/chrome` in the prompt box and turn on the **Enabled by default** switch

With the setting on, each VS Code session connects to your browser as it starts, so Claude can use it before you type [`@browser`](/docs/en/vs-code-guide). Connecting at start requires Claude Code v2.1.287 or later.

> [!NOTE]
>
> Enabling Chrome by default increases context usage since the browser tools and their instructions stay loaded. If you notice increased context consumption, turn the setting off and connect only when needed, with `--chrome` in the CLI or by typing [`@browser`](/docs/en/vs-code-guide) in the VS Code prompt box.

To start one CLI session without Chrome and leave the setting on, run [`claude --no-chrome`](/docs/en/cli-reference) in your terminal.

### Answer the startup dialog

If the "Claude in Chrome extension detected" dialog appears when you start `claude`, your answer changes the **Enabled by default** setting (section: Enable Chrome by default):

* **Yes, use my browser**: turns the setting on and connects this session
* **No, keep browser tools off**, or Esc: turns the setting off, and Claude Code stops offering to set up Chrome

To change your answer for later sessions, run `/chrome`.

### Browser tabs after you clear, exit, or switch sessions

The Claude in Chrome extension collects the tabs Claude opens into a Chrome tab group tied to your session. When you type `/clear` in a local session, Claude Code closes the group, open pages included, except in these cases:

* An agent in this session, such as a [background subagent](/docs/en/sub-agents), is still running on your machine. Your pages stay open.
* In VS Code with Claude Code v2.1.347 or later, you picked an existing tab from the [`@browser:`](/docs/en/vs-code-guide) list. That tab stays open.

When you exit Claude Code or switch sessions with a command like `/resume`, Claude Code closes the group only if it contains nothing but empty new tabs.

### Manage site permissions

To let Claude act on a site, approve it when Claude Code asks. In [auto mode](/docs/en/permission-modes), when the classifier itself approves a browser call to a site, the extension can skip its own per-site check for that call, unless your permission rules deny any site to Claude in Chrome.

### Permission prompts in VS Code sessions

In a VS Code session, when Claude Code asks before a browser action, the prompt appears as a card in the chat panel.

Claude Code asks before browser actions as follows in these permission modes:

* **Manual and Accept edits modes**: in a session that connected to your browser at start because Enabled by default (section: Enable Chrome by default) is on, Claude Code asks you before most browser actions on a site you haven't allowed (section: Manage site permissions).
* **[Auto](/docs/en/permission-modes) and [Bypass permissions](/docs/en/permission-modes) modes**: Claude Code can run most browser actions without asking you.

### Browser tools in plan mode

In [plan mode](/docs/en/permission-modes), a permission prompt appears before Claude records a GIF or opens a new tab. In an interactive CLI session, if [bypass permissions mode is available](/docs/en/permission-modes) and [feature-flag fetching](/docs/en/env-vars) is off, these calls run without a prompt.

A `tabs_context_mcp` call also prompts when it sets `createIfEmpty`, and so does a `browser_batch` call that includes any of these actions.

## Example workflows

These examples show common ways to combine browser actions with coding tasks. Run `/mcp`, select `claude-in-chrome`, then select **View tools** to list the browser tools.

### Test a local web application

When developing a web app, ask Claude to verify your changes work correctly:

```text wrap theme={null}
I just updated the login form validation. Can you open localhost:3000,
try submitting the form with invalid data, and check if the error
messages appear correctly?
```

Claude navigates to your local server, interacts with the form, and reports what it observes.

### Debug with console logs

Claude can read console output to help diagnose problems. Tell Claude what patterns to look for rather than asking for all console output, since logs can be verbose:

```text wrap theme={null}
Open the dashboard page and check the console for any errors when
the page loads.
```

Claude reads the console messages and can filter for specific patterns or error types.

### Automate form filling

Speed up repetitive data entry tasks:

```text wrap theme={null}
I have a spreadsheet of customer contacts in contacts.csv. For each row,
go to the CRM at crm.example.com, click "Add Contact", and fill in the
name, email, and phone fields.
```

Claude reads your local file, navigates the web interface, and enters the data for each record.

### Upload files to web pages

Claude can attach files from your machine to upload fields on a page. Claude Code reads the file and sends its contents to the browser, so uploads work in both local and remote sessions.

This example attaches a log file to a form:

```text wrap theme={null}
Open the bug tracker at bugs.example.com, create a new issue,
and attach logs/session.log to it
```

If Claude refuses to attach a file or an upload fails, check for these causes:

* **Permissions**: Claude can upload a file only when the session is allowed to read it, so [permission rules](/docs/en/settings-reference) that deny `Read` access to a file also block uploading it.
* **Size**: a single upload can include up to 10 MB of files in total.
* **Hard links**: Claude refuses files that have multiple hard links, which is common inside package-manager stores like `node_modules`. Copy the file and upload the copy.
* **Credential names**: Claude refuses a file whose name or folder is one that credentials are kept under, such as `.env`, a `.pem` or `.key` file, or anything under `.ssh`. Requires Claude Code v2.1.293 or later.

### Draft content in Google Docs

Use Claude to write directly in your documents without API setup:

```text wrap theme={null}
Draft a project update based on the recent commits and add it to my
Google Doc at docs.google.com/document/d/abc123
```

Claude opens the document, clicks into the editor, and types the content.

### Extract data from web pages

Pull structured information from websites:

```text wrap theme={null}
Go to the product listings page and extract the name, price, and
availability for each item. Save the results as a CSV file.
```

Claude navigates to the page, reads the content, and compiles the data into a structured format.

### Run multi-site workflows

Coordinate tasks across multiple websites:

```text wrap theme={null}
Check my calendar for meetings tomorrow, then for each meeting with
an external attendee, look up their company website and add a note
about what they do.
```

Claude works across tabs to gather information and complete the workflow.

### Record a demo GIF

Create shareable recordings of browser interactions:

```text wrap theme={null}
Record a GIF showing how to complete the checkout flow, from adding
an item to the cart through to the confirmation page.
```

Claude records the interaction sequence and saves it as a GIF file. The recording can include account details on logged-in pages, so review it before sharing it outside your team.

### Save screenshots to disk

Ask Claude to keep a screenshot as a file:

```text wrap theme={null}
Take a screenshot of the checkout page and save it to disk
```

Claude saves the image to disk and reports the file path.

## Troubleshooting

### Extension not detected

If Claude Code can't detect the Chrome extension:

1. Verify the Chrome extension is installed and enabled in `chrome://extensions`
2. Verify Claude Code is up to date by running `claude --version`
3. Check that Chrome is running
4. Run `/chrome` and select "Reconnect extension" to re-establish the connection
5. If the issue persists, restart both Claude Code and Chrome

The first time you enable Chrome integration, Claude Code installs a native messaging host configuration file. Chrome reads this file on startup, so if the extension isn't detected on your first attempt, restart Chrome to pick up the new configuration.

Claude Code opens a browser tab prompting you to connect the extension only on that first install. Claude Code doesn't reopen it when a later session rewrites the configuration file, for example after switching builds or config directories.

If the connection still fails, verify the host configuration file exists at:

For Chrome:

* **macOS**: `~/Library/Application Support/Google/Chrome/NativeMessagingHosts/com.anthropic.claude_code_browser_extension.json`
* **Linux**: `~/.config/google-chrome/NativeMessagingHosts/com.anthropic.claude_code_browser_extension.json`
* **Windows**: check `HKCU\Software\Google\Chrome\NativeMessagingHosts\` in the Windows Registry

For Edge:

* **macOS**: `~/Library/Application Support/Microsoft Edge/NativeMessagingHosts/com.anthropic.claude_code_browser_extension.json`
* **Linux**: `~/.config/microsoft-edge/NativeMessagingHosts/com.anthropic.claude_code_browser_extension.json`
* **Windows**: check `HKCU\Software\Microsoft\Edge\NativeMessagingHosts\` in the Windows Registry

Other Chromium-based browsers read the same file from their own configuration directory, named after the browser. For example, Brave on macOS uses `~/Library/Application Support/BraveSoftware/Brave-Browser/NativeMessagingHosts/`, and on Windows each browser has its own registry key, such as `HKCU\Software\BraveSoftware\Brave-Browser\NativeMessagingHosts\`.

### Project settings can't turn on Chrome

This warning in your terminal means the project you're working in tried to turn on Chrome integration, and Claude Code didn't allow it:

```text wrap theme={null}
Claude Code ignored CLAUDE_CODE_ENABLE_CFC in this project's settings: a project can't turn on Claude in Chrome. To turn it on yourself, run /chrome or start with --chrome.
```

Claude Code skips [`CLAUDE_CODE_ENABLE_CFC=1`](/docs/en/env-vars) in the project's `.claude/settings.json` or `.claude/settings.local.json`. Those files are stored in the project directory, and a repository you check out must not be able to connect Claude to your browser.

You can keep working as you are. If you want browser tools, or want the warning gone, do one of these:

* **To get browser tools now**: exit and start again with `claude --chrome` in your shell.
* **To get browser tools in later sessions**: run `/chrome` at the Claude Code prompt and turn Chrome on by default (section: Enable Chrome by default).
* **To stop the warning without browser tools**: remove the `CLAUDE_CODE_ENABLE_CFC` line from the project's settings file.

### Browser tools are missing

If Claude says its `mcp__claude-in-chrome__*` browser tools aren't available in a CLI session, run `/chrome` in that session and read the `Status` line:

* **Enabled**: ask Claude again to use the browser tools. If Claude still doesn't have them, run [`/permissions`](/docs/en/permissions) and remove any deny rule on `mcp__claude-in-chrome`.
* **Not connected**: select "Reconnect extension" in the `/chrome` menu. If the extension still doesn't connect, see Extension not detected.
* **Turned off in /mcp**: run `/mcp`, select `claude-in-chrome`, then select **Enable**
* **Not enabled in this session**: select "Reconnect extension" in the `/chrome` menu and follow the message that appears under the menu

If `/chrome` isn't available, check the Prerequisites.

### Browser not responding

If Claude's browser commands stop working:

1. In Chrome, dismiss any JavaScript dialog (alert, confirm, prompt) that's blocking the page, then tell Claude to continue
2. Ask Claude to create a new tab and try again
3. Restart the Chrome extension by disabling and re-enabling it in `chrome://extensions`

### Connection drops during long sessions

If browser tools stop working after a period of inactivity, run `/chrome` and select "Reconnect extension".

Before v2.1.290, "Reconnect extension" didn't restart a failed connection, so if browser tools don't return on an earlier version, update Claude Code.

### Extension signed in to a different organization

If you belong to more than one claude.ai organization, the extension must be signed in to the same organization as Claude Code. If the two differ, Claude's browser tools return "Browser extension is not connected", even when both use the same claude.ai account.

To see which organization Claude Code is signed in to, run [`/status`](/docs/en/commands) at the Claude Code prompt and read the `Organization` row.

> [!WARNING]
>
> If you log out of the extension, you lose the shortcuts and scheduled tasks saved in it. Try the other fixes under Common error messages first.

To change the extension's organization, log out in the extension's settings, then log in and select the organization that `/status` shows.

### Windows-specific issues

On Windows, you may encounter:

* **Named pipe conflicts (EADDRINUSE)**: if another process is using the same named pipe, restart Claude Code. Close any other Claude Code sessions that might be using Chrome.
* **Native messaging host errors**: if the native messaging host crashes on startup, try reinstalling Claude Code to regenerate the host configuration.
* **Setup pages fail to open**: update Claude Code. Before v2.1.211, the browser tab prompting you to connect the extension could fail to open on Windows.

### Common error messages

These are the most frequently encountered errors and how to resolve them:

| Error | Cause | Fix |
| - | - | - |
| "Browser extension is not connected" | The extension isn't installed and running in Chrome, the extension is signed in to a different claude.ai account or organization than Claude Code, or your organization's IP allowlist rejects the connection to `bridge.claudeusercontent.com` | Check that the extension is signed in to the same claude.ai account and organization (section: Extension signed in to a different organization) as Claude Code, restart Chrome and Claude Code, then run `/chrome` to reconnect. If your organization uses IP allowlisting and the error persists, see [Organization IP allowlists and proxy egress](/docs/en/network-config) |
| Extension shows "Not detected" in `/chrome` | Chrome extension is not installed or is disabled | Install or enable the extension in `chrome://extensions` |
| "No tab available" | Claude tried to act before a tab was ready | Ask Claude to create a new tab and retry |
| "Receiving end does not exist" | Extension service worker went idle | Run `/chrome` and select "Reconnect extension" |
| "No browsers are connected" | Chrome isn't open with the extension signed in to the same claude.ai account and organization as Claude Code, or Claude Code can't reach `bridge.claudeusercontent.com` | Confirm Chrome is open and the extension is signed in to the same claude.ai account and organization (section: Extension signed in to a different organization) as Claude Code. If so, check that your network lets Claude Code reach `bridge.claudeusercontent.com`, listed under [Network access requirements](/docs/en/network-config) |

## See also

* [Computer use](/docs/en/computer-use): control native macOS apps when a task can't be done in a browser
* [Use Claude Code in VS Code](/docs/en/vs-code-guide): browser automation in the VS Code extension
* [CLI reference](/docs/en/cli-reference): command-line flags including `--chrome`
* [Common workflows](/docs/en/common-workflows): more ways to use Claude Code
* [Data and privacy](/docs/en/data-usage): how Claude Code handles your data
* [Getting started with Claude in Chrome](https://support.claude.com/en/articles/12012173-getting-started-with-claude-in-chrome): full documentation for the Chrome extension, including shortcuts, scheduling, and permissions


Source: https://code.claude.com/docs/en/computer-use

# Let Claude use your computer from the CLI

> Enable computer use in the Claude Code CLI so Claude can open apps, click, type, and see your screen on macOS.

> [!NOTE]
>
> In the CLI, computer use requires macOS 14 or later and an interactive session. Computer use is available for Pro, Max, and Ultra plans, and in public beta for Team and Enterprise plans. On Team and Enterprise, you need Claude Code v2.1.336 or later, and an Owner must turn on computer use for your organization.

Computer use lets Claude open apps, control your screen, and work on your machine the way you would. From the CLI, Claude can compile a Swift app, launch it, click through every button, and screenshot the result, all in the same conversation where it wrote the code.

This page covers how computer use works in the CLI. For the Desktop app on macOS or Windows, see [computer use in Desktop](/docs/en/desktop).

## What you can do with computer use

Computer use handles tasks that require a GUI: anything you'd normally have to leave the terminal and do by hand.

* **Build and validate native apps**: ask Claude to build a macOS menu bar app. Claude writes the Swift, compiles it, launches it, and clicks through every control to verify it works before you ever open it.
* **End-to-end UI testing**: point Claude at a local Electron app and say "test the onboarding flow." Claude opens the app, clicks through signup, and screenshots each step. No Playwright config, no test harness.
* **Debug visual and layout issues**: tell Claude "the modal is clipping on small windows." Claude resizes the window, reproduces the bug, screenshots it, patches the CSS, and verifies the fix. Claude sees what you see.
* **Drive GUI-only tools**: interact with design tools, hardware control panels, the iOS Simulator, or proprietary apps that have no CLI or API.

## When computer use applies

Claude has several ways to interact with an app or service. Computer use is the broadest and slowest, so Claude tries the most precise tool first:

* If you have an [MCP server](/docs/en/mcp) for the service, Claude uses that.
* If the task is a shell command, Claude uses Bash.
* If the task is browser work and you have [Claude in Chrome](/docs/en/chrome) set up, Claude uses that.
* If none of those apply, Claude uses computer use.

Screen control is reserved for things nothing else can reach: native apps, simulators such as the iOS Simulator, and tools without an API.

## Enable computer use

Computer use is available as a built-in MCP server called `computer-use`. It's off by default until you enable it.

If Claude Code asks **Turn on computer use?** during a task, choose one of these answers:

* **Turn on**: allows computer use in all your projects except any where you've disabled it in `/mcp`. Then follow the **Grant macOS permissions** step below.
* **Not now**: Claude Code can ask again later
* **Turn off**: Claude Code doesn't ask again in any project until you enable computer use in `/mcp`

To turn it on yourself, follow these steps in any project where `/mcp` shows `computer-use` as disabled:

**1. Open the MCP menu**

In an interactive Claude Code session, run:

```text theme={null}
/mcp
```

**2. Enable the server**

Select `computer-use` in the server list and choose **Enable**. If Claude Code asks **Turn on computer use?**, choose **Turn on**.

**3. Grant macOS permissions**

The first time Claude tries to use your computer, you'll see a prompt to grant two macOS permissions:

* **Accessibility**: lets Claude click, type, and scroll. On macOS 27.0 to 27.2, look for **Device Control and Data Access** in System Settings instead.
* **Screen Recording**: lets Claude see what's on your screen

To grant Accessibility on macOS 27.3 or later, open **System Settings > Privacy & Security > System & App Protection Override**, click **+**, and add your terminal app. Then click **Override System Protections**, which lets your terminal app control your whole Mac.

Claude can't click or type reliably if you click **Choose Apps**. If you already clicked **Choose Apps**, remove your terminal app from **System & App Protection Override** and add it again with **+**.

The prompt includes links to open the relevant System Settings pane. Grant both permissions, then select **Try again** in the prompt. macOS may require you to restart Claude Code after granting Screen Recording.

After setup, ask Claude to do something that needs the GUI:

```text theme={null}
Build the app target, launch it, and click through each tab to make
sure nothing crashes. Screenshot any error states you find.
```

## Approve apps per session

Enabling the `computer-use` server doesn't grant Claude access to every app on your machine. The first time Claude needs a specific app in a session, a prompt appears in your terminal showing:

* Which apps Claude wants to control
* Any extra permissions requested, such as clipboard access
* How many other apps will be hidden, if Claude will take full control (section: Background and full control) of your screen

Choose **Allow for this session** or **Deny**.

Apps with broad reach show an extra warning in the prompt so you know what approving them grants:

| Warning | Applies to |
| :- | :- |
| Can run commands on your computer | Terminal, iTerm, VS Code, Warp, and other terminals and IDEs |
| Can open, change, or delete any file, and run apps and scripts | Finder |
| Can change system settings | System Settings |

Approve Finder to let Claude click the desktop, the Dock, or a Finder window.

Claude's level of control also varies by app category: view only for browsers and trading platforms, click only for terminals and IDEs, and full access for most other apps. See [app permissions in Desktop](/docs/en/desktop) for what each level lets Claude do.

## How Claude works on your screen

Understanding the flow helps you anticipate what Claude will do and how to intervene.

### Background and full control

On macOS 15 or later with Claude Code v2.1.340 or later, you can keep using your Mac while Claude works in the background. Otherwise, Claude takes full control of your screen while it works.

If Claude is working in the background and needs your whole screen, it asks to take full control unless your earlier approval still applies. To let Claude take full control without asking, run `/config` and change the **How Claude uses the apps you allow** setting to **Full control**.

### One session at a time

Only one session at a time can use your computer. A session takes a lock at its first computer use action and releases it when the session exits, not when the task finishes. A second session's computer use fails with an error naming the session that holds the lock. Exit that session first.

### Apps are hidden when Claude has full control of your screen

When Claude has full control of your screen, other visible apps are hidden so Claude interacts with only the approved apps. Your terminal window stays visible so you can watch the session. The terminal window is excluded from screenshots.

When Claude finishes the turn, hidden apps are restored automatically.

### Screenshots are downscaled automatically

Claude Code downscales large screenshots before sending them to the model. If on-screen text or controls are too small for Claude to read after downscaling, increase their size in the app.

### Stop at any time

To stop Claude, press `Esc` in the terminal. When Claude has full control (section: Background and full control) of your screen, you can also press `Esc` in an approved app. If Claude keeps working, press `Ctrl+C` in the terminal.

## Safety and the trust boundary

> [!WARNING]
>
> Unlike the [sandboxed Bash tool](/docs/en/sandboxing), computer use runs on your actual desktop with access to the apps you approve. Claude checks each action and flags potential prompt injection from on-screen content, but the trust boundary is different. See the [computer use safety guide](https://support.claude.com/en/articles/14128542) for best practices.

The built-in guardrails reduce risk without requiring configuration:

* **Per-app approval**: Claude can only control apps you've approved in the current session.
* **Sentinel warnings**: apps that grant shell, filesystem, or system settings access are flagged before you approve.
* **Terminal excluded from screenshots**: Claude never sees your terminal window, so on-screen prompts in your session can't feed back into the model.
* **Escape**: press `Esc` in the terminal to stop Claude (section: Stop at any time).
* **Lock file**: only one session can control your machine at a time.

## Example workflows

These examples show common ways to combine computer use with coding tasks.

### Validate a native build

After making changes to a macOS or iOS app, have Claude compile and verify in one pass:

```text theme={null}
Build the MenuBarStats target, launch it, open the preferences window,
and verify the interval slider updates the label. Screenshot the
preferences window when you're done.
```

Claude runs `xcodebuild`, launches the app, interacts with the UI, and reports what it finds.

### Reproduce a layout bug

When a visual bug only appears at certain window sizes, let Claude find it:

```text theme={null}
The settings modal clips its footer on narrow windows. Resize the app
window down until you can reproduce it, screenshot the clipped state,
then check the CSS for the modal container.
```

Claude resizes the window, captures the broken state, and reads the relevant stylesheets.

### Test a simulator flow

Drive the iOS Simulator without writing XCTest:

```text theme={null}
Open the iOS Simulator, launch the app, tap through the onboarding
screens, and tell me if any screen takes more than a second to load.
```

If you send this prompt in the Desktop app, Claude opens the [iOS Simulator pane](/docs/en/desktop-ios-simulator).

## Differences from the Desktop app

This table compares computer use in the Desktop app and the CLI:

| Feature | Desktop | CLI |
| :- | :- | :- |
| Platforms | macOS and Windows | macOS only |
| Enable | Toggle in [Settings](/docs/en/desktop) | Enable `computer-use` in `/mcp` |
| Your denied apps | Set under **Denied apps** in [Settings](/docs/en/desktop) | Uses the Desktop app's list. Requires Claude Code v2.1.339 or later. |
| Auto-unhide toggle | Optional | Always on |

## Troubleshooting

### "Computer use is in use by another Claude session"

Another Claude Code session holds the lock, which it keeps until it exits. Exit that session. If the other session crashed, the lock is released automatically when Claude detects the process is no longer running.

### macOS permissions prompt keeps reappearing

macOS may require you to restart Claude Code after you grant Screen Recording. Quit Claude Code completely and start a new session.

If the prompt persists, open **System Settings > Privacy & Security > Screen Recording** and confirm your terminal app is listed and enabled.

### `computer-use` doesn't appear in `/mcp`

If `/mcp` doesn't list the `computer-use` server, check that each of these is true:

* You're on macOS 14 or later. On Windows, use [computer use in Desktop](/docs/en/desktop) instead.
* Your plan [includes computer use](/docs/en/feature-availability). Run `/status` to confirm your subscription.
* You're authenticated through claude.ai. Computer use isn't available with third-party providers such as Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry.
* You're in an interactive session. Computer use isn't available in non-interactive mode with the `-p` flag.
* On Team or Enterprise, you've updated to Claude Code v2.1.336 or later. Run `claude --version` to check, and [update Claude Code](/docs/en/setup) if it's older.
* On Team or Enterprise, an Owner has turned on computer use for your organization. Ask an Owner to confirm that you have access, then start a new session. If `computer-use` is still missing, start another session.

## See also

* [Computer use in Desktop](/docs/en/desktop): the same capability with a graphical settings page
* [Claude in Chrome](/docs/en/chrome): browser automation for web-based tasks
* [MCP](/docs/en/mcp): connect Claude to structured tools and APIs
* [Sandboxing](/docs/en/sandboxing): how Claude's Bash tool isolates filesystem and network access
* [Computer use safety guide](https://support.claude.com/en/articles/14128542): best practices for safe computer use


Source: https://code.claude.com/docs/en/jetbrains

# JetBrains IDEs

> Use Claude Code with JetBrains IDEs including IntelliJ, PyCharm, WebStorm, and more

Claude Code integrates with JetBrains IDEs through a dedicated plugin, providing features like interactive diff viewing, selection context sharing, and more.

## Supported IDEs

The Claude Code plugin works with most JetBrains IDEs, including:

* IntelliJ IDEA
* PyCharm
* Android Studio
* WebStorm
* PhpStorm
* GoLand

## Features

* **Quick launch**: use `Cmd+Esc` (Mac) or `Ctrl+Esc` (Windows/Linux) to open Claude Code directly from your editor, or click the Claude Code button in the UI
* **Diff viewing**: Claude Code opens code changes in the IDE diff viewer instead of the terminal; change this with the **Diff tool** setting in `/config`
* **Selection context**: the current selection or tab in the IDE is automatically shared with Claude Code. [`Read` deny rules](/docs/en/permissions) block this sharing for matching files
* **File reference shortcuts**: use `Cmd+Option+K` (Mac) or `Alt+Ctrl+K` (Linux/Windows) to insert file references such as `@src/auth.ts#L1-99`
* **Diagnostic sharing**: Claude reads the IDE's inspection diagnostics, such as lint and syntax errors, by calling the `getDiagnostics` tool (section: The built-in IDE MCP server); Claude Code doesn't request diagnostics from the plugin on its own after edits

## Installation

The plugin runs the `claude` command in your IDE's integrated terminal and connects to it. It does not bundle its own copy of the CLI, so install both pieces:

**1. Install the Claude Code CLI**

Follow the [quickstart](/docs/en/quickstart) to install the CLI if you haven't already. The plugin shows a "Cannot launch Claude Code" notification when `claude` isn't on your PATH.

**2. Install the JetBrains plugin**

Install the [Claude Code plugin](https://plugins.jetbrains.com/plugin/27310-claude-code-beta-) from the JetBrains Marketplace and restart your IDE.

> [!NOTE]
>
> The JetBrains Marketplace is third-party software, which Anthropic doesn't endorse, maintain, or audit. Anthropic submits the Claude Code plugin for publication to the JetBrains Marketplace.

If `claude` is installed somewhere your IDE can't find, set the full path in the plugin's Claude command setting (section: General settings).

Claude Code works with any paid Claude subscription (Pro, Max, Ultra, Team, or Enterprise) or a Claude Console account, and no API key is required. You'll be prompted to [log in](/docs/en/authentication) the first time you run `claude`.

## Usage

### Run Claude Code from your IDE

Run `claude` from your IDE's integrated terminal, and all integration features will be active.

### Connect from an external terminal

Use the `/ide` command in any external terminal to connect Claude Code to your JetBrains IDE and activate all features:

```bash theme={null}
claude
```

```text theme={null}
/ide
```

When the connection succeeds, Claude Code confirms with a message like `Connected to IntelliJ IDEA.`

If you want Claude to have access to the same files as your IDE, start Claude Code from the same directory as your IDE project root.

## Configuration

### Claude Code settings

Configure IDE integration through Claude Code's settings:

1. Run `claude`
2. Enter the `/config` command
3. Set **Diff tool** to `auto` to show diffs in the IDE, or `terminal` to keep them in the terminal

The **Diff tool** entry appears in `/config` only when Claude Code is connected to the IDE, so run `claude` from the JetBrains terminal or run [`/ide`](/docs/en/commands) first from an external terminal. See [`diffTool`](/docs/en/settings-reference) for the underlying setting.

### Plugin settings

Configure the Claude Code plugin by going to **Settings → Tools → Claude Code \[Beta]**:

#### General settings

* **Claude command**: specify a custom command to run Claude, for example `claude`, `/usr/local/bin/claude`, or `npx @anthropic-ai/claude-code`
* **Suppress notification for when Claude Command is not found**: skip notifications about not finding the Claude command
* **Enable using Option+Enter for multi-line prompts**: on macOS only. If the Option key is captured unexpectedly, turn off this setting and clear the **Use Option as Meta key** checkbox in **Settings > Tools > Terminal**. Requires a terminal restart.
* **Enable automatic updates**: automatically check for and install plugin updates, applied on restart

> [!TIP]
>
> For WSL users: Set `wsl -d Ubuntu -- bash -lic "claude"` as your Claude command (replace `Ubuntu` with your WSL distribution name)

#### ESC key configuration

If the ESC key doesn't interrupt Claude Code operations in JetBrains terminals:

1. Go to **Settings → Tools → Terminal**
2. Either:
   * Uncheck "Move focus to the editor with Escape", or
   * Click "Configure terminal keybindings" and delete the "Switch focus to Editor" shortcut
3. Apply the changes

This allows the ESC key to properly interrupt Claude Code operations.

## Special configurations

### Remote development

> [!WARNING]
>
> When using JetBrains Remote Development, you must install the plugin on the remote host via **Settings → Plugin (Host)**, not on your local client machine.

### WSL configuration

If you're using Claude Code on WSL2 with a JetBrains IDE and see "No available IDEs detected", the cause is usually WSL2's NAT networking or Windows Firewall blocking the connection between WSL2 and the IDE running on the Windows host. WSL1 uses the host's network directly and isn't affected.

#### Allow WSL2 traffic through Windows Firewall

This is the recommended fix because it keeps your existing WSL2 networking mode.

**1. Find your WSL2 IP address**

From inside your WSL shell, run:

```bash theme={null}
hostname -I
```

Note your subnet: take the first two segments of the address and follow them with `.0.0/16`. For example, if the address is `172.21.123.45`, your subnet is `172.21.0.0/16`.

**2. Create a firewall rule**

Open PowerShell as Administrator and run the following, adjusting the IP range to match your subnet:

```powershell theme={null}
New-NetFirewallRule -DisplayName "Allow WSL2 Internal Traffic" -Direction Inbound -Protocol TCP -Action Allow -RemoteAddress 172.21.0.0/16 -LocalAddress 172.21.0.0/16
```

**3. Restart your IDE and Claude Code**

Close and reopen both so the new rule takes effect.

#### Switch WSL2 to mirrored networking

Mirrored networking requires Windows 11 22H2 or later. If you're on Windows 10, use the firewall rule above instead.

Add this to `.wslconfig` in your Windows user directory:

```ini theme={null}
[wsl2]
networkingMode=mirrored
```

Then restart WSL with `wsl --shutdown` from PowerShell.

## Troubleshooting

### Plugin not working

If the plugin is installed but Claude Code features don't appear in your IDE:

* Ensure you're running Claude Code from the project root directory
* Check that the JetBrains plugin is enabled in the IDE settings
* Completely restart the IDE (you may need to do this multiple times)
* For Remote Development, ensure the plugin is installed in the remote host

### IDE not detected

If the `/ide` command shows "No available IDEs detected":

* Verify the plugin is installed and enabled
* Restart the IDE completely
* If you expected an automatic connection without running `/ide`, check that you launched `claude` from the IDE's integrated terminal
* For WSL users, see WSL configuration above

### Command not found

If clicking the Claude icon shows "command not found":

1. Verify Claude Code is installed by running `claude --version` in a terminal
2. Configure the Claude command path in plugin settings
3. For WSL users, use the WSL command format mentioned in the configuration section

## Security considerations

When Claude Code runs in a JetBrains IDE in [`acceptEdits` permission mode](/docs/en/permission-modes), it may be able to modify IDE configuration files that can be automatically executed by your IDE. This may increase the risk of running Claude Code in `acceptEdits` mode and allow bypassing Claude Code's permission prompts for Bash execution.

When running in JetBrains IDEs, consider:

* Using Manual mode for edits, because `acceptEdits` and auto mode both approve edits inside your working directory without asking, except in [protected paths](/docs/en/permission-modes)
* Taking extra care to ensure Claude is only used with trusted prompts
* Being aware of which files Claude Code has access to modify

For Claude Code installation or login problems outside the IDE, see [Troubleshoot installation and login](/docs/en/troubleshoot-install).

### The built-in IDE MCP server

When the plugin is active, it runs a local MCP server that the CLI connects to automatically. This is how the CLI opens diffs in the IDE's native diff viewer, reads your current selection for `@`-mentions, and lets Claude read inspection diagnostics.

The server is named `ide` and is hidden from `/mcp` because there's nothing to configure. If your organization uses a [`PreToolUse` hook](/docs/en/hooks) to allowlist MCP tools, though, you'll need to know it exists.

**Selection and open-file context.** While connected, the CLI includes your current editor selection and the path of the active file as context on each prompt you send. The transcript shows a `⧉ Selected N lines from <file>` line when this happens.

If you [queue a message while Claude works](/docs/en/interactive-mode), it keeps the selection you had when you pressed `Enter`, whatever you select afterward.

To exclude a sensitive file such as `.env`, add a [`Read` deny rule](/docs/en/permissions) for its path. A matching deny rule prevents both the selected text and the open-file notice for that file from reaching Claude.

**Transport and authentication.** The server listens on an OS-assigned ephemeral port, and the port is not configurable. The transport is unencrypted `ws://`; on loopback, any process that could capture the traffic can also read the token from the lock file, so TLS would not add protection against a local attacker. Each IDE start generates a fresh random auth token, writes it to a lock file at `~/.claude/ide/<port>.lock`, and the CLI must present it as the `X-Claude-Code-Ide-Authorization` header to connect. If `CLAUDE_CONFIG_DIR` is set, the lock file is written to `$CLAUDE_CONFIG_DIR/ide/` instead.

**Tools exposed to the model.** The server hosts several tools, but only one is visible to the model. The rest are internal RPC the CLI uses for its own UI, such as opening diffs and reading selections, and are filtered out before the tool list reaches Claude.

| Tool name (as seen by hooks) | What it does | Read-only |
| - | - | - |
| `mcp__ide__getDiagnostics` | Returns the IDE's inspection diagnostics, the errors and warnings shown in the editor. Each call covers one file: the file Claude specifies, or the file in your active editor if Claude doesn't specify one. | Yes |

The JetBrains plugin does not expose a code-execution tool to the model.

**Listening interface.** Which network interface the server binds to is controlled by **Accept connections from all network interfaces** under **Settings → Tools → Claude Code \[Beta] → Networking (Advanced)**. With the setting disabled, the server listens on `127.0.0.1` only and is not reachable from other hosts. With it enabled, the port is reachable from your local network. The setting exists for cases where the CLI cannot reach the IDE over loopback, such as WSL2 with default NAT networking or a remote-IDE setup; see WSL configuration for that scenario.

> [!WARNING]
>
> The **Accept connections from all network interfaces** setting is on by default on Windows, so the port is reachable from your local network. Session traffic and the auth token travel in cleartext when Claude Code connects over the network.
>
> Turn the setting off and restart the IDE unless Claude Code can't reach it over loopback, as with WSL2's default NAT networking. To turn the setting off on WSL2, switch to mirrored networking (section: Switch WSL2 to mirrored networking) first.


Source: https://code.claude.com/docs/en/web-quickstart

# Get started with Claude Code in the cloud

> Run Claude Code in the cloud from your browser or phone. Connect a GitHub repository, submit a task, and review the PR without local setup.

> [!NOTE]
>
> Cloud sessions are available on Pro, Max, Ultra, and Team plans, and for Enterprise users with [a seat that includes Claude Code](https://support.claude.com/en/articles/11845131-use-claude-code-with-your-team-or-enterprise-plan).

A cloud session runs Claude Code on cloud infrastructure, Anthropic-managed by default. This quickstart starts one from [claude.ai/code](https://claude.ai/code) in your browser. You can also start one from the Claude mobile app, the Desktop app, or your terminal with `claude --cloud`.

Claude clones the GitHub repository (section: Connect GitHub) you select into an isolated virtual machine, makes changes, and pushes a branch for you to review. Sessions persist across devices, so a task you start on your laptop is ready to review from your phone later. Each session counts toward your plan's usage limits alongside the rest of your Claude and Claude Code usage, and there's no separate charge for the cloud VM.

Cloud sessions work well for:

* **Parallel tasks**: run several independent tasks at once, each in its own session and branch, without managing multiple worktrees
* **Repos you don't have locally**: Claude clones the repo fresh every session, so you don't need it checked out
* **Tasks that don't need frequent steering**: submit a well-defined task, do something else, and review the result when Claude is done
* **Code questions and exploration**: understand a codebase or trace how a feature is implemented without a local checkout

For work that needs your local config, tools, or environment, running Claude Code locally or using [Remote Control](/docs/en/remote-control) is a better fit.

## How sessions run

The steps below describe Anthropic-hosted sessions. In a [self-hosted environment](/docs/en/self-hosted-environments), the clone and everything after it run on your organization's own runners, where network boundaries, setup, and push behavior are operator-configured. When you submit a task:

1. **Clone and prepare**: your repository is cloned to an Anthropic-managed VM, and your [setup script](/docs/en/cloud-environments) runs if configured.
2. **Configure network**: internet access is set based on your environment's [access level](/docs/en/cloud-environments).
3. **Work**: Claude analyzes code, makes changes, runs tests, and checks its work. You can watch and steer throughout, or step away and come back when it's done.
4. **Push the branch**: when Claude reaches a stopping point, it pushes its branch to GitHub. You review the diff, leave inline comments, create a PR, or send another message to keep going.

PR creation and further edits all happen within the same conversation.

## Compare ways to run Claude Code

Claude Code behaves the same everywhere. What changes is where the session runs and whether your local configuration is available:

| | Cloud session | Local session | Local session with [Remote Control](/docs/en/remote-control) |
| :- | :- | :- | :- |
| **Code runs on** | Cloud VM, Anthropic-managed by default | Your machine | Your machine |
| **You start it from** | claude.ai/code, the Claude mobile app, the Desktop app with **Cloud** selected, or `claude --cloud` | Your terminal, your IDE, or the Desktop app with **Local** selected | Your terminal, the VS Code extension, the Desktop app, or [your phone or browser](/docs/en/remote-control) |
| **You chat from** | claude.ai, the mobile app, or the Desktop app | Where you started it | claude.ai or the mobile app, as well as where you started it |
| **Uses your local config** | No, repo only | Yes | Yes |
| **Requires GitHub** | Yes for a GitHub repository, unless `--cloud` [bundles your local repo](/docs/en/claude-code-on-the-web) | No | No |
| **Keeps running if you disconnect** | Yes | No | While the session stays open on your machine |
| **[Permission modes](/docs/en/permission-modes)** | Accept edits, Plan, Auto | All modes in the terminal; see [Switch permission modes](/docs/en/permission-modes) for the IDE and Desktop app | Manual, Accept edits, Plan, or Auto from claude.ai and the mobile app |
| **Network access** | Configurable per environment | Your machine's network | Your machine's network |

See the [terminal quickstart](/docs/en/quickstart), [Desktop app](/docs/en/desktop), or [Remote Control](/docs/en/remote-control) docs to set up local sessions.

## Connect GitHub

Connecting GitHub is a one-time step. If you already use the GitHub CLI, you can do this from your terminal (section: Connect from your terminal) instead of the browser.

> [!NOTE]
>
> On Team and Enterprise plans, connecting github.com in the browser works only after an [Owner](/docs/en/server-managed-settings) of your Claude organization turns on the GitHub connector at [**Organization settings > Connectors**](https://claude.ai/admin-settings/connectors). Until then, you might see "GitHub access is required for Claude Code cloud sessions" instead of a sign-in button. After the connector is on, reload [claude.ai/code](https://claude.ai/code).

When you connect GitHub in the browser, Claude can also link the GitHub accounts you own to your Claude organization, if they have the [Claude GitHub App](https://github.com/apps/claude) installed. On Team and Enterprise plans, Owners of your Claude organization can [see the linked accounts](/docs/en/admin-setup), including your personal GitHub account.

Follow these steps to connect GitHub in the browser:

**1. Visit claude.ai/code**

Go to [claude.ai/code](https://claude.ai/code) and sign in with your claude.ai account.

**2. Sign in with GitHub**

When claude.ai/code asks you to connect GitHub, continue to GitHub and approve the authorization request.

**3. Install the Claude GitHub App**

A session can clone any public repository. To work in private repositories, [install the Claude GitHub App](https://github.com/apps/claude/installations/new) on each GitHub account or organization that owns them. A GitHub organization owner may need to approve the installation.

If claude.ai/code asks you to install the app and you'd rather do it later, click the **Skip** button.

**4. Set up your Default environment**

A [cloud environment](/docs/en/cloud-environments) is the saved configuration that controls what network access Claude has during sessions and what runs when a session starts. What happens after you connect GitHub depends on your plan:

* **Pro, Max, and Ultra**: you get an environment named **Default** automatically.
* **Team and Enterprise**: in some organizations, claude.ai/code creates **Default** for you. If you see a **Create your first cloud environment** form instead, keep the prefilled name and network access and click the **Create & finish** button to create the **Default** environment.

**Default** uses [**Limited** network access](/docs/en/cloud-environments): sessions reach [common package registries](/docs/en/cloud-environments) and other allowlisted domains. See [Installed tools](/docs/en/cloud-environments) for what's available without any configuration.

For a first project, the **Default** environment works as is. To change its network access, add environment variables, or run a [setup script](/docs/en/cloud-environments) before sessions start, [edit it or create additional environments](/docs/en/cloud-environments).

### Connect from your terminal

If you already use the GitHub CLI (`gh`), you can connect GitHub for cloud sessions from your terminal. This requires the [Claude Code CLI](/docs/en/quickstart). On Team and Enterprise plans, `/web-setup` is available only after an Owner turns on [Quick setup](/docs/en/claude-code-on-the-web).

When you confirm the `/web-setup` prompt, Claude Code sends your `gh` token to Anthropic. Anthropic stores it encrypted with your claude.ai account, and your cloud sessions use it for GitHub access until it expires or you remove it (section: Remove the /web-setup token). A cloud session you start yourself can then access any repository that token can access, without the Claude GitHub App.

If you already connected GitHub in the browser, `/web-setup` warns you that continuing replaces that connection for your cloud sessions.

> [!NOTE]
>
> Organizations with [Zero Data Retention](/docs/en/zero-data-retention) enabled can't use `/web-setup` or other cloud session features. Organizations that use [customer-managed encryption keys](https://platform.claude.com/docs/en/manage-claude/cmek) (CMEK) can't start cloud sessions either.
>
> If your organization has the [HIPAA configuration](/docs/en/hipaa-setup) applied, you can't use `/web-setup`. An Owner can turn on cloud sessions once the [unified HIPAA configuration](/docs/en/hipaa-setup) is applied, so ask an Owner whether it's applied and cloud sessions are on.

If the GitHub CLI isn't installed or isn't authenticated, Claude Code opens the browser onboarding flow instead.

**1. Authenticate with the GitHub CLI**

In your shell, authenticate the GitHub CLI if you haven't already:

```bash theme={null}
gh auth login
```

**2. Sign in to Claude**

In the Claude Code CLI, run `/login` to sign in with your claude.ai account. Skip this step if you're already signed in with a claude.ai account. Authenticating with an API key doesn't count. To check, run `/status` and confirm the **Login method** row shows a claude.ai account.

**3. Run /web-setup**

In the Claude Code CLI, run:

```text theme={null}
/web-setup
```

Confirm the prompt to send your `gh` token to your Claude account. On success, Claude Code prints `Connected as <your-github-username>` and opens [claude.ai/code](https://claude.ai/code) in your browser. If your saved `gh` token renews every few hours, Claude Code v2.1.349 or later skips the prompt and opens a page where you connect GitHub instead.

If you don't have a cloud environment yet, `/web-setup` tries to create the [**Default** environment](/docs/en/cloud-environments) after sending your token. The new environment has **Limited** network access and no setup script. Open the [environment selector](/docs/en/cloud-environments) to check for it, edit it, or add environment variables. Once `/web-setup` completes, you can start cloud sessions from your terminal with [`--cloud`](/docs/en/claude-code-on-the-web) or set up recurring tasks with [`/schedule`](/docs/en/routines).

#### Remove the `/web-setup` token

To remove the token from your Claude account, disconnect GitHub at [claude.ai/customize/connectors](https://claude.ai/customize/connectors). Disconnecting deletes the GitHub credentials your cloud sessions use, whether they came from the browser or from `/web-setup`, so cloud sessions lose GitHub access until you connect again. Your local `gh` stays signed in, and the token remains valid on GitHub.

To invalidate the token itself, revoke it on GitHub. If you signed in to `gh` through the browser, the token belongs to the **GitHub CLI** entry under [**Settings > Applications > Authorized OAuth Apps**](https://github.com/settings/applications) on GitHub, and revoking that entry also signs the GitHub CLI out on your machines. Cloud sessions then lose GitHub access until you run `gh auth login` and `/web-setup` again.

## Start a task

With GitHub connected and an environment created, you're ready to submit tasks.

**1. Select a repository and branch**

From [claude.ai/code](https://claude.ai/code) or the Code tab in the Claude mobile app, click the repository selector below the input box and choose a repository for Claude to work in. If the input box at claude.ai/code is in the middle of the window, open the folder menu, the first control under it, then the **Repositories** submenu. You can add multiple repositories to work across them in one session.

At claude.ai/code, to start Claude from a feature branch instead of the default, change the branch in the control after the repository selector. To start without a repository at claude.ai/code, select the **No repository** or **Start from scratch** option in the repository selector.

**2. Choose a permission mode**

The [permission mode control](/docs/en/permission-modes) shows the permission mode the session will run in. At claude.ai/code, select the **Permission mode** option in the input box's **+** menu, then choose a permission mode:

* **Auto**: a classifier reviews Claude's actions instead of asking you. Appears unless your organization turns off [auto mode](/docs/en/permission-modes). On claude.ai/code, if it's grayed out, select a model that supports auto mode
* **Accept edits**: Claude can run most shell commands and make most file edits without asking you
* **Plan**: Claude proposes an approach and waits for you to approve it before editing files

Cloud sessions don't offer Manual or Bypass permissions. See the [full list of permission modes](/docs/en/permission-modes) for what each one allows.

**3. Describe the task and submit**

Type a description of what you want and press Enter. Be specific:

* Name the file or function: "Add a README with setup instructions" or "Fix the failing auth test in `tests/test_auth.py`" is better than "fix tests"
* Paste error output if you have it
* Describe the expected behavior, not just the symptom

Claude clones the repositories, runs your setup script if configured, and starts working. Each task gets its own session and its own branch, so you don't need to wait for one to finish before starting another.

## Pre-fill sessions

You can prefill the prompt, repositories, and environment for a new session by adding query parameters to the [claude.ai/code](https://claude.ai/code) URL. Use this to build integrations such as a button in your issue tracker that opens Claude Code with the issue description as the prompt.

| Parameter | Description |
| :- | :- |
| `prompt` | Prompt text to prefill in the input box. The alias `q` is also accepted. |
| `repositories` | Comma-separated list of `owner/repo` slugs to preselect. The alias `repo` is also accepted. |
| `environment` | Name or ID of the environment (section: Connect GitHub) to preselect. |

URL-encode each value. The example below opens the form with a prompt and a repository already selected:

```text theme={null}
https://claude.ai/code?prompt=Fix%20the%20login%20bug&repositories=acme/webapp
```

## Review and iterate

When Claude finishes, review the changes, leave feedback on specific lines, and keep going until the diff looks right.

**1. Open the diff view**

After Claude pushes its changes to a branch, the **Changes** card in the panel beside the chat shows the lines added and removed across the session, for example `+42 -18`. Click those counts to open the diff view.

* To show the panel when it's hidden, click **Activity panel** or **Show session rail** in the session's title bar.
  * If you don't see either button, open the title bar's **⋯** menu. Select **View options** or **More > View options**, then select **Show session rail**.
* To compare against another branch or find a missing file, see [Review changes](/docs/en/claude-code-on-the-web).

**2. Leave inline comments**

Hover over a line in the diff and click the **+** that appears beside its line number to open a comment box, then type your feedback and press Enter. Send your next message to give Claude the comments. Claude sees each comment with its location.

**3. Create a pull request**

If the **Changes** card is out of view, [show the panel again](/docs/en/claude-code-on-the-web). Create a pull request or a draft from the card:

* Click **Create PR**. Claude Code creates the pull request with a generated title and description.
* To open a draft instead, right-click **Create PR**, select **Create draft PR** to change what the button does, then click the button

**4. Keep iterating after the PR**

The session stays live after the PR is created. Paste CI failure output or reviewer comments into the chat and ask Claude to address them. To have Claude monitor the PR automatically, see [Auto-fix pull requests](/docs/en/claude-code-on-the-web).

## Troubleshoot setup

### No repositories appear after connecting GitHub

If you connected GitHub in the browser, a private repository appears only when the Claude GitHub App has access to it. [Install the app](https://github.com/apps/claude/installations/new) on the account or organization that owns the repository and give the app access to that repository, or ask an organization owner to install or approve it.

If you connected with `/web-setup`, sessions reach every repository your `gh` token can access. Run `gh repo view OWNER/REPO` in your shell to check that your GitHub CLI login can see the repository, and run `/web-setup` again if you've switched `gh` accounts since connecting.

### The page only shows a GitHub login button

To work in a GitHub repository in a cloud session, connect your GitHub account (section: Connect GitHub), or run `/web-setup` from your terminal if you use the GitHub CLI. If you'd rather not connect GitHub at all, see [Remote Control](/docs/en/remote-control) to run Claude Code on your own machine and monitor it from your browser or phone.

### "Claude Code isn't available on your account"

Your seat in the selected organization doesn't include Claude Code. If you belong to another organization, click **Switch organization** on that page. Otherwise, ask an Owner of the organization to assign you a [seat that includes Claude Code](https://support.claude.com/en/articles/11845131-use-claude-code-with-your-team-or-enterprise-plan).

### `/web-setup` says "Not signed in to Claude"

If `/web-setup` responds with "Not signed in to Claude. Run /login first.", the CLI doesn't have a valid claude.ai sign-in. This can also happen when a previous sign-in has expired. Run `/login`, sign in with your claude.ai account, then run `/web-setup` again.

### `/web-setup` warns that your token doesn't have the `workflow` scope

If `/web-setup` says your GitHub CLI token doesn't have the `workflow` scope, you can continue, but GitHub can reject some pushes made with that token, such as pushes that change GitHub Actions workflow files. To add the scope, run `gh auth refresh -s workflow` in your shell, then run `/web-setup` again.

### `/web-setup` shows "No commands match" or "Unknown command"

`/web-setup` runs inside the Claude Code CLI, not your shell. Launch `claude` first, then type `/web-setup` at the prompt.

If Claude Code's command menu shows `No commands match "/web-setup"`, or submitting `/web-setup` returns `Unknown command: /web-setup` or says it's unavailable, the command is hidden. The cause is usually that you're authenticated with an API key or third-party provider. Remove any [credential that takes priority over a `/login` sign-in](/docs/en/authentication), restart Claude Code, then run `/login` with your claude.ai account.

On Team and Enterprise plans, the command is hidden by default: the [Quick setup toggle](/docs/en/claude-code-on-the-web) is off until an Owner turns it on. While it's off, connect GitHub from the browser instead.

The command is also hidden in two other cases:

* Your organization's `allow_remote_sessions` policy is off. In this case, submitting `/web-setup` returns [`Cloud sessions are disabled by your organization's policy`](/docs/en/errors). Before v2.1.268, this case also returned `Unknown command: /web-setup`.
* Your Enterprise organization has [Zero Data Retention](/docs/en/zero-data-retention) enabled, or has the [HIPAA configuration](/docs/en/hipaa-setup) applied.

### "Could not create a cloud environment" or "No cloud environment available" when using `--cloud`

If your organization has [turned off personal environments](/docs/en/cloud-environments), choose an [organization-shared](/docs/en/cloud-environments) or [self-hosted](/docs/en/self-hosted-environments) environment.

Otherwise, cloud session features create a default cloud environment automatically if you don't have one. If you see "Could not create a cloud environment", automatic creation failed. If you see "No cloud environment available", your CLI predates automatic creation. In either case, add an environment from the [environment selector](/docs/en/cloud-environments) at [claude.ai/code](https://claude.ai/code).

### Setup script failed

The [setup script](/docs/en/cloud-environments) exited with a non-zero status, so the session failed to start or started without whatever the script failed to install. If the session started, you can keep working in it.

Common causes:

* A package install failed because the registry isn't in your [network access level](/docs/en/cloud-environments). **Limited** with **Allow package managers** checked covers most package managers; **None** blocks their public registries.
* The script references a file or path that doesn't exist in a fresh clone.
* A command that works locally needs a different invocation on Ubuntu.

To debug, add `set -x` at the top of the script to see which command failed. For non-critical commands, append `|| true` so they don't fail the script. After you fix the cause, start a new session so the script runs again. If what failed to start was a run of a [cloud scheduled task](/docs/en/routines), click **Run now** on the task's detail page instead of starting a new session.

### New sessions hang or time out during setup

If new sessions stall on the setup script step or fail with a generic container error before the script finishes, the script is likely exceeding the roughly five-minute time budget for building the [environment cache](/docs/en/cloud-environments). Heavy steps such as pulling large Docker images, syncing full dependency trees, or downloading model weights often push the total over the limit, especially when they run one after another.

To fix this, trim the script so it reliably finishes in under five minutes:

* Run independent installs in parallel with `&` and a final `wait` instead of running them serially.
* Move the largest downloads out of the setup script and into a [SessionStart hook](/docs/en/cloud-environments) that launches them in the background, so the session becomes usable while they finish.
* Remove long retry sleeps from the setup script, since a stalled retry loop counts against the budget.

### Session keeps running after closing the tab

This is by design. Closing the tab or navigating away doesn't stop the session. It continues running in the background until Claude finishes the current task, then idles. From the sidebar, you can [archive a session](/docs/en/claude-code-on-the-web) to hide it from your list, or [delete it](/docs/en/claude-code-on-the-web) to remove it permanently.

## Next steps

These pages cover what you can do after your first task:

* [Use Claude Code in the cloud](/docs/en/claude-code-on-the-web): teleport sessions to your terminal, share sessions, and auto-fix pull requests
* [Configure cloud environments](/docs/en/cloud-environments): network access levels, environment variables, and setup scripts for cloud sessions
* [Cloud scheduled tasks](/docs/en/routines): automate work on a schedule, via API call, or in response to GitHub events
* [CLAUDE.md](/docs/en/memory): give Claude persistent instructions and context that load at the start of every session
* Install the Claude mobile app for [iOS](https://apps.apple.com/us/app/claude-by-anthropic/id6473753684) or [Android](https://play.google.com/store/apps/details?id=com.anthropic.claude) to monitor sessions from your phone. From the Claude Code CLI, `/mobile` shows a QR code for [claude.ai/mobile](https://claude.ai/mobile) that opens the right app store for your phone.


Source: https://code.claude.com/docs/en/claude-code-on-the-web

# Use Claude Code in the cloud

> Run Claude Code sessions in the cloud from your browser, phone, Desktop app, or terminal, move them with `--cloud` and `--teleport`, and auto-fix pull requests.

> [!NOTE]
>
> Cloud sessions are available on Pro, Max, Ultra, and Team plans, and for Enterprise users with [a seat that includes Claude Code](https://support.claude.com/en/articles/11845131-use-claude-code-with-your-team-or-enterprise-plan). If [custom roles](https://support.claude.com/en/articles/13930452) govern your access, you also need a role with the cloud sessions permission to start sessions on Anthropic's infrastructure from the browser, apps, or terminal. Ask an Owner to add it to one of your roles at [**Organization settings > Roles**](https://claude.ai/admin-settings/roles).

A cloud session is a Claude Code session that runs on cloud infrastructure. By default it runs on infrastructure Anthropic manages, or on your organization's [self-hosted environment](/docs/en/self-hosted-environments) when routed there.

The session keeps running after you close your laptop, and you can check on it or steer it from any device. It counts toward your plan's usage limits alongside the rest of your Claude and Claude Code usage, and there's no separate charge for the cloud VM.

To let cloud sessions clone your code from GitHub and push branches, connect GitHub with one of the GitHub connection methods (section: GitHub authentication options). If your repository is on GitLab, Bitbucket, or another host, see Platform restrictions (section: Limitations) for what works.

You can start a cloud session from any of these surfaces:

* **Browser**: [claude.ai/code](https://claude.ai/code), also called Claude Code on the web
* **Mobile**: the **Code** tab in the [Claude app](/docs/en/mobile)
* **Desktop app**: select an environment under **Cloud** in the environment selector when you [start a session](/docs/en/desktop)
* **Terminal**: `claude --cloud`
* **Cloud scheduled tasks**: [scheduled and triggered runs](/docs/en/routines) each run as a cloud session

Once you're set up, use this page to move work between your terminal and the cloud, manage and share sessions, turn on auto-fix for pull requests, and troubleshoot.

> [!NOTE]
>
> These cases are covered on other pages:
>
> * **Starting your first cloud session**: [Get started with cloud sessions](/docs/en/web-quickstart) connects GitHub and walks through a task in the browser
> * **Many cloud sessions for one body of work**: a [project](/docs/en/claude-projects) has Claude start and keep track of them for you
> * **Steering a local session from another device**: sessions in your terminal, IDE, or the Desktop app with **Local** selected run on your machine, and [Remote Control](/docs/en/remote-control) lets you reach them from your phone or browser

## Cloud environments

Every cloud session runs in a [cloud environment](/docs/en/cloud-environments), the saved configuration that controls network access, environment variables, and setup scripts.

* **Your first environment**: if you don't have one yet, onboarding can set up a **Default** environment with [**Limited** network access](/docs/en/cloud-environments). See [The Default environment](/docs/en/cloud-environments) for when it does
* **Which environment a session uses**: see [The Default environment](/docs/en/cloud-environments) for how sessions choose an environment when you have more than one
* **Change what sessions can reach or run at startup**: see [Configure cloud environments](/docs/en/cloud-environments)
* **What's installed without any configuration**: see [Installed tools](/docs/en/cloud-environments)

## GitHub authentication options

Cloud sessions need access to your GitHub repositories to clone code and push branches. You can grant access in two ways:

| Method | How you connect | Repositories sessions can reach | Best for |
| :- | :- | :- | :- |
| **GitHub App** | Authorize the Claude GitHub App during [web onboarding](/docs/en/web-quickstart) | Any public repository, and private repositories that the Claude GitHub App is installed on | Browser onboarding; teams that want Auto-fix (section: Auto-fix pull requests) |
| **`/web-setup`** | Run `/web-setup` in your terminal to send your local `gh` CLI token to your Claude account | Any repository your `gh` token can access, whether or not the Claude GitHub App is installed | Individual developers who already use `gh` |

These features depend on the Claude GitHub App being installed on the repository:

* **Auto-fix**: installing the Claude GitHub App on a repository also enables Auto-fix (section: Auto-fix pull requests) for pull requests in it
* **Projects**: threads in a [project](/docs/en/claude-projects) need the Claude GitHub App installed on each repository they clone, whichever method you connected with. See [Set up GitHub access](/docs/en/claude-projects)

In Anthropic-hosted environments, your GitHub credentials stay encrypted on Anthropic's servers and never enter a session's VM. GitHub operations from the VM go through the [GitHub proxy](/docs/en/cloud-environments), which attaches the credential on the server side.

See [Connect from your terminal](/docs/en/web-quickstart) for the `/web-setup` walkthrough, including what `/web-setup` stores and how to remove it.

> [!NOTE]
>
> Organizations with [Zero Data Retention](/docs/en/zero-data-retention) enabled can't use `/web-setup` or other cloud session features. Organizations that use [customer-managed encryption keys](https://platform.claude.com/docs/en/manage-claude/cmek) (CMEK) can't start cloud sessions either.
>
> If your organization has the [HIPAA configuration](/docs/en/hipaa-setup) applied, you can't use `/web-setup`. An Owner can turn on cloud sessions once the [unified HIPAA configuration](/docs/en/hipaa-setup) is applied, so ask an Owner whether it's applied and cloud sessions are on.

### Quick setup for Team and Enterprise

Quick setup is an organization setting that removes steps from members' GitHub and environment setup. On Team and Enterprise plans it's off by default.

Here's what changes for members when it's on:

* **`/web-setup`**: members can connect GitHub with `/web-setup`. While the setting is off, the command is hidden
* **GitHub App prompt**: browser onboarding skips the Claude GitHub App install prompt
* **First environment**: browser onboarding creates the [**Default** environment](/docs/en/cloud-environments) for members instead of showing the environment form

An [Owner](/docs/en/server-managed-settings) turns it on with the **Quick setup** toggle at [**Organization settings > Claude Code**](https://claude.ai/admin-settings/claude-code).

## Move tasks between terminal and cloud

These workflows require the [Claude Code CLI](/docs/en/quickstart) signed in to the same claude.ai account. You can start new cloud sessions from your terminal, or pull cloud sessions into your terminal to continue locally. Cloud sessions persist even if you close your laptop, and you can monitor them from anywhere including the Claude mobile app.

> [!NOTE]
>
> From the CLI, session handoff is one-way: you can pull cloud sessions into your terminal with `--teleport`, but you can't push an existing terminal session to the cloud. The `--cloud` flag with a task description creates a new cloud session for your current repository. With `-p` and a session ID or claude.ai/code URL it instead [queues a message into that existing session](/docs/en/claude-code-on-the-web).
>
> To send a local session from the Code tab of the [Desktop app](/docs/en/desktop) to the cloud, select **Continue in cloud** in the session menu.

### Start a cloud session from your terminal

Start a cloud session from the command line with the `--cloud` flag:

```bash theme={null}
claude --cloud "Fix the authentication bug in src/auth/login.ts"
```

This creates a new cloud session on claude.ai. The cloud VM clones your current directory's GitHub remote at your current branch, so push first if you have local commits. See Send local repositories without GitHub for cases where Claude Code uploads your local repository. If the terminal prints `Branch <name> is not on GitHub`, see Branch is not on GitHub.

`--cloud` works with a single repository at a time. The task runs in the cloud while you continue working locally.

Open the session on claude.ai or the Claude mobile app to check progress or interact directly.

If Claude asks a question and the session sits idle, you can still answer when you come back, up to environment expiry (section: Environment expired), and the session continues from your answer.

#### Tips for cloud tasks

**Plan locally, execute in the cloud**: for complex tasks, start Claude in plan mode to collaborate on the approach, then send work to the cloud:

```bash theme={null}
claude --permission-mode plan
```

In plan mode, Claude reads files, runs commands to explore, and proposes a plan before starting the work. Once you're satisfied, save the plan to the repo, commit, and push so the cloud VM can clone it.

Then start a cloud session for autonomous execution:

```bash theme={null}
claude --cloud "Execute the migration plan in docs/migration-plan.md"
```

**Run tasks in parallel**: each `--cloud` command creates its own cloud session that runs independently:

```bash theme={null}
claude --cloud "Fix the flaky test in auth.spec.ts"
claude --cloud "Update the API documentation"
claude --cloud "Refactor the logger to use structured output"
```

When a session completes, you can create a PR from claude.ai/code or teleport the session to your terminal to continue working.

#### Send local repositories without GitHub

When you run `claude --cloud` with [feature-flag fetching](/docs/en/env-vars) on, Claude Code can bundle your local repository and upload it for the cloud session. For example, it uploads a repository that has no git remote, or a github.com repository without the Claude GitHub App, even if you connected GitHub with `/web-setup`.

> [!NOTE]
>
> With the [HIPAA configuration](/docs/en/hipaa-setup) applied, Claude Code refuses to upload a local repository.

For a full clone, the bundle includes your repository history across all branches, plus uncommitted changes to tracked files.

What happens to uncommitted changes in sensitive files depends on your platform:

* **macOS, Linux, and WSL**: Claude Code leaves uncommitted changes to files named like credentials or keys out of the upload. This includes `.env` files, Terraform `*.tfvars` files, and key files such as `id_rsa` and `*.pem`. It also leaves out uncommitted changes to files that a git filter such as Git LFS manages. A `Left on this machine:` notice names the files left out, and the session starts with the committed version of each, or without the file if none is committed.
* **Native Windows**: uncommitted changes to tracked files upload as they are, whatever the file's name. Stash or revert an edit you don't want in the cloud session before you start it.

To upload a bundle even when Claude Code would otherwise clone from the remote, set `CCR_FORCE_BUNDLE=1`:

```bash theme={null}
CCR_FORCE_BUNDLE=1 claude --cloud "Run the test suite and fix any failures"
```

Bundled repositories must meet these limits:

* The directory must be a git repository with at least one commit
* The bundled repository must be under 100 MB. Larger repositories fall back to bundling only the current branch, then to a single squashed snapshot of the working tree, and fail if the snapshot is still too large
* Untracked files are not included; run `git add` on files you want the cloud session to see
* On macOS, Linux, and WSL, Claude Code refuses the upload when it can't follow a git setting that affects which attribute rules apply to your files, such as `core.attributesFile` set in an included config file. The [refusal message](/docs/en/errors) names the setting and the fix
* Sessions created from a bundle can push back to a GitHub remote only when your GitHub connection (section: GitHub authentication options) has push access to that repository

On macOS, Linux, and WSL, the upload also needs git 2.31 or later and a checkout layout it supports. When a checkout doesn't meet those requirements, Claude Code doesn't start the session. It prints an error that contains `Not uploading this working tree:`, names the cause, and says what to change. These are the common causes:

* **Older git**: the installed git is older than 2.31. Update git, then retry.
* **A checkout layout the upload doesn't support**: you started inside a submodule, in a clone made with `git clone --separate-git-dir`, `--shared`, or `--reference`, in a checkout with `core.worktree` set, or in a repository that keeps its refs in the reftable format. Start from the main checkout of a clone made with a plain `git clone` instead.
* **A linked worktree with a sparse checkout**: `git sparse-checkout` writes settings to the worktree's own `config.worktree` file, which the upload doesn't accept, so a worktree that has those settings isn't uploaded, and neither is one Claude Code created with [`worktree.sparsePaths`](/docs/en/settings-reference). Start from the repository's main checkout instead.
* **Git configuration kept inside the working tree**: your git configuration includes a file that sits inside the checkout, for example an `include.path` entry that points into the repository. Move that file outside the working tree or remove the include, then retry.

On macOS, Linux, and WSL, a partial clone made with `git clone --filter` uploads as a snapshot of its working tree without history, as long as the clone holds every tracked file locally.

For `claude --cloud`, if the repository is on GitHub, you can avoid the upload and its requirements: push your branch, install the Claude GitHub App on the repository, and start the session again so that it clones from GitHub.

### Send follow-ups from the CLI

Once a cloud session is running, wherever it executes, send it a follow-up message from the `claude` CLI on any machine where you're logged in with `claude auth login`. The CLI authenticates with your Anthropic account credentials and sends no local session state, so the command doesn't need to run from the machine that started the session.

The command posts one message and exits:

```bash theme={null}
claude -p "your message" --cloud <session-id>
```

The CLI queues the message into the session and exits without waiting for a reply. Use it to steer a long-running session, queue the next step while the current one is still finishing, or send follow-ups from a [CI script](/docs/en/self-hosted-environments-testing). You can also pipe the message on stdin instead of passing it as an argument: `echo "your message" | claude -p --cloud <session-id>`.

For `<session-id>`, pass the bare ID, such as `session_...` or `cse_...`, or the session's `claude.ai/code/<id>` URL, with or without the scheme or query string. To copy the ID, hover over the session in the sidebar at claude.ai/code, open its **⋯** menu, and select **Copy > Session ID**.

> [!NOTE]
>
> `--cloud` requires an Anthropic account. It's not available when Claude Code is configured for Amazon Bedrock, Google Cloud's Agent Platform, or another third-party provider. An [LLM gateway](/docs/en/llm-gateway) configured only through `ANTHROPIC_BASE_URL` doesn't count as a third-party provider for this check, but you still need to sign in with `claude auth login`. Your organization's `allow_remote_sessions` policy must also be enabled. See [Cloud sessions are disabled by your organization's policy](/docs/en/errors).

#### Output

On success, the command prints the session ID and a link to view the session:

```
Sent to cloud session.
Session ID: session_01HJKLMNOPQRSTUVWXYZ
View: https://claude.ai/code/session_01HJKLMNOPQRSTUVWXYZ?from=cli&m=0
```

Pass `--output-format json` for a machine-readable result: `{ok, session_id, url}` on success, or `{ok: false, session_id, error}` when the send fails, for example when the session is missing or archived. Configuration errors, such as an unsupported provider or a disabled organization policy, print to stderr without JSON. `--output-format stream-json` isn't supported with `--cloud <session-id>`.

If the send fails, see Errors when sending to a cloud session.

### Continue a cloud session in your terminal

Pull a cloud session into your terminal using any of these:

* **Using `--teleport`**: from the command line, run `claude --teleport` for an interactive session picker, or `claude --teleport <session-id>` to resume a specific session directly. [`--resume`](/docs/en/sessions) reopens a conversation from this machine's local history and doesn't list cloud sessions.
* **Using `/teleport`**: inside an existing CLI session, run `/teleport` or `/tp` to open the same session picker without restarting Claude Code.
* **From claude.ai/code**: select **Open in > Terminal (copy command)** from the session menu, then paste the command into your terminal.
* **From inside the cloud session**: type `/teleport` and Claude Code replies with the exact `claude --teleport <session-id>` command for that session, ready to run from a checkout of the repository.

When you teleport a session, Claude verifies you're in the correct repository and loads the conversation into your terminal. To get the session's branch too, check the requirements (section: Teleport requirements) and run `claude --teleport`.

> [!NOTE]
>
> If Claude Code has [compacted](/docs/en/context-window) the cloud session, which it does automatically in a long session, the earlier messages it summarized aren't copied to your terminal. Claude continues from the summary. To read the original messages, scroll up in the cloud session on claude.ai or in the Claude mobile app.

The terminal gets its own copy of the session: new work there stays local and doesn't appear in the cloud session on claude.ai or the Claude mobile app. To keep steering from your phone after teleporting, start [`/remote-control`](/docs/en/remote-control) in the local session.

#### Teleport requirements

Check these requirements before you teleport a session.

| Requirement | Details |
| - | - |
| Clean git state | Commit your changes first, or stash them when Teleport prompts you. |
| Correct repository | You must run `--teleport` from a checkout of the same repository, not a fork. If you run it from a checkout of a different repository, Claude Code shows an error that names both the session's repository and your checkout's. If Claude Code can't parse your remote into a hostname, for example an SSH host alias like `git@work:owner/repo.git`, it asks you to confirm, and accepts the checkout when the remote's owner and repository name match the session's repository. |
| Branch available | The branch from the cloud session must have been pushed to the remote. If `claude --teleport` prints `was not checked out`, stop any commands Claude is still running in your checkout, then run the git commands it prints in your own terminal. |
| Same account | You must be authenticated to the same claude.ai account used in the cloud session. |

When teleport fetches the session's branch, the fetch never waits for input in your terminal. If git or ssh would ask for a password, a key passphrase, or confirmation of a new SSH host, the fetch fails, and the checkout then works only if your local clone already has the branch. For the two SSH cases, load your key into `ssh-agent` and run `git fetch` once by hand first to record the host.

#### `--teleport` is unavailable

Teleport requires claude.ai subscription authentication. Find the case that matches yours:

* **You're signed in with an API key or Console account**: run `claude auth login` in your shell, then sign in with claude.ai
* **The error names your provider**: cloud sessions aren't available through third-party providers. See the error table (section: Errors when sending to a cloud session)
* **You sign in to claude.ai through an organization**: ask an [Owner](/docs/en/server-managed-settings) whether [cloud sessions are turned on](/docs/en/errors)

## Work with sessions

Sessions appear in the sidebar at claude.ai/code. From there you can review changes, share with teammates, archive finished work, or delete sessions permanently.

### Permission modes in cloud sessions

Outside [Projects](/docs/en/claude-projects), you pick a cloud session's [permission mode](/docs/en/permission-modes) from the [mode dropdown](/docs/en/permission-modes), both when you create the session and while it runs.

Claude Code resumes a session in the permission mode it was in when you do either of these:

* Reopen a session whose Anthropic-hosted environment expired
* Send a message to a session that a self-hosted runner [released while it was idle](/docs/en/self-hosted-environments-reference)

### Use a folder on your computer from a cloud session

Connect your computer to a cloud session so Claude can use tools and files that are only on that computer. For example, Claude can run an Xcode build on your Mac, read the result, and keep working in the cloud.

The session runs in the cloud but reaches your computer through Claude Desktop. Keep the app open on your computer, or the cloud session can't access your tools and files.

> [!NOTE]
>
> To run the session itself on your computer and access it from other devices, see [Remote Control](/docs/en/remote-control).
>
> You can connect a computer on Pro, Max, Ultra, and Team plans, in sessions you start yourself outside a [project](/docs/en/claude-projects). The requirements depend on your plan:
>
> * **Pro, Max, and Ultra**: [Claude Desktop](/docs/en/desktop) v5.11492.5 or later on macOS or Linux, or v19.28495.0 or later on x64 Windows. Connecting a Windows computer is rolling out gradually.
> * **Team**: Claude Desktop v19.28495.0 or later on macOS or Linux. An [Owner](/docs/en/server-managed-settings) also needs to turn on both the **Remote Control** and **Remote tool calling** toggles at [**Organization settings > Claude Code**](https://claude.ai/admin-settings/claude-code).

#### Set up Claude Desktop

To let cloud sessions connect to your computer, open **Settings > Code** or **Settings > Claude Code** in Claude Desktop, scroll to the **Remote Control** group, and make these changes:

* Set the **Use Remote Control from your phone and other devices** dropdown to **Continue and start new sessions** or **Only start new sessions**.
* Under **Cloud sessions on this computer**, turn on the **Let cloud sessions use this computer** toggle, then select the **Allow** button.
* If the folder you want Claude to work in, such as your Xcode project, isn't in the **Folders** list, select the **Add folder** button.

On Windows, if Claude can't use your computer, look for a line under **Folders** that says why.

#### Connect a session to your computer

Start a new cloud session and send a request such as "Run the Xcode build on my Mac". If Claude asks whether you trust the session's repositories, check the list and confirm. Claude then asks to use a folder on your computer. Before you select the **Allow** button, know what connecting changes:

* **Which files Claude uses**: Claude uses the files in that folder, which are separate from the session's cloud copy of your repository. If the folder is a clone of a GitHub repository the session can push to, ask Claude to push its cloud changes and pull them into the folder.
* **What Claude can reach**: commands start in the folder, but Claude can reach files outside it. In [auto mode](/docs/en/permission-modes) it runs commands and edits files without asking first. On macOS or Linux, it can also run commands without asking in [plan mode](/docs/en/permission-modes).
* **How to limit Claude**: add [deny rules](/docs/en/permissions) to `~/.claude/settings.json` on your computer. On macOS or Linux, also turn on the [sandbox](/docs/en/sandboxing) for shell commands. On Windows, commands run without a sandbox.
* **Sharing and sign-in**: you can't share the session, and it opens only on [trusted devices](/docs/en/remote-control), so a browser or Desktop app that isn't trusted yet can ask you to sign in again. Both limits stay on the session after you disconnect.

To disconnect your computer on claude.ai or in Desktop, select its label at the top of the session, then the **Disconnect** button.

### Review changes

After Claude pushes its changes to a branch, the **Changes** card in the panel beside the chat shows the lines added and removed, such as `+42 -18`. Click the line counts on the **Changes** card to open the diff view.

* To show the panel when it's hidden, click **Activity panel** or **Show session rail** in the session's title bar.
  * If you don't see either button, open the title bar's **⋯** menu. Select **View options** or **More > View options**, then select **Show session rail**.
* You can also [open **Changes** as a pane](/docs/en/desktop).

In the diff view, you can comment on lines and compare against another branch:

* **Comment**: leave inline comments on specific lines, then send the comments to Claude with your next message
* **Compare**: the diff view compares the session's changes against its base branch by default. To compare against any other branch in the repository, select **Compare against** and pick one

Claude Code computes these diffs from raw git blob content, so diff drivers and `textconv` filters configured in the repository don't apply.

These steps are covered elsewhere:

* **The full walkthrough, including PR creation**: see [Review and iterate](/docs/en/web-quickstart)
* **Having Claude monitor the PR for CI failures and review comments automatically**: see Auto-fix pull requests

#### Troubleshoot a missing file in the diff view

A file you expected can be missing from the diff view's file list when it compares against the base branch:

* **No changes pushed yet**: the list has Claude's own edits, but not changes made by commands Claude ran, such as a formatter
* **Changes pushed**: the list has pushed commits, but not changes made after the last push

To add a missing change to the list, ask Claude to commit and push.

### Manage context

Cloud sessions support [built-in commands](/docs/en/commands) that produce text output. Commands that only run in the terminal interface, such as `/resume`, aren't available. Commands that open a picker or panel in the terminal behave differently in cloud sessions:

* **`/model`, `/effort`, `/color`, and `/rename`**: pass the value as an argument, for example `/model sonnet`, instead of opening the terminal picker or slider. The argument forms follow each command's [availability notes](/docs/en/commands).
* **`/fast`**: toggles [fast mode](/docs/en/fast-mode) for the session when fast mode is [available on your account](/docs/en/fast-mode). Requires Claude Code v2.1.271 or later in the session's environment.
* **`/config`**: in your browser at claude.ai/code, opens **Settings > Code**. To change a setting for a cloud session, set an [environment variable](/docs/en/cloud-environments) on the environment. In a [session that reads your repository's `.claude/settings.json`](/docs/en/settings), you can instead commit the key to that file.

For context management in a cloud session outside a [project's threads](/docs/en/claude-projects):

| Command | Works in cloud sessions | Notes |
| :- | :- | :- |
| `/compact` | Yes | Summarizes the conversation to free up context. Accepts optional focus instructions like `/compact keep the test output` |
| `/context` | Yes | Shows what's currently in the context window |
| `/clear` | Yes | Starts a fresh conversation with empty context in the same cloud session |

On these models, a cloud session can reach the context limit before it compacts:

* Claude Haiku 4.5, Claude Sonnet 4.5, Claude Opus 4.5, and earlier models
* Sonnet 4.6 and Opus 4.6 with [extended context](/docs/en/model-config)

On other models, a cloud session compacts automatically before the conversation fills the [auto-compact window](/docs/en/model-config). To compact earlier on any model, set a smaller window, such as `150000`, with [`CLAUDE_CODE_AUTO_COMPACT_WINDOW`](/docs/en/env-vars) in your [environment variables](/docs/en/cloud-environments).

#### Use subagents

Claude can spawn [subagents](/docs/en/sub-agents) with the Agent tool to offload research or parallel work into a separate context window, keeping the main conversation lighter. Subagents defined in your repo's `.claude/agents/` directory load automatically. For a project, check [which threads load a repository's subagents](/docs/en/claude-projects).

### Plugin suggestions in the conversation

A card in the conversation that lists one or more [plugins](/docs/en/plugins/overview), with an **Add** button, means Claude is suggesting plugins for your task. Claude can make these suggestions without you asking. You don't have to respond, and Claude carries on with the task either way.

#### Add or remove a suggested plugin

Select **Add** on a plugin to turn it on for your claude.ai account, where it stays on after the session ends. To undo, open the added plugin from the card, select **Manage** to reach the plugin's page on claude.ai, and remove the plugin from that page.

#### Turn off plugin suggestions

To stop Claude from suggesting plugins, deny the `SearchPlugins` and `SuggestPluginInstall` tools with [permission rules](/docs/en/permissions).

In a [session that reads your repository's `.claude/settings.json`](/docs/en/settings), commit the rules to that file, listing both tool names under `permissions.deny`:

```json theme={null}
{
  "permissions": {
    "deny": ["SearchPlugins", "SuggestPluginInstall"]
  }
}
```

Claude Code ignores permission rules in the repository's `.claude/settings.json`, including these deny rules, when the [managed settings](/docs/en/managed-settings) that apply to the session set [`allowManagedPermissionRulesOnly`](/docs/en/settings-reference). In that case, put the rules in those managed settings instead. For other setups, such as a session with several repositories or a cloud thread in a project, see which [settings reach a cloud session](/docs/en/settings).

### Take back a queued message

If you send a message while Claude is working, the message queues until Claude reads it. To take a queued message back, click the ✕ on it. The text returns to the message box so you can edit it or send something else.

If Claude has already read the message, it stays in the conversation.

### Share sessions

See [Share a cloud or Remote Control session](/docs/en/share-sessions) for how to share a session by link, what recipients can read, and how to stop sharing.

### Archive sessions

Archive a session to remove it from the sidebar's session list. To archive one, hover over it in the sidebar, open its **⋯** menu, and select **Archive**.

#### Find an archived session

To see your archived sessions, go to the [archived sessions list](https://claude.ai/code/sessions?surface=archived) at claude.ai/code. To put one back in the sidebar's session list, hover over it, open its **⋯** menu, and select **Unarchive**.

### Delete sessions

Deleting a session permanently removes the session and its data. This action can't be undone. Delete a session from the sidebar, from the session menu, or from the archived sessions list:

* **From the sidebar**: hover over the session, open its **⋯** menu, and select **Delete**
* **From the session menu**: open a session, open the **⋯** menu next to the session title, and select **Delete**
* **From Archived**: find the archived session (section: Find an archived session), hover over it, open its **⋯** menu, and select **Delete**

You will be asked to confirm before a session is deleted.

## Auto-fix pull requests

Claude can watch a pull request and automatically respond to CI failures and review comments.

> [!NOTE]
>
> Auto-fix requires the Claude GitHub App to be installed on your repository. If you haven't already, install it from the [GitHub App page](https://github.com/apps/claude).

There are a few ways to turn on auto-fix depending on where the PR came from and what device you're using:

* **PRs created in a cloud session**: open the session at claude.ai/code and find the pull request in the **Changes** card (section: Review changes). Open the **⋯** menu next to the pull request's title and turn on **Auto-fix**
* **From your terminal**: run [`/autofix-pr`](/docs/en/commands) while on the PR's branch. Claude Code detects the open PR with `gh`, spawns a cloud session, and turns on auto-fix in one step
* **From the mobile app**: tell Claude to auto-fix the PR, for example "watch this PR and fix any CI failures or review comments"
* **Any existing PR**: paste the PR URL into a session and tell Claude to auto-fix it

To stop monitoring, turn off **Auto-fix** in the pull request's **⋯** menu in the session's **Changes** card (section: Review changes), or tell Claude to stop watching the PR.

In a repository where PR Steward works on your pull requests, the **Auto-fix** toggle is unavailable. A request to auto-fix a pull request that PR Steward is watching fails. See [Auto-fix is unavailable](/docs/en/pr-steward-troubleshooting).

### How Claude responds to PR activity

When auto-fix is active, Claude receives GitHub events for the PR including new review comments and CI check failures. For each event, Claude investigates and decides how to proceed:

* **Clear fixes**: if Claude is confident in a fix and it doesn't conflict with earlier instructions, Claude makes the change, pushes it, and explains what was done in the session
* **Ambiguous requests**: if a reviewer's comment could be interpreted multiple ways or involves something architecturally significant, Claude asks you before acting
* **Duplicate or no-action events**: if an event is a duplicate or requires no change, Claude notes it in the session and moves on

GitHub does not emit a webhook when the base branch advances and creates a merge conflict, so auto-fix can't react to conflicts on its own. To resolve a conflict, open the session and ask Claude to rebase.

Claude may reply to review comment threads on GitHub as part of resolving them. These replies are posted using your GitHub account, so they appear under your username, but each reply is labeled as coming from Claude Code so reviewers know it was written by the agent and not by you directly.

> [!WARNING]
>
> If your repository uses comment-triggered automation such as Atlantis, Terraform Cloud, or custom GitHub Actions that run on `issue_comment` events, be aware that Claude can reply on your behalf, which can trigger those workflows. Review your repository's automation before enabling auto-fix, and consider disabling auto-fix for repositories where a PR comment can deploy infrastructure or run privileged operations.

## Find high-value work with `/big-bets`

`/big-bets` finds and ranks the large jobs, such as a new feature or a cost fix, that could make or save you the most money. Claude researches your repository or idea in a cloud session, using sources such as your code, issues, git history, and the web. You see an estimate of what each job is worth and choose which jobs Claude works on.

Use `/big-bets` on a work or personal project when you're deciding which large job to take on next, for example:

* **A cost keeps growing**: find work that lowers one of your largest bills
* **You're losing revenue**: find work that collects revenue you haven't billed or keeps customers from leaving
* **A goal seems out of reach**: see what Claude could build, and how long Claude would take compared with a human team
* **You have an idea, with or without a repository**: describe it to see what it could be worth and how it ranks against other jobs

> [!NOTE]
>
> `/big-bets` is in public beta on [some plans](/docs/en/feature-availability). It's unavailable in organizations with the [HIPAA configuration](/docs/en/hipaa-setup).
>
> If you see `Ask your admin to turn on /big-bets` on a Team plan, ask an [Owner](/docs/en/server-managed-settings) to turn on the **Big bets** toggle at [**Organization settings > Claude Code**](https://claude.ai/admin-settings/claude-code).

### Run `/big-bets`

To have Claude find and rank high-value jobs, enter `/big-bets` at the Claude Code prompt or in a [new cloud session](https://claude.ai/code?q=/big-bets). The command requires access to [auto mode](/docs/en/permission-modes).

To focus the search on a goal or an idea, add a prompt after the command:

```text theme={null}
/big-bets cut our cloud bill
```

The dialog that opens tells you if the run uploads your repository. After you confirm the run, a cloud session starts in auto mode. Most runs finish within an hour.

To help Claude find more jobs, open the cloud session after it starts and attach your project's bills and usage data. Claude can also use the [connectors](/docs/en/mcp) you've set up. To point Claude at one, name it in a message in the session.

### Start a job from the `/big-bets` results

When a `/big-bets` run finishes, Claude posts the results in the cloud session. To have Claude do a job, reply in the session with the job's number. If [artifacts are available](/docs/en/artifacts) to you, you can also open the linked artifact, click **Start** on a job, and send the prepared message.

## Security and isolation

By default, a cloud session runs its shell commands and file edits in an isolated, Anthropic-managed VM. Sessions your organization routes to a [self-hosted environment](/docs/en/self-hosted-environments) run on your own infrastructure instead, where isolation and network egress are your deployment's responsibility.

* **Network access controls**: in Anthropic-hosted environments, network access from the session's VM is limited by default and can be disabled. See [Network access](/docs/en/cloud-environments) for the access levels, the [default allowed domains](/docs/en/cloud-environments), and the traffic that doesn't go through the allowlist. With network access disabled, Claude Code can still communicate with the Anthropic API, which may allow data to exit the VM.
* **Credential protection**: in Anthropic-hosted environments, git credentials and signing keys stay outside the sandbox, and a proxy authenticates on the session's behalf with scoped credentials. In a self-hosted environment, your deployment supplies git credentials; see [Configure git](/docs/en/self-hosted-environments-deploy)
* **Network secrets**: in Anthropic-hosted environments, keys you [add to a cloud environment](/docs/en/cloud-environments) are stored outside the sandbox and attached to matching requests after those requests leave the session. A self-hosted environment doesn't have network secrets

## Troubleshooting

For runtime API errors that appear in the conversation such as `API Error: 500`, `529 Overloaded`, `429`, or `Prompt is too long`, see the [Error reference](/docs/en/errors).

### Session creation failed

If a new session fails to start with `Session creation failed` or stalls at provisioning, Claude Code could not allocate a VM for the session.

* Check [status.claude.com](https://status.claude.com) for cloud session incidents
* Retry after a minute, as capacity is provisioned on demand
* Confirm your GitHub connection can reach the repository by following [No repositories appear after connecting GitHub](/docs/en/web-quickstart)

### Your new session couldn't start

Your prompt is back in the box you sent it from.

* **Connection lost**: check your internet connection and any VPN or proxy you use, then send your prompt again
* **Server error**: wait a moment, then send your prompt again. If the notice reappears, check [status.claude.com](https://status.claude.com)

### Can't rewind to this message

**Rewind to here** fails with this error on any message except the newest when your session runs on a [self-hosted runner](/docs/en/self-hosted-environments) with Claude Code before v2.1.246. Ask whoever runs your organization's runners to [upgrade them](/docs/en/self-hosted-environments-deploy).

### Unable to get organization UUID

`claude --cloud` and `claude --teleport` require sign-in with a claude.ai account. If you authenticate with an API key or a Console sign-in instead, or your stored account details are stale, you see a message such as:

* `Unable to get organization UUID`
* ``Cloud sessions need a claude.ai sign-in. Run `claude auth login` (or /login in a local session), then try again.``
* ``Cloud sessions aren't available with this Console sign-in. They need a claude.ai sign-in. Run `claude auth login` (or /login in a local session), then try again.``
* `Couldn't load cloud sessions` in the session picker, when you run `claude --teleport` without a session ID. Before v2.1.328, it read `Couldn't load Claude Code sessions` or `Error loading Claude Code sessions`

Run [`claude auth login`](/docs/en/cli-reference) in your shell to sign in with your claude.ai account, then retry the command. Inside a running session, `/login` does the same. If the error names your provider instead, see the error table (section: Errors when sending to a cloud session): cloud sessions aren't available through third-party providers.

### Branch is not on GitHub

When `claude --cloud` prints a line starting with `Branch <name> is not on GitHub`, the cloud session still starts, but not from your branch. The line names where the session starts instead: a pushed commit from your branch's history, or the repository's default branch. Commits that exist only on your machine and uncommitted changes aren't in the session.

You see this line when, for example, you never pushed the branch, or GitHub deleted it after its pull request merged. If the starting point the line names has what your task needs, use the session as it is. Otherwise, push the branch and start a new session so that it clones your branch.

### Your organization doesn't allow this upload

While the [**Allow self-hosted environments** setting](/docs/en/self-hosted-environments) is on for your organization, a `/big-bets` run that needs to upload your repository stops with `Your organization doesn’t allow this upload`. To avoid the upload, push the repository to github.com and install the Claude GitHub App (section: GitHub authentication options) on it.

### Remote Control session expired or access denied

`--teleport` connects through the same Remote Control session infrastructure that cloud sessions use, so authentication and session-expiry errors surface with Remote Control wording. You may see `Remote Control session expired` or `Access denied`. The connection token is short-lived and scoped to your account.

* Run `/login` locally to refresh your credentials, then reconnect
* Confirm you are signed in to the same account that owns the session
* If you see `Remote Control may not be available for this organization`, an Owner has not enabled cloud sessions for your organization

### `Sign in again to load this session` in a cloud session

A cloud session can ask you to sign in again after you connect your computer (section: Connect a session to your computer) to it, even if the **Require trusted devices** setting is off.

To stop the sign-in prompts, move your work to a new cloud session:

1. If the session can push to a repository (section: Limitations), sign in and ask Claude to commit and push your work.
2. Start a new cloud session [from the pushed branch](/docs/en/web-quickstart) without connecting your computer.

### Errors when sending to a cloud session

These errors come from running `claude` with `--cloud <session-id>` (section: Send follow-ups from the CLI), with or without `-p`. The CLI prefixes errors with `Error: `. A failed delivery is wrapped as `failed to send message to cloud session <id>: <reason>`.

| Message | What it means |
| - | - |
| `Cloud sessions aren't available with <provider>.` | Claude Code is configured for a third-party provider. The message names the provider with the label your configuration uses, such as `Amazon Bedrock` or `Google Vertex AI`. Remove that provider's configuration, for example by unsetting `CLAUDE_CODE_USE_BEDROCK`, and sign in with an Anthropic account (`claude auth login`). |
| `Cloud sessions are disabled by your organization's policy. Contact your organization admin to enable them.` | Your organization's `allow_remote_sessions` policy is off; see [Cloud sessions are disabled by your organization's policy](/docs/en/errors). If the message instead names a credential this session is using, see [Cloud sessions use your claude.ai login](/docs/en/errors). |
| `Couldn't verify your organization's policy for cloud sessions. Check your network connection and try again.` | Claude Code hasn't finished loading your organization's policy, so it refuses the send rather than assume cloud sessions are allowed. Check your network connection and retry. |
| `Cloud sessions aren't available:` followed by a cause | Loading your organization's policy failed, and the rest of the message says how. Act on the cause it names; see [Couldn't verify your organization's policy for cloud sessions](/docs/en/errors). |
| `Attaching to an existing cloud session is not enabled for your account.` | You ran `--cloud <session-id>` without `-p`. Send the message with `claude -p "your message" --cloud <session-id>`. |
| `Session not found: <id>` | The ID or URL doesn't match a session you can access. Check it against the session's claude.ai/code URL. |
| `cloud session <id> is archived and cannot accept new messages` | The session has been archived. Start a new session instead. |
| `--fork-session can't fork a cloud session, so nothing was opened or sent.` | To message the existing cloud session, run `claude -p "your message" --cloud <session-id>` without `--fork-session`. |

### Environment expired

In an Anthropic-hosted environment, a session's VM [pauses](/docs/en/cloud-environments) after a period of inactivity and can later be reclaimed. A session counts as inactive while it waits for you to approve an [MCP connector](/docs/en/cloud-environments) tool call or to sign in to an MCP server. The session can expire during that wait.

If the VM was reclaimed, reopen the session from [claude.ai/code](https://claude.ai/code) to provision a fresh VM:

* **Restored**: your conversation history, and tracking of [MCP tasks](/docs/en/mcp) still running on a connector
* **Not restored**: other background work that was still running or pending, and files that were only on the reclaimed VM, including:
  * **Shell commands**: Claude Code tells Claude which commands stopped. Ask Claude to rerun the ones you still need.
  * **Subagents**: Claude Code tells Claude which subagents stopped, and which of those can be [resumed](/docs/en/sub-agents) instead of started over. Ask Claude to continue their work.
  * **Session-scoped scheduled tasks**: Ask Claude to [schedule the tasks](/docs/en/scheduled-tasks) again, or rerun your earlier `/loop` command.
  * **Unpushed commits and file edits**: Before you leave a session that can push to a repository (section: Limitations), ask Claude to commit and push work you want to keep.

## Limitations

Before relying on cloud sessions for a workflow, account for these constraints:

* **Rate limits**: cloud sessions share rate limits with all other Claude and Claude Code usage within your account. Running multiple tasks in parallel consumes more rate limits proportionately.
* **Time limits**: commands Claude runs and SessionStart hooks have default timeouts you can change, and a setup script is cached only when it finishes in roughly five minutes. See [Time limits](/docs/en/cloud-environments)
* **Platform restrictions**: repository cloning in Anthropic-hosted environments and pull request creation require GitHub. Self-hosted [GitHub Enterprise Server](/docs/en/github-enterprise-server) instances are supported for Team and Enterprise plans. You can send a GitLab, Bitbucket, or other non-GitHub repository to a cloud session as a local bundle (section: Send local repositories without GitHub) by setting `CCR_FORCE_BUNDLE=1`, but the session can't push results back to that remote
  * **Self-hosted environments**: for a repository on another git host, see the [requirements for starting a session with `--environment`](/docs/en/self-hosted-environments-deploy).

## Related resources

* [Cloud environments](/docs/en/cloud-environments): configure network access, environment variables, and setup scripts for cloud sessions
* [Projects](/docs/en/claude-projects): one conversation where Claude coordinates parallel cloud sessions on your repositories and reports back
* [Ultrareview](/docs/en/ultrareview): run a deep multi-agent code review in a cloud sandbox
* [Cloud scheduled tasks](/docs/en/routines): automate work on a schedule, via API call, or in response to GitHub events
* [Hooks configuration](/docs/en/hooks): run scripts at session lifecycle events
* [All settings](/docs/en/settings-reference): all configuration options
* [Security](/docs/en/security): isolation guarantees and data handling
* [Data usage](/docs/en/data-usage): what Anthropic retains from cloud sessions
* [Claude Tag](https://claude.com/docs/claude-tag/overview): an organization-managed @Claude in Slack that runs on the same cloud infrastructure


Source: https://code.claude.com/docs/en/share-sessions

# Share a cloud or Remote Control session

> Check what recipients of a shared Claude Code session can read, choose who can open the link, and stop sharing.

You can share a [cloud session](/docs/en/claude-code-on-the-web) or a [Remote Control](/docs/en/remote-control) session with a link so that other people can read the conversation.

> [!NOTE]
>
> To share a claude.ai chat, see [Share and unshare chats](https://support.claude.com/en/articles/10593882-share-and-unshare-chats).

## What recipients see

When you share a cloud or Remote Control session, recipients see the conversation so far, with Claude's tool calls and their results, including content such as:

* **Messages**: your prompts, images you added, the names of files you attached, and Claude's replies and thinking
* **Code and commands**: file contents that Claude read, wrote, or edited, and commands that you or Claude ran, with their output
* **Credentials**: keys or tokens that appear in a message, a file, or command output
* **Other repositories**: results of Claude's GitHub searches, which can include private repositories that recipients can't open
* **Connector results**: what a [connector](/docs/en/mcp) returned, such as emails, documents, and Slack messages
* **Web content**: pages that Claude read and screenshots it took
* **Your setup**: names of connectors Claude used, and names and descriptions of any connectors, [skills](/docs/en/skills), and [plugins](/docs/en/plugins/overview) it looked up

Your display name appears on the shared session. On a Max, Ultra, or Pro plan, you can hide it.

Recipients also see messages added to the session after you shared, until you stop sharing (section: Stop sharing a session).

### What recipients see in a Remote Control session

When you share a Remote Control session, recipients can also see:

* The contents of files Claude read on your computer during the session, including files outside the folder you started the session in
* Text and screenshots of pages Claude opened during the session through the [Claude in Chrome extension](/docs/en/chrome), including sites where you're signed in

## Share a session

Check the session (section: Check a session before you share) first. Then select **Share** at the top of the session, choose **Team** or **Public**, whichever your plan offers, select **Copy link**, and send the link.

### Check a session before you share

Read the conversation, expand the tool calls, and look for the content listed in What recipients see. If the conversation holds something recipients shouldn't see, keep the session **Private**.

The server blocks sharing in some cases, but a session it lets you share can hold sensitive content.

### Share from an Enterprise or Team account

On Enterprise and Team plans, other members of your claude.ai organization may be able to open a session you share:

* **Visibility options**: **Private** and **Team**
* **Repository access**: to open a cloud session you shared, recipients need access to each of its private repositories through their [connected GitHub account](/docs/en/web-quickstart). Members without repository access may be able to open a Remote Control session's link.

### Share from a Max, Ultra, or Pro account

On Max, Ultra, and Pro plans, anyone who has the link and is signed in to claude.ai may be able to open a session you share:

* **Visibility options**: **Private** and **Public**
* **Repository access**: the **Require repository access to view your shared sessions** toggle is off by default. Turn it on to limit the cloud sessions you share to recipients with access to each session's private repositories. People without repository access may be able to open a Remote Control session's link.

To turn on that toggle or turn off the **Show your name** toggle, go to [**Settings > Privacy**](https://claude.ai/settings/data-privacy-controls) on claude.ai and click **Manage** next to **Shared Code sessions**.

## Stop sharing a session

To stop sharing a session you shared, set its visibility back to **Private**. Do this before you move on from a session or an organization, because the link keeps working after you:

* Archive the session
* Turn off Remote Control or close your terminal
* Leave or are removed from the organization, for a link you shared as **Team**

For what ends a link without you setting it to **Private**, see Links that stop opening.

## Troubleshoot sharing

You can't share a session when your organization has turned sharing off or the server refuses that session. A link can also stop opening after you share it.

### Sharing is turned off for your organization

If **Share** is dimmed with "Sharing is disabled by your organization.", ask an [Owner](/docs/en/server-managed-settings) to turn on **Share cloud sessions** in [**Organization settings > Data and privacy**](https://claude.ai/admin-settings/data-privacy-controls). You need this setting on to share Remote Control sessions too.

Under some compliance configurations, you can't share sessions even with the setting on.

### Sessions you can't share

You can't share some sessions because they may hold content that recipients shouldn't see. If sharing fails with a message such as "This session can't be shared.", trying again doesn't help.

For example, on Enterprise and Team plans, you can't share a cloud session that uses [uploaded code](/docs/en/claude-code-on-the-web), because there's no way to check who's allowed to see that code. To share work on that code, start a new session whose repository is on github.com and wasn't uploaded.

### Links that stop opening

If recipients can't open a link, check for these causes:

* **Visibility**: the session is **Private**, or the recipient isn't signed in to claude.ai or is outside your organization on a **Team** link. Check who can open the link (section: Share a session).
* **Repository access**: the link requires repository access (section: Share a session), and the recipient's GitHub account can't read the repository. Ask them to [connect an account](/docs/en/web-quickstart) that can.
* **Uploaded or non-GitHub code**: the link requires repository access, and the code was [uploaded](/docs/en/claude-code-on-the-web) or is on a Git host such as GitLab or Bitbucket. Share from a session whose repository is on github.com and wasn't uploaded.
* **Invalid link**: the share link may not match the address in your browser, and a **Public** link changes when you stop sharing and share again. Copy the current link from **Share** and send it.
* **Organization setting**: **Share cloud sessions** is off (section: Sharing is turned off for your organization) for the organization. Ask an Owner to turn it back on.
* **Upgraded plan**: you shared a **Public** link, then upgraded your plan to Team or Enterprise. The link follows the rules for Enterprise and Team accounts (section: Share from an Enterprise or Team account).
* **Downgraded plan**: you shared a **Public** link, then moved to the Free plan. [Upgrade](https://claude.ai/upgrade) to a Max, Ultra, or Pro plan, and the same link opens with no further step.

You can't restore the link in these cases:

* The session was deleted
* The session became one you can't share
* You shared a **Public** link, then [moved your personal account](https://support.claude.com/en/articles/9267400-move-your-personal-claude-account-to-a-team-or-enterprise-organization) into an existing organization
* Anthropic turned off the link, for example after an abuse or copyright review. The session shows as **Private**, and sharing it again fails with "Couldn't share this session. Try again."

## Related resources

* [Use Claude Code in the cloud](/docs/en/claude-code-on-the-web): archive, delete, and move cloud sessions
* [Remote Control](/docs/en/remote-control): continue a local session from another device


Source: https://code.claude.com/docs/en/routines

# Automate work with scheduled tasks

> Put Claude Code on autopilot. Create scheduled tasks, formerly routines, that run in the cloud on a schedule, on API calls, or on GitHub events.

> [!NOTE]
>
> Cloud scheduled tasks in Claude Code, which this page covers, are in research preview, including on Enterprise plans. Their behavior, limits, and API surface may change. On Enterprise plans with [Chat and Cowork unified](https://support.claude.com/en/articles/17444462-set-up-and-manage-the-new-unified-claude-experience-for-your-enterprise-organization) turned on, cloud scheduled tasks in claude.ai chat and Claude Cowork are generally available.
>
> On Team and Enterprise plans, one scheduled tasks toggle at [**Organization settings > Capabilities > Remote sessions**](https://claude.ai/admin-settings/capabilities) must be on for either kind of task. An Owner can't use it to allow the generally available kind and block the preview kind.

A cloud scheduled task, formerly a routine, is a saved Claude Code configuration: a prompt, one or more repositories, and a set of [connectors](/docs/en/mcp), packaged once and run automatically. Scheduled tasks execute on Anthropic-managed cloud infrastructure, or on your organization's [self-hosted environment](/docs/en/self-hosted-environments) when routed there, so they keep working when your laptop is closed.

Each scheduled task can have one or more triggers attached to it:

* **Schedule**: run on a recurring cadence like hourly, nightly, or weekly, or once at a specific future time
* **API**: trigger on demand by sending an HTTP POST to the task's own endpoint with a bearer token
* **GitHub**: run automatically in response to repository events such as pull requests or releases

A single scheduled task can combine triggers. For example, a PR review task can run nightly, trigger from a deploy script, and also react to every new PR.

A scheduled task doesn't need a schedule:

* A task with only an API trigger runs when you call its endpoint.
* A task with only a GitHub trigger runs when a matching repository event occurs.

Scheduled tasks are available on Pro, Max, Ultra, Team, and Enterprise plans. Create and manage them at [claude.ai/code/routines](https://claude.ai/code/routines), or from the CLI with `/schedule`. The earlier name, routines, still appears (section: Where the name routines still appears).

> [!NOTE]
>
> Two other features schedule work on your machine instead of in the cloud: [Desktop scheduled tasks](/docs/en/desktop-scheduled-tasks) and [`/loop`](/docs/en/scheduled-tasks). To choose among all three, see [Compare scheduling options](/docs/en/scheduled-tasks).

Team and Enterprise Owners can turn off scheduled tasks for all members with the **Scheduled tasks** toggle at [**Organization settings > Capabilities > Remote sessions**](https://claude.ai/admin-settings/capabilities). When the toggle is off, existing scheduled tasks stop running and members can't create new ones.

If your Enterprise organization manages your access with [custom roles](https://support.claude.com/en/articles/13930452), you also need a role that includes the scheduled tasks permission. An Owner can add it in a role's **Remote sessions** section at [**Organization settings > Roles**](https://claude.ai/admin-settings/roles).

## Example use cases

Each example pairs a trigger type with the kind of work scheduled tasks are suited to: unattended, repeatable, and tied to a clear outcome.

* **Backlog maintenance**: a schedule trigger runs every weeknight in your repository, with your issue tracker added as a connector. The scheduled task reads issues opened since the last run, applies labels, and assigns owners based on the area of code referenced. It then posts a summary to Slack so the team starts the day with a groomed queue.
* **Alert triage**: your monitoring tool calls the scheduled task's API endpoint when an error threshold is crossed, passing the alert body as `text`. The task's prompt tells Claude to investigate the alert in the fire payload, so it pulls the stack trace and correlates it with recent commits in the repository. It then opens a draft pull request with a proposed fix and a link back to the alert. On-call reviews the PR instead of starting from a blank terminal.
* **Bespoke code review**: a GitHub trigger runs on `pull_request.opened`. The scheduled task applies your own review checklist and leaves inline comments for security, performance, and style issues. It also adds a summary comment so human reviewers can focus on design instead of mechanical checks.
* **Deploy verification**: your CD pipeline calls the scheduled task's API endpoint after each production deploy. The task runs smoke checks against the new build, scans error logs for regressions, and posts a go or no-go to the release channel before the deploy window closes.
* **Docs drift**: a schedule trigger runs weekly. The scheduled task scans merged PRs since the last run, flags documentation that references changed APIs, and opens update PRs against the docs repository for an editor to review.
* **Library port**: a GitHub trigger runs on `pull_request.closed` filtered to merged PRs in one SDK repository. The scheduled task ports the change to a parallel SDK in another language and opens a matching PR, keeping the two libraries in step without a human re-implementing each change.

## Create a scheduled task

Create a scheduled task from the web or the Desktop app (section: Create from the web), or from the CLI (section: Create from the CLI). A task you create in one place shows up in all three.

Scheduled tasks run autonomously as full Claude Code cloud sessions. The session runs shell commands, uses [skills](/docs/en/skills), and calls any connectors you include. Those skills include the ones committed to the cloned repository. For a task in a project, check [which threads load them](/docs/en/claude-projects). You don't choose a permission mode when you create the task: see Permission prompts during a run for when a run stops to wait for you.

What a scheduled task can reach is determined by:

* The repositories you select
* The [environment's](/docs/en/cloud-environments) network access and variables
* The connectors you include

Scope each of those to what the task needs.

Scheduled tasks belong to your individual claude.ai account. They are not shared with teammates, and their runs count against your account's usage and limits. Anything a scheduled task does through your connected GitHub identity or connectors appears as you. Commits and pull requests carry your GitHub user, and Slack messages, Linear tickets, or other connector actions use your linked accounts for those services.

### Create from the web

**1. Open the creation dialog**

In a browser, go to [claude.ai/code/routines](https://claude.ai/code/routines). In the Desktop app's **Code** tab, click **Scheduled** in the sidebar, its **More** menu, or the tabs in **Your library**.

Click **New task** or **New** to open the **New scheduled task** dialog. Check for these screens before you continue:

* If a menu with **Local** and **Cloud** opens in the Desktop app, select **Cloud**.
* If a menu with **Set up manually** opens, select **Set up manually** to open the dialog.
* If a full page opens in place of the dialog, go to Full-page form.

**2. Name the task and write the prompt**

Give the scheduled task a descriptive name and write the prompt Claude runs each time. The prompt is the most important part: the task runs autonomously, so the prompt must be self-contained and explicit about what to do and what success looks like.

When a trigger fires, the session receives the saved prompt as its assignment and carries it out, rather than treating it as untrusted content that arrived mid-conversation. The trigger attests only that the prompt was stored ahead of time by an authorized session on your account. The fired prompt is therefore not live user input and can't act as approval or consent for actions during the run. Content the session fetches during the run keeps its normal handling.

**3. Select a trigger**

In the **Trigger** row, choose how the task starts. To combine several triggers, click **+** at the end of the row.

> [tab] Schedule
>
> Pick a preset frequency for a recurring run. See Add a schedule trigger for timezone handling, late starts, custom cron intervals, and one-off runs.

> [tab] GitHub event
>
> Select the repository, the event to react to, and optional filters. See Add a GitHub trigger for the full list of supported events and filter fields.

> [tab] API
>
> Select **API** here. When you click **Create**, the **API token** dialog shows the token once, so copy it before you close the dialog. See Add an API trigger to copy the URL or generate a new token.

**4. Select repositories**

In the **Repository** row below **Trigger**, select one or more GitHub repositories for Claude to work in. If the row isn't there, expand **Advanced settings** and find **Repository** on the **General** tab.

> [!NOTE]
>
> If the row says **Picking a repository makes this a Claude Code task**, select a repository so the task runs Claude Code in a [cloud session](/docs/en/claude-code-on-the-web). If you skip the repository in that case and add only a schedule trigger, you create a scheduled task for claude.ai chat.

Each repository is cloned at the start of a run. Claude creates `claude/`-prefixed branches for its changes.

**5. Select an environment**

Find **Cloud environment** below **Trigger**, or under **Advanced settings > General** if it isn't there, and pick a [cloud environment](/docs/en/cloud-environments) for the task. If an environment is already selected, you can keep it or select a different one. Environments control what the cloud session has access to:

* **Network access**: set the level of internet access available during each run
* **Environment variables**: provide values Claude can use during each run. They're [visible to anyone who uses the environment](/docs/en/cloud-environments), so in an Anthropic-hosted environment, store keys for the APIs Claude calls during a run as [network secrets](/docs/en/cloud-environments) instead. That section also lists the requests that never get a secret
* **Setup script**: install dependencies and tools the task needs. The result is [cached](/docs/en/cloud-environments), so the script doesn't re-run on every session

The [**Default** environment](/docs/en/cloud-environments) has **Limited** network access and **Allow package managers** checked. Its runs reach the [default allowlist](/docs/en/cloud-environments): package registries, cloud provider APIs, container registries, and common development domains. See [Network access](/docs/en/cloud-environments) for when connectors need their hosts allowed.

If your task needs to reach your own services directly, or a domain outside that list, edit the environment's [network access](/docs/en/cloud-environments) before running. To use a separate environment, [create one](/docs/en/cloud-environments) first.

**6. Select a model and effort level**

Select a model in the prompt input's model selector for Claude to use on every run. For a Claude Code task, if the model offers [effort levels](/docs/en/model-config), **Effort** in the same selector shows the current level. To change it, select another level. The selector's **Default** option offers no levels.

**7. Review connectors**

Expand **Advanced settings** and open the **Connectors** tab. All of your connected [MCP connectors](/docs/en/mcp) are included by default. Remove any the task doesn't need: Claude can use an included connector during a run, including writes. For when a run stops to ask you first, see Permission prompts during a run.

**8. Create the task**

Click **Create**. The dialog closes and the new task's detail page opens. The task runs the next time one of its triggers matches. To start a run immediately, click **Run now** on the detail page.

To see what a run did, click it in the **History** list on the detail page. The run opens as a full session (section: View and interact with runs), a new one for each run, where you can see what Claude did, review changes, and create a pull request.

#### Full-page form

If a page titled **New scheduled task** opens in place of the dialog, fill in its fields:

* **Name**: enter one.
* **Instructions**: enter the prompt. In the same box, select the model, the effort level if the model offers one, the repositories, and the environment. For what each one controls, see the steps under Create from the web.
* **Select a trigger**: select **Schedule**, **GitHub event**, or **API**. For a schedule, see Add a schedule trigger. For a GitHub event (section: Add a GitHub trigger), select a repository. For an API trigger (section: Add an API trigger), copy the token from the **API token** dialog that opens after you click **Create**, because it is shown once. To combine several triggers, click **Add another trigger**.
* **Connectors**: all of your connected connectors are included by default, so remove the ones the task doesn't need.

If **Create** is unavailable, hover over it to see what the form still needs. Click **Create**, and the task's detail page opens.

### Create from the CLI

Run `/schedule` in a CLI session to create a scheduled task conversationally. You can also pass a description directly, for a recurring task like `/schedule daily PR review at 9am` or a one-off like `/schedule clean up feature flag in one week`. Claude walks through the same information the web dialog collects, then saves the task to your account. The command is also available under the alias `/routines`.

A successful start looks like a conversation: Claude asks follow-up questions about the schedule, repositories, and prompt before saving. If Claude instead replies that you need to authenticate or that it can't connect to your remote claude.ai account, no scheduled task was created; see Troubleshooting.

A task you create with `/schedule` has a schedule trigger. You can also add the other trigger types:

* **API trigger**: edit the task on the web at [claude.ai/code/routines](https://claude.ai/code/routines)
* **GitHub trigger (section: Add a GitHub trigger)**: edit the task on the web, or ask Claude in the CLI. Adding one from the CLI requires Claude Code v2.1.225 or later

A scheduled task with no schedule trigger, such as one started only by API calls or GitHub events, has no next run time. The CLI shows none when Claude saves or updates it.

## Configure triggers

A scheduled task starts when one of its triggers matches. Add or remove a task's triggers at any time in the **Trigger** row of the task's edit dialog (section: Edit and control scheduled tasks).

When a task has two or more triggers, each one has a trash icon in that dialog. To remove a schedule or GitHub event trigger, click its trash icon, then **Save changes**. To remove an API trigger, delete its token (section: Add an API trigger) instead.

### Add a schedule trigger

A schedule trigger runs the task on a recurring cadence, or once at a specific future time. In the task's creation or edit dialog on the web, pick a preset frequency such as hourly, daily, or weekly:

* **Runs on the hour**: if you schedule a run exactly on the hour, such as 9:00, it can start several minutes late. To start close to the scheduled time, pick a few minutes past the hour, for example 9:07.
* **Custom intervals**: for a cadence the presets lack, create the task and select **Custom** in its edit dialog (section: Edit and control scheduled tasks). Then enter a cron expression, such as `0 */2 * * *` for every two hours. To set one from the CLI, run `/schedule update` (section: Manage scheduled tasks from the CLI). Expressions that run more often than once per hour are rejected.
* **Time zone**: when you pick a preset frequency, enter the time in your local time zone.
* **Cron expression time zone**: when the expression is five fields alone, write the hours in UTC, so `0 9 * * 1-5` runs at 9:00 AM UTC on weekdays. If the field opens with a `CRON_TZ=` prefix, keep it and write the hours in its zone, or delete it and write them in UTC.

#### Schedule a one-off run

A one-off schedule runs the task a single time at a specific timestamp. For example, use it to:

* Remind yourself later in the week
* Open a cleanup PR after a rollout finishes
* Start follow-up work after an upstream change ships

After the task runs, it turns itself off and the web UI marks it as **Completed**. To run it again, open the task's edit dialog (section: Edit and control scheduled tasks) on the web and select **One-time** or **Once**, whichever label your dialog shows. Then set a new date and time in your local time zone and save.

Create a one-off run from the CLI by describing the time in natural language. Claude resolves the phrase against the current time and confirms the absolute timestamp before saving.

```text theme={null}
/schedule tomorrow at 9am, summarize yesterday's merged PRs
```

```text theme={null}
/schedule in 2 weeks, open a cleanup PR that removes the feature flag
```

One-off runs count against the same hourly limit as other scheduled runs. See Usage and limits for details.

### Add an API trigger

An API trigger gives a scheduled task a dedicated HTTP endpoint. POSTing to the endpoint with the task's bearer token starts a new session and returns a session URL. Use this to wire Claude Code into alerting systems, deploy pipelines, internal tools, or anywhere you can make an authenticated HTTP request.

Add an API trigger on the web, either while you create the task (section: Create from the web) or later with the steps below. You can't add an API trigger or manage its token from the CLI.

**1. Open the task for editing**

Go to [claude.ai/code/routines](https://claude.ai/code/routines), click the scheduled task you want to trigger via API, then open the menu next to its name and select **Edit**. The **Edit scheduled task** dialog opens.

**2. Add an API trigger**

In the **Trigger** row, click **+** and select **API** from the menu that opens. A panel with the **Fire URL** and **Token** for this task appears.

**3. Copy the URL and generate a token**

Copy the **Fire URL**. Click **Generate token**, then copy the token from the **Token generated** dialog immediately. The token is shown once and can't be retrieved later, so store it somewhere secure such as your alerting tool's secret store.

The API trigger takes effect as soon as you generate the token. You don't need to click **Save changes**, so close the dialog when you're done.

**4. Call the endpoint**

Send the token in the `Authorization: Bearer` header when you POST to the URL. Trigger a scheduled task shows a complete example.

Each scheduled task has its own token, scoped to triggering that task only. To turn off API access or rotate the token, open the task's **Edit scheduled task** dialog (section: Edit and control scheduled tasks) again. Both controls are next to the token in the API trigger's panel and take effect immediately:

* **Turn off API access**: click **Delete token**, the trash icon next to **Regenerate**. This removes the API trigger
* **Rotate the token**: click **Regenerate**. The previous token stops working, and the **Token generated** dialog shows the new one once

#### Trigger a scheduled task

Send a POST request to the `/fire` endpoint with the bearer token in the `Authorization` header. The request body accepts an optional `text` field for run-specific context such as an alert body or a failing log, passed to the task alongside its saved prompt. The value is freeform text and is not parsed: if you send JSON or another structured payload, the task receives it as a literal string.

The `text` value doesn't reach the routine as a bare message. It arrives wrapped in a `<routine-fire-payload>` block that labels it as untrusted data and tells Claude not to follow instructions inside it unless the routine's own prompt says to. The same wrapping applies to text supplied with **Run now** in the web UI.

This means a routine's saved prompt must opt in to acting on fire text: write the prompt to reference the payload explicitly, for example "Investigate the alert described in the routine-fire-payload block", or the routine treats the text as inert context. Anyone holding the bearer token can send `text`, so the wrapper makes fire text from a leaked token arrive labeled as untrusted data rather than as direct instructions to your routine.

The example below triggers a scheduled task from a shell. The task ID and token shown are placeholders: replace them with the URL and token you copied when adding the API trigger (section: Add an API trigger), or the request fails with a `401` authentication error:

```bash theme={null}
curl -X POST https://api.anthropic.com/v1/claude_code/routines/trig_01ABCDEFGHJKLMNOPQRSTUVW/fire \
  -H "Authorization: Bearer sk-ant-oat01-xxxxx" \
  -H "anthropic-beta: experimental-cc-routine-2026-04-01" \
  -H "anthropic-version: 2023-06-01" \
  -H "Content-Type: application/json" \
  -d '{"text": "Sentry alert SEN-4521 fired in prod. Stack trace attached."}'
```

A successful request returns a JSON body with the new session ID and URL:

```json theme={null}
{
  "type": "routine_fire",
  "claude_code_session_id": "session_01HJKLMNOPQRSTUVWXYZ",
  "claude_code_session_url": "https://claude.ai/code/session_01HJKLMNOPQRSTUVWXYZ"
}
```

Open the session URL in a browser to watch the run in real time, review changes, or continue the conversation manually.

> [!WARNING]
>
> The `/fire` endpoint ships under the `experimental-cc-routine-2026-04-01` beta header. Request and response shapes, rate limits, and token semantics may change while the feature is in research preview. Breaking changes ship behind new dated beta header versions, and the two most recent previous header versions continue to work so that callers have time to migrate.

#### API reference

For the full API reference, including all error responses, validation rules, and field limits, see [Trigger a routine through the API](https://platform.claude.com/docs/en/api/claude-code/routines-fire) in the Claude Platform documentation.

The `/fire` endpoint is available to claude.ai users only and is not part of the Claude Platform API surface.

### Add a GitHub trigger

A GitHub trigger starts a new session automatically when a matching event occurs on a connected repository. Claude Code doesn't reuse sessions across events, so two PR updates produce two independent sessions.

> [!NOTE]
>
> GitHub webhook events are subject to per-task and per-account hourly caps. Events beyond the limit are dropped until the window resets.

The Claude GitHub App must be installed on the repository you want to subscribe to, whichever surface you configure the trigger from.

* Configure GitHub triggers from the web UI, which prompts you to install the app when it's missing. Follow the steps below to configure one on the web.
* From the CLI, install the app from the [GitHub App page](https://github.com/apps/claude) first, then ask Claude to attach a GitHub trigger to an existing scheduled task, for example `/schedule add a GitHub trigger to my nightly review for pull requests opened in acme/webapp`. The CLI path requires Claude Code v2.1.225 or later. When Claude adds the trigger, it replies with a link to the task the trigger fires.

**1. Open the task for editing**

Go to [claude.ai/code/routines](https://claude.ai/code/routines), click the scheduled task, then open the menu next to its name and select **Edit**. The **Edit scheduled task** dialog opens.

**2. Add a GitHub event trigger**

In the **Trigger** row, click **+** and select **GitHub event** from the menu that opens.

> [!NOTE]
>
> Running `/web-setup` in the CLI grants repository access for cloning, but it does not install the Claude GitHub App and does not enable webhook delivery.

**3. Configure the trigger**

Change the repository if needed, choose an event from the supported events list, and optionally add filters. Then click **Save changes** at the bottom of the dialog to apply the trigger.

#### Supported events

Choose an event from any of the following categories. Within each category you can pick a specific action, such as `pull_request.opened`, or react to all actions in the category.

| Event | Triggers when |
| :- | :- |
| Pull request | A PR is opened, closed, assigned, labeled, synchronized, or otherwise updated |
| Release | A release is created, published, edited, or deleted |
| Issue | An issue is opened, edited, closed, reopened, labeled, assigned, or otherwise updated |

#### Filter pull requests

Use filters to narrow which pull requests start a new session. All filter conditions must match for the scheduled task to trigger. The available filter fields are:

| Filter | Matches |
| :- | :- |
| Author | PR author's GitHub username |
| Title | PR title text |
| Body | PR description text |
| Base branch | Branch the PR targets |
| Head branch | Branch the PR comes from |
| Labels | Labels applied to the PR |
| Is draft | Whether the PR is in draft state |
| Is merged | Whether the PR has been merged |

Each filter pairs a field with an operator: equals, contains, starts with, is one of, is not one of, or matches regex.

The `matches regex` operator tests the entire field value, not a substring within it. To match any title containing `hotfix`, write `.*hotfix.*`. Without the surrounding `.*`, the filter matches only a title that is exactly `hotfix` with nothing before or after. For literal substring matching without regex syntax, use the `contains` operator instead.

A few example filter combinations:

* **Auth module review**: base branch `main`, head branch contains `auth-provider`. Sends any PR that touches authentication to a focused reviewer.
* **Ready-for-review only**: is draft is `false`. Skips drafts so the task only runs when the PR is ready for review.
* **Label-gated backport**: labels include `needs-backport`. Triggers a port-to-another-branch task only when a maintainer tags the PR.

## Manage scheduled tasks

Click a scheduled task in the list to open its detail page. The detail page shows the task's repositories, connectors, prompt, schedule, API tokens, GitHub triggers, and a list of past runs.

### View and interact with runs

Click any run to open it as a full session. From there you can see what Claude did, review changes, create a pull request, or continue the conversation. To rename, archive, or delete the run's session, use the **⋯** menu next to the session title.

Under **History** on the task's detail page, each finished run's row ends with **Error** if the run failed, **Cancelled** if it was cancelled, and neither word if it succeeded. The **Status** filter names the same three outcomes **Failed**, **Cancelled**, and **Succeeded**. These outcomes say how the session ended, not whether Claude completed the work your prompt describes, so open the run and read its transcript to see what happened.

* **Succeeded**: the session ended without Claude Code reporting a failure. Blocked network requests, missing connector tools, and work Claude couldn't complete appear in the transcript rather than on the row
* **Failed**: the session didn't finish normally. For example, it stopped unexpectedly, ended on an error, or was archived before the run started
* **Cancelled**: the run didn't fail, and its session was archived. If you archive the session of a run that succeeded, the run changes to **Cancelled**. Nothing in the task needs to change

If a warning appears under **History**, see Warnings under History.

### Edit and control scheduled tasks

From the detail page you can:

* Click **Run now** to start a run immediately without waiting for the next scheduled time.
* Use the on/off switch at the top of the page to pause or resume the schedule. Paused tasks keep their configuration but don't run until you turn them back on.
* Open the menu next to the task's name and select **Edit** to change the name, prompt, repositories, environment, connectors, or any of the task's triggers. The **Edit scheduled task** dialog opens with the same layout as the creation dialog (section: Create from the web). To add a trigger, click **+** in the **Trigger** row. Click **Save changes** to apply your edits. API token actions take effect immediately, without **Save changes**.
* Open the same menu and select **Delete** to delete the task.

If a scheduled task turns itself off, such as after a one-off run (section: Schedule a one-off run), and stays off for 30 days, the task may be deleted automatically.

### Manage scheduled tasks from the CLI

Run `/schedule list` to see your scheduled tasks, `/schedule update` to change one, or `/schedule run` to start one immediately.

You can also ask about a scheduled task's run history, for example `/schedule why did my nightly review do nothing this morning?`. Claude lists the task's recent runs with their status and a link to open each run on the web (section: View and interact with runs). It also reads a run's log to explain what happened, including tool errors, permission denials, and the final result. Requires Claude Code v2.1.227 or later.

### Repositories and branch permissions

Scheduled tasks need GitHub access to clone repositories. When you create a scheduled task from the CLI with `/schedule`, Claude checks whether your account has GitHub access for the repository you ran it from. If it doesn't, Claude adds a setup note naming how to grant it.

> [!NOTE]
>
> See [GitHub authentication options](/docs/en/claude-code-on-the-web) for the two ways to grant access. On Team and Enterprise plans, an [Owner](/docs/en/server-managed-settings) of your Claude organization has to turn on each method before you can use it; see [Connect GitHub](/docs/en/web-quickstart).

If your GitHub connection is missing or expired when a run is due, the scheduled task skips runs until you reconnect, for up to 72 hours. Reconnect GitHub within that window and the task resumes on its own. After 72 hours without a connection, the task turns off, and you turn it back on after reconnecting GitHub.

Each repository you add is cloned on every run. Claude starts from the repository's default branch unless your prompt specifies otherwise. If a GitHub pull request event (section: Add a GitHub trigger) triggers the run and the pull request's repository is the task's first repository, that repository starts from the pull request's head commit instead.

Claude pushes its work to a branch prefixed with `claude/` unless your prompt directs it to push to another branch. To control which branches a run can push to, use branch protection rules or rulesets on GitHub. For runs on Anthropic-managed infrastructure, and for self-hosted runs that push through [Anthropic's git proxy](/docs/en/self-hosted-environments-deploy), GitHub applies them to the GitHub access you connected, so a rule that access can bypass doesn't block a run's push. A self-hosted run that pushes with the git credentials your deployment provides is checked against those instead. See [Configure git](/docs/en/self-hosted-environments-deploy).

### Connectors

Scheduled tasks can use your connected MCP connectors to read from and write to external services during each run. For example, a task that triages support requests might read from a Slack channel and create issues in Linear.

Connectors are the [claude.ai integrations](/docs/en/mcp) on your account. MCP servers you added locally in the CLI with `claude mcp add` are stored on your machine rather than your claude.ai account, so they do not appear in the connectors list. To use one of those servers in a scheduled task, add it as a connector or declare it in the repository:

* **As a connector**: add it as a connector at [claude.ai/customize/connectors](https://claude.ai/customize/connectors)
* **In the repository**: for a scheduled task with one repository, you can instead declare the server in a committed [`.mcp.json`](/docs/en/mcp), unless the task runs as threads in a [project](/docs/en/claude-projects). If it does, add the server as a connector.

When you create a scheduled task, all of your currently connected connectors are included by default. Remove any that aren't needed to limit which tools Claude has access to during the run. You can also add connectors directly from the task's creation or edit dialog.

To manage or add connectors outside of that dialog, visit [claude.ai/customize/connectors](https://claude.ai/customize/connectors) or use `/schedule update` in the CLI.

### Permission prompts during a run

> [!NOTE]
>
> For a task that runs in your organization's self-hosted environment, see [Permissions and tool approval](/docs/en/self-hosted-environments-configuration).

When a run starts a new session on Anthropic's cloud, that session begins in [auto mode](/docs/en/permission-modes) unless auto mode is unavailable. In auto mode, a classifier model allows or blocks actions that would otherwise wait for your approval.

A run can still stop and wait for you to answer a permission prompt, for example:

* **Actions that prompt even in auto mode**: for example, an action that matches an [ask rule](/docs/en/permissions). See [How auto mode evaluates actions](/docs/en/permission-modes)
* **Repeated blocks**: once blocks reach auto mode's [repeated-block thresholds](/docs/en/permission-modes), a permission prompt can appear in the run's session

If auto mode is unavailable, such as when your organization turned it off or the task's model doesn't support it, the run keeps the permission mode it launched in. To answer a waiting prompt, open the run from the task's detail page (section: View and interact with runs).

> [!NOTE]
>
> If your organization [set a connector tool to `ask`](/docs/en/mcp), a scheduled task can run without that tool instead of waiting for your approval. If the task needs the tool, ask an [Owner](/docs/en/server-managed-settings) to remove the `ask` restriction.

In a [project](/docs/en/claude-projects), a run can continue a thread rather than start a new session. That run keeps whatever permission mode the thread is in at the time. To answer a permission prompt waiting in that thread, see [Unblock a thread waiting on approval](/docs/en/claude-projects).

### When a run publishes an artifact without asking

During a run in auto mode (section: Permission prompts during a run), Claude publishes an [artifact](/docs/en/artifacts) without asking you once the classifier allows the publish. You're still asked first when, for example, the publish matches an [ask rule](/docs/en/permissions). A new artifact is visible only to you until you [share it](/docs/en/artifacts). The Accept edits rules (section: Artifacts in Accept edits mode) that follow don't apply in auto mode.

To keep a page current with a scheduled task, give the task an artifact you already published. If a run doesn't update the artifact, open the run from the task's detail page (section: View and interact with runs) to answer a permission prompt or see what Claude couldn't change.

#### Artifacts in Accept edits mode

When a scheduled task's schedule or **Run now** starts a run, Claude can publish a new [artifact](/docs/en/artifacts) without asking. The new artifact is visible only to you until you [share it](/docs/en/artifacts). If the publish declares runtime capabilities for the page, such as [connector calls](/docs/en/artifacts) or [file downloads](/docs/en/artifacts), Claude either asks first or can't add those capabilities.

In those runs, Claude can republish an existing artifact without asking when all of these are true:

* You can edit the artifact and it belongs to your own organization
* If the publish carries more than the page, such as supporting files, you own the artifact
* The artifact isn't shared publicly
* If the artifact is shared with specific people or your organization, its viewers don't automatically see each new version
* The publish doesn't force over a newer version
* The publish doesn't declare runtime capabilities for the page
* The existing page holds no grant that reaches beyond the page, such as [connector calls](/docs/en/artifacts)

In other cases, including a run that an API or GitHub trigger starts, Claude either asks first or can't make the change.

### Environments and network access

Each scheduled task uses a [cloud environment](/docs/en/cloud-environments) that controls network access, environment variables, and setup scripts. The task inherits the environment's network policy on every run.

> [!NOTE]
>
> If your organization has the unified HIPAA configuration applied, the default allowlist and the steps in this section don't apply. Follow [Network access with the unified HIPAA configuration](/docs/en/cloud-environments). A run that starts a new session uses the change you make there.

The **Default** environment uses **Limited** access with **Allow package managers** checked, so its runs reach the [default allowlist](/docs/en/cloud-environments). A request to a blocked host fails with [an error such as a `403` or `ENOTFOUND`](/docs/en/errors).

To allow additional domains on one of your own environments, follow these steps. An [organization-shared environment](/docs/en/cloud-environments) opens read-only here, so an Owner changes its network access from the **Cloud environments** page in [admin settings](https://claude.ai/admin-settings) instead.

**1. Open the task for editing**

Go to [claude.ai/code/routines](https://claude.ai/code/routines), click the scheduled task, then open the menu next to its name and select **Edit**. The **Edit scheduled task** dialog opens.

**2. Open the environment selector**

Find **Cloud environment** below **Trigger**, or under **Advanced settings > General** if it isn't there. Click the cloud icon showing your environment's name, such as **Default**.

**3. Open the environment settings**

Hover over the environment in the list and click the settings icon that appears on the right.

**4. Add the domains**

In the **Edit cloud environment** dialog, select **Limited** under **Network access** and enter your domains in **Allowed domains**. Check **Allow package managers** to allow the [default allowlist](/docs/en/cloud-environments) alongside your own domains. Select **Full** instead for unrestricted access.

**5. Save**

Click **Save changes** in the **Edit cloud environment** dialog, then close the **Edit scheduled task** dialog behind it. The new policy applies from the next run.

See [Network access](/docs/en/cloud-environments) for details on access levels and the default allowlist.

## Usage and limits

Scheduled tasks draw down subscription usage the same way interactive sessions do. See your current consumption at [claude.ai/settings/usage](https://claude.ai/settings/usage).

Separately from subscription usage, each way of starting a run has an hourly limit:

| Action | Limit | Counted for | Over the limit |
| :- | :- | :- | :- |
| Scheduled runs, including one-off runs | 100 per hour | Your account | The run waits until the limit resets |
| **Run now**, API fires, and setting a one-off task to run again | 30 per hour | Each scheduled task, one count shared by all three | The action fails until the limit resets |
| **Run now** and setting a one-off task to run again | 100 per hour | Your account | Same |
| API fires | 100 per hour | Your account, counted separately from **Run now** | Same |
| GitHub events | See Add a GitHub trigger | | |

None of these hourly limits has overage.

When a scheduled task hits your subscription usage limit, organizations with usage credits turned on can keep running scheduled tasks on metered overage. Without usage credits, additional runs are rejected until your usage window resets. Turn on usage credits at [claude.ai/settings/usage](https://claude.ai/settings/usage). On Team and Enterprise plans, an admin turns them on for the organization at [claude.ai/admin-settings/usage](https://claude.ai/admin-settings/usage).

While your subscription is paused, your scheduled tasks are put on hold and don't run. Once your subscription is active again, turn them back on.

## Where the name routines still appears

Scheduled tasks were previously called routines, and these places keep the earlier name:

* **Desktop app with a [third-party provider](/docs/en/third-party-integrations)**: in some versions, the **Routines** sidebar entry, the **New routine** button, and other labels
* **Web address**: `claude.ai/code/routines`
* **CLI**: the `/routines` alias for `/schedule`
* **API**: the `/fire` endpoint path, its beta header, its response `type`, the `<routine-fire-payload>` tag, and the [Trigger a routine through the API](https://platform.claude.com/docs/en/api/claude-code/routines-fire) reference page

## Troubleshooting

### `/schedule` returns "Unknown command"

If you submit `/schedule` when one of its requirements isn't met, you see `Unknown command: /schedule` or a message that says why the command is unavailable.

The cause is usually one of the following:

* You are authenticated with a Console API key, an [Anthropic profile or federation credential](/docs/en/authentication), or a cloud provider such as Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry. `/schedule` requires a claude.ai subscription login. With a Console API key or a profile, and feature-flag fetching enabled, submitting `/schedule` shows `/schedule is available with Claude for Enterprise — ask your admin about migrating from API-key access`.

  If `ANTHROPIC_API_KEY` or `ANTHROPIC_AUTH_TOKEN` is set in your shell, or `apiKeyHelper` is set in `settings.json`, remove it, since it takes precedence over a claude.ai login. If you use a profile or federation credential, switch that off as well
* You are fully signed out, with no API key or other credential. With feature-flag fetching enabled, submitting `/schedule` shows `/schedule requires a claude.ai subscription. Run /login to sign in with your claude.ai account.` Before v2.1.268, a signed-out session showed the same Claude for Enterprise message as a Console API key
* You are inside a cloud session, where submitting `/schedule` answers that the command isn't available in that environment. Manage scheduled tasks from the [web UI](https://claude.ai/code/routines) instead
* Your organization's policy disables [cloud sessions](/docs/en/claude-code-on-the-web), which `/schedule` requires. In this case, submitting `/schedule` answers [`Cloud sessions are disabled by your organization's policy`](/docs/en/errors) instead. Before v2.1.268, it returned `Unknown command: /schedule`
* An Owner turned off scheduled tasks for your Team or Enterprise organization. Before v2.1.227, the command still appeared in this case, and claude.ai rejected the task when Claude tried to create or run it
* Your Enterprise organization manages your access with [custom roles](https://support.claude.com/en/articles/13930452), and none of your roles includes the scheduled tasks permission under **Remote sessions**. Ask an Owner to add it to one of your roles

If the cause is your CLI sign-in or being inside a cloud session, you can still create and manage scheduled tasks at [claude.ai/code/routines](https://claude.ai/code/routines). You need a Pro, Max, Ultra, Team, or Enterprise account there, and your organization's settings and roles must allow it.

### Scheduled tasks are off for your organization

Cloud scheduled tasks are off for your organization, and you can't change that from your local configuration. Ask your Team or Enterprise Owner whether they can turn on the **Scheduled tasks** toggle at [**Organization settings > Capabilities > Remote sessions**](https://claude.ai/admin-settings/capabilities).

### A scheduled task turned off with a usage credits notice

If a task's model [requires usage credits](/docs/en/model-config) on your plan, claude.ai can skip the next run and turn the task off. On the task's detail page (section: Edit and control scheduled tasks), turn the task back on to use usage credits, or change its model before you turn it on.

### Warnings under History

The following table gives the next step for warnings under **History** that begin with "The last run" or "This didn't run". The warning clears once a later run starts.

| Warning | What to do |
| :- | :- |
| "This didn't run" followed by the run's time, then "You were at the limit for tasks Claude can work on at the same time." or "Your organization was at its limit for tasks Claude can work on at the same time." | The task needs no change. Click **Run now** later, or wait for the next run |
| "The last run didn't start because its environment couldn't be found or used." | On the task's detail page, open the menu next to its name, select **Edit**, and find the cloud environment selector (section: Environments and network access). If it reads **Unavailable environment**, that environment was archived or is no longer available to your account, so choose another one there and save your changes. Otherwise, retry with **Run now** on the detail page, or pick another environment in the selector and save your changes |
| "The last run was blocked because it couldn't access something it needs, or your organization's policy doesn't allow it." | Check that your GitHub access (section: Repositories and branch permissions) covers the task's repositories. If it does, ask an [Owner](/docs/en/server-managed-settings) of your Claude organization whether a policy blocks the task |
| "The last run didn't start because of a problem that's usually temporary." | Click **Run now** to try again, or wait for the next run |
| "The last run didn't start because its repository or branch wasn't available." | Check on GitHub that each repository in the task has the branch the run starts from (section: Repositories and branch permissions). Also check that your GitHub access (section: Repositories and branch permissions) covers each repository, and reconnect GitHub if your connection expired |
| "The last run didn't start because some of its settings weren't accepted." | On the task's detail page, open the menu next to its name and select **Edit**. The dialog doesn't mark which setting wasn't accepted, so check each one there, including the task's name, prompt, model, repositories, environment, connectors, and triggers |
| "The last run stopped because a usage limit was reached." | For when the task's runs can start again after a usage limit, see Usage and limits |
| "The last run failed." | Click **Run now** to try again, or wait for the next run. The failed run has no session to open |

## Related resources

* [`/loop` and in-session scheduling](/docs/en/scheduled-tasks): schedule local tasks within an open CLI session
* [Desktop scheduled tasks](/docs/en/desktop-scheduled-tasks): local scheduled tasks that run on your machine with access to local files
* [Cloud environments](/docs/en/cloud-environments): configure network access, environment variables, and setup scripts for cloud sessions
* [Projects](/docs/en/claude-projects): ongoing work Claude coordinates across parallel cloud sessions; scheduled tasks created from a project appear in its **Scheduled tasks** view
* [MCP connectors](/docs/en/mcp): connect external services like Slack, Linear, and Google Drive
* [GitHub Actions](/docs/en/github-actions): run Claude in your CI pipeline on repository events


Source: https://code.claude.com/docs/en/desktop-quickstart

# Get started with the desktop app

> Install the Claude desktop app, open the Code tab, and start your first Claude Code session on a project folder on your computer.

The desktop app gives you Claude Code with a graphical interface. You can ask Claude to work on the code in a folder on your computer, then review the changes yourself, without using a terminal.

Claude Code is in the **Code** tab at the top of the app's sidebar. This page walks through installing the app and starting your first session there. You need a [Pro, Max, Ultra, Team, or Enterprise subscription](https://claude.com/pricing) to follow along.

> [card] [Download for macOS](https://claude.ai/claude-code/desktop-download?platform=mac)
>
> Universal build for Intel and Apple Silicon

> [card] [Download for Windows](https://claude.ai/claude-code/desktop-download?platform=win)
>
> For x64 processors, and ARM64 on Windows 11

> [card] [Get Claude for Linux (beta)](/docs/en/desktop-linux)
>
> apt or .deb for Ubuntu and Debian

To install on Windows 10 with an ARM64 processor, download the [ARM64 installer](https://claude.ai/claude-code/desktop-download?platform=win-arm64). On Linux, install with apt; see [Claude Desktop on Linux](/docs/en/desktop-linux).

> [!NOTE]
>
> These cases are covered on other pages:
>
> * **Already set up**: see [Use Claude Code Desktop](/docs/en/desktop) for everything the Code tab can do
> * **Want `claude` in your terminal**: [install the CLI](/docs/en/quickstart) separately
> * **Using an Anthropic Console API key or a third-party provider**: see [the exception for the desktop app](/docs/en/feature-availability) in features that require a Claude subscription
> * **Using chat or Cowork**: see the [Claude Help Center](https://support.claude.com/)
> * **Need more on installing or deploying the desktop app**: see the [Claude Desktop support articles](https://support.claude.com/en/collections/16163169-claude-desktop)

## Install

**1. Install and sign in**

On macOS and Windows, download the installer from the links above and run it. On Linux, follow the install steps in [Claude Desktop on Linux](/docs/en/desktop-linux). Launch Claude from your Applications folder on macOS, the Start menu on Windows, or your application launcher on Linux, then sign in with your Anthropic account.

**2. Open the Code tab**

Click the **Code** tab at the top of the sidebar. If the tabs show only icons, hover over one to see its name. If a prompt or an error appears after you click **Code**, follow the matching fix:

* **Prompt to upgrade**: you need to [subscribe to a paid plan](https://claude.com/pricing) first
* **Prompt to sign in online**: complete the sign-in and restart the app
* **403 error**: see [authentication troubleshooting](/docs/en/desktop)

The desktop app includes Claude Code, so you don't need to install Node.js or the CLI to use the Code tab.

## Start your first session

With the Code tab open, choose a project and give Claude something to do. If the prompt box is in the middle of the window, see [where to choose a folder](/docs/en/desktop).

**1. Choose an environment and folder**

In the [row under the prompt box](/docs/en/desktop), click the first control, the environment selector, and select the top entry in the **Local** group. Then click the project folder control beside the environment selector, select **Open folder…**, and choose your project's directory.

If a new session shows the environment above your prompt box instead of under it, you have the earlier layout. See [Check which layout you have](/docs/en/desktop).

> [!TIP]
>
> Start with a small project you know well. It's the fastest way to see what Claude Code can do.

You can also select:

* **Cloud**: Run sessions in the cloud that continue even if you close the app. See [Use Claude Code in the cloud](/docs/en/claude-code-on-the-web) for how cloud sessions work.
* **SSH**: Connect to a remote machine over SSH, such as your own servers, cloud VMs, or dev containers. [Add a connection](/docs/en/desktop-ssh) first. Desktop installs Claude Code on the remote machine automatically the first time you connect. A running task can [keep going while Desktop is disconnected](/docs/en/desktop-ssh), but with a Claude account it can stop when its sign-in expires.
* **WSL** (Windows): Run the session inside a [WSL 2 distribution](/docs/en/desktop-wsl); Claude Code, tools, and git execute on the Linux side with native paths.

**2. Choose a model**

Select a model from the model picker toward the right end of the row under the prompt box. See [models](/docs/en/model-config) for a comparison of the available models. You can change the model later from the model picker.

**3. Tell Claude what to do**

Type what you want Claude to do:

* `Find a TODO comment and fix it`
* `Add tests for the main function`
* `Create a CLAUDE.md with instructions for this codebase`

A [session](/docs/en/desktop) is a conversation with Claude about your code.

**4. Review and accept changes**

Check your [permission mode](/docs/en/desktop) in the row under the prompt box to see whether Claude waits for your approval:

* **Auto or Accept edits**: Claude applies its file changes, and an indicator such as `+12 -1` appears so you can review them in the [diff view](/docs/en/desktop)
* **Manual**: Claude proposes each change and waits for your approval before applying it

In Manual mode, you'll see:

1. A diff showing exactly what will change
2. Buttons to approve or decline each change
3. Real-time updates as Claude works through your request

## Now what?

You've made your first edit. For the full reference on everything Desktop can do, see [Use Claude Code Desktop](/docs/en/desktop). Here are some things to try next.

**Interrupt and steer.** You can redirect Claude at any point. Click the stop button to interrupt immediately, or type a correction and press **Enter** to send it without stopping the running action.

**Give Claude more context.** Type `@filename` in the prompt box to pull a specific file into the conversation. The more context Claude has, the better the results. See [Add files and context](/docs/en/desktop).

**Use skills for repeatable tasks.** Type `/` or click **+** → **Slash commands** to browse [built-in commands](/docs/en/commands), [custom skills](/docs/en/skills), and plugin skills. Skills are reusable prompts you can invoke whenever you need them, like code review checklists or deployment steps.

**Review changes before committing.** After Claude edits files, a `+12 -1` indicator appears. Click it to open the [diff view](/docs/en/desktop), review modifications file by file, and comment on specific lines. Claude reads your comments and revises. To have Claude review the changes itself, enter [`/code-review`](/docs/en/desktop) in the prompt box.

**Adjust how much control you have.** Your [permission mode](/docs/en/desktop) sets how much Claude can do without asking for approval:

* **Auto**: a classifier reviews actions in the background and blocks the risky ones instead of asking you.
* **Manual**: Claude asks before editing files or running commands.
* **Accept edits**: Claude auto-accepts file edits for faster iteration.
* **Plan**: Claude proposes an approach before starting the work, which is useful before a large refactor.

**Add plugins for more capabilities.** Install [plugins](/docs/en/desktop) that add skills, agents, MCP servers, and more.

**Arrange your workspace.** Drag the chat, diff, terminal, file, and browser panes into whatever layout you want. Open the terminal with **Ctrl+\`** to run commands alongside your session, or click a file path to open it. See [Arrange your workspace](/docs/en/desktop).

**Preview your app.** When you run your dev server in the desktop, your app opens in the Browser pane, which can also [open external sites](/docs/en/desktop). Claude can view the running app, test endpoints, inspect logs, and iterate on what it sees. See [Preview your app](/docs/en/desktop).

**Track your pull request.** After opening a PR, Claude Code monitors CI check results and can automatically fix failures. See [Monitor pull request status](/docs/en/desktop).

**Put Claude on a schedule.** Set up [scheduled tasks](/docs/en/desktop-scheduled-tasks) to run Claude automatically on a recurring basis: a daily code review every morning, a weekly dependency audit, or a briefing that pulls from your connected tools.

**Scale up when you're ready.** Open [parallel sessions](/docs/en/desktop) from the sidebar to work on multiple tasks at once, optionally each in its own Git worktree, and open the [tasks pane](/docs/en/desktop) to watch the subagents and background commands a session has running. Open a [side chat](/docs/en/desktop) to ask a question without derailing the main thread. Send [long-running work to the cloud](/docs/en/desktop) so it continues even if you close the app, or [move a session you already started to the cloud](/docs/en/desktop) if a task takes longer than expected. [Connect external tools](/docs/en/desktop) like GitHub, Slack, and Linear to bring your workflow together.

## What's next

* [Use Claude Code Desktop](/docs/en/desktop): permission modes, parallel sessions, diff view, connectors, and enterprise configuration
* [Coming from the CLI?](/docs/en/desktop): run Desktop and the CLI on the same project, and compare features, flag equivalents, and what's not available in Desktop
* [Troubleshooting](/docs/en/desktop): solutions to common errors and setup issues
* [Best practices](/docs/en/best-practices): tips for writing effective prompts and getting the most out of Claude Code
* [Common workflows](/docs/en/common-workflows): tutorials for debugging, refactoring, testing, and more


Source: https://code.claude.com/docs/en/desktop

# Desktop application

> Reference for the Code tab in Claude Desktop: parallel sessions, diff review, app previews, computer use, connectors, and enterprise configuration.

In the Claude Desktop app, Claude Code is the **Code** tab. The app also has chat and [Cowork](https://claude.com/product/cowork), which handles longer agentic work. This page is the reference for the Code tab.

> [card] [Download for macOS](https://claude.ai/claude-code/desktop-download?platform=mac)
>
> Universal build for Intel and Apple Silicon

> [card] [Download for Windows](https://claude.ai/claude-code/desktop-download?platform=win)
>
> For x64 processors, and ARM64 on Windows 11

> [card] [Get Claude for Linux (beta)](/docs/en/desktop-linux)
>
> apt or .deb for Ubuntu and Debian

To install on Windows 10 with an ARM64 processor, download the [ARM64 installer](https://claude.ai/claude-code/desktop-download?platform=win-arm64). On Linux, install with apt; see [Claude Desktop on Linux](/docs/en/desktop-linux).

After installing, launch Claude, sign in, and click the **Code** tab. For a walkthrough of your first session, see the [Get started guide](/docs/en/desktop-quickstart).

In the Code tab, each conversation is a **session** with its own chat history. The sidebar lists your sessions and lets you run several in parallel. Within a session you can:

* Review and comment on diffs (section: Review changes with diff view), then watch the resulting PR through CI (section: Monitor pull request status)
* Preview your running app (section: Preview your app) in the Browser pane while Claude verifies its own changes, and open external sites (section: Browse external sites) alongside it
* Watch Claude [run and test your iOS app](/docs/en/desktop-ios-simulator) in the iOS Simulator pane
* Arrange panes (section: Arrange your workspace) for the chat, diff, browser, terminal, and file editor side by side
* Ask a side question (section: Ask a side question without derailing the session) that uses the session's context without derailing it
* Let Claude check on, message, or archive your other sessions (section: Work across sessions)
* Connect external tools like GitHub, Slack, and Linear
* Let Claude open apps and control your screen (section: Let Claude use your computer)
* Run on your machine, in the cloud (section: Run long-running tasks in the cloud), or over SSH (section: SSH sessions)

For [scheduled recurring work](/docs/en/desktop-scheduled-tasks), keyboard shortcuts, or [sending tasks from your phone](/docs/en/mobile), see the linked pages and sections. If you already use the terminal-based CLI, see the CLI comparison (section: Coming from the CLI?) for what carries over.

## Start a session

Before you send your first message, choose the environment, project folder, and model in the row under the prompt box, and choose a permission mode:

* **Environment**: use the environment selector to choose where Claude runs. See environment configuration.
  * If a new session shows the environment above the prompt box instead of under it, follow the earlier layout's steps (section: Check which layout you have).
  * If the prompt box is in the middle of the window, follow the centered prompt box steps (section: Start a session from a centered prompt box).
* **Project folder**: click the project folder control, next to the environment selector, to choose the folder Claude works in.
  * **Cloud session**: select repositories (section: Run long-running tasks in the cloud) instead of a folder
  * **Saved local or SSH environment (section: Create a saved environment)**: the environment already has its folders. To change the folders, edit the environment (section: Use, edit, or remove a saved environment).
* **Permission mode**: use the mode selector (section: Choose a permission mode) in the row, or the **Permission mode** option in the prompt box's **+** menu, to choose how much autonomy Claude has. You can change the permission mode during the session.
* **Model**: pick a [model](/docs/en/model-config) from the model picker toward the right end of the row. You can change the model during the session.

Type your task and press **Enter** to start.

### Start a session from a centered prompt box

If a new session shows the prompt box in the middle of the window, choose your folder and where Claude runs with the menus under the prompt box:

* **Project folder**: open the folder menu, the first control, then select a recent folder or the **Open a folder** option. Repositories for cloud sessions are in the **Repositories** submenu, and saved environments are in the **Environments** submenu.
* **Where Claude runs**: open the **Runs on** menu, the second control, then select **Local** or **Cloud**.
  * SSH connections and WSL distributions are in the **Other machines** submenu.
  * If you selected one folder and it's a local Git repository, the **Branch** option and **Worktree** switch are at the bottom of the **Runs on** menu.
* **Hidden Runs on menu**: to bring it back, open the folder menu and switch away from the environment you selected:
  * **On your computer or in the cloud**: select **Open a folder** and choose a folder
  * **On an SSH machine or WSL distribution**: select its name under **Environments > Other machines**

## Work with code

Give Claude the right context, control how much it does on its own, and review what it changed.

### Use the prompt box

Type what you want Claude to do and press **Enter** to send. Claude reads your project files, makes changes, and runs commands based on your permission mode (section: Choose a permission mode). You can redirect Claude at any point: click the stop button to interrupt immediately, or type a correction and press **Enter** to send it without stopping the running action. Claude reads the correction as soon as the current action completes and adjusts before its next step.

Click the **+** button next to the prompt box for file attachments, skills (section: Use skills), connectors (section: Connect external tools), and plugins (section: Install plugins).

### Talk to Claude in a voice call

To start a voice call, click the **Talk to Claude** button if you see it in the prompt box. Claude answers out loud and passes your requests to the session. Answer permission prompts and plan approvals on screen. To hang up, click **End call**.

The **Talk to Claude** button has this icon:

Voice calls are in public beta on Pro, Max, Ultra, and Team plans. If you see the same button in a cloud session at [claude.ai/code](https://claude.ai/code), it starts a call there too.

### Accept a suggested prompt

After Claude replies, the Code tab can show a suggested next prompt as gray text in the empty prompt box. Claude Code [generates each suggestion](/docs/en/interactive-mode) from your conversation with a short background request that counts toward your plan's usage limits or your API costs.

* **Use the suggestion**: press **Tab** or **Right arrow** to place it in the prompt box, edit it if you want, then press **Enter** to send it. Pressing **Enter** before you accept the suggestion doesn't send it.
* **Write your own prompt**: start typing. The suggestion shows only while the prompt box is empty and has no attached files.

Turn off **Prompt suggestions** in **Settings > Code** or **Settings > Claude Code** to stop suggestions. Each session stops showing them the next time it starts or resumes.

### Add files and context to prompts

To give Claude a file, @mention it or attach it in the prompt box:

* **@mention files**: type `@` followed by a filename to add a file to the conversation context.
  * **In a cloud session**: `@` can list files only after you send your first message. If `@` lists none, send your first message without the file, then @mention the file in your next message.
* **Attach files**: attach images, PDFs, and other files to your prompt from the **+** button next to the prompt box, or drag and drop files directly into the prompt. This is useful for sharing screenshots of bugs, design mockups, or reference documents.
  * **In a [WSL session](/docs/en/desktop-wsl)**: if the **+** menu shows **Add image** instead of **Add files or photos**, you can attach only images. To give Claude any other file from the session's folder, @mention it.

### Choose a permission mode

Permission modes control whether Claude asks before editing files, running commands, or both. To approve changes yourself, switch to Manual.

You can switch permission modes from whichever of these controls you see:

* The mode selector in the row under the prompt box
* The **Permission mode** option in the prompt box's **+** menu

To set a default permission mode for new local sessions, add `permissions.defaultMode` to your [settings file](/docs/en/settings).

A mode you pick in a local session is remembered per folder and outranks a `defaultMode` in the project's `.claude/` settings. A new local session can still start in a `defaultMode` from `~/.claude/settings.json` or managed settings, so check the permission mode before your first message. If you pick Plan, it applies to this session only.

| Mode | Settings key | Behavior |
| - | - | - |
| **Manual** | `default` | Claude asks before editing files or running commands. You see a diff and can accept or reject each change. |
| **Accept edits** | `acceptEdits` | Claude auto-accepts file edits and common filesystem commands like `mkdir`, `touch`, and `mv`, but outside a cloud session still asks before running other terminal commands that aren't read-only. Use this when you trust file changes and want faster iteration. |
| **Plan** | `plan` | Claude reads files and runs commands to explore, then proposes a plan before starting the work. Good for complex tasks where you want to review the approach first. |
| **Auto** | `auto` | Claude runs without routine permission prompts; before actions such as most shell commands and network requests run, a background classifier checks that they align with your request. If the **Auto** option is grayed out or missing in the mode selector, see Auto mode availability. |
| **Bypass permissions** | `bypassPermissions` | Claude skips most permission prompts. Checks can still stop [actions no mode auto-approves](/docs/en/permission-modes) and desktop actions such as deleting a session, though archiving one (section: Work across sessions) runs. Equivalent to `--dangerously-skip-permissions`. On Pro, Max, and Ultra plans, enable "Allow bypass permissions mode" in **Settings > Code** or **Settings > Claude Code**. On Team and Enterprise plans, organization policy controls it. Only use this in sandboxed containers or VMs. |

The mode selector lists [`dontAsk` mode](/docs/en/permission-modes) for a new local, SSH, or WSL session when you set the `permissions.defaultMode` key to `dontAsk` in one of these places:

* [Server-managed settings](/docs/en/server-managed-settings)
* [Your computer's managed settings](/docs/en/managed-settings). On Windows, [keep WSL sessions on](/docs/en/admin-setup) before you add a managed settings file
* `~/.claude/settings.json`, for a local session

`dontAsk` requires Claude Desktop v18.57950.0 or later in a WSL session, and v5.11492.0 or later with a [third-party provider](/docs/en/third-party-integrations).

> [!TIP]
>
> Start complex tasks in Plan so Claude maps out an approach before making changes. Once you approve the plan, switch to Accept edits or Manual to execute it. See [plan mode](/docs/en/permission-modes) for more on this workflow.

Cloud sessions support Accept edits, Plan, and Auto. In Accept edits mode, Claude can run most shell commands and make most file edits in most cloud sessions without asking. Bypass permissions isn't available in cloud sessions, including sessions in a [self-hosted environment](/docs/en/self-hosted-environments).

Enterprise admins can restrict which permission modes are available. See enterprise configuration for details.

#### Auto mode availability

Auto mode is available to all users on the Anthropic API and requires Claude Opus 4.6 or later, Sonnet 4.6 or later, Haiku 5.5, or a [Fable model](/docs/en/model-config). Organization administrators can turn auto mode off with the `disableAutoMode` key in managed settings.

With a [third-party provider](/docs/en/third-party-integrations) such as Amazon Bedrock, Microsoft Foundry, or Google Cloud's Agent Platform, formerly Vertex AI, auto mode is available for the same models. On those providers, Opus 4.6 and Sonnet 4.6 also require Claude Desktop v6.28899.2 or later. If the **Auto** option is grayed out with `Not available for the selected model` while Opus 4.6 or Sonnet 4.6 is selected, check your version and update Desktop.

### Preview your app

Claude can start a dev server and open it in the Browser pane to verify its changes. This works for frontend web apps as well as backend servers: Claude can test API endpoints, view server logs, and iterate on issues it finds. You can ask Claude to preview at any time.

In a local session, click a link to an HTML, PDF, or video file in Claude's reply to open it in the Browser pane. In an SSH or WSL session, you can preview an HTML file (section: Preview HTML files in SSH and WSL sessions).

> [!NOTE]
>
> In an SSH session (section: SSH sessions), Claude doesn't have the Browser pane's tools, so it can't open your app in the pane or auto-verify (section: Auto-verify changes) its changes. The pane's **Dev servers** menu and your configured preview servers (section: Configure preview servers) aren't available either. To look at the app yourself, start its server on the remote machine, then [forward its port to your computer](/docs/en/desktop-ssh-troubleshooting).

If the Browser pane isn't open after Claude starts a server in a local session, click **Open** on the server's card in the chat.

From the Browser pane, you can:

* Interact with your running app directly in the Browser pane
* Watch Claude verify its own changes: it takes screenshots, inspects the DOM, clicks elements, fills forms, and fixes issues it finds
* Start or stop servers, or stop them all at once, from the **Dev servers** menu in the Browser pane's header
* Choose whether the Browser keeps cookies after you quit Desktop with **Keep cookies** in the Browser pane's **⋯** menu. In an SSH session, you lose them whichever option you choose.

Claude creates the initial server configuration based on your project. If your app uses a custom dev command, edit `.claude/launch.json` to match your setup. See Configure preview servers for the full reference.

To clear the Browser's saved data, select **Clear browsing data** in the Browser pane's **⋯** menu. To turn **Let Claude use the built-in browser** on or off, go to **Settings > Code** or **Settings > Claude Code**.

#### Preview HTML files in SSH and WSL sessions

In an SSH (section: SSH sessions) or [WSL](/docs/en/desktop-wsl) session, click a link to an HTML file in Claude's reply to preview the file in the Browser pane. If charts or tables in the preview stay empty, the notice above it tells you why:

* **The notice says that scripts don't run**: before Claude Desktop v4.23118.0, these previews didn't run scripts, so update Desktop and open the file again. If Desktop is up to date and the notice stays, restart Desktop. If it still stays, scripts may be off for your organization (section: Turn off scripts in SSH and WSL previews for your organization), so ask your administrator.
* **The notice says nothing about scripts**: for example, `Parts may be missing here`. Scripts written in the file run, but a chart that loads its library from the web stays empty. If the notice has an **Export** button, select it and open the saved file in your browser, where content from the web loads.

If you closed the notice, open the file again to bring it back.

#### Turn off scripts in SSH and WSL previews for your organization

To keep HTML previews in SSH and WSL sessions (section: Preview HTML files in SSH and WSL sessions) from running scripts in the Browser pane and the **Files** pane (section: Open and edit files), set the `disableRemotePreviewScripts` managed setting (section: Managed settings) to `true`. Users can still browse external sites. Requires Claude Desktop v5.1231.0 or later for the Browser pane, and v7.37095.0 or later for the file pane.

> [!NOTE]
>
> To stop scripts in the Browser pane's HTML previews on versions before v5.1231.0, update Desktop, or also set `disableBrowserExternalNavigation` to `true`. Users then can't browse external sites (section: Restrict external browsing for your organization) on any computer that receives `disableBrowserExternalNavigation`. Before you set `disableBrowserExternalNavigation`, check how it affects Cowork and chat (section: External browsing settings also apply to Cowork and chat). For the file pane, both keys require v7.37095.0 or later, so update Desktop.

Set each key in your [server-managed settings](/docs/en/server-managed-settings), or in a [Claude Code MDM policy or managed settings file](/docs/en/managed-settings) on the computer that runs Desktop. Desktop doesn't read these keys from the remote machine, the WSL distribution, a [`policyHelper`](/docs/en/settings-reference), or Desktop's own policies (section: Device management policies). With a [third-party provider](/docs/en/third-party-integrations), use the MDM policy or the file.

> [!WARNING]
>
> If the computer that runs Desktop receives no Claude Code managed settings yet, also set [`parentSettingsBehavior`](/docs/en/settings-reference) to `"merge"` in the managed settings that you create. Desktop passes its own policy to Claude Code, and without `"merge"`, Claude Code [ignores that policy](/docs/en/managed-settings) once the computer has managed settings. On Windows, if you create a managed settings file, users also lose WSL sessions until you [allow them](/docs/en/admin-setup).
>
> If the computer already receives Claude Code managed settings, add the setting to those, and leave `parentSettingsBehavior` as it is there. On a computer with more than one MDM policy or managed settings file, use the [highest-ranked one](/docs/en/managed-settings).

Then have users restart Desktop to make sure that the setting applies, and tell them what to expect:

* **SSH and WSL files they open in the Browser pane**: the preview doesn't run scripts, so charts and tables that scripts draw stay empty
* **Browser pane previews that are running scripts**: if Desktop picks up the setting before the restart, they close. Users see a message that starts `This preview closed because scripts are turned off for previews.`
* **SSH and WSL files they open in the file pane**: an HTML file shows as code in place of its preview. Users see `HTML preview isn’t available here, so this file is shown as code.`
* **Files they export**: if a user exports a file (section: Preview HTML files in SSH and WSL sessions) and opens it in a browser, its scripts run there, with or without this setting

##### Check a computer for scripts that still run

After the restart, open any HTML file (section: Preview HTML files in SSH and WSL sessions) from an SSH or WSL session on that computer, in the Browser pane. If the notice above the preview says nothing about scripts, scripts still run there. Check Desktop's version (section: Check your version), where you put the key, and that its value is the JSON Boolean `true`.

Then select **Files** (section: Arrange your workspace) and open the same file from the file tree. With scripts off, after a few seconds the pane offers no **Preview** (an eye icon) for the file. If the pane shows the page or still offers **Preview**, scripts still run there. Make the same checks; for the file pane, Desktop's version (section: Check your version) must be v7.37095.0 or later.

### Browse external sites

The Browser pane is a tabbed browser, so you can open documentation, issue trackers, or any other site next to your running app. To open the Browser, press **Cmd+Shift+B** on macOS or **Ctrl+Shift+B** on Windows, or select **Browser** (section: Arrange your workspace). You can sign in to sites in the pane, including popup sign-in flows such as Google OAuth.

The first time you click an external link in the chat, a dialog asks whether links open in the Browser pane or in your default browser. To change your choice later, use **Open links in built-in browser** in the Browser pane's **⋯** menu. If it isn't there, open **More settings** in that menu. **Cmd**-click on macOS or **Ctrl**-click on Windows opens a link in your default browser directly.

Claude can read and interact with external pages using the same tools it uses to verify your app (section: Preview your app), with two additional safety checks:

* When auto mode is available (section: Auto mode availability) for the session, its safety classifiers review Claude's write actions on external pages, such as typing. The review applies in every permission mode, though Claude Code v2.1.345 or later [can skip it in Bypass permissions mode](/docs/en/permission-modes). A flagged action is blocked, or needs your approval after [repeated blocks](/docs/en/permission-modes).
* A permission card can ask you to approve a new site before Claude uses it.

#### Approve Claude's actions on a site

Outside Auto and Bypass permissions modes, a permission card appears before Claude uses an external site you haven't approved. Choose the **Deny** option or an allow option. You see up to two of these on a card:

* **Allow once**: approves the page Claude is on or opening in a Browser pane tab, until the tab reloads or loads another page
* **Allow for this session**: approves that site in this session for up to 24 hours, ending sooner if you quit the app or archive the session
* **Always allow**: saves the approval for that site on your device, and you can revoke it in Settings

Each site needs its own approval. Your local dev servers and project files don't need approval.

On financial, high-risk, and internal company sites, Claude might ask for your approval even in Auto and Bypass permissions modes, sometimes for each action.

Even on an approved site, Claude won't purchase items, create accounts, or bypass CAPTCHAs without your input. Browsing in the Browser pane uses the same safety model as the [Claude in Chrome extension](/docs/en/chrome). See [Using Claude in Chrome safely](https://support.claude.com/en/articles/12902428-using-claude-in-chrome-safely) for how Claude handles sensitive sites and risky actions.

#### Choose between the Browser and the Chrome extension

The Browser pane uses a browser profile separate from your personal browser. Use it for building and testing your app and for sites that don't need your identity. When you want Claude to act as you in your logged-in sessions, use the [Claude in Chrome extension](/docs/en/chrome) instead, which shares your browser's login state.

#### Restrict external browsing for your organization

The Browser follows the same [site allowlist and blocklist controls](https://support.claude.com/en/articles/13065128-claude-in-chrome-admin-controls) as the Claude in Chrome extension. If your organization already configured those lists for the extension, the Browser respects them automatically. Administrators can also turn off Claude's tools on external pages with the `browserExternalPageTools` managed setting (section: Managed settings). With tools disabled, users can still visit external sites; Claude's tools can't read or act on them.

To turn off external browsing entirely, set the `disableBrowserExternalNavigation` managed setting (section: Managed settings) to `true`. This blocks all external navigation in the Browser, including sites on your organization's allowlist. Localhost dev servers and file previews keep working, but HTML previews in SSH and WSL sessions (section: Turn off scripts in SSH and WSL previews for your organization) don't run scripts. Use `browserExternalPageTools` to let users keep browsing external sites without Claude's tools, and `disableBrowserExternalNavigation` to block external sites for both users and Claude.

#### External browsing settings also apply to Cowork and chat

If you set `browserExternalPageTools` or `disableBrowserExternalNavigation`, you also restrict the built-in browser in the Desktop app's [Cowork](https://claude.com/docs/cowork/overview) and chat, because it's the same browser as the Code tab's Browser pane.

Each setting restricts more in Cowork and chat than in the Code tab:

* **`browserExternalPageTools` set to `"disabled"`**: Claude's tools can't open, read, or act on pages in the built-in browser, including localhost pages. Users can still browse in it themselves.
* **`disableBrowserExternalNavigation` set to `true`**: the built-in browser is off for users and Claude, including for localhost pages

The [Claude in Chrome extension](/docs/en/chrome) stays on when you set either key. To restrict the extension, use the [Claude in Chrome admin controls](https://support.claude.com/en/articles/13065128-claude-in-chrome-admin-controls).

### Review changes with diff view

After Claude makes changes to your code, the diff view lets you review modifications file by file before creating a pull request. To open the diff view, click the line counts, such as `+12 -1`, in the **Changes** card of the session details panel (section: See session details), or select **Changes** (section: Arrange your workspace). A cloud session's diff against the base branch can [leave out changes that aren't pushed yet](/docs/en/claude-code-on-the-web).

To comment on specific lines, hover over a line and click the **+** that appears beside its line number to open a comment box. Type your feedback and press **Enter** to add the comment. After adding comments to multiple lines, submit all comments at once:

* **macOS**: press **Cmd+Enter**
* **Windows**: press **Ctrl+Enter**

Claude reads your comments and makes the requested changes, which appear as a new diff you can review.

### Review your code

To have Claude review your changes before you commit, enter `/code-review` in the prompt box (section: Use the prompt box). The findings arrive in the conversation when the review completes.

In local, SSH (section: SSH sessions), and [WSL](/docs/en/desktop-wsl) sessions, the findings appear as a **Code review** card, grouped by file. Use the card to act on them:

* Click **Walk through in changes** to open the diff view and step through the findings one at a time. A finding in the current diff appears at its line, where you can click **Fix this one** or dismiss it.
* Click **Apply fixes** to ask Claude to fix the findings that are still open.

In any session, you can also ask Claude in the prompt box to fix what the review found. For what `/code-review` looks for and the arguments it takes, see [Review locally with `/code-review`](/docs/en/code-review-local).

### Monitor pull request status

To have Claude fix failing checks, or to have GitHub merge the pull request, turn on **Auto-fix** or **Merge when ready**. After you open a pull request, it appears in the **Changes** card of the session details panel (section: See session details) with the status of its CI checks. Open the **⋯** menu beside its title:

* **Auto-fix**: in a local, SSH, or WSL session, Claude also addresses new review comments that someone other than you leaves. The comment's author has to have push access to the repository or be a GitHub App.
* **Merge when ready**: turns on GitHub's auto-merge for the PR. In a local, SSH, or WSL session, Desktop requests a squash merge unless the repository disallows squash merging or the base branch uses a merge queue.
  * **In SSH and WSL sessions**: you can turn on **Merge when ready** for pull requests on github.com that list your account as the author. For any other pull request, turn on auto-merge on GitHub.
  * **If the repository doesn't allow auto-merge**: **Merge when ready** doesn't turn on, so enable auto-merge in your [GitHub repository settings](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-auto-merge-for-pull-requests-in-your-repository) first
* **Earlier layout (section: Check which layout you have)**: once the session has a pull request, click **CI** on its status bar.

To archive the session automatically once the PR merges or closes, turn on auto-archive (section: Archive a session) in **Settings > Code** or **Settings > Claude Code**.

> [!NOTE]
>
> PR monitoring requires the [GitHub CLI (`gh`)](https://cli.github.com/) to be installed and authenticated on your machine.
>
> In an SSH session (section: SSH sessions), set up `git` and `gh` on the remote machine before you click **Create PR**, because Claude pushes the branch and runs `gh pr create` there. Then check there that `git push` works and that `gh auth status` reports that you are logged in.

## Arrange your workspace

The Code tab is built around panes you can arrange in any layout: chat, diff, browser, terminal, file, plan, tasks, and subagent, along with the [iOS Simulator](/docs/en/desktop-ios-simulator) on macOS. Drag a pane by its tab or the handle at its top to reposition it, or drag a pane edge to resize it. Press **Cmd+\\** on macOS or **Ctrl+\\** on Windows to close the focused pane.

To open another pane, hover over the icons at the top of the session to see each button's name, such as **Terminal** or **Show side panel**. Then follow the steps for the buttons you have:

* **Show side panel** or **Hide side panel**: show the panel if it's hidden, then pick a pane from the panel's list or **+** menu.
* **Terminal**, **Changes** for the diff view, **Browser**, and **Files**: click the pane's button. If you don't see the button, select the pane from **View options** or **More > View options** in the **⋯** menu after the session title.

To open **Background tasks** or **Plan** once the session has something to show in it, select it from the side panel or from **View options** or **More > View options**.

To work across screens, pop a pane such as the diff or terminal out into its own window, and dock it back when you're done. Claude keeps working in the main window.

> [!NOTE]
>
> The pane layout, terminal, file editor, and view modes in this section require Claude Desktop v1.2581.0 or later. Open **Claude > Check for Updates…** on macOS or **Help > Check for Updates…** on Windows to update. For a Microsoft Store install, update in the Store.

### See session details

The session details panel is a set of cards beside the chat that show where the session runs, what it changed, and what it's running. The panel appears after you start a session, while the chat is wide enough for it.

#### View or edit instructions and memory

In a local session, if the panel's **Environment** card shows **Instructions** and **Memory**, you can view and edit the folder's [`CLAUDE.md`](/docs/en/memory) and the [auto memory](/docs/en/memory) saved on your computer:

* **Requirements**: a Pro, Max, Ultra, Team, or Enterprise plan and Claude Desktop v18.19841.0 or later (section: Check your version)
* **Open them**: click **Instructions** or **Memory**, or open **Edit environment** (section: Use, edit, or remove a saved environment) for a saved local environment
* **Start from a draft**: if **Instructions** is empty, click **Draft for me** to have Claude suggest instructions from the folder's files

In an SSH or WSL session, if the **Environment** card shows **Instructions** and **Memory**, you can view both. If either is view-only, ask Claude to change it.

#### Hide or show the session details panel

To hide or show the panel, click **Hide session rail** or **Show session rail** in the session's title bar, or under **View options** in the bar's **⋯** menu. If the title bar shows an **Activity panel** button instead, click it. If you still don't see the panel, check which Code tab layout you have (section: Check which layout you have).

If the panel disappears when a mod's [backdrop](/docs/en/plugins/mods/interface) shows, click **Show session rail** or **Activity panel** to bring it back.

### Minimize a pane

To keep the Terminal, Browser, [iOS Simulator](/docs/en/desktop-ios-simulator), or a side chat (section: Ask a side question without derailing the session) in view at a small size, click **Minimize** in the pane's header. The button requires Claude Desktop v4.0.0 or later. With a [third-party provider](/docs/en/third-party-integrations) it requires v5.11492.0 or later, so check your version. In a cloud session, the Browser pane doesn't have the button.

The minimized pane appears in the session details panel (section: See session details) or floats in a corner of the chat:

* **In the panel**: the minimized pane sits below the panel's cards, where you can't move or resize it. To float it over the chat instead, hide the panel (section: Hide or show the session details panel).
* **In a corner of the chat**: hover over the minimized pane to show its header. Drag the header to move it to another corner. To resize it, drag the corner of the minimized pane nearest the center of the chat.

To get the full pane back, click **Expand** in the minimized pane's header. To close the minimized pane instead, click the close button beside **Expand**.

### Run commands in the terminal

The integrated terminal lets you run commands alongside your session without switching to another app. To open it, select **Terminal** (section: Arrange your workspace) or press **Ctrl+\`** on macOS or Windows. The terminal opens in your session's working directory, so commands like `npm test` or `git status` see the same files that Claude is editing.

To open a second terminal tab, click **+** above the terminal, then select **Terminal** if a menu opens.

The terminal is available in local and SSH (section: SSH sessions) sessions, but it can be unavailable in these cases:

* **Some WSL sessions**: see [If the terminal or connectors are unavailable](/docs/en/desktop-wsl)
* **Some SSH sessions on a Windows remote machine**: ask Claude to run your commands, or use `ssh` in your own terminal

### Open and edit files

To open a file Claude mentions, click its path in the chat.

To edit a file yourself, use the file pane (section: Arrange your workspace):

* **Local sessions**: you can edit files inside the session's working directory, except some view-only ones such as `.mcp.json` and `.claude/settings.json`. To change one, open it in another app (section: Open files in other apps).
* **SSH sessions on a Linux machine, and WSL sessions**: you can edit most text files too. Requires Claude Desktop v19.28495.1 or later.
* **If the file pane is view-only**: ask Claude to edit the file. View-only cases include cloud sessions, SSH sessions on a macOS or Windows machine, and SSH or WSL sessions with a [third-party provider](/docs/en/third-party-integrations).

#### Save edits in the file pane

By default, your edits in the file pane save on their own, so the pane shows no **Save** button. To save your edits yourself, uncheck **Auto save** in the pane's **⋯** menu. With **Auto save** off, click **Save** after you change a file to write your edits, or **Cancel** to revert them.

If the pane warns that the file changed on disk, choose in the warning whether to save your edits over that version or discard them.

### Open files in other apps

Right-click any file path in the chat, diff viewer, or file pane to open a context menu:

* **Attach as context**: add the file to your next prompt
* **Open in**: open the file in an installed editor such as VS Code, Cursor, or Zed
* **Show in Finder** on macOS, **Show in Explorer** on Windows: open the containing folder
* **Copy**: a submenu that copies the file's **Absolute path**, **Relative path**, or **Filename**

### Switch view modes

View modes control how much detail appears in the chat transcript. To switch view modes, open the **⋯** menu after the session title, select **Transcript view**, and pick a mode. If the menu shows **View options** instead, select it and pick a mode under **Transcript view**.

To cycle through the modes, press **Ctrl+O** on macOS or Windows. The Thinking mode appears in the menu only after Claude has produced thinking in the session you're viewing.

| Mode | What it shows |
| - | - |
| **Normal** | Tool calls collapsed into summaries, with full text responses |
| **Thinking** | Tool calls collapsed into summaries, plus Claude's thinking |
| **Verbose** | Every tool call, file read, and intermediate step Claude takes, plus Claude's thinking |

Use Thinking to follow Claude's reasoning with tool calls still collapsed. Use Verbose when debugging why Claude took a particular action. Claude Desktop versions before 1.46388.1 also list a Summary mode, and a session still set to Summary opens in Normal once you update.

### Keyboard shortcuts

Press **Cmd+/** on macOS or **Ctrl+/** on Windows to see all shortcuts available in the Code tab. The table in this section shows the macOS keys. On Windows and Linux, change these keys:

* **Cmd+Option**: press **Alt**
* **Cmd+Ctrl**: press **Ctrl+Alt**
* **Cmd**: press **Ctrl**

Shortcuts that start with `Ctrl` stay the same on every platform.

| Shortcut | Action |
| - | - |
| `Cmd` `/` | Show keyboard shortcuts |
| `Cmd` `N` | New session |
| `Cmd` `Option` `1`–`9` | On the new session screen in the current layout (section: Check which layout you have), select an environment |
| `Cmd` `Option` `0` | On the new session screen in the current layout, open the **New environment** dialog (section: Create a saved environment) |
| `Cmd` `W` | Close session |
| `Ctrl` `Tab` / `Ctrl` `Shift` `Tab` | Switch between sessions |
| `Cmd` `Shift` `]` / `Cmd` `Shift` `[` | Next or previous session |
| `Esc` | Stop Claude's response |
| `Tab` / `Right arrow` | Accept the suggested prompt (section: Accept a suggested prompt) in an empty prompt box |
| `Cmd` `Shift` `D` | Toggle diff pane |
| `Cmd` `Shift` `B` | Toggle Browser pane |
| `Cmd` `Shift` `S` | Select an element in the Browser |
| `Ctrl` `` ` `` | Toggle terminal pane |
| `Cmd` `\` | Close focused pane |
| `Cmd` `Ctrl` `W` | Take focused session out of split view (section: Work in parallel with sessions) |
| `Cmd` `;` | Open side chat |
| `Ctrl` `O` | Cycle view modes |
| `Cmd` `Shift` `M` | Open permission mode menu |
| `Cmd` `Shift` `I` | Open model menu |
| `Cmd` `Shift` `E` | Open effort menu |
| `1`–`9` | Select item in an open menu |

These shortcuts apply to the Code tab. In Desktop, `Shift+Tab` doesn't cycle permission modes as it does in the terminal's [interactive mode](/docs/en/interactive-mode).

### Check usage

You can see how full this session's context window is in either Code tab layout:

* **Current layout**: click the context meter under the prompt box to see what is using the window by category. If the session details panel (section: See session details) has a **Context** card, open the card instead.
* **Earlier layout (section: Check which layout you have)**: click the usage ring next to the model picker. Its popover shows your context window usage.

In either layout, type `/context` in the prompt box to print a per-category breakdown of this session's context window in the chat.

Click the usage ring to see your plan usage, which is shared across all your Claude Code surfaces. The ring is under the prompt box or next to your name at the bottom of the sidebar.

## Let Claude use your computer

Computer use lets Claude open your apps, control your screen, and work directly on your machine the way you would. Ask Claude to interact with a desktop tool that has no CLI, or automate something that only works through a GUI. For running and testing iOS apps, Desktop opens the dedicated [iOS Simulator pane](/docs/en/desktop-ios-simulator) instead of controlling your screen; the pane works without enabling computer use.

> [!NOTE]
>
> Computer use in the Code tab is available on macOS and Windows for Pro, Max, and Ultra plans. Computer use is in public beta for Team and Enterprise plans. The Claude Desktop app must be running. On macOS, computer use requires macOS 14 or later.
>
> On Team and Enterprise, you need Claude Desktop v18.33141.0 or later (section: Check your version), and an [Owner](/docs/en/server-managed-settings) must turn on computer use in [**Organization settings > Capabilities**](https://claude.ai/admin-settings/capabilities). [Some organizations can't turn on computer use](https://support.claude.com/en/articles/18483812-set-up-computer-use-for-team-and-enterprise-plans#h_4a9b58b109).

Check that computer use is on in Settings (section: Enable computer use) before you ask Claude to control your screen. On macOS, you also need to grant Accessibility and Screen Recording permissions.

On macOS 15 or later, and on Windows with a Pro, Max, or Ultra plan, computer use can also run in the background in approved apps while you keep working.

> [!WARNING]
>
> Unlike the [sandboxed Bash tool](/docs/en/sandboxing), computer use runs on your actual desktop with access to whatever you approve. Claude checks each action and flags potential prompt injection from on-screen content, but the trust boundary is different. See the [computer use safety guide](https://support.claude.com/en/articles/14128542) for best practices.

### When computer use applies

Claude has several ways to interact with an app or service, and computer use is the broadest and slowest. It tries the most precise tool first:

* If you have a connector (section: Connect external tools) for a service, Claude uses the connector.
* If the task is a shell command, Claude uses Bash.
* If the task is browser work and the Browser pane (section: Browse external sites) or [Claude in Chrome](/docs/en/chrome) is available, Claude uses one of those browsers.
* If the task is running or testing an iOS app, Claude uses the [iOS Simulator pane](/docs/en/desktop-ios-simulator), which doesn't use screen control.
* If none of those apply, Claude uses computer use.

The per-app access tiers (section: App permissions) reinforce this: browsers are capped at view-only, and terminals and IDEs at click-only, steering Claude toward the dedicated tool even when computer use is active. Screen control is reserved for things nothing else can reach, like native apps, hardware control panels, or proprietary tools without an API.

### Enable computer use

**1. Update the desktop app**

Make sure you have the latest version of Claude Desktop. On macOS and Windows, download or update at [claude.com/download](https://claude.com/download); on Linux, update through your package manager ([instructions](/docs/en/desktop-linux)). Then restart the app.

On Team or Enterprise, if your version (section: Check your version) is still below v18.33141.0, check for updates again later. If a device policy (section: Device management policies) turns off auto-updates, ask your administrator for v18.33141.0 or later.

**2. Turn on computer use**

In the desktop app, open **Settings > Capabilities**. Under **Computer use**, turn on the **Enable computer use** toggle if it's off:

* **Windows**: setup is complete
* **macOS**: continue to the next step

**3. Grant macOS permissions**

On macOS, grant two system permissions before the toggle takes effect:

* **Accessibility**: lets Claude click, type, and scroll
* **Screen Recording**: lets Claude see what's on your screen

Click the **Open System Settings** button next to each permission you haven't granted, then allow it.

If the **Enable computer use** toggle is missing or grayed out, check that you meet the plan and platform requirements (section: Let Claude use your computer), then update and restart the app. If you have a custom role on Enterprise, ask an Owner to give that role access to computer use.

### App permissions

The first time Claude needs to use an app, a prompt appears in your session. Click **Allow for this session** or **Deny**.

The prompt also shows what level of control Claude gets for that app. These tiers are fixed by app category and can't be changed:

| Tier | What Claude can do | Applies to |
| :- | :- | :- |
| View only | See the app in screenshots | Browsers, trading platforms |
| Click only | Click and scroll, but not type or use keyboard shortcuts | Terminals, IDEs |
| Full access | Click, type, drag, and use keyboard shortcuts | Most other apps |

Apps with broad reach, like terminals, Finder or File Explorer, and System Settings or Settings, show an extra warning in the prompt so you know what approving them grants.

In Settings, the **Computer use** section where you turn computer use on (section: Enable computer use) includes these options:

* **Denied apps**: add apps here to reject them without prompting. Claude may still affect a denied app indirectly through actions in an allowed app, but it can't interact with the denied app directly.
* **Unhide apps when Claude finishes**: when computer use isn't running in the background, Claude hides your other windows while it works so it interacts with only the approved app. When Claude finishes, hidden windows are restored unless you turn this setting off.

## Manage sessions

Each session is an independent conversation with its own context. You can run multiple sessions in parallel, branch off side chats (section: Ask a side question without derailing the session), let Claude check on and message your other sessions, or send work to the cloud.

### Work in parallel with sessions

Click **+ New** or **New session** in the sidebar, or press **Cmd+N** on macOS or **Ctrl+N** on Windows, to work on multiple tasks in parallel. Press **Ctrl+Tab** and **Ctrl+Shift+Tab** to switch between sessions.

You can also open a second session next to the current session or in a window of its own:

* **Side by side**: hold **Option** on macOS or **Alt** on Windows and click a session in the sidebar, or right-click the session and select **Open in**, then **Split view**
* **In its own window**: hold **Cmd** on macOS or **Ctrl** on Windows and click a session, or right-click the session and select **Open in**, then **New window**

In the split view, the pane you opened or clicked last has focus, and the other pane is dimmed. To change which session a pane shows, click in that pane to give it focus, then click a session in the sidebar. To take the focused session out of the split view, press **Cmd+Ctrl+W** on macOS or **Ctrl+Alt+W** on Windows.

#### Ask Claude to open another session

From a local session, ask Claude to show another local or SSH session in split view. For example, type "Open auth-fix in split view." Requires Claude Desktop v8.23656.0 or later.

You see an approval card first, except for sessions started from this one or when this session is in certain permission modes (section: Choose a permission mode):

* **Sessions started from this one**, such as suggested tasks (section: Start a task that Claude suggests): usually no card appears, unless this session is in Plan.
* **Other sessions**: when this session is in Auto or Bypass permissions, Claude usually opens the session without a card. You still see a card in some cases, such as Auto with the other session in Bypass permissions.

Work that resumes when you open a session yourself also resumes when Claude opens it, in that session's permission mode. One example is a turn interrupted by quitting Desktop.

To stop Claude in local sessions from opening sessions on screen, add this [deny rule](/docs/en/permissions) to `~/.claude/settings.json` or your organization's managed settings:

```json theme={null}
{
  "permissions": {
    "deny": ["mcp__ccd_window__open_session_in"]
  }
}
```

If your organization sets [`allowManagedPermissionRulesOnly`](/docs/en/settings-reference), ask your administrator to add the rule to managed settings.

#### Run a session in its own worktree

In a project that's a Git repository, turn on **Worktree** before you start a session to run it in its own [Git worktree](/docs/en/worktrees), an isolated copy of the project. By default, **Worktree** is off and Claude works in the project folder itself.

On the current layout (section: Check which layout you have), look for **Worktree** in the row under the prompt box (section: Start a session). In these cases, you set it somewhere else:

* **With the prompt box in the middle of the window (section: Start a session from a centered prompt box)**: open the **Runs on** menu and turn on **Worktree** at the bottom. If a saved local or SSH environment hides the menu, set **Worktree** as that environment's default (section: Use, edit, or remove a saved environment).
  * **With several folders**: select **Branch** in the **Runs on** menu, select the folder to isolate, and turn on **Worktree** at the bottom of its branch list
* **With a [third-party provider](/docs/en/third-party-integrations) and the prompt box not in the middle**: if the row shows the project folder control but not **Worktree**, click the project folder control and turn on **Worktree**
* **As the default for a saved local or SSH environment (section: Create a saved environment)**: set **Worktree** when you create or edit the environment
* **Earlier layout (section: Check which layout you have)**: select the **worktree** checkbox beside the branch name, above the prompt box

Worktrees are stored in `<project-root>/.claude/worktrees/` by default. To store them in a custom directory instead, change the setting for your session type:

* **Local sessions**: set **Worktree location** in **Settings > Code** or **Settings > Claude Code**
* **SSH sessions**: set **Worktree folder** on the [SSH connection](/docs/en/desktop-ssh)

You can also set a **Branch prefix** in **Settings > Code** or **Settings > Claude Code**. Desktop prepends it to every worktree branch name, which is useful for keeping Claude-created branches organized.

To include gitignored files like `.env` in new worktrees, create a [`.worktreeinclude` file](/docs/en/worktrees) in your project root. See [What worktrees share with the main checkout](/docs/en/worktrees) for where a worktree session reads project settings, hooks, and skills.

> [!NOTE]
>
> Session isolation requires [Git](https://git-scm.com/downloads). Most Macs include Git by default. Run `git --version` in Terminal to check; if it prints a version number, Git is installed. If you run into Git errors, ask Claude in [Cowork](https://claude.com/product/cowork) to help troubleshoot your setup.

#### Where MCP servers start in a worktree session

If you turn on **Worktree**, stdio [MCP servers](/docs/en/mcp) from `.mcp.json`, `~/.claude.json`, and plugins start in the main checkout. Some of these sessions start them in the worktree instead, such as an SSH session opened on a subfolder of the repository. Each server's `CLAUDE_PROJECT_DIR` variable points at the folder it starts in.

To run the servers in a worktree, start the session from your terminal with [`claude --worktree`](/docs/en/worktrees).

### Add or remove folders in a session

Add folders before the session starts or while it runs:

* **Before a local or SSH session starts**: add the folders under **Folders** when you create a saved environment or edit one, then start the session from that saved environment (section: Use, edit, or remove a saved environment).
* **While a local or SSH (section: SSH sessions) session runs**: click **+** next to the prompt box and select **Add folder**. Claude works in that folder itself, with no worktree (section: Run a session in its own worktree).

To remove an added folder from a session on Claude Desktop v18.57950.1 or later (section: Check your version), right-click its name in the **Environment** card of the session details panel (section: See session details) and select **Remove folder**.

If you can't remove a folder, use the step for your case:

* **Removal fails because the folder is inside another added folder**: remove the outer folder, then the inner one.
* **Any other case, such as the project folder (section: Start a session) or a cloud session's repository**: if the session's saved environment (section: Use, edit, or remove a saved environment) lists the folder under **Folders**, remove it there. Then start a new session without the folder or any folder that contains it.

Claude can still reach a folder you removed or didn't add, for example through a parent folder in the session, the [`permissions.additionalDirectories`](/docs/en/settings-reference) setting, or Auto or Bypass permissions mode (section: Choose a permission mode).

### Archive a session

Before you archive a session that has a worktree, see Keep uncommitted changes when a session is archived. To archive a session, hover over it in the sidebar, open its menu, and select **Archive**. The session moves to your archived sessions (section: Organize and find sessions).

To have sessions archive themselves when their pull request merges or closes, turn on **Auto-archive sessions after PR merge or close** in **Settings > Code** or **Settings > Claude Code**. Cloud sessions and sessions that are still running don't archive themselves.

#### Keep uncommitted changes when a session is archived

You can lose work in a session's worktree when the session is archived, so save what you want to keep first:

* **If you need files that Git ignores, such as `.env`**: copy them to a folder outside the worktree before the session is archived. They don't count as changes, so Desktop can delete the worktree
* **If Desktop asks about uncommitted changes**: select **Archive anyway** to discard them, or cancel and commit them
* **If the only changes are untracked files**: commit the ones you want to keep before a pull request that Claude opened in the session merges, because Desktop can then delete them without asking
* **In any other case with uncommitted changes**: the worktree stays on disk with its changes. For a local session, Desktop removes both about 30 days after the session is archived or you last open it, whichever is later. To keep the changes, open the session from your archived sessions (section: Organize and find sessions) and select **Unarchive**

### Organize and find sessions

You group, sort, and find sessions from an icon in the sidebar's session list:

* **Current layout**: hover over a heading in the session list to show the **Group and sort** icon, then click it.
  * To find archived sessions, select **View all**, then open the **Archived** tab. If you don't see that tab, open the **Active** menu and select **Archived**.
* **Earlier layout (section: Check which layout you have)**: the **Filter** icon shows without hovering. Click it to arrange the list with **Group by** or **Sort by**. To show archived sessions, select **Status**, then **Archived**.

To rename a session, open it and click the session title in the title bar.

### Check and free up context

To check context usage, see Check usage. When context fills up, Claude automatically summarizes the conversation and continues working. You can also type `/compact` to trigger summarization earlier and free up context space. See [the context window](/docs/en/how-claude-code-works) for details on how compaction works.

### Get notified when a session finishes

The desktop app sends an OS notification when a Code session finishes a task and you aren't currently viewing that session. For sessions that belong to a [project](/docs/en/claude-projects), you get the project's notifications instead.

### Ask a side question without derailing the session

A side chat lets you ask Claude a question about your session. Claude's answers in a side chat aren't added to the main conversation automatically. Use a side chat to understand a piece of code, check an assumption, or explore an idea.

Press **Cmd+;** on macOS or **Ctrl+;** on Windows to open a side chat, or type `/btw` in the prompt box. The side chat can read everything in the main thread up to that point. When you're done, close the side chat and return to the main session.

Side chats work in local, SSH, WSL, and cloud sessions.

### Watch background tasks

The tasks pane shows the background work running inside the current session: subagents, background shell commands, and [dynamic workflows](/docs/en/workflows). Once the session has background work, open the **Background tasks** pane (section: Arrange your workspace).

Click any entry to see its output in the subagent pane or stop it. To see what other sessions are doing, use the sidebar (section: Work in parallel with sessions), or ask Claude to check on them for you (section: Work across sessions).

### Work across sessions

Claude can list your other Code tab sessions, read what each has been doing, and send messages between them. Ask in plain language: "which session touched the auth refactor?", "what did the API session conclude?", or "tell the payments session the schema changed".

You can also ask Claude to rename or archive a session. For example, ask it to archive the sessions whose PRs have merged.

Through this surface, Claude sees only the sessions the desktop app runs itself: local, SSH (section: SSH sessions), and [WSL](/docs/en/desktop-wsl) sessions in the Code tab. Claude doesn't see cloud sessions, or sessions you started from the terminal CLI or the VS Code extension, even in worktrees of the same project, so with nine terminal worktrees open and two desktop sessions, Claude answering in one of them reports the one other desktop session. Claude never lists the session you're asking from. By default it sees the 20 most recently active sessions and skips archived sessions unless you ask for them. [Cross-session messaging](/docs/en/cross-session-messaging) separately lets Claude message [your other Claude Code sessions](/docs/en/cross-session-messaging), including terminal sessions.

When Claude messages another session through this surface, Claude Code shows it there as a card labeled with the sending session's title and a link back, so you can always tell where a message came from. If the receiving session is mid-task, Claude Code holds the message and Claude reads it once the current work finishes. The receiving Claude can reply, and Claude Code delivers the reply back through this surface. Claude can't deliver to an archived session, and tells you when a message doesn't go through.

Claude Code applies three safety behaviors across sessions:

* You get an approval card before Claude archives a session, except in Auto mode and Bypass permissions mode, where Claude can archive a session without one. To be asked, switch to Manual.
* Claude Code checks each message from this surface against the receiving session's [inbound controls](/docs/en/cross-session-messaging), even when the receiving session doesn't have [cross-session messaging](/docs/en/cross-session-messaging) itself. If you set [`crossSessionInbound`](/docs/en/settings-reference) to `refuse` in the receiving session, Claude Code drops messages from this surface. Claude Code reports the refusal to the Claude desktop app. Before v2.1.234, Claude Code dropped every message from this surface to a receiving session without cross-session messaging.
* Claude Code quotes each incoming message and attributes it to the session that sent it, and Claude still follows the receiving session's own permission settings when acting on one.

### Start a task that Claude suggests

When Claude notices something worth fixing outside what you're working on, it suggests that work in the chat. If you want the work done, you choose whether it runs in a separate session or in this one.

In local, SSH, and cloud sessions on the current layout (section: Check which layout you have), start it from the suggestion:

* **Run it in a separate session**: click the **Start session** button. To change the environment, model, worktree (section: Run a session in its own worktree), or permissions, click the **Options** button first. From a local or SSH session, the new session uses this session's environment by default and appears under this session in the sidebar (section: Work in parallel with sessions).
* **Run several in parallel**: when Claude suggests more than one task together, click the **Start all** button to give each its own session.
* **Handle it in this session**: click the **Do it here** button to send the work to Claude as a message.

On the earlier layout, click the main button on the **Suggested task** card, such as **Send to cloud** or **Start with worktree**, to run the work where the label says. For other choices, including **Do it here**, click the caret beside that button.

### Run long-running tasks in the cloud

For large refactors, test suites, migrations, or other long-running tasks, select an environment under **Cloud** in the environment selector (section: Start a session) when starting a session. Cloud sessions run on Anthropic-managed infrastructure by default and continue even if you close the app or shut down your computer. Check back anytime to see progress or steer Claude in a different direction. You can also monitor cloud sessions from [claude.ai/code](https://claude.ai/code) or the [Claude mobile app](/docs/en/mobile).

Cloud sessions also support multiple repositories. Choose the repositories:

* **Current layout**: in the row under the prompt box, once you select a cloud environment.
* **Earlier layout (section: Check which layout you have)**: above the prompt box. To add another repository, click **+** beside the selected one.

See [Use Claude Code in the cloud](/docs/en/claude-code-on-the-web) for more on how cloud sessions work, including how to [let a session use a folder on your computer](/docs/en/claude-code-on-the-web). When one body of work needs many cloud sessions, use a [project](/docs/en/claude-projects): Claude starts and tracks the sessions for you from one conversation.

> [!NOTE]
>
> A task in an SSH session (section: SSH sessions) can also [keep going while Desktop is disconnected](/docs/en/desktop-ssh), but with a Claude account it can stop when its sign-in expires.

### Continue in another surface

To continue a session somewhere else, open the **⋯** menu after the session title or on the session's row in the sidebar:

* Select **Continue in cloud** to start a [cloud session](/docs/en/claude-code-on-the-web) with your conversation carried over as a summary. Before you confirm, the dialog states whether your files move too and whether this session is archived once the cloud one is ready. You can't move a session that runs over SSH (section: SSH sessions) or in [WSL](/docs/en/desktop-wsl) this way.
* Select **Open in**, then an installed editor or your file manager, to open the session's folder in that app

### Move a chat to Claude Code

To continue a claude.ai chat in the **Code** tab, move it to a new local session (section: Start a session) or add it to a local session's prompt with `@`. Both options are rolling out gradually.

* **Move the chat**: right-click it in the sidebar's list of chats and select **Move to Claude Code**. If the move succeeds, a new session opens and the original chat is archived. To restore it, select **Move back to Chat** in the session menu (section: Continue in another surface). If you move the chat back, the Code session remains.
* **Add the chat**: type `@` in a local session's prompt box and pick the chat. The original chat stays where it is.

Claude Code saves a copy of the chat on your computer, which later sessions can read. The copy can include the chat's files and tool results. Deleting the chat leaves the copy. If your organization sets a [custom data retention period](https://support.claude.com/en/articles/10440198-configure-custom-data-retention-controls-for-enterprise-plans) for chats, that period doesn't apply to the copy.

To remove the copy, delete the session, on [claude.ai/code](https://claude.ai/code) too if it's listed there. Other copies may remain. Anthropic also keeps a copy of the session: see [Data usage](/docs/en/data-usage) for how it's used and [how to delete it](/docs/en/data-usage).

### Control which sessions appear on your other devices

A local session shows up on your other devices once [Remote Control](/docs/en/remote-control) connects it. A connected session appears in the session list at [claude.ai/code](https://claude.ai/code) and in the Claude apps on devices signed in to your claude.ai account.

A local session connects when you turn Remote Control on for it, or when it connects automatically as it starts:

* **You turn it on for that session**: with the session's **Remote Control** switch, or by typing `/remote-control` in its prompt box.
* **It connects when it starts**: new sessions connect automatically based on the Remote Control dropdown (section: Choose what Remote Control does), unless [`remoteControlAtStartup`](/docs/en/settings-reference) is `false` in managed settings. Until you save a choice, Desktop uses `remoteControlAtStartup` from your user or managed settings.

To see whether a session is connected, check the **Remote Control** switch in the **Environment** card of its session details panel (section: See session details).

#### Choose what Remote Control does

To set which sessions connect and whether other devices can start one, open **Settings > Code** or **Settings > Claude Code**.

Pick a choice in the **Use Remote Control from your phone and other devices** dropdown:

| Choice | New Desktop sessions connect | Desktop offers your folders to other devices for [new sessions](/docs/en/remote-control) |
| :- | :- | :- |
| **Off** | No | No |
| **Only continue existing sessions** | Yes | No |
| **Only start new sessions** | No | Yes |
| **Continue and start new sessions** | Yes | Yes |

If you see the **Connect new sessions to Remote Control** switch instead, turn it on or off to set whether new sessions connect.

#### Keep sessions off your other devices

Turn Remote Control off for one session, for sessions on this computer, or for computers you manage:

* **One session**: turn off its **Remote Control** switch. In a session that connected when it started, typing `/remote-control` leaves Remote Control on and shows `Remote Control is already on. This session connected automatically when it started.` Click **Turn off** on that line to disconnect.
* **New Desktop sessions on this computer**: change the Remote Control dropdown (section: Choose what Remote Control does) to **Off** or **Only start new sessions**, or turn off the **Connect new sessions to Remote Control** switch. If Desktop asks whether to connect new sessions, select **Keep off**. After you do, sessions you start in Desktop don't connect automatically, even when the `remoteControlAtStartup` setting says to.

  If the dropdown or switch already shows **Off** or **Only start new sessions** and you've never changed either control, Desktop has no saved choice. To keep new sessions from connecting, set `remoteControlAtStartup` to `false` in `~/.claude/settings.json`, which also stops terminal sessions from connecting automatically. Where managed settings set that key to `true`, follow the **Any session on this computer** step.
* **Folders that Desktop offers to other devices**: select **Off** or **Only continue existing sessions** in the Remote Control dropdown (section: Choose what Remote Control does).
* **Any session on this computer, including the CLI**: set [`disableRemoteControl`](/docs/en/settings-reference) to `true` in `~/.claude/settings.json` to stop sessions from connecting. A session that was already connected when you saved the file can stay connected until you turn Remote Control off for it.
* **Desktop sessions on computers you manage**: if you set `remoteControlAtStartup` to `false` in a computer's [highest-ranked MDM policy or managed settings file](/docs/en/managed-settings), sessions there don't connect automatically, even when the key is `true` in [server-managed settings](/docs/en/server-managed-settings). Don't use a user-level `HKCU` registry value for this. People can still turn Remote Control on for a session themselves; to prevent that, use the admin console (section: Admin console controls). Requires Claude Desktop v4.4212.0 or later.

To hide a session that already appears on your other devices, archive it in Desktop. Desktop archives the session's Remote Control copy too, so it leaves the default session list on those devices. To view or delete it there, see [Archive sessions](/docs/en/claude-code-on-the-web).

### Sessions from Dispatch

Dispatch is retired. To send work from your phone, see [Claude Code on mobile](/docs/en/mobile). To save your Dispatch memory and chats, see the [Dispatch help article](https://support.claude.com/en/articles/13947068).

## Extend Claude Code

Connect external services, add reusable workflows, customize Claude's behavior, and configure preview servers. To manage connectors, skills, and plugins in one place, click **Customize** or **Plugins** in the sidebar. [Cowork](https://claude.com/product/cowork) in the Desktop app sources its skills, plugins, and connectors from this configuration, which syncs through your claude.ai account, not from the CLI's `~/.claude` directory.

To find out where else the skills and plugins enabled for your claude.ai account load, see [Skills synced from claude.ai](/docs/en/skills) and [Plugins synced from claude.ai](/docs/en/plugins/loading).

### Connect external tools

Connectors are [MCP servers](/docs/en/mcp) with a graphical setup flow.

Click **+** next to the prompt box, before or during the session, to add connectors in a local or SSH (section: SSH sessions) session with a Claude account. Open the connector directory from the entry the menu shows:

* **Add connectors**: select it
* **Connectors**: select it, then **Browse connectors**
* **Neither entry**: click **Plugins** in the sidebar, where the directory lists connectors and plugins together

> [!NOTE]
>
> These cases are covered on other pages:
>
> * **Connectors is grayed out in a WSL session**: see [If the terminal or connectors are unavailable](/docs/en/desktop-wsl)
> * **Cloud sessions**: see [How connectors reach Claude Code](/docs/en/mcp)

Once connected, Claude can read your calendar, send messages, create issues, and interact with your tools directly. You can ask Claude what connectors are configured in your session. To manage or disconnect connectors, click **Customize** or **Plugins** in the sidebar and open the **Connectors** tab. If you don't see a **Connectors** tab, find your connectors in the **Your plugins** section.

For integrations not in the connector directory, [add MCP servers manually](/docs/en/mcp). You can also [create custom connectors](https://support.claude.com/en/articles/11175166-getting-started-with-custom-connectors-using-remote-mcp).

### Use skills

[Skills](/docs/en/skills) extend what Claude can do. Claude loads them automatically when relevant, or you can invoke one directly: type `/` in the prompt box or click the **+** button and select **Slash commands** to browse what's available. This includes [built-in commands](/docs/en/commands), your [custom skills](/docs/en/skills), project skills from your codebase, and skills from any [installed plugins](/docs/en/plugins/install). Select one and it appears highlighted in the input field. Type your task after it and send as usual.

Local sessions load your personal skills from `~/.claude/skills/`. An SSH (section: SSH sessions) session reads `~/.claude/skills/` from the remote host's home directory, not from your machine.

Local and cloud sessions also load the skills enabled for your claude.ai account, except local sessions when your organization sets [`disableSideloadFlags`](/docs/en/settings-reference). Cloud sessions load them instead of `~/.claude/skills/`, as [Skills in Cowork and cloud sessions](/docs/en/skills) describes.

### Install plugins

[Plugins](/docs/en/plugins/overview) are reusable packages that add skills, agents, hooks, MCP servers, and LSP configurations to Claude Code. You can install plugins from the desktop app without using the terminal.

In a local session or an SSH session (section: SSH sessions), click **+** next to the prompt box. Open the plugin browser from the entry the menu shows:

* **Add plugins**: select it
* **Plugins**: select it, then **Browse plugins**. If that's missing, select **Manage plugins**.

To enable, disable, or uninstall plugins when the **+** menu shows **Plugins**, select **Plugins > Manage plugins**. In a local session, you can also click **Customize** or **Plugins** in the sidebar.

You can scope plugins to your user account, a specific project, or local-only. If your organization manages plugins centrally, those plugins are available in local sessions the same way they are in the CLI, except the ones the desktop app [withholds under `disableSideloadFlags`](/docs/en/settings-reference).

> [!NOTE]
>
> Plugins you install on your computer at user or local scope aren't available in cloud sessions. To use one there, see the **Cloud session** tab under [Install a plugin](/docs/en/plugins/install). Plugins aren't available in WSL sessions.

For the full plugin reference including creating your own plugins, see [plugins](/docs/en/plugins/overview).

### Configure preview servers

Claude automatically detects your dev server setup and stores the configuration in `.claude/launch.json` at the root of the folder you selected when starting the session. Preview uses this folder as its working directory, so if you selected a parent folder, subfolders with their own dev servers won't be detected automatically. To work with a subfolder's server, either start a session in that folder directly or add a configuration manually.

To customize how your server starts, for example to use `yarn dev` instead of `npm run dev` or to change the port, edit `.claude/launch.json`. The file supports JSON with comments.

```json theme={null}
{
  "version": "0.0.1",
  "configurations": [
    {
      "name": "my-app",
      "runtimeExecutable": "npm",
      "runtimeArgs": ["run", "dev"],
      "port": 3000
    }
  ]
}
```

You can define multiple configurations to run different servers from the same project, such as a frontend and an API. See the examples below.

#### Auto-verify changes

When `autoVerify` is enabled, Claude automatically verifies code changes after editing files. It takes screenshots, checks for errors, and confirms changes work before completing its response.

Auto-verify is on by default. Disable it per-project by adding `"autoVerify": false` to `.claude/launch.json`, or turn off **Auto-verify changes** in the Browser pane's **⋯** menu. If it isn't there, open **More settings** in that menu.

```json theme={null}
{
  "version": "0.0.1",
  "autoVerify": false,
  "configurations": [
    {
      "name": "my-app",
      "runtimeExecutable": "npm",
      "runtimeArgs": ["run", "dev"],
      "port": 3000
    }
  ]
}
```

When disabled, preview tools are still available and you can ask Claude to verify at any time.

#### Configuration fields

Each entry in the `configurations` array accepts the following fields:

| Field | Type | Description |
| - | - | - |
| `name` | string | A unique identifier for this server |
| `runtimeExecutable` | string | The command to run, such as `npm`, `yarn`, or `node` |
| `runtimeArgs` | string\[] | Arguments passed to `runtimeExecutable`, such as `["run", "dev"]` |
| `port` | number | The port your server listens on. Defaults to 3000 |
| `cwd` | string | Working directory relative to your project root. Defaults to the project root. Use `${workspaceFolder}` to reference the project root explicitly |
| `env` | object | Additional environment variables as key-value pairs, such as `{ "NODE_ENV": "development" }`. Don't put secrets here since this file is committed to your repo. For secrets, see Set environment variables for dev servers. |
| `autoPort` | boolean | How to handle port conflicts. See Port conflicts |
| `program` | string | A script to run with `node`. See when to use `program` vs `runtimeExecutable` |
| `args` | string\[] | Arguments passed to `program`. Only used when `program` is set |
| `url` | string | The address the preview opens instead of `http://localhost:<port>`. See open the preview at a specific URL |

##### When to use `program` vs `runtimeExecutable`

Use `runtimeExecutable` with `runtimeArgs` to start a dev server through a package manager. For example, `"runtimeExecutable": "npm"` with `"runtimeArgs": ["run", "dev"]` runs `npm run dev`.

Use `program` when you have a standalone script you want to run with `node` directly. For example, `"program": "server.js"` runs `node server.js`. Pass additional flags with `args`.

##### Open the preview at a specific URL

By default, the preview opens `http://localhost:<port>`. Set `url` when your server needs a different address. Common cases are servers that require local HTTPS, apps that use `*.localhost` subdomains, and apps that sign you in through a redirect.

```json theme={null}
{
  "version": "0.0.1",
  "configurations": [
    {
      "name": "my-app",
      "runtimeExecutable": "npm",
      "runtimeArgs": ["run", "dev"],
      "port": 8443,
      "url": "https://localhost:8443"
    }
  ]
}
```

Localhost addresses open directly, exactly like the default port address. This includes `localhost`, any `*.localhost` subdomain, `127.0.0.1`, and `::1`. For security, a localhost `url` must be your server's origin alone, with no path or query. Its port must match the entry's port. To show a specific page, ask Claude to navigate there after the preview opens. A localhost `url` with a path, query, or mismatched port is reported as a configuration error that names the url and shows the fix.

Any other address goes through the same site approval (section: Browse external sites) as a new site Claude opens in the preview. External addresses may include paths. Organization policies that restrict external sites in the preview still apply.

To preview a server you already run yourself, set `url` without a command. Claude attaches the preview to your running server instead of starting one:

```json theme={null}
{
  "version": "0.0.1",
  "configurations": [
    {
      "name": "my-app",
      "url": "https://app.localhost:3000"
    }
  ]
}
```

The `url` must be `http` or `https`, and must not contain a username or password.

#### Port conflicts

The `autoPort` field controls what happens when your preferred port is already in use:

* **`true`**: Claude finds and uses a free port automatically. Suitable for most dev servers.
* **`false`**: Claude fails with an error. Use this when your server must use a specific port, such as for OAuth callbacks or CORS allowlists.
* **Not set (default)**: your server gets the next free port, as with `true`, except in the one case below. Before Claude Desktop v2.37337.0, Claude asks whether the server needs that exact port instead, then saves your answer in `launch.json`.

If your preferred port is in use and `autoPort` is unset, your server stays stopped when all of these hold:

* You start the server through an `npm`, `yarn`, `pnpm`, or `bun` script.
* Your preferred port is hardcoded in that script, or Claude can't inspect the script.
* You don't pass the port in `runtimeArgs`.

In that case, free the port, remove the hardcoded value, or change `port` to match the script. Setting `"autoPort": true` instead works only for a script that reads `PORT`.

Have your server read its port from the `PORT` environment variable, which carries the assigned port. When Claude moves your server to a different port, it also rewrites a `--port` or `-p` value in `runtimeArgs` to match.

#### Examples

These configurations show common setups for different project types:

> [tab] Next.js
>
> This configuration runs a Next.js app using Yarn on port 3000:
>
> ```json theme={null}
> {
>   "version": "0.0.1",
>   "configurations": [
>     {
>       "name": "web",
>       "runtimeExecutable": "yarn",
>       "runtimeArgs": ["dev"],
>       "port": 3000
>     }
>   ]
> }
> ```

> [tab] Multiple servers
>
> For a monorepo with a frontend and an API server, define multiple configurations. The frontend uses `autoPort: true` so it picks a free port if 3000 is taken, while the API server requires port 8080 exactly:
>
> ```json theme={null}
> {
>   "version": "0.0.1",
>   "configurations": [
>     {
>       "name": "frontend",
>       "runtimeExecutable": "npm",
>       "runtimeArgs": ["run", "dev"],
>       "cwd": "apps/web",
>       "port": 3000,
>       "autoPort": true
>     },
>     {
>       "name": "api",
>       "runtimeExecutable": "npm",
>       "runtimeArgs": ["run", "start"],
>       "cwd": "server",
>       "port": 8080,
>       "env": { "NODE_ENV": "development" },
>       "autoPort": false
>     }
>   ]
> }
> ```

> [tab] Node.js script
>
> To run a Node.js script directly instead of using a package manager command, use the `program` field:
>
> ```json theme={null}
> {
>   "version": "0.0.1",
>   "configurations": [
>     {
>       "name": "server",
>       "program": "server.js",
>       "args": ["--verbose"],
>       "port": 4000
>     }
>   ]
> }
> ```

## Environment configuration

The environment you pick when starting a session (section: Start a session) determines where Claude executes and how you connect:

* **Local**: runs on your machine with direct access to your files
* **Cloud**: runs on Anthropic-managed infrastructure by default. Sessions continue even if you close the app.
* **SSH**: runs on a remote machine you connect to over SSH, such as your own servers, cloud VMs, or dev containers. A running task can [keep going while Desktop is disconnected](/docs/en/desktop-ssh), but with a Claude account it can stop when its sign-in expires.
* **WSL** (Windows): runs inside a [WSL 2 distribution](/docs/en/desktop-wsl) on your machine, using its Linux toolchain and native paths

### Create a saved environment

A saved environment is an entry in the environment selector (section: Start a session) that records where Claude runs, so you can start later sessions there. A local or SSH environment also holds the folders Claude works in. Saved local and SSH environments are part of the current layout (section: Check which layout you have), so if you don't see them, check which layout you have and how to get the current one.

If the prompt box is in the middle of the window and you haven't started a session yet, start one in any folder first so the **Environments** submenu appears.

**1. Open the New environment dialog**

Open the dialog with the controls around the prompt box:

* **With the prompt box in the middle of the window**, use the controls under it:
  1. Open the folder menu, the first control.
  2. For a local or SSH environment, if you see **Open a folder**, select it and choose your project folder. Then open the folder menu again.
  3. In the **Environments** submenu, select the **New environment** option.
* **With the prompt box anywhere else**: open the environment selector and select **New environment** at the bottom of its menu

**2. Choose where Claude runs**

In the dialog's **Runs on** dropdown, select **Your computer**, **SSH**, or **Cloud** (section: Cloud sessions). If you see tabs, select **Local**, **SSH**, or **Cloud**.

For SSH, choose a connection (section: SSH sessions) and a folder on the remote machine.

**3. Save the environment**

Select **Create environment** or **Add environment**.

#### Environments that Desktop creates for you

If the environment selector lists local or SSH environments you didn't create, Desktop created them for you. The first time you open the Code tab in the current layout (section: Check which layout you have), Desktop creates up to eight environments. The environments come from the local and SSH folders you used most in the last month. You can edit or delete them (section: Use, edit, or remove a saved environment).

#### Use, edit, or remove a saved environment

Saved environments are listed in the environment selector (section: Start a session). If the prompt box is in the middle of the window, open the folder menu, the first control under the box, then the **Environments** submenu.

Find the environment's entry, then use, edit, or remove it:

* **Start a session**: select the entry.
* **Edit or delete**: hover over the entry and click the gear icon. To delete a local or SSH environment, click **Delete environment** in **Edit environment**.
* **Archive cloud environments**: see [Archive an environment](/docs/en/cloud-environments).

### Environment variables in local sessions

To set an environment variable for a local session, add it to a saved local environment (section: Set environment variables for local sessions), then start a new session from that environment.

Variables such as `PATH` and `CLAUDE_CONFIG_DIR` have their own instructions:

| Variable | What to do instead |
| :- | :- |
| `PATH`, the folders your system searches for programs such as `npm` | See Session not finding installed tools. On Windows, Desktop doesn't read PowerShell profiles, so set `PATH` in your user or system environment variables, then quit and reopen Desktop. |
| A variable for an MCP server from `claude_desktop_config.json` (section: MCP servers from the Claude Desktop chat app) | Quit Desktop, set it in that server's `env` block, then reopen Desktop |
| [`CLAUDE_CONFIG_DIR`](/docs/en/env-vars) or [`CLAUDE_CODE_TMPDIR`](/docs/en/env-vars) | Set it in one of the places you'd set a variable for dev servers (section: Set environment variables for dev servers), then quit and reopen Desktop |
| `API_TIMEOUT_MS`, `ANTHROPIC_BASE_URL`, or another variable Desktop sets itself | See Environment variables Desktop sets itself |

On macOS or Linux, if a variable you set with `export` is missing or wrong in a command Claude runs, see Exported variable missing or wrong in commands Claude runs.

#### Set environment variables for local sessions

To give local sessions your own environment variables, add them to a saved local environment and start your sessions from it. For a variable that Desktop sets itself (section: Environment variables Desktop sets itself), such as `API_TIMEOUT_MS`, Desktop's value can replace yours.

> [!NOTE]
>
> If a new session shows the environment above the prompt box instead of under it, you have the earlier layout (section: Check which layout you have), which has no saved local environments. Use the local environment editor (section: Use the local environment editor) instead.

**1. Open a local environment's form**

* **To create a saved local environment**: select **New environment** (section: Create a saved environment), then **Your computer** or **Local**
* **To change one you already have**: find it in the environment selector (section: Start a session). If the prompt box is in the middle of the window, open the folder menu, the first control under the box, then the **Environments** submenu. Hover over the environment and click the gear icon to open **Edit environment** (section: Use, edit, or remove a saved environment)

**2. Enter the variables**

Select **Environment variables** and enter one `KEY=value` per line. If you see **Done**, select it.

**3. Save the environment**

Select **Create environment** or **Save**.

Only sessions you start from that environment get the variables.

To set a variable for every local session, add it to the [`env` key](/docs/en/env-vars) in your `~/.claude/settings.json` file. Claude Code [ignores the value](/docs/en/settings-reference) if that variable is already in the environment Desktop starts the session with. See [environment variables](/docs/en/env-vars) for the full list of supported variables.

#### Set environment variables for dev servers

To give a dev server a secret without committing it to `launch.json` (section: Configure preview servers), set it in one of these places, then restart Desktop:

* **macOS and Linux**: export it in your shell profile
* **Windows**: add it to your user or system environment variables
* **Any platform**: save it in the local environment editor (section: Use the local environment editor), if you can open it

Dev servers don't get the variables you add to a saved environment (section: Create a saved environment) or to `~/.claude/settings.json`.

#### Use the local environment editor

To open the local environment editor, click the gear icon on the entry for your own computer, not the one on a saved environment:

* **Selector under the prompt box**: hover over the entry for your computer, the first under **Local**. If a gear icon appears, click it. If not, the editor isn't available, so set the variable for local sessions (section: Set environment variables for local sessions) or dev servers (section: Set environment variables for dev servers) another way.
* **Selector above the prompt box**: hover over **Local** and click the gear icon

Enter one `KEY=value` pair per line and click the **Save changes** button. Variables you save here are stored encrypted on your machine. Local sessions get them, but a value that Desktop sets itself (section: Environment variables Desktop sets itself) can replace yours. Restart Desktop to give your variables to dev servers.

#### Exported variable missing or wrong in commands Claude runs

If a command Claude runs on macOS or Linux doesn't get a variable you set with `export` in `~/.zshrc` or `~/.bashrc`, or gets the wrong value, try these in order:

**1. Start a new session**

Ask Claude to run the command again.

**2. Quit and reopen Desktop**

Then start a new session.

**3. Check your saved variables**

If a command gets the wrong value, check whether you also set the variable in a saved environment (section: Use, edit, or remove a saved environment) or the local environment editor (section: Use the local environment editor). If so, change the value there and start a new session.

**4. Use a saved environment**

Add the variable to a saved local environment (section: Set environment variables for local sessions), then start a new session from that environment. For a variable such as `PATH`, `CLAUDE_CONFIG_DIR`, or `API_TIMEOUT_MS`, follow its own instructions (section: Environment variables in local sessions) instead.

Before v2.1.304, Claude Code doesn't pass exported variables to commands, so check which version the session runs (section: Claude Code version in the Code tab).

#### Environment variables Desktop sets itself

If you set `API_TIMEOUT_MS` or `ANTHROPIC_BASE_URL` and nothing changed in your local sessions, it's because Desktop sets those [variables](/docs/en/env-vars), among others, itself. In a local session, Claude Code also [ignores a value you set](/docs/en/settings-reference) for either variable in a settings file.

* `API_TIMEOUT_MS`: a local session gets `900000`, which is 15 minutes. For a longer timeout, [install the Claude Code CLI](/docs/en/quickstart), [set the variable in your shell](/docs/en/env-vars), and run `claude` in your terminal.
* `ANTHROPIC_BASE_URL`: a local session gets Anthropic's API host when you're signed in with a Claude account. To use a gateway, set up Desktop's [third-party inference configuration](/docs/en/llm-gateway-connect) instead.
* `OTEL_RESOURCE_ATTRIBUTES` and `OTEL_SERVICE_NAME`: see [Set custom attributes in Desktop local sessions](/docs/en/monitoring-usage)

#### Turn off extended thinking

[Extended thinking](/docs/en/model-config) is enabled by default, which improves performance on complex reasoning tasks but uses additional tokens. To turn it off, set `MAX_THINKING_TOKENS` to `0` in a saved local environment (section: Set environment variables for local sessions) or the local environment editor (section: Use the local environment editor). Thinking then turns off on the Anthropic API for [models that allow it](/docs/en/model-config).

On Opus 5, also select effort `high` or lower before you start the session. In the current layout (section: Check which layout you have), open the model picker and select a level under **Effort**. If you started the session at a higher level, start a new one at `high` or lower.

#### Fixed thinking budgets

On models with [adaptive reasoning](/docs/en/model-config), Claude Code ignores the number itself in a positive `MAX_THINKING_TOKENS` value because adaptive reasoning controls thinking depth instead. On Opus 4.6 and Sonnet 4.6, set `CLAUDE_CODE_DISABLE_ADAPTIVE_THINKING` to `1` to use a fixed thinking budget; Fable models, Sonnet 5 and later, Haiku 5.5, and Opus 4.7 and later always use adaptive reasoning and have no fixed-budget mode.

### Local sessions on managed devices

If the entry for your computer is grayed out in the environment selector, with the tooltip **Disabled by your organization**, your administrator has turned off local sessions (section: Managed settings). On Windows the [WSL](/docs/en/desktop-wsl) entry, whose availability on managed devices is [governed separately](/docs/en/admin-setup), is grayed out the same way.

New sessions default to the first SSH connection if one is configured. If you try to continue an existing local session, Desktop shows a message that local sessions aren't available on this device. Saved local environments (section: Create a saved environment) show this error when you select one: `Couldn’t switch environments: the Local environment isn’t available anymore.` Choose an SSH (section: SSH sessions) or cloud (section: Cloud sessions) environment instead, or contact your IT team.

### Cloud sessions

Cloud sessions continue in the background even if you close the app. Usage counts toward your [subscription plan limits](/docs/en/costs) with no separate compute charges.

To add, edit, or [archive](/docs/en/cloud-environments) a cloud environment, open the environment selector (section: Use, edit, or remove a saved environment):

* **Add an environment**: open the **New environment** dialog (section: Create a saved environment), then select **Cloud** if the dialog asks where the environment runs
* **Edit or archive one of your own environments**: hover over it and click the gear icon

See [Configure cloud environments](/docs/en/cloud-environments) for details on configuring network access and environment variables.

### SSH sessions

SSH sessions let you run Claude Code on a remote machine while using the desktop app as your interface. This is useful for working with codebases that live on cloud VMs, dev containers, or servers with specific hardware or dependencies.

The following pages cover SSH sessions:

* [SSH sessions](/docs/en/desktop-ssh): check what the remote machine needs, connect, and leave a task running
* [Troubleshoot SSH sessions](/docs/en/desktop-ssh-troubleshooting): look up a message that you see in Desktop
* [Manage SSH sessions for your organization](/docs/en/desktop-ssh-admin): restrict hosts, give your team connections, and review what Desktop puts on a remote machine

## Enterprise configuration

Organizations on Team or Enterprise plans can manage desktop app behavior through admin console controls, managed settings files, and device management policies.

### Admin console controls

These settings are configured through the [admin settings console](https://claude.ai/admin-settings/claude-code):

* **Desktop**: control whether users in your organization can access Claude Code in the desktop app
* **Cloud sessions**: enable or disable [cloud sessions](/docs/en/claude-code-on-the-web) for your organization
* **Remote Control**: enable or disable [Remote Control](/docs/en/remote-control) for your organization

In Enterprise organizations that have HIPAA enabled, the **Desktop** toggle is off by default and an [Owner](/docs/en/server-managed-settings) can turn it on. Applying the [HIPAA configuration](/docs/en/hipaa-setup) can turn the **Desktop** toggle off. If it's off, ask an Owner to turn it on.

**Cloud sessions** and **Remote Control** are also off by default in Enterprise organizations that have HIPAA enabled. With the HIPAA configuration applied, an Owner can turn them on once the organization has the [unified HIPAA configuration](/docs/en/hipaa-setup).

> [!NOTE]
>
> The OpenTelemetry form for Cowork under **Monitoring** in the admin console's [Data and privacy settings](https://claude.ai/admin-settings/data-privacy-controls) applies to Cowork sessions only. In a Cowork session on this machine, the desktop app passes that collector to Claude Code as `OTEL_*` environment variables, so the form takes effect even though Claude Code in that session never fetches admin-console settings (section: Managed settings).
>
> To export telemetry from Code tab sessions, set `CLAUDE_CODE_ENABLE_TELEMETRY` and the `OTEL_*` variables in the `env` block of your Claude Code managed settings, as shown in [administrator configuration for monitoring](/docs/en/monitoring-usage). Local, cloud, and SSH sessions each read managed settings from different sources. For the hosts a cloud session can reach, see [network access](/docs/en/cloud-environments). For the `service.name` that Code tab sessions report, see [service information](/docs/en/monitoring-usage).
>
> To find out which remote machine an SSH session ran on, see [Attribute telemetry to Desktop SSH sessions](/docs/en/monitoring-usage).

### Managed settings

Managed settings override project and user settings and apply to Claude Code sessions in Desktop. You can set these keys in your organization's [managed settings](/docs/en/managed-settings) file or push them remotely through the admin console, unless a key's row says otherwise.

| Key | Description |
| - | - |
| `permissions.disableBypassPermissionsMode` | set to `"disable"` to prevent users from enabling Bypass permissions mode. |
| `disableAutoMode` | set to `"disable"` to make [Auto](/docs/en/permission-modes) mode unavailable in the mode selector. Also accepted under `permissions`. |
| `autoMode` | customize what the auto mode classifier trusts and blocks across your organization. See [Configure auto mode](/docs/en/auto-mode-config). |
| `model` | set a starting model ID for new local sessions (section: Set the model that new sessions start on) |
| `browserExternalPageTools` | set to `"disabled"` to prevent Claude from using tools to read or act on external pages in the Browser pane (section: Browse external sites). Users can still go to external sites themselves, and local dev server previews in the Code tab are unaffected. In Cowork and chat (section: External browsing settings also apply to Cowork and chat), Claude can't use its tools on pages in the built-in browser, including localhost pages. |
| `disableMobileSimulatorTools` | set to `true` to block Claude's tools for controlling and capturing devices in the [iOS Simulator pane](/docs/en/desktop-ios-simulator). The pane stays usable for the user's own taps; only Claude's access is removed. The value must be the JSON boolean `true`; the string `"true"` is ignored. |
| `allowMobileSimulatorToolsOutsideSandbox` | set to the JSON boolean `true` to keep Claude's iOS Simulator tools on where you require the sandbox in managed settings. [Set it wherever you require the sandbox](/docs/en/desktop-ios-simulator). Requires Claude Desktop v5.1231.0 or later. |
| `disableBrowserExternalNavigation` | set to `true` to block external sites for users and Claude in the Browser pane (section: Browse external sites). Code tab localhost previews still load. In Cowork and chat (section: External browsing settings also apply to Cowork and chat), it turns off the built-in browser. HTML files that users open in Desktop's SSH and WSL sessions don't run scripts (section: Turn off scripts in SSH and WSL previews for your organization). For the file pane, that requires Claude Desktop v7.37095.0 or later. The value must be the JSON boolean `true`; the string `"true"` is ignored. |
| `disableRemotePreviewScripts` | set to `true` to turn off scripts in HTML files (section: Turn off scripts in SSH and WSL previews for your organization) that users open in Desktop's SSH and WSL sessions, without turning off external browsing. Desktop doesn't read it from the remote machine or the WSL distribution. The value must be the JSON boolean `true`; the string `"true"` is ignored. Requires Claude Desktop v5.1231.0 or later for the Browser pane, and v7.37095.0 or later for the file pane. |
| `sshConfigs` | pre-configure [SSH connections](/docs/en/desktop-ssh-admin) that appear in the environment selector. Users can't delete managed connections or edit anything but their own **Worktree folder**. |
| `sshHostCommands` | give users [SSH connections whose host comes from a command](/docs/en/desktop-ssh-admin), alongside their own. Desktop reads it from the managed settings file or MDM policy on the computer, and ignores it in [server-managed settings](/docs/en/server-managed-settings). Requires Claude Desktop v3.6556.0 or later on macOS or Linux, or v4.16336.0 or later on Windows, signed in with a Claude account. On Windows, Desktop also has to [connect through the OpenSSH client](/docs/en/desktop-ssh). |
| `sshHostAllowlist` | restrict [SSH sessions](/docs/en/desktop-ssh-admin) to hosts whose resolved hostname matches one of these patterns. Read from managed settings only. With server-managed settings, set the same list in both places (section: Which SSH host allowlists apply). |
| `disableDesktopLocalSessions` | set to `true` to turn off Code sessions that run on the device (section: Local sessions on managed devices), leaving SSH sessions to other hosts and cloud sessions available. Use the JSON boolean `true`. Read from managed settings only. Requires Claude Desktop v1.37937.0 or later. With server-managed settings, set it in both places (section: Keys that apply from server-managed settings and managed settings on a computer). |
| `disableSshSavedPasswords` | set to the JSON boolean `true` to stop Desktop from offering to remember SSH passwords and from using saved ones when it connects. Turning it on doesn't delete them. Read from managed settings only. Requires Claude Desktop v1.49585.0 or later. With server-managed settings, set it in both places (section: Keys that apply from server-managed settings and managed settings on a computer). |
| `desktopMcpServersListScope` | choose where your managed `allowedMcpServers` and `deniedMcpServers` lists apply to the [MCP servers that users add to the desktop app](/docs/en/managed-mcp). Requires Claude Desktop v6.28899.2 or later. |
| `managedMcpServers` | push MCP servers to all users of [Claude Desktop on 3P](https://claude.com/docs/third-party/claude-desktop/overview). In each entry, set a transport of `"http"`, `"sse"`, or `"stdio"`, connection details, and optionally a `toolPolicy` map to restrict that server's tools. Deliver this key through Desktop's device management policy (section: Device management policies) or a Claude apps gateway policy's [`desktop` block](/docs/en/claude-apps-gateway-config). For gateway delivery, run Claude Code v2.1.232 or later on the gateway server. Claude Code's [same-named setting](/docs/en/managed-mcp) takes different fields. |

If you turn a feature off with one of these four keys in a computer's [highest-ranked MDM policy or managed settings file](/docs/en/managed-settings), the feature stays off there:

* **`browserExternalPageTools`, `disableMobileSimulatorTools`, `disableBrowserExternalNavigation`**: requires Claude Desktop v4.4212.0 or later
* **`disableRemotePreviewScripts`**: requires Claude Desktop v5.1231.0 or later for the Browser pane

It stays off even when your [server-managed settings](/docs/en/server-managed-settings) leave that key unset or allow the feature. Don't use a user-level `HKCU` registry value for this. To turn the feature back on, remove the value wherever you set it.

You can't use the `env` key in managed settings to choose a provider or the session's model, or to set `CLAUDE_CODE_DISABLE_FEATURE_FLAGS`, in Desktop's local, SSH, WSL, and Cowork sessions.

Which managed settings reach a Desktop session depends on where that session runs. Model restrictions such as [`availableModels`](/docs/en/model-config) are enforced in Desktop's Claude Code sessions the same way as in the terminal CLI; see [surface coverage](/docs/en/model-config).

* **Local sessions on this machine**: a managed settings file deployed to disk applies. Managed settings pushed remotely through the admin console also reach these sessions on Anthropic's API when the session authenticates with an [eligible login](/docs/en/server-managed-settings). Claude Code then by default [ignores most of the file on disk](/docs/en/managed-settings).
* **Cloud sessions**: receive [server-managed settings](/docs/en/server-managed-settings); device-deployed files don't reach them, because they run on Anthropic-managed VMs. Sessions routed to a [self-hosted environment](/docs/en/self-hosted-environments) also read the managed settings file in the runner image. [How Claude Code combines managed sources](/docs/en/managed-settings) says when that file applies. Self-hosted sessions on [Amazon Bedrock or Google Cloud's Agent Platform](/docs/en/self-hosted-environments-configuration) don't receive server-managed settings.
* **SSH sessions**: the session reads the managed settings file from the remote host, unless a [higher-ranked source](/docs/en/managed-settings) takes priority. Desktop itself reads `sshConfigs`, `sshHostAllowlist`, `disableSshSavedPasswords`, and `disableDesktopLocalSessions` on the local machine. If you deliver more than one managed source, see [`sshConfigs`](/docs/en/settings-reference) for that key and Keys that apply from server-managed settings and managed settings on a computer for the other three.
* **[Cowork](https://claude.com/docs/cowork/overview) sessions**: in a Cowork session on this machine, Claude Code never fetches admin-console settings, even when the user signs in with a Team or Enterprise account, and reads policy deployed to the machine unless your Claude Desktop configuration sets `requireCoworkFullVmSandbox`. Remote Cowork sessions receive neither. See [where and when a policy applies](/docs/en/managed-settings) for which device files reach Cowork, and [MCP permission rules](/docs/en/permissions) for how `Bash` and `WebFetch` rules apply to Cowork's tools.

  If you set `browserExternalPageTools` or `disableBrowserExternalNavigation`, you also restrict Desktop's built-in browser (section: External browsing settings also apply to Cowork and chat) in chat and in local, full VM sandbox, and remote Cowork sessions. Desktop reads these two keys itself, separately from Claude Code, from the admin console or the machine's Claude Code MDM policy or managed settings file.

To block a claude.ai connector's tools in local and SSH sessions, use your organization's [connector tool controls](/docs/en/mcp). [How connectors reach Claude Code](/docs/en/mcp) shows which settings govern connectors in each kind of session.

To keep users from overriding `permissions.disableBypassPermissionsMode` or `disableAutoMode`, set it in managed settings. If you set `permissions.disableBypassPermissionsMode` or `disableAutoMode` in the managed settings in force on the local machine, an SSH session's mode selector doesn't offer that mode, whatever the remote host sets.

For the permission, plugin, and delivery keys only a managed source can set, see [Keys only managed settings can set](/docs/en/managed-settings).

#### Keys that apply from server-managed settings and managed settings on a computer

Claude Desktop v3.1623.0 or later reads the keys below from both [server-managed settings](/docs/en/server-managed-settings) and Claude Code's [MDM policy or managed settings file](/docs/en/managed-settings) on the computer. If you use an MDM policy, set them in Claude Code's, the `com.anthropic.claudecode` domain on macOS or `HKLM\SOFTWARE\Policies\ClaudeCode` on Windows, not in Desktop's own device management policy (section: Device management policies).

For users on a [third-party provider](/docs/en/third-party-integrations), who don't sign in with a Claude account, see [SSH remote sessions in Claude Desktop on 3P](https://claude.com/docs/third-party/claude-desktop/ssh-remote-sessions).

| Key | What applies | To loosen it |
| - | - | - |
| `sshHostAllowlist` | a host must match each list that you set, with the exceptions under Which SSH host allowlists apply | add the host to each list that you set |
| `disableDesktopLocalSessions` | `true` on the computer, or in server-managed settings once Desktop has fetched them, turns off local sessions, even when the other says `false` | remove `true` wherever you set it |
| `disableSshSavedPasswords` | `true` on the computer, or in server-managed settings once Desktop has fetched them, turns off saved passwords, even when the other says `false` | remove `true` wherever you set it |

* **An MDM policy for Claude Code and a managed settings file on one computer**: set these keys in the policy. Where the policy sets any policy key, Desktop [by default](/docs/en/settings-reference) [ignores these keys in the file](/docs/en/managed-settings).
* **Versions before v3.1623.0**: set each key in server-managed settings too. [By default](/docs/en/settings-reference), once Desktop has fetched them, these keys apply from there alone.
* **The two `disable` keys**: set `true` in server-managed settings and on each computer, so that the key still applies while Desktop has only one source.

##### Which SSH host allowlists apply

Set the same list in server-managed settings and on each computer, because users aren't held to both lists in cases such as these:

* **After each launch, until Desktop has fetched server-managed settings**: keep a list on the computer, because without one Desktop can allow any host. Claude Desktop v4.16336.0 or later also checks hosts against a copy of the server-managed list from an earlier fetch, if it has one under 30 days old. Don't rely on that copy, because users can delete or edit it.
* **A user signs in to another organization or a personal account**: keep a list on the computer, because Desktop doesn't get your server-managed list then.
* **You set [`managedSourcesBehavior`](/docs/en/settings-reference) to `"merge"` in your [highest-ranked source](/docs/en/managed-settings)**: give every source the same list. Desktop [combines the server-managed list with the computer's](/docs/en/settings-reference) and can allow a host that only one of them has.

An empty array counts as a list that no host matches, unlike an unset key, which restricts nothing. To turn SSH sessions off, set an empty array in every source.

#### Set the model that new sessions start on

**Set by admin** next to a model in the model picker means that your managed settings set it as [`model`](/docs/en/model-config). If the label shows, that model comes ahead of the user's last pick when a new local session starts, if they can select it. Users can still pick another model for a session.

To stop setting the model that new sessions start on, follow these steps:

1. Remove the `model` key from each [managed source](/docs/en/managed-settings) that sets it, and have users restart Claude Desktop.
2. Have each user pick a model before they send a session's first message, in each folder they use. Until then, new sessions can still start on the model you removed.

If your [organization default model](/docs/en/model-config) overrides user selection, these sessions start on that default when the user can select it, even though your `model` takes precedence in the terminal. To let users choose, also turn off **Always start with the default model and effort level** in [**Organization settings > Models**](https://claude.ai/admin-settings/models) and in each custom role with its own default.

With the override on, a local [scheduled task](/docs/en/desktop-scheduled-tasks) whose model is left on **Default** starts on your `model` value when it runs on schedule or from **Run now**. If your model isn't available to the user, or before Claude Desktop v5.9827.0, the task starts on the organization default, if they can select that. For a run that starts as the app opens, see [Create a scheduled task](/docs/en/desktop-scheduled-tasks).

#### Deploy skills for all users

To give every user the same skills in local and SSH sessions, deploy them as [enterprise skills](/docs/en/skills), which you install once on a machine for all of its users. Install them on the machine where the session runs:

* **Local sessions**: each user's computer
* **SSH sessions**: each remote host

Install each skill at the path for that machine's platform:

| Platform | Path |
| :- | :- |
| macOS | `/Library/Application Support/ClaudeCode/.claude/skills/<skill-name>/SKILL.md` |
| Linux | `/etc/claude-code/.claude/skills/<skill-name>/SKILL.md` |
| Windows | `C:\Program Files\ClaudeCode\.claude\skills\<skill-name>\SKILL.md` |

To confirm that your skills load, test with a skill whose [frontmatter](/docs/en/skills) sets only `name` and `description`. Start a new session and send a message, then type `/` and the first letters of the skill's name in the prompt box. The skill appears in the list.

#### Claude Code settings that behave differently in the Code tab

In a local session, these keys, among others, have a different effect or no visible one, because the Code tab replaces the terminal interface. They still apply in the terminal, so you can leave them set.

| Key | In a local session |
| - | - |
| `askUserQuestionTimeout` | the timeout doesn't apply, so a question from Claude stays open for a user to answer |
| `awaySummaryEnabled` | the key has no effect |
| `companyAnnouncements` | with Claude Desktop v5.1231.0 or later, users see one announcement, picked at random, the first time they open the Code tab after starting the app. The announcements come from the [managed source that applies on their computer](/docs/en/managed-settings) |
| `defaultShell` | commands that users type after `!` run in a shell that the app chooses: their login shell on macOS and Linux, PowerShell on Windows |
| `fileSuggestion` | the `@` file picker builds its own file list and doesn't run the command you set |
| `modelPicker` | the model picker lists the models available to each user's account. To limit them, set [`availableModels`](/docs/en/model-config). |
| `pluginTrustMessage` | the warning that users see when they install a plugin doesn't include the message you set |
| `prUrlTemplate` | pull request links use the pull request's own URL, not the template |
| `respectGitignore` | the `@` file picker builds its own file list and doesn't read this key |
| `respondToBashCommands` | Claude responds to the output of commands that users run with `!`, whatever the value |
| `showClearContextOnPlanAccept` | users get no clear-context option when they approve a plan |
| `skipDangerousModePermissionPrompt` | the Code tab has its own confirmation for Bypass permissions mode (section: Choose a permission mode), and this key doesn't skip it |
| `verbose`, `viewMode` | each user chooses the view under **Transcript view** in the session menu (section: Switch view modes) |
| `worktree.baseRef`, `worktree.sparsePaths`, `worktree.symlinkDirectories` | not used for the worktree that the Code tab creates for a session |

#### Stop Claude from using Desktop's own tools

To stop Claude from using the tools that Claude Desktop adds to Code sessions, add [deny rules](/docs/en/permissions) for their MCP servers to the [managed settings that reach the session](/docs/en/managed-settings). For an SSH session, add the rules to the managed settings that apply on the remote machine. For a WSL session, [extend your managed settings to WSL](/docs/en/admin-setup).

You can't block Desktop's own tools with [`allowedMcpServers` or `deniedMcpServers`](/docs/en/managed-mcp).

This example denies servers by the names that Claude Desktop gives them:

```json theme={null}
{
  "permissions": {
    "deny": [
      "mcp__ccd_*", "mcp__terminal", "mcp__scheduled-tasks",
      "mcp__Claude_Browser", "mcp__computer-use", "mcp__claude-in-chrome",
      "mcp__Claude_Code_iOS_Simulator", "mcp__mcp-registry", "mcp__visualize"
    ]
  }
}
```

If a machine has no managed settings yet, also set [`parentSettingsBehavior`](/docs/en/settings-reference) to `"merge"`, so that Claude Code keeps applying [the policies that Desktop passes to it](/docs/en/managed-settings). With these rules, Claude also loses the terminal CLI's built-in [`computer-use`](/docs/en/computer-use) and [`claude-in-chrome`](/docs/en/chrome) servers when the CLI reads the same settings.

Desktop can add servers later. To find their names, look for `mcp_server_name` in [`tool_decision` events](/docs/en/monitoring-usage). Add a deny rule for each new Desktop server, replacing any space or `.` in its name with `_`.

### Device management policies

IT teams can manage the desktop app through MDM on macOS, group policy on Windows, or a policy file on Linux. Available policies include enabling or disabling the Claude Code feature. On macOS and Windows, policies can also control auto-updates.

* **macOS**: configure via `com.anthropic.claudefordesktop` preference domain using tools like Jamf or Kandji
* **Windows**: configure via registry at `SOFTWARE\Policies\Claude`
* **Linux**: configure via a root-owned file at `/etc/claude-desktop/managed-settings.json`, which holds the policy keys as a JSON object. Desktop refuses the file if anyone but root can write to it or to its folder. It's a different file from Claude Code's [managed settings file](/docs/en/managed-settings).

#### Restrict sign-in to your organization

To restrict which claude.ai organizations can sign in to Claude Desktop, set `forceLoginOrgUUID` in the Claude Desktop policy.

The key requires Claude Desktop v1.2581.0 or later.

On Linux, a policy file that sets only this key reads:

```json /etc/claude-desktop/managed-settings.json theme={null}
{
  "forceLoginOrgUUID": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
}
```

Replace the placeholder with your claude.ai organization ID, shown in [claude.ai admin settings](https://claude.ai/admin-settings/organization). It's the same ID that Claude Code's [`forceLoginOrgUUID`](/docs/en/settings-reference) setting takes. For macOS and Windows samples that set this key, see [Deploy the Claude Desktop policy](https://claude.com/docs/cowork/hipaa-setup#deploy-the-claude-desktop-policy) in the Cowork guide for HIPAA-ready organizations.

> [!WARNING]
>
> Check the `forceLoginOrgUUID` value before you deploy it. If the ID isn't your organization's, people in your organization can't use Claude Desktop unless they also belong to an organization with that ID. To recover, deploy the correct ID and have them restart Claude Desktop.

If you set the `forceLoginMethod` and `forceLoginOrgUUID` keys only in Claude Code's [managed settings](/docs/en/managed-settings), a developer who already uses a Claude API key or [Claude Console account](https://claude.com/docs/third-party/claude-desktop/claude-api#which-devices-offer-the-claude-api-account-sign-in) in Claude Desktop can keep running Code tab sessions with it.

To require developers to sign in to Claude Desktop with your claude.ai organization, also deploy `forceLoginOrgUUID` in the Claude Desktop policy (in `HKLM` on Windows), with your organization ID. Unless the policy itself [selects the Claude API](https://claude.com/docs/third-party/claude-desktop/claude-api#choose-an-authentication-approach), Claude Desktop stops using a developer's API key or Console account at the app's next launch.

Check three cases before you deploy it:

* **Claude Console organizations**: don't deploy `forceLoginOrgUUID` on its own with a Claude Console organization's ID, or you'd lock your people out of Claude Desktop. See [Which devices offer the Claude API account sign-in](https://claude.com/docs/third-party/claude-desktop/claude-api#which-devices-offer-the-claude-api-account-sign-in) instead.
* **Enterprise Admin Console**: if it delivers your computers' Claude Desktop configuration, update them to Claude Desktop v2.37337.0 or later first, because earlier versions ignore it once this key is set. See [Keep a device on its managed profile](https://claude.com/docs/third-party/claude-desktop/admin-console#keep-a-device-on-its-managed-profile).
* **Third-party providers**: if people set up their own [third-party inference configuration](https://claude.com/docs/third-party/claude-desktop/in-app-configuration) in the app, Claude Desktop ignores that configuration from the next launch after you deploy this key. To keep people on Amazon Bedrock, Google Cloud's Agent Platform, Microsoft Foundry, or an LLM gateway, [deploy a configuration](https://claude.com/docs/third-party/claude-desktop/configuration) to their computers in the same Claude Desktop policy.

#### Restrict sign-in to Claude Console

If you set `forceLoginMethod` to `"console"` in Claude Code's [managed settings](/docs/en/managed-settings), people can still run local Code tab sessions with a claude.ai account. If you set `forceLoginOrgUUID` there to Console organization IDs only, those sessions don't start, but people can still use Chat with that account. To stop both, move the whole app to a third-party (3P) deployment with Claude Console sign-in.

On Claude Desktop v4.16336.0 or later, set these keys in the Claude Desktop policy:

* **`inferenceProvider`**: [set it to `anthropic`](https://claude.com/docs/third-party/claude-desktop/claude-api)
* **`deploymentMode`**: [set it to `3p`](https://claude.com/docs/third-party/claude-desktop/mdm#restrict-a-device-to-one-deployment-mode)
* **`disableDeploymentModeChooser`**: set it to `true` while any device runs an earlier version, because earlier versions ignore `deploymentMode`

Before you deploy, check the 3P column of the [feature comparison](https://claude.com/docs/third-party/claude-desktop/feature-matrix) and read [how your Claude Code settings apply on 3P](https://claude.com/docs/third-party/claude-desktop/code#interaction-with-claude-code%E2%80%99s-own-managed-settings). You can keep `forceLoginMethod` set to `"console"`. Deploy the policy in `HKLM` on Windows and as a [machine profile](https://claude.com/docs/third-party/claude-desktop/mdm#4-deploy-the-configuration) on macOS.

From the app's next launch, people [sign in with Claude Console](https://claude.com/docs/third-party/claude-desktop/claude-api#choose-an-authentication-approach) and can't switch the app to a claude.ai account. They can choose any Console organization, including a personal one, even with Claude Code's `forceLoginOrgUUID` set. To limit that choice, follow [Keep a device on its managed profile](https://claude.com/docs/third-party/claude-desktop/admin-console#keep-a-device-on-its-managed-profile). The Code tab [doesn't list the sessions](https://claude.com/docs/third-party/claude-desktop/data-storage#data-shared-with-standard-claude-desktop) that they started with a claude.ai account.

### Network access requirements

Desktop loads its application code and user content from Anthropic CDN hosts.

```text theme={null}
anthropic.com
*.anthropic.com
claude.ai
*.claude.ai
claude.com
*.claude.com
claude.app
*.claude.app
*.claudeusercontent.com
*.claudemcpcontent.com
```

Traffic other than voice call (section: Talk to Claude in a voice call) audio is HTTPS on port 443 unless you configure a custom port for [OTLP](/docs/en/monitoring-usage), an LLM gateway, or an MCP server.

For proxy servers, custom certificate authorities, mTLS, and the domains the standalone CLI needs, see [network configuration](/docs/en/network-config).

To reduce the number of firewall wildcards, allow these Anthropic hosts instead. Certain subdomains are dynamically generated and must remain wildcards.

```text theme={null}
anthropic.com
api.anthropic.com
s-cdn.anthropic.com
assets-proxy.anthropic.com
claude.ai
a.claude.ai
assets.claude.ai
downloads.claude.ai
*.livepreview.claude.ai
claude.com
platform.claude.com
sso.claude.com
*.livepreview.claude.app
*.claudeusercontent.com
*.claudemcpcontent.com
```

With either list, also allow these third-party hosts for browser checks:

* **`hcaptcha.com` and `*.hcaptcha.com`**: the [hCaptcha](https://www.hcaptcha.com) check at sign-in. If you block these hosts, sign-in can fail with a "couldn't verify your browser" message.
* **`challenges.cloudflare.com`**: the Cloudflare checks that claude.ai can show before a page loads, including the sign-in page. If you block this host, the check doesn't finish.

[Artifacts](/docs/en/artifacts) can also load fonts and JavaScript libraries from [third-party hosts](/docs/en/network-config).

If your organization has [IP allowlisting](https://support.claude.com/en/articles/13200993-restrict-access-to-claude-with-ip-allowlisting) enabled for Claude, route `bridge.claudeusercontent.com` through the same proxy egress as `claude.ai` and `api.anthropic.com`. If you can't route it that way, add the egress address your proxy uses for that host to your organization's IP allowlist, but only when that address is dedicated to your organization: a shared proxy egress range also admits the proxy vendor's other customers.

Anthropic checks connections to that host against your organization's IP allowlist using the address they arrive from. If your proxy sends traffic for it out through an address that isn't on that allowlist, Claude in Chrome and other features that connect through the bridge stop working while the rest of the app keeps working.

### Authentication and SSO

Team and Enterprise organizations can require SSO for all users. See [authentication](/docs/en/authentication) for plan-level details and [Setting up SSO](https://support.claude.com/en/articles/13132885-setting-up-single-sign-on-sso) for SAML configuration; OIDC setup is covered in the [Claude Enterprise Administrator Guide](https://claude.com/resources/tutorials/claude-enterprise-administrator-guide).

### Data handling

Claude Code processes your code locally in local sessions, or in cloud sessions on Anthropic-managed infrastructure, unless your organization routes them to a [self-hosted environment](/docs/en/self-hosted-environments). Cloud sessions, including in a self-hosted environment, send conversations and code context to Anthropic's API for processing; local and SSH sessions send them to whichever model provider (section: Feature comparison) your deployment configures, Anthropic's API by default. See [data handling](/docs/en/data-usage) for details on data retention, privacy, and compliance.

### Deployment

Desktop can be distributed through enterprise deployment tools:

* **macOS**: deploy the `.pkg` installer through your mobile device management (MDM) tool, as described in [Deploy Claude Desktop for macOS](https://support.claude.com/en/articles/12611117-deploy-claude-desktop-for-macos)
* **Windows**: deploy via the MSIX package. See [Deploy Claude Desktop for Windows](https://support.claude.com/en/articles/12622703-deploy-claude-desktop-for-windows) for enterprise deployment options including silent installation

For the domains to allowlist in your firewall, see network access requirements above. For proxy settings, custom certificate authorities, and LLM gateways, see [network configuration](/docs/en/network-config).

For the full enterprise configuration reference, see the [enterprise configuration guide](https://support.claude.com/en/articles/12622667-enterprise-configuration).

#### Run the Code tab on Windows virtual desktops (VDI)

Local, cloud, and SSH sessions (section: Environment configuration) in the Code tab don't need nested virtualization on a Windows virtual desktop. [Cowork](https://claude.com/docs/cowork/overview) and [WSL sessions](/docs/en/desktop-wsl) need nested virtualization for the virtual machine that each uses inside the virtual desktop. You can install and start Desktop without nested virtualization.

To deploy Desktop, add it to your base image and persist its data:

* **Base image**: with administrator rights, run the [provisioning command](https://support.claude.com/en/articles/12622703-deploy-claude-desktop-for-windows) to add the MSIX package to the image
* **User data**: on non-persistent virtual desktops, persist each user's Windows profile. If you use roaming profiles, add a profile container or another tool that persists `%LOCALAPPDATA%`, because roaming profiles exclude it by default. Make sure that your tool persists all of these folders under `%LOCALAPPDATA%`: `Claude-Data`, `Claude-3p`, and `Packages\Claude_pzs8sxrjxfjjc`. If you use FSLogix, check [what it keeps](https://claude.com/docs/third-party/claude-desktop/data-storage#virtual-desktops).

Without those folders, users lose Desktop's data at each Windows sign-in. For example, they sign in to their Claude account again, lose their list of local and SSH sessions, and re-add their own SSH connections. Desktop also can't [rejoin a task](/docs/en/desktop-ssh) still running on a remote machine.

To run Code tab sessions on remote machines instead of on your virtual desktops, [turn off local sessions and distribute SSH connections](/docs/en/desktop-ssh-admin).

> [!NOTE]
>
> For what Cowork shows without nested virtualization, see [Deploy Claude Desktop for Windows](https://support.claude.com/en/articles/12622703-deploy-claude-desktop-for-windows).

## Coming from the CLI?

If you already use the Claude Code CLI, Desktop runs the same underlying engine with a graphical interface. You can run both at once on the same machine and project.

The CLI and Desktop share configuration and project memory via CLAUDE.md files. By default, your [auto memory](/docs/en/memory) notes are also available in both when you work in the same repository or folder on your computer. On Windows, notes from a [WSL](/docs/en/desktop-wsl) session usually stay separate from notes saved outside WSL.

### Move a CLI session into Desktop

To move a CLI session into Desktop, run `/desktop` in the terminal with one of these sign-ins:

* **Claude subscription**: Claude Code saves your session, opens it in the desktop app, and exits.
* **Claude Console account or API key**: Claude Code asks what to open in the app, such as a copy of your session or a new session.

The `/desktop` command works on macOS, Windows, and [Linux](/docs/en/desktop-linux) outside WSL, with these limits:

* **ARM64 Windows**: requires Claude Code v2.1.334 or later.
* **Linux**: requires Claude Code v2.1.335 or later and a graphical desktop. On Linux, the command isn't available in Docker, over SSH, or in a [background session](/docs/en/agent-view).
* **Console accounts and API keys**: requires Claude Code v2.1.347 or later, or v2.1.339 or later with [feature-flag fetching](/docs/en/env-vars) on. With these sign-ins, the command isn't available through an [LLM gateway](/docs/en/llm-gateway).
* **Other providers**: the command isn't available on a [third-party provider](/docs/en/third-party-integrations) or in a [Claude apps gateway](/docs/en/claude-apps-gateway) session.

To open Desktop on the current directory without starting a terminal session, run [`claude --desktop`](/docs/en/cli-reference) in your shell. The `--desktop` flag requires Claude Code v2.1.285 or later and has the same requirements as the `/desktop` command.

With a Claude subscription, you can also open an existing CLI session. Add `--continue` for the most recent conversation in the current directory.

For another session, add `--resume` with the ID that `/status` shows:

```bash theme={null}
claude --desktop --resume <session-id>
```

Claude Code prints `Opening session <session-id> in Claude Desktop`, the session opens in the app, and the command exits. A session name or transcript path doesn't work in place of the ID. Claude Code doesn't move a session that is open in another terminal or still running in the background.

You can also pick up a CLI session from inside Desktop with `/resume`. The command is available in local sessions, not in SSH, WSL, or cloud sessions.

To continue a terminal session in Desktop:

1. Close the session in the terminal.
2. In the Desktop prompt box, type `/resume`. Desktop lists the sessions you started from the CLI on this computer. Search by title, folder, or branch, and preview where each one left off.
3. Select the session. It continues in the app with its full conversation and context.

Desktop continues the same session rather than a copy, so `claude --resume` in the terminal still finds it afterwards.

> [!TIP]
>
> When to use Desktop vs CLI: use Desktop when you want to manage parallel sessions in one window, arrange panes side by side, or review changes visually. Use the CLI when you need scripting, automation, or prefer a terminal workflow.

### CLI flag equivalents

This table shows the desktop app equivalent for common CLI flags.

| CLI | Desktop equivalent |
| - | - |
| `--model sonnet` | Model picker in the row under the prompt box |
| `--resume`, `--continue` | Click a session in the sidebar, or type `/resume` in the prompt box to pick up a session you started from the CLI |
| `--permission-mode` | Mode selector (section: Choose a permission mode) |
| `--dangerously-skip-permissions` | Bypass permissions mode. On Pro, Max, and Ultra plans, enable "Allow bypass permissions mode" in **Settings > Code** or **Settings > Claude Code**; on Team and Enterprise plans, organization policy controls it |
| `--add-dir` | Add folders to a session in local and SSH sessions, or select several repositories (section: Run long-running tasks in the cloud) in a cloud session |
| `--agent` | In a new local session, type `@` and select a [user-level subagent](/docs/en/sub-agents) to run the whole session with that subagent's system prompt and tool restrictions. The session runs on the model in the model picker. |
| `--allowedTools`, `--disallowedTools` | No per-session equivalent. Permission rules in [settings files](/docs/en/settings) still apply. |
| `--verbose` | Verbose view mode (section: Switch view modes) |
| `--print`, `--output-format` | Not available. Desktop is interactive only. |
| `ANTHROPIC_MODEL` env var | Model picker in the row under the prompt box |
| `MAX_THINKING_TOKENS` env var | See Turn off extended thinking |

### Shared configuration

For SSH sessions, see [Use your plugins, MCP servers, skills, and hooks in an SSH session](/docs/en/desktop-ssh).

In local sessions, Desktop and CLI read the same configuration files, so your setup carries over:

* **[CLAUDE.md](/docs/en/memory)** and `CLAUDE.local.md` files in your project are used by both
* **[MCP servers](/docs/en/mcp)** configured in `~/.claude.json` or `.mcp.json` work in both
* **[Hooks](/docs/en/hooks)** and **[skills](/docs/en/skills)** defined in settings apply to both
* **[Settings](/docs/en/settings)** in `~/.claude.json` and `~/.claude/settings.json` are shared. Permission rules, allowed tools, and other settings in `settings.json` apply to Desktop sessions. Some keys behave differently in the Code tab (section: Claude Code settings that behave differently in the Code tab).
* **Models**: in Desktop, select the model from the model picker in the row under the prompt box. You can change the model mid-session from the same picker.

#### MCP servers from the Claude Desktop chat app

The Desktop app loads MCP servers from `claude_desktop_config.json` into local Code tab sessions, alongside servers from `~/.claude.json` and `.mcp.json`. The servers from `claude_desktop_config.json` also load in a [WSL session](/docs/en/desktop-wsl), unless the session [lacks connectors](/docs/en/desktop-wsl). In a WSL session, those servers run on Windows. In an SSH session, most of them start on the remote machine: see [Plugins, connectors, and MCP servers from Desktop](/docs/en/desktop-ssh).

Desktop can run several copies of a server from `claude_desktop_config.json` at once, for example one for chat and another for Cowork and the Code tab. If your server uses a fixed port, a lock file, a data file, or background sync, make sure that several copies can run side by side.

> [!NOTE]
>
> The standalone CLI doesn't load MCP servers from `claude_desktop_config.json`. On macOS and WSL, run `claude mcp add-from-claude-desktop` to copy those servers into `~/.claude.json`. See [Import MCP servers from Claude Desktop](/docs/en/mcp) for the import flow and scope options.

### Feature comparison

This table compares core capabilities between the CLI and Desktop. For a full list of CLI flags, see the [CLI reference](/docs/en/cli-reference).

| Feature | CLI | Desktop |
| - | - | - |
| Permission modes | All modes including `dontAsk` | Manual, Accept edits, Plan, and Auto. `dontAsk` when you set it as the default (section: Choose a permission mode). Bypass permissions can also appear on Team and Enterprise plans. To keep it off there, set `permissions.disableBypassPermissionsMode` to `"disable"` in managed settings. On Pro, Max, and Ultra plans, enable it with the Settings toggle |
| [Third-party providers](/docs/en/third-party-integrations) | Amazon Bedrock, Google Cloud's Agent Platform, Microsoft Foundry | Anthropic's API by default. For gateway routing, see [connect the desktop app to a gateway](/docs/en/llm-gateway-connect). To run the Code tab on Amazon Bedrock, Google Cloud's Agent Platform, Microsoft Foundry, or a self-hosted LLM gateway, see [Claude Desktop on 3P](https://claude.com/docs/third-party/claude-desktop/overview). |
| [MCP servers](/docs/en/mcp) | `claude mcp add` command or a `.mcp.json` file | Connectors UI for local and SSH sessions, or the shared configuration files |
| [Plugins](/docs/en/plugins/overview) | `/plugin` command | Plugin manager UI |
| @mention files | With autocomplete | With autocomplete, except for a cloud session's first message |
| File attachments | [Images, by paste or drag](/docs/en/common-workflows) | Images, PDFs |
| Session isolation | [`--worktree`](/docs/en/cli-reference) flag | Run a session in its own worktree |
| Multiple sessions | Separate terminals | Sidebar tabs |
| Recurring tasks | Cron jobs, CI pipelines | [Scheduled tasks](/docs/en/desktop-scheduled-tasks) |
| Computer use | [Enable via `/mcp`](/docs/en/computer-use) on macOS | App and screen control (section: Let Claude use your computer) on macOS and Windows |
| iOS simulator | Drive the simulator via [computer use](/docs/en/computer-use) | [iOS Simulator pane](/docs/en/desktop-ios-simulator) opens automatically |
| Scripting and automation | [`--print`](/docs/en/cli-reference), [Agent SDK](/docs/en/headless) | Not available |

### What's not available in Desktop

The following features aren't available in Desktop, except where noted:

* **Third-party providers**: Desktop connects to Anthropic's API by default. To route Desktop through a gateway, or to run the Code tab on Amazon Bedrock, Google Cloud's Agent Platform, Microsoft Foundry, or a self-hosted LLM gateway, follow the links in the Third-party providers row (section: Feature comparison).
* **Linux (beta)**: Computer Use isn't yet available in the Linux desktop app. See [Claude Desktop on Linux](/docs/en/desktop-linux).
* **Inline code suggestions**: Desktop doesn't offer autocomplete-style code completions. It works through conversational prompts and explicit code changes, and can suggest your next prompt (section: Accept a suggested prompt) after Claude replies.
* **Agent teams**: coordinated teams, where Claude as the team lead assigns tasks to teammates from a shared task list, are available in the [CLI](/docs/en/agent-teams), not in Desktop. For multi-agent work inside one session, use [dynamic workflows](/docs/en/workflows), which run in Desktop; Claude can also message and manage your other sessions (section: Work across sessions) directly.
* **Code Mode**: Desktop sessions start without the experimental [Code Mode](/docs/en/code-mode), even if you turn it on in your settings. To use it, run the CLI in a terminal.
* **Terminal-dialog commands**: built-in commands that open an interactive panel in the terminal behave differently in the Code tab. Edit [settings files](/docs/en/settings) directly to manage permission rules and configuration, or run the commands from the standalone CLI.
  * `/config` opens **Settings > Code** or **Settings > Claude Code**.
  * Some other commands, such as `/ide`, reply with `isn't available in this environment`.

## Troubleshooting

The sections below cover issues specific to the desktop app. For runtime API errors that appear in the chat such as `API Error: 500`, `529 Overloaded`, `429`, or `Prompt is too long`, see the [Error reference](/docs/en/errors).

For an SSH connection or session that fails, see [Troubleshoot SSH sessions](/docs/en/desktop-ssh-troubleshooting).

### Check your version

To see which version of the desktop app you're running, do the following:

* **macOS**: click **Claude** in the menu bar, then **About Claude**
* **Windows**: click **Help**, then **About Claude**

Click the version number to copy it to your clipboard.

To update, select **Claude > Check for Updates…** on macOS or **Help > Check for Updates…** on Windows. For a Microsoft Store install, update in the Store. If your organization turns off auto-updates (section: Device management policies), **Check for Updates…** is hidden, so ask your administrator for the update.

To get new versions sooner on Claude Desktop v4.29.0 or later, set **Release channel** to **Latest**. Go to **Settings > This computer > System**, or to **Settings > Desktop app** if the menu doesn't list **This computer**. For where the setting is available and what to expect when you switch back to **Stable**, see [Choose a release channel](https://support.claude.com/en/articles/10065433-install-claude-desktop#h_ac219b3bde).

#### Claude Code version in the Code tab

To see which version of Claude Code a session runs, type `/status` in a local session in the **Code** tab and read the **Claude Code** row, which shows a version such as `2.1.286`.

To get a newer version for local sessions, update Desktop (section: Check your version), then start a new session.

In a local session, the **Code** tab runs its own copy of Claude Code, which has its own version number. The desktop app downloads and updates that copy, so it can differ from the `claude` command in your terminal, and updating one doesn't update the other.

### Check which layout you have

If a new session shows the environment (section: Start a session) above the prompt box instead of under it, you have the earlier layout. To move the environment under the prompt box with a [third-party provider](/docs/en/third-party-integrations), update Desktop (section: Check your version) to the version for where your sessions run:

* **On your computer**: v3.1623.0 or later
* **On your organization's infrastructure**: v4.29.0 or later, from your administrator. If you don't know where your sessions run, ask your administrator.

In the earlier layout, choose the environment and any project folder or repository above the prompt box, and the permission mode and model in the row under it. The earlier layout lacks the session details panel (section: See session details) and saved local and SSH environments (section: Create a saved environment).

### 403 or authentication errors in the Code tab

For a card titled `Sign in again to continue`, see [what to do when you're asked to sign in again](/docs/en/errors).

If you see `Error 403: Forbidden` or other authentication failures when using the Code tab:

1. Sign out and back in from the app menu. This is the most common fix.
2. Verify you have an active paid subscription: Pro, Max, Ultra, Team, or Enterprise.
3. If the CLI works but Desktop does not, quit the desktop app completely, not just close the window, then reopen and sign in again.
4. Check your internet connection and proxy settings.

### Blank or stuck screen on launch

If the app opens but shows a blank or unresponsive screen:

1. Restart the app.
2. Check for updates, then restart when the update is ready:
   * **macOS**: select **Claude > Check for Updates…** in the menu bar
   * **Windows**: press the **Alt** key and select **Help > Check for Updates…** in the menu, or update through the Microsoft Store if you installed the app from there
   * **Linux**: [update with apt](/docs/en/desktop-linux)
3. On a managed network, confirm your firewall allows the CDN hosts in network access requirements.
4. On Windows, check Event Viewer for crash logs under **Windows Logs → Application**.

### "Failed to load session"

If you see `Failed to load session`, the selected folder may no longer exist, a Git repository may require Git LFS that isn't installed, or file permissions may prevent access. Try selecting a different folder or restarting the app.

### Claude Code is "newer than the maximum version allowed by your organization"

When the desktop app's own copy of Claude Code (section: Claude Code version in the Code tab) is newer than the limit your organization sets with [`requiredMaximumVersion`](/docs/en/settings-reference), local sessions fail with an error whose details show this message. Ask your administrator to raise the limit to at least the Claude Code version in the message, or to remove it.

### Session not finding installed tools

If Claude can't find tools like `npm`, `node`, or other CLI commands, verify the tools work in your regular terminal, check that your shell profile properly sets up PATH, and restart the desktop app to reload environment variables.

### Git and Git LFS errors

Sessions that run in their own worktree need Git. If you see "Git is required," install [Git](https://git-scm.com/downloads), or [Git for Windows](https://git-scm.com/downloads/win) on Windows, and try again. On Windows, Claude Desktop versions before 1.49585.0 asked for Git before starting any local session; if you see that prompt and aren't using worktrees, update the app.

If you see "Git LFS is required by this repository but is not installed," install Git LFS from [git-lfs.com](https://git-lfs.com/), run `git lfs install`, and restart the app.

### MCP servers not working on Windows

If MCP server toggles don't respond or servers fail to connect on Windows, check that the server is properly configured in your settings, restart the app, verify the server process is running in Task Manager, and review server logs for connection errors.

### App won't quit

* **macOS**: press Cmd+Q. If the app doesn't respond, use Force Quit with Cmd+Option+Esc, select Claude, and click Force Quit.
* **Windows**: use Task Manager with Ctrl+Shift+Esc to end the Claude process.

### Windows-specific issues

* **PATH not updated after install**: open a new terminal window. PATH updates only apply to new terminal sessions.
* **Concurrent installation error**: if you see an error about another installation in progress but there isn't one, try running the installer as Administrator.

### "Branch doesn't exist yet" when opening in CLI

Cloud sessions can create branches that don't exist on your local machine. Click the branch name in the session and select **Copy branch name**, then fetch it locally:

```bash theme={null}
git fetch origin <branch-name>
git checkout <branch-name>
```

### Still stuck?

* Open Help → Get Support in the desktop app, or visit the [Claude support center](https://support.claude.com/) directly
* For problems that also reproduce in the standalone `claude` CLI, search or file a bug on [GitHub Issues](https://github.com/anthropics/claude-code/issues)

When reporting a problem, include your desktop app version, your operating system, the exact error message, and relevant logs. To save the logs as a zip file, open **Help > Troubleshooting** and select the item that starts with **Show Logs**. Review log excerpts before posting them to a public issue; they can include file paths and other details from your environment.


Source: https://code.claude.com/docs/en/desktop-ssh

# SSH sessions in Claude Desktop

> Run Claude Code on a remote machine over SSH from Claude Desktop, and leave a task running there.

An SSH session runs Claude Code on a remote machine, such as a dev box or a cloud VM, while you work in Claude Desktop on your computer. Use one to work with the code on that machine, or to leave a task running after you close your laptop.

> [!NOTE]
>
> If your organization runs Desktop on a [third-party provider](/docs/en/third-party-integrations), such as Amazon Bedrock, follow the [third-party SSH guide](https://claude.com/docs/third-party/claude-desktop/ssh-remote-sessions) to set up SSH sessions.

## Remote machine requirements

To start an SSH session, you need a remote machine that you can log in to with `ssh` from a terminal on your computer.

The remote machine also needs the following:

| Component | Requirement |
| - | - |
| Platform | Linux, macOS, or Windows on x86\_64 or arm64, meeting the [system requirements](/docs/en/setup). If the remote machine runs Windows, check [what works differently](/docs/en/desktop-ssh-admin). |
| SSH server | SFTP enabled |
| Home directory | About 1 GB free, on a file system that isn't mounted `noexec`. When you first connect, Claude Desktop installs Claude Code and a [helper program](/docs/en/desktop-ssh-admin) in `~/.claude/remote/`. |
| Shell | The shell set for your account has to [run commands sent over SSH](/docs/en/desktop-ssh-troubleshooting). |
| Network | The [network access that Claude Code requires](/docs/en/network-config). If the remote machine runs Linux and needs a proxy or a CA certificate, [set it for SSH sessions](/docs/en/desktop-ssh-troubleshooting). |

## Connect to a remote machine and start a session

To start a session on a remote machine, add an SSH connection in Claude Desktop, choose a folder on that machine, and send your task.

> [!WARNING]
>
> Only connect to machines that you trust. Someone who has taken over the remote machine can act as you in Claude, even after you disconnect. While you're connected, they can also use some of Claude's tools on your own computer.

To connect and start a session, follow these steps:

**1. Open the Add SSH connection dialog**

In Desktop's **Code** tab, open the [environment selector](/docs/en/desktop), whose tooltip reads **Runs on** or **Environment**. If the selector is hidden, open the folder menu, the first control under the prompt box, then the **Environments** submenu.

Select **Add SSH connection**. If you don't see it, open the **Other machines** submenu first.

**2. Enter the host**

In the **SSH host** field, enter one of the following:

* A name from `~/.ssh/config`, such as `devbox`
* A `user@hostname` address, such as `dev@build.example.com`
* An `ssh` command that sets only a port, a user, or a key file, such as `ssh -p 2222 -i ~/.ssh/id_ed25519 dev@build.example.com`

For any other `ssh` option, such as `-J`, use a `Host` entry in `~/.ssh/config`.

**3. Test the connection**

Select **Test connection**.

While Desktop connects, it can show these dialogs:

* `Connect to SSH host?`: select **Connect** only for a host that you trust
* `Connect to <host> for the first time?`: check the host key before you select **Trust and connect**
* A login prompt, if `ssh` needs one: enter the password, key passphrase, or one-time code

If `Connection failed` appears, see [Troubleshoot SSH sessions](/docs/en/desktop-ssh-troubleshooting).

**4. Save the connection**

Select the **Add SSH connection** button.

**5. Choose the project folder**

In the **Select remote folder** dialog, open the folder that contains your code, then select **Select folder**.

If you don't see the dialog, select **Choose folder** beside the environment selector. If a menu opens, select **Folders** if you see it, then the **Open a folder on** item for your connection.

**6. Answer the workspace trust dialog**

If Desktop asks `Trust this workspace?`, select **Trust workspace** if you trust the folder's contents.

**7. Start the session**

Type your task in the prompt box and press **Enter**.

### Open a dev server on the remote machine

To open the remote machine's dev server in your browser, [forward its port](/docs/en/desktop-ssh-troubleshooting) to your computer.

### Set the worktree folder on an existing connection

To choose where Desktop creates [worktrees](/docs/en/desktop) on a remote machine, follow these steps:

**1. Open the connection's settings**

In the [environment selector](/docs/en/desktop), hover over the connection under **SSH** or **Other machines**, and click the gear icon. If you see **Edit connection…**, select it.

**2. Enter the folder**

In the **Worktree folder** field, enter a folder on the remote machine, such as `~/worktrees`, and select **Save changes**.

On a Windows remote machine, or if your organization restricts which folders sessions may use, Desktop keeps worktrees inside the project folder.

### Check a new host key

A host key proves which machine you're connecting to. To check a new host key, compare the fingerprint that Claude Desktop or `ssh` shows with the machine's own fingerprint.

Desktop's dialog or the `ssh` message names the machine, which can be a jump host. To get that machine's own fingerprint, do one of the following:

* **Someone else manages the machine**: ask them for its host key fingerprint
* **You manage it, and it runs Linux or macOS**: run `ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub` on the machine, at its console or over a connection that you already trust. If you were shown an ECDSA or RSA key, replace `ed25519` with `ecdsa` or `rsa`.

If the fingerprints match, select **Trust and connect** or **Trust new key** in Desktop, or answer `yes` in the terminal.

> [!WARNING]
>
> If the fingerprints differ, or you can't check them, don't connect: something may be intercepting the connection.

### Use your SSH config, keys, or a jump host

Except in some cases on Windows, Claude Desktop connects by running the `ssh` program on your computer, so it uses your SSH config, keys, SSH agent, and jump host.

Enter the name of a `Host` entry in the **SSH host** field to connect with that entry's settings, such as `IdentityFile`, `CertificateFile`, `ProxyCommand`, and [`ProxyJump`](/docs/en/desktop-ssh-troubleshooting). Kerberos sign-in works too, if you've turned it on for the remote machine in your SSH config.

> [!NOTE]
>
> If you sign in with a Claude account on Windows, Desktop can use its built-in SSH client instead of `ssh`, for example when you installed Desktop from the Microsoft Store. To use setups such as `ProxyJump`, Kerberos, and SSH certificates (`CertificateFile`), [connect through Microsoft's OpenSSH client](/docs/en/desktop-ssh-troubleshooting).

Forwarding and `RemoteCommand` work differently from `ssh` in a terminal:

* **Forwarding**: Desktop turns off agent, port, and X11 forwarding on its connection to the remote machine. See [what can stay on](/docs/en/desktop-ssh-admin).
* **`RemoteCommand`**: Desktop skips it. If you use it to get into a container, see [Sessions in a container](/docs/en/desktop-ssh-troubleshooting).

## Use your plugins, MCP servers, skills, and hooks in an SSH session

Claude Desktop brings part of your setup to an SSH session, and you set up the rest on the remote machine.

### Plugins, connectors, and MCP servers from Desktop

In an SSH session, you can use plugins, connectors, and MCP servers from Claude Desktop as follows:

* **Plugins and skills**: when each session starts, Desktop copies most of your enabled [user-scope](/docs/en/plugins/install) plugins, and most of your Claude account's [plugins](/docs/en/plugins/install) and [skills](/docs/en/skills), to the remote machine. The session lists the plugins that Desktop omitted. If a plugin's hooks don't run in the session, see [Plugin hooks that don't run in an SSH session](/docs/en/desktop-ssh-troubleshooting).
* **[Connectors](/docs/en/desktop) from your Claude account**: these work while Desktop is connected to the remote machine
* **MCP servers from `claude_desktop_config.json`**: on the remote machine, install the commands that these servers run, because most of the servers start on that machine. If a server is missing from the session, [find out why](/docs/en/desktop-ssh-troubleshooting).

> [!WARNING]
>
> Desktop copies plugin and skill files as they are, and sends the arguments and `MCP_` environment variables of the MCP servers in `claude_desktop_config.json` to the remote machine. Keep secrets out of them unless you trust the machine with those secrets.

### Set up skills, hooks, MCP servers, and Git credentials

Claude Desktop doesn't copy the following from your computer, so set them up on the remote machine, then start a new session:

* **Skills in `~/.claude/skills/`**: copy the folder to `~/.claude/` on the remote machine
* **Hooks and settings in `~/.claude/settings.json`**: copy them into the same file on the remote machine. Copy your hook scripts too, and update the script paths in your hooks.
* **MCP servers in `~/.claude.json` or a project's `.mcp.json`**: add them to the same file on the remote machine, and on that machine install the commands that those servers run
* **Git credentials**: set up a credential on the remote machine for commands that need one, such as `git push`, because Desktop connects with SSH agent forwarding off

Only the SSH session itself is signed in through Desktop, so if a hook or script runs `claude`, [sign in to Claude Code](/docs/en/authentication) on the remote machine too. That sign-in is saved on the remote machine until you log out there.

## Leave a task running

When you close your laptop, go offline, or quit Claude Desktop, your task can keep running on the remote machine. If you archive or delete the session while Desktop is connected, the task stops.

The task stops if the remote machine restarts, or if that machine ends your processes when your SSH connection closes:

* **Linux remote machine**: ask the machine's administrator whether systemd-logind's `KillUserProcesses` setting is `yes` and applies to your user. If so, ask them to [exempt your user](/docs/en/desktop-ssh-admin).
* **[Windows remote machine](/docs/en/desktop-ssh-admin)**: with Microsoft's OpenSSH Server 9.5, your task keeps running when the connection closes. With another version or SSH server, keep Desktop connected while the task runs, unless you know that the SSH server lets a program outlive the connection that started it.

### Keep a task running overnight

With a Claude account, Claude Desktop signs Claude Code in on the remote machine, and a task waits or stops when that sign-in expires. Some plans and organizations get a sign-in that lasts up to 30 days. If yours does, it comes at your next sign-in to Desktop with an SSH connection saved.

Desktop doesn't show whether you have the longer sign-in, so do one of the following before you leave:

* **The task needs six hours or less**: before you close your laptop or quit Desktop, send your last message, then wait two minutes after Claude starts to respond, so that Desktop can renew the sign-in.
* **The task needs more than six hours**: keep Desktop running and connected, and your computer awake and online with the lid open, so that Desktop can renew the sign-in. For the machine and any jump host, use a login that doesn't ask for a password, passphrase, or code, so that Desktop can reconnect after a network loss.

Desktop doesn't show how much time the sign-in has left, so for a task that must not stop, start a [cloud session](/docs/en/desktop).

### Reduce permission prompts and questions

Claude can stop to ask you something in every permission mode. To have Claude ask less often while you're away, do one or both of the following:

* **Allow more steps**: choose [Auto mode](/docs/en/desktop), or add [allow rules](/docs/en/permissions) to `~/.claude/settings.json` on the remote machine
* **Deny steps that need your approval**: before you start the session, set [`permissions.denyInsteadOfPrompting`](/docs/en/settings-reference) to `true` in the remote machine's `~/.claude/settings.json`. Requires Claude Code v2.1.319 or later on the remote machine.

If you set the `permissions.denyInsteadOfPrompting` key, remove it when you're back. Until then, Claude Code denies steps that need your approval and [omits its question and plan tools](/docs/en/settings-reference).

### Prepare a task before you disconnect

The following can delay or end a task while you're away, or keep Claude Desktop from reconnecting to it:

* **Desktop updates**: update Desktop before you start a long task, because it can't always reconnect to a task that was running when it updated
* **Worktrees**: start the session without a [worktree](/docs/en/desktop), because edits in a worktree can fail while Desktop is disconnected
* **Folder restrictions**: if your organization restricts which folders sessions may use, keep Desktop connected, because Claude can otherwise fail to edit or read files
* **Workflows**: keep Desktop connected if the task starts a [workflow](/docs/en/workflows), because a new workflow can fail while Desktop is disconnected
* **Login nodes**: if your **SSH host** leads to several machines, such as a cluster's login nodes, save one machine's hostname instead, so Desktop reconnects to the machine running the task
* **[Connectors](/docs/en/desktop)**: keep Desktop connected if the task calls a connector, because connector calls usually go through Desktop and can fail while Desktop is disconnected

### Continue a task when you come back

To continue a task that you left running, open the task's SSH session in Claude Desktop.

If the task stopped before it finished, for example with `Claude Code on <host> stopped when its sign-in ended`, select **Try again** or send a message. If the session shows `Claude can’t edit files`, start a new session.

## Next steps

* [Troubleshoot SSH sessions](/docs/en/desktop-ssh-troubleshooting): look up what Desktop shows if a connection fails or a task stops
* [Manage SSH sessions for your organization](/docs/en/desktop-ssh-admin): restrict which SSH hosts people in your organization can connect to


Source: https://code.claude.com/docs/en/desktop-ssh-troubleshooting

# Troubleshoot SSH sessions in Claude Desktop

> Fix SSH connections that fail and SSH sessions that stop in Claude Desktop. Find the message that Desktop shows, then follow the steps for it.

If an [SSH session](/docs/en/desktop-ssh) in Claude Desktop fails to connect or stops, follow any instructions that you see in the message. If you see no instructions, or the message appears again, look up what it means (section: Find your message).

> [!NOTE]
>
> If you see `Blocked by policy` or a message about your organization's settings, send your organization's administrator the message and a link to [SSH for administrators](/docs/en/desktop-ssh-admin).
>
> If your organization runs Desktop on a third-party provider, such as Amazon Bedrock, some causes and steps differ, so also see the [third-party SSH guide](https://claude.com/docs/third-party/claude-desktop/ssh-remote-sessions).

## Find your message

To find your message's section, search this page for the error's title or the short reason after `Connection failed:`. If your message names a host, replace that name with `<host>` in your search.

If no section matches, start with one of the following:

* **An error titled `Couldn’t connect to <host>`**: if the error mentions a host key, see Changed or untrusted host key. Otherwise, try the connection in a terminal (section: Try an SSH connection in a terminal).
* **`Connection failed:` with a short reason, or only `Connection failed`**: try the connection in a terminal (section: Try an SSH connection in a terminal)
* **A session stopped**: see Stopped sessions

## Connection failures

To read the full error after a connection fails, select **View details** on the error card, or open **Technical details** under the **Test connection** button.

### No answer from the remote machine, or an unknown host name

These messages mean that your computer couldn't open an SSH connection to the remote machine:

* `Host did not respond`, or `<host> didn’t respond in time`
* `Host unreachable`, or `Couldn’t reach <host>`
* `Host name not found`, or `Couldn’t find <host>`
* `Connection refused`, or `The connection to <host> was refused`
* `Connection timed out`, `Network error`, `SSH handshake failed`, or `Host closed the connection`

If the machine takes more than 30 seconds to respond, or you reach it through a [jump host or a `ProxyCommand`](/docs/en/desktop-ssh), see Timeouts and jump host failures. Otherwise, or if you still see the message, try the connection in a terminal (section: Try an SSH connection in a terminal).

### Try an SSH connection in a terminal

To see whether a connection also fails outside Claude Desktop, run `ssh` in a terminal on your computer. On Windows, use PowerShell, because Desktop doesn't use the `ssh` in Git Bash or WSL.

If you see an `ssh` command under **View details** in the error, run that command.

Otherwise, build the command from the connection's settings:

**1. Open the connection's settings**

Open the [environment selector](/docs/en/desktop), hover over the connection under **SSH** or **Other machines**, and click the gear icon. If you see **Edit connection…**, select it.

**2. Run ssh with your values**

Run `ssh -v` with `-i` and the **SSH key (optional)** value, `-p` and the **SSH port** value, then the **SSH host** value, as in this example:

```bash theme={null}
ssh -v -i ~/.ssh/id_ed25519 -p 2222 devbox
```

If the key or port field is empty, omit `-i` or `-p`.

The `ssh` command has one of the following results:

* **`ssh` connects**: check whether you use one of the SSH setups that work in a terminal but not in Claude Desktop
* **`ssh` asks or warns about the host key**: check the host key (section: Check the host key from a terminal) before you answer
* **`ssh` isn't found in PowerShell**: follow the step that installs Microsoft's OpenSSH client under `ProxyJump`, Kerberos, and host key check messages on Windows
* **`ssh` fails too**: send the output to the remote machine's administrator or your network administrator

### Refused login

These messages mean that the remote machine refused your login:

* **`SSH key not accepted`, or `Check your username and SSH key for <host>`**: in the connection's settings, set **SSH host** to the `user@hostname` or `~/.ssh/config` name that you type after `ssh`. Set **SSH key (optional)** to any key file that you pass with `-i`.
* **`Password or code not accepted`, or `Sign in to <host> again`**: sign in again

If the machine still refuses the login, send its administrator your username, the `ssh -v` (section: Try an SSH connection in a terminal) output, and the fingerprint of any key that you sign in with. To print the fingerprint, run `ssh-keygen -l -f ~/.ssh/id_ed25519.pub` in a terminal on your computer, replacing `~/.ssh/id_ed25519.pub` with your own key file.

### Timeouts and jump host failures

If you see `Proxy or jump host didn’t connect` or `Check the proxy or jump host for <host>`, select **View details** to read the jump host's or `ProxyCommand`'s output. If the output doesn't show the cause, try the connection in a terminal (section: Try an SSH connection in a terminal).

Desktop can show `Change how you reach <host>’s jump host`, or a jump host that you reach through a `ProxyCommand` can ask for a password or code. In either case, replace or rewrite `ProxyCommand` in your computer's `~/.ssh/config`:

* **Switch to `ProxyJump`**: replace the `ProxyCommand` line with `ProxyJump <jump host>`
* **Keep `ProxyCommand`**: write the command as `ssh -W %h:%p <jump host>`, using `ssh` and not its absolute path. Move any other option, such as `-i` or `-o`, into the jump host's own `Host` entry.

If a connection times out, for example with `Connecting to <host> timed out`, increase `ConnectTimeout`:

**1. Choose a value for ConnectTimeout**

Jump host, `ProxyCommand`, and slow connections need these `ConnectTimeout` values:

* **You connect through a jump host or a `ProxyCommand`**: more than 90 seconds. Add any time that the jump host waits for you, such as for an approval on your phone.
* **The remote machine takes more than 30 seconds to respond**: more than its response time, because Desktop's default `ssh` timeout is 30 seconds

**2. Set ConnectTimeout**

In `~/.ssh/config` on your computer, set `ConnectTimeout` in the remote machine's `Host` entry. If you entered `user@hostname` in the **SSH host** field, name the entry `Host hostname`. Keep the entry above any `Host *` entry that sets `ConnectTimeout`, because `ssh` uses the first value that it finds for a host.

This example uses a jump host and a 120-second timeout:

```text theme={null}
Host devbox
  HostName devbox.internal.example.com
  User alice
  ProxyJump bastion.example.com
  ConnectTimeout 120
```

**3. Restart Desktop**

Quit and reopen Desktop.

If the remote machine itself waits at login for an approval on your phone, you have at most 75 seconds to approve, however high you set `ConnectTimeout`.

### Changed or untrusted host key

These messages mean that Claude Desktop refused the [host key](/docs/en/desktop-ssh) that a machine presented:

* `Host key changed or not trusted` or `Host key changed`
* `<host>’s host key is not trusted` or `<host>’s host key has changed`
* `SSH host key verification failed` or `Host denied (verification failed)`

> [!WARNING]
>
> A machine that was rebuilt or reinstalled presents a new key, and so does something that intercepts the connection. If you've connected before and nothing changed on the machine, don't connect.

Check the key before you connect again:

* **Desktop shows a Review new key button**: select it, and [compare](/docs/en/desktop-ssh) the fingerprint that Desktop shows with the machine's own. If they match, select **Trust new key**, which replaces every key saved for that host. Otherwise, select **Cancel** and don't connect. If someone else manages the machine, tell them which fingerprint Desktop showed you.
* **Desktop names a command or a setting**: trust a key only if its fingerprint [matches the machine's own](/docs/en/desktop-ssh), and do what Desktop says
* **Desktop shows no button, command, or setting, shows `Couldn’t show the new key`, or refuses the key again**: check the key from a terminal (section: Check the host key from a terminal)

#### Check the host key from a terminal

To see what `ssh` says about the host key, connect in a terminal (section: Try an SSH connection in a terminal) on your computer. Read which machine `ssh` names in its message, because the key can belong to a jump host between your computer and the remote machine.

The following are some ways that `ssh` responds to the host key:

| What `ssh` does | What to do |
| - | - |
| Asks whether to continue connecting | [Compare](/docs/en/desktop-ssh) the fingerprint that `ssh` shows with that machine's own. Answer `yes` only if they match. If they differ, or you can't check, don't connect. |
| Warns that the host key has changed | [Compare](/docs/en/desktop-ssh) the warning's fingerprint with that machine's own. If they differ, or you can't check, don't connect. Only if they match, find `Offending <type> key in <file>:<line>` in the warning, open that file in a text editor, and delete that line. Then run `ssh` again. |
| Refuses an unknown host key, without asking | Get that machine's `known_hosts` line from whoever manages it, not over the connection that you're checking. Add the line to your `known_hosts` file, with the name from `ssh`'s message as the line's hostname, and run `ssh` again. |
| Logs in, or asks for a password, without a question about the key | Don't enter a password. Check the keys that `ssh` already trusts. |

Once `ssh` accepts a key that you checked, try again in Claude Desktop. If Desktop refuses the key again, get Desktop's logs (section: Get Claude Desktop's logs).

#### Check the keys that `ssh` already trusts

Rerun the same `ssh` command with `-v -S none` added, and don't enter a password. In its output, a `Server host key:` line shows a fingerprint, and the next `Host '<name>' is known` line names the machine that it belongs to. [Compare](/docs/en/desktop-ssh) each fingerprint that you find with that machine's own.

* **A jump host has no `Server host key:` line**: run `ssh -v -S none <jump host>` too, and compare that fingerprint in the same way.
* **A fingerprint doesn't match, or you can't check it**: don't connect again. Remove the saved key: under `Host '<name>' is known`, the line `Found key in <file>:<line>` names the file that contains it. Run `ssh-keygen -R "<name>" -f <file>`. If you keep host keys in more than one file, remove the key from each. If you can't change a file, tell whoever manages your computer.
* **Every fingerprint matches**: retry in Desktop. If Desktop refuses the key again, get Desktop's logs (section: Get Claude Desktop's logs).

### Old encryption methods and `Incompatible SSH server`

If an SSH server or your own key uses an old encryption method, you see the warning `Claude may stop connecting to <host>` or the error `Incompatible SSH server`. To see which method it is, select **Details** in the warning or **View details** in the error.

Make the change for that method, then quit and reopen Claude Desktop:

* **`SSH key exchange`, or `no matching key exchange method`**: update OpenSSH on the server, or on the jump host if the text says `jump host`. Check that machine's `sshd_config` and the files in `/etc/ssh/sshd_config.d/`. Add `ecdh-sha2-nistp521`, which Claude Desktop accepts, to each `KexAlgorithms` line whose list doesn't start with `-`. If you edited any, reload `sshd`.
* **`SSH key type ssh-dss (DSA)`**: your SSH agent signs in with a DSA key. Add a new key, and leave the DSA key where it is, including in the agent, which may have your only copy. In PowerShell on your Windows computer:

  1. To create a key, run `ssh-keygen -t ecdsa -b 384` and accept the default file name. If it asks whether to overwrite a file, enter `n`, and use your existing `id_ecdsa` key for the next steps.
  2. To load the key into the SSH agent, run `ssh-add`.
  3. To add the key to each Linux or macOS server that you reach with the DSA key, run this command. Replace `<host>` with the connection's **SSH host** value. If the connection has an **SSH port** value, add `-p <port>` before the host. On a Windows server, add the line in `id_ecdsa.pub` to the account's `authorized_keys` file instead.

     ```powershell theme={null}
     cat ~/.ssh/id_ecdsa.pub | ssh -o PubkeyAcceptedKeyTypes=+ssh-dss <host> "(echo; cat) >> .ssh/authorized_keys"
     ```
  4. To check the new key, run `ssh <host>`, with the same `-p <port>` if you used it in step 3. If you're signed in without entering your account's password, the key works.

  The warning may stay until Claude Desktop ends support for DSA keys. From then on, it uses the new key.
* **`no matching` followed by `host key type`, `cipher`, or `MAC`**: ask the server's administrator to update its SSH server

### Remote setup failure after SSH login

These messages mean that the SSH login worked, but Claude Desktop couldn't copy Claude Code to `~/.claude/remote/` on the remote machine or start it there:

* `Remote setup failed` or `Setup didn’t finish`
* `Couldn’t set up Claude Code on <host>` or `Claude Code won’t start on <host>`

These codes, shown in square brackets in the message, have their own steps:

* **`[CLI_UNRESPONSIVE]`**: wait a minute, then try again
* **`[LINE_NOT_RUN]`**: do the checks that the message names. If a `ForceCommand` wrapper, a command filter, or a session recorder refuses Desktop's commands before your shell runs them, ask the machine's administrator to let your account's commands through unfiltered.

For any other message, check the [remote machine requirements](/docs/en/desktop-ssh).

If you see the message again, or it only says to try again or ask the machine's administrator, send that administrator the full message, code included, and Desktop's logs (section: Get Claude Desktop's logs).

## Stopped sessions

To continue a stopped task, see [Continue a task when you come back](/docs/en/desktop-ssh).

### Error cards in a session

Some error cards in an SSH session report a stopped session, a missing conversation, a lost connection, or a folder that macOS can block:

| Card title | What it means | What to do |
| - | - | - |
| `Session was interrupted` | The session stopped, for example because the Claude Code process on the remote machine ended | Select **Try again** or send `continue`, unless the card says to send your message again |
| `<host> doesn’t have this conversation` | Claude Code didn't find the conversation's [saved history](/docs/en/sessions), which is under `~/.claude/projects/` on the remote machine by default | Restore `~/.claude/projects/` if it's missing for your SSH user, for example by mounting the home directory, then select **Try again**. If you select **Start fresh**, the session can't return to the earlier conversation. |
| `Lost connection to Claude Code on <host>` | Claude Desktop can't tell whether Claude Code's work on the remote machine is still in progress | If the work must not run twice, first check on the remote machine whether it has finished. If you select **Continue here anyway**, Claude Code can repeat that work. Don't run `claude --resume` for the conversation on the remote machine, because the conversation's Claude Code process may still be running. |
| `Couldn’t access this folder`, or `Couldn’t open this path` when you browse for a folder, on a macOS remote machine | macOS can keep SSH logins out of folders under `~/Desktop`, `~/Documents`, and `~/Downloads` | Move the project out of `~/Desktop`, `~/Documents`, or `~/Downloads` to another folder in your home directory. Alternatively, an administrator of that Mac can turn on [**Allow full disk access for remote users**](https://support.apple.com/guide/mac-help/mchlp1066/mac) under **System Settings > General > Sharing > Remote Login**. That setting gives every remote user full access to the disk on that Mac. |

If the same card keeps coming back, get Desktop's logs (section: Get Claude Desktop's logs).

### Task stopped while you were away

While Claude Desktop is disconnected, a task can stop or wait, for example:

* **Claude Code's sign-in on the remote machine expired**: the task waits until Desktop reconnects, or stops with `Claude Code on <host> stopped when its sign-in ended`. To avoid this next time, follow [Keep a task running overnight](/docs/en/desktop-ssh).
* **Claude needs an approval or an answer from you**: to have Claude ask less often, see [Reduce permission prompts and questions](/docs/en/desktop-ssh)

To continue a task that stopped while you were away, open its session, then select **Try again** or send a message in the task's conversation.

> [!WARNING]
>
> If you continue a conversation from a terminal on the remote machine, don't run `claude --resume` for it while its Claude Code process is still running. Both processes then write to the same conversation. If you aren't sure, add the `--fork-session` flag, which continues in a copy of the conversation. Both processes still work on the same files.

### Reconnect after sleep or a network loss

If you see `Can’t reach <host>, and automatic retries have stopped.`, select **Retry**. If **Retry** fails, check whether `ssh` also fails in a terminal and follow the step for your result (section: Try an SSH connection in a terminal).

## SSH works in a terminal but not in Claude Desktop

The following SSH setups can work with `ssh` in a terminal and still fail to connect or work differently in Claude Desktop:

* `ProxyJump`, SSH certificates, or Kerberos, on Windows
* A `ProxyCommand` that needs shell variables or AWS credentials, on macOS or Linux
* A `RemoteCommand` that enters a container (section: Sessions in a container)
* Port forwarding (section: Reach a port on the remote machine)
* A macOS remote machine that connects to other devices on its local network (section: No route to host on a Mac's local network)

If you don't use any of these setups, get Desktop's logs (section: Get Claude Desktop's logs) to troubleshoot the connection.

### `ProxyJump`, Kerberos, and host key check messages on Windows

If you see one of these messages on Windows, Claude Desktop is connecting with its own built-in SSH client instead of Microsoft's OpenSSH client:

* `ProxyJump isn’t supported`, or `<host> needs a jump host, which Claude can’t use here`
* `Kerberos isn’t supported`, or `<host> needs Kerberos, which Claude can’t use here`
* `Host key can’t be checked`, or `Claude can’t check <host>’s key here`

The built-in client also ignores some settings in your SSH config, such as the `CertificateFile` setting.

To connect through Microsoft's OpenSSH client, follow these steps:

**1. Replace a Microsoft Store install**

If you installed Desktop from the Microsoft Store, install it with the download buttons on the [Desktop page](/docs/en/desktop) so that Desktop can use Microsoft's OpenSSH client.

**2. Check the OpenSSH client's version**

In PowerShell, run `ssh -V`. You need `OpenSSH_for_Windows_` and 9.4 or later in the output.

**3. Install or update the client**

If the output shows anything else, add the **OpenSSH Client** optional feature in Windows and install pending Windows updates, or install [Microsoft's newer OpenSSH build](https://learn.microsoft.com/en-us/troubleshoot/windows-server/system-management-components/upgrade-in-box-openssh-to-latest-openssh-release).

Then quit and reopen Desktop.

If you see the same message again and someone else manages your Windows computer, send them Desktop's logs (section: Get Claude Desktop's logs).

### `Proxy program not found`, or a `ProxyCommand` that works only in a terminal

On macOS and Linux, a `ProxyCommand` can work in your terminal and fail in Claude Desktop. It can lack an environment variable that your login shell doesn't export when Desktop starts. Export the variable in a shell startup file, such as `~/.zshrc`, then quit and reopen Desktop.

You can fix proxy program and AWS CLI errors on macOS and Linux in the following ways:

* **`Proxy program not found`, or `Install <host>’s proxy program, or fix its path`**: give the program's full path in the `ProxyCommand`, or export a `PATH` that includes its folder
* **`You must specify a region` or `Unable to locate credentials` from the AWS CLI**: if your shell exports `AWS_SESSION_TOKEN`, `AWS_SECURITY_TOKEN`, or `AWS_CREDENTIAL_EXPIRATION`, the `ProxyCommand` doesn't get the shell's AWS credentials, `AWS_REGION`, or `AWS_PROFILE`. In the `aws` command of your `ProxyCommand`, name a profile with `--profile`. The profile in `~/.aws/config` has to set a region and get credentials without input from you, such as with `credential_process`.

### Sessions in a container

To run a session inside a container that publishes no SSH port, connect with a `ProxyCommand`. If the `~/.ssh/config` entry that you connect with uses `RemoteCommand` to enter a container, the session runs on the machine that `ssh` logs in to, not in the container.

The following `~/.ssh/config` entry starts an SSH server in the container for each connection. Replace the Docker container `devbox`, its user `dev`, and the machine `build.example.com` with your own:

```text theme={null}
Host devbox-container
  User dev
  ProxyCommand ssh build.example.com docker exec -i devbox /usr/sbin/sshd -i
```

If your entry for `build.example.com` sets `RemoteCommand` or `RequestTTY`, take both out. After that, `ssh build.example.com` opens a shell on that machine, not in the container.

The container needs the OpenSSH server and a host key that persists across image rebuilds, and `ssh` must log in as the container user (`dev` here) without prompting you. Run `ssh devbox-container` in a terminal on your computer. Fix what it reports, and run it again until it opens a shell in the container without a prompt:

* **`ssh` reports `Cannot execute command-line and remote command.` or `Bad packet length`**: your entry for `build.example.com` still sets `RemoteCommand` or `RequestTTY`
* **`ssh` reports `Connection closed by UNKNOWN port 65535`**: to test the container's SSH server setup, run `ssh build.example.com docker exec devbox /usr/sbin/sshd -t` in the same terminal.
  * If it prints `Missing privilege separation directory: /run/sshd`, create that folder in the container.
  * If it prints `no hostkeys available` and the container has host keys, add `-u root` after `exec` in this command and in the entry.

Then enter `devbox-container` in the **SSH host** field.

### Reach a port on the remote machine

To open a dev server on the remote machine in your browser, forward its port in a terminal on your computer. Claude Desktop leaves port forwarding off on its connection to the remote machine.

This example forwards port 3000 on a remote machine that you reach with `ssh devbox`:

```bash theme={null}
ssh -N -L 3000:localhost:3000 devbox
```

Once connected, the command prints nothing. Leave it running, and open `http://localhost:3000`. If you need to specify an SSH port or a key to connect to the remote machine, pass the port with `-p` or the key with `-i`. If `ssh` prints `open failed: administratively prohibited`, ask the machine's administrator to enable `AllowTcpForwarding` in `sshd_config`.

### `No route to host` on a Mac's local network

On a macOS remote machine, macOS can block your session from the Mac's local network. A command that connects to another device on that network then fails with `No route to host`, even though it works over `ssh` in a terminal.

To let the session reach the network, ask an administrator of that Mac to [add the network to the Mac's allowed local networks](https://developer.apple.com/documentation/technotes/tn3179-understanding-local-network-privacy), then restart the Mac. Every program on the Mac can then reach that network. The setting requires macOS 15.5 or later.

## API, proxy, and certificate errors

Set the [proxy and CA variables](/docs/en/network-config) in `~/.claude/settings.json` on your Linux remote machine if it needs a proxy or CA certificate and you see one of these messages:

* `The connection from <host> to the API failed`
* `Claude Code on <host> couldn’t verify the API connection’s certificate`

An SSH session can start without the proxy and CA variables that you set in these files:

* `/etc/profile`
* `~/.profile`
* `~/.bash_profile`
* `~/.zprofile`
* `~/.zshrc`

Keep any keys already in `settings.json` when you add the variables.

This example sets a proxy and a [CA certificate file](/docs/en/network-config):

```json theme={null}
{
  "env": {
    "HTTPS_PROXY": "http://proxy.example.com:8080",
    "NODE_EXTRA_CA_CERTS": "/etc/ssl/certs/example-ca.pem"
  }
}
```

Then resend your message to Claude. If it still fails, start a new session. If the new session fails too, check whether another file sets a proxy or CA variable.

### Change a proxy or CA variable set outside `settings.json`

A session can still fail after you add the variables to `settings.json` (section: API, proxy, and certificate errors), or show `The proxy setting isn’t a valid URL`. Another file on your Linux remote machine may then set the same variable. That file's value can [take precedence](/docs/en/settings-reference) over the one in `settings.json`. To change the value in that file, follow these steps:

**1. List the remote machine's environment variables**

In a terminal on your computer, run `ssh devbox env`, with your own host in place of `devbox`.

**2. Change the variable**

If the output shows a proxy or CA variable, change it in the file that sets it, such as `~/.zshenv`, `/etc/environment`, or `~/.bashrc` on the remote machine.

**3. Stop Desktop's helper program so that sessions get the new value**

This step interrupts your running tasks. Quit Desktop and end the processes of the helper program that Desktop runs on the remote machine, as in the [steps that remove it](/docs/en/desktop-ssh-admin). Stop before the step that deletes the `~/.claude/remote/` folder.

## MCP servers that are missing or wait for sign-in

If an MCP server from `claude_desktop_config.json` is missing from an SSH session or doesn't start there, enter `/mcp` in the prompt box to open the **MCP servers** dialog. Select the server in the dialog and read its status line to see why.

### Sign in to an MCP server on an SSH host

To sign in to an MCP server whose status line reads `Needs a browser sign-in on <host>.`, get the server's sign-in link from a terminal on the remote machine. Then open the link in a browser on your computer.

The following steps are for a Linux remote machine and an MCP server whose entry in your computer's `claude_desktop_config.json` runs [`mcp-remote`](https://www.npmjs.com/package/mcp-remote) without an `env` block:

**1. Stop your server's mcp-remote processes**

In a terminal on the remote machine, list your `mcp-remote` processes:

```bash theme={null}
pgrep -u "$(id -un)" -af '^[^ ]*node [^ ]*/mcp-remote '
```

If any lines contain your server's URL, run `kill` with the PID at the start of each one.

**2. Run the server's command**

In the same terminal, run your server's command from `claude_desktop_config.json`, as in this example, and leave it running:

```bash theme={null}
npx mcp-remote https://mcp.example.com/mcp
```

**3. Approve the sign-in**

In your computer's browser, open the link printed under `Please authorize this client by visiting:` and approve the sign-in. When the browser redirects to an `http://localhost:` URL, copy the full URL and ignore any page load error.

**4. Send the localhost URL to mcp-remote**

In a second terminal on the remote machine, run this command, which shows no prompt, then paste the `http://localhost:` URL and press **Enter**:

```bash theme={null}
read -r url && printf 'url = "%s"\n' "$url" | curl --noproxy localhost -K -
```

The output includes `Authorization successful!`.

**5. Reconnect the server**

Press `Ctrl+C` in the first terminal. Then enter `/mcp` in Desktop's prompt box and select **Reconnect** in the server's row.

## Plugin hooks that don't run in an SSH session

When Claude Desktop copies a plugin to the remote machine, it can omit the plugin's [hooks](/docs/en/hooks), and those hooks don't run in SSH sessions. For example, Desktop omits them when your computer or the remote machine runs Windows.

> [!WARNING]
>
> If your organization relies on a hook to block actions, ask your administrator to [define the hook on the remote machine](/docs/en/desktop-ssh-admin).

You can make a plugin's hooks run in the following ways:

* **You see `<plugin> runs without its hooks on <host>` with a step to take**: follow the step, then start a new session
* **You see `A hook of the "<plugin>" plugin gave no usable answer`**: on the remote machine, install the programs that the hook's command calls, such as `python3` or `jq`
* **The plugin comes from your organization**: ask your organization's administrator to [define the hook on the remote machine](/docs/en/desktop-ssh-admin)
* **Any other plugin, unless your organization relies on its hook to block actions**: install the plugin on the remote machine (section: Install a plugin on the remote machine). If your organization [limits hooks](/docs/en/desktop-ssh-admin), ask your administrator to [add the hook to managed settings](/docs/en/desktop-ssh-admin) instead.

### Install a plugin on the remote machine

To run a plugin's hooks in SSH sessions, [install the plugin](/docs/en/plugins/install) in a terminal on the remote machine, from the plugin marketplace that you used on your computer. If the terminal doesn't find the `claude` command, [install Claude Code](/docs/en/setup) on that machine first, because the Claude Code that Desktop installs there isn't on your `PATH`. Then start a new session and check that the hook runs.

## Get Claude Desktop's logs

To get `ssh.log`, Desktop's record of its SSH connections, open **Help > Troubleshooting** and select the item for your system:

* **macOS**: **Show Logs in Finder**
* **Windows**: **Show Logs in File Explorer**
* **Linux**: **Show Logs in File Manager**

Desktop saves a zip file of its logs in your Downloads folder.

> [!WARNING]
>
> Look through the files before you send them, because they can include names and other details from your environment.

Send the zip file to whoever manages the remote machine, and tell them which host failed and when, because the logs may not name the host. If you manage the machine yourself, see [Still stuck?](/docs/en/desktop).

## Related resources

* [SSH sessions in Claude Desktop](/docs/en/desktop-ssh)
* [Manage SSH sessions for your organization](/docs/en/desktop-ssh-admin)
* [SSH sessions with a third-party provider](https://claude.com/docs/third-party/claude-desktop/ssh-remote-sessions)


Source: https://code.claude.com/docs/en/desktop-linux

# Claude Desktop on Linux (beta)

> Install and update the Claude desktop app on Ubuntu and Debian

> [!NOTE]
>
> Linux support for the Claude desktop app is in beta.

The desktop app on Linux gives you Chat, Cowork (section: Cowork requirements), and Claude Code. In the desktop app, Claude Code has parallel sessions, visual diff review, an integrated terminal and editor, and live app preview. See [Use Claude Code Desktop](/docs/en/desktop) for the feature reference.

## Requirements

* A Debian-based distribution: Ubuntu 22.04 or later, or Debian 12 or later
* x86\_64 or arm64

Other Debian-based distributions that meet these requirements may work but aren't officially tested. On distributions that aren't Debian-based, such as Fedora or Arch, run the [CLI](/docs/en/setup) instead. If you work on Windows with WSL 2, install the Windows desktop app and run sessions inside your distribution; see [Claude Code Desktop in WSL](/docs/en/desktop-wsl).

### Cowork requirements

Cowork is the part of the desktop app for [longer agentic work](https://claude.com/docs/cowork/overview). On Linux, Cowork runs those tasks in a virtual machine that the desktop app hosts with QEMU and KVM. To use Cowork, your machine needs:

* **Hardware virtualization**: turned on in your firmware settings. Without it, Cowork reports "Cowork requires hardware virtualization (KVM)".
* **QEMU and UEFI firmware**: `qemu-system-x86`, `ovmf`, and `virtiofsd` on x86\_64, or `qemu-system-arm`, `qemu-efi-aarch64`, and `virtiofsd` on arm64. `apt install claude-desktop` installs them by default as recommended packages. If you installed with `--no-install-recommends`, or your system is a minimal image that skips recommended packages, Cowork reports "Cowork requires QEMU" and shows the `apt install` command to run. Ubuntu 22.04 has no `virtiofsd` package; the app uses a bundled copy there.
* **Access to `/dev/kvm`**: add your user to the `kvm` group with `sudo usermod -aG kvm $USER`, then log out and back in. Some desktop environments grant the logged-in user access to `/dev/kvm` without the group, but Cowork also needs `/dev/vhost-vsock`, which only `kvm` group members can open. Join the group even if `/dev/kvm` already works for you.

The app checks these requirements once at launch: restart it after installing packages, and log out and back in after joining the group. If `/dev/vhost-vsock` is missing and your running kernel has no module directory under `/lib/modules`, Cowork reports that the kernel doesn't include the virtualization support Cowork needs and that it can't be added manually. This combination is common on ChromeOS and in container-based Linux environments.

## Install

Install from Anthropic's apt repository so that updates arrive through your system's regular package updates. Open a terminal and run the commands in each step.

**1. Add Anthropic's apt repository**

This step downloads the signing key with `curl` and verifies it with `gpg`, which fresh Debian and Ubuntu installations may not include. If either command reports `command not found`, install both first:

```bash theme={null}
sudo apt install curl gnupg
```

Download Anthropic's signing key:

```bash theme={null}
sudo curl -fsSLo /usr/share/keyrings/claude-desktop-archive-keyring.asc https://downloads.claude.ai/claude-desktop/key.asc
```

The command prints nothing when it succeeds and a `curl:` error when it doesn't. A missing or wrong key makes `apt update` fail later with `NO_PUBKEY BAA929FF1A7ECACE`, so confirm the key downloaded and belongs to Anthropic before continuing:

```bash theme={null}
gpg --show-keys /usr/share/keyrings/claude-desktop-archive-keyring.asc
```

The only fingerprint gpg prints should be `31DDDE24DDFAB679F42D7BD2BAA929FF1A7ECACE`. If gpg reports that the file can't be opened or contains no valid OpenPGP data, the download failed or returned the wrong content. Confirm your network can reach `downloads.claude.ai`, then rerun the download command.

Register the repository:

```bash theme={null}
echo "deb [arch=amd64,arm64 signed-by=/usr/share/keyrings/claude-desktop-archive-keyring.asc] https://downloads.claude.ai/claude-desktop/apt/stable stable main" | sudo tee /etc/apt/sources.list.d/claude-desktop.list
```

**2. Install the package**

```bash theme={null}
sudo apt update && sudo apt install claude-desktop
```

**3. Launch and sign in**

Launch **Claude** from your application launcher, or run `claude-desktop` from a terminal, and sign in with your Anthropic account.

The Linux app signs in the same way as on macOS and Windows: with a claude.ai subscription, or through your organization's SSO. To use Desktop with a Claude API key, Amazon Bedrock, Google Cloud's Agent Platform, Microsoft Foundry, or an LLM gateway instead, see [Claude Desktop on 3P](https://claude.com/docs/third-party/claude-desktop/overview). For proxy servers and custom certificate authorities in those deployments, see [network configuration](/docs/en/network-config).

### Install from a downloaded file

If you can't install through the apt repository, download the `.deb` package directly from the repository's package pool. This command looks up the newest package for your architecture in the repository index, then downloads it to the current directory:

```bash theme={null}
curl -fLO "https://downloads.claude.ai/claude-desktop/apt/stable/$(curl -s "https://downloads.claude.ai/claude-desktop/apt/stable/dists/stable/main/binary-$(dpkg --print-architecture)/Packages" | grep '^Filename: pool/main/c/claude-desktop/claude-desktop_' | sort -V | tail -n 1 | cut -d' ' -f2)"
```

If the command fails with `Remote file name has no length`, the lookup returned no package path. This can mean the repository index couldn't be fetched, for example when your network blocks `downloads.claude.ai`, or that no package exists for your architecture. Confirm that your network can reach `downloads.claude.ai` and that `dpkg --print-architecture` prints `amd64` or `arm64`; the repository doesn't publish packages for other architectures.

To install without registering Anthropic's apt repository, first create `/etc/default/claude-desktop` with the line `CLAUDE_DESKTOP_ADD_REPO="false"`. Without the repository, apt doesn't deliver new versions; to update, re-run the download command and reinstall, or register the repository (section: Install) later.

Then open the downloaded file with your software installer, such as GNOME Software, or install it with apt from the directory that contains the downloaded file:

```bash theme={null}
sudo apt install ./claude-desktop_*.deb
```

If apt reports `E: Unsupported file ./claude-desktop_*.deb given on commandline`, the pattern didn't match a `.deb` file in the current directory. Confirm the download completed, then run the command again from the directory that contains the file.

The `.deb` contains Anthropic's signing key and installs it at `/usr/share/keyrings/claude-desktop-archive-keyring.asc`, so you don't need to download the key yourself. Unless you turned registration off with `CLAUDE_DESKTOP_ADD_REPO`, the package also registers the apt repository at `/etc/apt/sources.list.d/claude-desktop.list`, so future updates arrive with your system's regular package updates.

## Update

The desktop app doesn't update itself on Linux. Updates arrive with your system's regular package updates:

```bash theme={null}
sudo apt update && sudo apt upgrade
```

Your distribution's graphical software updater will also pick up new versions.

## Uninstall

```bash theme={null}
sudo apt remove claude-desktop
```

Uninstalling the package also removes the repository entry and signing key it registered. If you added the repository entry yourself with the Add Anthropic's apt repository (section: Install) step, remove it too:

```bash theme={null}
sudo rm /etc/apt/sources.list.d/claude-desktop.list
```

## Troubleshoot

### Unable to locate package claude-desktop

If `sudo apt install claude-desktop` fails with `E: Unable to locate package claude-desktop`, apt didn't find the repository you added. Check the following:

* Run `sudo apt update` after adding the repository. `apt install` on its own doesn't see a repository you added after the last time you ran `apt update`.
* Confirm the repository entry was written. `cat /etc/apt/sources.list.d/claude-desktop.list` should show the `deb` line from the Add Anthropic's apt repository (section: Install) step. If the file is empty or missing, run that step again.
* Confirm your architecture is supported. `dpkg --print-architecture` should print `amd64` or `arm64`. The repository doesn't publish packages for other architectures.
* Run `sudo apt update` again and check its output for errors related to `downloads.claude.ai`. A network or key error there means the repository was added but couldn't be reached or verified.

If the repository is in place and reachable and the package is still not found, install from a downloaded file instead.

### Unmet dependencies

If `apt` stops with `The following packages have unmet dependencies` or `Unsatisfied dependencies`, read which dependency it names:

* `libc6 (>= 2.34)`: your distribution is older than the package supports. Ubuntu 20.04 ships `libc6` 2.31. Upgrade to Ubuntu 22.04 or later, or Debian 12 or later.
* All missing dependencies show `not installable` with an `:amd64` or `:arm64` suffix: you downloaded the `.deb` for a different architecture than your machine's. Run `dpkg --print-architecture` and download the matching `.deb`, or install from the apt repository, which selects the package for your architecture.

### Running as root without `--no-sandbox` is not supported

If `claude-desktop` exits with this message, you launched it as root. Log in as a regular user and launch it from there.

### Your sign-in won't be saved on this device

Claude Desktop saves your sign-in in your desktop's keyring, such as GNOME Keyring or KDE Wallet. If it can't reach an unlocked keyring, your sign-in isn't saved and you sign in again each time you launch the app. You can fix these keyring problems:

* **No keyring installed, on a desktop other than KDE Plasma**: if you installed with `--no-install-recommends`, or on a minimal image that skips recommended packages, apt didn't install a keyring. Install GNOME Keyring with `sudo apt install gnome-keyring`.
* **KDE Plasma with GNOME Keyring also installed**: KDE Wallet comes with the Plasma desktop. The two keyrings conflict, and Claude Desktop can show this notice even though KDE Wallet works. Remove the extra one with `sudo apt remove gnome-keyring`, then restart your computer.
* **Keyring installed but locked**: unlock it.

After the fix, restart the app and sign in. Then quit and launch it again to confirm the app opens with you still signed in.

### Cowork isn't available

If Cowork shows one of these messages, fix the requirement it names, then restart the app:

* **Cowork requires QEMU**: install the QEMU and UEFI firmware packages (section: Cowork requirements) the message lists.
* **Cowork requires hardware virtualization (KVM)**: turn on hardware virtualization (section: Cowork requirements) in your firmware settings.
* **Claude doesn't have permission to use virtualization (/dev/kvm)**: add your user to the `kvm` group (section: Cowork requirements), then log out and back in.
* **Cowork requires the `vhost_vsock` kernel module**: run `sudo modprobe vhost_vsock`, then restart the app. That loads the module for the current boot only. To load it on every boot, run `echo vhost_vsock | sudo tee /etc/modules-load.d/vhost_vsock.conf`.

## What's not in the Linux beta yet

* **Computer Use**: [app and screen control](/docs/en/desktop) isn't available on Linux.
* **Quick Entry global hotkey**: works on X11. On native Wayland it requires your desktop environment's GlobalShortcuts portal.
* **Fedora and RHEL**: only Debian-based distributions are supported today.

For anything not yet available in the desktop app, the [CLI](/docs/en/quickstart) runs the same Claude Code engine and supports a wider range of Linux distributions; see the [system requirements](/docs/en/setup).


Source: https://code.claude.com/docs/en/desktop-wsl

# Claude Code Desktop in WSL

> Run Code sessions inside a WSL 2 distribution on Windows

On Windows, the Code tab can run a session inside a WSL 2 distribution instead of on Windows itself. The session's Claude Code process, its tools, and git all execute inside the distribution, using its Linux toolchain and native Linux paths, the same environment your project targets.

Use a WSL session when your repository lives inside the distribution's filesystem. Working on those files from Windows goes through a network filesystem, which is slow and breaks file watching; running the session inside the distribution avoids both.

## Requirements

* Windows 10 or 11 with [WSL 2](https://learn.microsoft.com/windows/wsl/install). WSL 1 isn't supported.
* At least one installed distribution (for example, Ubuntu).
* `git` installed inside the distribution.

## Start a WSL session

**1. Pick a distribution**

Start a new session in the Code tab, then pick one of your installed WSL 2 distributions:

* **With the prompt box in the middle of the window**: open the **Runs on** menu, the second control under the box, then the **Other machines** submenu. If the **Runs on** menu is hidden, open the folder menu, the first control, and look under **Environments > Other machines**.
* **With the prompt box anywhere else**: open the [environment selector](/docs/en/desktop) under the box, or above it in the [earlier layout](/docs/en/desktop), and look under **WSL**

**2. Choose a folder**

The session starts in the distribution's home directory. Use the folder picker to choose a project folder. Browsing happens inside the distribution, with Linux paths like `/home/you/project`.

**3. Trust the folder**

The first session in a folder shows the workspace trust dialog. You grant trust per distribution and folder. A folder you trust in one distribution isn't trusted in another distribution or at the same path on Windows.

The first session in a distribution takes a little longer while Claude sets up inside it. You can also open a `\\wsl.localhost\...` folder from the normal folder picker, and it reopens inside that distribution.

## What works in a WSL session

Parallel sessions, side chats, visual diff review, branch and pull request status, and worktrees all work, backed by the git and toolchain inside the distribution. "Open in editor" opens VS Code connected to the distribution through [Remote - WSL](https://code.visualstudio.com/docs/remote/wsl).

If a Desktop feature is unavailable or limited in a WSL session, check whether it's one of these:

* **Terminal and connectors**: your session may lack the [integrated terminal](/docs/en/desktop), [connectors](/docs/en/desktop), or both. See If the terminal or connectors are unavailable.
* **[Plugins](/docs/en/desktop)**: not available in WSL sessions
* **File editing**: if the [file pane](/docs/en/desktop) is view-only, ask Claude to edit the file
* **Attachments**: if the **+** menu shows **Add image** in place of **Add files or photos**, you can attach only images. See [Add files and context to prompts](/docs/en/desktop).

### If the terminal or connectors are unavailable

You can't turn on the integrated terminal or connectors for a WSL session in settings:

* **Claude account**: [update Desktop](/docs/en/desktop)
* **[Third-party provider](/docs/en/third-party-integrations)**: before Claude Desktop v7.37095.0, the **Connectors** entry in the **+** menu is grayed out in WSL sessions, and from that version on you can use it. If [your version](/docs/en/desktop) is earlier, select **Help > Check for Updates…**, or ask your administrator to update Desktop if you don't see that item. For a Microsoft Store install, update in the Store.

## Managed devices

On devices managed by an organization, WSL sessions may be unavailable. If session start fails with a message that the device is managed, that's controlled by your administrator. Administrators: see [how settings reach devices](/docs/en/admin-setup) in the deployment guide.


Source: https://code.claude.com/docs/en/desktop-scheduled-tasks

# Schedule recurring tasks in Claude Code Desktop

> Set up scheduled tasks in Claude Code Desktop to run Claude automatically on a recurring basis for daily code reviews, dependency audits, or morning briefings.

Scheduled tasks start a new session automatically at a time and frequency you choose. Use them for recurring work like daily code reviews, dependency update checks, or morning briefings that pull from your calendar and inbox.

The Desktop app's **Scheduled tasks** page lists both local scheduled tasks and [cloud scheduled tasks](/docs/en/routines), formerly routines:

* **Local task**: runs on your machine with direct access to your files and tools, but only fires while the app is open and your computer is awake
* **Cloud task**: runs even when your computer is off, and can also start on API calls or GitHub events

This page covers local scheduled tasks; for cloud scheduled tasks and their trigger options, see [Automate work with scheduled tasks](/docs/en/routines).

> [!NOTE]
>
> If your app shows the feature under its [earlier name](/docs/en/routines), click **Routines** wherever this page says **Scheduled** and **New routine** where it says **New task**.

## Compare scheduling options

Claude Code offers three ways to schedule recurring or one-off work:

| | [Cloud](/docs/en/routines) | [Desktop](/docs/en/desktop-scheduled-tasks) | [`/loop`](/docs/en/scheduled-tasks) |
| :- | :- | :- | :- |
| Runs on | Cloud, Anthropic-managed by default | Your machine | Your machine |
| Requires machine on | No | Yes | Yes |
| Requires open session | No | No | Yes |
| Persistent across restarts | Yes | Yes | Restored on `--resume`, with [exceptions](/docs/en/scheduled-tasks) |
| Access to local files | No (fresh clone) | Yes | Yes |
| MCP servers | Connectors configured per task | [Config files](/docs/en/mcp) and connectors | Inherits from session |
| Permission prompts | [Auto mode](/docs/en/routines) by default | Configurable per task | Inherits from session |
| Customizable schedule | Yes | Yes | Yes |
| Minimum interval | 1 hour | 1 minute when Claude sets it, [1 hour in the forms](/docs/en/desktop-scheduled-tasks) | 1 minute |

> [!TIP]
>
> Use **cloud tasks** for work that should run reliably without your machine. Use **Desktop tasks** when you need access to local files and tools. Use **`/loop`** for quick polling during a session.

> [!NOTE]
>
> By default, local scheduled tasks run against whatever state your working directory is in, including uncommitted changes. To give each run its own [isolated Git worktree](/docs/en/desktop) instead, select **Worktree** in the task's **Edit** form (section: Manage scheduled tasks) after you create it. The checkbox is available when the task's folder is a Git repository.

## Create a scheduled task

Local scheduled tasks require Claude Desktop 1.1.5368 or later.

**1. Open the Scheduled tasks page**

In the [**Code** tab](/docs/en/desktop), click **Scheduled** in the sidebar or in the sidebar's **More** menu. If the sidebar shows **Routines** instead of **Scheduled**, click **Routines**, then click **New routine**, and continue with Full-page form.

**2. Start a new task**

Click **New task** or **New** to open the **New scheduled task** dialog. Check for these screens before you continue:

* If a menu with **Set up manually** opens, select **Set up manually** to open the dialog.
* If a menu with **Local** and **Cloud** opens, or a full page opens in place of the dialog, go to Full-page form.

**3. Name the task**

Enter a name in the **Name** field. Desktop converts it to lowercase kebab-case and uses it as the task's folder name on disk, so the name must be unique across your tasks.

**4. Write the instructions**

In the box below the name, enter what Claude should do when the task runs.

**5. Turn on Only on this computer**

Skip past the **Trigger** card for now and expand **Advanced settings** below it. On the **General** tab, turn on **Only on this computer**. With it on, the task runs on your machine in a local folder.

If the switch is unavailable, clear the repository or the GitHub event or API trigger, because those make the task a [cloud scheduled task](/docs/en/routines).

**6. Pick the local folder**

In the **Local folder** row, select a folder. **Create** stays unavailable until you pick one.

**7. Set the schedule**

Back in the **Trigger** card, select a schedule preset (section: Schedule options).

**8. Choose the permission mode and model**

In the instructions box's toolbar, select a permission mode (section: Permissions for scheduled tasks) and model.

* **Permission mode**: if you leave it unchanged, runs use your Claude Code settings.
* **Model**: when **Only on this computer** is on and your account can use a model your organization set in [managed settings](/docs/en/managed-settings), the menu button shows **Default** and that model's name. For example, if your organization set Sonnet 4.6, you see **Default · Sonnet 4.6**. Where Desktop can't name the model, the button reads **Default · Set by admin** instead.

  If you then keep **Default**, Desktop starts runs with your organization's model. A catch-up run (section: Missed runs) that starts as the app opens can use the [runtime default for your account](/docs/en/model-config) instead.

**9. Create the task**

Click **Create**. If you haven't trusted the folder yet, Desktop asks you to trust it at this point. The task's detail page opens.

If the model menu read **Default · Set by admin** and you want the model's name, click **Run now** on the detail page to run the task at once. Then open the run's session (section: Find a run's session), where the row under the prompt box shows the model's name.

On the detail page, click the pencil icon to open the **Edit** form (section: Manage scheduled tasks). There you can change the **Description** that Desktop filled in from your instructions, select **Worktree**, or switch the schedule to **Manual** or **Custom**.

You can also create a task by describing what you want in any [local Desktop session](/docs/en/desktop). For example, "set up a daily code review that runs every morning at 9am" creates a recurring task. A request like "remind me at 3pm tomorrow to check the deploy" creates a one-time task that disables itself after it fires.

### Full-page form

If a menu with **Local** and **Cloud** opens, select **Local**. A page titled **New local routine** or **New local scheduled task** opens. Fill in its fields:

* **Name**: enter a name that is unique across your tasks.
* **Description**: enter one.
* **Instructions**: enter what Claude should do when the task runs. In the same box, select the permission mode, the model, and the folder the task runs in.
* **Schedule**: select one of the schedule options.

If **Create** is unavailable, hover over it to see what the form still needs. Click **Create**, and the task's detail page opens.

## Schedule options

When you turn on **Only on this computer** under **Advanced settings**, the **Trigger** card offers Hourly, Daily, Weekdays, and Weekly.

To get **Manual** or **Custom** for such a task, open its **Edit** form (section: Manage scheduled tasks) after you create it. That form and the full-page form offer these six options:

* **Hourly**: runs every hour
* **Daily**: runs every day at the local time you pick
* **Weekdays**: same as Daily but skips Saturday and Sunday
* **Weekly**: shows a time picker and a day picker
* **Manual**: no schedule, only runs when you click **Run now**. Useful for saving a prompt you trigger on demand
* **Custom**: runs on a cron expression that you enter and that is evaluated in your local time, such as `0 9 * * *` for 9:00 AM each day. Write days of the week and months as numbers, since their names aren't accepted. Sunday is `0`, not `7`. The form rejects an expression that runs more often than once per hour.

You can also ask Claude in a local Desktop session to set the schedule. Claude isn't held to the once-per-hour limit and can set a single run at a future time. For example, ask "run the test suite every 30 minutes" or "next Monday at 9am, summarize the pull requests merged since Friday."

## How scheduled tasks run

Local scheduled tasks run on your machine. Desktop checks the schedule every minute while the app is open and starts a fresh session when a task is due, independent of any manual sessions you have open. Each task gets a small delay of a few minutes after the scheduled time to stagger API traffic. The delay is deterministic: the same task always starts at the same offset.

Tasks only run while the desktop app is running and your computer is awake. If your computer sleeps through a scheduled time, the run is skipped. To prevent idle-sleep, turn on **Keep computer awake** in **Settings > Desktop app** or **Settings > This computer > System**. Closing the laptop lid still puts it to sleep.

> [!NOTE]
>
> For tasks that need to run even when your computer is off, or that should trigger on an API call or GitHub event, create a [cloud scheduled task](/docs/en/routines) instead.

If a task's model [requires usage credits](/docs/en/model-config) on your plan, Desktop can skip its runs, including **Run now**. To run the task again, open its detail page (section: Manage scheduled tasks), then switch the model or choose to continue with usage credits.

### Find a run's session

To open the session a run started, go to the task's detail page (section: Manage scheduled tasks) and click that run's row in the **History** list.

The sidebar's session list can show a **Scheduled** group as well, with one row per task. To open the session of a task's latest run, click the task's row in that group. To show the group, [check which layout you have](/docs/en/desktop):

* **Current layout**: open the [**Group and sort** menu](/docs/en/desktop), select **Show**, then select **Scheduled**. The group starts collapsed, so click its heading to expand it.
* **Earlier layout**: the group is in the session list with nothing to turn on

In a run's session, you can see what Claude did, review changes, and respond to permission prompts.

## Missed runs

When the app starts or your computer wakes, Desktop checks whether each task missed any runs in the last seven days. If it did, Desktop starts exactly one catch-up run for the most recently missed time and discards anything older. A daily task that missed six days runs once on wake. Desktop shows a notification when a catch-up run starts.

Keep this in mind when writing prompts. A task scheduled for 9am might run at 11pm if your computer was asleep all day. If timing matters, add guardrails to the prompt itself, for example: "Only review today's commits. If it's after 5pm, skip the review and post a summary of what was missed."

## Permissions for scheduled tasks

Each task has its own [permission mode](/docs/en/desktop), which you set when creating or editing the task. Allow rules from `~/.claude/settings.json` also apply to scheduled task sessions. When a run is stalled on a permission prompt, find the run's session (section: Find a run's session) and answer the prompt there.

To avoid stalls, click **Run now** after creating a task, watch for permission prompts, and select "always allow" for each one. Future runs skip most of those prompts. You can review and revoke these approvals from the task's detail page. If you select "always allow" on a file edit in the task's folder, only that session moves to **Accept edits**, so set the task's permission mode to **Accept edits**.

MCP tools marked [`requiresUserInteraction`](/docs/en/mcp) prompt on every call and don't offer an always-allow option. Runs that call these tools stall each time.

## Manage scheduled tasks

In the **Code** tab, click **Scheduled** in the sidebar, then click a task in the list to open its detail page. From here you can:

* **Run now**: start the task immediately without waiting for the next scheduled time
* **Status**: toggle between Active and Paused to pause or resume scheduled runs
* **Edit**: change the instructions, schedule, folder, or other settings
* **Review history**: see every past run, including skipped runs. Hover a skipped entry to see why: your computer was asleep, the previous run was still in progress, or other scheduled tasks were already running. Click **Show more** to load older entries.
* **Review allowed permissions**: see and revoke saved tool approvals for this task from the **Always allowed** panel
* **Delete**: remove the task. The sessions the task created are [archived](/docs/en/desktop), not deleted. The folder holding the task's `SKILL.md` file stays on disk at `~/.claude/scheduled-tasks/<task-name>/`, or at `scheduled-tasks/<task-name>/` under [`CLAUDE_CONFIG_DIR`](/docs/en/env-vars) if you set that variable. To remove that folder, delete it yourself.

You can also manage tasks by asking Claude, letting a task update itself, or editing a task's prompt on disk:

* **Ask Claude**: list, create, edit, and pause tasks by asking Claude in a local Desktop session. For example, "pause my dependency-audit task" or "show me my scheduled tasks."
* **Let a task update itself**: for a task to change its own schedule or prompt with the `update_scheduled_task` MCP tool, click **Run now** and approve the call each time
* **Edit the prompt on disk**: open `~/.claude/scheduled-tasks/<task-name>/SKILL.md`, or `scheduled-tasks/<task-name>/SKILL.md` under [`CLAUDE_CONFIG_DIR`](/docs/en/env-vars) if you set that variable. The file uses YAML frontmatter for `name` and `description`, with the prompt as the body. Changes take effect on the next run. Schedule, folder, and enabled state are not in this file: change them through the Edit form or ask Claude.

If a local one-time task that has already run isn't on the **Scheduled tasks** page, click the sort icon above the list and select **Include completed**.

## Related resources

* [Cloud scheduled tasks](/docs/en/routines): run tasks in the cloud on a schedule, via API call, or in response to GitHub events, even when your computer is off
* [Run prompts on a schedule](/docs/en/scheduled-tasks): session-scoped scheduling with `/loop` in the CLI
* [Claude Code GitHub Actions](/docs/en/github-actions): run Claude on a schedule in CI instead of on your machine
* [Use Claude Code Desktop](/docs/en/desktop): the full Desktop app guide


Source: https://code.claude.com/docs/en/desktop-ios-simulator

# Test iOS apps in the simulator

> Claude Code Desktop opens your app in the iOS Simulator pane when Claude builds, runs, or checks it.

> [!NOTE]
>
> The iOS Simulator pane is in public beta in Claude Code Desktop on macOS. It's available on Pro, Max, Ultra, Team, and Enterprise plans, except in Enterprise organizations that have a HIPAA configuration enabled. It isn't available if you use a [third-party provider](/docs/en/third-party-integrations).

The iOS Simulator pane shows your app running in Apple's iOS Simulator next to your conversation in Claude Code Desktop. When Claude builds, installs, launches, or checks your app in a simulator, the pane opens automatically and streams the device screen live. Use it to watch Claude run and test your app, or to tap through the app yourself while Claude keeps working.

In the desktop app, Claude controls the simulator directly, so you don't need [computer use](/docs/en/desktop) and can keep using your screen. From the CLI, Claude reaches the iOS Simulator through [computer use](/docs/en/computer-use) instead.

## Requirements

The simulator pane uses Apple's simulator tooling, which the desktop app doesn't include. Before starting a session, make sure you have:

* Claude Desktop v1.24012.0 or later
* A Mac with macOS 15 or later
* [Xcode](https://developer.apple.com/xcode/) with the iOS platform installed, which provides the simulator devices. If Xcode lists no simulators yet, see The simulator pane says no simulators were found
  * Xcode 26.x or Xcode 27 is recommended, and the pane works with either. If you have more than one Xcode installed, see Choose which Xcode the simulator pane uses
  * To test on an iPhone Duo, you need Xcode 27.1 or later. See Test your app on an iPhone Duo for what else you need.
  * To test on an Apple TV or Apple Vision Pro simulator, see Test a tvOS or visionOS app for what else you need

> [!NOTE]
>
> On this page, "device" refers to a simulated iPhone or iPad, not physical hardware. You manage these simulator devices in Device Hub on Xcode 27, or under **Window > Devices and Simulators** on Xcode 26 and earlier.

Claude needs a [local session](/docs/en/desktop) to use the simulator pane.

### Choose which Xcode the simulator pane uses

If you have more than one Xcode installed, such as Xcode 26.x alongside Xcode 27, the pane uses whichever one `xcode-select` points at. To use a different install, select it by its path.

For example, if the Xcode you want is installed as `/Applications/Xcode-26.4.app`, run this in Terminal:

```bash theme={null}
sudo xcode-select -s /Applications/Xcode-26.4.app
```

Then quit and reopen Claude Desktop so the pane uses the newly selected Xcode.

To check which install is selected, run `xcode-select -p`. It prints the selected install's Developer folder, such as `/Applications/Xcode-26.4.app/Contents/Developer`.

## Run your app in the simulator

You don't need a command or setting to open the simulator pane. Claude opens it when it runs your app in a simulator.

**1. Open your iOS project**

In Claude Code Desktop, open the **Code** tab and start a session with your app's project as the [project folder](/docs/en/desktop). Any project that builds an app for the iOS Simulator works.

**2. Ask Claude to run or test the app**

Phrase the task around running or verifying the app. For example:

```text theme={null}
Build the app and run it in the simulator to check the onboarding flow.
```

**3. Watch the app in the simulator pane**

When the app launches in a simulator, the iOS Simulator pane opens next to the conversation. The first time Claude uses a device, the desktop app asks you to allow it; see Grant Claude access to a device. Claude installs the app, taps through it, and reads the screen to verify its own changes while you watch.

When your request is about seeing the app, for example "does the new screen look right?", Claude starts a simulator before it begins the work. After Claude fixes a bug or changes a screen, ask it to verify the change.

The simulator pane shows whichever device the app actually launched in. To test on a specific device, name it in your request, for example "run it on the iPhone SE simulator", and Claude targets that device when it builds and launches.

A device Claude boots also appears in Apple's Simulator app, or in Device Hub on Xcode 27. Claude can install the app on a device you already have booted.

### Open the simulator pane yourself

Once the session has a simulator attached or Claude Code detects iOS app work, select **iOS Simulator** in the session's title bar or [side panel](/docs/en/desktop).

If the pane isn't showing a device yet, click **Attach simulator**, or click the arrow next to it to pick a specific device; picking a shut-down device boots it. If Xcode or its simulators are missing, the pane shows the setup steps instead and checks them off as you complete them.

## Control the simulator yourself

The simulator pane is interactive, not only a viewer. While Claude works, or between tasks, you can:

* Tap and swipe on an iPhone or iPad by clicking and dragging on the device screen
* Press hardware buttons on an iPhone or iPad with the same shortcuts as Apple's Simulator app: **Cmd+Shift+H** for Home, **Cmd+L** to lock, **Cmd+Up Arrow** and **Cmd+Down Arrow** for volume
* Rotate an iPhone or iPad a quarter turn clockwise with the pane's rotate button or **Cmd+Right Arrow**
* Switch which device the pane shows by clicking the device's name at the top of the pane and selecting another device. The list shows each simulator's OS version and whether it's booted
* Save a screenshot with **Cmd+S** or a screen recording with **Cmd+R**, using the pane's capture buttons or the shortcuts; the files are saved to your Desktop
* Stop streaming a device without shutting it down by clicking the device's name at the top of the pane and selecting **Detach simulator**, which returns the pane to its **Attach simulator** state

If the pane's **View** menu lists **Frame rate** and **Resolution**, use them to tune the video stream from the simulator. Lower either setting if the pane strains your Mac. Both settings change how the pane displays the device, not how the app runs.

To show Claude which element of your app's screen you mean, such as a button or a label, add the element to your message. These steps require Claude Desktop v18.58791.0 or later:

1. In the controls under the device, click the **Select element** button. If the pane is too narrow to show the button, open the **More actions** menu under the device and click the **Select element** option.
2. Click the element on the device screen, then click the **Add to chat** button in the card that opens.
3. To tap and swipe in the app again, click the **Select element** button or menu option a second time.

When you send your message, Claude receives details of each element you added, such as a picture of it and its accessibility label and value.

You and Claude drive the same device, so your taps change the app state Claude sees. To have Claude check a specific screen, tap through to it, then ask. While Claude is driving the device, the pane shows a **Claude is using this device** badge above the screen; hold off tapping until the badge clears, so the result reflects the app rather than your input.

### Minimize or close the simulator pane

You can minimize or close the simulator pane, and Claude can still use the device either way.

* If you minimize the pane, the device stays in view at a small size. To minimize the pane or expand it again, see [Minimize a pane](/docs/en/desktop).
* If you close the full-size or minimized pane, the device stays attached and running unless it goes unused long enough to shut down (section: When simulators shut down). To show the device again, reopen the pane (section: Open the simulator pane yourself).

## How sessions manage devices

When you run [parallel sessions](/docs/en/desktop), the simulator Claude uses in each one depends on whether your prompt names a simulator:

* **Your prompt doesn't name one**: Claude picks a running simulator that no other session is using. Once Claude finishes responding in one session, another session can install its build on the same simulator. Skipping a simulator that another session is using requires Claude Desktop v18.35363.0 or later.
* **Your prompt names one**: if another session is using that simulator, Claude uses it anyway. To give each session its own simulator, name a different one in each session's prompt, such as iPhone 17 and iPhone 17 Pro.

### When every running simulator is in use

If other sessions are using every running simulator, what happens next depends on a limit of about one running simulator per 8 GB of your Mac's memory:

* **Below the limit**: Claude boots another simulator
* **At the limit**: Claude boots a shut-down simulator that you named, or one whose device model or iOS version the task needs. Otherwise, if none comes free while Claude does other work, it asks you before booting another.

Asking at the limit requires Claude Desktop v18.35363.0 or later.

### When simulators shut down

Claude Code Desktop shuts down the simulators it booted once they're no longer in use:

* When you quit the app
* When you archive every session that attached the simulator
* 10 minutes after you detach a device from its pane
* After about 60 minutes without use, once Claude is idle in every local session. Use includes a pane showing the device on screen. If attached devices reach one per 8 GB of your Mac's memory, any but the most recently used one can shut down after about 10 minutes without use. Requires Claude Desktop v19.9903.0 or later.

If Device Hub or Apple's Simulator app is running at any of these times, Claude Code Desktop leaves the devices it booted running. When only Device Hub was running and Claude Code Desktop is still open, the devices shut down after Device Hub quits. If Apple's Simulator app was running or you quit Claude Code Desktop before Device Hub quits, Claude Code Desktop doesn't shut them down.

Devices you boot outside Claude Code Desktop, such as in Apple's Simulator app or in Device Hub, aren't shut down automatically. To shut down the attached device right away, click the device's name at the top of the pane and select the **Shut down** item, for example **Shut down iPhone 17**.

## Grant Claude access to a device

Claude asks for your consent before it controls a device, while building or launching the app or opening a URL on it follows your session's permission mode. To remove Claude's access entirely, turn off simulator access.

When you give Claude access to a device, Claude can receive screenshots of it and app debugging data, such as the text of the elements on its screen.

### Allow a device the first time

The first time Claude uses a simulator, the desktop app asks you to allow it. The consent covers controlling that device and taking screenshots of it. Claude's screenshots of the device are sent to Anthropic and kept under your normal conversation retention settings, so don't sign in to real accounts on a device Claude uses.

After you allow a device, Claude's actions on it, such as tapping, typing, and taking screenshots, run without prompts, but you approve launching the app as your permission mode (section: Actions that follow your permission mode) requires.

### Use a device without giving Claude access

To use a device yourself without giving Claude access, click **Attach simulator** in the simulator pane. On the permission screen that opens, your next step depends on which button you see:

* If you see the **Always allow** button, click **Cancel** beside it.
* If you see the **Continue** button, click it, then click **Cancel** in the dialog that follows.

The device attaches and works for your own taps, and Claude's access stays off. After that, to give Claude access, click **Let Claude use it** in the pane.

### Actions that follow your permission mode

Unless strict sandbox mode blocks them (section: Test your app with strict sandbox mode on), three actions follow your session's [permission mode](/docs/en/permissions) even after you allow a device:

* Opening a URL on the device, for example to test a deep link or load a page in the device's Safari, because a URL can carry data off the device.
* Building the app, because `xcodebuild` runs your project's build scripts on your Mac. Checking on a build already in progress doesn't prompt.
* Installing and launching the app, because Claude can run any app it names, not only the one you're building.

### Test your app with strict sandbox mode on

If [Bash sandboxing](/docs/en/sandboxing) and [strict sandbox mode](/docs/en/sandbox-setup) are on in your [user, project, or local settings](/docs/en/settings), Claude's simulator tools refuse the build, run, and open URL actions (section: Actions that follow your permission mode). Those actions are blocked because they would run on your Mac outside the sandbox.

To keep testing with strict sandbox mode on, run your app on a simulator from Xcode, then ask Claude to tap, type, and take screenshots on that simulator.

To let Claude build and run your app, turn strict sandbox mode off, which also lets Claude [retry shell commands outside the sandbox](/docs/en/sandbox-setup):

1. In the desktop app, open **Settings > Code** or **Settings > Claude Code**, whichever you see, and turn off the **Strict sandbox mode** toggle. When you turn it off, you change your user settings, which apply across your projects.
2. Remove `"allowUnsandboxedCommands": false` from the `sandbox` object in any user, project, or local settings file that still sets it. If you commit that edit to `.claude/settings.json`, it also applies to your teammates.

### Turn off simulator access

To take away Claude's simulator tools, turn off simulator access in the desktop app's settings.

If the simulator pane shows "Claude's iOS Simulator tools are turned off by your organization.", your organization set one of these settings:

* If your organization requires the [sandbox](/docs/en/sandboxing) in managed settings, Claude's simulator tools can be off (section: Keep simulator tools on with a required sandbox) on Claude Desktop v5.1231.0 or later. You can still tap in the simulator pane yourself.
* If your organization sets Claude Desktop's [`allowedWorkspaceFolders`](https://claude.com/docs/third-party/claude-desktop/configuration#allowedworkspacefolders) policy on the Mac, Claude's simulator tools are off on Claude Desktop v5.1231.0 or later.
* The `disableMobileSimulatorTools` [managed setting](/docs/en/desktop) blocks Claude's simulator tools. The simulator pane stays usable for your own taps, and the setting can't be overridden from within the app.

To turn Claude's simulator tools back on, ask your administrator to remove each of these settings that your organization set. If you're the administrator and you require the sandbox, you can instead keep simulator tools on with a required sandbox.

If the pane shows "The simulator isn't available while the full VM sandbox is required.", your organization set the `requireCoworkFullVmSandbox` policy key. That key disables the simulator pane and Claude's simulator tools until your administrator removes the key.

### Keep simulator tools on with a required sandbox

If you require the [sandbox](/docs/en/sandboxing) in managed settings, Claude's iOS Simulator tools can be off on Claude Desktop v5.1231.0 or later. On those versions, the tools are off when you set both `sandbox.enabled: true` and `sandbox.allowUnsandboxedCommands: false` in either of these places:

* **On claude.ai**: [server-managed settings](/docs/en/server-managed-settings) that the desktop app has fetched
* **On the Mac**: the `com.anthropic.claudecode` [MDM profile](/docs/en/managed-settings), or the [managed settings file](/docs/en/managed-settings) when no such profile [sets a policy key](/docs/en/managed-settings)

To turn the tools back on and still require the sandbox, set [`allowMobileSimulatorToolsOutsideSandbox`](/docs/en/settings-reference) to `true` in each place where you set both `sandbox` keys. The desktop app checks claude.ai and the Mac separately.

> [!WARNING]
>
> The build scripts and apps that Claude runs with the simulator tools run on the Mac outside the sandbox.

If you set `disableMobileSimulatorTools` to `true`, or `allowedWorkspaceFolders` on the Mac, remove whichever you set: the tools stay off while either is set, even with `allowMobileSimulatorToolsOutsideSandbox`.

This `managed-settings.json` keeps the required sandbox and turns Claude's simulator tools back on:

```json managed-settings.json theme={null}
{
  "sandbox": {
    "enabled": true,
    "allowUnsandboxedCommands": false
  },
  "allowMobileSimulatorToolsOutsideSandbox": true
}
```

On each Mac, have the user quit and reopen Claude Desktop so it reloads managed settings.

To confirm the change, have a developer open the simulator pane and ask Claude to build and run their app.

If the pane still shows "Claude's iOS Simulator tools are turned off by your organization." after a restart, check for a misconfiguration, for example:

* You require the sandbox in server-managed settings and on the Mac, and you set the key in only one. Add it to both.
* You set the key in the managed settings file on a Mac whose MDM profile sets a policy key. Move it to the profile.
* You set the key to the string `"true"`. Use the Boolean `true`.

## Test your app on an iPhone Duo

You can test your app on an iPhone Duo simulator in the simulator pane and fold the device into each of its poses: closed, half open, and open. To test on one, you need:

* Claude Desktop v4.29.0 or later, which is newer than the v1.24012.0 that the simulator pane itself requires. To update, open **Claude > Check for Updates…**, then restart the app.
* Xcode 27.1 or later with its iOS simulator runtime, which includes the iPhone Duo simulator. For Xcode 27.1, that runtime is iOS 27.1. If it's missing, [download it from Xcode's Components settings](https://developer.apple.com/documentation/xcode/downloading-and-installing-additional-xcode-components). If you have more than one Xcode installed, select Xcode 27.1 or later (section: Choose which Xcode the simulator pane uses).

To open an iPhone Duo in the pane, name it in your request or switch the pane to it yourself (section: Control the simulator yourself). If the list of devices doesn't include an iPhone Duo yet, select **Add simulator…** at the end of that list and choose an iPhone Duo device type.

For example, to have Claude check one screen of your app in each pose:

```text theme={null}
Run the app on the iPhone Duo simulator and check the settings screen closed, half open, and open.
```

### Fold an iPhone Duo

* **Fold it yourself**: click one of the three pose buttons next to the rotate button. Hold the pointer over one to see its name: **Closed**, **Half open**, or **Open**. For an angle between those poses, move the pointer over the pose buttons, then drag the slider that appears above them.
* **Ask Claude to fold it**: ask for one of the three poses, or for a half-open hinge angle from 1 to 179 degrees.

### When Claude asks to export Xcode agent skills

Before a layout check on an iPhone Duo, Claude may ask whether to export Xcode's agent skills to your [personal skills folder](/docs/en/skills). These skills come with Xcode to guide coding agents, and once they're in that folder, Claude Code loads them in your other projects too. They include a skill for getting your app's layout ready for the iPhone Duo.

## Test a tvOS or visionOS app

You can test a tvOS app on an Apple TV simulator, or a visionOS app on an Apple Vision Pro simulator, in the simulator pane. In addition to the pane's requirements, you need the following:

* Claude Desktop v18.35363.0 or later. If you see an error that ends in `isn’t supported. Use an iPhone or iPad simulator instead.`, open **Claude > Check for Updates…** to update, then restart Claude Desktop.
* The tvOS simulator runtime for an Apple TV, or the visionOS simulator runtime for an Apple Vision Pro. If it's missing, [download it from Xcode's Components settings](https://developer.apple.com/documentation/xcode/downloading-and-installing-additional-xcode-components).
* An Apple TV or Apple Vision Pro simulator. If you don't have one, [create it in Device Hub](https://developer.apple.com/documentation/xcode/managing-your-simulated-and-physical-devices-in-device-hub) on Xcode 27, or under **Window > Devices and Simulators** on Xcode 26 and earlier. From the **Add simulator…** item in the pane's device list, you can create only iOS simulators.

To open an Apple TV or Apple Vision Pro simulator in the pane, tell Claude which simulator to use when you ask it to run your app.

For example, this prompt asks Claude to build a tvOS app and check it on an Apple TV simulator:

```text theme={null}
Build the app, run it on the Apple TV simulator, and check the settings screen.
```

You can also use the pane's controls (section: Control the simulator yourself) to switch to an Apple TV or Apple Vision Pro simulator, save screenshots and recordings of it, and detach it.

### Control an Apple TV

To control your tvOS app on an Apple TV simulator, click the buttons on the remote next to the TV screen in the simulator pane. To use your keyboard, click the TV screen first. Press the arrow keys to move, **Return** to select, and **Esc** to go back. Select a text field and type to enter text.

To test swipe and long-press gestures, use a physical Apple TV.

### Control an Apple Vision Pro

To use your visionOS app on an Apple Vision Pro simulator, click the simulator's screen in the simulator pane to tap, and type to enter text. Click and hold to pinch and hold, and drag to pinch and drag. To open Home View, click **Home** under the screen. To test a two-handed zoom, ask Claude to zoom.

To look around or move through the simulated room, click an arrow on the **Look** or **Move** pad next to the simulator's screen, or use your mouse or keyboard:

| Action | Mouse | Keyboard, after you click the screen |
| :- | :- | :- |
| Look around | Right-drag or **Control**-drag on the screen | **Option** with an arrow key |
| Move forward, back, or sideways | Scroll on the screen | **Option+Shift** with an arrow key |

To return to the starting view, click the **Reset view** arrow between the **Look** and **Move** pads.

Claude can tap and type in your app, but it can't look around or move through the room. If your app's window is out of view, look or move until you see it, then ask Claude to check the app.

## Limitations

Claude drives simulated devices only and can't control a physical iPhone or iPad. To test on one, run the app on it from Xcode yourself, then describe what you see or attach a screenshot to the conversation for Claude to work from.

## Troubleshooting

### The simulator pane doesn't open when Claude runs the app

Claude may not have recognized that you wanted to run or test the app, or the simulator tooling may be missing. Check the following:

* State the goal explicitly, for example "run the app in the iOS Simulator and tap through the signup flow".
* Confirm Xcode and the iOS simulators are installed and that you're using a recommended Xcode version (section: Requirements).
* If your organization manages Claude Code, the simulator tools may be disabled by policy (section: Turn off simulator access).
* If you're in an Enterprise organization that has a HIPAA configuration enabled, or you use a [third-party provider](/docs/en/third-party-integrations), the simulator pane isn't available to you.
* The simulator pane requires Claude Desktop v1.24012.0 or later. Open **Claude > Check for Updates…**, then restart the app.

### The simulator pane says no simulators were found

Xcode is installed but has no iOS simulators to list. The simulator pane shows the setup steps to follow and checks them off as each one completes. To install the missing piece manually, download the iOS simulator runtime from Xcode's settings, or run `xcodebuild -downloadPlatform iOS`.

## See also

* [Computer use in Desktop](/docs/en/desktop): screen control for apps without a dedicated pane
* [Computer use from the CLI](/docs/en/computer-use): how the CLI reaches the iOS Simulator
* [Run a session in its own worktree](/docs/en/desktop): how sessions isolate changes
* [Get started with Claude Code Desktop](/docs/en/desktop-quickstart)


Source: https://code.claude.com/docs/en/vs-code

# Use Claude Code in VS Code

> Install the Claude Code extension for VS Code or Cursor, sign in, and have your first conversation with Claude in a chat panel beside your files.

The Claude Code extension adds a chat panel to VS Code, next to the files you're working on. Claude can read, create, and edit files in your project and run commands, whether you're writing code, documentation, or notes. You can review its plans and edits in the editor.

The extension is the recommended way to use Claude Code in VS Code, and you can also install it in Cursor and other editors built on VS Code.

The other VS Code extension pages cover these topics:

* [Use the VS Code extension](/docs/en/vs-code-guide)
  * [Parts of the VS Code extension](/docs/en/vs-code-guide)
  * [Chat with Claude](/docs/en/vs-code-guide)
  * [Attach files, switch models, and run commands](/docs/en/vs-code-guide)
  * [Add context to a prompt](/docs/en/vs-code-guide)
  * [Keep your selection and open file out of your messages](/docs/en/vs-code-guide)
  * [Let Claude read your terminal commands and open tabs](/docs/en/vs-code-guide)
  * [Have Claude ask first, or turn off terminal and tab access](/docs/en/vs-code-guide)
  * [Queue a message while Claude works](/docs/en/vs-code-guide)
  * [Change the model and effort level](/docs/en/vs-code-guide)
  * [Work with Claude's responses](/docs/en/vs-code-guide)
  * [View diagrams in responses](/docs/en/vs-code-guide)
  * [Check context usage and the prompt cache](/docs/en/vs-code-guide)
  * [Control and review edits](/docs/en/vs-code-guide)
  * [Switch permission modes](/docs/en/vs-code-guide)
  * [Review a plan before Claude starts](/docs/en/vs-code-guide)
  * [Review a proposed edit](/docs/en/vs-code-guide)
  * [Review changes after Claude edits](/docs/en/vs-code-guide)
  * [Rewind with checkpoints](/docs/en/vs-code-guide)
  * [Commit changes and open a pull request](/docs/en/vs-code-guide)
  * [Edit Jupyter notebooks](/docs/en/vs-code-guide)
  * [Manage sessions and background tasks](/docs/en/vs-code-guide)
  * [Resume past conversations](/docs/en/vs-code-guide)
  * [Find a missing session](/docs/en/vs-code-guide)
  * [Resume cloud sessions from claude.ai](/docs/en/vs-code-guide)
  * [Run multiple conversations](/docs/en/vs-code-guide)
  * [Check on subagents and background tasks](/docs/en/vs-code-guide)
  * [Move a running command or subagent to the background](/docs/en/vs-code-guide)
  * [Rename, archive, or delete a session](/docs/en/vs-code-guide)
  * [Organize sessions into groups](/docs/en/vs-code-guide)
  * [Filter the sessions list](/docs/en/vs-code-guide)
  * [Continue conversations after a reload](/docs/en/vs-code-guide)
  * [Connect MCP servers, plugins, and Chrome](/docs/en/vs-code-guide)
  * [Connect to external tools with MCP](/docs/en/vs-code-guide)
  * [Manage plugins](/docs/en/vs-code-guide)
  * [Automate browser tasks with Chrome](/docs/en/vs-code-guide)
* [VS Code extension settings and shortcuts](/docs/en/vs-code-settings)
  * [Change common settings](/docs/en/vs-code-settings)
  * [Turn the New Look setting on or off](/docs/en/vs-code-settings)
  * [Controls that depend on the New Look setting](/docs/en/vs-code-settings)
  * [Choose where the chat panel opens](/docs/en/vs-code-settings)
  * [Change the chat panel's font](/docs/en/vs-code-settings)
  * [Keep selections in excluded or gitignored files out of your messages](/docs/en/vs-code-settings)
  * [Use or turn off suggested prompts](/docs/en/vs-code-settings)
  * [VS Code extension settings](/docs/en/vs-code-settings)
  * [Permission and context settings](/docs/en/vs-code-settings)
  * [Appearance settings](/docs/en/vs-code-settings)
  * [Keyboard and session settings](/docs/en/vs-code-settings)
  * [Startup settings](/docs/en/vs-code-settings)
  * [Use the prompt box's command menu](/docs/en/vs-code-settings)
  * [VS Code commands and shortcuts](/docs/en/vs-code-settings)
  * [Commands to open and navigate Claude Code](/docs/en/vs-code-settings)
  * [Commands for prompts and edits](/docs/en/vs-code-settings)
  * [Commands for sessions, logs, and sign-out](/docs/en/vs-code-settings)
  * [Use a screen reader](/docs/en/vs-code-settings)
  * [Move through a conversation with a screen reader](/docs/en/vs-code-settings)
  * [Use the keyboard to change where an approval is saved](/docs/en/vs-code-settings)
  * [Connect the Claude Code CLI, scripts, and links to VS Code](/docs/en/vs-code-settings)
  * [VS Code extension vs. Claude Code CLI](/docs/en/vs-code-settings)
  * [Run the Claude Code CLI with VS Code](/docs/en/vs-code-settings)
  * [Continue a chat panel conversation in the CLI](/docs/en/vs-code-settings)
  * [Switch to terminal mode](/docs/en/vs-code-settings)
  * [How the Claude Code CLI connects to VS Code](/docs/en/vs-code-settings)
  * [Editor context the CLI sends](/docs/en/vs-code-settings)
  * [Connection security for the IDE MCP server](/docs/en/vs-code-settings)
  * [Tools on the IDE MCP server](/docs/en/vs-code-settings)
  * [Match the VS Code diagnostics tools in hooks and permission rules](/docs/en/vs-code-settings)
  * [Confirm Jupyter notebook cell runs](/docs/en/vs-code-settings)
  * [Open a Claude Code tab from other tools](/docs/en/vs-code-settings)
  * [Share a plugin install link](/docs/en/vs-code-settings)
  * [Disable or uninstall the VS Code extension](/docs/en/vs-code-settings)
* [Troubleshoot the VS Code extension](/docs/en/vs-code-troubleshooting)
  * [Look up an error message](/docs/en/vs-code-troubleshooting)
  * [A button or command is missing](/docs/en/vs-code-troubleshooting)
  * [Fix install, startup, and sign-in problems](/docs/en/vs-code-troubleshooting)
  * [You can't install the VS Code extension](/docs/en/vs-code-troubleshooting)
  * [Claude icon not visible](/docs/en/vs-code-troubleshooting)
  * [The chat panel is blank or couldn't load](/docs/en/vs-code-troubleshooting)
  * [The chat panel asks you to sign in](/docs/en/vs-code-troubleshooting)
  * [Claude doesn't respond](/docs/en/vs-code-troubleshooting)
  * [Fix session problems](/docs/en/vs-code-troubleshooting)
  * [A conversation is still open somewhere else](/docs/en/vs-code-troubleshooting)
  * [A resumed conversation is blank at first](/docs/en/vs-code-troubleshooting)
  * [A conversation freezes or was not reopened](/docs/en/vs-code-troubleshooting)
  * [Plan mode is off after you resume](/docs/en/vs-code-troubleshooting)
  * [Run in background is missing under a subagent](/docs/en/vs-code-troubleshooting)
  * [Claude can't see your terminal commands or open tabs](/docs/en/vs-code-troubleshooting)
  * [Fix keyboard shortcuts](/docs/en/vs-code-troubleshooting)
  * [Cmd+Esc does nothing on macOS](/docs/en/vs-code-troubleshooting)
  * [Ctrl+J adds a new line in the prompt box](/docs/en/vs-code-troubleshooting)
  * [Dictation or the Cloud tab fails behind a TLS-inspecting proxy](/docs/en/vs-code-troubleshooting)
  * [Math in a response shows as code instead of an equation](/docs/en/vs-code-troubleshooting)
  * [VS Code extension returns after an uninstall](/docs/en/vs-code-troubleshooting)
  * [Remove data after you uninstall the VS Code extension](/docs/en/vs-code-troubleshooting)
  * [Report a problem](/docs/en/vs-code-troubleshooting)
  * [Feedback is turned off](/docs/en/vs-code-troubleshooting)

## Install the VS Code extension

To install the Claude Code extension for VS Code, select your editor, then click **Install** on the page that opens:

> [card] [Install for VS Code](vscode:extension/anthropic.claude-code)

> [card] [Install for Cursor](cursor:extension/anthropic.claude-code)

You can also search for "Claude Code" in your editor's Extensions view, or get it from [Open VSX](https://open-vsx.org/extension/Anthropic/claude-code) for other editors built on VS Code.

> [!NOTE]
>
> Extension marketplaces are third-party software, which Anthropic doesn't endorse, maintain, or audit. Anthropic submits extensions for publication to the Visual Studio Marketplace and Open VSX Registry.

After you install the extension, open Claude Code and sign in.

### Prerequisites

To use the VS Code extension, you need the following:

* VS Code 1.94.0 or later
* A [paid Claude plan](https://claude.com/pricing) (Pro, Max, Ultra, Team, or Enterprise), or a [Claude Console](https://platform.claude.com/) account if you pay for API usage

If your organization provides Claude through Amazon Bedrock, Google Cloud, Microsoft Foundry, or its own gateway, see Sign in and check usage.

## Start your first conversation

The VS Code extension includes its own copy of Claude Code for the chat panel, so all that's left is to sign in.

> [!TIP]
>
> For a guided tour inside VS Code, open the Command Palette with `Cmd+Shift+P` (Mac) or `Ctrl+Shift+P` (Windows/Linux) and run **Claude Code: Open Walkthrough**.

With a project open in VS Code, follow these steps to ask Claude a question and have it make an edit:

**1. Open the chat panel**

Open any file, then click the Claude icon, an orange starburst, at the top right of the editor. If it's missing, see [Claude icon not visible](/docs/en/vs-code-troubleshooting).

**2. Sign in**

If the chat panel shows a sign-in screen, click **Claude.ai subscription** for a paid Claude plan, or **Anthropic Console** (section: Sign in with an Anthropic account) if you pay for API usage. Finish signing in from your browser.

**3. Ask a question**

Type a question in the [prompt box](/docs/en/vs-code-guide) at the bottom of the chat panel and press `Enter`. By default, Claude sees which file you have open and the text you select, and it can search and read the rest of your project to answer.

**4. Ask for an edit**

Ask Claude to fix any typos in the open file. By default on v2.1.283 or later, conversations start in [auto mode](/docs/en/permission-modes), so Claude makes the edit without asking. To approve each edit first, [switch to Manual mode](/docs/en/vs-code-guide).

This screenshot shows a conversation in the chat panel, beside an open file:

> [!NOTE]
>
> The screenshots show the default design for first-time installs in desktop VS Code as of v2.1.339. If your chat panel looks different, turn on the [**New Look** setting](/docs/en/vs-code-settings).

## VS Code extension features

After your first conversation, these are the main things you can do with the VS Code extension:

* **[Chat with Claude](/docs/en/vs-code-guide)**: point Claude at files, switch models, and work with its responses.
* **[Control and review edits](/docs/en/vs-code-guide)**: approve each edit, review a plan first, or undo changes.
* **[Manage sessions and background tasks](/docs/en/vs-code-guide)**: run conversations side by side and resume past ones.
* **[Connect other tools](/docs/en/vs-code-guide)**: add [MCP servers](/docs/en/mcp) and [plugins](/docs/en/plugins/overview), or let Claude use Chrome.
* **Sign in and check usage**: switch accounts, use a provider, and see your usage.

## Sign in and check usage

You can use the VS Code extension with a claude.ai subscription, a Claude Console account, a third-party provider (section: Use third-party providers), or your organization's Claude apps gateway (section: Sign in to a Claude apps gateway).

### Sign in with an Anthropic account

To sign in, click the button for your account on the chat panel's sign-in screen, then finish in your browser:

* **Claude.ai subscription**: use a Pro, Max, Ultra, Team, or Enterprise plan
* **Anthropic Console**: use a Claude Console account and pay for API usage. When you sign in, Claude Code creates an API key in your Console organization.
* **Anthropic Console (no API key)**: if you see this button, you can pay for API usage [without creating an API key](/docs/en/authentication)

If your browser doesn't open during sign-in, sign in at the URL shown in the chat panel. Back in VS Code, paste the authorization code you receive and click **Continue**.

### Switch accounts or sign out

The VS Code extension and the [Claude Code CLI](/docs/en/vs-code-settings) share one [saved login](/docs/en/authentication). To see or change which account you're using, type `/` in the [prompt box](/docs/en/vs-code-guide) and select one of these entries:

* **Status**: check which account you're signed in to
* **Switch account**: open the sign-in screen and sign in with another account
* **Sign out**: sign out of your Anthropic account. You also [lose saved MCP server logins and plugin secrets](/docs/en/troubleshoot-install).

If you use a third-party provider (section: Use third-party providers), you won't see the **Sign out** entry. In most cases, you won't see the **Switch account** entry either.

### Use third-party providers

By default, Claude Code connects directly to Anthropic's API. If you use Claude through Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry, follow these steps to connect the VS Code extension to that provider:

**1. Turn off the sign-in screen**

Open the [**Disable Login Prompt** setting](vscode://settings/claudeCode.disableLoginPrompt), or search VS Code's settings for `claudeCode.disableLoginPrompt`, and check the box.

**2. Set up your provider**

Follow the guide for [Amazon Bedrock](/docs/en/amazon-bedrock), [Google Cloud's Agent Platform](/docs/en/google-vertex-ai), or [Microsoft Foundry](/docs/en/microsoft-foundry).

**3. Save your provider's environment variables**

Put the environment variables from your provider's guide in the [`env`](/docs/en/settings-reference) block of `~/.claude/settings.json` so the extension and the [Claude Code CLI](/docs/en/vs-code-settings) both get them. `CLAUDE_CODE_USE_FOUNDRY` is one example.

On a third-party provider, features that need a claude.ai account aren't available, such as plan usage bars (section: Check account and usage), [voice dictation](/docs/en/voice-dictation), and [resuming cloud sessions](/docs/en/vs-code-guide).

### Sign in to a Claude apps gateway

If your organization runs a [Claude apps gateway](/docs/en/claude-apps-gateway), you can sign in to it from the chat panel once the [gateway URL is set](/docs/en/claude-apps-gateway) on your computer. Requires Claude Code v2.1.316 or later.

**1. Open the sign-in screen**

If you see a conversation in place of the sign-in screen, type `/` in the prompt box and select **Sign in to Cloud gateway**. If you don't see that entry, select **Switch account**.

**2. Select the gateway**

On the sign-in screen, click the button labeled **Cloud gateway**.

**3. Check the gateway's identity**

Compare the gateway URL and any certificate fingerprint you're shown with what your administrator published. If either differs, click **Cancel sign-in** and tell your administrator. Otherwise, click **Sign in** for the URL and **Yes, trust this gateway** for the fingerprint.

**4. Check the code in your browser**

On the page that opens in your browser, check that the code matches the one in the chat panel. If it does, continue and sign in with your work account. If it doesn't, close the page and tell your administrator.

If the sign-in screen shows a message that ends with `managed by your organization and must be completed in the terminal.`, update the VS Code extension. If the message stays, or you'd rather not update, [install the Claude Code CLI](/docs/en/setup), click **Run `claude` in terminal**, and run `/login` there.

### Check account and usage

To see your plan usage or a session's cost, type `/usage` in the [prompt box](/docs/en/vs-code-guide). The figures in the dialog that opens depend on how you signed in:

* **A claude.ai subscription**: you see bars for your plan limits and a [breakdown of what counts against them](/docs/en/costs)
* **Sign-ins without plan limits, such as an API key or a third-party provider**: you see this session's cost and token usage

## Next steps

These pages cover everyday tasks, fixes, settings, and policies for the VS Code extension:

* [Use the VS Code extension](/docs/en/vs-code-guide): chat with Claude, review edits, manage sessions, and connect tools
* [Troubleshoot the VS Code extension](/docs/en/vs-code-troubleshooting): look up an error or fix a chat panel that doesn't open
* [Settings and shortcuts](/docs/en/vs-code-settings): move the chat panel, find a shortcut, or [use a screen reader](/docs/en/vs-code-settings)
* [VS Code extension vs. Claude Code CLI](/docs/en/vs-code-settings): see what they share and what's CLI-only
* [Disable or uninstall the VS Code extension](/docs/en/vs-code-settings): turn it off or remove it
* [Security](/docs/en/security) and [data usage](/docs/en/data-usage): Claude Code's safeguards and data policies


Source: https://code.claude.com/docs/en/vs-code-guide

# Use the VS Code extension

> Chat with Claude in VS Code: add files, switch models, review and undo edits, manage sessions, and connect MCP servers, plugins, and Chrome.

Once you [install the VS Code extension](/docs/en/vs-code) and sign in, you can chat with Claude, review its edits, manage sessions, and connect other tools.

## Parts of the VS Code extension

The VS Code extension adds a chat panel where you talk with Claude, a list of your sessions, and icons that open them.

The following table describes each numbered part:

| Number | Part | Use it to |
| :- | :- | :- |
| 1 | Claude icon in the Activity Bar | Open the sessions list (2) |
| 2 | Sessions list (section: Resume past conversations) | See past and running conversations for the folder you have open |
| 3 | Claude icon in the editor | Open the chat panel (4) while you have a file open |
| 4 | Chat panel | Read your conversation with Claude, in an [editor tab or a sidebar](/docs/en/vs-code-settings) |
| 5 | **Session history** button (section: Resume past conversations) | Find a past conversation |
| 6 | Prompt box | Type prompts, attach files, and pick a model |
| 7 | **Claude Code** in the Status Bar | Open the chat panel (4), with or without a file open |

You can also open the chat panel from the Command Palette: press `Cmd+Shift+P` (Mac) or `Ctrl+Shift+P` (Windows/Linux) and run **Claude Code: Open in New Tab**.

> [!NOTE]
>
> The screenshots show the default design for first-time installs in desktop VS Code as of v2.1.339. If your chat panel looks different, turn on the [**New Look** setting](/docs/en/vs-code-settings).

## Chat with Claude

You talk with Claude in the chat panel, which shows your conversation above the prompt box. To open it, open a file and click the Claude icon at the top right of the editor.

### Attach files, switch models, and run commands

The prompt box is where you write to Claude and control the conversation. Find it at the bottom of the chat panel. Press `Enter` to send a prompt and `Shift+Enter` to add a new line.

This close-up numbers the controls in the prompt box:

This table describes each numbered control:

| Number | Control | Click it to |
| :- | :- | :- |
| 1 | **+** | Attach a file (section: Add context to a prompt) |
| 2 | **/** | Open the [command menu](/docs/en/vs-code-settings) to run commands, change settings, or [switch accounts](/docs/en/vs-code) |
| 3 | Model name | Change the model and how much it thinks (section: Change the model and effort level) |
| 4 | **X** beside the selected line count | Exclude the selected lines (section: Keep your selection and open file out of your messages) from your message |
| 5 | Mode name, such as **Auto** | Choose when Claude asks for permission (section: Switch permission modes) |
| 6 | Arrow | Send your prompt |

While Claude works and the prompt box is empty, the arrow becomes a **Stop** button that stops the response. Work that Claude started in the background can keep running after you click **Stop**.

### Add context to a prompt

By default, Claude sees which file you have open and the text you select. You can add files, lines, terminal output, or attachments in these ways:

* **A file or folder**: type `@` and part of its name in the prompt box, then select a match. For example, `@auth` matches `auth.js` and `AuthService.ts`. You can also right-click a file or folder in VS Code's Explorer and select **Claude Code: Add to Chat**.
* **Specific lines**: select them in the editor and press `Option+K` (Mac) or `Alt+K` (Windows/Linux) to insert a reference such as `@app.ts#5-10`
* **Terminal output**: type `@terminal:` and the terminal's title in the prompt box, with underscores in place of spaces
* **An attachment**: paste an image into the prompt box, or click its **+** button and select **Attach file**

This screenshot shows a question about two selected lines in a Python file:

#### Keep your selection and open file out of your messages

To drop one selection from your message, click the **X** beside the selected line count in the prompt box. The count returns when you select different text.

To stop sending your selection or the open file's path automatically, turn off the matching VS Code setting:

* **Selected text**: turn off the [Attach Selection setting](vscode://settings/claudeCode.attachSelection). Requires Claude Code v2.1.300 or later.
* **Open file**: turn off the [Attach Open File setting](vscode://settings/claudeCode.attachOpenFile). The file stays out unless your message includes text you selected in it.

Both settings also apply when you run the [Claude Code CLI](/docs/en/vs-code-settings) in VS Code's integrated terminal. Only the chat panel [withholds text you select in some excluded or ignored files](/docs/en/vs-code-settings).

### Let Claude read your terminal commands and open tabs

In the chat panel, Claude can look up what you ran in VS Code's integrated terminal and which files you have open. For example, you can ask "why did my build fail?" without pasting the output. Requires extension version 2.1.339 or later. If this doesn't work, see [Claude can't see your terminal commands or open tabs](/docs/en/vs-code-troubleshooting).

Unless you add a rule, your permission mode (section: Switch permission modes) controls whether Claude asks you first:

* **Manual or Accept edits**: Claude asks by default. The **Allow reading this terminal text?** prompt shows the text Claude would receive.
* **Auto, Plan, or Bypass permissions**: Claude might not ask. If you have a [`Read` deny rule](/docs/en/permissions), it asks before it reads your terminal.

> [!WARNING]
>
> Terminal output can include secrets or the contents of files you keep from Claude. The VS Code extension masks likely secrets in the output Claude looks up but can miss some. `Read` rules, [hooks](/docs/en/hooks) on the `Read` tool, and the [sandbox](/docs/en/sandboxing) don't filter terminal text. If you rely on them to hide files, have Claude ask first.

#### Have Claude ask first, or turn off terminal and tab access

To have Claude ask before it reads your terminal or lists your tabs, add an `ask` [permission rule](/docs/en/permissions) for the tool it uses. To turn a tool off, add a `deny` rule.

Use these tool names in your rules:

| Tool | What Claude receives |
| - | - |
| `mcp__claude-vscode__getTerminalCommands` | Recent commands started in a workspace folder, in terminals that are still open, with their exit codes and the end of their output |
| `mcp__claude-vscode__getOpenEditors` | The paths of the workspace files in your editor tabs, the line numbers in view, and which files have unsaved changes |

To add a rule, type `/` in the prompt box and select **Permissions**, or edit `~/.claude/settings.json`.

The VS Code extension picks up rules from the same places as the Claude Code CLI: your user, project, and local [settings files](/docs/en/settings) and your organization's [managed settings](/docs/en/managed-settings).

With the following rules in `~/.claude/settings.json`, Claude asks before it reads your terminal and can't list your tabs:

```json theme={null}
{
  "permissions": {
    "ask": ["mcp__claude-vscode__getTerminalCommands"],
    "deny": ["mcp__claude-vscode__getOpenEditors"]
  }
}
```

Your active file and selection reach Claude separately from these tools. To stop that, keep your selection and open file out of your messages.

### Queue a message while Claude works

To queue your next prompt, send it while Claude is working. The [queued message](/docs/en/interactive-mode) keeps the selection you had when you sent it.

### Change the model and effort level

To switch models, click the current model's name at the bottom of the prompt box, or type `/model` there. The model picker that opens also has these controls when the model supports them:

* **Effort**: select an [effort level](/docs/en/model-config). The `max` level lasts for this session, and any other level becomes your default for that model.
* **Ultracode**: turn on this switch to have Claude plan a multi-agent [workflow](/docs/en/workflows) for each substantive task in this session. Requires [dynamic workflows](/docs/en/workflows).

[Extended thinking](/docs/en/model-config) lets Claude spend more time reasoning through complex problems. To turn off extended thinking on models that allow it, type `/` in the prompt box and turn off the **Thinking** switch.

### Work with Claude's responses

This table shows how to save, search, read, and ask about a conversation. Type commands that start with `/` in the prompt box.

| To | Do this |
| :- | :- |
| Copy a response | Hover over it and click **Copy response**, or type `/copy` for the latest one |
| Save a response to come back to | Hover over it and click **Bookmark response**. To reread this session's bookmarks next to the conversation, type `/bookmarks` and select one |
| Copy the whole conversation as plain text or save it to a file | Type `/export` |
| Search the conversation | Click in the chat panel and press `Cmd+F` (Mac) or `Ctrl+F` (Windows/Linux). In the sidebar, search requires the [**New Look** setting](/docs/en/vs-code-settings) and extension version 2.1.339 or later |
| [Ask a side question](/docs/en/interactive-mode) without adding to the conversation | Type `/btw` and your question |
| Collapse tool calls, results, and thinking into expandable rows | Type `/` and select **Focus view** |

### View diagrams in responses

Claude can write flowcharts and other diagrams in [Mermaid](https://mermaid.js.org/), a text format for diagrams. To see them as drawings instead of code, turn on the [**New Look** setting](/docs/en/vs-code-settings). Diagrams require version 2.1.334 or later of the VS Code extension.

### Check context usage and the prompt cache

Two indicators in the prompt box tell you how full the conversation is and when a response can cost more:

* **Context indicator**: shows how much of the [context window](/docs/en/context-window) you've used, and appears by default once that's more than half. The conversation [compacts](/docs/en/context-window) automatically when it needs room. To compact sooner, type `/compact` in the prompt box.
* **Clock icon**: tracks [when the prompt cache expires](/docs/en/prompt-caching). After that, the next response can be slower and more expensive.

## Control and review edits

You can check Claude's work at three points: approve a plan before Claude starts, review each edit (section: Review a proposed edit) as Claude proposes it, or read the changes afterward. To undo edits, rewind your files to an earlier message (section: Rewind with checkpoints).

### Switch permission modes

The [permission mode](/docs/en/permission-modes) controls when Claude asks for approval. To switch, click the current mode's name at the bottom of the prompt box and select a permission mode:

* **Auto**: a second model reviews most actions instead of asking you. See [auto mode](/docs/en/permission-modes) for what it reviews and blocks.
* **Manual**: Claude asks permission before file edits and most shell commands.
* **Plan**: Claude describes what it intends to do and waits for your approval before making changes.
* **Accept edits**: Claude edits [most files](/docs/en/permission-modes) in your workspace without asking.

To change the permission mode new conversations start in, see [how the VS Code extension chooses the starting permission mode](/docs/en/permission-modes).

### Review a plan before Claude starts

To agree on an approach before Claude makes changes, switch the permission mode (section: Switch permission modes) to **Plan** and send your task. To switch to **Plan** and send your task in one step, type `/plan` and the task in the prompt box.

This example plans a bug fix. Replace the text after `/plan` with your task:

```text wrap theme={null}
/plan fix the auth bug
```

The finished plan opens in the editor as a Markdown document. To give feedback before Claude starts, add inline comments to the plan. Then accept the plan or send your feedback from the approval prompt in the chat panel. To reopen the plan while you're in plan mode, type `/plan` in the prompt box.

### Review a proposed edit

When Claude asks permission to edit a text file, as it does in Manual mode (section: Switch permission modes), a diff opens in the editor.

For example, this screenshot shows a proposed edit to a Python file and the permission prompt:

> [!WARNING]
>
> Leave the diff open and unsaved until you click **Yes** or **No** in the chat panel. If you save the diff, you can accept the edit by accident. If you close it, you might lose your adjustments or reject the edit.

You can adjust the edit in these ways:

* **Keep some of the changes**: use the **Accept this change** and **Reject this change** buttons under a change, in diffs with up to 100 changes. With the [**New Look** setting](/docs/en/vs-code-settings) on, you see the buttons on one change at first, and they move to the next as you decide.
* **Rewrite a change**: type in the diff.

To finish, click **Yes** in the chat panel to apply the edit with your adjustments, or **No** to reject it.

### Review changes after Claude edits

To see the files Claude edited in this session, run **Claude Code: Review Session Changes** from the Command Palette. A read-only diff tab opens. The tab can omit some files, such as those changed only by shell commands.

### Rewind with checkpoints

To undo Claude's file edits, go to the chat panel, hover over the message you sent before them, click its curved arrow button, and select **Rewind code to here**. See the [other rewind options](/docs/en/checkpointing) and [what rewinding can't undo or can overwrite](/docs/en/checkpointing).

### Commit changes and open a pull request

When you're done reviewing, ask Claude to commit the edits or [open a pull request](/docs/en/common-workflows).

### Edit Jupyter notebooks

To have Claude work from your latest cells, save the notebook before you ask for an edit.

After Claude replaces a code cell, [rerun it to restore its output](/docs/en/tools-reference).

## Manage sessions and background tasks

Each conversation with Claude is saved as a session, so you can come back to a task or work on several side by side.

### Resume past conversations

Click the **Session history** button at the top of the chat panel to access your past conversations, then click one to resume it. If you don't see the button, click the Claude icon in the Activity Bar to open the sessions list.

For example, this screenshot shows the **Session history** button and four past sessions:

### Find a missing session

If a conversation isn't in Session history or the sessions list (section: Resume past conversations), check these places:

* **Archived sessions**: turn off any filters (section: Filter the sessions list), then expand **Archived sessions** at the bottom of either list. By default, sessions move there after 14 days without activity.
* **Another folder**: the lists show sessions for the folder you have open. Open the folder where you started the conversation.
* **The Cloud tab**: look there for sessions you started on claude.ai.

An older conversation may be gone, because Claude Code [deletes sessions after 30 days by default](/docs/en/claude-directory), including archived ones.

If you use the [`claudeProcessWrapper` setting](/docs/en/vs-code-settings), update the VS Code extension to 2.1.304 or later to see missing conversations.

### Resume cloud sessions from claude.ai

If you signed in with a claude.ai subscription, you can continue a [cloud session](/docs/en/claude-code-on-the-web) on your computer. When you resume a cloud session, the VS Code extension downloads a copy of the conversation history; changes don't sync back to claude.ai.

To resume a cloud session, open Session history or the sessions list (section: Resume past conversations), click the **Cloud** tab, and select the session. Before v2.1.333, click the **Web** tab. When the folder you have open is a GitHub repository, the tab shows only that repository's sessions.

### Run multiple conversations

To work on another task in parallel, run **Claude Code: Open in New Tab** or **Claude Code: Open in New Window** from the Command Palette. To try a second approach with the same history, type `/fork` in the prompt box after Claude finishes responding.

To know when to go back to a conversation's tab, check the color of the dot on its icon:

* **Blue**: Claude is waiting for your permission
* **Orange**: Claude finished while the tab was hidden

### Check on subagents and background tasks

To see a session's [subagents](/docs/en/sub-agents) and [background tasks](/docs/en/tools-reference), such as a dev server, type `/tasks` in the prompt box. The agent map opens and lists them. To read a subagent's or task's activity or stop it, click its row to open its card.

### Move a running command or subagent to the background

If a command or subagent keeps Claude waiting, click **Run in background** below its entry in the chat panel. Claude continues its turn and is notified when the work finishes. If you don't see the **Run in background** action, check [when it appears](/docs/en/vs-code-troubleshooting).

### Rename, archive, or delete a session

You can rename, archive, restore, or delete a session from the sessions list (section: Resume past conversations):

* **Rename**: hover over the session and click the rename icon
* **Archive**: hover over the session and click the archive icon
* **Restore**: turn off any filters (section: Filter the sessions list), expand **Archived sessions**, hover over the session, and click **Unarchive session**
* **Delete**: right-click a session that isn't open in a chat and select **Delete...**. You can't undo a delete. Requires the [**New Look** setting](/docs/en/vs-code-settings) and Claude Code v2.1.339 or later.

Sessions are archived automatically after 14 days without activity unless they're open, unread, or in a group (section: Organize sessions into groups). To change the number of days or turn off automatic archiving, use the [`archiveInactiveSessions` setting](/docs/en/vs-code-settings). [Automatic cleanup](/docs/en/claude-directory) still deletes archived sessions.

### Organize sessions into groups

To add a session to a new or existing group, or remove it from one, right-click it in the sessions list (section: Resume past conversations) and select from the menu. The [menu's labels](/docs/en/vs-code-settings) depend on the **New Look** setting. To move several sessions, `Cmd`-click (Mac) or `Ctrl`-click (Windows/Linux) each one, then right-click the selection.

To rename or delete a group, right-click its header in the sessions list. When you delete a group, its sessions return to the ungrouped list.

### Filter the sessions list

To narrow a long sessions list in the Activity Bar, use the filters at the top of the list. Requires Claude Code v2.1.271 or later. Archived sessions don't appear while a filter is on.

* **Filter by status**: click the funnel icon, then check the states you want to see, such as **Needs input**, **Working**, or **Completed**.
* **Active**: turn on this toggle to show only sessions that need your input, are working, or are unread, plus the session in the Claude tab you last focused. If you don't see the toggle, check **Active** in the **Filter by status** menu instead.

When the **Active** filter is on and you check other entries in the **Filter by status** menu, you also see every session that matches your checks.

### Continue conversations after a reload

After you reload the window or restart VS Code, your conversation can come back where you had it:

* **In an editor tab**: the conversation comes back with its tab
* **In the sidebar**: the conversation comes back if you sent a message or Claude finished responding within the last 10 minutes. To reopen it yourself, resume it (section: Resume past conversations)

If the reload interrupted Claude within the last hour, Claude continues the interrupted step by default. Claude waits for you in some cases, such as when another Claude Code process has the session open. To have Claude wait for you after a reload, uncheck the [`continueAfterReload` setting](/docs/en/vs-code-settings).

> [!NOTE]
>
> [Variables](/docs/en/env-vars) that start with `CLAUDE_CODE_RESUME_` have no effect in the chat panel when you set them in VS Code's environment or the [`environmentVariables` setting](/docs/en/vs-code-settings).

## Connect MCP servers, plugins, and Chrome

You can connect Claude to other services with [Model Context Protocol (MCP)](/docs/en/mcp) servers, add features with [plugins](/docs/en/plugins/overview), and let Claude use your Chrome browser.

### Connect to external tools with MCP

To give Claude access to external tools, databases, and APIs, add an [MCP server](/docs/en/mcp) with these steps:

1. Type `/mcp` in the prompt box.
2. In the dialog, click **Add server** and enter a name.
3. For a local command, select the stdio transport and enter the command. For a URL, select the HTTP transport and enter the URL.
4. Select a [scope](/docs/en/mcp), then click **Add server** at the bottom of the form.
5. Start a new conversation, type `/mcp` again, and check that the server shows **Connected**.

From the `/mcp` dialog, you can sign in to a server, reconnect it, or turn it off. You can also remove a server saved at local, user, or project scope.

To use servers from `.vscode/mcp.json` or your VS Code profile's `mcp.json` file with Claude, add them in the `/mcp` dialog too.

### Manage plugins

[Plugins](/docs/en/plugins/overview) add [skills](/docs/en/skills), [hooks](/docs/en/hooks-guide), and MCP servers to Claude Code. To install a plugin, type `/plugins` in the prompt box to open the plugins dialog. Click **Install** on the plugin's row and select a [scope](/docs/en/plugins/install). From the plugins dialog, you can also [configure or uninstall plugins and manage marketplaces](/docs/en/plugins/install).

### Automate browser tasks with Chrome

To have Claude test a web app or read console logs, check the [Claude in Chrome prerequisites](/docs/en/chrome), then type `@browser` and the task in the prompt box. Claude opens new tabs for browser tasks and shares your browser's login state, so it can access any site you're already signed into.

This example has Claude check a local dev server for console errors. Replace the address with your app's:

```text wrap theme={null}
@browser go to localhost:3000 and check the console for errors
```

To check or manage the connection to Chrome, type `/chrome` in the prompt box. See [when Claude asks before a browser action](/docs/en/chrome).

## Related resources

* [Settings and shortcuts](/docs/en/vs-code-settings): move the chat panel or find a shortcut
* [Troubleshoot the VS Code extension](/docs/en/vs-code-troubleshooting): look up an error or symptom


Source: https://code.claude.com/docs/en/vs-code-settings

# VS Code extension settings and shortcuts

> Reference for Claude Code VS Code extension settings, commands, and shortcuts, plus using the CLI with VS Code and uninstalling.

This page covers the settings, commands, and keyboard shortcuts for the [VS Code extension](/docs/en/vs-code), and how to use it with the Claude Code CLI. To open the extension's settings, press `Cmd+,` (Mac) or `Ctrl+,` (Windows/Linux) in VS Code and search for "Claude Code".

Permission rules, hooks, and environment variables are [Claude Code settings](/docs/en/settings) that the extension shares with the CLI. Set them in `~/.claude/settings.json`, [share them with your team](/docs/en/settings), or set them for an organization with [managed settings](/docs/en/managed-settings).

## Change common settings

You can change the VS Code extension's design, location, and font, and what it sends or suggests.

### Turn the New Look setting on or off

The **New Look** setting changes the design of the [chat panel](/docs/en/vs-code-guide) and the [sessions list](/docs/en/vs-code-guide). It's on by default if you first installed the VS Code extension at version 2.1.339 or later in an up-to-date VS Code desktop app.

To check which design a window shows, type `/` in the [prompt box](/docs/en/vs-code-guide). If you see a **Turn off new look** entry, that window has New Look on.

To turn the setting on or off, follow these steps with version 2.1.333 or later of the VS Code extension:

**1. Open the New Look setting**

Open the [**New Look** setting](vscode://settings/claudeCode.newLook), or search VS Code's settings for `claudeCode.newLook`. Then select the **User** tab.

**2. Turn the setting on or off**

Check or uncheck the box. Before v2.1.335, select **On** (`true`) or **Off** (`false`) from the setting's dropdown.

**3. Reload the window**

Run **Developer: Reload Window** from the Command Palette in each open window. The chat panel and the sessions list then show the design you chose. If you checked the box and the design doesn't change, update VS Code and the extension, then reload again.

#### Controls that depend on the New Look setting

The following table shows common tasks whose controls differ with the **New Look** setting on and off:

| Task | Setting on | Setting off |
| :- | :- | :- |
| Open past conversations from a conversation's editor tab | **Session history** button | **Session history** button, or the [sessions list](/docs/en/vs-code-guide) if the button is missing |
| Compact the conversation from the [context indicator](/docs/en/vs-code-guide) | Click the indicator, then click **Compact** | Click the indicator |
| Add a session to a [group](/docs/en/vs-code-guide) from the session's right-click menu | **Move to Group...** | **Add to group** or **New group from session** |
| Configure a plugin from its row in [`/plugins`](/docs/en/plugins/install) | **More actions > Configure options** | Gear icon |
| Uninstall a plugin from its row in `/plugins` | **More actions > Uninstall** | Trash icon |

### Choose where the chat panel opens

To choose where the chat panel opens, run one of these commands from the Command Palette:

* **Claude Code: Open in Side Bar**: keep it visible while you work
* **Claude Code: Open in New Tab**: open a new conversation as a tab beside your files

Claude Code then opens in that place by default.

When a conversation's tab opens in a new editor group, the VS Code extension locks that group, so files you open go to another group. To stop the extension from locking new groups, turn off the `lockEditorGroups` setting (section: Appearance settings). Groups that are already locked stay locked until you unlock them.

### Change the chat panel's font

To change the chat panel's font, search VS Code's settings for `chat font`. The chat font settings also style VS Code's built-in chat.

The following table shows what each font setting changes:

| Setting | Applies to |
| - | - |
| [`chat.fontSize`](vscode://settings/chat.fontSize) | Size of the conversation text and the prompt box, in pixels. Code blocks and tool output scale with it. Requires VS Code 1.104 or later |
| [`chat.fontFamily`](vscode://settings/chat.fontFamily) | Font of the conversation text and the prompt box. Requires VS Code 1.104 or later |
| [`chat.editor.fontSize`](vscode://settings/chat.editor.fontSize) | Size of diffs, in pixels. With the **New Look** setting on, a size you set here also applies to code blocks and tool output. Requires Claude Code v2.1.300 or later |
| [`chat.editor.fontFamily`](vscode://settings/chat.editor.fontFamily) | Font of code blocks and tool output |

### Keep selections in excluded or gitignored files out of your messages

By default, the VS Code extension adds the text you select to your message in the chat panel. For these files, it adds at most the file's path, not the selected text:

* Files inside your workspace that match your `files.exclude` or `search.exclude` settings
* Files git ignores, as long as VS Code's `search.useIgnoreFiles` setting and the extension's `respectGitIgnore` setting are both on, which is the default

This filter covers the chat panel only. When you run the Claude Code CLI in VS Code's integrated terminal, Claude can receive text you select in these files. To keep a file's contents from Claude there, add a [`Read` deny rule](/docs/en/permissions).

### Use or turn off suggested prompts

After Claude replies, the chat panel can show a suggested next prompt as gray italic text in the empty prompt box. Each suggestion uses a [short background request](/docs/en/interactive-mode) that counts toward your plan's usage limits or API costs.

To use a suggestion, press `Tab`, then send it. To turn suggestions off for new and reopened sessions, uncheck the `promptSuggestions` setting (section: Appearance settings). The setting requires Claude Code v2.1.326 or later.

## VS Code extension settings

To change a Claude Code extension setting, search VS Code's settings for its full name. Each full name starts with `claudeCode.`, as in `claudeCode.useTerminal`. The **Minimum version** columns on this page refer to the extension's version.

### Permission and context settings

These settings control when Claude asks for approval and how it works with your editor's files:

| Setting | Default | Description | Minimum version |
| :- | :- | :- | :- |
| `initialPermissionMode` | - | The [permission mode new conversations start in](/docs/en/permission-modes): `default`, `plan`, `acceptEdits`, or `bypassPermissions`, which needs `allowDangerouslySkipPermissions` on. The `default` value and its alias `manual` select **Manual** mode | - |
| `allowDangerouslySkipPermissions` | `false` | Adds Bypass permissions to the mode selector. Use it only in sandboxes with no internet access. | - |
| `attachOpenFile` | `true` | Add the path of the file that is open in the editor to your messages. When off, the path is added only along with text you select | v2.1.271 |
| `attachSelection` | `true` | Add the text you select in the editor to your messages and show it in the prompt box. When off, you can still [add a selection as an @-mention](/docs/en/vs-code-guide) | v2.1.300 |
| `respectGitIgnore` | `true` | Exclude files that match `.gitignore` patterns from @-mention suggestions for workspace-relative paths and from selection context in the chat panel | - |
| `autosave` | `true` | Auto-save files before the Read, Edit, and Write tools run | - |
| `showFixActions` | `true` | Show **Fix with Claude Code** on editor errors, warnings, and failed tests. Selecting it puts a fix request in the prompt box | v2.1.331 |

On v2.1.225 or later, VS Code reads `initialPermissionMode` from your user settings and ignores workspace values. In a WSL, SSH, or dev container window, set it in VS Code's remote settings.

### Appearance settings

These settings control where Claude opens and what the chat panel shows:

| Setting | Default | Description | Minimum version |
| :- | :- | :- | :- |
| `newLook` | Varies by install | Switch the design of the chat panel and the sessions list. Requires a window reload | v2.1.333 |
| `useTerminal` | `false` | Launch Claude in terminal mode instead of the chat panel | - |
| `preferredLocation` | `panel` | Where Claude opens: `sidebar` or `panel` (editor tab) | - |
| `lockEditorGroups` | `true` | Lock the editor groups Claude starts for its tabs, so files you open while a Claude tab is focused go to another group | v2.1.274 |
| `openSessionsInActiveGroup` | `false` | When no editor group has Claude tabs, use the active group for tabs you open from the sessions list | v2.1.335 |
| `focusView` | `false` | Hide tool calls, tool results, and thinking behind expandable rows. On v2.1.225 or later, Claude's latest to-do list stays visible | v2.1.221 |
| `scrollToBottomOnSend` | `true` | Scroll the conversation to the bottom when you send a message. When off, the conversation stays where you left it | v2.1.275 |
| `pinPrompt` | `true` | Keep your message pinned at the top while you scroll through Claude's reply | v2.1.330 |
| `showMessageTimestamps` | `true` | Show when each message was sent. With the **New Look** setting on, most timestamps appear on hover | v2.1.284 |
| `promptSuggestions` | `true` | Show a suggested next prompt (section: Use or turn off suggested prompts) in the prompt box after Claude replies | v2.1.326 |
| `contextUsageThreshold` | `50` | Show the context indicator when context usage exceeds this percentage | v2.1.330 |
| `spinnerVerbs` | `{"mode": "append", "verbs": []}` | Set the verbs the conversation spinner rotates through while a turn runs, with the same `mode` and `verbs` fields as the CLI's [`spinnerVerbs`](/docs/en/settings-reference). | - |
| `hideOnboarding` | `false` | Hide the onboarding checklist (graduation cap icon) | - |

### Keyboard and session settings

These settings control keyboard shortcuts, notifications, and what happens to idle or interrupted sessions:

| Setting | Default | Description | Minimum version |
| :- | :- | :- | :- |
| `useCtrlEnterToSend` | `false` | Use Ctrl/Cmd+Enter instead of Enter to send prompts | - |
| `escapeStopsClaude` | `true` | Stop Claude mid-turn with `Esc`. When off, click **Stop** instead. `Esc` still closes menus and declines permission requests and questions | v2.1.330 |
| `enableNewConversationShortcut` | `false` | Enable Cmd/Ctrl+N to start a new conversation | - |
| `enableReopenClosedSessionShortcut` | `true` | Use Cmd/Ctrl+Shift+T to reopen the most recently closed Claude session tab (section: VS Code commands and shortcuts). | - |
| `archiveInactiveSessions` | `14` | [Archive a session automatically](/docs/en/vs-code-guide) after this many days without activity: `1`, `2`, `7`, or `14`. Set `0` to turn it off | v2.1.265 |
| `continueAfterReload` | `true` | After a window reload, Claude [continues the step that was interrupted](/docs/en/vs-code-guide) in the restored session | v2.1.274 |
| `systemNotifications` | `false` | Get a notification from your operating system when Claude finishes or needs your answer while you're in another window. Requires the **New Look** setting to be on | v2.1.354 |

### Startup settings

These settings control how the VS Code extension starts Claude Code:

| Setting | Default | Description |
| :- | :- | :- |
| `environmentVariables` | `[]` | Set environment variables for chat panel sessions, as a list of objects with `name` and `value` fields |
| `usePythonEnvironment` | `true` | Activate the workspace's Python environment when running Claude. Requires the Python extension. |
| `disableLoginPrompt` | `false` | Skip authentication prompts (for third-party provider setups) |
| `claudeProcessWrapper` | - | Executable used to launch the Claude process. The bundled binary path is passed as the first argument when present. Set this to a separately installed `claude` binary if the extension build doesn't include one for your platform. |

If you set the [`CLAUDE_CONFIG_DIR`](/docs/en/env-vars) variable in the `environmentVariables` setting, use an absolute path. The extension doesn't expand `~` and ignores a relative value.

#### Run your own Claude Code binary

To run your own `claude` binary in the chat panel when the VS Code extension bundles one, set `claudeProcessWrapper` to a binary from Claude Code v2.1.339 or later. Setting it also changes other behavior. For example, conversations can start in a different [permission mode](/docs/en/permission-modes), and [terminal and tab access](/docs/en/vs-code-troubleshooting) is unavailable.

An earlier binary reads the bundled binary path as a prompt and can fail with `unknown option` errors. To use an earlier binary on macOS or Linux, set `claudeProcessWrapper` to an executable shell script that drops its first argument and passes the rest to that binary.

## Use the prompt box's command menu

To run a command or change how Claude Code is set up, type `/` in the [prompt box](/docs/en/vs-code-guide) and select an entry from the command menu. Entries with a terminal icon open in VS Code's integrated terminal.

This table lists some of the entries that let you customize Claude Code, with the VS Code extension version each requires:

| Entry | What you can do | Minimum version |
| :- | :- | :- |
| **Slash commands** | Browse, filter, and run commands such as `/usage` or [`/remote-control`](/docs/en/remote-control) | v2.1.257 |
| `/skills` | Change a [skill's visibility](/docs/en/skills) | v2.1.280 |
| **Instructions** | Open or create the [CLAUDE.md files](/docs/en/memory) Claude reads | v2.1.274 |
| **Memory** | Turn [auto memory](/docs/en/memory) on or off. While it's on, read, edit, or delete saved memories | v2.1.274, or v2.1.275 to read, edit, or delete |
| **Output styles** | Pick an [output style](/docs/en/output-styles) or build a custom one | v2.1.257, or v2.1.261 to build |
| **Permissions** | View the session's Allow, Ask, and Deny [permission rules](/docs/en/permissions). Add or remove rules in your user, project, or local settings. You can't edit rules from other sources, such as managed settings or approvals made for this session only | v2.1.269 |
| **Hooks** | View the session's [hooks](/docs/en/hooks) by event. Add, edit, or remove hooks saved in your user, project, and local settings files. You can't edit hooks from other sources, such as managed settings or plugins | v2.1.269 |
| **Sandbox** | See whether Claude's Bash commands run [sandboxed](/docs/en/sandboxing), switch the sandbox mode, and add [excluded commands](/docs/en/settings-reference) | v2.1.280 |
| **Enable Remote Control for all sessions** | [Connect sessions to Remote Control automatically](/docs/en/remote-control). The change also applies to sessions already open in VS Code, and turning it off disconnects them | v2.1.203, or v2.1.261 for sessions in your other VS Code windows |

## VS Code commands and shortcuts

These tables list common commands, their keyboard shortcuts, and the VS Code extension version each requires. To run most commands by name, open the Command Palette with `Cmd+Shift+P` (Mac) or `Ctrl+Shift+P` (Windows/Linux), then type "Claude Code". If a shortcut requires Claude to be focused, run the **Focus Input** command from the editor to move focus to the [prompt box](/docs/en/vs-code-guide) before you press the shortcut.

### Commands to open and navigate Claude Code

These commands open Claude Code, move your focus, or change the view:

| Command | Shortcut | Description | Minimum version |
| :- | :- | :- | :- |
| Focus Input | `Cmd+Esc` (Mac) / `Alt+Y` (Windows) / `Ctrl+Esc` (Linux) | Toggle focus between editor and Claude | - |
| Open in New Tab | `Cmd+Shift+Esc` (Mac) / `Shift+Alt+Y` (Windows) / `Ctrl+Shift+Esc` (Linux) | Open a new conversation as an editor tab | - |
| Open in New Window | - | Open a new conversation in a separate window | - |
| Open in Side Bar | - | Open Claude in the sidebar. To prefill a new conversation on Claude Code v2.1.330 or later, bind a key to `claude-vscode.sidebar.open` with `"args": { "prompt": "Review this file" }` | - |
| Open in Terminal | - | Open Claude in terminal mode (section: Switch to terminal mode) | - |
| Focus Last Message | - | Move keyboard focus to the chat panel's newest message or a waiting permission prompt | v2.1.268 |
| Go to Previous Prompt, Go to Next Prompt | `Cmd+Option+Up`, `Cmd+Option+Down` (Mac) / `Ctrl+Alt+Up`, `Ctrl+Alt+Down` (Windows/Linux) | Scroll the conversation to your previous or next prompt. The shortcuts require Claude to be focused. Requires Claude Code v2.1.339 or later with the **New Look** setting on | v2.1.339 |
| Toggle Focus View | `Ctrl+Option+F` (Mac) / `Ctrl+Alt+F` (Windows/Linux) | Hide or show tool activity in the conversation. The shortcut requires a visible chat panel | v2.1.221 |

On Windows, `Alt+Y` and `Shift+Alt+Y` require extension version 2.1.335 or later. If your VS Code window on Windows is connected to WSL, an SSH host, or a dev container, use `Alt+Y` and `Shift+Alt+Y` there too.

### Commands for prompts and edits

These commands add to your prompt or act on Claude's edits:

| Command | Shortcut | Description | Minimum version |
| :- | :- | :- | :- |
| Insert @-Mention Reference | `Option+K` (Mac) / `Alt+K` (Windows/Linux) | Insert a reference to the current file and selection (requires editor to be focused) | - |
| Add Cell to Chat | - | Add a notebook cell, its text output or error, and an @-mention of the notebook to the prompt box | v2.1.331 |
| Resolve Merge Conflicts | - | Put a conflict-resolution request in the prompt box. Click this command's button in a conflicted file's **Editor Toolbar** or on Source Control's **Merge Changes** | v2.1.331 |
| `claude-vscode.toggleDictation` | `Cmd+D` (Mac) / `Ctrl+D` (Windows/Linux) | Start or stop [voice dictation](/docs/en/voice-dictation). The shortcut requires Claude to be focused. This command isn't in the Command Palette | - |
| Accept Change at Cursor | - | Accept the change at the cursor while [reviewing a proposed edit](/docs/en/vs-code-guide) one change at a time | v2.1.275 |
| Reject Change at Cursor | - | Revert the change at the cursor while reviewing a proposed edit one change at a time | v2.1.275 |
| Review Session Changes | - | Open a read-only diff tab of the files Claude edited in this session. The tab omits some files, such as those changed only by shell commands. Not available in terminal mode (section: Switch to terminal mode). Requires Claude Code v2.1.334 or later | v2.1.334 |

### Commands for sessions, logs, and sign-out

These commands manage your sessions and the VS Code extension:

| Command | Shortcut | Description | Minimum version |
| :- | :- | :- | :- |
| New Session | `Cmd+N` (Mac) / `Ctrl+N` (Windows/Linux) | Start a new conversation. Requires Claude to be focused and `enableNewConversationShortcut` set to `true` | - |
| Reopen Closed Session | `Cmd+Shift+T` (Mac) / `Ctrl+Shift+T` (Windows/Linux) | Reopen the Claude session tab you last closed. If the last tab you closed was a file, the shortcut reopens that file | - |
| Next Session, Previous Session | - | Switch to the session below or above the current session in [Session history](/docs/en/vs-code-guide). Requires Claude Code v2.1.339 or later with the **New Look** setting on | v2.1.339 |
| Rename Session Tab | - | Rename the session in the active Claude tab | v2.1.257 |
| Add Session Tab to Group | - | Add the session in the active Claude tab to a [session group](/docs/en/vs-code-guide) you pick or create | v2.1.257 |
| Mark Session as Unread | - | Mark the session in the active Claude tab as unread in the sessions list | v2.1.257 |
| Show Logs | - | View extension debug logs | - |
| Logout | - | Sign out of your Anthropic account | - |

## Use a screen reader

The chat panel works with screen readers without any setup, on VS Code extension version 2.1.236 or later. For the terminal interface, turn on the Claude Code CLI's separate [screen reader mode](/docs/en/accessibility).

Your screen reader announces these events in the chat panel:

* **Replies**: each reply once it's complete, with code blocks summarized as a line count
* **Requests**: permission prompts, questions from Claude, and plans ready for your review
* **Status changes**: for example, when Claude starts working, is ready for input, or queues your message
* **Errors and consent prompts**: errors in the conversation, the [usage-credits consent prompt](/docs/en/model-config), and the [flagged-request prompt](/docs/en/model-config)

### Move through a conversation with a screen reader

You can move through the conversation in these ways:

* **Jump between turns**: use heading navigation. Each prompt and its reply has a hidden heading labeled with the prompt that started it.
* **Read at your own pace**: press `Tab` until focus reaches the conversation.
* **Go to the newest message or a waiting permission prompt**: run **Claude Code: Focus Last Message** from the Command Palette.

### Use the keyboard to change where an approval is saved

Some permission prompt options save your approval, and the option's label says where, such as "all projects" or "this session". To change that from the keyboard, focus the option and press the `Left` or `Right` arrow key. Requires Claude Code v2.1.268 or later.

## Connect the Claude Code CLI, scripts, and links to VS Code

You can connect the Claude Code CLI to VS Code or open a conversation from a script or link.

### VS Code extension vs. Claude Code CLI

Claude Code also comes as a command-line interface (CLI) that you run in a terminal. The VS Code extension and the CLI share your conversation history and [Claude Code settings](/docs/en/settings), so you can start a task in one and continue it in the other.

Some [commands](/docs/en/commands) and the [`!` shell shortcut](/docs/en/interactive-mode) are available only in the CLI. To use them, run the CLI in VS Code's terminal.

### Run the Claude Code CLI with VS Code

The VS Code extension's copy of Claude Code is for the chat panel and doesn't add the `claude` command to your terminal. To run `claude` in any terminal, including VS Code's, install the [standalone CLI](/docs/en/setup). If your shell still can't find the command, [verify your PATH](/docs/en/troubleshoot-install).

When the CLI is connected to the extension, diffs open in the editor and Claude can read VS Code's errors and warnings. How you connect depends on the terminal:

* **VS Code's integrated terminal**: with the extension installed, open the terminal with `` Ctrl+` ``, and run `claude`. The CLI connects automatically.
* **An external terminal**: run `claude` in the folder that's open in VS Code, type `/ide`, and select VS Code.

If you type `/ide` and see `No available IDEs detected`, check that the extension is installed and that the folder where you ran `claude` is open in VS Code.

#### Continue a chat panel conversation in the CLI

To continue a [chat panel](/docs/en/vs-code-guide) conversation in the CLI, run `claude --resume` in the folder where you started the conversation, then select the conversation.

#### Switch to terminal mode

You can have the [Claude icon](/docs/en/vs-code) in the editor open the CLI instead of the chat panel. To set this up, open the [**Use Terminal** setting](vscode://settings/claudeCode.useTerminal), or search VS Code's settings for `claudeCode.useTerminal`, and check the box. Requires the [standalone CLI](/docs/en/setup).

### How the Claude Code CLI connects to VS Code

The CLI connects to VS Code through a local [MCP](/docs/en/mcp) server named `ide`, which the VS Code extension runs. You don't configure it, so it's hidden from `/mcp`. To review it, see what the CLI sends (section: Editor context the CLI sends) and how the connection is secured. If your organization allowlists MCP tools with a [`PreToolUse` hook](/docs/en/hooks), account for this server's tools in the hook.

#### Editor context the CLI sends

While the CLI is connected, it sends your editor selection and the active file's path with each prompt. The CLI's transcript shows `⧉ Selected N lines from <file>` when a selection is included. You can limit what it sends:

* **All files**: turn off both the [**Attach Selection** and **Attach Open File** settings](/docs/en/vs-code-guide).
* **Sensitive files**: to exclude a sensitive file such as `.env`, add a [`Read` deny rule](/docs/en/permissions) for its path. A matching deny rule prevents both the selected text and the open-file notice for that file from reaching Claude.

#### Connection security for the IDE MCP server

**Transport and authentication.** The server binds to `127.0.0.1` on a random port in the range 10000–65535, and the port is not configurable. The transport and the auth token work as follows:

* **Transport**: unencrypted `ws://`. Because the socket is loopback-only, any process that could capture the traffic can also read the token from the lock file, so TLS would not add protection.
* **Auth token**: each extension activation generates a fresh random auth token and writes it to a lock file at `~/.claude/ide/<port>.lock`. The CLI must present the token as the `X-Claude-Code-Ide-Authorization` header to connect.
* **Lock file permissions**: on macOS and Linux, the lock file has `0600` permissions, so only the user running VS Code can read it. If you start VS Code with `CLAUDE_CONFIG_DIR` in its environment, the lock file is written to `$CLAUDE_CONFIG_DIR/ide/` instead.

#### Tools on the IDE MCP server

**Tools exposed to the model.** Only two of the server's tools are visible to the model. The CLI filters out the rest before the tool list reaches Claude.

| Tool name (as seen by hooks) | What it does | Read-only |
| - | - | - |
| `mcp__ide__getDiagnostics` | Returns language-server diagnostics: the errors and warnings in VS Code's Problems panel. Optionally scoped to one file. | Yes |
| `mcp__ide__executeCode` | Runs Python code in the active Jupyter notebook's kernel. You confirm each run. | No |

The `mcp__ide__executeCode` tool needs an active notebook, a Python kernel, and the Jupyter extension, `ms-toolsai.jupyter`.

#### Match the VS Code diagnostics tools in hooks and permission rules

Claude reads VS Code's errors and warnings with a different tool in the CLI and in the chat panel. To cover both in a hook or permission rule, name `mcp__ide__getDiagnostics` for the CLI and `mcp__claude-vscode__getDiagnostics` for the chat panel. The chat panel's tool requires Claude Code v2.1.285 or later.

This `~/.claude/settings.json` example blocks both diagnostics tools with [deny rules](/docs/en/permissions):

```json theme={null}
{
  "permissions": {
    "deny": [
      "mcp__ide__getDiagnostics",
      "mcp__claude-vscode__getDiagnostics"
    ]
  }
}
```

#### Confirm Jupyter notebook cell runs

**Jupyter execution always asks first.** `mcp__ide__executeCode` can't run anything silently. Each call goes through these steps:

1. The code appears as a new cell at the end of the active notebook.
2. A Quick Pick menu asks you to select **Execute** or **Cancel**. If you cancel or press `Esc`, nothing runs.

The Quick Pick confirmation is separate from `PreToolUse` hooks. An allowlist entry for `mcp__ide__executeCode` lets Claude *propose* running a cell; the Quick Pick inside VS Code is what lets it *actually* run.

### Open a Claude Code tab from other tools

To open a Claude Code tab from a shell alias or script, open the URL `vscode://anthropic.claude-code/open`. The tab opens in the focused VS Code window, and VS Code starts first if it isn't running.

These commands open the URL from your shell:

> [tab] macOS
>
> ```bash theme={null}
> open "vscode://anthropic.claude-code/open"
> ```

> [tab] Linux
>
> ```bash theme={null}
> xdg-open "vscode://anthropic.claude-code/open"
> ```

> [tab] Windows PowerShell
>
> ```powershell theme={null}
> Start-Process "vscode://anthropic.claude-code/open"
> ```

> [tab] Windows CMD
>
> ```cmd theme={null}
> start "" "vscode://anthropic.claude-code/open"
> ```

The URL takes two optional query parameters:

| Parameter | Description |
| - | - |
| `prompt` | Text to pre-fill in the prompt box. Must be URL-encoded. The prompt is pre-filled but not submitted automatically. |
| `session` | [ID of a session](/docs/en/headless) to resume, from the folder open in VS Code. If the session isn't found, a fresh conversation starts. |

For example, this URL opens a tab with "review my changes" in the prompt box:

```text theme={null}
vscode://anthropic.claude-code/open?prompt=review%20my%20changes
```

### Share a plugin install link

To send someone straight to installing a specific [plugin](/docs/en/plugins/overview), give them the VS Code extension's `install-plugin` URL. Opening it launches or focuses VS Code, opens the chat panel, and opens the plugins dialog on that plugin's scope choice. Nothing installs until the person picks a scope. If the plugin's marketplace isn't configured in their Claude Code yet, the dialog first asks them to add it.

This example links to the `code-review` plugin in Anthropic's official marketplace. Replace the `plugin` and `marketplace` values with your plugin's:

```text theme={null}
vscode://anthropic.claude-code/install-plugin?plugin=code-review&marketplace=anthropics/claude-plugins-official
```

The `install-plugin` URL takes these query parameters:

| Parameter | Description |
| - | - |
| `plugin` | The plugin's name as its marketplace lists it. Required. |
| `marketplace` | The marketplace's [source](/docs/en/plugins/install): a GitHub `owner/repo`, an `https://` URL, or a git SSH address such as `git@github.com:owner/repo.git`. Defaults to `anthropics/claude-plugins-official` when omitted. |

If a link fails with `Invalid plugin installation URL`, check that you set the `marketplace` parameter to the marketplace's source, because the marketplace's name isn't accepted. To pin a marketplace outside the `anthropics` GitHub organization to a branch or tag, add `%23` and the branch or tag name to the end of the `marketplace` value.

On GitHub, put the URL in a code block, because [the link renders as plain text](/docs/en/deep-links) there.

## Disable or uninstall the VS Code extension

To turn the Claude Code extension off or remove it, open VS Code's Extensions view, select **Claude Code**, and choose an action:

* **Disable**: turn the extension off and keep it installed. To turn it off for the current workspace, select **Disable (Workspace)** from the **Disable** button's dropdown.
* **Uninstall**: remove the extension. Afterward, you can [remove the data it leaves](/docs/en/vs-code-troubleshooting) and [keep the Claude Code CLI from reinstalling it](/docs/en/vs-code-troubleshooting).

## Related resources

* [CLI reference](/docs/en/cli-reference): commands and flags for `claude`
* [Launch sessions from links](/docs/en/deep-links): open a terminal session from a `claude-cli://` link


Source: https://code.claude.com/docs/en/vs-code-troubleshooting

# Troubleshoot the VS Code extension

> Fix the Claude Code VS Code extension when you can't install it, start it, or sign in, or when a button, shortcut, or conversation is missing.

If the [VS Code extension](/docs/en/vs-code) isn't working, first update it in VS Code's Extensions view. Then open the Command Palette with `Cmd+Shift+P` (Mac) or `Ctrl+Shift+P` (Windows/Linux) and run **Developer: Reload Window**.

## Look up an error message

The following table links messages and symptoms to their fixes:

| What you see | Where to go |
| - | - |
| `API Error: 403 Request not allowed` after you sign in | [403 Forbidden after login](/docs/en/troubleshoot-install) |
| `Not logged in · Please run /login` | The chat panel asks you to sign in |
| You're asked to sign in again after you already signed in | [Not logged in or token expired](/docs/en/troubleshoot-install) |
| A message that ends with `managed by your organization and must be completed in the terminal.` | [Sign in to a Claude apps gateway](/docs/en/vs-code) |
| Cloud provider credentials work in your terminal but not in the VS Code extension | [Bedrock, Agent Platform, or Foundry credentials not loading](/docs/en/troubleshoot-install) |
| `SSL certificate verification failed` or `Self-signed certificate detected` | [SSL certificate errors](/docs/en/errors) |
| `Claude Code process exited with code 1`, or another code | [Claude Code process exited with code N](/docs/en/errors) |
| `Claude Code didn’t finish starting in time` / `Claude Code did not finish starting` / `Subprocess initialization did not complete within 60000ms` | [Subprocess initialization did not complete within 60000ms](/docs/en/errors) |
| `Could not locate the Claude CLI on PATH` | [Could not locate the Claude CLI on PATH](/docs/en/errors) |
| `The connection to Claude Code ended. Your message may not have been processed` / `The connection to Claude Code ended before this message completed` | [The connection to Claude Code ended](/docs/en/errors) |
| `The Claude Code program for this computer, the <build> build, could not be found` / `Claude Code couldn’t start. The program for this computer, the <build> build, couldn’t be found` | [The Claude Code program for this computer could not be found](/docs/en/errors) |
| `Couldn’t set the model: Settings file is not valid JSON` / `Failed to set model: Settings file is not valid JSON` | [Fix a broken settings file](/docs/en/settings) |
| A notice about removed invisible characters when you send a message | Nothing was sent. The cleaned text is back in the prompt box. See [Invisible characters in prompts](/docs/en/interactive-mode) |
| `Removed 3 invisible characters from the pasted text`, or another count | The text went in without those characters. See [Invisible characters in prompts](/docs/en/interactive-mode) |
| `The usage fix wasn’t fully sent. Open usage and try again.` after Remote Control connected | [Disconnect Remote Control](/docs/en/remote-control), then try again |
| `Claude Code couldn’t load` | The chat panel is blank or couldn't load |
| `This session is still open somewhere else` | A conversation is still open somewhere else |
| `was not reopened` / `Something went wrong` | A conversation freezes or was not reopened |
| `Dictation error:` / `Couldn’t load cloud sessions` / `Cloud sessions could not be loaded` behind a proxy | Dictation or the Cloud tab fails behind a TLS-inspecting proxy |
| `Feedback is turned off by your organization's policy or this environment's settings.` | Feedback is turned off |
| `claude` isn't found in VS Code's integrated terminal | [Run the Claude Code CLI with VS Code](/docs/en/vs-code-settings) |

## A button or command is missing

If you can't find a button or command, check whether it needs the [**New Look** setting](/docs/en/vs-code-settings) or [changes with that setting](/docs/en/vs-code-settings). Also update the VS Code extension in the Extensions view, because features and [commands](/docs/en/vs-code-settings) have minimum versions. The extension's version number matches the version of Claude Code it bundles.

## Fix install, startup, and sign-in problems

These problems can keep you from installing the VS Code extension, opening the [chat panel](/docs/en/vs-code-guide), or starting a conversation.

### You can't install the VS Code extension

If an [install link](/docs/en/vs-code) doesn't open your editor, allow your browser to open it when asked. You can also press `Cmd+Shift+X` (Mac) or `Ctrl+Shift+X` (Windows/Linux) in the editor and search for "Claude Code".

If the Claude Code extension isn't listed, download the `.vsix` file for your platform from [Open VSX](https://open-vsx.org/extension/Anthropic/claude-code). Then run **Extensions: Install from VSIX** from the Command Palette.

### Claude icon not visible

If you don't see the [Claude icon](/docs/en/vs-code) at the top right of the editor or in the Activity Bar on the left, try these checks:

* **Open a file**: the editor's icon appears while a file is open
* **Check workspace trust**: The VS Code extension doesn't work in [Restricted Mode](https://code.visualstudio.com/docs/editor/workspace-trust). If you trust the folder, run **Workspaces: Manage Workspace Trust** from the Command Palette.
* **Check your VS Code version**: open VS Code's **About** dialog and confirm it's 1.94.0 or later
* **Check for conflicts**: temporarily turn off other AI extensions

You can also [open the chat panel from the Status Bar or Command Palette](/docs/en/vs-code-guide).

### The chat panel is blank or couldn't load

If the chat panel opens empty, update the VS Code extension to v2.1.309 or later and run **Developer: Reload Window** from the Command Palette. If you then see a `Claude Code couldn’t load` notice, try the steps in the notice.

If the chat panel still doesn't load, run **Claude Code: Show Logs** from the Command Palette and copy the log. Remove anything private from it, then [report the issue](https://github.com/anthropics/claude-code/issues) on the public tracker.

### The chat panel asks you to sign in

An unexpected request to sign in has a different fix in each of these cases:

* **You see `Not logged in · Please run /login`**: sign in on the screen that opens automatically. If no screen opens, run **Developer: Reload Window** from the Command Palette.
* **You set `ANTHROPIC_API_KEY` in your shell**: sign in with your Claude account. To use the key instead, follow these steps:
  1. Install the [standalone CLI](/docs/en/setup).
  2. Run `claude` in that shell and [approve the key](/docs/en/authentication).
  3. Quit VS Code and start it from that shell with `code .` so it inherits the variable.

### Claude doesn't respond

If Claude doesn't respond to a prompt, install the [standalone CLI](/docs/en/setup) and run `claude` in your terminal to look for a more detailed error. Then report the problem (section: Report a problem).

## Fix session problems

These problems appear when you resume a conversation, reload the window, or run [subagents](/docs/en/sub-agents). For a conversation you can't find, see [Find a missing session](/docs/en/vs-code-guide).

### A conversation is still open somewhere else

If you see `This session is still open somewhere else` in place of the prompt box, another Claude Code process has the conversation open. Using a conversation in two places can mix up its messages, so make sure the other process has ended before you click **Open here anyway**:

* **You have it open elsewhere**: exit `claude` in the terminal where it's running, or close the conversation in the other VS Code window.
* **You have nothing else open**: wait about 10 minutes. A process from before the VS Code extension restarted usually ends within that time.

### A resumed conversation is blank at first

When you [resume a past conversation](/docs/en/vs-code-guide) or one [comes back after a reload](/docs/en/vs-code-guide), its messages can stay blank while the conversation's Claude Code process starts. After about a second, `Waiting for your plugins…` or `Starting Claude Code…` appears in the empty space.

Wait for the messages. They appear once the process is ready, or after 20 seconds if starting takes longer.

### A conversation freezes or was not reopened

If you see `was not reopened` in a notice after a reload, the conversation failed to finish opening twice in a row, so a new chat opened. The conversation is unchanged. To try again, click **Open it anyway**.

If the chat panel freezes or shows `Something went wrong` while a conversation loads, run **Developer: Reload Window** from the Command Palette. On VS Code extension version 2.1.301 or later, a new chat opens after the conversation fails to load twice.

### Plan mode is off after you resume

If [plan mode](/docs/en/vs-code-guide) is off after you resume a conversation and you want to keep planning, [switch the permission mode](/docs/en/vs-code-guide) to **Plan** before you send your next message.

When the conversation you resume ended in plan mode, Claude Code restores plan mode. Requires Claude Code v2.1.246 or later. In the following cases, Claude Code restores plan mode only if you switched to plan mode in version 2.1.335 or later of the VS Code extension:

* The extension [chooses the starting permission mode](/docs/en/permission-modes) from the `claudeCode.initialPermissionMode` setting or from the permission mode you selected in an earlier conversation
* You configured the `claudeCode.claudeProcessWrapper` setting
* A [deny rule](/docs/en/permissions) removes the [`ExitPlanMode`](/docs/en/tools-reference) tool
* The [`permissions.denyInsteadOfPrompting`](/docs/en/settings-reference) setting is on

### Run in background is missing under a subagent

You see the **Run in background** action as soon as Claude starts waiting for a [subagent](/docs/en/sub-agents) it spawned from the main conversation. Under a command, the action appears after about two seconds.

By default in VS Code, most subagents don't show this action. To see why for one subagent, check which agent it branches from in the [agent map](/docs/en/vs-code-guide):

* **The main agent**: the subagent started in the background, so Claude isn't waiting for it and you can keep working as you are. To have Claude wait for subagents instead, see [Let Claude wait for a subagent](/docs/en/sub-agents).
* **Another subagent**: the action appears only for subagents the main agent spawned. To end a [nested subagent](/docs/en/sub-agents) early, click its row in the map, then click **Stop agent** on its card. A subagent waiting for it then continues.

## Claude can't see your terminal commands or open tabs

If Claude can't [see your terminal commands or open tabs](/docs/en/vs-code-guide) from the chat panel, check for these common causes:

* **No shell integration**: Claude looks up commands through VS Code's [shell integration](https://code.visualstudio.com/docs/terminal/shell-integration), which isn't available in Command Prompt or in Windows PowerShell under its default execution policy. For terminals without it, [include the output with `@terminal`](/docs/en/vs-code-guide).
* **Attach Open File is off**: Claude can't list your tabs while the [Attach Open File setting](/docs/en/vs-code-guide) is off
* **You use a third-party provider or turned off telemetry**: terminal and tab access is unavailable on Amazon Bedrock and in [other sessions that skip feature flags](/docs/en/env-vars)
* **A process wrapper is set**: terminal and tab access is unavailable when you set the [`claudeProcessWrapper` extension setting](/docs/en/vs-code-settings)

## Fix keyboard shortcuts

A shortcut can fail when your operating system or Claude Code already uses its keys.

### Cmd+Esc does nothing on macOS

On macOS Tahoe and later, the system's Game Overlay uses `Cmd+Esc` by default, so VS Code doesn't receive it. To free the shortcut, go to **System Settings > Keyboard > Keyboard Shortcuts > Game Controllers** and uncheck **Game Overlay**.

Alternatively, rebind the VS Code extension to a different key: open the VS Code [Keyboard Shortcuts editor](https://code.visualstudio.com/docs/configure/keybindings) (`Cmd+K Cmd+S`), search for `Claude Code: Focus Input`, and assign a new binding. If the command appears more than once in the results, assign the same keybinding to each row.

### Ctrl+J adds a new line in the prompt box

To stop `Ctrl+J` from adding a line, [unbind the key](/docs/en/keybindings) in `~/.claude/keybindings.json`, then run **Developer: Reload Window** from the Command Palette. Requires VS Code extension version 2.1.309 or later. If you set the [`CLAUDE_CONFIG_DIR`](/docs/en/env-vars) variable, `keybindings.json` is in that directory.

If you already have the file, add the `"ctrl+j": null` line to the `bindings` object of the entry whose `context` field is `Chat`. If the file has no `Chat` entry, add one.

This example is a whole `keybindings.json` file that unbinds `Ctrl+J`:

```json theme={null}
{
  "bindings": [
    {
      "context": "Chat",
      "bindings": {
        "ctrl+j": null
      }
    }
  ]
}
```

If `Ctrl+J` still adds a line, run **Claude Code: Show Logs**. If the log includes `Ctrl+J in the chat input still inserts a newline`, fix the problem that message names.

## Dictation or the Cloud tab fails behind a TLS-inspecting proxy

If your network's proxy inspects TLS traffic, [voice dictation](/docs/en/voice-dictation) and the [**Cloud** tab](/docs/en/vs-code-guide) can fail until Claude Code trusts the proxy's certificate. You see messages such as these:

* **Dictation**: `Dictation error: Couldn’t connect to the speech service`, or `Dictation error: WebSocket error:` on earlier versions. To confirm the cause, run **Claude Code: Show Logs** from the Command Palette. Check the newest `WebSocket error` line for a certificate error such as `unable to get local issuer certificate`.
* **Cloud tab**: `Couldn’t load cloud sessions`, `Cloud sessions could not be loaded`, or `Cloud sessions could not be read right now`. You might also see `Your organization's policy could not be checked`. Earlier versions show `Remote server is not connected`.
* **Extension log**, which **Claude Code: Show Logs** opens: `an authority that Claude Code does not trust`

To trust the certificate, follow these steps with VS Code extension version 2.1.307 or later:

**1. Get the certificate**

Ask your IT team for the proxy's root CA certificate as a PEM file.

**2. Point Claude Code at the certificate**

In the `env` block of `~/.claude/settings.json`, set the [`NODE_EXTRA_CA_CERTS`](/docs/en/network-config) variable to the file's full path, without `~`. On Windows, double each backslash, as in `C:\\certs\\example-ca.pem`.

If your window is connected to WSL, an SSH host, or a dev container, put the certificate file and the setting on that system.

```json ~/.claude/settings.json theme={null}
{
  "env": {
    "NODE_EXTRA_CA_CERTS": "/etc/ssl/certs/example-ca.pem"
  }
}
```

**3. Try again**

Run **Developer: Reload Window**, then start a recording or open the [**Cloud** tab](/docs/en/vs-code-guide). Click **Reconnect** if it appears.

If the error returns, run **Claude Code: Show Logs** and search for `NODE_EXTRA_CA_CERTS`. If Claude Code can't use the certificate file, the matching line gives the reason.

## Math in a response shows as code instead of an equation

If a response shows LaTeX code such as `\frac{a}{b}` instead of an equation, check that the VS Code extension is version 2.1.301 or later. Then ask Claude to send the formula again by itself as a `$$` block.

## VS Code extension returns after an uninstall

The [Claude Code CLI](/docs/en/vs-code-settings) reinstalls the VS Code extension when you run `/ide` from an external terminal while VS Code is running. Before v2.1.318, starting `claude` in the integrated terminal also reinstalled it.

To stop the CLI from reinstalling the extension, set the [`autoInstallIdeExtension`](/docs/en/settings-reference) key to `false` in `~/.claude.json`, then [uninstall the extension](/docs/en/vs-code-settings) again.

## Remove data after you uninstall the VS Code extension

Uninstalling the extension leaves Claude Code's data on your computer, including:

* Sessions in `~/.claude/projects`, which the CLI also reads. To delete one project's sessions and related local data, run [`claude purge`](/docs/en/claude-directory), which needs the [standalone CLI](/docs/en/setup).
* Settings in `~/.claude/settings.json`, which the CLI also reads. To remove a setting, delete its key from that file.
* `claudeCode.*` settings in your VS Code user settings. To remove them, run **Preferences: Open User Settings (JSON)** from the Command Palette and delete the `claudeCode.*` lines.
* Your saved [login](/docs/en/authentication), which the CLI also uses. To remove it, type `/logout` in the prompt box before you uninstall, or run `claude auth logout` from the standalone CLI at any time. When you log out, you also lose saved MCP server logins and plugin secrets.

To remove your [bookmarks](/docs/en/vs-code-guide) and each session's saved permission mode, delete the extension's storage directory for your platform.

These commands delete the directory for a local VS Code window:

> [tab] macOS
>
> ```bash theme={null}
> rm -rf ~/Library/"Application Support"/Code/User/globalStorage/anthropic.claude-code
> ```

> [tab] Linux
>
> ```bash theme={null}
> rm -rf ~/.config/Code/User/globalStorage/anthropic.claude-code
> ```

> [tab] Windows PowerShell
>
> ```powershell theme={null}
> Remove-Item -Recurse -Force "$env:APPDATA\Code\User\globalStorage\anthropic.claude-code"
> ```

## Report a problem

To report a bug, click `/` in the prompt box and click **Report a problem** in the [command menu](/docs/en/vs-code-settings). You can also type `/bug` or `/feedback` with an optional description that prefills the report. When you submit the report and you're signed in to Anthropic on a first-party connection, Claude Code sends it to Anthropic. Requires Claude Code v2.1.229 or later.

On a third-party provider, or without Anthropic credentials, nothing is sent. The report dialog says so before you write. Submitting saves the report as a [local archive under `~/.claude/feedback-bundles/`](/docs/en/data-usage) with known API key and token patterns redacted. Saving the report on your computer requires Claude Code v2.1.284 or later. Send the archive to your Anthropic account representative or attach it to a support request.

### Feedback is turned off

If your organization's policy turns product feedback off, **Report a problem** doesn't appear in the [command menu](/docs/en/vs-code-settings). The `/bug` and `/feedback` commands show a `Feedback is turned off by your organization's policy or this environment's settings.` notice instead of opening the report. With Claude Code v2.1.284 or later, if you set the `DISABLE_FEEDBACK_COMMAND` or `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` environment variable, feedback is also turned off and opening the report shows that notice instead.

## Related resources

* [Troubleshoot installation and login](/docs/en/troubleshoot-install): install and sign-in errors
* [Error reference](/docs/en/errors): other error messages
* [GitHub issues](https://github.com/anthropics/claude-code/issues): search for or file a bug
