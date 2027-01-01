Source: https://code.claude.com/docs/en/plugins/install

# Install and manage plugins

> Install Claude Code plugins from a marketplace on any surface you use, choose an install scope, and update or remove them later.

Installing a plugin adds its skills, agents, hooks, and MCP servers to Claude Code on your machine.

This page is for anyone using plugins on their own machine or account, whether in the terminal, the desktop app, an IDE, or a cloud session: it covers installing, choosing a scope, adding marketplaces, and keeping plugins updated.

> [!NOTE]
>
> These cases are covered on other pages:
>
> * **You use claude.ai chat or Cowork, not Claude Code**: see [Plugins on claude.ai and in Cowork](https://claude.com/docs/plugins/overview)
> * **Claude Code printed an error**: find it in [Troubleshoot plugins](/docs/en/plugins/troubleshooting)

Start with Install a plugin. If someone sent you an install command whose `@` name isn't `claude-plugins-official`, add that marketplace (section: Add a marketplace) first.

## Install a plugin

As an example, this section installs [`commit-commands`](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/commit-commands) from [Anthropic's official marketplace](/docs/en/plugins/anthropic-marketplaces), which adds commands for committing, pushing, and opening pull requests.

The same steps install any other plugin: substitute its name and its marketplace's name wherever `commit-commands` and `claude-plugins-official` appear. If that plugin comes from a different marketplace, add the marketplace (section: Add a marketplace) first.

Pick the tab for where you run Claude Code.

> [tab] Terminal
>
> Start Claude Code with `claude` in your project. To install at user scope (section: Choose an install scope) without a confirmation step, type `/plugin install` with the plugin's name and marketplace, or pick the plugin from the command's suggestion list. Requires Claude Code v2.1.339 or later.
>
> ```text theme={null}
> /plugin install commit-commands@claude-plugins-official
> ```
>
> If installing the plugin runs a command, see [when the command runs without a prompt](/docs/en/plugins/host-marketplace). To review the plugin and choose a scope first, follow these steps:
>
> **1. Open the plugin's details with the install command**
>
> Run `/plugin install` with the plugin's name alone, without picking a suggestion. If several marketplaces list that name, check the **Marketplace** row in the details pane.
>
> ```text theme={null}
> /plugin install commit-commands
> ```
>
> To browse instead, run `/plugin` with no plugin name: the panel opens on the **Discover** tab, which lists the plugins from your marketplaces, and you can type to search, then press **Enter** on a plugin to open its details.
>
> **2. Review what the plugin adds**
>
> The details pane shows the plugin's description. It can also show:
>
> * **Will install**: the commands, agents, skills, hooks, and MCP and LSP servers the plugin adds.
> * **Last updated**: shown for a plugin in Anthropic's official marketplace.
> * **Context cost**: for a plugin in Anthropic's official marketplace, two token estimates. **Every turn** is what the plugin adds to each message you send, and **When invoked** is what its skills and agents add once Claude loads them. To see the estimates, open the plugin from the **Marketplaces** tab in `/plugin`.
>
> Plugins from a local or custom marketplace can show `Components will be discovered at installation` instead.
>
> A plugin can run hooks and MCP servers, so read the pane before you install. See [Plugin security and trust](/docs/en/plugins/security).
>
> **3. Choose a scope**
>
> Select one of the three install options:
>
> * **Install for you (user scope)**: you get the plugin in every project on this machine
> * **Install for all collaborators on this repository (project scope)**: it's enabled for everyone who works in this repository
> * **Install for you, in this repo only (local scope)**: you get it in this repository only
>
> Choose an install scope says which settings file each one writes to and which applies when the same plugin is set at more than one.
>
> After you select a scope, Claude Code installs the plugin, then prints an install summary.
>
> **4. Read the install summary**
>
> The end of the summary tells you whether the plugin is usable in this session yet:
>
> * **Active now**: `Plugin is now active.`
> * **Active, but a server needs setup**: `Plugin is now active.` is followed by a note that starts `Its bundled MCP server needs`. The plugin's [bundled MCP server](/docs/en/plugins/components) can't start until you set its options. Select the plugin on the **Installed** tab in `/plugin` and choose **Configure**.
> * **Reload needed**: `Run /reload-plugins to apply.` The panel closes and Claude Code runs that reload for you. If the reload would [invalidate the prompt cache](/docs/en/prompt-caching), it warns and leaves the plugin pending instead. Run `/reload-plugins --force` to activate it anyway, which costs one uncached request.
> * **Load error**: the summary includes `The plugin couldn't` or `Part of the plugin didn't load`. Open the **Errors** tab in `/plugin` for the reason, then see [After install: plugin not working](/docs/en/plugins/troubleshooting).
>
> **5. Confirm the plugin works**
>
> Type `/` and look for the plugin's skills under its name, in the form `/<plugin>:<skill>`. For `commit-commands`, `/commit-commands:commit` appears. Two other places list the plugin too:
>
> * Open the **Installed** tab in `/plugin`, which lists the plugin with its scope.
> * In your shell, run `claude plugin list`, which prints the same list with `Version`, `Scope`, and `Status` lines.
>
> If `/commit-commands:commit` doesn't appear, see [After install: plugin not working](/docs/en/plugins/troubleshooting).
>
> Installing from any other marketplace requires one extra step first: add the marketplace (section: Add a marketplace). Claude Code adds Anthropic's official marketplace for you the first time you start an interactive terminal session, which is why the example skips that step. If you found a plugin on [claude.com/marketplace](https://claude.com/marketplace), its **Claude Code** button copies the install command in its shell form (section: Install from your shell), `claude plugin install <name>@claude-plugins-official`.

> [tab] Desktop app
>
> In a local or SSH session in the desktop app's **Code** tab:
>
> **1. Open the plugin browser**
>
> Click the **+** button next to the prompt box and select **Add plugins**. If the **+** menu shows **Plugins** instead of **Add plugins**, select **Plugins**, then **Browse plugins**. If **Browse plugins** is missing, select **Manage plugins**. The plugin browser opens with the plugins from your marketplaces.
>
> **2. Select the plugin**
>
> Find `commit-commands` and select it.
>
> **3. Choose a scope**
>
> Choose a scope (section: Choose an install scope): your user account, this project, or local-only.
>
> To enable, disable, or uninstall a plugin later, see [Install plugins in the desktop app](/docs/en/desktop).

> [tab] VS Code
>
> In the Claude Code panel in VS Code:
>
> **1. Open Manage plugins**
>
> Type `/plugins` in the prompt box to open **Manage plugins**.
>
> **2. Install the plugin**
>
> On the **Plugins** tab, search for `commit-commands` and click **Install**. If the tab lists no plugins, add `anthropics/claude-plugins-official` on the **Marketplaces** tab first.
>
> **3. Choose a scope**
>
> Choose a scope (section: Choose an install scope): **Install for you**, **Install for this project**, or **Install locally**.
>
> To configure, turn off, or uninstall a plugin later, see Manage plugins in VS Code.

> [tab] Cloud session
>
> To use a plugin in a [cloud session](/docs/en/cloud-environments), add it to your claude.ai account at [claude.ai/customize/plugins](https://claude.ai/customize/plugins), then start a new session. You can [pick a listed plugin, add a marketplace, or upload a plugin](https://claude.com/docs/plugins/overview#find-and-add-a-plugin). On Team and Enterprise plans, an [Owner](/docs/en/server-managed-settings) controls which of these you can use. For a self-hosted environment, see [what differs on Amazon Bedrock or Google Cloud's Agent Platform](/docs/en/self-hosted-environments-configuration).
>
> Plugins you install on your computer at user or local scope aren't available in cloud sessions. For plugins your organization distributes through managed settings, see [Manage plugins for your organization](/docs/en/plugins/org). For the rest of your setup, see [What carries over from your setup](/docs/en/cloud-environments).

### Choose an install scope

You can enable a plugin for yourself, for everyone in a repository, or for yourself in one repository. Each scope records the plugin in its own settings file:

* **User scope**: the plugin is enabled for you in every project on this machine. The entry goes in `enabledPlugins` in `~/.claude/settings.json`.
* **Project scope**: the plugin is enabled for everyone who works in this repository. The entry goes in `.claude/settings.json`, which you commit. Committing that entry turns the plugin on for your collaborators but doesn't download it to their machines. Each collaborator also runs `claude plugin install <name>@<marketplace> --scope project` once per clone; see [Enabled in project settings but not installed](/docs/en/plugins/loading).
* **Local scope**: the plugin is enabled for you in this repository only. The entry goes in `.claude/settings.local.json`.

Some plugins are set by their author to start turned off, through the [`defaultEnabled`](/docs/en/plugins/manifest-reference) field. Such a plugin is installed but stays off until you turn it on with `claude plugin enable <name>` in your shell, or from the **Installed** tab of `/plugin` in a session.

When the same plugin is set at several scopes, the local setting overrides the project setting, and the project setting overrides the user setting. See [Find where a plugin is enabled](/docs/en/plugins/loading) for the full rule.

The terminal, the desktop app's local sessions, and the VS Code extension on one computer read the same settings files, so a plugin you install at user scope in any of them is available in the other two.

### JetBrains, non-interactive runs, and the Agent SDK

Some places you run Claude Code have no plugin browser of their own:

* **JetBrains IDEs**: the JetBrains plugin runs Claude Code in the IDE's terminal, so use the **Terminal** tab's steps there.
* **`claude -p`**: `/plugin` doesn't run, and Claude replies `/plugin isn't available in this environment.` Plugins you already installed do load. Install and manage them from your shell with `claude plugin` commands (section: Install from your shell).
* **Agent SDK**: load plugins through the SDK's plugin option. See [Load plugins in the Agent SDK](/docs/en/agent-sdk/plugins).

If Claude Code reports that a plugin enabled in the repository's `.claude/settings.json` isn't installed, see [Enabled in project settings but not installed](/docs/en/plugins/loading).

> [!TIP]
>
> If you're a plugin author testing a copy of your plugin on disk, start Claude Code from your shell with `--plugin-dir` to load it for one session instead of installing it. See [Flags that load a plugin for one session](/docs/en/plugins/cli-reference).

### Plugins from your claude.ai account

Your claude.ai account is a separate source of plugins, alongside the marketplaces you install from:

* **What arrives**: every plugin you turn on for your claude.ai account, and every plugin your organization turns on for its members. In a terminal session they sync in the background each time you start Claude Code while signed in with that account; in Cowork sessions they download when the session starts.
* **Where you see them**: in `/plugin`, and in `claude plugin list` under the ID `<name>@synced`. You can turn one off at your own scope unless your organization requires it.
* **What doesn't go the other way**: plugins you install with `/plugin` or `claude plugin install` stay on this machine and aren't added to your claude.ai account.

For sync timing, sign-in requirements, and turning sync off, see [Plugins synced from claude.ai](/docs/en/plugins/loading).

### Install from your shell

Run `claude plugin install` in your shell to install a plugin without starting a Claude Code session, for example from a setup script.

* **Scope**: user scope by default. Pass `--scope project` or `--scope local` to change it.
* **Loading the plugin**: start a new session, or run `/reload-plugins` in a session that's already open.
* **The marketplace on a new machine**: on a machine where no one has opened an interactive Claude Code session yet, the official marketplace isn't registered, so a script that installs from it runs `claude plugin marketplace add anthropics/claude-plugins-official` before the install. See Add and install from your shell.

```bash theme={null}
claude plugin install formatter@your-org --scope project
```

In a terminal, the command prints `Installed plugin: formatter@your-org (scope: project)` when it finishes.

Some plugins install by running a command that their marketplace names, called a [`command` source](/docs/en/plugins/marketplace-reference). `claude plugin install` shows you that command and asks you to accept it before it runs. A script has no one to answer that prompt, so pass `--yes` there to accept it.

For the other `claude plugin install` flags, see [plugin install](/docs/en/plugins/cli-reference).

## Add a marketplace

You only need this section when the plugin you want isn't in Anthropic's official marketplace, for example one a coworker published.

A marketplace is a catalog of plugins, and Claude Code has to know about a marketplace before you can install from it. You add a marketplace once. After that, its plugins appear on the **Discover** tab and install with `/plugin install <plugin>@<marketplace>` in a session or `claude plugin install <plugin>@<marketplace>` in your shell, where `<marketplace>` is the name the marketplace registered under. To do both in one step, see Add a marketplace and install in one command.

In a Claude Code session, run `/plugin marketplace add` followed by the marketplace's source: a GitHub repository, a git repository on any host, a local directory or file, or a hosted `marketplace.json`.

| Source | What you type | Example |
| :- | :- | :- |
| GitHub repository | `owner/repo`. Add `#ref` to pin a branch or tag. | `/plugin marketplace add anthropics/claude-plugins-official`, or `/plugin marketplace add your-org/plugins#v1.2.0` to pin the `v1.2.0` tag |
| Git repository on any host | The full clone URL. Add `#ref` to pin a branch or tag. | `/plugin marketplace add https://gitlab.example.com/your-group/your-marketplace.git#v1.0.0` |
| Local directory or file | A relative or absolute path to a directory that holds `.claude-plugin/marketplace.json`, or to the JSON file itself. Start a relative path with `./` or `../`, because Claude Code reads a bare `name/name` as a GitHub repository. | `/plugin marketplace add ./my-marketplace` |
| Hosted `marketplace.json` | Its `https://` URL | `/plugin marketplace add https://example.com/marketplace.json` |

From your shell, `claude plugin marketplace add` takes the same sources.

> [!TIP]
>
> `/plugin market` also works as a shorter form of `/plugin marketplace`.

Include the `https://` prefix on every URL, or use the `git@host:path` form for SSH. If you type a bare `gitlab.example.com/your-group/your-marketplace.git`, Claude Code reads it as GitHub `owner/repo` shorthand and rejects it.

To confirm the add worked, run `/plugin` in a Claude Code session and look for the marketplace on the **Marketplaces** tab. If the add fails, match the error message in [Troubleshoot plugins](/docs/en/plugins/troubleshooting).

### Add a marketplace and install in one command

To install a plugin from a marketplace you haven't added yet, name the marketplace source with `--marketplace` on the install command, in a session or from your shell. The source takes the same forms as `/plugin marketplace add` (section: Add a marketplace), such as GitHub `owner/repo`, a git URL, or a local path. Give the plugin name by itself, without an `@marketplace` suffix.

#### Add and install in a session

Run `/plugin install` in a Claude Code session with the plugin and the source. Requires Claude Code v2.1.275 or later. In a session, the source can't contain spaces.

```text theme={null}
/plugin install deploy-helper --marketplace your-org/plugins
```

On v2.1.339 or later, if you type the command with a git address such as `owner/repo`, the plugin installs at user scope without a confirmation step. On earlier versions, or with a local path or a hosted `marketplace.json` URL, you confirm a marketplace you haven't added yet. Then you choose an install scope (section: Choose an install scope) in the plugin's details.

#### Add and install from your shell

In your shell, without starting a session, run `claude plugin install` with the plugin and the source. Requires Claude Code v2.1.292 or later.

```bash theme={null}
claude plugin install deploy-helper --marketplace your-org/plugins
```

The shell command adds the marketplace without a confirmation step. A marketplace you've already added from that source is reused. A new one is added under the same [organization policy checks](/docs/en/plugins/org) as `claude plugin marketplace add`, and is declared in your user settings even when you pass `--scope project`.

If you haven't added that marketplace yet, your terminal shows `Added marketplace: <name> (declared in user settings)`, and the command then installs the plugin (section: Install from your shell).

### Install from a git address

To install a plugin straight from its git repository, run `/plugin install` with the repository's address in a terminal session. Use a GitHub `owner/repo`, an `https://` clone URL without a username, or a `git@` address. Claude Code installs without a confirmation step, so clone the repository and [read the plugin's source](/docs/en/plugins/security) first. Requires Claude Code v2.1.337 or later.

Type `/plugin install` yourself, then type or paste the address, as in this example:

```text theme={null}
/plugin install your-org/deploy-helper
```

When the repository holds one plugin, Claude Code installs it at user scope (section: Choose an install scope) and runs `/reload-plugins`. With several plugins, you see their names. Install one with `/plugin install <plugin>@<marketplace>`.

### Add a private marketplace

A private marketplace is one in a repository you need credentials to clone, on GitHub or any other git host. You add it with the same `/plugin marketplace add` or `claude plugin marketplace add` command as a public one. Claude Code clones it with the git credentials already on your machine and never prompts, so each way of connecting has a requirement:

* **HTTPS**: your git credential helpers apply, so access you set up with `gh auth login`, the macOS Keychain, or `git-credential-store` works. Git's prompts and askpass programs are off, including one set in `GIT_ASKPASS`, so the clone fails instead of prompting when git would have to ask for a credential.
* **SSH**: the host must already be in your `known_hosts` file and the key must work without a passphrase prompt. If your git setup names an SSH program in `GIT_SSH_COMMAND`, `GIT_SSH`, or your git config's `core.sshCommand`, Claude Code runs that program.
* **GitHub `owner/repo` shorthand**: Claude Code checks whether your SSH key authenticates to `github.com`, then clones over SSH if it does and over HTTPS if it doesn't. Set [`CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1`](/docs/en/env-vars) to skip that check and always clone over HTTPS.

The same credentials apply when you run `/plugin install`, `/plugin marketplace update`, and `claude plugin update`.

On a GitHub Enterprise Server host, see [Plugin marketplaces on GHES](/docs/en/github-enterprise-server) for the credentials each operation needs.

If your organization registers the marketplace for you through managed settings, you don't add it yourself. See [Pre-install and require plugins](/docs/en/plugins/org).

### Add a marketplace from claude.ai

In terminal sessions where [plugins sync from your claude.ai account](/docs/en/plugins/loading), claude.ai can also list plugin marketplaces for you, such as your organization's plugin library and your own claude.ai uploads. You add one of these by its name rather than by a source. Adding a marketplace from claude.ai requires Claude Code v2.1.273 or later.

Add a claude.ai marketplace from the `/plugin` panel or from your shell:

* **Inside a session**: run `/plugin` and go to the **Marketplaces** tab, which lists the marketplaces from claude.ai. Select one there to add it.
* **From your shell**: run `claude plugin marketplace list`, which prints them in a `From claude.ai:` section. Then run `claude plugin marketplace add` with the `--claudeai` flag and the name shown in the list.

For example, this command adds a marketplace named `claudeai-organization-library`:

```bash theme={null}
claude plugin marketplace add --claudeai claudeai-organization-library
```

Claude Code registers the marketplace under a local name that starts with `claudeai-`, derived from the name that claude.ai lists it under. For example, a marketplace listed as "Organization library" becomes `claudeai-organization-library`. Install its plugins by that name, for example with `claude plugin install <plugin>@claudeai-organization-library`.

If you sign out, or sign in to a different claude.ai organization, the marketplace stays configured but shows no plugins, and the plugins you already installed from it keep loading.

The `From claude.ai:` section can also list git-based marketplaces shared through claude.ai, and it prints a source for each of those. Add them by that source as in Add a marketplace, not with `--claudeai`.

## Manage installed plugins

The **Installed** tab in `/plugin` lists your plugins with actions to enable, disable, update, or uninstall each one. In a Claude Code session, run `/plugin` and press **Tab** to reach it, or run `/plugin enable`, `/plugin disable`, or `/plugin uninstall` to open the panel and make that change there.

Disabled plugins other than your favorites are grouped under a collapsed header at the bottom of the list. Use these keys on the list:

* Type to filter by name or description.
* Press **Space** to enable or disable the selected plugin, and **f** to favorite it.
* Press **Enter** to open a plugin's details.

A plugin's details menu offers **Disable plugin** or **Enable plugin**, **Update now**, and **Uninstall**. Two more items appear for plugins that take settings, and a plugin can show both:

* **Configure options**: shown when the plugin's manifest declares [`userConfig` options](/docs/en/plugins/manifest-reference) you can change. Opens the dialog for those options
* **Configure**: shown when a marketplace plugin includes a [bundled MCP server](/docs/en/plugins/components). Sets that server's own `user_config` settings

The tab can also show plugins at **Managed** scope. Your organization installed those through [managed settings](/docs/en/settings), and you can't enable, disable, or uninstall them here.

For a synced plugin that your organization requires on claude.ai, see Manage plugins synced from claude.ai.

When you close the `/plugin` panel with pending changes you made in it, Claude Code runs `/reload-plugins` for you to apply them. If the reload would [invalidate the prompt cache](/docs/en/prompt-caching), it warns and leaves the changes pending instead. Run `/reload-plugins --force` to apply them anyway.

### Manage plugins synced from claude.ai

The **Installed** tab in `/plugin` also lists the [plugins synced from your claude.ai account](/docs/en/plugins/loading). Synced plugins appear in terminal sessions on Claude Code v2.1.273 or later.

* **Enable or disable**: use the **Installed** tab, unless your organization marked the plugin as required.
* **Remove**: turn the plugin off on claude.ai.

When Claude Code syncs an added or removed plugin into an interactive session, you can see `Plugins changed. Run /reload-plugins to activate.` in that session. Run `/reload-plugins` there to load the change, or leave it for the next time you start Claude Code.

### Uninstall a plugin the project enables

When you choose **Uninstall** for a plugin that this repository's `.claude/settings.json` enables, whether from the **Installed** tab or with `/plugin uninstall`, Claude Code asks whether to disable it for you or uninstall it for everyone:

* **Disable for me**: Claude Code writes `false` for the plugin in your `.claude/settings.local.json` and leaves it installed for the project.
* **Uninstall for everyone**: Claude Code removes the plugin from the shared `.claude/settings.json`.

### See what an installed plugin adds to your sessions

In your shell, run `claude plugin details <name>` for an installed plugin. The `Always-on` line is the number of tokens the plugin adds to every session where it's enabled, and the per-component rows show which skill or agent contributes most. For the full output and what each figure means, see [Measure what a plugin costs](/docs/en/plugins/measure).

### Find plugins you no longer use

On the **Installed** tab in `/plugin`, check the [**Not used recently** header](/docs/en/plugins/measure) for unused plugins that still add startup and context cost, then disable or uninstall them.

### Plugins with dependencies

A plugin can declare other plugins that it depends on. When you install, disable, or uninstall such a plugin from a marketplace, Claude Code acts on those dependencies too:

* **Install**: Claude Code also installs and enables the plugin's declared dependencies at the same scope. The success message lists them.
* **Enable**: Claude Code also enables the plugin's dependencies that are installed but disabled. If a declared dependency isn't installed, the enable fails and the message tells you to install it first.
* **Disable**: when another enabled plugin still needs the one you named, Claude Code refuses and prints a chained command that disables both in the right order.
* **Uninstall**: auto-installed dependencies stay until you run `claude plugin prune` in your shell; see [plugin prune](/docs/en/plugins/cli-reference).

If you loaded the plugin with `--plugin-dir` instead, see [Test a plugin and its dependency locally](/docs/en/plugins/dependencies).

### Manage plugins from your shell

You can also manage plugins without starting a Claude Code session. In your shell, run `claude plugin install`, `enable`, `disable`, or `uninstall` as ordinary terminal commands; they change the same settings the `/plugin` panel does. Each takes `--scope` to target one scope, and uses a default scope when you omit it:

* `enable` and `disable` act on the most specific scope whose settings already list the plugin.
* `install` and `uninstall` act on user scope.

For example, these commands disable and re-enable a plugin, then uninstall it at project scope:

```bash theme={null}
claude plugin disable formatter@your-org
claude plugin enable formatter@your-org
claude plugin uninstall formatter@your-org --scope project
```

## Keep plugins updated

Plugins update automatically when the marketplace they came from has auto-update turned on. After a session starts, Claude Code refreshes those marketplaces and updates the on-disk copies of the plugins you installed from them.

To load the new versions in a running session, run [`/reload-plugins`](/docs/en/plugins/cli-reference). Otherwise, they load by the next time you start Claude Code.

These are the auto-update defaults for each kind of marketplace:

* **On by default**: `claude-plugins-official` and the other [official marketplace names](/docs/en/plugins/security) except `knowledge-work-plugins` and `first-party-plugins`, plus marketplaces added from claude.ai.
* **Off by default**: most other marketplaces, including the community marketplace, third-party marketplaces, and local development marketplaces.

For when auto-update runs, which plugins it skips, and the environment variables that turn it off, see [When auto-update runs](/docs/en/plugins/loading).

### Turn auto-update on or off for a marketplace

In a Claude Code session, run `/plugin` and go to the **Marketplaces** tab. Select the marketplace to open its menu, then turn auto-update on or off.

### Update plugins now

To update one plugin, open it on the **Installed** tab in `/plugin` during a session and select **Update now**, or run `claude plugin update <plugin>@<marketplace>` in your shell.

There's no command that updates every plugin at once. To update the plugins you installed from one marketplace at once, go to the **Marketplaces** tab in `/plugin`, select the marketplace, and choose **Update marketplace**. That refreshes the marketplace's listing, updates the plugins you installed from it, and reports any plugin it left for you to update yourself. A plugin with a [`command` source](/docs/en/plugins/marketplace-reference) or with a marketplace entry that sets a `headersHelper` command isn't updated this way, so you update it from its view on the **Installed** tab or with `claude plugin update <plugin>@<marketplace>`.

If you run `claude plugin marketplace update` in your shell with no name, it refreshes every marketplace's listing but leaves your installed plugins at their current versions.

### Auto-update from a private marketplace

For a private marketplace, see [What background auto-update does with credentials](/docs/en/plugins/host-marketplace) for how background auto-updates authenticate over SSH and HTTPS, and [Troubleshoot plugins](/docs/en/plugins/troubleshooting) for the messages you see when they fail.

## Manage marketplaces

The **Marketplaces** tab in `/plugin` lists every marketplace you registered, along with its source. Select one to browse its plugins, update its listing, turn auto-update on or off, or remove it.

You can also list, update, and remove marketplaces with commands, from your shell or inside a session:

| Action | In your shell | Inside a session |
| :- | :- | :- |
| List marketplaces | `claude plugin marketplace list` | `/plugin marketplace list` |
| Update a marketplace's listing | `claude plugin marketplace update <name>` | `/plugin marketplace update <name>` |
| Remove a marketplace | `claude plugin marketplace remove <name>` | `/plugin marketplace remove <name>` |

Removing a marketplace can [uninstall the plugins you installed from it](/docs/en/plugins/cli-reference). The **Remove marketplace** option in the **Marketplaces** tab lists those plugins before you confirm.

## Manage plugins in VS Code

To manage plugins in the [VS Code extension](/docs/en/vs-code), type `/plugins` in the prompt box to open the plugins dialog. Changes you make there apply to the sessions open in that VS Code window.

### Configure a plugin in VS Code

Once the install finishes, a form asks for the plugin's required [configuration options](/docs/en/plugins/components) that aren't set yet and have no default. To set or change any option, click the **Configure options** gear icon on the plugin's row. If the row has a **More actions** (three dots) button instead, select **Configure options** from its menu.

Sensitive text fields are masked, and a secret you saved earlier shows **(unchanged)**. Leave the field blank to keep the saved value. After you save changes in the form that **Configure options** opens, the open sessions reload their plugins and the plugins dialog shows **Restart Claude to apply plugin changes**.

### Turn off or uninstall a plugin in VS Code

To turn a plugin off, type `/plugins` and use the toggle on its row in the **Plugins** tab. If your project's shared `.claude/settings.json` turns the plugin on, the VS Code extension asks first. Select **Disable for me** to turn it off only for you, or **Disable for everyone** to change that file.

How you uninstall a plugin from the scope (section: Choose an install scope) shown on its row depends on the [**New Look** setting](/docs/en/vs-code-settings):

* **Setting on**: select **More actions > Uninstall** on the row
* **Setting off**: click the trash icon on the row

### Manage marketplaces in VS Code

To add, update, or remove a marketplace, type `/plugins` and open the **Marketplaces** tab:

* Enter a GitHub repository, URL, or local path to add a marketplace
* Click the refresh icon to update a marketplace's plugin list
* Click the trash icon to remove a marketplace. Before you confirm, check the installed plugins the prompt names, because removing the marketplace can uninstall them (section: Manage marketplaces)

## Next steps

* [Anthropic's marketplaces](/docs/en/plugins/anthropic-marketplaces): where to browse the official marketplace's plugins
* [Plugin loading reference](/docs/en/plugins/loading): why a plugin loaded, didn't load, or didn't change after an update
* [Plugin security and trust](/docs/en/plugins/security): what to review before you install a plugin from a marketplace you don't know
* [Troubleshoot plugins](/docs/en/plugins/troubleshooting): install and marketplace error messages with their fixes
* [Create a plugin](/docs/en/plugins/create): build your own


Source: https://code.claude.com/docs/en/plugins/anthropic-marketplaces

# Anthropic's marketplaces

> Get Anthropic's official plugin marketplace for Claude Code, browse its plugins, and move off the deprecated marketplaces.

Anthropic's official plugin marketplace for Claude Code is a catalog of plugins in the [`anthropics/claude-plugins-official`](https://github.com/anthropics/claude-plugins-official) GitHub repository. When you install a plugin from it in a Claude Code session, you type the marketplace's name after `@`, as in `/plugin install commit-commands@claude-plugins-official`.

> [!NOTE]
>
> These cases are covered on other pages:
>
> * **How to install a plugin**: see [Install plugins](/docs/en/plugins/install)
> * **A failed install**: see [Troubleshoot plugins](/docs/en/plugins/troubleshooting)

Go to the part of the page you need:

* To keep using a plugin from the community marketplace, see Deprecated `claude-community` marketplace.
* To find a plugin in the official marketplace, see Find plugins in the official marketplace.

## Anthropic's marketplaces

A marketplace is a catalog of plugins that a repository defines in its `.claude-plugin/marketplace.json` file. Besides the official `claude-plugins-official` marketplace, Anthropic publishes topic-specific marketplaces, such as `anthropics/skills` and `anthropics/knowledge-work-plugins`, which you add in a Claude Code session with `/plugin marketplace add <owner>/<repo>`.

Claude Code adds the official marketplace the first time you start an interactive terminal session, unless a [managed policy](/docs/en/plugins/org) or the `CLAUDE_CODE_DISABLE_OFFICIAL_MARKETPLACE_AUTOINSTALL` variable blocks it. If the official marketplace is missing, see [Marketplace `claude-plugins-official` not found](/docs/en/plugins/troubleshooting).

### Deprecated `claude-community` marketplace

The community marketplace, `claude-community` in [`anthropics/claude-plugins-community`](https://github.com/anthropics/claude-plugins-community), is deprecated, and plugins you installed from it may stop loading.

If you [sign in to Claude Code with a claude.ai account](/docs/en/plugins/loading), switch to the plugin's copy on claude.ai to keep using it:

1. Add the plugin to your account at [claude.ai/plugins](https://claude.ai/plugins), then start Claude Code again, which [downloads it in the background](/docs/en/plugins/loading).
2. To confirm the download, run `claude plugin list` in your shell and look for `<plugin>@synced` under `Synced from claude.ai`. It can show as not loaded until you disable the community copy.
3. In your shell, run `claude plugin disable <plugin>@claude-community` so that your next session [loads the claude.ai copy](/docs/en/plugins/loading). For a plugin installed at project scope, run it in the project with `--scope local` to disable it for you alone.

If you sign in another way, or the plugin isn't on claude.ai or doesn't sync, look for it in the official marketplace (section: Find plugins in the official marketplace) or its author's marketplace (section: Third-party marketplaces). After you install it, disable the community copy with the command in step 3.

### Deprecated `claude-code-plugins` marketplace

> [!WARNING]
>
> The `claude-code-plugins` marketplace in `anthropics/claude-code` is deprecated. To add a plugin, run `claude plugin install <plugin>@claude-plugins-official` in your shell, and skip any tutorial step that runs `/plugin marketplace add anthropics/claude-code`.

Unless you have one of the two plugins below, you can leave your `claude-code-plugins` plugins and the marketplace as they are. They update from the `claude-plugins-official` repository.

* **`ralph-wiggum`**: this plugin is now `ralph-loop`, and its commands start with `/ralph-loop:`. If those commands aren't available, run `claude plugin install ralph-loop@claude-plugins-official` in your shell.
* **`claude-opus-4-5-migration`**: this plugin is retired, so remove it by running `claude plugin uninstall claude-opus-4-5-migration@claude-code-plugins` in your shell.

If any other plugin stopped working, see [Plugin installed but not working](/docs/en/plugins/troubleshooting).

## Find plugins in the official marketplace

By default, Claude Code adds the official marketplace, `claude-plugins-official`, for you. Most of what it lists comes from partners and other authors rather than from Anthropic: tool vendors publish plugins that connect Claude Code to their services, and Anthropic maintains a smaller set of its own, such as `commit-commands`, `code-review`, `feature-dev`, and the [language server plugins](/docs/en/plugins/code-intelligence). The catalog changes often, so this page doesn't list it.

To see what's in it, use the **Discover** tab of `/plugin` in a Claude Code session, which you can search, or browse [Claude Marketplace](https://claude.com/marketplace/plugins) on the web.

## Browse and install from Anthropic's marketplaces

You can search Anthropic's marketplaces for a plugin in Claude Code, on the web, or on GitHub:

* **In Claude Code, by browsing**: run `/plugin` in an interactive session. Its **Discover** tab lists the plugins from your marketplaces.
* **In Claude Code, by name**: run `/plugin install <name>` in a session, which looks the name up in your marketplaces. If the plugin is in one of them, [its details open](/docs/en/plugins/install) in the `/plugin` panel. If it isn't, you see `Plugin "<name>" not found in any marketplace`.
* **On the web**: search the full catalog on [Claude Marketplace](https://claude.com/marketplace/plugins), which shows install counts and marks some plugins **Anthropic verified**.
* **On GitHub**: open `.claude-plugin/marketplace.json` in the marketplace's repository, such as [`anthropics/claude-plugins-official`](https://github.com/anthropics/claude-plugins-official). That file is the catalog itself.

Anthropic's directory is separate from these marketplaces. The directory is the catalog on claude.ai. A plugin you add from the directory on claude.ai reaches Claude Code through [account sync](/docs/en/plugins/loading). To list your own plugin there, see [Submit to Anthropic's directory](/docs/en/plugins/publish).

To install from the desktop app or from a script, or to see what a cloud session loads, see [Install plugins](/docs/en/plugins/install).

## Third-party marketplaces

Many popular plugins aren't in any Anthropic marketplace. They're in their authors' own marketplaces, usually a GitHub repository with a `.claude-plugin/marketplace.json` at its root.

Anthropic doesn't review third-party marketplaces, so read [Plugin security and trust](/docs/en/plugins/security) before you add one.

To use a third-party marketplace, add its repository in a Claude Code session with `/plugin marketplace add <owner>/<repo>`, then install with `/plugin install <plugin>@<marketplace-name>`. The marketplace name is the `name` field of that `marketplace.json`, and Claude Code prints it once it has added the marketplace.

For other ways to add a marketplace, see [Add a marketplace](/docs/en/plugins/install).

## Next steps

* [Install and manage plugins](/docs/en/plugins/install): install a plugin from one of these marketplaces and choose a scope
* [Plugin security and trust](/docs/en/plugins/security): what a plugin can do on your machine and how to review one before you install it
* [Code intelligence plugins](/docs/en/plugins/code-intelligence): install one of the official marketplace's language-server plugins
* [Create a marketplace](/docs/en/plugins/create-marketplace): run your own marketplace alongside Anthropic's


Source: https://code.claude.com/docs/en/plugins/code-intelligence

# Code intelligence plugins

> Install a language server plugin so Claude sees type errors after edits and navigates code by symbol, and answer the LSP plugin recommendation dialog.

A code intelligence plugin gives Claude the live diagnostics and go-to-definition that your editor has, so Claude catches type errors and missing imports that its own edits introduce before you run your build, and finds definitions and references by symbol instead of by text search.

Each plugin connects Claude Code to a language server for one language through the Language Server Protocol (LSP). You install the plugin from Anthropic's official marketplace and the language server binary on your machine.

> [!NOTE]
>
> Code intelligence plugins work in terminal sessions. In [cloud sessions](/docs/en/claude-code-on-the-web), Claude Code doesn't start plugin language servers, so Claude gets no diagnostics or code navigation there. To write your own language server plugin, or to connect a language server that has no plugin, see [LSP servers in plugin components](/docs/en/plugins/components).

To get started, find your language in the table under Install a code intelligence plugin. The plugins in that table come from Anthropic's [official plugin marketplace](/docs/en/plugins/anthropic-marketplaces).

If you already saw an **LSP plugin recommendation** dialog, see Accept or dismiss the recommendation dialog for what each choice does.

## Install a code intelligence plugin

A code intelligence plugin tells Claude Code which command starts the language server and which file extensions it handles. Install the language server binary first, then the plugin, then confirm the server starts.

**1. Install the language server binary**

Install the binary for your language. The following table lists languages with their plugin and binary. If your language isn't listed, see Add a language without an official plugin.

| Language | Plugin | Binary |
| :- | :- | :- |
| C/C++ | [`clangd-lsp`](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/clangd-lsp) | `clangd` |
| C# | [`csharp-lsp`](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/csharp-lsp) | `csharp-ls`, a .NET tool |
| Go | [`gopls-lsp`](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/gopls-lsp) | `gopls`, installed with `go install` |
| Java | [`jdtls-lsp`](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/jdtls-lsp) | `jdtls`, from Eclipse JDT.LS |
| Kotlin | [`kotlin-lsp`](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/kotlin-lsp) | `kotlin-lsp`, from JetBrains' Homebrew tap |
| Liquid | [`liquid-lsp`](https://github.com/Shopify/liquid-skills/tree/main/plugins/liquid-lsp) | `shopify`, from the Shopify CLI |
| Lua | [`lua-lsp`](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/lua-lsp) | `lua-language-server`, from Homebrew, a Linux package manager or its releases page |
| PHP | [`php-lsp`](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/php-lsp) | `intelephense`, installed with npm |
| Python | [`pyright-lsp`](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/pyright-lsp) | `pyright-langserver`, from the `pyright` package |
| Ruby | [`ruby-lsp`](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/ruby-lsp) | `ruby-lsp`, a gem |
| Rust | [`rust-analyzer-lsp`](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/rust-analyzer-lsp) | `rust-analyzer`, a rustup component |
| Swift | [`swift-lsp`](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/swift-lsp) | `sourcekit-lsp`, included with the Swift toolchain |
| TypeScript and JavaScript | [`typescript-lsp`](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/typescript-lsp) | `typescript-language-server`, installed with npm |

Anthropic maintains every plugin in the table except `liquid-lsp`, which Shopify maintains and the official marketplace lists.

To find the command that installs the binary, follow the plugin's link in the table to its README. For TypeScript, that command is `npm install -g typescript-language-server typescript`.

After you install the binary, confirm it's on the `PATH` of the shell you start `claude` from, for example with `which typescript-language-server`, or `Get-Command typescript-language-server` in PowerShell.

**2. Install the plugin**

To install the plugin in VS Code or the desktop app, follow [Install a plugin](/docs/en/plugins/install).

In a terminal, run `claude`. Paste this command at its prompt and replace `typescript-lsp` with your language's plugin:

```
/plugin install typescript-lsp@claude-plugins-official
```

In the panel that opens, select **Install for you (user scope)**. The install is done when you see `Plugin is now active.`

To fix an install error, search for its message in [Troubleshoot plugins](/docs/en/plugins/troubleshooting).

**3. Confirm the server starts**

The language server starts the first time Claude edits a file with one of the plugin's extensions. To see it work, ask Claude to introduce a type error in a file of that language and then fix it. Then check the conversation for a diagnostics line:

* **A diagnostics line appears**: `Found N new diagnostic issues in M files (ctrl+o to expand)` under the edit that introduced the error means the server started.
* **No diagnostics line appears**: run `/plugin` and open the **Errors** tab. A row reading `Executable not found in $PATH: "<binary>"` names the binary to install. If the tab has no such row, see Troubleshoot code intelligence.

After you install a missing binary, Claude Code tries again the next time Claude edits a matching file. If you installed the binary into a directory that isn't on the `PATH` of the shell you started `claude` from, start a new session from a shell where it is.

## See what Claude gains

With a language server running, Claude gains diagnostics and code navigation:

* **Diagnostics after edits**: after Claude edits or writes files the server handles, Claude receives the errors and warnings the server reports. It sees a type error, missing import, or syntax error it introduced without running a compiler.
* **Code navigation**: Claude has an `LSP` tool that looks up symbols through the server. The tool is read-only. For what Claude can look up with the tool, see [LSP tool behavior](/docs/en/tools-reference).

### Read the diagnostics yourself

After Claude edits a file the server handles, the conversation shows only the `Found N new diagnostic issues` summary. To read the issues themselves, press **Ctrl+O**.

## Accept or dismiss the recommendation dialog

If a language server binary is already on your `PATH` and the plugin that uses it isn't installed, Claude Code offers to install the plugin for you in a dialog titled **LSP plugin recommendation**.

### When the recommendation dialog appears

The **LSP plugin recommendation** dialog can appear after Claude edits a file. These conditions affect whether it appears and which plugin it offers:

* **A plugin matches the file**: one of the marketplaces you've added, or the official marketplace Claude Code registered for you, lists a code intelligence plugin for that file's extension, and the plugin's binary is installed.
* **Official first**: when more than one marketplace offers a plugin for the extension, the dialog offers the official marketplace's plugin.
* **Once per session**: the dialog appears at most once in a session, for the first matching file Claude edits.

### Respond to the recommendation dialog

The **LSP plugin recommendation** dialog names the plugin and offers these choices:

* **Yes, install**: Claude Code installs the plugin for your user account. If you see `restart to apply`, start a new session to load the language server.
* **Not now**: the dialog closes, and a later session can offer the plugin again. Pressing **Esc** does the same.
* **Never for this plugin**: the dialog stops appearing for that plugin.
* **Disable all LSP recommendations**: the dialog stops appearing for every language.

If you don't choose an option, Claude Code closes it after 30 seconds and counts that as ignored. The count is kept across sessions. After five ignored dialogs, Claude Code stops recommending plugins, the same as if you'd chosen **Disable all LSP recommendations**.

### Turn recommendations back on

The **LSP plugin recommendation** dialog stops appearing after you choose **Disable all LSP recommendations** or ignore it five times.

* **Disabled or ignored five times**: to turn it back on in either case, remove the `lspRecommendationDisabled` and `lspRecommendationIgnoredCount` keys from `~/.claude.json`, Claude Code's own configuration file.
* **Never for this plugin**: if you chose **Never for this plugin** and want that plugin offered again, remove its `name@marketplace` id from the `lspRecommendationNeverPlugins` list in the same file.

## Troubleshoot code intelligence

The plugins troubleshooting page covers the symptoms specific to code intelligence plugins under [Language server doesn't start, uses too much memory, or reports wrong diagnostics](/docs/en/plugins/troubleshooting):

* **The language server doesn't start**: you see `Executable not found in $PATH` in the **Errors** tab of `/plugin`, or Claude never reports diagnostics for the language.
* **High memory use**: memory use increases while the server indexes the project.
* **False positive diagnostics in a monorepo**: diagnostics report imports as unresolved when they aren't.

## Add a language without an official plugin

If your language isn't in the table of official plugins (section: Install a code intelligence plugin), you can still connect a language server.

1. Write a plugin with an `.lsp.json` file that names the server command and the file extensions it handles.
2. Then load the plugin with [`--plugin-dir`](/docs/en/plugins/cli-reference) or publish it to a marketplace.

For the file's fields and a worked example, see [LSP servers in plugin components](/docs/en/plugins/components).

## Next steps

* [LSP servers in plugin components](/docs/en/plugins/components): write the `.lsp.json` for a language server that has no official plugin
* [Install and manage plugins](/docs/en/plugins/install): scopes, updates, and uninstalling
* [Troubleshoot plugins](/docs/en/plugins/troubleshooting): load errors beyond the language-server ones on this page
* [Find plugins in the official marketplace](/docs/en/plugins/anthropic-marketplaces): where to browse the rest of the official marketplace


Source: https://code.claude.com/docs/en/plugins/security

# Plugin security and trust

> Decide whether to trust a plugin before you install it, from what a plugin can do on your machine to how to review one and remove it.

A Claude Code plugin you install can execute arbitrary code on your machine with your user privileges.

You install a plugin from a marketplace, which is the catalog Claude Code fetches it from. Some marketplace names are reserved for Anthropic's own marketplaces, and every other marketplace is third-party. A marketplace's name doesn't tell you what each plugin in it does, so review a plugin before you install it whichever marketplace it comes from.

Read this page if you're deciding whether to install a plugin, or if you review tools before your team can use them.

> [!NOTE]
>
> These cases are covered on other pages:
>
> * **Claude Code's own security model**: see [Security](/docs/en/security)
> * **Restricting or requiring plugins for an organization**: see [Manage plugins for your organization](/docs/en/plugins/org)
> * **The `security-guidance` or `claude-security` plugins**: this page isn't about them. See [`security-guidance`](/docs/en/security-guidance) and [`claude-security`](/docs/en/claude-security)

Start with what a plugin can do (section: Understand what a plugin can do) and which marketplaces are Anthropic's, then review the plugin before you install it (section: Review a plugin before you install).

## Understand what a plugin can do

A plugin can carry content that runs code on your machine with your user privileges and content that enters Claude's context as instructions, so review a plugin before you install it. Here's what an installed plugin can do:

* **Hooks**: a plugin's [hooks](/docs/en/hooks) run as shell commands at points in Claude Code's lifecycle, such as before or after a tool call.
* **Monitors**: a plugin's [monitors](/docs/en/plugins/components) run as background shell commands that Claude Code starts on its own when the session starts, when you reload plugins, or the first time a named skill runs.
* **Mods**: a plugin's [mod](/docs/en/plugins/mods/overview) runs JavaScript inside Claude Code with your permissions. To list what a mod does before you install it, see [Decide whether to trust a mod](/docs/en/plugins/mods/overview).
* **MCP and LSP servers**: Claude Code connects to the [MCP servers](/docs/en/mcp) an enabled plugin declares and gives Claude their tools. A stdio MCP server runs as a process that Claude Code starts on your machine. Claude Code also starts the language servers the plugin declares.
* **`bin/` directory**: Claude Code adds each enabled plugin's `bin/` directory to the `PATH` of the Bash tool's shell, so Claude's Bash commands can run any executable there. A command that Claude runs with the [PowerShell tool](/docs/en/tools-reference) gets those directories on its `PATH` when it runs outside the [sandbox](/docs/en/sandboxing), and not when it runs inside it.
* **Skills, commands, and agents**: these enter Claude's context as instructions, so they influence what Claude does with the tools it already has.
* **Updates**: when auto-update is on for the marketplace you installed a plugin from, Claude Code updates that plugin in the background, so the files you reviewed can change on disk. [When auto-update runs](/docs/en/plugins/loading) has the timing. To turn auto-update on or off per marketplace, see [Keep plugins updated](/docs/en/plugins/install).

Claude Code's [permission rules](/docs/en/permissions) and [sandbox](/docs/en/sandboxing) cover the tool calls Claude makes, not the code a plugin runs by itself:

* **Hooks, monitors, and server processes**: command hooks and monitors are shell commands that run with your full user permissions. Claude Code runs hooks, monitors, MCP servers, LSP servers, and the processes a [mod](/docs/en/plugins/mods/overview) starts outside the sandbox.
* **Claude's tool calls**: a call to one of the plugin's MCP tools, and a Bash command that runs an executable from the plugin's `bin/`, are tool calls, so your permission rules apply to them. For what a mod can do to a tool call, see [Decide whether to trust a mod](/docs/en/plugins/mods/overview).

Installing a plugin also enables it, unless its manifest or marketplace entry sets [`defaultEnabled: false`](/docs/en/plugins/install) and you haven't enabled it yourself.

To remove a plugin you no longer trust, see Remove a plugin you no longer trust.

## Identify Anthropic's marketplaces by name

A marketplace's name places it in one of three tiers: official, community, or third-party. Claude Code accepts the official and community names for marketplaces sourced from `github.com/anthropics/` repositories. A marketplace that a coworker or your organization publishes is third-party.

The table lists which names fall in each tier:

| Tier | Which marketplaces |
| :- | :- |
| Official | The official marketplace names, such as `claude-plugins-official` |
| Community | `claude-community`, `claude-plugins-community`, and `healthcare` |
| Third-party | Every other marketplace |

Where the `claude-community` catalog pins a plugin to a commit SHA, which it does for nearly every entry, Claude Code refuses to install a different commit.

### Official marketplace names

These marketplace names make up the official tier:

* `claude-plugins-official`
* `claude-code-marketplace`
* `claude-code-plugins`
* `anthropic-marketplace`
* `anthropic-plugins`
* `agent-skills`
* `anthropic-agent-skills`
* `life-sciences`
* `knowledge-work-plugins`
* `claude-for-legal`
* `claude-for-financial-services`
* `financial-services-plugins`
* `first-party-plugins`
* `claude-tag-plugins`

To browse the official marketplace or move off a deprecated one, see [Anthropic's marketplaces](/docs/en/plugins/anthropic-marketplaces).

## Review a plugin before you install

Before you install a plugin, look at what it adds and where it comes from.

**1. Check the marketplace's source**

In your shell, run `claude plugin marketplace list` to print the source each marketplace was added from, such as a GitHub repository or a directory.

**2. Read the details pane**

In a Claude Code session, run `/plugin` and select the plugin. The details pane shows a **Will install** section listing the plugin's commands, agents, skills, hooks, and MCP and LSP servers. For a plugin Anthropic has no published component data for, the section shows what the marketplace entry declares, or a note: `Components will be discovered at installation` for a plugin stored inside the marketplace, or `Component summary not available for remote plugin` for one fetched from elsewhere.

**3. Read the plugin's source**

In the details pane, select **Open homepage** or **View on GitHub** below the install options. If the pane offers neither, open the marketplace repository you found in the first step. Find the plugin's directory there. The **Will install** section shows that a hook exists but not what it runs, so read these files in the plugin's directory:

* **`hooks/hooks.json`**: the command each hook runs
* **`.mcp.json`**: each server's command or URL
* **`bin/`**: every file in the directory

**4. List what the plugin contains**

Clone the repository that holds the plugin's directory, then run `claude --plugin-dir <plugin directory> plugin details <plugin name>` in your shell to see what Claude Code finds in it. The command reads the plugin's files without starting a session and prints a `Component inventory` listing the plugin's skills and commands, agents, hooks with each hook's event, and MCP and LSP servers.

After you install a plugin, run `claude plugin details <plugin name>` in your shell to print the same `Component inventory` for the installed copy under `~/.claude/plugins/cache/<marketplace>/<plugin>/<version>/`.

### Remove a plugin you no longer trust

In your shell, run [`claude plugin uninstall <plugin>`](/docs/en/plugins/cli-reference) with the `--scope` you installed it at. Add `--prune` to also remove auto-installed [dependencies](/docs/en/plugins/dependencies) that no remaining plugin needs. Then restart any open sessions, which still run the plugin.

Check what the uninstall removed and what it left:

* **Persistent data**: by default, uninstalling the plugin's only remaining installation also deletes its persistent data directory. For `--keep-data` and the other cases where it's kept, see [plugin uninstall](/docs/en/plugins/cli-reference).
* **Cached files**: the plugin's files stay on disk under `~/.claude/plugins/cache/` for at least 14 days before a [background sweep removes them](/docs/en/plugins/loading). After you uninstall your last plugin, orphaned directories stay until you install another. To delete the files now, remove the plugin's directory under `~/.claude/plugins/cache/<marketplace>/<plugin>/` yourself.
* **MCP sign-ins**: the sign-in tokens for the plugin's MCP servers can remain on your computer, and the uninstall doesn't revoke them. If the service you signed in to lists connected apps, remove Claude Code there.
* **The marketplace**: if you don't trust the marketplace's owner either, [remove the marketplace](/docs/en/plugins/install) too.

## Recognize when Claude Code refuses or warns

The details pane you open from the **Discover** or **Marketplaces** tab in `/plugin` shows the same trust warning for each plugin. Claude Code refuses instead of warning in cases such as those under Untrusted marketplace sources and failed integrity checks.

### Trust warning before you install

The warning reads the same whatever marketplace the plugin comes from:

```text theme={null}
Plugins can run code on your computer, with access to your files and shell. Make sure you trust a plugin before installing, updating, or using it. Anthropic does not control what MCP servers, files, or other software are included in plugins and cannot verify that they will work as intended or that they won't change. See each plugin's homepage for more information.
```

If your organization sets `pluginTrustMessage` in [managed settings](/docs/en/plugins/org), Claude Code appends that text to the warning.

### Permissions warning after you install

When `claude plugin install` or `claude plugin enable` prints `Review what <plugin> can do`, read the lines under it. They list broad permissions the plugin gives itself, such as running any shell command without asking. If you don't accept them, remove the plugin (section: Remove a plugin you no longer trust). The warning needs [feature-flag fetching](/docs/en/env-vars).

The warning doesn't list everything a plugin can run, such as MCP servers, so review each plugin (section: Review a plugin before you install) before you install it.

### Untrusted marketplace sources and failed integrity checks

Claude Code refuses to load a marketplace or to install a plugin in these cases, each with its own error message:

* **Untrusted marketplace source**: when a marketplace you added uses an official or community name but its source is outside `github.com/anthropics/`, Claude Code stops loading the marketplace and the plugins you installed from it. The error is [Marketplace is registered from an untrusted source](/docs/en/errors).
* **Archive integrity**: when a marketplace entry pins an [`archive` source](/docs/en/plugins/marketplace-reference) to a `sha256` digest and the downloaded file's digest doesn't match it, Claude Code refuses the install. The error is [Plugin archive integrity check failed](/docs/en/errors).

The `sha256` pin is separate from the community catalog's commit SHA pin, which selects the git commit to check out.

## Enforce plugin controls for your organization

With [managed settings](/docs/en/plugins/org), an administrator can enforce these plugin controls:

* Allowlist or blocklist marketplace sources
* Force-enable plugins
* Turn off the `--plugin-dir` and `--plugin-url` flags and the `CLAUDE_CODE_PLUGIN_DIRS` variable
* Limit hooks to those from managed settings and force-enabled plugins
* Stop plugins from members' claude.ai accounts from loading in terminal sessions, with [`syncClaudeAiPlugins`](/docs/en/plugins/org)

The [control matrix](/docs/en/plugins/org) says what each key does and doesn't cover.

## Find plugins in telemetry

If your organization exports Claude Code's [OpenTelemetry events](/docs/en/monitoring-usage) to its own backend, the marketplace tiers decide which plugin names appear in the following records:

* **[Plugin loaded event](/docs/en/monitoring-usage)**: the event reports official-tier plugin and marketplace names as they are. For the community and third-party tiers, `plugin.name` and `marketplace.name` are the literal string `third-party` unless you set `OTEL_LOG_TOOL_DETAILS=1`.
* **Plugin scope**: the loaded event's `plugin.scope` still reports where the plugin came from, such as `org` for a plugin your managed settings enable or `user-local` for any other third-party plugin. The [plugin loaded event](/docs/en/monitoring-usage) lists every value.
* **[Plugin installed event](/docs/en/monitoring-usage)**: unless you set `OTEL_LOG_TOOL_DETAILS=1`, the event omits the name fields for non-official plugins instead of reporting `third-party`.
* **[Claude Code Analytics API](https://platform.claude.com/docs/en/api/admin/analytics/plugins/list)**: Claude Code reports plugins from the official and community tiers by name and reports every other plugin as `third-party`.

## Next steps

* [Manage plugins for your organization](/docs/en/plugins/org): restrict which marketplaces users can install from and require the ones you trust
* [Install and manage plugins](/docs/en/plugins/install): review a plugin's details pane before you choose a scope
* [Anthropic's marketplaces](/docs/en/plugins/anthropic-marketplaces): which marketplace names are Anthropic's
* [Security](/docs/en/security): Claude Code's own security model
