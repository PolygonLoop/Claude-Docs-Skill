Source: https://code.claude.com/docs/en/cloud-environments

# Configure cloud environments

> Configure cloud environments for Claude Code cloud sessions: network access levels, environment variables, setup scripts, and environment caching.

> [!NOTE]
>
> Cloud environments apply to [cloud sessions](/docs/en/claude-code-on-the-web), which are available on Pro, Max, Ultra, and Team plans, and for Enterprise users with [a seat that includes Claude Code](https://support.claude.com/en/articles/11845131-use-claude-code-with-your-team-or-enterprise-plan).

Each [cloud session](/docs/en/claude-code-on-the-web) runs in a cloud environment. You can configure an environment to allow or deny network access (section: Access levels), set environment variables for the session, store network secrets (section: Add network secrets), and run a setup script (section: Setup scripts) before Claude starts working.

The same environments apply wherever you start a cloud session:

* The [Desktop app](/docs/en/desktop)
* The [Claude mobile app](/docs/en/mobile)
* Your browser at [claude.ai/code](https://claude.ai/code)
* The terminal with [`claude --cloud`](/docs/en/claude-code-on-the-web)
* [Cloud scheduled tasks](/docs/en/routines)
* [Claude Tag](https://claude.com/docs/claude-tag/overview)

Each of these surfaces can also route to a [self-hosted environment](/docs/en/self-hosted-environments). [Availability and limitations](/docs/en/self-hosted-environments) covers what a Claude Tag session there needs before it can use [Claude Tag bundles](https://claude.com/docs/claude-tag/concepts/glossary#bundle).

> [!NOTE]
>
> [Remote Control](/docs/en/remote-control) sessions connect the web and mobile interfaces to a session on your own machine, which uses your machine's network and files, not a cloud environment. To choose the environment a Claude Tag channel uses, see Set the environment a Claude Tag channel uses.

## The Default environment

If you don't have an environment yet, onboarding sets up the **Default** environment, unless your organization has turned off personal environments (section: If your organization turned off personal environments). How depends on where you onboard:

* **CLI flows**: Claude Code tries to create **Default** for you, for example after `/web-setup` sends your token
* **Web onboarding on Pro, Max, and Ultra**: you get **Default** automatically
* **Web onboarding on Team and Enterprise**: in some organizations, claude.ai/code creates **Default** for you. If you see a **Create your first cloud environment** form instead, keep the form's defaults and click the **Create & finish** button to create the same **Default** environment

**Default** carries no configuration of its own:

* **Limited** network access (section: Access levels): sessions reach package registries and other allowlisted domains (section: Default allowed domains).
* No other configuration: **Default** defines no environment variables or setup script, so sessions start with just the pre-installed tools.

With only **Default** available, every session runs in it. When you have more than one environment, sessions choose one per surface:

* In the Desktop app, the mobile app, and at claude.ai/code, sessions you start yourself use the environment shown in the selector (section: Configure your environment). An organization default (section: Organization-shared environments) set by an Owner fills the selection when you haven't picked one. Threads in a [project](/docs/en/claude-projects) use the environment set in the project's settings instead.
* From the CLI, Claude Code uses your `/remote-env` pick (section: Select an environment from the CLI), or falls back to the Anthropic-hosted environment when your list has one, and otherwise to the first environment in your list that isn't a bridge environment, an entry [Remote Control](/docs/en/remote-control) registers to represent your own machine rather than a cloud environment. For a [self-hosted environment](/docs/en/self-hosted-environments), passing `--environment <environment-id>` with its `ccpool_` ID [when you dispatch a session](/docs/en/self-hosted-environments-testing) overrides the `/remote-env` pick and the fallback for that invocation. Claude Code rejects Anthropic-hosted `env_` IDs passed to the flag, so use `/remote-env` to target those. The flag requires Claude Code v2.1.224 or later.

Configure an environment when the default isn't enough: when Claude needs to reach domains outside the default allowlist (section: Default allowed domains), needs environment variables set for its sessions, or needs dependencies installed before it starts working.

## Configure your environment

Add, edit, and archive environments from the environment selector under the message box on the screen where you start a new session at [claude.ai/code](https://claude.ai/code). To reach that screen, complete [web onboarding](/docs/en/web-quickstart). For the Desktop app, see [Cloud sessions](/docs/en/desktop). Environments you create are personal to your account; shared environments (section: Organization-shared environments) created by an Owner appear in the selector alongside them. See Installed tools for what's available without any configuration.

The selector appears only until you send a new session's first message. To edit the environment of a running cloud session of your own, open the **⋯** menu after the session title at the top, then select **Edit environment**.

**1. Open the environment selector**

On the new-session screen, select the first control in the row under the message box.

**2. Add or edit an environment**

Where the menu lists your environments depends on where the message box is on your screen:

* **In the middle of the window**: open the **Environments** submenu. To find the **Default** environment, type its name in the search field at the top of the first menu
* **Anywhere else**: look under the **Cloud** heading. To see the rest of a long list, select the **More** row

Then add or edit an environment:

* **Add an environment**: select **New environment** to open the **New environment** dialog. Fill in the form and select **Add environment**. Your new session then uses the environment you added.
* **Edit an environment**: hover over the environment's row and select the settings icon that appears on its right to open its dialog.

When you add an environment or edit one of your own, select the dialog's **Network access**, **Setup script** (section: Add a setup script), or **Environment variables** (section: Set environment variables) row to open that setting. After your last change, save with **Add environment** for a new environment or **Save changes** for an existing one. To store an API key outside the session, see Add network secrets.

### Set up an environment with Claude

To have Claude propose an environment's settings, select the **Set up with Claude** button in the **New environment** dialog and send the prefilled message. To change a personal environment, ask Claude in a cloud session that uses the environment.

For example, this prompt asks for access to a package registry:

```text theme={null}
The build can't reach our package registry. Update this environment so it can.
```

Claude shows its proposal on a card. When you accept the card, you save its settings to the environment. Check them first, including any setup script (section: Setup scripts), which runs as root. Decline the card if it contains a key, token, or password you don't want Claude's commands to read (section: Set environment variables).

If Claude asks for a key, enter it at claude.ai/code in the form Claude shows, which saves it as a network secret (section: Add network secrets). Don't paste it into a message.

### Set environment variables

Environment variables use `.env` format, one `KEY=value` pair per line. Plain values don't need quotes, and if you quote a value with a matching pair, the quotes don't become part of the value. Quote a value that spans multiple lines or contains a `#`: in an unquoted value, `#` starts a comment and the rest of the line is dropped.

The following example defines three variables.

```text theme={null}
NODE_ENV=development
LOG_LEVEL=debug
DATABASE_URL=postgres://localhost:5432/myapp
```

A session reads the environment's values into ordinary environment variables that commands Claude runs can read, with exceptions such as these:

* **`OTEL_*` variables**: Claude Code keeps these for its own [telemetry export](/docs/en/monitoring-usage)
* **Model provider credentials**: an Anthropic-hosted environment keeps variables such as `ANTHROPIC_API_KEY` from commands

After you edit, add, or remove a variable, an existing session in an Anthropic-hosted environment keeps the values it last read until its VM is restored or rebuilt:

* **Restored**: you send a message after the VM paused while idle (section: Time limits)
* **Rebuilt**: you reopen the session after the paused VM was [reclaimed](/docs/en/claude-code-on-the-web)

To use a new value right away, start a new session or ask Claude to set it on the command it runs, such as `LOG_LEVEL=trace npm test`.

A cloud session also sets some variables itself when it starts. For [`CLAUDE_AUTOCOMPACT_PCT_OVERRIDE`](/docs/en/env-vars), the value the session sets overrides one you add here, so adding that key here has no effect.

Anyone who uses the environment can read the values. In an Anthropic-hosted environment, use a network secret (section: Add network secrets) instead for a key the agent proxy can attach to a request. The requests that never get a secret are listed there.

### Add network secrets

A network secret is an API key or token you store on a cloud environment so Claude can call that API. The key is stored outside the session's VM, and Anthropic's agent proxy adds it to requests for the hosts you list, after each request leaves the VM. Sessions can use the key, and read it if the API repeats it in a response, so save a narrowly scoped key.

Network secrets are available on Pro, Max, Ultra, Team, and Enterprise plans.

#### Requirements

These requirements decide whether you can add a secret and whether the agent proxy can use it once added:

* **Role**: on Team and Enterprise plans, these limits apply if you have the Admin or User role in your claude.ai organization:
  * **Your own environment**: the **Add secret** button opens a shorter form
  * **A shared environment**: ask an Owner to add the secret. Owners add and delete its secrets from admin settings
* **Environment type**: an Anthropic-hosted cloud environment. A [self-hosted environment](/docs/en/self-hosted-environments) doesn't have network secrets
* **API reachability**: the API accepts connections from the internet, because requests leave from Anthropic's network
* **Encryption keys**: if your organization uses customer-managed encryption keys, you can't save network secrets

#### Add a secret

You add secrets one at a time. To change a secret's hosts, delete it and add it again.

To add a secret to a shared environment (section: Organization-shared environments), open it for editing from the **Cloud environments** page in [admin settings](https://claude.ai/admin-settings), select its **Network secrets** row, then continue from step 2. If you have the Admin or User role (section: Requirements) on a Team or Enterprise plan, follow step 1 on your own environment, then fill in the shorter form.

**1. Open the environment's network secrets**

Open the environment for editing (section: Configure your environment) at [claude.ai/code](https://claude.ai/code). In the **Edit cloud environment** dialog, select the **Network secrets** row. You see the secrets already on the environment, each with the hosts it applies to.

**2. Add the secret**

Select **Add secret** and fill in the form. Keep the default **Secret type**, **Bearer**, for an API key that travels in a request header, and fill in these fields:

* **Allowed websites**: the API's hosts, such as `api.example.com`. A leading `*.` matches every subdomain
* **Custom headers**: one row for the header that carries the key. The row already has `Authorization` as the **Header name** and `Bearer` as the **Prefix**; paste the key itself as the **Value**. For a header like `X-Api-Key` that takes the bare value, change the name and clear the prefix

For an API that authenticates another way, pick a different **Secret type**. The list is the same one [Claude Tag](https://claude.com/docs/claude-tag/overview), the Slack integration for Team and Enterprise plans, offers for [connections](https://claude.com/docs/claude-tag/admins/add-connections).

**3. Save the secret**

Select **Add**. The secret appears in the list with its hosts, saved without the dialog's **Save changes** button. You can't view the value again after saving.

To confirm the secret works, start a session in the environment and ask Claude to call the API, for example with `curl`. The API answers as if the key were in the request, and the key doesn't appear in the session's environment variables.

If the secrets list marks a secret **Not sent**, the note under it says why and what to do. For a host two secrets share, the agent proxy sends only one of them.

#### Add a secret with the Admin or User role

If you have the Admin or User role (section: Requirements) on a Team or Enterprise plan, the **Add secret** form takes one secret for one host.

To add a secret, follow these steps:

1. Select your environment's **Network secrets** row
2. Select the **Add secret** button
3. Fill in these fields:
   * **Host**: the one host that gets the secret, such as `api.example.com`. The form doesn't accept a `*.` wildcard
   * **Secret type**: **Token** for a key that travels in a request header, or **Username and password**. For a token, paste the key in the **Token** field. For a header other than `Authorization`, such as `X-Api-Key`, change **Header** to its name
4. Select the form's **Add secret** button to save

#### Which requests get the secret

The agent proxy attaches a secret to a request when the request's host matches one you listed on that secret. Sessions can reach those hosts even when the environment's network access level (section: Access levels) wouldn't otherwise allow them, except the hosts that don't get the secret. The secret applies to the environment's sessions, whoever started them.

With the unified HIPAA configuration (section: Network access with the unified HIPAA configuration) applied, an Owner has to allow the host first.

> [!NOTE]
>
> To send a secret with a setup script's request, put `with-network-secrets` before the command (section: Use an API key in a setup script).

#### Requests that never get the secret

The agent proxy never attaches a secret you add to these requests:

* **GitHub**: the GitHub proxy authenticates requests to GitHub instead, so you don't need a network secret for it
* **The Anthropic API and public package registries**: `api.anthropic.com`, `registry.npmjs.org`, `jsr.io`, `npm.jsr.io`, `pypi.org`, `files.pythonhosted.org`, `index.crates.io`, and `proxy.golang.org`. If your program calls the Claude API with a Console API key, see Fix blocked Claude API calls
* **Claude Code's telemetry export**: if your OpenTelemetry collector requires a credential, see [Telemetry from cloud sessions and Claude Tag](/docs/en/monitoring-usage)

### Select an environment from the CLI

Run `/remote-env` in your terminal to choose the default environment for cloud sessions you create from the CLI, such as [`claude --cloud`](/docs/en/claude-code-on-the-web). The command opens a picker of your existing environments and saves your choice to the `remote.defaultEnvironmentId` key in your [user settings](/docs/en/settings), so it applies in every project on your machine until you change it, unless the same key is set at a higher-precedence [settings layer](/docs/en/settings), such as a repo's project settings.

A [self-hosted environment](/docs/en/self-hosted-environments) ID, which has the form `ccpool_...`, follows a stricter source rule. See [`remote.defaultEnvironmentId`](/docs/en/settings-reference) for the settings layers Claude Code honors it from.

`/remote-env` only sets the default: it doesn't start a session, and it can't add or edit environments. Manage them from the environment selector (section: Configure your environment).

### Archive an environment

Before you archive an environment, update what uses it, including:

* **Scheduled tasks**: point [cloud scheduled tasks](/docs/en/routines) that use the environment at another one, because archiving turns them off.
* **Network secrets**: let running sessions that use the environment's secrets finish, because archiving can end their access. Delete secrets you no longer want, because they can stay stored afterward.
* **CLI default**: if you saved the environment with `/remote-env`, run that command again to pick another one. After you archive it, CLI cloud sessions start in the fallback environment (section: The Default environment) until you do.

To archive an environment you created, open it for editing, then select **Archive environment** and confirm. An Owner archives a shared environment (section: Organization-shared environments) from the **Cloud environments** page in [admin settings](https://claude.ai/admin-settings). Sessions already running in the environment continue after you archive it.

The environment dialog and the **Cloud environments** page have no option to delete an Anthropic-hosted environment. An Owner can delete a [self-hosted environment](/docs/en/self-hosted-environments) from that page.

### Organization-shared environments

On Team and Enterprise plans, an Owner can create cloud environments that are shared with every member of the organization. The same role manages everything else on the **Cloud environments** admin page, including [self-hosted environments](/docs/en/self-hosted-environments); the Admin role can't open the page. The full list of roles that can open it is the one for [managing server-managed settings](/docs/en/server-managed-settings).

Shared environments can appear in each member's environment selector (section: Configure your environment), so a team can standardize on one configuration. Select a shared environment's settings icon there to see a summary of its configuration. The summary is read-only for every member, Owners included.

An Owner makes an environment available to the organization in one of two ways:

* **Create a shared environment**: use the **Cloud environments** page in [admin settings](https://claude.ai/admin-settings), which is also where Owners edit and archive shared environments. Each one has a name, a network access level (section: Access levels), environment variables (section: Set environment variables) in `.env` format, and a setup script (section: Setup scripts).
* **Share a personal environment**: in the environment selector, open one of your own environments other than **Default** for editing, then share it from the **Who can use it** row. The environment keeps its ID, so sessions and scheduled tasks that already use it aren't affected, and every member can then see it and start sessions in it.

Owners choose the organization's default environment (section: The Default environment) separately, at [claude.ai/admin-settings/claude-code](https://claude.ai/admin-settings/claude-code).

To let a shared environment's sessions use an API key, add a network secret (section: Add network secrets) when you edit the environment on the **Cloud environments** page. Don't include secrets in its variables, because members' sessions read them.

### Turn off personal environments

To limit what members can do in cloud sessions, such as which domains their sessions can reach, set those limits on your shared environments (section: Organization-shared environments), then turn off personal environments. A personal environment is an Anthropic-hosted environment that belongs to one person, such as their **Default** environment (section: The Default environment). Turning them off requires a Team or Enterprise plan and an [Owner role](/docs/en/server-managed-settings).

While they're off, new sessions, runs of [cloud scheduled tasks](/docs/en/routines), and [project](/docs/en/claude-projects) threads can't start in a personal environment, including an Owner's. A session already running in one can keep going until it's idle (section: Time limits), then can't run commands or reach its files, so ask everyone to push their work first.

**1. Set up an environment for members**

At [**Organization settings > Cloud environments**](https://claude.ai/admin-settings/cloud-environments), add or edit a shared environment. To limit its domains, select **Limited** and list the domains you allow (section: Allow specific domains). If [self-hosted environments](/docs/en/self-hosted-environments) are available to your organization, you can use one instead.

With the unified HIPAA configuration applied, follow Allow a domain in a shared environment, because shared environments don't get the domains you allowed under **Allow network egress**.

**2. Make it your organization's default**

At [**Organization settings > Claude Code**](https://claude.ai/admin-settings/claude-code), select it in the **Default environment** list. You can't turn off personal environments without a default.

**3. Turn off personal environments**

At [**Organization settings > Cloud environments**](https://claude.ai/admin-settings/cloud-environments), turn off the **Allow members to create personal environments** toggle. It can take a few minutes to apply.

[Code Review](/docs/en/code-review), [Cowork](https://claude.com/docs/cowork/overview), and projects with no environment selected can still run in built-in environments that Anthropic manages, instead of your shared ones.

#### If your organization turned off personal environments

If you see "Environments are managed by your organization" or "Your organization doesn't allow sessions in this environment", an Owner may have turned off personal environments. Select a shared (section: Organization-shared environments) or [self-hosted](/docs/en/self-hosted-environments) environment for your new sessions, [scheduled tasks](/docs/en/routines), and [projects](/docs/en/claude-projects). In the CLI, use `/remote-env` (section: Select an environment from the CLI). Your personal environments are still saved in [**Settings > Code**](https://claude.ai/settings/claude-code#cloud-environments).

### Set the environment a Claude Tag channel uses

To give a [Claude Tag](https://claude.com/docs/claude-tag/overview) channel a toolchain that isn't pre-installed (section: Installed tools), an Owner can create a shared environment (section: Organization-shared environments) whose setup script (section: Setup scripts) installs it.

Point the channel at an environment in one of two ways:

* Set a shared or self-hosted environment as the organization's default environment (section: The Default environment) at [claude.ai/admin-settings/claude-code](https://claude.ai/admin-settings/claude-code).
* [Pin one to a channel](https://claude.com/docs/claude-tag/admins/troubleshooting#channel-sessions-use-the-wrong-environment-or-can%E2%80%99t-find-one) in the Claude Tag admin settings.

## Network access

Each environment sets one network access level, which controls the outbound connections its sessions can make. A new environment starts at **Limited** with **Allow package managers** checked, so its sessions reach package registries and other allowlisted domains (section: Default allowed domains). If your organization has the unified HIPAA configuration applied, read Network access with the unified HIPAA configuration first.

To change an environment's network access, open it for editing (section: Configure your environment) and use the **Network access** selector in the dialog. A shared environment (section: Organization-shared environments) opens read-only there, so an Owner changes its network access from the **Cloud environments** page in [admin settings](https://claude.ai/admin-settings) instead. The control that opens the selector appears on the app surfaces listed under The Default environment and in the [cloud scheduled task editor](/docs/en/routines).

> [!NOTE]
>
> In your own environments, the MCP connectors you enable work without adding their hosts to the **Allowed domains** field, because connector traffic travels through Anthropic's servers. Turn off any connector you don't need to limit which tools Claude can reach.
>
> In a shared environment (section: Organization-shared environments) set to **None**, or ever saved at **Limited** with the **Allow package managers** checkbox cleared, sessions can start without the connectors whose hosts aren't listed. To keep a connector that a member enables on a session or scheduled task, an Owner selects **Limited** and adds its server URL's host to the **Allowed domains** field. Sessions that start afterward get the connector.

When you change an Anthropic-hosted environment's network access, existing sessions follow the new setting within about a minute for requests that commands such as `curl` send through the agent proxy (section: Add network secrets). If a request is still blocked after that, start a new session.

### Access levels

The **Network access** field in the environment dialog (section: Configure your environment) takes one of three levels:

| Level | Outbound connections |
| :- | :- |
| **None** | No outbound network access through the session's network |
| **Limited** | The default allowlist (section: Default allowed domains) of package registries, GitHub, and cloud SDKs while **Allow package managers** is checked, plus any domains you list (section: Allow specific domains). See [what a blocked request looks like](/docs/en/errors). |
| **Full** | Any domain |

Whichever level you pick, sessions can still reach these, because each one takes a path that doesn't go through the session's network allowlist:

* GitHub, through its separate proxy (section: GitHub proxy)
* MCP connectors (section: Network access) you enable in your own environments, through Anthropic's servers
* The hosts you listed on the environment's network secrets (section: Add network secrets), except the hosts that never get the secret
  * With the unified HIPAA configuration (section: Network access with the unified HIPAA configuration) applied, an Owner has to allow the host first
* Outside the unified HIPAA configuration, domains that your organization allows in the **Everywhere** settings at [**Organization settings > Claude Tag**](https://claude.ai/admin-settings/claude-tag), through the agent proxy (section: Add network secrets)
* The Anthropic API, for Claude Code's own requests, even at **None**, as noted under [Security and isolation](/docs/en/claude-code-on-the-web)
* The Anthropic API, for calls your code makes, except the blocked calls

An environment saved as **Trusted** or **Custom** keeps reaching the same hosts and opens this way:

* **Saved as Trusted**: opens as **Limited** with **Allow package managers** checked
* **Saved as Custom**: opens as **Limited** with its **Allowed domains** list and **Allow package managers** as you set them, or as **Full** if the list contained a bare `*`

### Allow specific domains

With the unified HIPAA configuration applied, follow Network access with the unified HIPAA configuration instead.

To allow domains that aren't in the default allowlist (section: Default allowed domains), select **Limited** in the environment's **Network access** selector, then list one domain per line in the **Allowed domains** field. A leading `*.` matches every subdomain. This example allows three hosts an internal project might need.

```text theme={null}
api.example.com
*.internal.example.com
registry.example.com
```

While the **Allow package managers** checkbox is checked, sessions in this environment reach the default allowlist (section: Default allowed domains) as well as the domains you list. Clear the checkbox to exclude the default allowlist. In a shared environment, clearing it can also drop connectors (section: Network access). Checking it again may not bring them back. See Access levels for the traffic that doesn't go through this allowlist.

If your organization uses [artifacts](/docs/en/artifacts), you don't need `*.frame.claudeusercontent.com` in the list for sessions to read them. When the list leaves that host out, Claude Code reads artifact content through the session's connection to Anthropic instead. Keep the host in an allowlist in two situations:

* **Sessions in this environment open another organization's public artifacts**: Claude Code fetches those from the host directly, so add it to this list.
* **You're configuring the local CLI or a self-hosted runner**: keep the host in that allowlist. See [network access requirements](/docs/en/network-config) and the self-hosted [network requirements](/docs/en/self-hosted-environments-deploy).

Outside the unified HIPAA configuration (section: Network access with the unified HIPAA configuration), each environment has its own allowed-domains list. No [server-managed setting](/docs/en/server-managed-settings) adds domains to that list. To give a team one standard list, an Owner can create an organization-shared environment (section: Organization-shared environments) with **Limited** network access and that list.

To stop members from using their own lists, an Owner can turn off personal environments.

### Network access with the unified HIPAA configuration

If your organization has the [unified HIPAA configuration](/docs/en/hipaa-setup) applied and a cloud session [can't reach a domain](/docs/en/errors), such as a package registry, ask an Owner to allow it. Send the Owner the domain, the environment your sessions run in, and the procedure below that matches it.

To check whether the configuration is applied, open the environment dialog (section: Configure your environment) for **Default** or another personal environment and select **Network access**. It's applied if the dialog shows "Your organization's policy sets which domains cloud sessions can reach."

#### Allow a domain for personal environments

With the unified HIPAA configuration applied, an Owner does the first two steps and the developer does the third, for sessions in **Default** and in members' other personal environments:

**1. Turn on network egress**

Go to [**Organization settings > Capabilities**](https://claude.ai/admin-settings/capabilities), turn on the **Allow network egress** toggle, and accept the notice if one appears. Code execution in chat and Cowork can also reach the domains you allow under it.

Values saved earlier apply again as soon as the toggle is on, so check the rows in the next step right away, and change any values you no longer want.

**2. Allow the domains**

Set the rows that appear under the **Allow network egress** toggle:

* **Domain allowlist**: select **Package managers only** to allow the npm, Yarn, PyPI, and crates.io registries and a few other hosts, such as Ubuntu's package archives and `raw.githubusercontent.com`. Sessions don't get the whole default allowlist (section: Default allowed domains). Select **None** to allow only the hosts listed under **Additional allowed domains**.
* **Additional allowed domains**: add each other host by its exact name, such as `registry.example.com`. Cloud sessions skip wildcard entries such as `*.example.com` and internal names such as those that end in `.internal` or `.local`.

While **Domain allowlist** is set to **All domains**, cloud sessions can't reach any domain you allow here, so select **Package managers only** or **None**. Accept the notice if one appears after a change.

**3. Select Limited and start a new session**

In your environment's dialog, select **Limited** in the **Network access** selector, which stays active. Then save and start a new session. **Full** can't be saved, and an Owner still has to allow the host of a network secret (section: Add network secrets) before sessions can reach it.

#### Allow a domain in a shared environment

Sessions in a shared environment (section: Organization-shared environments) don't get the domains allowed for personal environments. To allow a domain for sessions in one shared environment with the unified HIPAA configuration applied, an Owner follows these steps:

**1. Select Limited in the shared environment**

Go to the **Cloud environments** page in [admin settings](https://claude.ai/admin-settings) and open the environment for editing. Select **Limited** under **Network access**. Leave **Allow network egress** at **Organization settings > Capabilities** as it is.

**2. Allow the domains**

Use either or both of the fields that appear under **Limited**:

* **Allow package managers**: check it to allow the npm, Yarn, PyPI, and crates.io registries and a few other hosts, such as Ubuntu's package archives and `raw.githubusercontent.com`. Sessions don't get the whole default allowlist (section: Default allowed domains).
* **Allowed domains**: add each other host by its exact name.

**3. Save the environment**

Save the environment and accept the notice if one appears. If everything was already set, save anyway, because sessions get none of its domains until an Owner saves it with the unified HIPAA configuration applied.

After the Owner saves, the developer starts a new session in the shared environment.

### Fix blocked Claude API calls

Starting the week of December 14, 2026, some Claude API calls your code makes with another organization's credential fail in Anthropic-hosted sessions with **None** or **Limited** network access (section: Access levels). Your Claude Console API keys count as another organization's, because sessions run in your claude.ai organization.

Blocked calls include Messages, Files, and [Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview) requests, and [scheduled task triggers](/docs/en/routines).

With an API key, most blocked calls return HTTP 403 with this message:

```text theme={null}
Access restricted by network policy. Contact IT Administrator.
```

File uploads and downloads return HTTP 404. Some Managed Agents errors start with `Requests sent from a sandbox with restricted network access` or `The organization that sent this request is not allowed from this sandbox`.

To keep using a Console API key, run your program on your machine, in CI, or on your servers. If it has to run in the session, see Allow API keys from other organizations instead.

After you move the program, remove the key from these places so sessions stop using it:

* The environment's variables (section: Set environment variables) and setup script (section: Setup scripts). For a shared environment (section: Organization-shared environments), ask an Owner.
* The prompts of your [cloud scheduled tasks](/docs/en/routines)
* The `.env` files and repositories that sessions use

#### Allow API keys from other organizations

If your program must run in cloud sessions, you can turn on the **Allow API keys and sign-ins from any organization** setting for the claude.ai organization that runs your sessions. The setting isn't available to every organization or product.

If your program creates or changes Managed Agents resources, skip this setting and run the program outside the session. Many of those requests fail even with the setting on, such as requests that send session events or run a deployment.

> [!WARNING]
>
> Turning on this setting isn't recommended, because everyone in the organization loses the security protection that blocks other organizations' credentials. Affected products include:
>
> * Claude Code cloud sessions and cloud scheduled tasks
> * [Cowork](https://claude.com/docs/cowork/overview) cloud sessions that a person, a schedule, or a trigger starts
> * [Claude Tag](https://claude.com/docs/claude-tag/overview) in Slack
> * Code execution in Claude chats

Turn on the setting from your plan's **Capabilities** page:

* **Free, Pro, Max, and Ultra**: go to [**Settings > Capabilities**](https://claude.ai/settings/capabilities)
* **Team and Enterprise**: ask an Owner to turn it on at [**Organization settings > Capabilities**](https://claude.ai/admin-settings/capabilities)

Wait about 15 minutes for the setting to take effect, then start a new session. If you can't turn on the setting, or the calls still fail, run the program outside the session.

Turning the setting off also takes about 15 minutes. Sessions that start or resume before then can keep using other organizations' keys until they [stop](/docs/en/claude-code-on-the-web).

### Fix a Go module that fails to download

If your Anthropic-hosted environment has **Limited** network access, `go get` can fail for a module on a less common host, such as `go.example.com/mylib`. You might see errors such as:

* `unrecognized import path`
* `The egress proxy does not look this Go module up`

To fix these errors, add the module's host to the **Allowed domains** field (section: Allow specific domains) and to Go's `GOPRIVATE` variable. Go skips `sum.golang.org` verification for hosts in `GOPRIVATE`, so add only hosts you trust.

To set `GOPRIVATE`, add this line with the module's host to the setup script (section: Setup scripts), above any line that downloads modules:

```bash theme={null}
go env -w GOPRIVATE=go.example.com
```

Separate multiple hosts with commas. If you set `GOPRIVATE` in your environment variables (section: Set environment variables), add the hosts there too.

Start a new session to run the updated script, then retry the download.

### GitHub proxy

In Anthropic-hosted environments, all GitHub operations go through a dedicated proxy that keeps your real GitHub credentials outside the session's VM, independent of the environment's access level (section: Access levels). Sessions in a self-hosted environment authenticate git operations with credentials your deployment provides; [Configure git](/docs/en/self-hosted-environments-deploy) covers the options, including per-session minted credentials and an opt-in to this same proxy. The proxy provides:

* **Git credentials**: the git client inside the VM uses a scoped credential, which the proxy verifies and swaps for your actual GitHub token.
* **API requests**: requests from the built-in GitHub tools, and from `gh` under the `proxy-injected` placeholder (section: Work with GitHub issues and pull requests), go out with your real credentials substituted.
* **Push restrictions**: the proxy rejects branch deletions and pushes of anything other than a branch, such as a tag. It doesn't limit which branches a push can update. To do that, use branch protection rules or rulesets on GitHub.
* **Repository scope**: the proxy serves GitHub API requests for the repositories attached to the session. An API request for another repository gets a 403 whose message starts with `GitHub access to` and contains `is not enabled for this session`. A source archive you fetch over a `github.com/{owner}/{repo}/archive/` or `codeload.github.com` URL gets that same 403 when the repository isn't attached, even a public one.
* **GraphQL restrictions**: the proxy rejects requests to GitHub's GraphQL endpoint with a 403 whose message starts with `GitHub GraphQL is not available from Claude Code sessions` and names the REST fallback, `gh api repos/{owner}/{repo}/...`. `gh` subcommands that use GraphQL, such as `gh pr` and `gh issue`, get the same 403. The restriction applies to every request through the proxy regardless of the credentials you supply, so a `GH_TOKEN` you set gets the same 403. Claude can't reach GitHub APIs that exist only in GraphQL, such as Projects v2, through the proxy.

Committed files from public repositories arrive through `raw.githubusercontent.com`, which the security proxy handles instead. That domain is on the default allowlist (section: Default allowed domains), so those files stay reachable as long as the environment's network access (section: Access levels) allows that list.

### Security proxy

Cloud sessions in Anthropic-hosted environments run behind an HTTP/HTTPS network proxy for security and abuse prevention purposes. In a [self-hosted environment](/docs/en/self-hosted-environments-deploy), outbound traffic leaves through your own network boundary instead. Outbound internet traffic from an Anthropic-hosted session's VM passes through this proxy, which provides:

* Protection against malicious requests
* Rate limiting and abuse prevention

In an Anthropic-hosted session, if `curl` reports `CONNECT tunnel failed, response 403` or Chrome reports `net::ERR_TUNNEL_CONNECTION_FAILED`, check that network access allows the host.

## What's available in cloud sessions

In Anthropic-hosted environments, each session gets a fresh virtual machine (VM) running Ubuntu 24.04 on x86\_64, regardless of your own operating system and CPU architecture, with your repository cloned and common toolchains pre-installed. When a dependency provides precompiled binaries, such as Ruby gems with native extensions or prebuilt Python wheels, use its x86\_64 Linux build to match the VM. This section covers the Anthropic-hosted defaults, the built-in GitHub tools, how to run tests and services (section: Run tests, start services, and add packages), the resource limits each VM gets, and the time limits on long-running work.

> [!NOTE]
>
> Sessions your organization routes to a [self-hosted environment](/docs/en/self-hosted-environments) run on your own runners instead, with the tools your runner image provides.

### What carries over from your setup

> [!NOTE]
>
> A cloud thread in a [project](/docs/en/claude-projects) loads less of the repository configuration in this table. It starts without `.mcp.json` servers or `.claude/settings.json` hooks and permission rules, and it can skip skills, agents, and commands. See [What threads pick up from your repositories](/docs/en/claude-projects).
>
> [PR Steward](/docs/en/pr-steward-pull-requests) sessions and [Approvals classifier runs](/docs/en/approvals-classifiers) load less of it too.

Cloud sessions start from a fresh clone of your repository.

This table shows which parts of your setup are available in a cloud session:

| | Available in cloud sessions | Why |
| :- | :- | :- |
| Your repo's `CLAUDE.md` | Yes | Part of the clone |
| Your repo's `.claude/settings.json` hooks, plus `deny` and `ask` permission rules | Yes, if the session started with one repository and none was added since, except in [Claude Tag](https://claude.com/docs/claude-tag/overview) sessions and the sessions that load less (section: What carries over from your setup) | Part of the clone. For a session with several repositories, see [which settings it reads](/docs/en/settings) |
| Your repo's `.claude/settings.json` `allow` rules and [`additionalDirectories`](/docs/en/settings-reference) | No, in an Anthropic-hosted environment | These need [workspace trust](/docs/en/permissions), which the session starts without |
| Your repo's `.mcp.json` MCP servers | Yes, if the session started with one repository and none was added since, except in Claude Tag sessions and the sessions that load less (section: What carries over from your setup) | Part of the clone, found from the session's working directory. For a self-hosted environment, see [which repository's settings apply](/docs/en/self-hosted-environments-configuration) |
| Your repo's `.claude/rules/` | Yes | Part of the clone |
| Your repo's `.claude/skills/`, `.claude/agents/`, `.claude/commands/` | Yes | Part of the clone |
| Marketplaces declared in your repo's `.claude/settings.json` | No, in an Anthropic-hosted environment | The session doesn't add the marketplaces a repository lists under [`extraKnownMarketplaces`](/docs/en/settings-reference). For a self-hosted environment, see [which repository's settings apply](/docs/en/self-hosted-environments-configuration) |
| Your organization's [server-managed settings](/docs/en/server-managed-settings) | Yes, except in [Claude Tag](https://claude.com/docs/claude-tag/overview) sessions and on a self-hosted runner that [uses Amazon Bedrock or Google Cloud's Agent Platform](/docs/en/self-hosted-environments-configuration) | Fetched from Anthropic's servers when the session starts. See [Surface coverage](/docs/en/model-config) for how `availableModels` is enforced in cloud sessions. Settings deployed to your device through MDM or managed settings files don't reach the cloud environment. In a [self-hosted environment](/docs/en/self-hosted-environments), sessions also read the managed settings file in the runner image, per [how Claude Code combines managed sources](/docs/en/managed-settings) |
| Your user `~/.claude/CLAUDE.md` | No | Lives on your machine, not in the repo. See Add personal preferences without committing to the repo |
| Your user `~/.claude/skills/`, `~/.claude/agents/`, `~/.claude/commands/` | No | Live on your machine, not in the repo. Commit them to the repo's `.claude/` directory instead. Cloud sessions automatically load [skills you enable on claude.ai](/docs/en/skills) |
| Plugins enabled only in your user settings | No | User-scoped `enabledPlugins` lives in `~/.claude/settings.json` on your machine. To use one, see the **Cloud session** tab under [Install a plugin](/docs/en/plugins/install) |
| MCP servers you added with `claude mcp add` at the default local scope or the user scope | No | At those scopes, the command writes to `~/.claude.json` on your machine. Run `claude mcp add --scope project` from the repository root to write the repo's [`.mcp.json`](/docs/en/mcp), and commit that file |
| Proxy and TLS variables in your repo's `.claude/settings.json` `env` block, such as `NODE_EXTRA_CA_CERTS` and the [mTLS client certificate variables](/docs/en/network-config) | No, in an Anthropic-hosted environment | The hosting environment manages the session's API connection, so Claude Code ignores these keys |
| API keys and tokens for services Claude calls | In an Anthropic-hosted environment, as network secrets (section: Add network secrets) | You add the key once on the environment and the agent proxy attaches it to requests for the hosts you list. A key the agent proxy can't attach stays in an environment variable |
| Interactive auth like AWS SSO | No | Not supported. SSO requires browser-based login that can't run in a cloud session |

To make your own configuration available in cloud sessions, commit it to the repo.

Anyone who uses the environment can read its environment variables and setup script. The dialog's note under **Environment variables** says so and warns against putting secrets there. In an Anthropic-hosted environment, store a key the agent proxy can attach as a network secret (section: Add network secrets) instead.

#### Add personal preferences without committing to the repo

In an Anthropic-hosted environment, add a setup script (section: Setup scripts) that writes `~/.claude/CLAUDE.md` for preferences you'd rather not put in a shared repository. Claude Code loads that file as [user instructions](/docs/en/memory) in the session. This example sets a commit-message preference:

```bash theme={null}
#!/bin/bash
mkdir -p ~/.claude
cat > ~/.claude/CLAUDE.md <<'EOF'
Use conventional commit messages.
EOF
```

Put the script on one of your own environments rather than a shared one (section: Organization-shared environments).

Run `/context` in your next cloud session and confirm `/root/.claude/CLAUDE.md` appears under **Memory files**.

### Installed tools

Cloud sessions come with common language runtimes, build tools, and databases pre-installed. The table below summarizes what's included by category.

| Category | Included |
| :- | :- |
| **Python** | Python 3.x with pip, poetry, uv, black, mypy, pytest, ruff |
| **Node.js** | 22 (default) and 24, with npm, yarn, pnpm, bun¹, eslint, prettier, chromedriver. To use 24, put `/opt/node24/bin` first on `PATH` in the same command as `node` |
| **Ruby** | 3.1, 3.2, 3.3 with gem, bundler, rbenv |
| **PHP** | 8.3 with Composer |
| **Java** | OpenJDK 21 with Maven and Gradle |
| **Go** | Go with module support |
| **Rust** | rustc and cargo |
| **C/C++** | GCC, Clang, cmake, ninja, conan |
| **Docker** | docker, dockerd, docker compose |
| **Databases** | PostgreSQL 16, Redis 7.0 |
| **Browser** | Chrome for Testing at `/usr/bin/google-chrome`, with the `CHROME_PATH` environment variable set to that path |
| **Utilities** | git, gh, jq, yq, ripgrep, tmux, vim, nano |

¹ Bun is installed but has known proxy compatibility issues (section: Install dependencies with a SessionStart hook) for package fetching.

To get the versions of most of the tools in this table, ask Claude to run `check-tools` in a cloud session. It's a shell command installed on the session VM, not a command you type with `/`; you ask Claude because Claude runs all VM commands for you (section: Run tests, start services, and add packages). For a tool it doesn't report, such as Ruby, PHP, bun, PostgreSQL, or Redis, ask Claude to run the tool's own version command, for example `psql --version`.

Toolchains outside this list, such as the .NET SDK, aren't pre-installed even when their package registries are on the default allowlist (section: Default allowed domains). Install them with a setup script (section: Setup scripts).

### Work with GitHub issues and pull requests

Cloud sessions include built-in GitHub tools that let Claude read issues, list pull requests, fetch diffs, and post comments without any setup. These tools authenticate through the GitHub proxy using whichever method you configured under [GitHub authentication options](/docs/en/claude-code-on-the-web), so your token never enters the container.

You can set `GH_TOKEN` or `GITHUB_TOKEN` yourself in environment settings (section: Set environment variables), or leave both unset and let the GitHub proxy authenticate for you:

* If you set a token, it passes through to the container unchanged, so your scripts and GitHub's [`gh` CLI](https://cli.github.com) use it directly.
* If you set neither and the GitHub proxy is handling authentication for your session, both variables read as the placeholder string `proxy-injected` in the commands Claude runs, and the proxy substitutes your real credentials on outbound GitHub requests. `gh api` calls for attached repositories work without a token of your own, but a script that reads `GITHUB_TOKEN` directly gets the placeholder, not a usable token.

A token you set is an ordinary environment variable, so anyone who uses the environment can read it; the proxy path keeps the credential out of the environment configuration and the session VM.

To check which case applies to your session, ask Claude to run `echo $GH_TOKEN`.

GitHub's [`gh` CLI](https://cli.github.com) is pre-installed. If you need a GitHub operation the built-in tools don't cover, ask Claude to call the REST API with `gh api`. `gh` subcommands that use the REST API, such as `gh workflow list`, work too. The proxy rejects subcommands that use GraphQL (section: GitHub proxy), such as `gh pr` and `gh issue`. `gh` reads `GH_TOKEN` automatically, so you don't need to run `gh auth login`.

### Link output back to the session

Each cloud session has a transcript URL on claude.ai, and the session can read its own ID from the `CLAUDE_CODE_REMOTE_SESSION_ID` environment variable. Use this to put a traceable link in PR bodies, commit messages, Slack posts, or generated reports so a reviewer can open the run that produced them.

Claude Code instructs Claude to add a `Claude-Session: <url>` git trailer to commits in a cloud session. To turn off that trailer instruction, set [`attribution.sessionUrl`](/docs/en/settings-reference) to `false` in a [settings file the session reads](/docs/en/settings).

To include the session link in something other than a commit or PR, such as a Slack message Claude posts or a report file it writes, have Claude run the following command and use its output. The command converts the `cse_` prefix in the environment variable's value to the `session_` prefix that the transcript URL expects:

```bash theme={null}
echo "https://claude.ai/code/${CLAUDE_CODE_REMOTE_SESSION_ID/#cse_/session_}"
```

### Run tests, start services, and add packages

Ask Claude to run tests or start services in the session's VM.

#### Run tests

To run tests, ask Claude in your prompt, like "fix the failing tests in `tests/`" or "run pytest after each change." Test runners that come with the pre-installed toolchains (section: Installed tools), like pytest and cargo test, work without additional setup.

#### Start services

PostgreSQL and Redis are pre-installed but not running by default. Ask Claude to start whichever you need; the commands it runs are:

```bash theme={null}
service postgresql start
```

```bash theme={null}
service redis-server start
```

Docker is available for running containerized services. Ask Claude to run `docker compose up` to start your project's services. Network access to pull images follows your environment's access level (section: Access levels), and the default allowlist (section: Default allowed domains) includes Docker Hub and other common registries.

If your images are large or slow to pull, add `docker compose pull` or `docker compose build` to your setup script (section: Setup scripts). The environment cache (section: Environment caching) keeps the pulled images, so each new session has them on disk. The cache stores files only, not running processes, so Claude still starts the containers each session.

#### Add packages

To add packages that aren't pre-installed, use a setup script (section: Setup scripts). You can also ask Claude to install packages mid-session, but those installs don't carry over to other sessions.

### Resource limits

Cloud sessions in Anthropic-hosted environments run with approximate resource ceilings that may change over time:

* 4 vCPUs
* 16 GB of RAM
* 30 GB of disk

The VM may stop tasks that need significantly more memory, such as large build jobs or memory-intensive tests. For workloads beyond these limits, use [Remote Control](/docs/en/remote-control) to run Claude Code on your own hardware, or run cloud sessions in a [self-hosted environment](/docs/en/self-hosted-environments) on compute your organization operates.

### Time limits

In Anthropic-hosted environments, these time limits apply to long-running work in a cloud session, such as a build, an install, or a test run. Each entry links to the section that defines the limit.

* **Commands Claude runs**: a cloud environment doesn't set its own command timeout, so the Bash tool's defaults apply. Claude waits 2 minutes for a foreground command by default and can ask for up to 10 minutes.

  When a command reaches its [timeout](/docs/en/tools-reference), Claude Code can [move it to the background](/docs/en/tools-reference). A command moved this way can keep running until Claude Code stops it at its [background time limit](/docs/en/tools-reference). Setting `BASH_DEFAULT_TIMEOUT_MS` above `1800000` milliseconds lengthens that limit as well as the foreground default.
* **SessionStart hooks**: Claude Code cancels a `command` hook after 600 seconds unless you set [`timeout`](/docs/en/hooks), in seconds, on the hook entry. Claude Code doesn't enforce the timeout on a hook you run with [`async: true`](/docs/en/hooks).
* **Setup script**: a script that takes longer than roughly five minutes isn't cached. Script requirements covers how to stay under that.
* **Idle sessions**: after a few minutes without activity, a session's VM pauses with its files saved, and a paused VM can later be reclaimed. Set environment variables describes what a session picks up in each case, and [Environment expired](/docs/en/claude-code-on-the-web) covers how to reopen a session whose VM was reclaimed. A paused VM in a personal environment can't restart if your organization turned off personal environments (section: Turn off personal environments).

To raise the command timeouts for an environment's sessions, add [`BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS`](/docs/en/env-vars) to its environment variables (section: Set environment variables). Both take milliseconds. For example, `BASH_DEFAULT_TIMEOUT_MS=600000` makes 10 minutes the default.

## Setup scripts

A setup script is a Bash script that runs when a new cloud session starts, before Claude Code launches. Use setup scripts to install dependencies, configure tools, or fetch anything the session needs that isn't pre-installed.

Scripts run as root on Ubuntu 24.04, so `apt install` and most language package managers work.

### Add a setup script

To add a setup script to your own environment, you can type or paste it, or load a text file such as `setup.sh`. Add or edit the environment (section: Configure your environment) and select the **Setup script** row. Enter the script in the box that opens, or select **Choose file** to replace the box's contents with the text of a file up to 64 KB. Then select **Add environment** or **Save changes**.

This example installs [ShellCheck](https://www.shellcheck.net/), which isn't pre-installed.

```bash theme={null}
#!/bin/bash
apt update && apt install -y shellcheck
```

### Script requirements

A setup script has four constraints to write around:

* **Exit zero**: if the script exits non-zero, the session [fails to start](/docs/en/web-quickstart) or starts without whatever the script failed to install. Append `|| true` to non-critical commands so an intermittent install failure doesn't fail the script.
* **Finish within five minutes**: keep the script's total runtime under roughly five minutes so the environment cache (section: Environment caching) can build. When setup takes longer than that, the environment isn't cached. Run independent installs in parallel with `&` and `wait`, and move any single download that won't fit into a SessionStart hook (section: Setup scripts vs. SessionStart hooks) that launches it in the background. If new sessions stall or fail during setup, see [New sessions hang or time out during setup](/docs/en/web-quickstart).
* **Network access for installs**: package installs need to reach registries. The default **Limited** level with **Allow package managers** checked covers common package registries (section: Default allowed domains) including npm, PyPI, RubyGems, and crates.io. With **None** network access, registry installs that don't use a network secret (section: Use an API key in a setup script) fail.
* **The environment's variables aren't set yet**: the script runs before the session sets the environment's environment variables (section: Set environment variables). Set any value the script needs in the script itself. For an API key or token, first check whether you can use a network secret (section: Use an API key in a setup script).

### Use an API key in a setup script

If a setup script command needs an API key or token, add a network secret (section: Add network secrets) for the host it calls and put `with-network-secrets` before the command. If the command honors `HTTPS_PROXY`, as `npm` and `curl` do, its HTTPS requests to that host get the secret. Some hosts, such as `registry.npmjs.org`, don't get a secret.

> [!WARNING]
>
> The command and the programs it starts, such as a package's install scripts, can make requests with any of the environment's network secrets and with the session's GitHub access (section: GitHub proxy).

This script installs a tool from a company's own registry, using the secret saved for `npm.example.com`. Some sessions start without `with-network-secrets`, so the script checks for it first:

```bash theme={null}
#!/bin/bash
if command -v with-network-secrets; then
  with-network-secrets npm install -g @example/cli --registry https://npm.example.com
fi
```

If the script skipped the install, ask Claude to try the install command in the session, without `with-network-secrets`.

When your script contains `with-network-secrets`, new sessions can start more slowly, because they can run the script again (section: Environment caching).

### Environment caching

The setup script runs the first time you start a session in an environment. When setup completes within roughly five minutes (section: Script requirements), Anthropic snapshots the filesystem and reuses that snapshot as the starting point for later sessions. New sessions start with your dependencies, tools, and Docker images already on disk, and skip the setup script step. This keeps startup fast even when the script installs large toolchains or pulls container images. If setup takes longer than roughly five minutes, the environment isn't cached.

> [!NOTE]
>
> If your script contains `with-network-secrets` (section: Use an API key in a setup script), the script can run again in each new session.

The cache is a filesystem snapshot, so it keeps what the setup script writes to disk and loses anything that was only running. Packages you install, Docker images you pull, and files you write all carry over. A database the script started, a `docker compose up` stack, or any other background process doesn't; start those per session by asking Claude or with a SessionStart hook (section: Setup scripts vs. SessionStart hooks).

The setup script runs again to rebuild the cache, for example when:

* You change the environment's setup script or allowed network hosts
* The cache expires, after roughly two days

In an Anthropic-hosted environment, the setup script doesn't run when a session's VM is restored after being idle (section: Set environment variables). A change to the script reaches an existing hosted session only when its VM was [reclaimed](/docs/en/claude-code-on-the-web) and is rebuilt. To apply a change right away, run the commands in the session or start a new session.

You don't need to enable caching or manage snapshots yourself.

### Setup scripts vs. SessionStart hooks

Use a setup script to provision the VM itself: toolchains and CLI tools that aren't pre-installed (section: Installed tools). Use a [SessionStart hook](/docs/en/hooks) for project setup that should run everywhere, cloud and local, like `npm install`.

Setup scripts and SessionStart hooks run in a fixed order when a cloud session starts. The table compares where you configure them, when they run, and where they run.

| | Setup scripts | SessionStart hooks |
| - | - | - |
| **Where you configure them** | The environment dialog at [claude.ai/code](https://claude.ai/code), plus the **Cloud environments** admin page for shared environments (section: Organization-shared environments) | A [settings file](/docs/en/settings) such as your repo's `.claude/settings.json`; see What carries over from your setup for which files reach a cloud session |
| **When they run** | Before Claude Code launches, skipped when a cached environment (section: Environment caching) exists | After Claude Code launches, on every session including resumed |
| **Where they run** | Cloud sessions only | Local and cloud sessions |

SessionStart hooks in your user-level `~/.claude/settings.json` stay on your machine. These hooks run in each environment:

* **Anthropic-hosted environment**: Claude Code runs hooks from your organization's [server-managed settings](/docs/en/server-managed-settings). Some sessions don't receive those settings, such as [Claude Tag](https://claude.com/docs/claude-tag/overview) sessions. For the repository's hooks, see What carries over from your setup.
* **[Self-hosted environment](/docs/en/self-hosted-environments-configuration)**: Claude Code also runs the hooks the operator seeded from the runner host's `~/.claude/`, and the hooks in the runner image's managed settings file when that file is one of the [managed sources Claude Code applies](/docs/en/managed-settings).

### Install dependencies with a SessionStart hook

To install dependencies only in cloud sessions outside a [project](/docs/en/claude-projects)'s threads, pair a SessionStart hook with a script that checks where it's running.

First, add a SessionStart hook to your repo's `.claude/settings.json`. This configuration tells Claude Code to run `scripts/install_pkgs.sh` from your repository whenever a session starts or resumes:

```json theme={null}
{
  "hooks": {
    "SessionStart": [
      {
        "matcher": "startup|resume",
        "hooks": [
          {
            "type": "command",
            "command": "bash \"$CLAUDE_PROJECT_DIR\"/scripts/install_pkgs.sh"
          }
        ]
      }
    ]
  }
}
```

The `matcher` limits the hook to the `startup` and `resume` events, and `$CLAUDE_PROJECT_DIR` resolves to the repository root, so the hook finds the script regardless of the session's working directory.

Next, create the script at `scripts/install_pkgs.sh`. It exits immediately outside the cloud, then installs your dependencies. It skips `npm install` while `package.json`, `package-lock.json`, and the script itself are unchanged since the last successful install:

```bash theme={null}
#!/bin/bash

if [ "$CLAUDE_CODE_REMOTE" != "true" ]; then
  exit 0
fi

cd "$CLAUDE_PROJECT_DIR" || exit 1
hashes=node_modules/.install_pkgs.sha256

if ! sha256sum --check --status "$hashes" 2>/dev/null; then
  # Delete the old hashes first, so a failed install runs again next time
  rm -f "$hashes"
  if npm install; then
    sha256sum scripts/install_pkgs.sh package.json package-lock.json > "$hashes" || rm -f "$hashes"
  fi
fi

# pip skips requirements that are already satisfied
pip install -r requirements.txt
exit 0
```

The `CLAUDE_CODE_REMOTE` check is what scopes the install to cloud sessions: the session VM's environment carries that variable as `true`, it's never `true` locally, so on your laptop the script exits before installing anything.

To confirm `npm install` succeeded, start a cloud session and ask Claude to show `node_modules/.install_pkgs.sha256`. The file lists a hash for each of the three files. If the file is missing, ask Claude to run `npm install` and report the error.

> [!NOTE]
>
> If `npm install` reads other files, such as a workspace's `package.json`, an `.npmrc`, or your `postinstall` script's inputs, add them to the `sha256sum` command that saves the hashes. Otherwise, you keep the old packages after one of those files changes.

#### Limitations in cloud sessions

SessionStart hooks behave the same in the cloud as locally, with these caveats:

* **One repository per session**: in an Anthropic-hosted environment, a session with several repositories doesn't load hooks from any repository's `.claude/settings.json`, so a SessionStart hook you define there doesn't run. Install dependencies for those sessions with a setup script (section: Setup scripts) instead. For a self-hosted environment, see [which repository's settings apply](/docs/en/self-hosted-environments-configuration).
* **Not in a project's cloud threads**: a cloud thread in a [project](/docs/en/claude-projects) doesn't run hooks from a repository's `.claude/settings.json`, whatever the number of repositories. In an Anthropic-hosted environment, install dependencies for threads with a setup script (section: Setup scripts). In a self-hosted environment, use a hook in the [runner host's settings](/docs/en/self-hosted-environments-configuration) instead.
* **No cloud-only scoping**: hooks run in both local and cloud sessions. To skip local execution, exit early unless the `CLAUDE_CODE_REMOTE` environment variable is `true`, the way the dependency install script (section: Install dependencies with a SessionStart hook) does.
* **Requires network access**: install commands need to reach package registries. If your environment uses **None** network access, these hooks fail. Under the default **Limited** level with **Allow package managers** checked, the default allowlist (section: Default allowed domains) covers npm, PyPI, RubyGems, and crates.io.
* **Proxy compatibility**: in Anthropic-hosted environments, outbound traffic from the session's VM passes through a security proxy, and some package managers don't work correctly with it; Bun is a known example. In a [self-hosted environment](/docs/en/self-hosted-environments-deploy), outbound traffic goes through your own network boundary instead.
* **Adds startup latency**: hooks run each time a session starts or resumes, unlike setup scripts which benefit from environment caching. Keep install scripts fast by skipping work that's already done, the way the dependency install script (section: Install dependencies with a SessionStart hook) does.

To customize the base image, use a setup script to install what you need on top of the provided image (section: Installed tools), or run your own image as a container alongside Claude with `docker compose`. Replacing the base image entirely isn't supported yet.

## Default allowed domains

If your organization has the unified HIPAA configuration applied, see Network access with the unified HIPAA configuration for the domains that sessions can reach.

When the **Allow package managers** checkbox is checked under **Limited** network access, as it is in a new environment, sessions can reach the following domains.

> [accordion] Anthropic services
>
> * api.anthropic.com
> * docs.claude.com
> * platform.claude.com
> * code.claude.com
> * claude.ai
> * claude.com
> * support.claude.com
> * anthropic.com
> * [www.anthropic.com](http://www.anthropic.com)

> [accordion] Version control
>
> * github.com
> * [www.github.com](http://www.github.com)
> * api.github.com
> * npm.pkg.github.com
> * raw\.githubusercontent.com
> * pkg-npm.githubusercontent.com
> * objects.githubusercontent.com
> * release-assets.githubusercontent.com
> * codeload.github.com
> * avatars.githubusercontent.com
> * camo.githubusercontent.com
> * gist.github.com
> * gitlab.com
> * [www.gitlab.com](http://www.gitlab.com)
> * registry.gitlab.com
> * bitbucket.org
> * [www.bitbucket.org](http://www.bitbucket.org)
> * api.bitbucket.org

> [accordion] Container registries
>
> * registry-1.docker.io
> * auth.docker.io
> * index.docker.io
> * hub.docker.com
> * [www.docker.com](http://www.docker.com)
> * production.cloudflare.docker.com
> * production.cloudfront.docker.com
> * download.docker.com
> * gcr.io
> * \*.gcr.io
> * ghcr.io
> * mcr.microsoft.com
> * \*.data.mcr.microsoft.com
> * public.ecr.aws

> [accordion] Cloud platforms
>
> * cloud.google.com
> * accounts.google.com
> * gcloud.google.com
> * \*.googleapis.com
> * storage.googleapis.com
> * compute.googleapis.com
> * container.googleapis.com
> * azure.com
> * portal.azure.com
> * microsoft.com
> * [www.microsoft.com](http://www.microsoft.com)
> * \*.microsoftonline.com
> * packages.microsoft.com
> * dotnet.microsoft.com
> * dot.net
> * visualstudio.com
> * dev.azure.com
> * \*.amazonaws.com
> * \*.api.aws
> * oracle.com
> * [www.oracle.com](http://www.oracle.com)
> * java.com
> * [www.java.com](http://www.java.com)
> * java.net
> * [www.java.net](http://www.java.net)
> * download.oracle.com
> * yum.oracle.com
> * \*.r2.cloudflarestorage.com

> [accordion] JavaScript and Node package managers
>
> * registry.npmjs.org
> * [www.npmjs.com](http://www.npmjs.com)
> * [www.npmjs.org](http://www.npmjs.org)
> * npmjs.com
> * npmjs.org
> * yarnpkg.com
> * registry.yarnpkg.com
> * jsr.io
> * npm.jsr.io

> [accordion] Python package managers
>
> * pypi.org
> * [www.pypi.org](http://www.pypi.org)
> * files.pythonhosted.org
> * pythonhosted.org
> * test.pypi.org
> * pypi.python.org
> * pypa.io
> * [www.pypa.io](http://www.pypa.io)

> [accordion] Ruby package managers
>
> * rubygems.org
> * [www.rubygems.org](http://www.rubygems.org)
> * api.rubygems.org
> * index.rubygems.org
> * ruby-lang.org
> * [www.ruby-lang.org](http://www.ruby-lang.org)
> * rubyforge.org
> * [www.rubyforge.org](http://www.rubyforge.org)
> * rubyonrails.org
> * [www.rubyonrails.org](http://www.rubyonrails.org)
> * rvm.io
> * get.rvm.io

> [accordion] Rust package managers
>
> * crates.io
> * [www.crates.io](http://www.crates.io)
> * index.crates.io
> * static.crates.io
> * rustup.rs
> * static.rust-lang.org
> * [www.rust-lang.org](http://www.rust-lang.org)

> [accordion] Go package managers
>
> * proxy.golang.org
> * sum.golang.org
> * index.golang.org
> * golang.org
> * [www.golang.org](http://www.golang.org)
> * goproxy.io
> * pkg.go.dev
>
> If `go get` fails for a module even though these hosts are allowed, see Fix a Go module that fails to download.

> [accordion] JVM package managers
>
> * maven.org
> * repo.maven.org
> * central.maven.org
> * repo1.maven.org
> * repo.maven.apache.org
> * maven.google.com
> * jcenter.bintray.com
> * gradle.org
> * [www.gradle.org](http://www.gradle.org)
> * services.gradle.org
> * plugins.gradle.org
> * plugins-artifacts.gradle.org
> * kotlinlang.org
> * [www.kotlinlang.org](http://www.kotlinlang.org)
> * spring.io
> * repo.spring.io

> [accordion] Other package managers
>
> * packagist.org (PHP Composer)
> * [www.packagist.org](http://www.packagist.org)
> * repo.packagist.org
> * nuget.org (.NET NuGet)
> * [www.nuget.org](http://www.nuget.org)
> * api.nuget.org
> * pub.dev (Dart/Flutter)
> * api.pub.dev
> * hex.pm (Elixir/Erlang)
> * [www.hex.pm](http://www.hex.pm)
> * cpan.org (Perl CPAN)
> * [www.cpan.org](http://www.cpan.org)
> * metacpan.org
> * [www.metacpan.org](http://www.metacpan.org)
> * api.metacpan.org
> * cocoapods.org (iOS/macOS)
> * [www.cocoapods.org](http://www.cocoapods.org)
> * cdn.cocoapods.org
> * haskell.org
> * [www.haskell.org](http://www.haskell.org)
> * hackage.haskell.org
> * swift.org
> * [www.swift.org](http://www.swift.org)

> [accordion] Linux distributions
>
> * archive.ubuntu.com
> * security.ubuntu.com
> * ubuntu.com
> * [www.ubuntu.com](http://www.ubuntu.com)
> * \*.ubuntu.com
> * ppa.launchpad.net
> * launchpad.net
> * [www.launchpad.net](http://www.launchpad.net)
> * \*.nixos.org

> [accordion] Development tools and platforms
>
> * dl.k8s.io (Kubernetes)
> * pkgs.k8s.io
> * k8s.io
> * [www.k8s.io](http://www.k8s.io)
> * releases.hashicorp.com (HashiCorp)
> * apt.releases.hashicorp.com
> * rpm.releases.hashicorp.com
> * archive.releases.hashicorp.com
> * hashicorp.com
> * [www.hashicorp.com](http://www.hashicorp.com)
> * repo.anaconda.com (Anaconda/Conda)
> * conda.anaconda.org
> * anaconda.org
> * [www.anaconda.com](http://www.anaconda.com)
> * anaconda.com
> * continuum.io
> * apache.org (Apache)
> * [www.apache.org](http://www.apache.org)
> * archive.apache.org
> * downloads.apache.org
> * eclipse.org (Eclipse)
> * [www.eclipse.org](http://www.eclipse.org)
> * download.eclipse.org
> * nodejs.org (Node.js)
> * [www.nodejs.org](http://www.nodejs.org)
> * developer.apple.com
> * developer.android.com
> * pkg.stainless.com
> * binaries.prisma.sh

> [accordion] Cloud services and monitoring
>
> * http-intake.logs.datadoghq.com
> * \*.datadoghq.com
> * \*.datadoghq.eu
> * api.honeycomb.io

> [accordion] Content delivery and mirrors
>
> * sourceforge.net
> * \*.sourceforge.net
> * packagecloud.io
> * \*.packagecloud.io
> * fonts.googleapis.com
> * fonts.gstatic.com

> [accordion] Schema and configuration
>
> * json-schema.org
> * [www.json-schema.org](http://www.json-schema.org)
> * json.schemastore.org
> * [www.schemastore.org](http://www.schemastore.org)

> [accordion] Model Context Protocol
>
> * \*.modelcontextprotocol.io

## Related resources

* [Cloud sessions reference](/docs/en/claude-code-on-the-web): start, manage, and share cloud sessions
* [Cloud sessions quickstart](/docs/en/web-quickstart): connect GitHub and start your first cloud session
* [Claude Tag](https://claude.com/docs/claude-tag/overview): sessions Claude starts from Slack run in the same environments
* [Cloud scheduled tasks](/docs/en/routines): scheduled runs use the same environments and network access levels
* [Remote Control](/docs/en/remote-control): run sessions on your own machine's network and files instead
* [Self-hosted environments](/docs/en/self-hosted-environments): run cloud sessions on your organization's own infrastructure
* [SessionStart hooks](/docs/en/hooks): repo-committed setup that runs in local and cloud sessions
* [Server-managed settings](/docs/en/server-managed-settings): organization policy delivered from the admin console


Source: https://code.claude.com/docs/en/self-hosted-environments

# Self-hosted environments

> Run Claude Code cloud sessions on infrastructure you control: set up a self-hosted environment, deploy runners, and route sessions to your own compute.

> [!NOTE]
>
> Self-hosted environments are in public beta on Team and Enterprise plans and are off by default. See Availability and limitations for the enablement path and what's excluded.

A self-hosted environment executes Claude Code cloud sessions on infrastructure your organization operates. A [cloud session](/docs/en/claude-code-on-the-web) is any session that runs somewhere other than the developer's machine. Developers start them from claude.ai, the mobile and desktop apps, the terminal with [`claude --cloud`](/docs/en/claude-code-on-the-web), and [cloud scheduled tasks](/docs/en/routines). By default, cloud sessions execute on Anthropic's infrastructure.

In a self-hosted environment, those same sessions execute inside your network. The developer experience is otherwise the same apart from the differences in Availability and limitations and the deploy page's [known issues](/docs/en/self-hosted-environments-deploy).

* If your team runs Claude Code only on developers' own machines, there's nothing here to configure
* To run Claude Code on your own always-on machine and drive it from other devices, use [Remote Control](/docs/en/remote-control), which is also available on Pro, Max, and Ultra plans
* When you're ready to set up, go straight to the [quickstart](/docs/en/self-hosted-environments-quickstart); to review the security posture first, start with [Deploy to production](/docs/en/self-hosted-environments-deploy)

To learn how self-hosting works and when to choose it, read How self-hosted environments work and Why self-host.

## How self-hosted environments work

Self-hosting has three required parts and a recommended [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy):

* **Environment**: a named destination that cloud sessions can be sent to. Your organization creates environments in claude.ai admin settings, and each one groups a set of runners.
* **Runner**: a program running on hosts inside your network. Runners execute the sessions; the idea is the same as a self-hosted CI runner.
* **Session**: one Claude Code task a developer started.
* **Self-hosted Agent Proxy**: a proxy you run in your network that adds saved credentials to sessions' requests. Use one by default, unless [its limits](/docs/en/self-hosted-agent-proxy) rule it out. It's in public beta, needs [Claude Tag](/docs/en/self-hosted-agent-proxy-setup), and [sends request details to Anthropic](/docs/en/self-hosted-agent-proxy-data).

When a developer starts a cloud session, the session-start UI shows an environment picker listing Anthropic-hosted environments alongside any your organization has created. If they choose yours, Anthropic's control plane places the session on your environment's queue, where a runner claims it, clones the repository the developer chose, and starts a Claude Code process on your host to run it. The runner authenticates to your git host with credentials you configure; [Configure git](/docs/en/self-hosted-environments-deploy) covers the options. Sessions reach your internal services from inside your network, and your git host the same way when it's internal; the traffic to Anthropic, queue polling, the session's event stream, and by default model inference, is outbound HTTPS to `api.anthropic.com`, with the short list of further hosts sessions can reach in [Network requirements](/docs/en/self-hosted-environments-deploy). Anthropic never connects into your network.

This diagram shows network paths without a self-hosted Agent Proxy:

The two Claude Code boxes in the diagram are session processes: one runner executing two sessions at once, up to its configured capacity. A runner serves one owner (section: Key concepts) at a time and locks to that owner when it claims its first session, so checked-out code never mixes between owners; Runner lifecycle covers the rule.

You can start runners yourself and keep them running, or run the [autoscaling orchestrator](/docs/en/self-hosted-environments-configuration), a second process you host, which starts runners as sessions queue. Either way, you set the environment up once, and it appears in the picker on every supported surface.

## Availability and limitations

Check these before planning a rollout:

* **Plans**: public beta for Team and Enterprise organizations. Self-hosted environments are off by default; an [Owner](/docs/en/cloud-environments) turns on **Allow self-hosted environments** on the [**Cloud environments** admin page](https://claude.ai/admin-settings/cloud-environments), which requires [cloud sessions](/docs/en/claude-code-on-the-web) to be enabled for the organization.
* **Zero Data Retention and HIPAA**: unavailable for organizations with [Zero Data Retention](/docs/en/zero-data-retention) enabled or with the [HIPAA configuration](/docs/en/hipaa-setup) applied.
* **Model inference**: sessions use the Anthropic API by default. You can configure a runner to [send model requests to Amazon Bedrock or Google Cloud's Agent Platform](/docs/en/self-hosted-environments-configuration). Session content goes to Anthropic in both cases. On a runner configured this way, [server-managed settings](/docs/en/server-managed-settings) and organization policies from claude.ai don't reach sessions.
* **Surfaces**: sessions started from [claude.ai/code](https://claude.ai/code), the mobile and desktop apps, [cloud scheduled tasks](/docs/en/routines), and the terminal, with [`claude --cloud`](/docs/en/claude-code-on-the-web) or an [`--environment` dispatch](/docs/en/self-hosted-environments-testing), can run in self-hosted environments. [Claude Tag](https://claude.com/docs/claude-tag/overview) sessions can run in them too, but Claude can use [Claude Tag bundles](https://claude.com/docs/claude-tag/concepts/glossary#bundle) in those sessions only through a [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy). [Claude Security](/docs/en/claude-security) and [Code Review](/docs/en/code-review) sessions don't route to them yet. Support for those two surfaces follows separately.
* **Repositories**: sessions check out repositories from GitHub or GitHub Enterprise Server. Sessions started with an `--environment` dispatch can also use another git host:
  * **GitHub**: see [GitHub authentication options](/docs/en/claude-code-on-the-web).
  * **GitHub Enterprise Server**: see its [network requirements](/docs/en/github-enterprise-server).
  * **Another git host**: see the [requirements for starting a session with `--environment`](/docs/en/self-hosted-environments-deploy).
* **Billing**: sessions in a self-hosted environment consume your organization's Claude Code usage the same way sessions in Anthropic-hosted environments do.
* **Ultrareview**: Claude Code refuses to start [ultrareview](/docs/en/ultrareview) while the **Allow self-hosted environments** setting is on.

## Why self-host

Most teams are better served by Anthropic-hosted environments, which need no infrastructure to run or maintain. Self-hosting is for teams whose network, tooling, or compliance requirements call for keeping session execution on infrastructure they control. If that's you, plan for the operational ownership it carries: you build and maintain the runner image, operate the fleet, and control its network.

In exchange, self-hosting gives you network access, custom tooling, and compliance control:

* **Network access**: sessions run inside your network and can reach internal services, databases, and registries without exposing them to the public internet
* **Custom tooling**: pre-install compilers, SDKs, and internal CLIs in your runner image so every session starts ready to build
* **Compliance**: repository checkouts and build artifacts stay on infrastructure you control. Session content still goes to `api.anthropic.com`.

## Environments, runners, and sessions

Environments are managed on the **Cloud environments** page in claude.ai admin settings; runners are processes you start and manage on your own infrastructure.

### Key concepts

These terms appear throughout the self-hosted pages:

| Term | What it is |
| :- | :- |
| Environment | A named group of your runners, created in claude.ai settings. Sessions are routed to an environment, not to an individual runner. |
| Environment secret | The single shared credential runners use to authenticate and register with the environment. Shown once at environment creation, labeled **environment key** in the admin UI. |
| Runner | The long-lived process you deploy. A runner registers with the environment, receives a runner token, and polls for sessions. |
| Session | One Claude Code task, started from claude.ai, the mobile app, or another Anthropic surface such as a scheduled task or an agent. Each session runs as a child Claude Code process the runner spawns. |

In API fields, token claims, and metric names, the environment appears as `pool`, and the environment ID is the `pool_id`. The [reference](/docs/en/self-hosted-environments-reference) maps the two spellings, including the deprecated `pool` flag names.

A runner serves one owner at a time. The first session a runner picks up locks the runner to that session's owner, and the runner then runs sessions only for that owner, up to a configured capacity. Who the owner is depends on how the session started:

* **Sessions a user starts**: the owner is that user's account.
* **Claude Tag channel sessions**: Claude runs them with no user account attached, so the owner is the [Claude Tag agent](https://claude.com/docs/claude-tag/concepts/glossary#agent-identity) that started the session. Every channel session that agent starts has the same owner, whoever sent the Slack message, so a runner locked to it serves sessions that different people started when you run it at a `--capacity` above one or with a positive `--drain-grace-sec`.

The minimum fleet size is therefore the number of owners you expect to be active at once, counting users and Claude Tag agents.

### Session lifecycle

When a developer starts a session and selects your environment, Anthropic's control plane places the session on the environment's queue. From there:

1. A runner with free capacity claims the session and holds a lease on it.
2. The runner clones the repository into its working directory and spawns a child Claude Code process.
3. The child streams events back over HTTPS while the runner keeps polling; each poll refreshes the lease and doubles as the heartbeat.
4. If the runner stops polling, its lease lapses after about 60 seconds. The server can then take a few minutes and sometimes longer to requeue the session for another runner.

The runner gives each poll request 10 seconds. When a request times out, is lost, or gets a response the runner can't parse, the runner keeps serving its live sessions and retries after a second or two instead of waiting for the next scheduled poll. For example, an intercepting proxy that answers the poll with its own page produces a response the runner can't parse. Each time another request fails in one of those ways, the runner doubles the gap before the next retry, up to 20 seconds, and shortens the gap whenever the lease is close to expiring.

### Runner lifecycle

The first session a runner picks up locks the runner to that session's owner, and the runner runs up to `--capacity` concurrent sessions for that owner. While the runner has active sessions and hasn't received a shutdown signal or reached its retire time, the runner keeps claiming the locked owner's queued work. What happens once they finish depends on [`--drain-grace-sec`](/docs/en/self-hosted-environments-reference):

* **At the default of `0`**: the runner exits as soon as its active sessions finish, without polling for more, so the orchestrator you deploy it under, such as Kubernetes, can restart it with a fresh disk, ready to serve any owner.
* **At a positive value**: the runner keeps polling the locked owner's queue for that many seconds before exiting.

This lifecycle isolates each owner's checked-out code without requiring the runner to delete disk state between owners.

How your infrastructure stops a runner decides whether you need `--retire-at`. A kill that delivers `SIGTERM` needs no flag: the runner drains as [Shutdown timing](/docs/en/self-hosted-environments-deploy) describes, or keeps serving the sessions it already holds when you set [`--defer-shutdown-max-min`](/docs/en/self-hosted-environments-deploy). If your infrastructure instead destroys hosts at a known wall-clock time without a signal, or with a grace period too short to drain, such as a sandbox lifetime cap or spot-instance reclamation, pass `--retire-at <epoch-seconds>` set to a few minutes before that time. At the retire time:

1. The runner stops taking new work.
2. The runner releases each active session through the same release path the [`--release-idle-session-min`](/docs/en/self-hosted-environments-reference) flag uses, so the session resumes on a fresh runner when the user sends their next message. When the runner releases each session depends on its state:
   * The runner releases a session that's mid-turn after that turn finishes. It first waits for the session's process to report the turn's end to Anthropic, for no longer than [`SELF_HOSTED_RUNNER_POST_TURN_SETTLE_MS`](/docs/en/self-hosted-environments-reference). Before v2.1.280, the runner released the session as soon as the turn finished.
   * When a turn finishes and leaves background tasks running, the runner waits up to 60 seconds for them, then releases the session even if they're still running. If the tasks have finished but the follow-up turn that reads their results hasn't run yet, the runner keeps the session until that turn finishes, and waits no longer than [`SELF_HOSTED_RUNNER_BG_RESULT_GRACE_MS`](/docs/en/self-hosted-environments-reference) for that turn to start.
3. The runner exits 0 once all its sessions are released.

A turn that outlives the kill is still lost; [Shutdown timing](/docs/en/self-hosted-environments-deploy) covers sizing the margin. Without `--retire-at`, a signal-less host kill is indistinguishable from a crash: the control plane records a lost worker rather than a clean release, and the session requeues to another runner.

### Network paths

The runner and its sessions make several kinds of outbound connection, and no inbound connectivity from Anthropic is required:

* **Control plane**: the runner polls `api.anthropic.com` for work and posts setup-progress and failure events, all outbound HTTPS. Polling doubles as the runner's heartbeat.
* **Git**: the runner clones from and pushes to your git host over HTTPS or SSH, authenticated with credentials your deployment provides. See [Configure git](/docs/en/self-hosted-environments-deploy) for the options, including per-session minted credentials. With the [Anthropic git proxy](/docs/en/self-hosted-environments-deploy), git traffic for repositories on github.com goes through `api.anthropic.com` instead.
* **Session child**: the child Claude Code process holds the session's event stream to `api.anthropic.com`, and makes its own outbound calls for model inference and for git commands run during the session. In a session that uses [Anthropic-managed git](/docs/en/self-hosted-environments-deploy), the child opens a WebSocket connection to `api.anthropic.com` that carries github.com traffic from `git` and `gh`.
* **SCM connector**: the optional orchestrator [SCM connector](/docs/en/self-hosted-environments-reference) isn't available, so its tunnel doesn't open. The tunnel is a WebSocket connection to `api.anthropic.com`.

See [Network requirements](/docs/en/self-hosted-environments-deploy) for the full egress list. The diagram above (section: How self-hosted environments work) shows these paths, apart from the optional SCM connector and the Anthropic-managed git connection.

By default, model inference uses the Anthropic API. The control plane delivers the API endpoint to each session, and the session authenticates with an Anthropic-issued, session-scoped OAuth token. To send model requests to your own cloud account instead, see [Send model requests to Bedrock or Agent Platform](/docs/en/self-hosted-environments-configuration).

Corporate egress proxies are supported. The runner and the optional [autoscaling orchestrator](/docs/en/self-hosted-environments-configuration) honor the proxy and mTLS environment variables described in [Network configuration](/docs/en/network-config), such as `HTTPS_PROXY` and `NO_PROXY`; set them in each process's environment. The variables cover control-plane calls, the orchestrator's [SCM connector](/docs/en/self-hosted-environments-reference) WebSocket, and the built-in clone for HTTPS remotes, and sessions inherit them from the runner. Session streaming uses server-sent events over HTTPS, so a proxy in the path must not buffer responses.

* **Proxy authentication**: if your proxy also requires a `Proxy-Authorization` header, the runner can add it to each connection it opens to the proxy; see [Authenticate to an egress proxy](/docs/en/self-hosted-environments-deploy).
* **Long-lived responses**: if a runner picks up a session but Claude never answers its first message, your proxy may be the cause. See [A session is picked up, but Claude never answers its first message](/docs/en/self-hosted-environments-deploy).

#### Network paths with a self-hosted Agent Proxy

When you point a runner at a [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy), the runner [registers](/docs/en/self-hosted-agent-proxy-deploy) and polls through it by default. Claude Code on that runner sends each session's requests to the Agent Proxy, requests to `api.anthropic.com` included. Apply the [runner egress rule](/docs/en/self-hosted-agent-proxy-setup) to each runner, because only that rule stops a session from reaching other hosts directly.

This diagram shows network paths with a self-hosted Agent Proxy:

Check how the self-hosted Agent Proxy works with [Anthropic-managed git](/docs/en/self-hosted-environments-deploy) and with a corporate egress proxy:

* **Anthropic-managed git**: the self-hosted Agent Proxy [relays GitHub traffic](/docs/en/self-hosted-agent-proxy-data) to Anthropic in place of the session child's WebSocket connection (section: Network paths).
* **Corporate egress proxy**: the self-hosted Agent Proxy is separate from your corporate egress proxy. The runner and its sessions connect to the Agent Proxy directly and ignore `HTTPS_PROXY` for it. You can't combine the runner's [`--agent-proxy-url`](/docs/en/self-hosted-environments-reference) flag with `--proxy-authorization-command` or `--proxy-authorization-file`. See [Runner requirements behind the Agent Proxy](/docs/en/self-hosted-agent-proxy-setup).

## What stays on your infrastructure

Repository checkouts, build artifacts, secrets, and any files a session creates or modifies stay on the machines you provision. The conversation itself, including prompts, responses, and tool results, goes to `api.anthropic.com`, and Anthropic stores the session transcript so you can resume the session from another supported surface (section: Availability and limitations). When a runner [sends model requests to Amazon Bedrock or Google Cloud's Agent Platform](/docs/en/self-hosted-environments-configuration), the conversation still goes to `api.anthropic.com` in the session's event stream.

A self-hosted environment moves session execution into your network. The control plane remains Anthropic-hosted: session orchestration, queueing, and the claude.ai interface continue to run on Anthropic's infrastructure.

> [!NOTE]
>
> When sessions go through a [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy), Anthropic also receives the proxy's [checks](/docs/en/self-hosted-agent-proxy-data) and the [GitHub traffic the proxy relays](/docs/en/self-hosted-agent-proxy-data). What it receives can include secrets your sessions send, such as cookies, API keys in headers, and query-string tokens. See [What the self-hosted Agent Proxy sends to Anthropic](/docs/en/self-hosted-agent-proxy-data).

## Get started

The self-hosted environments pages are organized by what you're doing:

* [Quickstart](/docs/en/self-hosted-environments-quickstart): install Claude Code, create an environment, start a runner, and route your first session
* [Deploy to production](/docs/en/self-hosted-environments-deploy): security hardening, network egress, git credentials, Kubernetes and Compose recipes, known issues, and troubleshooting
* [Self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy): run a proxy in your network that adds credentials from your [Claude Tag bundles](https://claude.com/docs/claude-tag/concepts/glossary#bundle) to sessions' requests
* [Customize sessions](/docs/en/self-hosted-environments-configuration): wrapper scripts for per-session credentials, lifecycle hooks, on-demand runners, MCP servers, and permissions
* [Test end to end](/docs/en/self-hosted-environments-testing): a CI smoke test that verifies a runner image before you promote it
* [Reference](/docs/en/self-hosted-environments-reference): every CLI flag, environment variable, metric, and the health endpoint
* [Verify session identity](/docs/en/self-hosted-environments-identity): validate the session token from your own services before granting access


Source: https://code.claude.com/docs/en/self-hosted-environments-quickstart

# Self-hosted environments quickstart

> Set up your first self-hosted environment: install Claude Code, create the environment, start a runner, and route a session to it.

> [!NOTE]
>
> Self-hosted environments are in public beta on Team and Enterprise plans; [Availability and limitations](/docs/en/self-hosted-environments) covers the enablement path. This page gets your first session running; see [Self-hosted environments](/docs/en/self-hosted-environments) for what they are and [Deploy to production](/docs/en/self-hosted-environments-deploy) for hardening and fleet recipes.

A [self-hosted environment](/docs/en/self-hosted-environments) runs Claude Code [cloud sessions](/docs/en/claude-code-on-the-web) on infrastructure your organization operates, executed by runner processes you deploy. This quickstart stands up your first one, the smallest that works: one runner on a single host, running one test session. There are two steps: create the environment, start a runner, and route a session to it (section: Set up an environment and runner), then message that session from your terminal (section: Send a follow-up message to a running session). You'll move between two surfaces: claude.ai for creating the environment, checking its status, and routing a session, and a terminal on the host for everything the runner does.

By the end you'll have an environment on the [**Cloud environments** admin page](https://claude.ai/admin-settings/cloud-environments), a runner polling for work, and a session running on your host. Before you connect real repositories or internal systems, work through [Deploy to production](/docs/en/self-hosted-environments-deploy), which covers the security posture, egress control, git credentials, and orchestration.

## Prerequisites

### Organization and roles

The claude.ai side needs:

* **Allow self-hosted environments** turned on by an [Owner](/docs/en/cloud-environments) on the [**Cloud environments** admin page](https://claude.ai/admin-settings/cloud-environments); the **New** button doesn't appear until it is. If you don't hold the role, someone who does can create the environment and hand you its secret; the runner and terminal steps on this page need no claude.ai role, and where a step checks status in the admin UI, the runner's own log lines give you the same signal.
* The [GitHub connector](https://claude.ai/admin-settings/connectors) turned on by an Owner, and each developer's own [GitHub connection](/docs/en/web-quickstart), so they can pick github.com repositories when they start sessions.

### Host and network

The runner host needs:

* A Linux or macOS host or container with outbound HTTPS to `api.anthropic.com`, to `claude.ai` and the download hosts it redirects to for the install step below, and to your git host for the clone; the [network requirements table](/docs/en/self-hosted-environments-deploy) has the full list. Windows isn't supported as a runner host; run the runner in a Linux container instead. Developer workstations aren't affected, since sessions start from claude.ai in a browser.
* A repository for the test session: a public one, or one this host can already clone by its HTTPS URL without being asked for credentials. An SSH key alone isn't enough, because the runner clones the repository's `https://` URL. To clone over SSH instead, see [Rewrite git URLs for private networks](/docs/en/self-hosted-environments-deploy).
* A clock synchronized to real time, for example with NTP.

### Software on the runner host

Install on the host before you start:

* **Claude Code v2.1.224 or later**, with any of the [standard install methods](/docs/en/setup). The runner is part of the standard `claude` binary, and earlier versions don't recognize the `self-hosted-runner` subcommand. A runner that serves Claude Tag sessions needs v2.1.229 or later and `python3` on its `PATH`, since the [hooks the control plane supplies](/docs/en/self-hosted-environments-configuration) for those sessions run `python3`.

  To pin the exact version your fleet runs, see [Pin the version](/docs/en/self-hosted-environments-deploy). For container images, see the Dockerfile in [Deploy to production](/docs/en/self-hosted-environments-deploy).
* **Git 2.24 or newer**. Some git options on the deploy page need newer versions; [Configure git](/docs/en/self-hosted-environments-deploy) states each floor.

Confirm the host is ready:

```bash theme={null}
claude self-hosted-runner --help
```

A ready host prints the runner's usage text, listing flags such as `--environment-secret-file`. On versions older than 2.1.224, the command prints the general `claude --help` output instead. If you see that output, [update Claude Code](/docs/en/setup). If you run `claude` from a container image, [rebuild the image](/docs/en/self-hosted-environments-deploy) with version 2.1.224 or later.

## Set up an environment and runner

Use either the guided setup (section: Run the guided setup) or the manual steps (section: Set up manually). The guided setup is a single command that starts an interactive Claude Code session and walks you through the rest. Use the manual steps instead on a host where an interactive session isn't possible. Also use them when someone who holds the Owner role created the environment and handed you its secret, since the guided setup needs an Owner sign-in.

### Run the guided setup

The guided setup walks you through creating the environment in the admin UI, starts a local runner, confirms that the runner registers, and writes a cheat sheet to `./runner-setup/CHEAT-SHEET.md`. Before you run it, confirm your sign-in and version:

* **Sign-in**: run it on a machine where you've signed in with `claude auth login` using an account that holds an Owner role. With only an API key or a third-party model provider, the session starts but its organization checks fail.
* **Version**: confirm the version check (section: Software on the runner host) passed. On versions older than 2.1.224, the setup command starts a Claude session with the words as the prompt instead of the guided setup.

To start the guided setup, run the setup subcommand in your shell and follow the prompts:

```bash theme={null}
claude self-hosted-runner setup
```

The setup's last step can stop the runner it started. If you leave the setup before that step, the runner keeps running. If the runner has stopped when the setup ends, accept the setup's offer to start it again. The offer requires Claude Code v2.1.341 or later. On earlier versions, follow `./runner-setup/CHEAT-SHEET.md` to start the runner. Once the runner is running, route a session to the environment.

### Set up manually

Create the environment on claude.ai, start the runner from a terminal on the host, then return to claude.ai to confirm the runner appears and route a session to it. If someone who holds the Owner role already created the environment and handed you its secret, start at step 2.

**1. Create an environment**

Go to the [**Cloud environments** page](https://claude.ai/admin-settings/cloud-environments) in admin settings. Under **Self-hosted environments**, select **New**, name the environment, and select **Create**.

On the wizard's second step, select **Copy environment key** to copy the environment secret, which the admin UI labels an environment key. claude.ai shows the secret once, and it expires 365 days after creation. If you lose it, replace the secret (section: Replace the environment secret).

**2. Start a runner**

Create the secret directory. This command and the next use `/etc/claude`, which needs root, and the secret file they create is readable only by the user who runs them. If the runner will run as another user, it exits with `error: Failed to read environment secret file <path> (EACCES: permission denied, open '<path>')`. In that case, run both commands as the runner's user with a directory that user can write to in place of `/etc/claude`, and pass the same path to `--environment-secret-file`. Any path the runner process can read works.

```bash theme={null}
mkdir -p /etc/claude
```

Write the environment secret to a file. The command below reads from your terminal so the secret stays out of shell history: paste the value you copied, press Enter, then Ctrl-D, and the subshell's `umask` makes the file readable only by its owner.

```bash theme={null}
(umask 077 && cat > /etc/claude/environment-secret)
```

Choose a base directory, replacing `<writable-dir>` in the runner command below with an absolute path that the runner can write to or create. The runner creates the directory at startup, then checks repositories out and creates per-session directories under it. Without `--base-dir` it uses `/workspace`, which only works if that directory already exists and is writable or you start the runner as root.

> [!WARNING]
>
> Use a directory dedicated to the runner, not your home directory or a directory of your own clones. The runner treats whatever it finds at `<writable-dir>/<repo-owner>/<repo>` as its own clone, and can reset it and overwrite or delete files in it.

If the runner can't create or write to the base directory, it exits at startup with an error naming the directory instead of registering. See [Troubleshooting](/docs/en/self-hosted-environments-deploy).

Then start the runner with `--environment-secret-file` and `--base-dir`:

```bash theme={null}
claude self-hosted-runner --environment-secret-file '/etc/claude/environment-secret' --base-dir '<writable-dir>'
```

The runner logs `Registered: runner_id=<runner-id>` once it has registered with your environment, then begins polling for work. Started with this command, it exits after serving one session, not after each turn. To serve more sessions, start the runner again each time it exits. See If the runner exits for when that happens and what the runner logs.

**3. Verify the runner appears**

Return to the [**Cloud environments** page](https://claude.ai/admin-settings/cloud-environments). Your environment's status changes from **No runners deployed** to **Healthy** within a few seconds of the runner starting. To see the runner itself, open the environment's **Activity** tab and select the **Runners** view. If you don't have access to the admin page, the `Registered: runner_id=<runner-id>` line in the runner's log from the previous step gives you the same signal.

**4. Route a session to the environment**

Start a session at claude.ai/code and select your environment from the environment picker, where self-hosted environments appear alongside Anthropic-hosted ones. For the repository, pick the one from the prerequisites (section: Host and network): a public repository, or one this host can already clone by its HTTPS URL without being asked for credentials.

The next available runner picks up the queued session and logs `Picked up session <session-id>` along with its active count and capacity, so you can confirm from the runner's own output which host took the session. Watch the session work and read Claude's replies at [claude.ai/code](https://claude.ai/code).

If the session doesn't start working, match what you see:

* **The session sits queued**: see [Troubleshooting](/docs/en/self-hosted-environments-deploy).
* **The session fails to start with a git error**: if the error includes git's `could not read Username for` followed by your git host's URL, the runner had no HTTPS credentials for that host.
  * **Supply HTTPS credentials**: see [Configure git](/docs/en/self-hosted-environments-deploy)
  * **Clone over SSH instead**: if the runner host already has an SSH key, see [Rewrite git URLs for private networks](/docs/en/self-hosted-environments-deploy)
  * **After either fix**: start the runner again and watch the failed session instead of starting a new one. If it has failed several times, wait several minutes for the runner to log `Picked up session`.
  * **To use a different repository instead**: [archive](/docs/en/claude-code-on-the-web) or [delete](/docs/en/claude-code-on-the-web) the failed session, then start the runner again and start a new session. Otherwise, the runner can pick up the failed session instead of the new one.

### Replace the environment secret

Replace the environment secret if you suspect it leaked, after you lose it, or to rotate it:

* **The secret may have leaked**: follow [the deploy page's steps for a suspected compromise](/docs/en/self-hosted-environments-deploy).
* **You lost the secret or plan to rotate it**: have an [Owner](/docs/en/cloud-environments) go to the [**Cloud environments** page](https://claude.ai/admin-settings/cloud-environments), open the environment's **Configuration** tab, and select **Issue new key**. Roll the new secret out to your runners, then have the Owner revoke the old one on the same tab.

After the old secret is revoked, runners that started with it fail their next authenticated poll and exit, logging `poll auth failed`. Start them again with the new secret, or let your orchestrator restart them.

### If the runner exits

If the runner exits during this quickstart, start it again. The runner can exit on its own:

* **Nothing left running**: the log shows `[runner:exit] account workload drained — exiting`. The runner [exits by design](/docs/en/self-hosted-environments) once it's no longer running any session, for example:
  * **You archived or deleted the session**: start the runner again
  * **The session failed to start**: fix the cause, then start the runner again
* **Lost contact**: the log shows a `[runner:fatal]` line with `runner record gone server-side` or with `poll auth failed`. If the runner loses contact with Anthropic for a while, for example because the host sleeps, it can exit when it next reaches Anthropic.

After the first turn the session is still attached and the runner is still up, so you can send the session a follow-up message (section: Send a follow-up message to a running session) without restarting the runner first.

For production, deploy the runner under an orchestrator that restarts it on exit and waits longer between restarts when the runner keeps exiting right after it starts. See [Deploy to production](/docs/en/self-hosted-environments-deploy) and [When the runner exits](/docs/en/self-hosted-environments-deploy).

## Send a follow-up message to a running session

Once a session is running on your environment, send it a follow-up from the `claude` CLI on any machine where you're logged in with `claude auth login`; the command doesn't need to run from the machine that started the session. The command posts one message:

```bash theme={null}
claude -p "your message" --cloud <session-id>
```

For `<session-id>`, pass the bare `session_...` or `cse_...` ID or the session's claude.ai/code URL. A successful send prints `Sent to cloud session.` with the session ID and a view link. Accepted ID forms, JSON output, and the account and policy requirements are on [Send follow-ups from the CLI](/docs/en/claude-code-on-the-web), since the command works the same against Anthropic-hosted sessions.

## What's next

* [Deploy to production](/docs/en/self-hosted-environments-deploy): harden the deployment, control egress, configure git credentials, and run the fleet under Kubernetes or Compose
* [Customize sessions](/docs/en/self-hosted-environments-configuration): wrapper scripts, lifecycle hooks, on-demand runners, MCP servers, and permissions
* [Test end to end](/docs/en/self-hosted-environments-testing): a CI smoke test that dispatches a session and reads Claude's replies


Source: https://code.claude.com/docs/en/self-hosted-environments-deploy

# Deploy self-hosted environments to production

> Run self-hosted runners in production: security hardening, network egress control, git credentials, Kubernetes and Compose recipes, and troubleshooting.

> [!NOTE]
>
> Self-hosted environments are in public beta on Team and Enterprise plans; [Availability and limitations](/docs/en/self-hosted-environments) covers the enablement path. This page covers running the fleet in production; see the [quickstart](/docs/en/self-hosted-environments-quickstart) for your first runner and session.

A [self-hosted environment](/docs/en/self-hosted-environments) runs Claude Code [cloud sessions](/docs/en/claude-code-on-the-web) on runners you deploy inside your network, and in production those sessions execute model-directed code on behalf of everyone who can dispatch a session to the environment. This page is for the operator taking a working environment to production. It works through the deployment in order: what to lock down before connecting real systems, the egress the fleet needs, how sessions authenticate to your git host, the deployment recipes themselves, and what to check when sessions misbehave.

## Harden your deployment

A self-hosted runner executes arbitrary, model-directed code on your infrastructure on behalf of everyone who can dispatch a session to its environment. That's any member of your Anthropic organization, and anyone who can start a [Claude Tag](https://claude.com/docs/claude-tag/overview) channel session in a scope an Owner routed to the environment. Work through each item before you connect an environment to production systems:

* **Ephemeral, per-session containers**: run each runner process in a fresh container or VM that's destroyed when the process exits, with `--capacity 1` and the default `--drain-grace-sec 0` so each container serves exactly one session. At a higher capacity, or with a positive drain grace, one container serves multiple sessions from the same [locked owner](/docs/en/self-hosted-environments); see [Runner lifecycle](/docs/en/self-hosted-environments). Don't reuse a filesystem between runner restarts, except in the deliberate pre-warmed checkout (section: Reuse a pre-warmed checkout) setup, and never across owners.
  * When the runner stops a session, it sends no signal to a process still running after its shell command exited, such as a service that daemonized. Destroying the container or VM ends that process.
* **No broad credentials in the image**: don't include long-lived SSH keys, cloud-provider credentials, or personal access tokens that grant more than a session needs. Mint credentials used during a session, such as push or API tokens, per session from your [wrapper script](/docs/en/self-hosted-environments-configuration). The initial clone happens before the wrapper runs, so handle it with a [`checkout` lifecycle hook](/docs/en/self-hosted-environments-configuration), or with `--use-anthropic-git-proxy` (section: Use the Anthropic git proxy) when all of a session's repositories are on github.com. For both, see Configure git.
* **Keep the host's GitHub credentials away from sessions**: Claude can use any GitHub credential a session can read, with whatever access that credential grants. Keep the runner host's own broadly scoped GitHub credentials out of anything a session can read. Such a credential can be a personal access token, the token `gh auth login` saves for your account, or a `GH_TOKEN` in the runner's environment.
  * **With Anthropic-managed git (section: Use the Anthropic git proxy)**: with such a credential, Claude reaches GitHub directly instead of through Anthropic-managed git.
  * **Without Anthropic-managed git**: a clone credential can stay in the image if you scope it as tightly as Ship git config in your image describes.
* **Keep the environment secret off session-running hosts**: the environment secret can register runners and pick up any session queued on the environment. Prefer [on-demand runners](/docs/en/self-hosted-environments-configuration) that start on a different host from the orchestrator that launches them, so the secret stays on the orchestrator host. On a fixed fleet, treat the environment-secret file as readable by every session and rotate the secret after any suspected session compromise.
  * **After a suspected compromise, first revoke the suspect session**: before you stop its runner or revoke the secret, select **Revoke token** in the session's menu on the **Activity** tab. No runner can then resume it.
  * **Then replace the secret**: have an [Owner](/docs/en/cloud-environments) create a new secret and revoke the old one from the environment's **Configuration** tab, then roll out the new one. Anthropic refuses every orchestrator and runner on the old secret, on-demand runners from its [work orders](/docs/en/self-hosted-environments-configuration) included. Your runners exit, interrupting their sessions.
* **Default-deny network egress**: restrict runner and session container outbound traffic at your own network boundary on every environment; Default-deny egress covers what to allow and why.
* **Least-privilege host IAM**: the compute identity attached to the runner host, such as an instance profile or node service account, should grant only what the runner itself needs. Sessions should obtain their own credentials through your wrapper script rather than inheriting the host's.
* **Block the cloud metadata endpoint from sessions**: keeping sessions off the host identity requires blocking their access to the cloud metadata endpoint, and subnet-level egress policies don't intercept link-local metadata traffic, so block it in the container itself:

  * IMDSv2 with a hop limit of one
  * GKE Workload Identity with metadata concealment
  * An explicit deny for `169.254.169.254` in the session container's network namespace

  The block applies to your wrapper script and lifecycle hooks too, since they share the container. Authenticate any token exchange with the [session JWT](/docs/en/self-hosted-environments-identity) against your own token service over allowlisted egress, or use a file-based web identity such as IAM Roles for Service Accounts (IRSA) on Amazon EKS.

  Behind a [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy), a session JWT exchange needs a runner that [registers directly](/docs/en/self-hosted-agent-proxy-deploy).
* **Per-runner filesystem isolation**: each runner process gets its own working directory that no other process on the host can read or write. Make `--hooks-dir`, the wrapper script, and the host's `~/.claude/` read-only to the session, either built into the image or mounted read-only.
* **Dispatch has no per-environment access control**: any member of your Anthropic organization can dispatch a session to any of its environments. If an Owner [routes Claude Tag channels to the environment](/docs/en/cloud-environments), anyone the [Claude Tag access setting](https://claude.com/docs/claude-tag/admins/restrict-access#restrict-who-can-use-claude) admits can start channel sessions that run there. By default that's anyone in the connected Slack workspace, with or without a Claude account. Treat every runner host as reachable for code execution by everyone who can dispatch to it, and place on a runner host only data and credentials that all of those people are allowed to read. [`--lock-to-account`](/docs/en/self-hosted-environments-reference) bounds which account's sessions a given host executes, but it doesn't narrow who can dispatch into the environment. To make self-hosted environments the only picker option, an [Owner](/docs/en/cloud-environments) can hide Anthropic-hosted environments for the whole organization from the [**Cloud environments** page](https://claude.ai/admin-settings/cloud-environments).
* **Enforce the repo-settings guard**: choose the guard mode with [`--confine-repo-settings`](/docs/en/self-hosted-environments-reference). The default `warn` logs a violation and still spawns the session, `enforce` refuses the session, and `off` disables the scan. The runner scans each repository's committed settings for:

  * A grant that resolves outside that session's own workspace: an `additionalDirectories` entry, an `Edit`, `Write`, or `NotebookEdit` rule in `permissions.allow`, or a `sandbox.filesystem.allowWrite` or `allowRead` entry
  * A non-empty `env` block
  * An operator-posture override such as `sandbox.enabled: false`

  The guard runs regardless of [`--trust-workspace`](/docs/en/self-hosted-environments-reference), and doesn't cover repository hooks, `.mcp.json`, or Bash rules; see [Permissions and tool approval](/docs/en/self-hosted-environments-configuration) for where those grants belong.

> [!NOTE]
>
> If your organization has [IP allowlisting](https://support.claude.com/en/articles/13200993-restrict-access-to-claude-with-ip-allowlisting) enabled, add the public egress addresses of your runners and session containers to the allowlist before you start them. If you run [on-demand runners](/docs/en/self-hosted-environments-configuration), add the orchestrator host's address too. With a [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy), add the proxy's outbound address. Don't rely on the allowlist as a network control for runner or session traffic. Apply default-deny egress at your own network boundary instead.

## Network requirements

The runner and the session children it spawns make outbound connections to the hosts below. Restrict session-container egress to these hosts and the specific internal services that sessions need to reach; Default-deny egress covers how and why. Behind a [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy), narrow it further to the [runner egress rule](/docs/en/self-hosted-agent-proxy-setup).

Without a self-hosted Agent Proxy, these hosts are required:

| Host | Port | Used for |
| :- | :- | :- |
| `api.anthropic.com` | 443, HTTPS; WSS for Anthropic-managed git (section: Use the Anthropic git proxy) | Runner control plane and session streaming, model inference, feature flags, product analytics, [JWKS](/docs/en/self-hosted-environments-identity) key fetches, commit signing, and Anthropic-managed git when `--use-anthropic-git-proxy` is set |
| Your git host, such as `github.com` or your GitHub Enterprise host | 443 or 22 | Cloning and pushing repositories on each git host the runner's sessions use. On a runner that uses `--use-anthropic-git-proxy` (section: Use the Anthropic git proxy), see when the `github.com` path is still needed. |

A runner that uses `--use-anthropic-git-proxy` (section: Use the Anthropic git proxy) routes its `github.com` git traffic through `api.anthropic.com`, so it doesn't need the git host path for `github.com`. It still needs that path if you set `--push-outcome-on-release` or push from a `post-session` hook.

Whether these hosts are needed depends on your configuration:

| Host | Port | When required |
| :- | :- | :- |
| `api.github.com` | 443 | With or without `--use-anthropic-git-proxy`, when the runner image includes the GitHub CLI (section: GitHub API access with the GitHub CLI) and you give sessions a github.com credential, such as a `GH_TOKEN` |
| `downloads.claude.ai` | 443 | At install time, when you install or update Claude Code on the host with the native installer; the `install.sh` script itself is served from `claude.ai`. At session runtime, only when sessions install plugins from the official Anthropic marketplace. |
| `storage.googleapis.com` | 443 | At session runtime, for the plugin install counts and metadata shown in `/plugin`. |
| `code.claude.com` and `claude.com` | 443 | Documentation lookups by the built-in claude-code-guide agent and pre-approved WebFetch requests during sessions. Blocking these hosts only affects documentation lookups. |
| `*.frame.claudeusercontent.com` | 443 | Only when the [Artifact tool](/docs/en/artifacts) is available for sessions in your organization; defaults vary by plan, per the availability table there. Set `CLAUDE_CODE_DISABLE_ARTIFACT=1` on the runner to keep the tool disabled regardless of the organization setting. |
| `registry.npmjs.org` | 443 | When a session installs a plugin, both for fetching npm-source plugin packages and for installing a plugin's Node.js dependencies, or when an `npx`-launched MCP server runs |
| An internal mirror of the package registries your builds use, or the registries themselves | 443, or your mirror's port | When sessions install dependencies to build or test your repositories |
| `http-intake.logs.us5.datadoghq.com` | 443 | Anthropic operational metrics. Only when `CLAUDE_CODE_BYOC_ENABLE_DATADOG=1` is set; off by default in self-hosted environments. |
| `browser-intake-us5-datadoghq.com` | 443 | Anthropic error-report uploads, sent only when [error reporting](/docs/en/data-usage) is enabled for the session's account. Suppressed by `DISABLE_ERROR_REPORTING=1` or `DISABLE_TELEMETRY=1`. |
| Your cloud provider's endpoints for model requests, model lookups, and renewing credentials, such as `bedrock-runtime.us-east-1.amazonaws.com` or `aiplatform.googleapis.com` | 443 | Only when the runner [sends model requests to Amazon Bedrock or Google Cloud's Agent Platform](/docs/en/self-hosted-environments-configuration) |

You don't need to allowlist these hosts for runner or session traffic:

* **`statsig.anthropic.com`, `*.sentry.io`, `claude.ai`, and `platform.claude.com`**: these hosts appear in some older enterprise network checklists, but the runner doesn't reach them. Feature-flag fetches go to `api.anthropic.com`, and the runner authenticates with the environment secret rather than interactive OAuth.
* **`mcp-proxy.anthropic.com`**: self-hosted sessions don't use it. When connector delivery is enabled for your organization, your organization's claude.ai connectors reach sessions through `api.anthropic.com`. See [MCP servers](/docs/en/self-hosted-environments-configuration).

These host-side flows do reach `claude.ai`, so run them from a host whose egress allows it rather than widening session-container egress:

* **The one-line installer**: fetches `install.sh` from `claude.ai` at install time.
* **Interactive `claude auth login`**: signs in through `claude.ai`, `claude.com`, and `platform.claude.com`. The [guided setup](/docs/en/self-hosted-environments-quickstart), `doctor`'s signed-in mode, and [CI dispatch](/docs/en/self-hosted-environments-testing) use it. The browser you sign in with also loads the claude.ai sign-in page's browser checks from `hcaptcha.com`, `*.hcaptcha.com`, and `challenges.cloudflare.com`. If your organization uses single sign-on, that browser can also be redirected through `sso.claude.com`.

### Default-deny egress

Deploy runner and session containers in a network segment or namespace whose outbound traffic is limited to the hosts in the network requirements table, your git host, and the specific internal services sessions need to reach. The product can't verify or enforce this, so apply it at your own network boundary on every environment. Session code is model-directed and can attempt connections to arbitrary hosts; default-deny egress at the network layer bounds where those attempts can land. This applies regardless of permission mode: the default pre-approved tool set already includes `Bash`, so shell egress runs without a prompt even without [auto mode](/docs/en/self-hosted-environments-configuration).

> [!NOTE]
>
> Behind a [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy), replace that list of allowed hosts with the [runner egress rule](/docs/en/self-hosted-agent-proxy-setup).

For details on which telemetry each session emits and how to turn it off, see [Telemetry](/docs/en/self-hosted-environments-reference).

### Authenticate to an egress proxy

Some corporate egress proxies require a `Proxy-Authorization` header on every connection. The token in that header often rotates too fast to write into the proxy URL you set in `HTTPS_PROXY`. Set `HTTPS_PROXY` or `HTTP_PROXY` to your proxy's URL as usual, then set `--proxy-authorization-command` or `--proxy-authorization-file` to tell the runner where to read the header value from. Both flags require Claude Code v2.1.238 or later.

#### Choose where the `Proxy-Authorization` value comes from

Pick the flag that matches how you produce the `Proxy-Authorization` token:

* **[`--proxy-authorization-command <command>`](/docs/en/self-hosted-environments-reference)**: choose this for a token you generate on demand. The runner runs the shell command and uses its trimmed stdout as the header value, for example `Bearer <token>`.
* **[`--proxy-authorization-file <path>`](/docs/en/self-hosted-environments-reference)**: choose this for a token another process rotates in place. The runner reads the file and uses its trimmed contents as the header value.

#### Configurations the runner refuses to start with

Each flag also has an environment variable form, listed beside it in the [runner CLI flags reference](/docs/en/self-hosted-environments-reference). Before the runner contacts your proxy or the control plane, it checks the flags and their variables, and refuses to start in these cases:

* **Both flags set**: one flag plus the other flag's environment variable counts as setting both.
* **Either flag with `--nested-model-access`**: remove the proxy-authorization flag or turn off `--nested-model-access`.
* **No proxy URL**: neither `HTTPS_PROXY` nor `HTTP_PROXY` holds an `http://` or `https://` URL. The runner reads both variables in upper or lower case, and doesn't consult `ALL_PROXY`.
* **Either flag passed to the orchestrator subcommand**: `self-hosted-runner orchestrator` doesn't accept the flags or their environment variables. Pass the flag to each runner the orchestrator starts instead.
* **Either flag with a self-hosted Agent Proxy URL**: `--agent-proxy-url` or its environment variable is set too. Behind an Agent Proxy, remove the proxy-authorization flag and give the runner a direct path to the Agent Proxy, as [Runner requirements behind the Agent Proxy](/docs/en/self-hosted-agent-proxy-setup) describes.

#### What the runner changes while a proxy-authorization flag is set

With either flag set, the runner starts a listener of its own and sends proxy traffic from itself, its lifecycle hooks, and its sessions through that listener. The listener adds the `Proxy-Authorization` header on the way to your proxy.

* **Listener**: the listener is a forward proxy on `127.0.0.1`. The runner starts the listener before registering with the control plane, and exits at startup if the listener can't start.
* **Proxy variables**: the runner rewrites whichever of `HTTPS_PROXY` and `HTTP_PROXY` you set so that it points at the listener. That rewritten value reaches the runner itself, its lifecycle hooks, and every session it runs.
* **Token rotation**: when you rotate the token, new connections carry the new one without a runner restart. For each connection the listener opens to your proxy, the runner runs your command or reads your file again and adds the result as the header. A connection that's already open stays usable with the old token until your proxy closes it or the runner exits.
* **Session environment**: a session reaches your proxy only through the listener. In each session's environment the runner removes `ALL_PROXY`, removes any spelling of `HTTPS_PROXY` or `HTTP_PROXY` that you didn't set, and pins `NO_PROXY` to the runner's own value.
* **Logs**: the runner never logs the header value.

## Configure git

The runner manages repository checkouts but doesn't configure git identity or credentials by default. You control the runner's image and process environment, so you control the git config. Choose one of two approaches:

* **Let the runner configure git**: start the runner with `--configure-git` to have it write the same identity and commit-signing config that Anthropic-hosted sessions use
* **Ship git config in your image**: set identity and push credentials yourself, for example to commit under your own bot identity

For repositories on github.com, you can also start the runner with `--use-anthropic-git-proxy` (section: Use the Anthropic git proxy), or set `CLAUDE_RUNNER_USE_GIT_PROXY=1`, to ask Anthropic to serve git for the runner's sessions.

Git version floors on the runner host: `--configure-git` (section: Let the runner configure git) SSH commit signing requires Git 2.34 or later, `--use-anthropic-git-proxy` (section: Use the Anthropic git proxy) requires 2.32 or later, and resuming sessions from branches pushed by [`--push-outcome-on-release`](/docs/en/self-hosted-environments-reference) requires 2.29 or later. Git 2.24 is sufficient if you omit all three and manage git identity yourself.

> [!NOTE]
>
> Behind a self-hosted Agent Proxy, see the git version in [Runner requirements behind the Agent Proxy](/docs/en/self-hosted-agent-proxy-setup). Unless the runner uses Anthropic-managed git or a [`checkout` hook](/docs/en/self-hosted-environments-configuration), its HTTPS clone goes through the Agent Proxy without the machine's own git sign-in. Save that credential in a [Claude Tag bundle](/docs/en/self-hosted-agent-proxy-setup) instead. For the runner's pushes and its lifecycle hooks' clones and pushes, see [Runner traffic that skips the Agent Proxy](/docs/en/self-hosted-agent-proxy-deploy).

### Let the runner configure git

Start the runner with `--configure-git`, or set `SELF_HOSTED_RUNNER_CONFIGURE_GIT=1`, to have it write global git config at startup:

* `user.name = Claude` and `user.email = noreply@anthropic.com`, matching Anthropic-hosted sessions
* SSH-format commit and tag signing, routed through a runner-managed shim that signs each commit via Anthropic's signing service using the session's own credentials. Signatures are verifiable on GitHub against Anthropic's published SSH signing key.
* `push.negotiate = true`, so git asks your git host which commits it already has before packing a push. Requires Claude Code v2.1.257 or later.
* `core.hooksPath` pointing at a runner-managed hooks directory. Its `commit-msg` and `prepare-commit-msg` hooks add a `Co-authored-by:` trailer for the session's creator to each commit. The trailer is built from the email in [`CCR_SESSION_ACCOUNT_EMAIL`](/docs/en/self-hosted-environments-configuration) and omitted when that variable is unset. If your image already sets `core.hooksPath` and the runner doesn't use Anthropic-managed git (section: Use the Anthropic git proxy), the runner keeps your setting, skips installing these hooks, and prints a `[runner:git]` warning.

Commit signing requires git 2.34 or later; the runner checks at startup and exits with an error if your git is older. This flag doesn't configure push credentials, which you still provide in the image.

On a runner on v2.1.280 or later, commits you make from a `checkout` or `post-session` lifecycle hook are signed as the session too, without the `Co-authored-by:` trailer. [Git configuration inside lifecycle hooks](/docs/en/self-hosted-environments-configuration) describes the git settings the runner fixes inside those hooks.

> [!NOTE]
>
> With or without `--configure-git`, Claude Code instructs Claude to end its commit messages with a `Claude-Session: <url>` trailer. To turn off that trailer instruction, set [`attribution.sessionUrl`](/docs/en/settings-reference) to `false` in the runner host's [`~/.claude/settings.json`](/docs/en/self-hosted-environments-configuration), then restart the runner.

### Ship git config in your image

Git identity is required for any commit. Set it system-wide in your Dockerfile so the config applies regardless of which user the runner process runs as:

```dockerfile theme={null}
RUN git config --system user.name "Claude" && \
    git config --system user.email "noreply@anthropic.com"
```

Without an identity, `git commit` fails with `Please tell me who you are` and sessions can't make progress. You can use your own bot identity instead; the runner doesn't override these values.

Don't bake long-lived or broadly scoped push credentials into a shared runner image: a credential in the image is available to every session the image runs, whoever started it. Instead, have your [wrapper script](/docs/en/self-hosted-environments-configuration) exchange the session JWT with your own token service for a short-lived, least-scoped token [based on the session's creator](/docs/en/self-hosted-environments-configuration). Pair it with an ephemeral per-session container (section: Harden your deployment), which requires `--capacity 1`.

> [!NOTE]
>
> Behind a self-hosted Agent Proxy, a session JWT exchange needs a runner that [registers directly](/docs/en/self-hosted-agent-proxy-deploy).

If you must configure push credentials at the image level, for example for a read-only deploy key, scope them as tightly as your git host allows:

* An SSH deploy key limited to one repository with a `url.<base>.insteadOf` rewrite
* A `credential.helper` that returns a minimally scoped token
* `GIT_SSH_COMMAND` pointing at a narrowly scoped key

Whichever mechanism you configure must work without a prompt, because the runner's built-in clone and fetch disable the prompts that git, SSH, and Git Credential Manager would otherwise show:

* The runner sets `GIT_TERMINAL_PROMPT=0`, so git doesn't ask for a username or password.
* The runner runs SSH with `BatchMode=yes`, appended to your `GIT_SSH_COMMAND` if you set one, so SSH doesn't ask for a passphrase or host confirmation.
* The runner sets `GCM_INTERACTIVE=never`, so Git Credential Manager doesn't open a sign-in dialog. Before v2.1.229, repository preparation could hang on a Git Credential Manager prompt.
* The runner clears `core.askPass`, so if you use an askpass helper, set it through the `GIT_ASKPASS` environment variable instead.

If your git host rejects the credential, or you didn't configure one, the runner retries a few times and then fails repository preparation when the repository is the one the session pushes results to. For a repository the session only reads from, Troubleshooting covers when the runner skips it instead. The runner doesn't pass these settings into the session's environment.

Keep any program you name in `GIT_SSH_COMMAND` or `GIT_ASKPASS` where sessions can't write to it, the way the hardening checklist (section: Harden your deployment) asks for the hooks directory and the wrapper script. The same goes for any key or file on that program's command line. The runner's own git runs that program when it clones or fetches.

If checkout directories are owned by a different uid than the runner process, git refuses to operate on them; add `safe.directory`:

```dockerfile theme={null}
RUN git config --system --add safe.directory '*'
```

### Use the Anthropic git proxy

With the Anthropic git proxy, also called Anthropic-managed git, the runner image needs no SSH keys, credential helper, `.netrc`, or other git credentials for the session itself. Instead, the runner asks Anthropic to serve git for its sessions. For a user's session that Anthropic serves, the runner's clone and the session's own fetches and pushes go through Anthropic, which uses the GitHub OAuth token stored for the session's creator. How Anthropic serves git for a session covers bot and agent sessions.

A runner that reaches your git host with its own credentials doesn't need the git proxy, and its git works with any git host.

In exchange, the git proxy limits what the runner supports and changes what it needs:

* **github.com only**: Anthropic serves a session only when all of its repositories are on github.com, and the git proxy doesn't support GitHub Enterprise Server yet. On a runner with the git proxy, a session with a repository on another git host fails to start.
* **Credentials for the session's repositories only**: Anthropic supplies git credentials for the repositories that are part of the session, not for other repositories on the same git host. A private submodule, a dependency that your package manager fetches with git, or a plugin marketplace in another repository gets no credential from Anthropic. Ask the people who create sessions to [add every repository](/docs/en/web-quickstart) a session needs when they create it.

  Each run of a [cloud scheduled task](/docs/en/routines) is a session with the task's repositories, so ask each task's owner to [add every repository its runs need](/docs/en/routines).
* **Branch pushes only**: a push that deletes a branch fails, and so does a push to any other kind of ref, such as a tag. For which branches a push can update, see [GitHub proxy](/docs/en/cloud-environments).
* **Connected GitHub accounts**: ask each person who creates user sessions with a repository to [connect GitHub](/docs/en/web-quickstart). Without their own connection, those sessions don't start.
* **`--capacity 1`**: the git proxy requires one session per runner process, so run more replicas for parallelism. Turn the Anthropic git proxy on lists the requirements.
* **Replaced global git config**: the runner deletes and replaces the global git config of the user it runs as. Run it as a dedicated user or in a container.
* **Host credentials for host pushes**: the runner's [`--push-outcome-on-release`](/docs/en/self-hosted-environments-reference) push and any push your [`post-session` hook](/docs/en/self-hosted-environments-configuration) makes still use the runner host's own git credentials and its network path to `github.com`. Keep those credentials out of the global git config, and see Ship git config in your image for ways to supply them.
* **Per-session decision**: Anthropic decides for each session on the runner whether to serve its git, and a session it doesn't serve fails to start. When sessions fail to start on a runner with the git proxy covers the causes.

> [!WARNING]
>
> With `--use-anthropic-git-proxy` set, the runner deletes and replaces the global git config of the user it runs as, and keeps no backup. It does this at startup and before each session. A login or credential helper you kept there is lost. Settings that `--configure-git` (section: Let the runner configure git) writes survive. Run the runner as a dedicated user or in a container, never as your own user.
>
> The global git config is all three of `~/.gitconfig`, the file that `GIT_CONFIG_GLOBAL` names if you set it, and the whole `$XDG_CONFIG_HOME/git` directory, by default `~/.config/git`.

Keep git settings that aren't secret, such as identity and `safe.directory`, in the system git configuration.

#### Turn the Anthropic git proxy on

Before you start the runner with `--use-anthropic-git-proxy`, confirm that the runner host meets each of these requirements. The runner refuses to start when the capacity or git requirement is unmet:

* **Claude Code v2.1.267 or later**
* **`--capacity 1`, the default**: each runner process handles one session at a time, so run more replicas for parallelism.
* **Git 2.32 or later**: older git ignores the per-session git configuration that the runner sets up for the git proxy.

> [!WARNING]
>
> The Kubernetes and Docker Compose recipes on this page use `--capacity 4`. If you add `--use-anthropic-git-proxy` or `CLAUDE_RUNNER_USE_GIT_PROXY=1` to one of them without changing the capacity to `1`, the runner exits at startup every time your orchestrator restarts it. Set `--capacity 1` and run more replicas for parallelism. When the runner exits shows the line the runner prints.

To turn the git proxy on, add `--use-anthropic-git-proxy` to the runner's command, or set `CLAUDE_RUNNER_USE_GIT_PROXY=1` in the runner's environment. This command, run in a shell on the runner host, starts the [quickstart](/docs/en/self-hosted-environments-quickstart)'s runner with the git proxy on:

```bash theme={null}
claude self-hosted-runner --environment-secret-file '/etc/claude/environment-secret' --base-dir '<writable-dir>' --use-anthropic-git-proxy
```

At startup, the runner prints `Registering as opted in to Anthropic-managed git (--use-anthropic-git-proxy)`. Anthropic then decides for each session on that runner whether to serve its git. For each session it serves, the runner logs a `[runner:session]` line containing `governed git ACTIVE`. If a session fails to start instead, see When sessions fail to start on a runner with the git proxy.

#### How Anthropic serves git for a session

For a session that Anthropic serves, the runner's clone and the session's own fetches and pushes go through Anthropic, authenticated with the session's own short-lived token:

* **User sessions**: Anthropic uses the GitHub OAuth token stored for the session's creator.
* **Bot and agent sessions**: Anthropic uses your organization's GitHub App installation token.
* **URL rewrites**: `--git-host-rewrite` and `--git-ssh-rewrite` have no effect on a repository that the git proxy serves.

#### When sessions fail to start on a runner with the git proxy

On a runner started with `--use-anthropic-git-proxy`, a session fails to start when Anthropic doesn't serve its git. Look in the runner's log for a git error that names an `api.anthropic.com` address containing `/git_proxy/`.

For each session, a runner on Claude Code v2.1.267 or later also logs either a `[runner:session]` line containing `governed git ACTIVE` when Anthropic serves the session's git, or one `[runner:warn]` line containing `the server withheld Anthropic-managed git for this session` when it doesn't. Find the line you're seeing among these cases:

* **Neither `governed git ACTIVE` nor the `withheld` line**: if the runner is older than Claude Code v2.1.267, update the runner by following Pin the version.
* **The `withheld` line**: Anthropic didn't serve the session. A runner that worked with the git proxy before can fail this way with no change on your side.
  * **A repository isn't on github.com**: a session with even one repository on another git host, such as GitHub Enterprise Server, isn't served, including its github.com repositories. Turn the Anthropic git proxy off for that environment's runners.
  * **Every repository is on github.com**: report the failure to your Anthropic account team (section: Report an issue) with the session ID from the `withheld` line. Anthropic records the reason on its side.
* **A line containing `remote: access denied by the git proxy`**: a session that Anthropic serves can still be refused, for example when organization policy denies git access for the session, or the session isn't authorized for the repository. The runner's log then shows a line containing `remote: access denied by the git proxy`, and the rest of that line says why.
* **`GitHub authentication required`**: this appears when the session's creator has no working GitHub connection on claude.ai. The session's clone fails, and the git error contains `GitHub authentication required. Please reconnect your GitHub account.` Ask that person to connect or reconnect GitHub in their claude.ai settings.

After you fix the cause, restart the runners that failed the sessions, then have each creator send a message in their session or an Owner select **Retry**.

#### Turn the Anthropic git proxy off

If sessions in an environment use a repository on a git host other than github.com, such as GitHub Enterprise Server, turn `--use-anthropic-git-proxy` off for that environment's runners.

**1. Remove the flag**

Remove `--use-anthropic-git-proxy` from the runner's command. If you set `CLAUDE_RUNNER_USE_GIT_PROXY` in the runner's environment, such as a pod spec or a Compose file, remove it there. In a shell, unset it:

```bash theme={null}
unset CLAUDE_RUNNER_USE_GIT_PROXY
```

**2. Give the runner git credentials**

Provide credentials that work without a prompt for every git host the runners' sessions use, github.com included. Any credential that was in the runner user's global git config is gone, because the runner deleted that config while `--use-anthropic-git-proxy` was set. Ship credentials in your image (section: Ship git config in your image) or use a [`checkout` lifecycle hook](/docs/en/self-hosted-environments-configuration).

To keep credentials in the global git config instead, stop the runners (section: Shutdown timing) first, because a runner started with the flag rewrites it before each session. Then delete `$XDG_CONFIG_HOME/git`, by default `~/.config/git`, and replace `~/.gitconfig`, or the file that `GIT_CONFIG_GLOBAL` names, with your own.

**3. Open the network path**

Allow the runner to reach each git host the runners' sessions use on port 443 or 22. See the git host row in Network requirements.

**4. Restart the runners**

Restart the runners so that they register without the git proxy. Then start each failed session again.

#### GitHub API access without the GitHub CLI

If your runner image doesn't include the GitHub CLI, Claude Code can provide a built-in `gh`, so Claude can still open pull requests, comment, and read CI results. The built-in `gh` is for runners that use Anthropic-managed git. It supports one command, `gh api`, which calls GitHub's REST API. Requires Claude Code v2.1.287 or later in the runner image.

This command opens a pull request in place of `gh pr create`. The built-in `gh` fills in `{owner}` and `{repo}` for the current repository:

```bash theme={null}
gh api repos/{owner}/{repo}/pulls -f title='Fix' -f head='my-branch' -f base='main'
```

* **Credentials**: the built-in `gh` sends its REST requests through Anthropic-managed git, which supplies the GitHub credential on Anthropic's side, so the image needs no GitHub token for it
* **Which sessions get it**: Anthropic decides per session whether Anthropic-managed git serves the session's `gh`. When it does, the `[runner:session] governed git ACTIVE` line that the runner logs for the session shows `gh_path_shim=true`. When it doesn't, the session has no `gh`
* **`jq`**: install `jq` in the image if you want `--jq` to work
* **[`CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`](/docs/en/env-vars)**: if the session environment sets it, Claude Code doesn't provide the built-in `gh`, and the session has no `gh`

#### GitHub API access with the GitHub CLI

If your runner image includes the GitHub CLI for sessions to use, have your [wrapper script](/docs/en/self-hosted-environments-configuration) mint a short-lived, least-scoped `GH_TOKEN` per session for the session's creator. When `gh` is on the `PATH` that Claude Code starts with, the session has that `gh` and no built-in `gh` (section: GitHub API access without the GitHub CLI). With the token, that `gh` reaches GitHub with whatever access the token grants and outside Anthropic-managed git, so allow `api.github.com` (section: Network requirements).

With Anthropic-managed git, leave the GitHub CLI out of the image to use the built-in `gh` instead.

> [!NOTE]
>
> Behind a self-hosted Agent Proxy, a `GH_TOKEN` in the session doesn't give `gh` access to github.com. See [GitHub tokens and saved credentials behind the Agent Proxy](/docs/en/self-hosted-agent-proxy-deploy).

#### Trust a private certificate authority with Anthropic-managed git

This section applies if you set `GIT_SSL_CAINFO` or `GIT_SSL_NO_VERIFY` in the environment of a runner whose sessions use Anthropic-managed git. The handling it describes requires the runner to run Claude Code v2.1.283 or later.

When git on the runner must trust a private certificate authority (CA), such as the one a TLS-inspecting proxy signs with, the usual approaches work out as follows:

* **System certificate store**: install your CA in the runner host's system certificate store, and git trusts it without either variable.
* **`GIT_SSL_CAINFO`**: set it to a PEM file of your CAs, for example `GIT_SSL_CAINFO=/etc/ssl/corp-ca.pem`.
* **`GIT_SSL_NO_VERIFY`**: doesn't help behind a re-signing proxy. The runner's own clone through Anthropic-managed git checks certificates even when the variable is set, so that clone fails until git trusts your CA through one of the other two approaches.

For git connections that carry a session's token to Anthropic-managed git, the runner applies the two variables as follows. A [`command` hook](/docs/en/self-hosted-environments-configuration) starts with the session's environment, so it gets what git inside the session gets:

* **`GIT_SSL_CAINFO`**: what git checks Anthropic-managed git against depends on where git runs:
  * **Runner's own clone and fetches**: run without the variable and check Anthropic-managed git against a per-session certificate file the runner writes. The runner builds that file from the runner host's system CA bundle and the certificates in your file.
  * **Git inside the session**: gets `http.sslCAInfo` configuration naming your file in place of the variable, plus `http.<url>.sslCAInfo` entries that check Anthropic-managed git against the per-session file.
  * **`checkout` and `post-session` hooks**: inherit the variable unchanged.
* **`GIT_SSL_NO_VERIFY`**: which certificate checks stay off depends on where git runs:
  * **Runner's own clone and fetches**: run without the variable and check the certificate they're presented.
  * **Git inside the session**: gets `http.sslVerify=false` configuration in place of the variable, so checks stay off for other hosts. It also gets `http.<url>.sslVerify=true` entries that keep checks on for Anthropic-managed git.
  * **`checkout` and `post-session` hooks**: when the session has a repository on Anthropic-managed git, get `http.sslVerify=false` configuration in place of the variable. They also get `http.<url>.sslVerify=true` entries that keep checks on for Anthropic-managed git.

The per-session certificate file needs a system CA bundle at `/etc/ssl/certs/ca-certificates.crt` or `/etc/pki/tls/certs/ca-bundle.crt` on the runner host. It also needs a `GIT_SSL_CAINFO` file that the runner's user can read, that holds PEM `CERTIFICATE` blocks, and that is at most 1 MiB. When the runner can't build the per-session file, it logs a `[runner:warn]` line containing `did not build the certificate file` and the reason. Git then uses your file as it is for Anthropic-managed git. Fix what the line names.

For each session that uses Anthropic-managed git, the runner also logs a `[runner:warn]` line that begins `governed git: GIT_SSL_CAINFO is set` or `governed git: GIT_SSL_NO_VERIFY is set`. The line says what the runner did with that variable for its own git, for git inside the session, and for your lifecycle hooks. It ends with whether you need to change anything.

> [!NOTE]
>
> Behind a self-hosted Agent Proxy, the runner also needs to trust the proxy's CAs. See [Trust the CAs of a self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy-setup).

### Add github.com repositories to Claude Tag channel sessions

If Claude can't add a github.com repository to a Claude Tag channel session, make sure the channel has access to it, even when your runner can clone it. That access comes from settings on GitHub and in your Claude organization, not from your runner's git credentials.

**1. Install the Claude GitHub App**

Install the [Claude GitHub App](https://github.com/apps/claude) on the GitHub organization or account that owns the repository, and include that repository in the installation.

**2. Link the GitHub organization or account**

In [**Organization settings > Git providers**](https://claude.ai/admin-settings/source-control), link that organization or account to your Claude organization. An Owner of your Claude organization who also owns the GitHub organization can link it. See [Link your GitHub organization](https://claude.com/docs/claude-tag/admins/configure-github#link-your-github-organization).

**3. Grant the repository**

In [Claude Tag admin settings](https://claude.ai/admin-settings/claude-tag), grant the repository to the channel or to a wider scope that includes the channel: its Slack workspace or all of Slack. Someone with the Owner role or the Claude Tag Admin permission can grant it. A channel manager can also add it to their own channel if their GitHub account is an admin of the repository. See [Grant repository access](https://claude.com/docs/claude-tag/admins/configure-github#grant-repository-access).

Then start a new thread in the channel and [name the repository](https://claude.com/docs/claude-tag/admins/configure-github#how-granted-repositories-reach-a-session) in your first message.

If Claude still can't add the repository, see [If Claude can't reach a repository](https://claude.com/docs/claude-tag/admins/configure-github#if-claude-can%E2%80%99t-reach-a-repository) for where to check the GitHub link and the repository grant.

### Rewrite git URLs for private networks

Repository URLs arrive from the control plane as HTTPS, with the hostname of your git host; for GitHub Enterprise, that's the hostname you configured for the [GitHub Enterprise integration](/docs/en/github-enterprise-server) on claude.ai. Two repeatable flags rewrite those URLs before clone:

* `--git-host-rewrite <from>=<to>`: for split-horizon DNS, where Anthropic reaches your git host via an external hostname but runners must use an internal one
* `--git-ssh-rewrite <host>`: for git hosts that only accept SSH, or a runner host that has only an SSH key. For example, to clone github.com repositories over SSH, add `--git-ssh-rewrite github.com` to the runner command. The runner then rewrites `https://github.com/owner/repo` to `git@github.com:owner/repo`. SSH must connect without a prompt.

Host rewriting runs first, so list the internal hostname in `--git-ssh-rewrite` if you need both. For full control over checkout, use a [`checkout` lifecycle hook](/docs/en/self-hosted-environments-configuration).

To clone Bitbucket Cloud repositories over SSH, update the runner to v2.1.335 or later, then point it at `ssh.bitbucket.org`:

1. Add `--git-ssh-rewrite ssh.bitbucket.org` to the runner command. If you already pass `--git-ssh-rewrite bitbucket.org`, remove that flag.
2. Allow egress to `ssh.bitbucket.org` on port 22, and add its host key to the runner's `known_hosts` file.
3. If the runner's SSH config has a `Host bitbucket.org` block, copy its settings other than `HostName bitbucket.org` to a `Host ssh.bitbucket.org` block.

If you already pass `ssh.bitbucket.org` or `altssh.bitbucket.org` to a runner's `--git-ssh-rewrite` flag without `bitbucket.org`, update the runner and keep the flag as it is.

### Start a session on a repository outside GitHub

To run a session on a repository from a git host other than GitHub, start the session from your terminal, in a checkout of that repository. First check the runner's git credentials, network and git proxy, the repository's address, and your branch:

* **Git credentials and network**: supply credentials (section: Ship git config in your image) that work without a prompt for `https://<host>/<owner>/<name>`, the address the runner clones, and let the runner reach your git host, as Network requirements lists. For a git host that only accepts SSH, see `--git-ssh-rewrite` (section: Rewrite git URLs for private networks).
* **Git proxy**: if the environment's runners use the Anthropic git proxy, turn it off (section: Turn the Anthropic git proxy off).
* **Repository address**: check the checkout's `origin` remote. Its host must be a domain name such as `git.example.com` or an SSH alias for one, and its path must have the form `<owner>/<name>`. A nested path such as `group/subgroup/name` doesn't pass. An SSH alias requires Claude Code v2.1.329 or later.
* **Branch**: push the branch you're on to your git host, because the runner clones that branch.

In the checkout, signed in to claude.ai as [Authenticate from CI](/docs/en/self-hosted-environments-testing) describes, run `claude -p` with [`--environment`](/docs/en/self-hosted-environments-testing) and your environment's `ccpool_...` ID:

```bash theme={null}
claude -p "Fix the login bug" --environment ccpool_abc123 --output-format json
```

When the session is created, the command prints one line of JSON that starts with `{"ok":true`. If the `origin` remote doesn't fit, the command fails with `requires a git source, but no GitHub remote was detected`.

Review and merge on your git host the branches that sessions [push](/docs/en/self-hosted-environments-configuration).

## Build the runner image

Anthropic doesn't publish a pre-built runner image. Build your own around the `claude` binary, layering in whatever toolchain your repositories need: language runtimes, compilers, package managers, and [MCP](/docs/en/mcp) sidecars.

The recipes below use `--capacity 4`, so one container serves up to four concurrent sessions from the same locked owner. That doesn't provide the per-session container isolation in the hardening section (section: Harden your deployment): before connecting an environment to production systems, either run the recipes at `--capacity 1` with one container per session, or use [on-demand runners](/docs/en/self-hosted-environments-configuration), which also keep the environment secret off session-running hosts. If you add the Anthropic git proxy (section: Use the Anthropic git proxy) to one of these recipes, also change `--capacity` to `1`.

This Dockerfile is a minimal starting point. It installs `python3` because the [hooks Anthropic's control plane supplies](/docs/en/self-hosted-environments-configuration) to Claude Tag sessions, including the one that has Claude post its reply in Slack, run `python3`. Keep `python3` on `PATH` in any image that serves Claude Tag sessions:

```dockerfile theme={null}
FROM debian:bookworm-slim
ARG CLAUDE_CODE_VERSION
RUN apt-get update && apt-get install -y --no-install-recommends git curl ca-certificates openssh-client jq python3 \
 && rm -rf /var/lib/apt/lists/*
RUN curl -fsSL "https://downloads.claude.ai/claude-code-releases/${CLAUDE_CODE_VERSION:?set with --build-arg CLAUDE_CODE_VERSION}/linux-x64/claude" \
      -o /usr/local/bin/claude && chmod +x /usr/local/bin/claude
RUN git config --system user.name "Claude" \
 && git config --system user.email "noreply@anthropic.com" \
 && git config --system --add safe.directory '*'
ENTRYPOINT ["claude"]
```

Swap `linux-x64` for `linux-arm64` if your nodes are ARM, or for `linux-x64-musl` or `linux-arm64-musl` on a musl-based image such as Alpine; see [Alpine Linux setup](/docs/en/setup) for the extra packages musl images need. The URL is the standard Claude Code release location, so you can verify the downloaded binary against the release's signed manifest as described in [Binary integrity and code signing](/docs/en/setup). The runner requires Claude Code version 2.1.224 or later, or 2.1.229 or later to serve Claude Tag sessions. Build the image, then push it to your registry and reference it in the recipes below:

```bash theme={null}
# If your model needs a newer release, change stable to latest in the URL
docker build \
  --build-arg CLAUDE_CODE_VERSION="$(curl -fsSL https://downloads.claude.ai/claude-code-releases/stable)" \
  -t <your-registry>/claude-runner:latest .
```

The command substitution looks up the current `stable` release number and passes it as the build argument, so running the same command after a new stable release rebuilds the download layer with the newer binary. To pin a specific release for reproducible builds, pass the version number directly as `CLAUDE_CODE_VERSION`. Replace `stable` with `latest` in the lookup URL when you need a release newer than the stable channel, such as one a [newly launched model requires](/docs/en/model-config).

With a [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy), build with Claude Code v2.1.352 or later. For the [egress check script](/docs/en/self-hosted-agent-proxy-setup), also add the `iputils-ping` package.

## Size CPU and memory for sessions

Size a runner's container or host for the sessions it runs rather than for the runner process. The runner itself polls for work, prepares each session's checkout, runs your [lifecycle hooks](/docs/en/self-hosted-environments-configuration), and starts and supervises the session processes. The load comes from the sessions: each one is a Claude Code process plus whatever it starts, such as builds, test suites, package installs, and [MCP servers](/docs/en/mcp).

For one session, start with the following values, stated as Kubernetes requests and limits or your platform's equivalent, and treat them as a starting point rather than a requirement:

* **Memory**: a request and a limit of 4 GiB each, which meets the 4 GB minimum in Claude Code's [system requirements](/docs/en/setup). Keep the two equal so the scheduler accounts for the container's full memory. When the container reaches its memory limit, the kernel kills processes inside it, which can end a session mid-task.
* **CPU**: a request of 2 CPUs and a limit of 4 CPUs, so a session can burst above the request during builds. The kernel throttles a container at its CPU limit rather than killing processes in it, so sessions at the limit run slower but keep running.

In a Kubernetes container spec, set those starting values with the following `resources` block:

```yaml theme={null}
resources:
  requests:
    cpu: "2"
    memory: 4Gi
  limits:
    cpu: "4"
    memory: 4Gi
```

Builds and tests are usually the largest and most variable part of a session's load, so run a representative build of your repository, measure its peak CPU and memory, and raise any starting value that leaves no room for the Claude Code process on top of that peak.

The runner uses `--capacity` to cap how many sessions it runs at once. It doesn't divide CPU or memory between them, so the sessions on a runner share the container's CPU and memory. To keep one session's memory use from ending the others, run one session per runner with its own memory limit (section: Give each session its own memory limit).

* **One session per runner**: give each container one session's values. Use this sizing at `--capacity 1`, which the hardening section (section: Harden your deployment) recommends, and for [on-demand runners](/docs/en/self-hosted-environments-configuration), where you set the values on the workload your [`spawn-runner` hook](/docs/en/self-hosted-environments-configuration) submits, such as a Kubernetes Job's pod template.
* **Several sessions per runner**: at a `--capacity` above one, multiply one session's values by the capacity, because up to that many sessions can run in the container at the same time, idle ones included (section: Release idle sessions on a fixed fleet). The Kubernetes and Docker Compose recipes run `--capacity 4` with no CPU or memory limits, so add limits sized for the capacity you run.
* **Several runner containers on one host**: size the host for the sum of the runners' capacities, because each runner counts only its own sessions against `--capacity`:

  * **Memory**: multiply one session's memory by the sum, then add what the host's own processes use
  * **CPU**: multiply one session's CPU request by the sum. To let every session burst at once, multiply its CPU limit instead.

  Give each runner its own container. Use the same `--base-dir` path (section: Keep the base directory and capacity identical across runners) in each, on storage that no other runner's container mounts, so that each runner has its own working directory (section: Harden your deployment).

### Give each session its own memory limit

To stop one session from ending the others when memory runs out, run each runner at `--capacity 1` under its own memory limit, set to one session's memory:

* **In a container**: run one runner per container, and set the container's memory limit, such as `limits.memory` on Kubernetes, `--memory` on Docker, or `mem_limit` in a Compose file. Keep the sum of the containers' limits below the host's memory, because when the host itself runs out, the kernel can kill processes anywhere on the host.
* **Under systemd without a container**: set `MemoryMax` on the runner's unit, and run one runner per host, because runners that use the same `--base-dir` (section: Keep the base directory and capacity identical across runners) on one filesystem share the repositories cloned there. For example, at `--capacity 1` with no `checkout` hook, their sessions on one repository can work in the same checkout at once. To run several runners on one host, give each a container.

When a container or unit reaches its memory limit, the kernel kills processes only inside it. If you set `--capacity` above one, the sessions share one limit. When they reach it, the kernel doesn't choose by session which processes to kill, so one session's memory use can end the others.

On Kubernetes, you can't separate the sessions with either value of the kubelet's `singleProcessOOMKill` setting. You can't cap a session's total memory with a memory `ulimit` in your [wrapper script](/docs/en/self-hosted-environments-configuration) either. The kernel applies a value such as `ulimit -v` to each process separately.

### Leave room under process and thread limits

To size a process and thread limit, measure what one session needs and multiply it by the number of sessions that share the limit. When those sessions reach the limit, the kernel refuses new processes and threads, so commands, builds, and tests in any of them can fail. The refused call returns `EAGAIN`, whose standard message is `Resource temporarily unavailable`.

Suppose one session peaks at 300 processes and threads, and four sessions share the limit. Together they need 1,200, and with a limit of 2,400, you leave room for builds that need twice as much.

#### Where to set each limit

Each limit in this table counts threads as well as processes, and `pids.max` is the file that holds a cgroup's limit:

| Limit | Where you set it | What shares it |
| :- | :- | :- |
| `pids.max` on Kubernetes | `podPidsLimit` in the kubelet configuration of the nodes that run runners. You can't set it in a Pod spec. | The containers of one Pod |
| `pids.max` on Docker | `--pids-limit`, or `pids_limit` in a Compose file | One container |
| `pids.max` under systemd | `TasksMax` on the runner's unit | One unit |
| `ulimit -u` | The shell or service that starts the runner | Everything on the host that runs as the runner's user ID. Not enforced for root. |

When you don't set `TasksMax`, systemd applies `DefaultTasksMax`, which defaults to 15% of the lowest of `kernel.pid_max`, `kernel.threads-max`, and the root cgroup's `pids.max`.

#### Measure one session's peak

To get the numbers for your own runners, measure one session on its host, which on Kubernetes is the node:

**1. Start one runner alone**

Start one runner at `--capacity 1` with nothing else in its container or systemd unit, alone on its host and in its environment:

* **Its host**: use one that runs no other runner. You can then pick out its process in the next step.
* **Its environment**: make it the only runner there, for example in an environment you [create for the test](/docs/en/self-hosted-environments-quickstart). Sessions are routed to an environment and not to a runner.

Don't start a session yet, because you need the directory from the next step before the build starts.

**2. Find the runner's cgroup directory**

On the host, not inside the container, find the runner's process ID, for example with `ps`. Read `/proc/<pid>/cgroup` for that ID:

* **A line contains `:pids:`**: the host uses cgroup v1, and the directory is `/sys/fs/cgroup/pids` followed by the text after `:pids:`
* **The only line starts with `0::`**: the host uses cgroup v2, and the directory is `/sys/fs/cgroup` followed by the text after `0::`

**3. Run a representative build and record the peak**

Run one session through a representative build, and take the peak from the runner's cgroup directory:

* **The directory has `pids.peak`**: read the file after the build finishes
* **The directory has no `pids.peak`**: read `pids.current` once a second while the build runs, and keep the highest value. A peak between two reads goes unseen, so treat that value as a low estimate.

**4. Multiply by the sessions that share the limit**

* **One runner's Pod, container, or unit**: multiply the peak by the runner's `--capacity`
* **A limit that several runners share**: multiply the peak by the sum of their capacities

Then add the peak of anything else that shares the limit, such as another container in the Pod.

**5. Set the limit above the result**

With a higher limit, you leave room for heavier builds, and with a lower one, you stop a fork bomb sooner.

#### Check a `pids.max` limit

* **Check whether `pids.max` was reached**: search the host's kernel log, for example with `dmesg`, for a line that contains `cgroup: fork rejected by pids controller in` and a cgroup's path. The kernel logs it only the first time it refuses a process or thread in that cgroup, so search the whole log.
* **See the limit in force**: read `pids.max` in the runner's cgroup directory and in each directory above it. The lowest value is the limit in force, and `max` means no limit at that level.

## Kubernetes

The runner serves `GET /healthz` on port 8080 by default, configurable with `--health-port`. After startup, the endpoint returns `200` whenever the process is alive, so the probes below detect a dead process, not a stuck one. To catch a runner that stopped polling, alert on the `last_poll_age_seconds` series from [`/metrics`](/docs/en/self-hosted-environments-reference).

The Deployment below mounts the environment secret from a Kubernetes Secret, points the liveness and readiness probes at `/healthz`, and sets a 90-second termination grace period. See Shutdown timing for why the grace period matters.

The manifest sets no CPU or memory `resources` on the runner container. Add a block sized for the capacity you run, as Size CPU and memory for sessions describes.

```yaml theme={null}
apiVersion: apps/v1
kind: Deployment
metadata:
  name: claude-runner
  namespace: claude-runners
spec:
  replicas: 3
  selector:
    matchLabels:
      app: claude-runner
  template:
    metadata:
      labels:
        app: claude-runner
        app.kubernetes.io/part-of: claude-code-self-hosted-runner
    spec:
      terminationGracePeriodSeconds: 90
      containers:
        - name: runner
          image: <your-registry>/claude-runner:latest
          args:
            - self-hosted-runner
            - --environment-secret-file
            - /etc/claude/environment-secret
            - --capacity
            - "4"
            - --base-dir
            - /workspace
          volumeMounts:
            - name: environment-secret
              mountPath: /etc/claude
              readOnly: true
          ports:
            - name: health
              containerPort: 8080
          readinessProbe:
            httpGet:
              path: /healthz
              port: 8080
            initialDelaySeconds: 5
            periodSeconds: 10
          livenessProbe:
            httpGet:
              path: /healthz
              port: 8080
            initialDelaySeconds: 30
            periodSeconds: 30
      volumes:
        - name: environment-secret
          secret:
            secretName: claude-runner-environment-secret
```

> [!NOTE]
>
> If the pod's events show the liveness probe failing during startup, raise its `initialDelaySeconds` or add a `startupProbe`. Nothing answers on the health port until the runner has registered and finished its startup checks. With the settings above, Kubernetes restarts a runner that isn't serving within about 90 seconds.

The Deployment above lives in a `claude-runners` namespace. Create the namespace first:

```bash theme={null}
kubectl create namespace claude-runners
```

Create the backing Secret from a local file holding the value you copied in the admin UI's [**Copy environment key** step](/docs/en/self-hosted-environments-quickstart), so the secret never appears in your shell history. Run `(umask 077 && cat > ./environment-secret)`, paste the secret, press Enter, then Ctrl-D. Then create the Secret and delete the file:

```bash theme={null}
kubectl create secret generic claude-runner-environment-secret -n claude-runners --from-file=environment-secret=./environment-secret
```

## Docker Compose

The Compose service below restarts the runner whenever it exits, which covers both crashes and the normal exit after draining. A Docker restart policy restarts the same container with its writable layer intact, so the runner comes back on a reused filesystem rather than the fresh one the hardening posture (section: Harden your deployment) recommends; use this recipe for evaluation, and for production either recreate the container per run or use an orchestrator that does.

Docker waits longer before each restart of a container that keeps exiting, up to a ceiling, so a runner that can't start doesn't keep restarting in a tight loop under this recipe. When the runner exits describes what to check when that happens.

```yaml theme={null}
services:
  claude-runner:
    image: <your-registry>/claude-runner:latest
    command:
      - self-hosted-runner
      - --environment-secret-file
      - /run/secrets/environment-secret
      - --capacity
      - "4"
      - --base-dir
      - /workspace
    secrets:
      - environment-secret
    restart: always
    stop_grace_period: 90s

secrets:
  environment-secret:
    file: ./environment-secret
```

## Shutdown timing

> [!NOTE]
>
> These timings apply to runners. The `claude self-hosted-runner orchestrator` process has its own: see [Size `--shutdown-drain-sec` and the orchestrator's stop timeout](/docs/en/self-hosted-environments-configuration).

At startup, each runner logs how long it can need after `SIGTERM` to shut its sessions down cleanly, such as `This runner needs up to 80s` at default settings. Your stop timeout is how long your process supervisor waits after `SIGTERM` before it kills the runner. Set it to at least the logged time:

* **Kubernetes**: `terminationGracePeriodSeconds`. Kubernetes defaults to 30 seconds, so without this setting it can stop the pod before the runner finishes.
* **Docker Compose**: `stop_grace_period`

On `SIGTERM`, the runner stops accepting new sessions. It then begins a graceful shutdown, called a drain, unless you set `--defer-shutdown-max-min` (section: Defer the drain past the first signal) to delay it. The drain has three steps:

1. The runner waits up to [`--drain-wait-sec`](/docs/en/self-hosted-environments-reference) seconds, `0` by default, for turns still running to finish.
2. It terminates each session's process tree, including any command Claude was still running, but not a process still running after its shell command exited.
3. It runs the [`post-session` lifecycle hook](/docs/en/self-hosted-environments-configuration).

The logged time is the sum of these values:

* `--drain-wait-sec` for step 1, 0 seconds by default
* [`--session-stop-grace-sec`](/docs/en/self-hosted-environments-reference) for step 2, 5 seconds by default
* [`--post-session-hook-timeout-sec`](/docs/en/self-hosted-environments-reference) for step 3, 60 seconds by default
* A fixed 15 seconds of headroom
* 30 more seconds when [`--push-outcome-on-release`](/docs/en/self-hosted-environments-reference) is set

Allow more time if you set either of these flags:

* **With [`--retire-at`](/docs/en/self-hosted-environments-reference)**: leave enough time between the retire time and the time the host stops for typical turns to finish, plus the wait for background tasks that [Runner lifecycle](/docs/en/self-hosted-environments) describes, plus the logged time. Compute the retire time at each launch, for example `date +%s` plus the runner's intended lifetime.
* **With `--defer-shutdown-max-min` (section: Defer the drain past the first signal)**: the stop timeout must also cover the time before the drain starts. See Size the stop timeout.

### Let running turns finish before a restart

To let running turns finish before a rolling restart, set `--drain-wait-sec` and raise your stop timeout. With the default wait of `0`, a restart cuts off any turn that's still running, and the session resumes on another runner without its unpushed work (section: Resumed sessions lose unpushed work).

Choose the wait first, because the stop timeout has to cover it:

* **`--drain-wait-sec`**: about as long as the turns and background tasks you want to let finish. The wait ends early if they finish first.
* **Your stop timeout**: at least that wait plus 80 seconds at default settings. For example, with `--drain-wait-sec 120`, replace the `90` in the Kubernetes or Docker Compose recipe with `200`.

If you changed other shutdown settings (section: Shutdown timing), start one runner with your flags. Use at least the number in its startup line `This runner needs up to`, which includes the wait. With `--defer-shutdown-max-min` set, use the larger number (section: Size the stop timeout) that the runner prints next.

> [!WARNING]
>
> If the stop timeout runs out during the wait, your host kills the runner with work still running. Its sessions get no `post-session` hook. The runner also doesn't deregister, so the control plane can take a few minutes and sometimes longer to requeue them.

### Post a status message before a restart

Before a restart that will interrupt sessions, have an [Owner](/docs/en/cloud-environments) post a status message on the environment from the [**Cloud environments** admin page](https://claude.ai/admin-settings/cloud-environments). At [claude.ai/code](https://claude.ai/code), members see the message in their sessions in that environment. Have the Owner set an expiry with the post, or remove the message once the runners are back.

### Defer the drain past the first signal

Set [`--defer-shutdown-max-min <n>`](/docs/en/self-hosted-environments-reference) if you want a runner you're restarting to go on serving the sessions it holds for up to `n` minutes, instead of draining them on the first signal. On the first `SIGTERM` or `SIGINT`, the runner stops taking new work and goes on serving the sessions it holds. It keeps polling so that the control plane doesn't requeue those sessions. Requires Claude Code v2.1.238 or later.

#### What happens to the sessions the runner holds after the first signal

In the first two stages that follow the signal, the runner releases sessions, and a released session resumes on a fresh runner when its user sends their next message. Counting from the first signal, the runner moves through three stages:

* **For the first `n` minutes**: the runner serves its sessions normally and keeps enforcing `--startup-timeout-min` and `--kill-session-after-min`. If you also set [`--release-idle-session-min`](/docs/en/self-hosted-environments-reference), the runner releases any session whose user has been idle that long, unless you hold that session (section: Keep an idle session while its processes run). Without the flag, idle sessions stay on the runner.
* **When the `n` minutes run out**: the runner releases every session it still holds, idle or not. The runner waits for a mid-turn session's turn to end, and up to 60 seconds more for a turn's background tasks, before releasing that session.
* **When the post-release grace runs out**: the runner drains whatever sessions it still holds, and the control plane requeues each drained session to another runner right away. The post-release grace starts when the `n` minutes run out and is 75 seconds at defaults. If you set `--drain-wait-sec` above 60 seconds, the post-release grace is `--drain-wait-sec` plus 15 seconds instead.

At any stage, the runner exits 0 as soon as no sessions remain on it. To drain (section: Shutdown timing) immediately, send a second signal during the first two stages. Once a drain is under way, the next signal force-exits the runner.

#### Size the stop timeout

With `--defer-shutdown-max-min <n>` set, give your host's stop timeout at least the sum of the `n` minutes, the post-release grace, and the drain (section: Shutdown timing). With default settings the post-release grace is 75 seconds and the drain takes up to 80 seconds, so allow `n` minutes plus 155 seconds. The runner prints this sum at startup, after `Size the stop timeout to at least`.

If the stop timeout runs out before the runner finishes, the sessions it still holds miss their `post-session` hook. If you can't give the stop timeout that sum, leave `--defer-shutdown-max-min` unset so the runner drains on the first signal instead.

### What reaches a running post-session hook

The `post-session` hook and the Claude session child each run in their own POSIX process group, separate from the runner's, so stop mechanisms reach them differently:

* **A `SIGTERM` while the runner is already draining**: force-exits the runner immediately, skipping whatever remains of the drain. Without `--defer-shutdown-max-min` (section: Defer the drain past the first signal), that is the second `SIGTERM` the runner receives. Nothing signals a mid-run `post-session` hook, so on a bare host where an init process adopts orphans, it finishes on its own, but unsupervised: its timeout budget no longer applies, and a write to the closed log pipe can kill it with `SIGPIPE`, so a hook that needs to survive a forced exit there should redirect its own output to a file. In the container recipes on this page the runner is the container's PID 1 and its exit ends the container, and under systemd's default `KillMode=control-group` the cgroup-wide kill reaches the hook too, as the **Cgroup-wide kills** entry describes; in both, treat a forced exit as fatal to the hook and rely on the grace period instead.
* **Process-group-wide signals**, such as `kill -- -<pid>` in a wrapper script, shell job control, or a group-wide watchdog: reach the runner and a mid-`checkout`-hook subprocess, which stays group-attached deliberately, but not a mid-run `post-session` hook or the session child.
* **Cgroup-wide kills**, such as systemd's default `KillMode=control-group` or the `SIGKILL` Kubernetes delivers to the whole container when `terminationGracePeriodSeconds` expires: reach everything, including the hook. Process-group isolation doesn't protect against these, which is why the grace period must cover the whole drain.
* **The hook's own timeout**: when a hook exceeds `--post-session-hook-timeout-sec`, the runner sends `SIGTERM` to the hook's whole process group, then `SIGKILL` two seconds later, so a worker the hook forked, such as tar, rsync, or git, terminates with the wrapper shell instead of surviving as an orphan. The runner's supervision ends once the hook's stdio closes: a worker that redirected its own output to a file and outlives the `SIGTERM` stage is past the runner's reach.

When the drain starts, and again on a forced exit, the runner logs how many `post-session` hooks are still running, so you can tell a quiet drain from one that's mid-snapshot.

## Keep the base directory and capacity identical across runners

If a runner dies mid-session, the server requeues the session and another runner in the environment picks it up. That runner derives the checkout path from its own `--base-dir` and `--capacity`: `--capacity 1` checks out directly under `--base-dir`, and a `--capacity` above `1` uses per-session worktrees instead. When runners in the same environment use different values for either flag, the resumed session's working directory changes, and absolute paths the agent recorded earlier, in edits, tool calls, or its own notes, point at a location that no longer exists.

Use the same `--base-dir` and `--capacity` on every runner in an environment, and don't use a per-host value such as an instance ID or hostname. Pass both flags explicitly, as the Kubernetes and Docker Compose recipes do, so that neither value depends on a default.

The base directory defaults to `/workspace`, with the exception the [`--base-dir` reference row](/docs/en/self-hosted-environments-reference) records. The runner needs write access to it. At startup, before registering, the runner creates the directory and confirms it can write to it, and exits with `cannot create or write to base directory` when it can't. A runner started as root creates the default `/workspace` itself. For a non-root runner, create the directory and give the runner's user ownership before starting the runner, or point `--base-dir` at a directory that user already owns.

## Reuse a pre-warmed checkout

For large repositories, the clone can dominate session startup. To skip the cold clone, supply a clone yourself at the path where the runner keeps its own. With no [`checkout` hook](/docs/en/self-hosted-environments-configuration), the runner keeps one canonical clone per repository at `<base-dir>/<repo-owner>/<repo>` and reuses it across sessions:

* **At `--capacity 1`**: the runner fetches the requested ref, detaches `HEAD`, and resets hard to it, which is near-instant when little has changed.
* **At a `--capacity` above one**: the runner fetches into that clone, then checks out a separate worktree from it for each session. A pre-warmed clone saves the download but not the checkout.

Supply the clone in the image or on a persistent volume:

* **Clone in the image**: build the clone into your runner image at that path. Every fresh container then starts with the warm clone without reusing a disk.
* **Clone on a persistent volume**: on runners you pre-lock to one user's account with [`--lock-to-account`](/docs/en/self-hosted-environments-reference), point `--base-dir` at a persistent volume, so the disk only ever serves that account. A pre-locked runner never picks up Claude Tag channel sessions, so this option doesn't apply to runners that serve them.

To use a clone outside `--base-dir`, pass its real path to [`--repository-folder`](/docs/en/self-hosted-environments-reference) at `--capacity 1`, such as `--repository-folder acme/api=/volumes/warm/api`. The runner resets the clone's tracked files for each session. Give each runner its own copy, at the same path on every runner. Start each runner on a fresh copy, or pre-lock a fixed-fleet runner with `--lock-to-account`.

What the reuse path does and doesn't guarantee:

* **Clone depth**: build the clone without `--depth`, with or without `--single-branch`. The runner never passes `--depth` when it fetches into a clone with an `origin` remote, even if you set [`CLAUDE_RUNNER_FETCH_DEPTH`](/docs/en/self-hosted-environments-reference). With a full clone, each session downloads only the commits the clone lacks. With a shallow clone, a session on a branch that forked before the clone's oldest commit downloads that branch's whole history.
* **Untracked files persist**: at `--capacity 1`, when the runner keeps the clone, untracked files from the locked owner's earlier sessions remain in it after the reset.
* **Per-session directories persist too**: alongside the checkout, the runner creates entries such as these under `<base-dir>/_sessions/` for each session:

  * The session's Claude config directory, with a local copy of the conversation transcript
  * The session's uploaded files, when it has any
  * The session directory, with whatever Claude wrote in it and any leftover worktree or `checkout` hook checkout

  By default the runner leaves these in place when the session ends, so on a disk that outlives the runner process they accumulate. Every session runs as the runner's own user, so any later session that disk serves can read them. If you keep a persistent `--base-dir`, size the volume for that growth. The same applies to any setup that restarts the runner on the same filesystem, including the Docker Compose recipe.
* **With `--remove-session-state`, per-session directories don't persist**: start the runner with [`--remove-session-state`](/docs/en/self-hosted-environments-reference) to have it delete each session's per-session directories as the session ends. The deletion is best-effort: the directories stay when the runner is killed before its cleanup runs. The canonical clone and files a session wrote elsewhere on the host, such as the temporary directory, stay regardless.
* **With the git proxy, the reset becomes a checkout**: with `--use-anthropic-git-proxy` (section: Use the Anthropic git proxy), the runner sanitizes the clone's `.git/` before each session. It keeps the object store and shallow state, and deletes the index. Without the index, each session starts with a full working-tree checkout instead of a near-instant reset. The runner still fetches into the existing clone rather than cloning the repository again. Submodule pre-warms aren't supported under the proxy.
* **With the git proxy, a `reftable` pre-warm loses its refs**: when the runner sanitizes `.git/` before each session, it keeps `.git/refs/` and removes the `.git/reftable/` directory. A clone pre-warmed in git's `reftable` ref format loses its refs that way, so pre-warm the clone in git's `files` ref format instead.
* **Behind a self-hosted Agent Proxy, a runner that takes another session clones again**: this applies without `--use-anthropic-git-proxy`, at `--capacity 1` with `--drain-grace-sec` above its default of `0`. When the next session starts, the runner deletes an HTTPS clone in `--base-dir`, including untracked files and a clone that you supplied. It then clones again through the [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy).
  * Have sessions push their work before they end.
  * To keep your clone, move it outside `--base-dir` and pass its path to the runner's [`--repository-folder` flag](/docs/en/self-hosted-environments-reference).
* **Long clones time out**: if a clone or fetch takes over 30 minutes, the session fails to start.

### Confirm that the runner uses your clone

To confirm that the runner uses your clone, start it with [`--log-level debug`](/docs/en/self-hosted-environments-reference) and start a session on the repository. The runner logs `Prefetched repo found at` and the clone's path. If it logs `No prefetched repo, fresh init at` instead, it found no usable clone at the path in that line. Check that your clone is at that path, owned by the runner's user, with a remote named `origin`.

If the runner finds your clone and sessions still start slowly, check whether the clone is shallow.

## Prepare your runners for a Claude Code update

Before you update runners to Claude Code v2.1.345 or later, update one runner in a [test environment](/docs/en/self-hosted-environments-quickstart), and check that a session can commit, push, and resume. Make the changes that match your setup before you update the rest:

* **Company root certificates**: v2.1.347 checks them more strictly. If your test runner can't register, get the certificate reissued and replace the old copy.
* **Unsaved work**: save it in your `post-session` hook for [every exit reason](/docs/en/self-hosted-environments-configuration). If you use [`--push-outcome-on-release`](/docs/en/self-hosted-environments-reference), give each session a new disk.
* **Amazon Bedrock or Google Cloud settings**: delete them from the runner image's managed settings file unless you want sessions to bill your cloud account.
* **Hooks that block tool calls**: if you use [`--trust-workspace false`](/docs/en/self-hosted-environments-reference), which ignores a repository's hooks, add them to [managed settings](/docs/en/managed-settings). Use the runner image's file, and server-managed settings if you have them.
* **Wrapper scripts, for Claude Code or `git`**: pass on every argument you don't block on purpose, and every environment variable except your own secrets. If sessions use your own API key or an LLM gateway, keep your Claude Code wrapper's list of variables. Add `CLAUDE_CODE_IGNORE_PERSISTED_TRUST` and those that [v2.1.339](/docs/en/changelog) and [v2.1.341](/docs/en/changelog) name. Update any copy of Claude Code that it starts.

For other changes, such as to the sandbox, plugins, and permission rules, see the [changelog](/docs/en/changelog).

## Pin the version

Each session's child process runs the runner's own binary by default, and the runner turns off auto-update inside the sessions it spawns. With that default, every session runs the version you installed on the host or built into the image. A host-level update takes effect the next time the runner starts.

Choose which version your sessions run and when it changes:

* **Before you pin a version**: check that it supports every model that your sessions use, such as [v2.1.354 or later for the 5.6 models](/docs/en/model-config). If a model requires a newer version, the server rejects requests for it with [Claude Code does not support this model](/docs/en/errors), which names the minimum version.
* **To hold a fleet on one version**: build the image with a pinned version, or on a bare host [install a specific version](/docs/en/setup) and [disable auto-updates](/docs/en/setup)
* **To upgrade a fixed fleet**: read the [changelog](/docs/en/changelog) entries between your version and the one you're installing, then install the newer version or rebuild the image and restart the runners
* **To upgrade on-demand runners**: read the [changelog](/docs/en/changelog) entries between your version and the one you're installing, then change the image your [`spawn-runner` hook](/docs/en/self-hosted-environments-configuration) starts. Each new runner gets the new version. A runner that's already up, including a standby runner that [`--min-idle`](/docs/en/self-hosted-environments-reference) started, keeps its version until it exits. Don't restart it, because its work order is single-use.
* **If sessions start a different binary**: if you use [`--exec-path`](/docs/en/self-hosted-environments-reference) or a [`command` hook](/docs/en/self-hosted-environments-configuration) to start a Claude Code binary other than the runner's own, sessions run that binary's version. Update that binary when you update the runner.
* **Plugins**: plugin marketplaces don't auto-update either; set `FORCE_AUTOUPDATE_PLUGINS=1` in the runner's environment to let plugins auto-update while the binary stays pinned

### Update runners for auto mode

Auto mode's checks are moving from Claude Code to the server. Update runners before [February 16, 2027](/docs/en/auto-mode-classifier-billing). First try these steps on one runner in its own [test environment](/docs/en/self-hosted-environments-quickstart).

If you use [on-demand runners](/docs/en/self-hosted-environments-configuration), make these changes in the image and environment variables that your `spawn-runner` hook uses. Don't restart these runners. Wherever these steps say to restart, start a new session on a newly started runner instead.

1. **Check your gateway.** If you use a proxy or gateway, make sure it [passes auto mode's checks through](/docs/en/auto-mode-classifier-billing).
2. **Update Claude Code** to the latest version (section: Pin the version) (v2.1.345 at minimum), including on runners with server-side checks on.
3. **Remove settings that turn the checks off:**
   * `CLAUDE_CODE_AUTO_MODE_SERVER=0`
   * `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS=1`. If your gateway or cloud provider needs this, keep it and set `CLAUDE_CODE_AUTO_MODE_SERVER=1` in the runner's environment, or in managed settings if you set it there.

     If sessions call the Anthropic API directly or through `HTTPS_PROXY`, remove `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` once any proxy accepts [beta features](/docs/en/llm-gateway-protocol), because `CLAUDE_CODE_AUTO_MODE_SERVER=1` doesn't override it there.
4. **Copy connection settings from your repositories to your runners.** After the checks move to the server, auto mode can't use connection settings that come only from a repository's [Claude Code settings](/docs/en/settings). If yours set any of these and you trust them, set them on the runner too, where they apply to every repository:

   * **Amazon Bedrock or Google Cloud:** [follow this guide](/docs/en/self-hosted-environments-configuration).
   * **A proxy or certificates** (such as `HTTPS_PROXY` or `NODE_EXTRA_CA_CERTS`): add them to the runner's environment variables.

   Don't set a gateway address (`ANTHROPIC_BASE_URL`) on the runner, because the runner overwrites it.
5. **Check your [wrapper script](/docs/en/self-hosted-environments-configuration).** If it passes only certain environment variables to Claude Code, add `CLAUDE_CODE_AUTO_MODE_SERVER` and any you set in step 4.
6. **Restart the runner when it's idle,** and confirm that server-side checks are on. This test won't tell you if you missed step 4. If the runner logs `Claude Code started without`, follow its advice.

**Update your other runners** the same way. Before you restart them, have sessions push their work (section: Resumed sessions lose unpushed work).

**If sessions break,** have them push their work, undo these changes, and restart the runner when it's idle. This works only until February 16.

## Scale the fleet

Your orchestrator decides when to add or remove runners. Because of the [one-owner-per-runner lock](/docs/en/self-hosted-environments), the minimum replica count is the number of users and Claude Tag agents you expect to be active concurrently; `--capacity` controls parallelism within one owner's sessions, not across owners.

Two scaling approaches are available:

* **Fixed fleet**: run a static set of runner replicas and scale on the [Prometheus metrics](/docs/en/self-hosted-environments-reference) each runner serves
* **On-demand runners**: run the `claude self-hosted-runner orchestrator` subcommand, which polls Anthropic for sessions that are queued with no runner available and invokes your `spawn-runner` hook to boot one per session. See [On-demand runners](/docs/en/self-hosted-environments-configuration).

### Release idle sessions on a fixed fleet

If sessions stay queued on a fixed fleet while every runner is online, idle sessions may be the cause. By default, a session keeps its slot after its turn finishes, and its runner stays locked to that session's [owner](/docs/en/self-hosted-environments). Other owners' sessions can't use that runner's free slots. If your team's [cloud scheduled task](/docs/en/routines) starts a new session at each run, its idle sessions can fill every slot.

To check, read `claude_code_self_hosted_runner_session_idle_seconds` in each runner's [Prometheus metrics](/docs/en/self-hosted-environments-reference). Each session a runner holds has its own series: `0` while the session is busy, otherwise the seconds since it went idle. Choose the idle time you'd allow: longer than the pauses people take mid-task, and short enough that each run is released before the scheduled task's next one starts. Compare the series with it.

* **Series above that time, such as `1800` for 30 minutes**: idle sessions hold those slots, so set `--release-idle-session-min`
* **Every series below it**: no session has been idle that long. Add runners, or set [`--kill-session-after-min`](/docs/en/self-hosted-environments-reference) for sessions that never go idle.
* **A runner with no series**: no session holds it. See **Sessions stay queued** under Troubleshooting.
* **A runner whose metrics don't answer**: its process may have exited. See **An environment that looks healthy** under When the runner exits.

To release idle sessions, start every runner with [`--release-idle-session-min`](/docs/en/self-hosted-environments-reference) and that time in minutes, such as `--release-idle-session-min 30`. The runner then releases any session that stays idle that long, whether a scheduled task or a person started it, unless you hold it for processes it left running (section: Keep an idle session while its processes run).

* **Unpushed work**: a released session resumes at its next message, without the work it hadn't pushed. To keep its commits, see Resumed sessions lose unpushed work.
* **Runner exits**: a runner that releases its last session starts a normal exit (section: When the runner exits). Have your supervisor restart it on a fresh filesystem, as Harden your deployment describes.
* **Sessions that never go idle**: also set [`--kill-session-after-min`](/docs/en/self-hosted-environments-reference), because some sessions don't count as idle

### Keep an idle session while its processes run

To keep an idle session until processes it left on your host finish, such as `nohup` jobs, start the runner with [`--hold-idle-file`](/docs/en/self-hosted-environments-reference) and keep touching that file from the host. Requires Claude Code v2.1.311 or later.

These steps assume a non-root runner on a host. If your runner runs as `root`, its sessions can touch the file themselves, so run it as a dedicated user first.

**1. Create a directory for the file**

Create a local directory, such as `/var/lib/claude-hold`, with mode `755`, owned by a user other than the runner's, such as `root`. The runner and its sessions share one OS user, so check that this user can't write to the directory or its parent directories.

**2. Start the runner**

From your shell, start the runner with `--hold-idle-file`, `--release-idle-session-min`, and `--max-hold-min`. Point `--hold-idle-file` at a regular file in that directory. Replace `<writable-dir>` as the [quickstart](/docs/en/self-hosted-environments-quickstart) describes.

This example releases idle sessions after 30 minutes and releases a held session at most 4 hours after it went idle:

```bash theme={null}
claude self-hosted-runner \
  --environment-secret-file /etc/claude/environment-secret \
  --base-dir '<writable-dir>' \
  --release-idle-session-min 30 \
  --hold-idle-file /var/lib/claude-hold/hold-idle \
  --max-hold-min 240
```

Set [`--max-hold-min`](/docs/en/self-hosted-environments-reference), the cap on a hold, above `--release-idle-session-min`, or nothing is held.

**3. Touch the file while the processes run**

While the processes run, `touch` the file from the host as the directory's owner, more often than every three minutes. The first `touch` creates the file. For example, add this line to `root`'s crontab:

```text theme={null}
* * * * * pgrep -x nightly-build > /dev/null && touch /var/lib/claude-hold/hold-idle
```

The line runs once a minute and touches the file while any process named `nightly-build` runs, so a session that starts one stays held up to the cap. Replace the `pgrep` check with however your host finds what sessions left running.

The check must stop matching when they finish, or every idle session on that runner stays held until the cap.

**4. Confirm the hold**

While the processes run, check that the file's modification time stays under three minutes old.

When a session's idle time runs out, look for `idle release held` in the runner's log. If you don't see it, read `leftover-hold=` in the `watchdog config` line that the runner logs at startup, which shows the file and cap, or why nothing is held.

Three minutes after the last `touch`, the hold ends. Within about a minute more, the log shows `idle release no longer held` and the runner releases the session.

Even while the file keeps changing, a hold can end, in cases such as these:

* **Past the cap**: `--max-hold-min` runs out. To hold longer, raise it
* **Forced releases**: you set [`--retire-at`](/docs/en/self-hosted-environments-reference), [`--defer-shutdown-max-min`](/docs/en/self-hosted-environments-reference), or [`--kill-session-after-min`](/docs/en/self-hosted-environments-reference), and that limit arrives. To hold longer, set a later limit

## Known issues and limitations

The following are the limitations in this release, with workarounds where one exists.

### Connector traffic leaves your network

Anthropic calls connector tools from its own infrastructure rather than from your runner. Connector tools are the claude.ai connectors, such as GitHub, Slack, and Linear. When Claude uses a connector in a self-hosted session, that traffic goes through `api.anthropic.com` rather than originating inside your network boundary.

To keep a connector out of self-hosted sessions, filter it with the [`allowedMcpServers` and `deniedMcpServers` policy settings](/docs/en/managed-mcp). Claude Code applies these settings to the connectors Anthropic delivers as well as to the servers you seed from the runner host and the servers users add, so if you deploy an allowlist for other servers, Claude Code blocks delivered connectors too. To keep connectors available alongside a URL-based allowlist, add entries that match the Anthropic proxy paths for delivered connectors:

* `https://api.anthropic.com/v2/ccr-sessions/*`
* `https://api.anthropic.com/v1/code/sessions/*`
* `https://api.anthropic.com/v1/code/mcp/*`

If tool traffic must stay inside your network, run the equivalent tools as local MCP servers on the runner image instead. See [MCP servers](/docs/en/self-hosted-environments-configuration).

### Some sessions don't count as idle

While a session doesn't count as idle, it keeps its slot past the `--release-idle-session-min` limit, so also set `--kill-session-after-min`.

A session counts as idle after its turn ends or while its turn waits on its user, but not in cases such as these:

* Its turn has ended and it isn't waiting on its user, but a background task keeps running
* Its turn waits on an approval that a non-MCP tool requests while that tool runs
* Its turn waits on an MCP server's [`elicitation/create` request](/docs/en/mcp)

`--kill-session-after-min` is a backstop for runaway sessions. On a runner on v2.1.260 or later, a session that reaches the limit isn't terminated outright. The runner gives it a grace window, 15 minutes by default, which you can change with [`SELF_HOSTED_RUNNER_MAX_LIFETIME_GRACE_MS`](/docs/en/self-hosted-environments-reference):

* If the session is waiting on its user, the runner releases it. If its turn has ended and it holds only background tasks, the runner waits up to 60 seconds for those tasks to finish and then releases it. The session resumes when its user sends their next message.
* If a turn is still running, the runner waits for the turn to finish, or for the session to next wait on its user, and then releases it.
* If the session is still on the runner when the grace window ends, the runner terminates it, and any running turn's work is lost. For example, a session can stay on the runner until then if its turn waits on an approval that a non-MCP tool requests while that tool runs. A session can also stay there while its turn waits on an MCP server's `elicitation/create` request.

A released session resumes from a fresh clone, so work it hadn't pushed is gone either way; see Resumed sessions lose unpushed work. Before v2.1.260, the runner terminated every session at the limit, after waiting at most the grace window for a running turn to finish.

Set the flag above your longest expected session, such as `--kill-session-after-min 480` for 8 hours. To free slots from conversations that go idle, use `--release-idle-session-min` instead.

### Resumed sessions lose unpushed work

A session that resumes on a fresh runner loses the work it hadn't pushed, because that runner clones the repository again from its starting branch.

To keep committed work, set [`--push-outcome-on-release`](/docs/en/self-hosted-environments-reference) on every runner in the environment. A runner with the flag makes a best-effort push of the session's outcome branches before it releases, and the resumed session starts from those commits. A runner without it resumes the session from its starting branch. The push uses the runner host's own git credentials, including on a runner that uses Anthropic-managed git (section: Use the Anthropic git proxy).

> [!WARNING]
>
> Before you set the flag, restrict who can push to `claude/*` refs on the source remote. On resume, the runner fetches the previously pushed branch without verifying who pushed it.
>
> Behind a self-hosted Agent Proxy, see [Git and GitHub limits behind a self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy-deploy) first.

Even with the flag set, save this work another way:

* **Uncommitted changes**: these are still lost. See [Prompt sessions to push their work](/docs/en/self-hosted-environments-configuration).
* **Repositories checked out via a [`checkout` lifecycle hook](/docs/en/self-hosted-environments-configuration)**: these aren't pushed. Snapshot them from the [`post-session` hook](/docs/en/self-hosted-environments-configuration).
* **Commits in a session that someone archives or deletes, or whose runner they release from the session's menu**: don't count on the flag's push. To save them, push `HEAD` to a rescue branch from a [`post-session` hook](/docs/en/self-hosted-environments-configuration). The example there pushes only after a snapshot commit, so make yours push even when nothing is uncommitted.

### Additional limitations

* **A command cut off by a lost runner can run again**: when the session resumes on another runner, Claude sees the interrupted tool call with a result saying its outcome is unknown.
* **A repository added mid-session can fail to clone**: Claude clones it with `git clone` over HTTPS. On a runner without `--use-anthropic-git-proxy` (section: Use the Anthropic git proxy), the clone fails with a git authentication error if nothing on the host can read the repository. Where you can, select every repository the session needs when you create it.
  * **When the session resumes**: a [`checkout` hook](/docs/en/self-hosted-environments-configuration) runs for the added repository too, with [`CLAUDE_RUNNER_REPO_REF`](/docs/en/self-hosted-environments-configuration) empty, so make your hook handle that.
* **Some connectors don't appear in self-hosted sessions**: a connector you haven't yet connected in claude.ai Settings isn't listed in a self-hosted session. Connect it in Settings first. Start a fresh session to pick up a newly added connector.

### Report an issue

For issues with self-hosted environments, contact your Anthropic account team.

## Troubleshooting

For guided diagnosis, run the doctor subcommand on the runner host. The doctor subcommand starts an interactive Claude Code session with the runner's logs and state attached. Sign in with `claude auth login` on that host first so the session can query your environment, its runners, and its queued sessions. Without that sign-in, for example when the host authenticates with an API key, it's limited to the local health endpoint, metrics, and the runner's log, and it reads the log only if you started the runner with `--log-file`.

```bash theme={null}
claude self-hosted-runner doctor
```

Common issues:

* **Runner doesn't appear in the environment**: confirm the host can reach `api.anthropic.com` over HTTPS and the environment secret is current. The runner logs `[runner:fatal]` with the rejection reason on auth failure.
* **Runner exits at startup with `cannot create or write to base directory`**: the runner can't create or write to `--base-dir`, which defaults to `/workspace`. Fix the directory's ownership or point `--base-dir` at a writable path, as described in Keep the base directory and capacity identical across runners. If the runner instead logs `[runner:fatal]` saying the base directory check timed out, the directory is on a hung NFS or CSI mount. Check mount health rather than permissions. The runner prints both of these startup failures to stderr before it opens `--log-file`, so look for them in the terminal or your platform's container logs rather than the log file. Before v2.1.225, the runner didn't check the base directory at startup, and this misconfiguration failed sessions after pickup instead.
* **Runner exits at startup with `RegisterRunner failed:` and a TLS certificate error**: the error can be `self signed certificate in certificate chain`, for example. The runner doesn't trust the certificate authority (CA) behind the certificate it received, as happens behind a TLS-inspecting proxy. Set [`NODE_EXTRA_CA_CERTS`](/docs/en/network-config) in the runner's environment to a PEM file with the proxy's root CA.

  You don't set it again for sessions, which inherit it. Git doesn't read it: for clones through that proxy, set `GIT_SSL_CAINFO` (section: Trust a private certificate authority with Anthropic-managed git) too.
* **Your start script prints a write error containing `Resource temporarily unavailable` and exits**: your script shares its stdout or stderr with the `claude self-hosted-runner` or [orchestrator](/docs/en/self-hosted-environments-configuration) process it starts, which has switched that shared pipe or socket to non-blocking mode. When the pipe is full, a write from your script fails with this operating-system error instead of waiting, and under `set -e` the script exits.

  To stop the error, send the runner's or orchestrator's output to a file that your script's user can create. Append `>> "$HOME/claude-runner.log" 2>&1` to the command that starts it, ahead of any `&` that backgrounds it, and replace `<writable-dir>` as the [quickstart](/docs/en/self-hosted-environments-quickstart) describes:

  ```bash theme={null}
  claude self-hosted-runner --environment-secret-file /etc/claude/environment-secret --base-dir '<writable-dir>' >> "$HOME/claude-runner.log" 2>&1
  ```

  Your script's own output still goes where it went before, while what the runner writes to stdout and stderr, its startup errors included, goes to that file. Use this shell redirect rather than [`--log-file`](/docs/en/self-hosted-environments-reference) alone, which mirrors the log to a file while the runner keeps writing to stdout and stderr. If you already pass `--log-file`, keep it as well, because the redirect doesn't change what that file receives.
* **Orchestrator logs `poll failed:` with a TLS certificate error and keeps retrying**: the orchestrator doesn't trust the CA behind the certificate it received, as happens behind a TLS-inspecting proxy. Set [`NODE_EXTRA_CA_CERTS`](/docs/en/network-config) in the orchestrator's environment to a PEM file with the proxy's root CA. Set it for the runners your `spawn-runner` hook starts too.

  For example, a line can end `poll failed: self signed certificate in certificate chain — retrying in 1s`, with the TLS library's words between the colon and the dash. To confirm the fix, check that `connected` is `true` in the orchestrator's [`/healthz`](/docs/en/self-hosted-environments-reference) body.
* **Sessions stay queued**: every online runner may be locked to a different owner. Check each runner's `claude_code_self_hosted_runner_locked_account` [metric](/docs/en/self-hosted-environments-reference) or the `locked_account` field of its `[runner:health]` log line to see who holds it. Both show the owner's email only after the runner has been issued a session token carrying an `act.email` claim, which a Claude Tag agent's sessions never do. Without the claim, the runner emits no `locked_account` series and logs `locked_account=yes`, which tells you the runner is locked but not to which owner. Add replicas, or wait for an existing runner to drain and restart. If the environment uses on-demand runners, check the orchestrator instead; see [On-demand runners](/docs/en/self-hosted-environments-configuration).
* **Sessions fail immediately after pickup**: open the session in claude.ai/code to see the error. If the error shows that git couldn't authenticate, check the runner's git credentials (section: Configure git). On a runner started with `--use-anthropic-git-proxy`, see When sessions fail to start on a runner with the git proxy.

  An unwritable base directory stops the runner at startup instead of failing sessions. See the **Runner exits at startup with `cannot create or write to base directory`** entry in this list.
* **A session is picked up, but Claude never answers its first message**: if your runners reach `api.anthropic.com` through a proxy, configure it to pass the session's `/worker/events/stream` response through as it arrives. Raising the runner's timeouts doesn't help. To confirm the cause in the runner's log, see A session is picked up, but Claude never answers its first message.
* **Sessions fail to start on a runner that set `--use-anthropic-git-proxy`**: look in the runner's log for `access denied by the git proxy`, or for a git error that names an `api.anthropic.com` address containing `/git_proxy/`. To tell whether Anthropic served the session and fix the cause, see When sessions fail to start on a runner with the git proxy.
* **Sessions can't reach the network through an authenticating egress proxy**: when the source you set with `--proxy-authorization-command` or `--proxy-authorization-file` (section: Authenticate to an egress proxy) fails, times out after 30 seconds, or yields an empty value, the runner answers that connection `502 Bad Gateway` and logs why. The runner redacts the command's stderr in that log and never logs the header value. With `--proxy-authorization-command`, run the command yourself on the host to confirm it prints the whole header value on stdout. If the runner instead exits at startup with `could not start the proxy-authorization listener`, it couldn't open its loopback listener.
* **Runner logs `Poll failed` lines containing `rejecting the malformed poll response`**: the runner received a work-poll response whose body isn't the queue's expected JSON. One cause is an intercepting proxy or a captive portal answering with its own page. If the runner connects through a proxy, configure the proxy to pass responses from `api.anthropic.com` through unaltered.

  The runner rejects the malformed response, counts it under the `transport` kind of the `claude_code_self_hosted_runner_poll_errors_total` [metric](/docs/en/self-hosted-environments-reference), and retries on the failed-poll schedule described in [Session lifecycle](/docs/en/self-hosted-environments). The runner keeps serving its live sessions. Before v2.1.246, the runner read such a response as an empty work queue, which could end its live sessions or make it exit.
* **A session fails with `couldn't be found in the remote repository` or `couldn't find remote ref`**: look for the branch on your git host. Search for exactly the name in the message.

  The session's error includes `Retrying will fail the same way until you fix the missing branch described below.` When the error names the branch, the text under `Last output before exit:` reads:

  ```text theme={null}
  The branch '<ref>' couldn't be found in the remote repository <repo>. If it was never pushed, push it. If it was deleted after a merge, restore it from its pull request. Then send a new message, or start a new session from a branch that has been pushed. (couldn't find remote ref)
  ```

  * **The branch isn't on the host**: push it if it was never pushed, or restore it from its pull request if it was deleted after a merge.
  * **The branch exists and you don't administer the runner**: send the runner's administrator the full message and tell them the branch exists.
  * **The branch exists and the runner has a `checkout` hook**: a git command in your hook can print `couldn't find remote ref` to stderr before the hook exits non-zero. Find that command, and correct the ref it asks for or the remote it fetches from. The runner passes your hook the revision the session asked for as [`CLAUDE_RUNNER_REPO_REF`](/docs/en/self-hosted-environments-configuration).
  * **The branch exists and the runner has no `checkout` hook**: the runner fetches the branch itself. If a `--git-host-rewrite` (section: Rewrite git URLs for private networks) applies to the repository, confirm that the host it rewrites to has the branch under the same name, and push the branch there if it doesn't.
  * **The branch exists and the runner is older than v2.1.301**: upgrade the runner as described in Pin the version, so that a different failure shows its own error. Before v2.1.301, other failures with `couldn't find remote ref` in their error output were also reported as a deleted branch.

  Once the runner is upgraded or the cause is fixed, send the session a new message, or start a new session from a branch that has been pushed. If none of these checks finds the cause, report an issue. Before v2.1.314, the message said the branch `no longer exists on the remote`. Follow the same checks for that message.

  For the source the session pushes results to, a deleted branch fails the session. For a git source the session only reads from, the runner skips that source and continues on the remaining ones. The runner fails the session when skipping would leave it with no repository at all. Before v2.1.228, such a session started in an empty directory.
* **Claude Tag sometimes doesn't post its reply in Slack**: the reply reminder is a [hook the control plane supplies](/docs/en/self-hosted-environments-configuration). Confirm the runner is Claude Code v2.1.229 or later with `claude --version`, since older runners ignore supplied hooks; confirm `python3 --version` succeeds inside the runner image, since the hooks run `python3`; and confirm no settings file turns hooks off, whether `disableAllHooks` in `managed-settings.json`, the runner user's `~/.claude/settings.json`, or the repository's `.claude/settings.json` or `.claude/settings.local.json`, or `allowManagedHooksOnly` or a [`strictPluginOnlyCustomization`](/docs/en/settings-reference) that covers hooks in managed settings.
* **A session starts without one of its repositories**: on a runner with no [`checkout` hook](/docs/en/self-hosted-environments-configuration), the git host can refuse the runner's access check for a repository the session only reads from. The runner then skips that repository, logs a `[runner:warn] could not access context source` line naming the refusal, and starts the session on the remaining ones.

  With its own git credentials, the runner can skip a repository when the host answers that the repository wasn't found, git finds no credentials for the host, or authentication fails.

  With `--use-anthropic-git-proxy` (section: Use the Anthropic git proxy), when the git proxy refuses a repository with `access denied by the git proxy`, the runner skips it. The log line then says `blocked by the git proxy`. For the causes to check, see the `remote: access denied by the git proxy` case in When sessions fail to start on a runner with the git proxy.

  A network failure, a timeout, or any other HTTP `403` still fails the session start, as does a refusal for a repository the session pushes results to. The runner still fails a session that skipping would leave with no repository at all.

  The access check runs again each time the session starts on a runner, so once the runner's git identity has read access, the next start clones the repository. Before v2.1.274, each of these refusals failed the session start.
* **The log shows `could not read context source`**: this line, unlike `could not access context source`, means the git host kept answering HTTP `429`, or a wrapper you installed as `git` kept exiting `75`. The runner skipped that repository. To retry, start a new session. The runner also tries the repository again each time this session starts on a runner.

  With no `checkout` hook, the runner can skip a repository the session only reads from, unless it's first among the session's repositories. Before v2.1.311, the session start failed.
* **A session fails to start with `This runner couldn't read`**: the runner asked the git host for a repository with its git credentials (section: Configure git) and got a not-found answer. The repository doesn't exist, or those credentials can't reach the repository.
  * **If you administer the runner**: give its git credentials read access to the repository, then start a new session.
  * **If you started the session**: if the repository doesn't exist, start a new session with the right repository. If the runner can't reach the repository, ask the runner's administrator to grant access, then start a new session.
* **A session fails to start with `This runner couldn’t use a folder on its machine`**: check the `[runner:error]` lines in the runner's log. If the folder is a link to your clone, name the clone with `--repository-folder` (section: Reuse a pre-warmed checkout).
* **Sessions take minutes to start or resume**: one cause is a fresh clone. On a fleet that starts each runner on an empty disk, with no [`checkout` hook](/docs/en/self-hosted-environments-configuration), the runner clones the session's repositories afresh before it starts Claude Code. A session that resumes on an empty disk waits for the same clone again.

  To skip the fresh clone, supply a pre-warmed checkout (section: Reuse a pre-warmed checkout). If you already supply one, confirm that the runner uses it (section: Confirm that the runner uses your clone). Where the runner makes the clone itself and exits after one session, lower [`CLAUDE_RUNNER_FETCH_DEPTH`](/docs/en/self-hosted-environments-reference) from its default of 50 commits to fetch less history.

  If you use a hook, it runs in place of the runner's clone, so look at what your hook does instead. Watch the `claude_code_self_hosted_runner_session_init_duration_seconds` [metric](/docs/en/self-hosted-environments-reference) to see how long starts take.
* **Turns fail with a 401**: when a turn ends with a 401 or 403 from the Anthropic API, the runner fetches a fresh [`CLAUDE_CODE_OAUTH_TOKEN`](/docs/en/self-hosted-environments-configuration) from Anthropic and passes it to the session. The failed turn isn't retried. This token is short-lived, and the runner rotates it over the session's stdin.

  When a fetch fails, the runner logs an `inference_token refresh failed` line that says when it will retry, and it keeps retrying for as long as the session runs.

  If every call starts failing about 30 minutes into a session, a wrapper script has likely severed the session's stdin, so token rotations can't reach it. To check for severed stdin, search the runner's log for `WARNING:` lines that contain `NOT delivered` or `reports that its stdin has closed`. Requires Claude Code v2.1.352 or later on the runner and in the session. See [Keep stdin and file descriptor 3 attached](/docs/en/self-hosted-environments-configuration).

  Before v2.1.274, the runner stopped retrying a failed fetch after a few attempts and waited for the next scheduled one. A failed turn didn't trigger a fetch, so every turn failed with a 401 until the next scheduled fetch.
* **A session shows `The server has refused to renew this session's access to the model`**: the session's [`CLAUDE_CODE_OAUTH_TOKEN`](/docs/en/self-hosted-environments-configuration) has expired, and the runner has received HTTP 400 in answer to its requests for a new token. The runner logs `the server has refused to renew the inference_token`. Turns in that session fail. The runner keeps requesting a new token for as long as the session's process runs:

  * **A request succeeds**: a session that showed the warning then shows `The server renewed this session's access to the model`
  * **Turns keep failing**: the process eventually exits, and the session shows a failure such as `The session process exited with code 1`

  To keep working without waiting for a new token, start a new session. If a new session fails too, check whether a proxy or gateway of yours gave the HTTP 400 answer. If none did, contact your Anthropic account team (section: Report an issue) with the first session's ID.
* **A turn fails in claude.ai/code with `This model needs a newer version of Claude Code`**: the Claude Code version that your runners start sessions with is older than the session's model requires, so the API [rejects the request](/docs/en/errors). Upgrade the runners to the version that the message asks for, or a later one, as described in Pin the version. Until then, developers can pick a different model in the session.
* **Pod is killed mid-drain**: raise `terminationGracePeriodSeconds` to at least the value the runner logs at startup. See Shutdown timing.
* **A session fails with `Out of memory. The kernel killed`**: give the runner more memory. See Size CPU and memory for sessions.
* **A session fails with `No error output reached the runner`**: if the runner's log shows `child debug log preserved at` for that session, read the file at the path on that line. If you use a wrapper script or [`command` hook](/docs/en/self-hosted-environments-configuration), [keep its stderr attached](/docs/en/self-hosted-environments-configuration) so you see the error output the next time a session fails.
* **Runner logs a `[runner:log]` line ending `was paused or too slow`**: the runner kept running and needs no restart. Until the stdout or stderr stream named in the line was read again, the runner discarded all but that stream's newest 256 KiB of lines. If you passed [`--log-file`](/docs/en/self-hosted-environments-reference), look there for the discarded lines.
* **Runner logs `Nobody can read this process's stdout anymore`**: whatever read the runner's stdout is gone, so the runner stops writing there for the rest of its run and keeps running. While stderr is still open, this line and the runner's later status lines, `[runner:fatal]` lines included, go to stderr, so read them there.

Once logging is initialized, the runner writes its lifecycle log, including `[runner:fatal]` lines, to stdout, and debug output to stderr, all as plain-text lines rather than JSON. The base directory failures described in the troubleshooting entries above print to stderr before that point. Capture both streams with `--log-file`, which also lets `self-hosted-runner doctor` tail them, or with your platform's log collection.

Each session's child process writes a separate debug log. On failure the runner surfaces the log's tail alongside the session in claude.ai/code. Unless you started the runner with [`--remove-session-state`](/docs/en/self-hosted-environments-reference), it also keeps a failed session's log on disk and prints its path in the runner log.

### When the runner exits

Don't restart an [on-demand runner](/docs/en/self-hosted-environments-configuration), because its work order is single-use. A runner that exits right after it starts needs different handling from one that exits for any other reason.

* **A normal exit**: the runner finished its sessions and drained, reached its retire time, or was told to stop. Restart it so the environment has capacity again. [Runner lifecycle](/docs/en/self-hosted-environments) describes these exits.
* **A failed start**: the runner can't start with the configuration or host it was given, so it exits seconds after it starts, and it exits the same way every time you restart it. Restarting it faster doesn't help. Someone needs to read its output and fix the cause.
* **Lost contact**: a runner that can't reach Anthropic for longer than its [lease](/docs/en/self-hosted-environments), for example while its host sleeps, can be removed from the environment. When a removed runner reconnects, it exits. Its log can show a `[runner:fatal]` line that contains `runner record gone server-side` or, after a longer outage, [`poll auth failed`](/docs/en/self-hosted-environments-quickstart). The runner doesn't register again by itself, so restart it.

Configure your supervisor to restart the runner whenever it exits, to wait longer between restarts when the runner keeps exiting right after it starts, and to tell someone when that keeps happening.

For production, have your supervisor restart the runner on a fresh disk, in a new container or VM, as Harden your deployment recommends.

#### Recognize a failed start

When the runner can't start, it prints a line that says why, and then it exits. For most causes the line contains `[runner:fatal]`. For some causes the line begins with `error:` instead, including when the runner can't parse its flags, can't read the environment secret, or can't create or write to the base directory. The next line then points to `--help`.

Most log lines start with a timestamp and `[self-hosted-runner]`, which the sample below leaves out. For example, a runner started with the Anthropic git proxy and a capacity above one prints a line like this one:

```text theme={null}
[runner:fatal] --use-anthropic-git-proxy requires --capacity 1 (the proxy URL is per-session and linked worktrees share origin). Omit --use-anthropic-git-proxy or set --capacity 1.
```

Look for the line in the runner's standard output and standard error, in your platform's container logs, or in the file you set with [`--log-file`](/docs/en/self-hosted-environments-reference). The runner prints an `error:` line before it opens the log file, so look for it in the terminal or your container logs, as Troubleshooting notes.

These also help when you read a failed start:

* **No line at all**: a runner that the host kills prints neither. If the output ends with no `[runner:fatal]` line and no `error:` line, check whether the host or your orchestrator stopped the process, for example for exceeding a memory limit.
* **The exit code**: the runner doesn't set aside an exit code for errors that repeat on every start. It exits with the same code for a configuration error, such as an unsupported combination of flags, and for a failure that can clear by itself, such as the API staying unreachable through the runner's own retries. Base the decision to wait longer on how soon the runner exited, and read the runner's output to learn why.
* **An environment that looks healthy**: some startup steps run after the runner registers with your environment, such as `--configure-git` (section: Let the runner configure git) and the Anthropic git proxy's credential setup. If one of those steps fails, the environment can go on listing that runner for a few minutes after the process has exited, and the **Cloud environments** page can read **Healthy** while no runner is picking up work. If sessions stay queued in an environment that looks healthy, check whether your supervisor is restarting the runner.

#### Restart with a wait that grows

When a runner keeps exiting right after it starts, have your supervisor wait longer before each restart:

* **Kubernetes**: the kubelet does this by default for the Deployment (section: Kubernetes) on this page, and the wait grows on each restart up to a ceiling.

  The kubelet applies the same wait after a normal exit when the container ran only briefly. A runner that drains often can therefore show the `CrashLoopBackOff` status too, so read the output before you conclude that the runner can't start. The command below reads the last run's output from one pod of the Deployment:

  ```bash theme={null}
  kubectl logs --previous -n claude-runners deploy/claude-runner
  ```

  When the last run was a failed start, the `[runner:fatal]` or `error:` line is among the last lines of the output. To read another pod's last run, name that pod in place of `deploy/claude-runner`.
* **Docker and Docker Compose**: with `restart: always`, as in the Compose recipe (section: Docker Compose) on this page, Docker waits longer before each restart of a container that keeps exiting, up to a ceiling.

  Replace `<container>` with the container's name in the command below, which reads how many times Docker has restarted the container:

  ```bash theme={null}
  docker inspect --format '{{.RestartCount}}' <container>
  ```

  A number that keeps climbing means Docker keeps restarting the runner.
* **A systemd unit**: with `Restart=always`, systemd by default waits the same `RestartSec` before every restart, whether after a failed start or a normal exit. Choose a value that suits both, and alert on the unit's restart count.

  If the unit reaches its start rate limit, five starts in 10 seconds by default, systemd stops restarting it. Start it again once the rate limit's interval has passed or after you run `systemctl reset-failed`.
* **A shell loop or your own supervisor**: start with a wait of five seconds. After each run that ended within a minute, double the wait for the next restart, up to five minutes. After a run that lasted a minute or more, go back to five seconds.

#### Check why the runner keeps exiting

When the runner has exited right after starting several times in a row, stop and check these before restarting it again.

* **The last `[runner:fatal]` or `error:` line**: it says why the runner stopped. Troubleshooting lists the common causes.
* **The combination of flags**: the Anthropic git proxy (section: Use the Anthropic git proxy) requires `--capacity 1`. The recipes on this page use a higher capacity, so lower it when you add the proxy to one of them.
* **What the service's environment can reach**: if the runner starts by hand and fails under your supervisor, compare the user, the home directory, the `PATH`, and the memory limit. `--configure-git` and the Anthropic git proxy need git on the `PATH` and a writable `~/.gitconfig`.
* **The environment secret**: if you revoked the secret or mistyped it, the runner prints a line that contains `RegisterRunner auth failed`.
* **The environment's Activity tab**: open the environment on the [**Cloud environments** page](https://claude.ai/admin-settings/cloud-environments), select **Activity**, then select the **Runners** view. If new runners keep appearing there and none picks up work, your supervisor is restarting the runner.

For guided diagnosis on the runner host, run the doctor subcommand (section: Troubleshooting).

### A session is picked up, but Claude never answers its first message

If a runner picks up a session but Claude never answers the first message, and your runners reach `api.anthropic.com` through a proxy, the proxy may be the cause. Anthropic sends a session its messages over one streaming response that stays open. If your proxy buffers it, or ends it before passing anything on, the first message never arrives. Other requests from the session still succeed.

To fix it, change how the proxy handles this request:

```text theme={null}
GET https://api.anthropic.com/v1/code/sessions/<session-id>/worker/events/stream
```

* **Don't buffer the response**: pass it through as it arrives. Its content type is `text/event-stream`.
* **Let the response stay open**: it can stay open for up to an hour. If the proxy has an idle timeout, keep it well above 15 seconds, because Anthropic sends a keep-alive at least that often by default.

Then start a new session and check that Claude answers. Raising the runner's timeouts doesn't help: you only wait longer before the runner stops the session.

#### Confirm the cause in the runner's log

These steps are for runners on Claude Code v2.1.287 or later, at the default `--log-level info`. Older runners log these lines later, or not at all.

1. Wait for [`--startup-timeout-min`](/docs/en/self-hosted-environments-reference) to pass, 15 minutes by default. The runner then stops the session and logs a line that contains `no child output for` and ends `— releasing`.
2. Search the runner's log for `SDKStartup: SSE`. These lines follow a `finished: interrupted` line, a few lines after the one in step 1. Most have no timestamp, so a log collector may show them elsewhere.
3. Find the line in this table:

| Log line contains | What to do |
| :- | :- |
| `SSE connect failed (no response in 30s)` or `SSE liveness timeout` | Check that the proxy forwards the request, passes the response's headers and data through as they arrive, and doesn't drop the connection |
| `SSE connect failed (HTTP` and a status code | Check the proxy's own log. If the proxy answered the request itself, let the request through it. |
| `SSE connect failed (` and any other text | The text in the parentheses is the error. Look for the same connection in the proxy's own log. |
| `SSE stream ended by server`, again and again | Check the proxy's time limit for long-lived responses. A single such line is normal. |
| `SSE reconnected after` | Look for one of the other lines after it. This one doesn't mean that anything reached the session. |

If the log has none of these lines, or the proxy's log shows nothing wrong, report an issue.

#### Stop the session from trying again

The session keeps the message pending, and a runner that can serve the session's owner picks the session up again. Until you change the proxy, the session waits the same way each time. To stop that, archive the session in claude.ai/code.

### Check whether auto mode's server-side review reaches your sessions

To see whether [server-side classifier review](/docs/en/permission-modes) reaches the sessions on your runners, run a test session and read the runner's log. Requires Claude Code v2.1.341 or later on the runner and in the session.

Without the review, a session in auto mode can stop to ask for approval, have actions denied, or fall back to classifier requests that [some accounts are billed for](/docs/en/auto-mode-classifier-billing).

**1. Start a test runner**

Start one runner yourself as the only runner in a [test environment](/docs/en/self-hosted-environments-quickstart). Set it up like the runners in your fleet.

**2. Start a session in auto mode**

At claude.ai/code, start a session in that test environment and select **Auto** in the mode dropdown.

**3. Run a command that writes a file**

Ask Claude to run a shell command that writes a file, such as `touch /tmp/auto-mode-check`.

**4. Search the runner's log**

Search the runner's stdout or [`--log-file`](/docs/en/self-hosted-environments-reference) file for `auto mode server check`. To find your session's lines, take the ID from the session's claude.ai/code URL and replace its `session_` prefix with `cse_`.

If each matching line for the session ends in `on`, as this example does, the session reports that the review reached it:

```text theme={null}
[runner:session] <session-id> auto mode server check, as the session reports it: on
```

If Anthropic hasn't turned the review on for your [Claude Tag](https://claude.com/docs/claude-tag/overview) sessions, they can go without it and show `off reason=anthropic` or `off reason=set_by_server`.

The wording of the `auto mode server check` line can change in any release.

#### If the `auto mode server check` line says `off`

A line that ends `off reason=<reason>` means that at least one model request in the session went without the review.

When the fix is to remove a variable, remove it on the test runner first. Then restart that runner and test again in a new session.

This table lists what to do for each reason:

| Reason | What to do |
| :- | :- |
| `network_or_provider` | Have your proxy or gateway [pass the review request and results through](/docs/en/auto-mode-classifier-billing). With no proxy or gateway in the path, report an issue to confirm whether your provider and region have the review. |
| `variable_off` | If you turned off [`CLAUDE_CODE_AUTO_MODE_SERVER`](/docs/en/env-vars) because of a proxy or gateway, first have the proxy or gateway [pass the review through](/docs/en/auto-mode-classifier-billing). Then remove the variable where it's set, such as your [wrapper script](/docs/en/self-hosted-environments-configuration), the runner's environment variables, or the [`env` setting](/docs/en/settings-reference). |
| `betas_off` | Once your proxy or gateway accepts beta features, remove [`CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS`](/docs/en/llm-gateway-protocol) where it's set. If the variable isn't set, report an issue. |
| `anthropic`, `set_by_server`, `rules_too_large`, or any other reason | If Anthropic hasn't turned the review on for your Claude Tag sessions and one shows `anthropic` or `set_by_server`, leave your setup as it is. Otherwise, test again later, and report an issue with the session's ID if the reason repeats. |

#### If the runner's log has no `auto mode server check` line

If the runner's log has no `auto mode server check` line for the session, the test is inconclusive. To find the cause, check the session, your proxy or gateway, your wrapper script, and the runner's warnings:

1. Confirm that the session ran the command in auto mode on Claude Code v2.1.341 or later.

2. If the turn failed before the command ran, check whether your proxy or gateway rejects model requests that ask for the review. If it does, have it [pass the review request and results through](/docs/en/auto-mode-classifier-billing). A rejection can fail the turn without a warning in the runner's log.

3. Confirm that any wrapper script [keeps file descriptor 3 attached](/docs/en/self-hosted-environments-configuration).

4. Search the log since the runner last started for these `[runner:warn]` lines, and follow the advice they print:

   * **`auto mode's server-side safety check`**: a model request that asked for the review failed or came back without it
   * **`Claude Code started without`**: your wrapper script or [`command` hook](/docs/en/self-hosted-environments-configuration) dropped a variable or file descriptor that the runner passes, or started an older Claude Code. This line can appear under an earlier session's ID.

5. If none of these checks finds the cause, report an issue and include the session's ID.

## What's next

* [Customize sessions](/docs/en/self-hosted-environments-configuration): wrapper scripts, lifecycle hooks, on-demand runners, MCP servers, and permissions
* [Test end to end](/docs/en/self-hosted-environments-testing): verify a new runner image from CI before promoting it
* [Reference](/docs/en/self-hosted-environments-reference): every CLI flag, environment variable, and metric


Source: https://code.claude.com/docs/en/self-hosted-environments-configuration

# Customize sessions in self-hosted environments

> Customize self-hosted environment sessions with wrapper scripts for per-session credentials, lifecycle hooks, and on-demand runner spawning.

> [!NOTE]
>
> Self-hosted environments are in public beta on Team and Enterprise plans; an [Owner](/docs/en/cloud-environments) enables them by turning on **Allow self-hosted environments** on the [**Cloud environments** admin page](https://claude.ai/admin-settings/cloud-environments). This page assumes a working runner; see the [quickstart](/docs/en/self-hosted-environments-quickstart) for setup and [Deploy to production](/docs/en/self-hosted-environments-deploy) for the fleet recipes.

A [self-hosted environment](/docs/en/self-hosted-environments) runs Claude Code [cloud sessions](/docs/en/claude-code-on-the-web) on your own infrastructure, executed by a runner process you deploy. With no configuration, that runner clones the session's repository, spawns Claude Code, and cleans up. This page is for the platform engineer operating the runners: it covers the extension points for when those defaults don't fit, from per-session credential provisioning to replacing checkout entirely. Wrappers and hooks run as executable files on the runner host, which is Linux or macOS, and the examples on this page assume a POSIX shell.

A few hook environment variables on this page still use `pool`, such as `CLAUDE_RUNNER_POOL_ID`; the CLI flag and env var names use `environment`, such as `--environment-secret-file`.

## Wrapper scripts

Use a wrapper script when each session needs setup the runner can't do on its own:

* Provisioning short-lived credentials scoped to the session creator
* Exporting environment-specific secrets
* Preparing language toolchains
* Applying resource limits around the child process

The runner starts your wrapper in place of the Claude Code binary each time it starts a session, including when a session resumes or is requeued. End the wrapper by `exec`-ing into `$CLAUDE_RUNNER_CLAUDE_BIN`, the runner's own binary, so signals and exit codes propagate correctly.

Point `--exec-path`, or `SELF_HOSTED_RUNNER_EXEC_PATH`, at the wrapper when you start the runner, replacing `<writable-dir>` as the [quickstart](/docs/en/self-hosted-environments-quickstart) describes:

```bash theme={null}
claude self-hosted-runner --environment-secret-file /etc/claude/environment-secret --base-dir '<writable-dir>' --exec-path /etc/claude/session-wrapper.sh
```

The runner sets the following in the wrapper's environment:

| Variable | Description |
| :- | :- |
| `CLAUDE_CODE_SESSION_ACCESS_TOKEN` | The session JWT, prefixed `sk-ant-cc-`. Its `act` claim identifies the session creator, with the creator's email when the creating surface recorded it. The value is the token at spawn time; refreshes arrive over the child's stdin, so a wrapper sees only the initial value. See [Verify session identity](/docs/en/self-hosted-environments-identity). Behind a [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy), it's a [token that works only through the proxy](/docs/en/self-hosted-agent-proxy-deploy) instead, unless the runner [registers directly](/docs/en/self-hosted-agent-proxy-deploy). |
| `CCR_SESSION_ACCOUNT_EMAIL` | The session creator's email, pre-extracted by the runner from the token's `act.email` claim without signature verification. Suitable for labelling, such as commit trailers. When the email gates credential issuance, verify the token and read the claim from it instead. See Provision credentials scoped to the session creator. Unset when the token carries no creator email, for example in sessions your organization's service identity creates. Treat as personally identifiable information. |
| `CLAUDE_RUNNER_CLIENT_PLATFORM` | The client surface that created the session, such as `web_claude_ai`, `desktop_app`, `ios`, `claude_code_cli`, or `scheduled_trigger`. Anthropic records the value once at session creation, so the wrapper and every lifecycle hook see the same value. Use it for adoption analytics and labelling only, not as an authorization signal. Unset when the session has no recorded or recognized surface. Requires Claude Code v2.1.229 or later. |
| `CLAUDE_RUNNER_CLAUDE_BIN` | Absolute path to the runner's own Claude Code binary. End your wrapper with `exec "$CLAUDE_RUNNER_CLAUDE_BIN" "$@"` to pass control to the pinned binary without hardcoding an install path. |
| `CLAUDE_CODE_REMOTE_SESSION_ID` | Session ID in the tagged `cse_...` form. This is the same session the lifecycle hooks see as `CLAUDE_RUNNER_SESSION_ID` in `session_...` form; the UUID variables match across both, and substituting the `cse_` prefix with `session_` yields the ID shown in the session URL. |
| `CLAUDE_CODE_REMOTE_SESSION_UUID` | The same session ID in canonical UUID form, for systems that key on UUIDs. |
| `CLAUDE_CODE_REMOTE_SLACK_THREAD_URL` | For a [Claude Tag](https://claude.com/docs/claude-tag/overview) session that belongs to one Slack thread, the link to that thread. Unset for other sessions, and can be unset for a thread session too. |
| `CLAUDE_CODE_REMOTE_SLACK_THREAD_TS` | For a Claude Tag session that belongs to one Slack thread, that thread's Slack timestamp, such as `1700000000.000100`. Can be unset, and can be set when `CLAUDE_CODE_REMOTE_SLACK_THREAD_URL` isn't, so check each variable on its own. |
| `CLAUDE_CODE_REMOTE_SLACK_CHANNEL_ID` | For a Claude Tag session, the ID of the Slack channel or direct message that the session serves or that its thread is in, such as `C0123ABCDE`. A Slack timestamp identifies a message within one channel, so record this ID together with `CLAUDE_CODE_REMOTE_SLACK_THREAD_TS`. Unset for other sessions, and can be unset for a Claude Tag session too. |
| `CLAUDE_SESSION_INGRESS_TOKEN_FILE` | Absolute path to a per-session file holding the current session JWT, kept fresh across token refreshes. Shell subprocesses read it for their `Authorization` header when downloading attachments the user added to the session. `exec` preserves the variable automatically; a wrapper that rebuilds the child's environment must carry the variable over, or attachment downloads silently stop working. |
| `CLAUDE_CONFIG_DIR` | Per-session Claude config directory, written at session start from the snapshot of the runner host's config that the runner captures at startup; see Permissions and tool approval. Writes here are isolated to this session. The directory stays under `<base-dir>/_sessions/` after the session ends unless you start the runner with [`--remove-session-state`](/docs/en/self-hosted-environments-reference); see [Reuse a pre-warmed checkout](/docs/en/self-hosted-environments-deploy). |
| `CLAUDE_CODE_REMOTE_MCP_CONFIG` | Path to a file in `CLAUDE_CONFIG_DIR` holding the control plane's delivered MCP servers. If your wrapper rebuilds the child's environment, carry this variable, [`CLAUDE_CODE_REMOTE`](/docs/en/env-vars), and `CLAUDE_CODE_ENVIRONMENT_KIND` over unchanged; the runner sets all three. If `CLAUDE_CODE_REMOTE` arrives but this variable or `CLAUDE_CODE_ENVIRONMENT_KIND` doesn't, the child stops stdio, HTTP, and SSE servers your wrapper adds with [`--mcp-config`](/docs/en/cli-reference) that an update of the delivered servers omits. Requires Claude Code v2.1.299 or later. |
| `ANTHROPIC_BASE_URL` | The API base URL the child will use, delivered by the control plane per session and normally `https://api.anthropic.com`. Don't override it: the session's inference credential is an Anthropic-issued OAuth token that other providers don't accept. |
| `CLAUDE_CODE_OAUTH_TOKEN` | The short-lived OAuth access token the child uses for model inference, with a lifetime of about 30 minutes. The runner re-mints it before expiry and delivers the rotation over the child's stdin, so a wrapper that doesn't keep stdin attached (section: Keep stdin and file descriptor 3 attached) sees only the initial value. Don't rely on your organization's IP allowlist to bound this token's use: treat it as a bearer credential that stays usable for roughly 30 minutes if it leaks, and don't log it, write it to disk, or forward it outside the session container. Behind a self-hosted Agent Proxy, it's the session's [token that works only through the proxy](/docs/en/self-hosted-agent-proxy-deploy) instead, unless the runner [registers directly](/docs/en/self-hosted-agent-proxy-deploy). |
| `CLAUDE_RUNNER_ALIVE_EVERY_MS` | The runner sets how often, in milliseconds, the child reports that it's alive when a [turn starts before the child initializes](/docs/en/self-hosted-environments-reference). If your wrapper rebuilds the child's environment, carry this variable over, or the runner can release the session during that turn and log `no child output for <n> — releasing`. Requires v2.1.309 or later on the runner and child. |
| `CLAUDE_RUNNER_REPORT_READY_IDLE` | The runner sets this variable to `1` so the child reports when the session has loaded with nothing to run. If your wrapper rebuilds the child's environment, carry this variable over, or the `ready_idle_sessions` [metric](/docs/en/self-hosted-environments-reference) stays at `0`. Requires v2.1.337 or later on the runner and child. |
| `SESSION_INGRESS_URL`, `CLAUDE_RUNNER_API_BASE_URL` | The Anthropic API address for session-scoped calls. If your wrapper rebuilds the child's environment, carry both variables over. Wrappers receive `CLAUDE_RUNNER_API_BASE_URL` from runners on v2.1.339 or later. |
| `CLAUDE_CODE_RUNNER_FORWARDER_ORIGIN` | When set, the address of the runner's [proxy-authorization listener](/docs/en/self-hosted-environments-deploy). If your wrapper rebuilds the child's environment, carry this variable over. Requires v2.1.339 or later on the runner and child. |

The wrapper also inherits the rest of the child's managed environment, including any server-provided environment variables. `exec` propagates all of it automatically; if your wrapper spawns the child another way, forward the full environment.

You can read the `CLAUDE_CODE_REMOTE_SLACK_*` variables in your wrapper or `command` hook, and in what the session runs, such as shell commands, git hooks, and Claude Code hooks. The `spawn-runner` hook (section: The spawn-runner hook) doesn't receive them.

### Give a default to variables that can be unset

If your script uses `set -u`, expand `CCR_SESSION_ACCOUNT_EMAIL`, `CLAUDE_RUNNER_CLIENT_PLATFORM`, `CLAUDE_CODE_RUNNER_FORWARDER_ORIGIN`, `CLAUDE_CODE_REMOTE_SLACK_THREAD_URL`, `CLAUDE_CODE_REMOTE_SLACK_THREAD_TS`, and `CLAUDE_CODE_REMOTE_SLACK_CHANNEL_ID` with a default, such as `"${CCR_SESSION_ACCOUNT_EMAIL:-}"`. Each can be unset, and under `set -u` Bash stops with `unbound variable` when it expands an unset one.

### Quote the arguments and variables your script expands

Quote every argument and variable that the runner passes to your wrapper or `command` hook. Some values contain characters a shell acts on, because they hold JSON, whole sentences, or a [permission rule](/docs/en/permissions) such as `Bash(npm run test *)`.

* **Arguments**: pass them on as `"$@"`
* **Variables**: quote each one, as in `"${CLAUDE_CODE_REMOTE_SLACK_THREAD_URL:-}"`. The Slack thread link, for example, can contain `?` and `&`.
* **`eval` and `sh -c` strings**: don't substitute a value into a string that `eval` or `sh -c` runs, even inside quotes. Have that string reference the variable instead.

### Keep stdin and file descriptor 3 attached

The child's stdin is the runner's control channel. Token rotations and session-end signals arrive on it. The runner also opens a pipe on file descriptor 3 and reads the child's activity signals from it to drive idle and startup timeouts. A plain `exec "$CLAUDE_RUNNER_CLAUDE_BIN" "$@"` preserves both automatically.

If your wrapper backgrounds the child with a bare `&`, it severs the child's stdin. The session looks healthy until the initial OAuth token's roughly 30-minute lifetime expires, and then every API call that uses the token fails with `401 authentication_error`. If your wrapper must background the child, for example to keep a teardown trap alive, save stdin on file descriptor 9 and re-attach it explicitly:

```bash theme={null}
exec 9<&0   # the runner uses 3, and from v2.1.309 reserves 4 and 5
"$CLAUDE_RUNNER_CLAUDE_BIN" "$@" <&9 9<&- &
CHILD=$!
trap 'teardown' EXIT
wait "$CHILD"
```

You can redirect the child's stdout. Keep file descriptor 3 and stderr attached to the runner:

* **File descriptor 3**: carries the child's activity signals to the runner. Don't close it or reuse it in the wrapper.
* **File descriptors 4 and 5**: runners on Claude Code v2.1.309 or later reserve them for the child. Don't close or reuse them in the wrapper. If your wrapper uses either, for example to save stdin, move that use to a descriptor from 6 to 9, which earlier versions leave free too.
* **stderr**: when the wrapper or the child exits non-zero, the runner posts the last lines of stderr to the session and prints them in its own log. The session's user sees those lines, so don't print secrets to stderr, and remove `set -x` before you deploy the wrapper. If you redirect stderr, sessions still run, but the runner reports a failure with the exit code alone.

### Pass the system prompt flags through

The system prompt and appended system prompt that Anthropic's control plane sends for a session reach your wrapper as file paths, not as inline text. The runner writes each prompt to a file in the session's config directory, `CLAUDE_CONFIG_DIR`, and passes its path in the arguments your wrapper receives, as [`--system-prompt-file <path>` or `--append-system-prompt-file <path>`](/docs/en/cli-reference).

Runners on Claude Code v2.1.281 or later deliver the prompts as files. Before v2.1.281, the runner passed them as `--system-prompt <text>` and `--append-system-prompt <text>`.

In your wrapper script or `command` hook, handle these flags as follows:

* **Pass them through**: end the wrapper with `exec "$CLAUDE_RUNNER_CLAUDE_BIN" "$@"`, which forwards the file flags along with every other argument. Don't drop or rewrite them. If a session loses a prompt file flag, it runs without the instructions the control plane sent for it.
* **On a runner at v2.1.281 or later, a file flag you append replaces the server's, never adds to it**: each prompt file flag takes a single value and Claude Code keeps the last occurrence, so if you append `--append-system-prompt-file <path>` after `"$@"`, your file's contents replace the server's appended instructions. To add instructions on top of the server's, put them in the runner image's `CLAUDE.md`, which the runner seeds into every session's user-level config.

#### Fix `Argument list too long` at session start

On Linux, if you join the control plane's prompt and your own text into one `--append-system-prompt` argument, the runner logs a line like this once the argument reaches 128 KB:

```text theme={null}
Session <id> finished: failed — reason: child exited 126: /opt/wrapper.sh: line 9: /usr/local/bin/claude: Argument list too long
```

Linux limits each single argument to 32 memory pages, or 128 KB with the usual 4 KB pages. The figure from `getconf ARG_MAX`, often 2 MB, is a separate limit on all arguments and the environment together.

On Claude Code v2.1.283 or later, leave the file flags in `"$@"` and pass only your own text as `--append-system-prompt`. Claude Code [uses both](/docs/en/cli-reference), the control plane's prompt first and then your own text:

```bash theme={null}
exec "$CLAUDE_RUNNER_CLAUDE_BIN" "$@" --append-system-prompt "$(cat /opt/team-instructions.md)"
```

On Linux, if your own text reaches 128 KB, move it to the runner image's `CLAUDE.md`, because it's still one argument.

On v2.1.281 or v2.1.282, that command exits with `Cannot use both --append-system-prompt and --append-system-prompt-file`. On earlier versions, your text replaces the control plane's prompt with no error. On any of them, update first, or move your own text to `CLAUDE.md`.

### Provision credentials scoped to the session creator

Use the `decode-token` subcommand to read claims from the session JWT. It reads the token from an argument, from `CLAUDE_CODE_SESSION_ACCESS_TOKEN`, or from stdin, in that order; see [Verify the token inside the session](/docs/en/self-hosted-environments-identity) for what it checks. Behind a self-hosted Agent Proxy, `decode-token` needs a runner that [registers directly](/docs/en/self-hosted-agent-proxy-deploy).

The example below decodes the creator identity, exchanges it for short-lived AWS credentials, and execs into Claude Code:

```bash theme={null}
#!/bin/bash
# Key on the stable Anthropic user ID and require a human creator.
CREATOR_SUB=$("$CLAUDE_RUNNER_CLAUDE_BIN" self-hosted-runner decode-token \
  | jq -re '.act.sub // "" | select(startswith("user:"))') \
  || { echo "decode-token: verification failed or no human creator" >&2; exit 1; }

creds=$(your-sts-helper assume-role --subject "$CREATOR_SUB") \
  || { echo "credential exchange failed" >&2; exit 1; }
eval "$creds"

exec "$CLAUDE_RUNNER_CLAUDE_BIN" "$@"
```

Use `jq -re` rather than `jq -r` when the extracted claim gates an auth decision, so an absent claim exits non-zero instead of passing the literal string `null` downstream. Sessions created by an organization service identity, such as bot and agent sessions, carry an `agent:` subject rather than `user:`, so this example refuses them; if your environment serves those sessions, decide explicitly whether the wrapper falls back to a default credential for them instead of exiting. When your credential exchange needs the email instead, read `.act.email` and handle its absence: the token carries it only when the creating surface recorded it, and a [CLI-dispatched session](/docs/en/self-hosted-environments-testing) can lack it. For the full claim reference and verification from services outside the runner, see [Verify session identity](/docs/en/self-hosted-environments-identity).

## Lifecycle hooks

Lifecycle hooks replace stages of the runner's per-session pipeline with your own scripts. Point the runner at a directory of hooks with `--hooks-dir <path>`, or `SELF_HOSTED_RUNNER_HOOKS_DIR`. The runner looks for executable files with well-known names; any hook that isn't present falls through to the built-in behavior, so you only write the ones you need. Hooks run with the runner's own privileges, and session children share that UID, so mount the hooks directory read-only, or bake it into the image, so session code can't modify it; see the [hardening section](/docs/en/self-hosted-environments-deploy).

These hooks are distinct from [Claude Code hooks](/docs/en/hooks), which run inside the session; lifecycle hooks run on the runner, around the session.

### checkout

Runs for each repository each time the runner starts a session, including when the session resumes or is requeued, in place of the runner's built-in clone and fetch. Use the hook to clone from a read-through mirror that you reach over HTTPS or SSH, seed a working tree from an archive, or apply per-session git auth.

The runner sets these variables, and may set other `CLAUDE_RUNNER_` variables that the table doesn't list:

| Variable | Description |
| :- | :- |
| `CLAUDE_RUNNER_REPO_URL` | Repository URL to clone, after any `--git-host-rewrite` and `--git-ssh-rewrite` have been applied |
| `CLAUDE_RUNNER_REPO_REF` | Revision to check out, as the session requested it: a branch, tag, commit SHA, or full reference name such as `refs/heads/<branch>` or `refs/pull/<number>/head`. Empty means the repository's default branch. |
| `CLAUDE_RUNNER_CHECKOUT_PATH` | Absolute path where the working tree must be left. See Checkout folder names. |
| `CLAUDE_RUNNER_SESSION_ID` | Session ID in the tagged `session_...` form, for logging and correlation |
| `CLAUDE_RUNNER_SESSION_UUID` | The same session ID in canonical UUID form |
| `CLAUDE_RUNNER_API_BASE_URL` | Anthropic API base URL for session-scoped calls |
| `CLAUDE_RUNNER_CLIENT_PLATFORM` | The client surface that created the session, such as `web_claude_ai`, `desktop_app`, or `ios`. Unset when the session has no recorded or recognized surface, so reference it as `"${CLAUDE_RUNNER_CLIENT_PLATFORM:-}"` under `set -u`. Requires Claude Code v2.1.229 or later. |
| `CLAUDE_CODE_SESSION_ACCESS_TOKEN` | The session access token, for session-scoped API calls. Behind a self-hosted Agent Proxy, [register the runner directly](/docs/en/self-hosted-agent-proxy-deploy) to verify it, or to send it anywhere except a git fetch from Anthropic-managed git. |
| `GIT_CONFIG_COUNT`, `GIT_CONFIG_KEY_n`, `GIT_CONFIG_VALUE_n` | Git settings the runner fixes for the git your hook runs. Git configuration inside lifecycle hooks describes them. Requires Claude Code v2.1.280 or later. |

The script must leave a working tree at `CLAUDE_RUNNER_CHECKOUT_PATH` checked out at the requested revision. A detached HEAD works, because the runner creates the session's working branch on top.

After your hook returns, the runner verifies that `CLAUDE_RUNNER_CHECKOUT_PATH` contains a `.git`. If your hook materializes a non-git source such as Perforce or an unpacked tarball, set `CLAUDE_RUNNER_SKIP_GIT_VERIFY=1` in the runner's environment to skip that check. Git-based flows such as working-branch creation and pushing results require a git checkout, so export outcomes from non-git trees with a `post-session` hook.

#### Checkout folder names

`CLAUDE_RUNNER_CHECKOUT_PATH` ends in a folder named `<repo-owner>-<repo>`, such as `acme-api`. Two repositories in a session can't share a folder, even when their names differ only in case. For example, if a session lists `acme/api` and then `Acme/API`, the first gets `acme-api` and the second gets `Acme-API-2`.

#### Get git credentials in the hook

The runner doesn't pass a git credential to the hook. The `decode-token` subcommand isn't available here either, because `CLAUDE_RUNNER_CLAUDE_BIN` isn't set in the checkout-hook environment. Mint a per-session clone credential from the session's identity instead, or fall back to the host's own git authentication:

* **Per-session clone credential**: verify `CLAUDE_CODE_SESSION_ACCESS_TOKEN` with a standard JWT library against the JWKS endpoint under `CLAUDE_RUNNER_API_BASE_URL`, as described in [Verify the token from your service](/docs/en/self-hosted-environments-identity). Then have your credential service issue a short-lived clone credential for the identity in the token's `act` claim. Key that credential on `act.sub`, and don't require `act.email`. Behind a self-hosted Agent Proxy, verifying the token needs a runner that [registers directly](/docs/en/self-hosted-agent-proxy-deploy).
* **Host git authentication**: use whatever git authentication the host already has, such as an SSH agent, credential helper, or `.netrc`.

#### When the hook fails

The hook fails when it exits non-zero, or exits 0 without leaving a usable checkout behind:

* **A repository the session pushes results to**: the runner fails the session, and on a non-zero exit surfaces the tail of the script's stderr to the user. Write the reason to stderr as one short line, write it last, and then exit non-zero. Don't print secrets to stderr, and remove `set -x` before you deploy the hook.

  If git's `couldn't find remote ref` appears in roughly the last 4 KB of the hook's stderr, the runner reports a missing branch instead. If that branch exists, see [A session fails with `couldn't be found in the remote repository` or `couldn't find remote ref`](/docs/en/self-hosted-environments-deploy).
* **A repository the session only reads from**, such as a repository added to a running session: the runner skips it and continues with the remaining repositories. The runner posts a `Skipped` step to the session and tries to remove whatever the hook left at the checkout path.

  When the `Skipped` step mentions the checkout hook, find the failure detail on the `[runner:warn] checkout hook failed` line in the runner's log. When the step says a source ref `no longer exists on remote`, see [A session fails with `couldn't be found in the remote repository` or `couldn't find remote ref`](/docs/en/self-hosted-environments-deploy). If skipping leaves the session with no repository at all, the runner fails the session anyway.

The runner can remove, move, or leave the checkout path after a session ends.

### post-session

Runs after the Claude Code child has exited and before the runner tears the workspace down. This hook is your only chance to save uncommitted work, because uncommitted tracked changes don't survive on either path:

* **At `--capacity` above one**: the runner deletes per-session worktrees right after the hook returns
* **At `--capacity 1`**: the reused [canonical clone](/docs/en/self-hosted-environments-deploy) is hard-reset or cloned again when the next session starts

Typical uses are pushing a snapshot branch of uncommitted changes, archiving logs, or emitting a session-ended event to your own systems.

The hook fires when a session that spawned a child process ends; the `CLAUDE_RUNNER_EXIT_REASON` values below enumerate the cases. It can't fire when the runner terminates abruptly, such as a VM preemption or a power loss. If you need guarantees against abrupt termination, snapshot periodically from inside the session with a Claude Code `PostToolUse` hook instead.

Your hook can read these variables, which the runner sets:

| Variable | Description |
| :- | :- |
| `CLAUDE_RUNNER_SESSION_ID` | Session ID in the tagged `session_...` form |
| `CLAUDE_RUNNER_SESSION_UUID` | The same session ID in canonical UUID form |
| `CLAUDE_RUNNER_EXIT_REASON` | How the session ended; see the values below the table |
| `CLAUDE_RUNNER_WORKSPACE_PATHS` | Colon-separated absolute paths of the session's working trees. Empty for zero-repo sessions. |
| `CLAUDE_RUNNER_DEBUG_LOG_PATH` | Path to the session's debug log, still on disk while the hook runs |
| `CLAUDE_RUNNER_API_BASE_URL` | Anthropic API base URL for session-scoped calls |
| `CLAUDE_RUNNER_CLIENT_PLATFORM` | The client surface that created the session, such as `web_claude_ai`, `desktop_app`, or `ios`. Unset when the session has no recorded or recognized surface, so reference it as `"${CLAUDE_RUNNER_CLIENT_PLATFORM:-}"` under `set -u`. Requires Claude Code v2.1.229 or later. |
| `CLAUDE_CODE_SESSION_ACCESS_TOKEN` | The session access token, for session-scoped API calls. Behind a self-hosted Agent Proxy, [register the runner directly](/docs/en/self-hosted-agent-proxy-deploy) to verify or exchange it, or to send it to the Anthropic API directly. |
| `GIT_CONFIG_COUNT`, `GIT_CONFIG_KEY_n`, `GIT_CONFIG_VALUE_n` | Git settings the runner fixes for the git your hook runs. Git configuration inside lifecycle hooks describes them. Requires Claude Code v2.1.280 or later. |

`CLAUDE_RUNNER_EXIT_REASON` takes one of four values:

* `completed`: the session ended cleanly. The Claude Code process exited normally, or exited by itself after the session was archived or deleted.
* `failed`: the Claude Code process crashed, or setup failed after it started.
* `interrupted`: the session was stopped or taken off this runner, for example:
  * The runner released the session to free the slot.
  * The session timed out at startup.
  * The server moved the session off this runner.
  * The runner's poll noticed an archive or delete before the process exited.
  * The runner was draining.
  * The session outlasted its [`--kill-session-after-min`](/docs/en/self-hosted-environments-reference) limit.
* `abandoned`: reserved for a session another runner claimed. The hook doesn't currently fire in that case.

Some sessions that the hook reports as `interrupted` count as `completed` in the [session lifecycle counters](/docs/en/self-hosted-environments-reference). The counters count a release, a startup timeout, a server move, and an archive or delete that the runner's poll noticed first as `completed`.

The hook's exit status never affects the session outcome; a failure is logged and ignored. The runner waits up to `--post-session-hook-timeout-sec`, 60 seconds by default, on every session end including runner shutdown. This example saves uncommitted work to a rescue branch:

```bash theme={null}
#!/usr/bin/env bash
set -u
export GIT_ALLOW_PROTOCOL=${GIT_ALLOW_PROTOCOL:-https:http:ssh}
IFS=':'
rc=0  # becomes 1 when a step fails; a non-zero exit makes the runner log it
# -c overrides beat repo-local settings, blocking session-written fsmonitor,
# hook-path, and gpg-program config from executing code with the hook's
# privileges. -c commit.gpgsign=false also leaves these rescue commits
# unsigned under --configure-git.
# Repo-local credential.helper and pushurl still apply, and on a runner
# before v2.1.280 so does core.sshCommand; see the note below the script
# before you give this push a credential.
g() { git -c core.fsmonitor=false -c core.hooksPath=/dev/null \
        -c commit.gpgsign=false "$@"; }
for ws in $CLAUDE_RUNNER_WORKSPACE_PATHS; do
  cd "$ws" || { rc=1; continue; }
  g add -A || rc=1
  g diff-index --cached --quiet HEAD && continue  # nothing to save
  g commit -q -m "runner snapshot: $CLAUDE_RUNNER_SESSION_ID ($CLAUDE_RUNNER_EXIT_REASON)" || { rc=1; continue; }
  g push -q origin "HEAD:refs/heads/rescue/$CLAUDE_RUNNER_SESSION_ID" || rc=1
done
exit "$rc"
```

The `GIT_ALLOW_PROTOCOL` line in the script limits git to HTTPS, HTTP, and SSH remotes. If the runner's environment already sets a non-empty `GIT_ALLOW_PROTOCOL` list of its own, the script keeps that list.

The hook pushes with whatever git credentials are available in its own environment on the runner host. Under the [no-credentials-in-the-image posture](/docs/en/self-hosted-environments-deploy), including when the built-in clone goes through the Anthropic git proxy, there are none, so mint a short-lived push credential inside the hook before pushing: exchange the session token the hook receives in `CLAUDE_CODE_SESSION_ACCESS_TOKEN` with your own token service, verifying it as [Verify session identity](/docs/en/self-hosted-environments-identity) describes.

> [!NOTE]
>
> Behind a self-hosted Agent Proxy, exchanging the session token needs a runner that [registers directly](/docs/en/self-hosted-agent-proxy-deploy).

Treat any credential your hook gives git as one a session can obtain, and mint it so that it can do no more than this push. Git in your hook reads configuration files that a session can write, and a credential helper or filter driver named in one of them runs with your hook's privileges. Settings in those files can also change where a push goes, whatever remote you name. For the git settings the runner fixes in your hook and the ones it leaves to those files, see Git configuration inside lifecycle hooks.

#### Hook timing when the runner releases a session

A released session can resume on another runner. On a runner on v2.1.236 or later, what the session was doing at release decides whether it can resume before this hook finishes:

* **Idle after a turn, or timed out at startup**: the runner stops the child and runs this hook to completion. Only then does it release the session. A user message sent while the hook runs can't resume the session on another runner before the hook finishes.
* **Waiting for the user to answer a prompt, such as a permission prompt**: the runner releases the session first, then runs this hook. A user message sent while the hook runs can resume the session on another runner before the hook finishes.

This applies whenever the runner releases a session: at the idle timeout, at the [`--retire-at`](/docs/en/self-hosted-environments-reference) time, and, on a runner on v2.1.260 or later, at a session's [`--kill-session-after-min`](/docs/en/self-hosted-environments-reference) limit. A session whose turn has ended and that holds only background tasks counts as idle here. Before v2.1.236, the runner released the session first and then ran this hook in both cases.

During a `SIGTERM` drain, the runner holds the session lease until the hook finishes; see [Shutdown timing](/docs/en/self-hosted-environments-deploy).

### Git configuration inside lifecycle hooks

The `checkout` and `post-session` hooks run with the session's access token in their environment, and the git they run reads configuration files that sessions can write, such as `~/.gitconfig` and a checkout's `.git/config`. Before either hook runs, the runner sets git settings in the hook's environment, including the ones below, as `GIT_CONFIG_COUNT`/`GIT_CONFIG_KEY_n`/`GIT_CONFIG_VALUE_n` pairs and git environment variables. Git ranks those above every configuration file, and they apply only to the git your hooks run, not to the session's own git. At startup, the runner prints a `[runner:git] lifecycle hooks:` line that shows the hooks path, allowed protocols, gpg programs, and signing mode in effect. Requires Claude Code v2.1.280 or later.

* **Git hooks**: unless you supply a value, `core.hooksPath` is `/dev/null`, so git skips the hooks in a repository's `.git/hooks` and any hooks directory that `~/.gitconfig` names. To supply one, export `core.hooksPath` as a `GIT_CONFIG_KEY_n`/`GIT_CONFIG_VALUE_n` pair in the runner's environment. The runner also reads `core.hooksPath` from the system git configuration, and uses it only when the runner's user can't write that file, the directory it names, or the hook files in it. When the runner ignores a value, a `[runner:warn]` line at startup names the value and the reason.
* **File system monitor**: `core.fsmonitor` is empty, so git in your hook doesn't run a monitor program that a configuration file names.
* **Remote protocols**: `GIT_ALLOW_PROTOCOL` is `https:http:ssh`. A clone, fetch, or push that uses a local path, a `file://` URL, or a `git://` URL fails with `fatal: transport 'file' not allowed` or `fatal: transport 'git' not allowed`.
* **SSH command and credential prompt**: git in your hook ignores `core.sshCommand` and `core.askPass` from configuration files. To use your own SSH command, set `GIT_SSH_COMMAND` in the runner's environment. To use a credential prompt program, set `GIT_ASKPASS` there. Sessions inherit the runner's environment, so both variables also reach the session's own git. Don't put a credential in either.
* **gpg programs**: `gpg.program`, `gpg.openpgp.program`, `gpg.x509.program`, and `gpg.ssh.program` are paths the runner sets, never values from a configuration file.
* **Commit signing**: with [`--configure-git`](/docs/en/self-hosted-environments-deploy), commits you make from a hook are signed as the session. Without the flag, `commit.gpgsign` and `tag.gpgsign` are `false`.

To change one of these settings, use the runner's environment or a `git -c` option inside the hook:

* **Configuration pairs**: a `GIT_CONFIG_KEY_n`/`GIT_CONFIG_VALUE_n` pair you export in the runner's environment replaces the runner's value for the same key. Number your pairs from `0` and set `GIT_CONFIG_COUNT` to how many there are. When the last pair the count announces is missing, the runner ignores all of your pairs and logs a `[runner:warn]` line at startup.
* **Git environment variables**: the runner leaves `GIT_ALLOW_PROTOCOL`, `GIT_SSH_COMMAND`, and `GIT_ASKPASS` as you set them in its environment.
* **`git -c` options**: a `git -c` option inside the hook overrides a `GIT_CONFIG_KEY_n` pair, the runner's or yours. It doesn't change `GIT_ALLOW_PROTOCOL`, `GIT_SSH_COMMAND`, or `GIT_ASKPASS`, which git reads ahead of any configuration.

Git in your hook still reads every setting the runner doesn't set, such as credential helpers, `url.*.insteadOf` rewrites, and filter drivers, from every configuration file, including the ones sessions can write. A credential helper or filter driver named in one of those files runs as a program with your hook's privileges, and configuration in those files can still change where a push from your hook goes, including a push to a URL you pass on the command line.

Before v2.1.280, the runner set none of these settings, and under `--configure-git` a commit made from a hook failed unless the hook passed `-c commit.gpgsign=false`.

### command

Runs after checkout each time a session starts or resumes, in place of the built-in child spawn. The hook receives the same environment as a wrapper script (section: Wrapper scripts) and should `exec` into `"$CLAUDE_RUNNER_CLAUDE_BIN"` the same way. Use the `command` hook to keep all customization in one hooks directory; use `--exec-path` when the wrapper lives elsewhere. If `--exec-path` is also set, the flag takes precedence and the `command` hook is ignored.

Always `exec` the runner's own binary rather than a PATH-resolved `claude`; otherwise you defeat [version pinning](/docs/en/self-hosted-environments-deploy).

## On-demand runners

Instead of running a fixed fleet, you can boot one runner per session. The orchestrator is a separate, stateless subcommand that polls Anthropic for spawn requests, one per session that's queued with no runner available, and runs your `spawn-runner` hook for each. Your hook submits a workload to your platform: a Kubernetes Job, an EC2 instance, a Nomad dispatch.

On-demand runners improve credential hygiene. On a fixed fleet, every runner host has the environment secret and runs user sessions. When your hook starts each runner on a different host from the orchestrator, the environment secret stays only on the orchestrator host, away from user sessions. Each spawned runner receives a single-use work order that registers exactly one runner and then expires.

To start the orchestrator, pass the environment secret and a hooks directory containing an executable `spawn-runner` script:

```bash theme={null}
claude self-hosted-runner orchestrator \
  --environment-secret-file /etc/claude/environment-secret \
  --hooks-dir /etc/claude/hooks
```

The orchestrator keeps no state between polls, so you can run two or more replicas against the same environment for availability. Each spawn request is claimed server-side by exactly one replica. All replicas must use the same `--expected-spawn-seconds` value; see the hook contract (section: The spawn-runner hook).

> [!NOTE]
>
> With a [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy), start the orchestrator with `--agent-proxy-url https://<proxy-host>:8443`. The `spawn-runner` hook receives the proxy's address as `SELF_HOSTED_RUNNER_AGENT_PROXY_URL` and must set it on each runner it starts. On a new setup, put the [runner egress rule](/docs/en/self-hosted-agent-proxy-setup) in place before the first runner starts. See [Point runners at the Agent Proxy](/docs/en/self-hosted-agent-proxy-setup).

### The spawn-runner hook

The orchestrator runs `${hooks-dir}/spawn-runner` once per spawn request. The hook must submit work asynchronously, without waiting for the runner to boot, and return within `--hook-timeout`, 60 seconds by default. The hook receives:

| Variable | Description |
| :- | :- |
| `CLAUDE_RUNNER_WORK_ORDER_FILE` | Path to a temp file containing the signed work-order JWT the new runner registers with. Deleted after the hook exits. Don't log the file's contents. |
| `CLAUDE_RUNNER_ORDER_ID` | Opaque idempotency key, unique per spawn request and safe for Kubernetes resource names. Use only the order ID as your provisioner's dedup key. |
| `CLAUDE_RUNNER_SESSION_ID` | The session this request is for, as the `session_...` ID in the session's URL. It repeats on every re-request for the session, so use it for logging and routing, not as a dedup key. Empty for pre-warming requests, which boot a standby runner ahead of any specific session when [`--min-idle`](/docs/en/self-hosted-environments-reference) is set. |
| `CLAUDE_RUNNER_SESSION_UUID` | The same session ID in canonical UUID form. Empty for pre-warming requests. |
| `CLAUDE_RUNNER_ATTEMPT` | A per-session counter to use for logging. It isn't a retry count or a request count. `0` for pre-warming requests, though a request for a session can carry `0` too. |
| `CLAUDE_RUNNER_ORDER_SERVER_TIME` | Server time from the poll response's HTTP `Date` header. When the hook verifies the work-order JWT's `exp`, compare against this value instead of the local clock to tolerate skew. Empty when the gateway omitted the header. |
| `CLAUDE_RUNNER_POOL_ID` | The ID of the environment the new runner should join, in `ccpool_...` form |
| `CLAUDE_RUNNER_ACCOUNT_ID` | Tagged ID of the account that enqueued the session. Use it for per-account routing, quota, or chargeback, not as a dedup key. Empty when unavailable. |
| `CLAUDE_RUNNER_ACCOUNT_EMAIL` | Email of the account that enqueued the session. Empty when unavailable. Treat the email as personally identifiable information and don't log it. |
| `CLAUDE_RUNNER_PRIMARY_REPO_URL` | URL of the session's first git source, for routing to a runner with that repository pre-warmed. Empty when the session has no git sources. |
| `CLAUDE_RUNNER_PRIMARY_REPO_REVISION` | Revision of the session's first git source: branch, SHA, tag, or full reference name. Empty when unspecified. |
| `CLAUDE_RUNNER_REPO_SOURCES` | JSON array of `{url, revision}` for all the session's git sources, for hooks that route on a secondary repository. Empty when there are no sources. |
| `CLAUDE_RUNNER_CORRELATION_ID` | The correlation ID supplied at session create, echoed back so the hook can map this work order to the request that created the session. Empty when the session has none. |
| `CLAUDE_RUNNER_META_<LABEL>` | The session's value for a label you named with [`--hook-label`](/docs/en/self-hosted-environments-reference). Can be unset. Read label `size` as `"${CLAUDE_RUNNER_META_SIZE:-}"`. |
| `CLAUDE_RUNNER_CLIENT_PLATFORM` | The client surface that created the session, such as `web_claude_ai`, `desktop_app`, `ios`, or `scheduled_trigger`, for adoption analytics. Unset when the session has no recorded or recognized surface, and for pre-warming requests; check it with `[ -n "${CLAUDE_RUNNER_CLIENT_PLATFORM:-}" ]`, which stays safe under `set -u`. |
| `CLAUDE_RUNNER_SPAWN_REASON` | Why Anthropic sent this spawn request (section: Find out why a spawn request was sent), such as `runner_lost` or `resumed`. Unset when the request carries no well-formed reason, so read it as `"${CLAUDE_RUNNER_SPAWN_REASON:-}"`. Requires Claude Code v2.1.318 or later on the orchestrator |

The spawned runner registers with the work order in place of the environment secret:

* **Start it with the work order**: point [`--environment-secret-file`](/docs/en/self-hosted-environments-reference) at a file containing the work-order JWT, or set `SELF_HOSTED_RUNNER_ENVIRONMENT_SECRET` to the JWT value.
* **Copy the JWT before the hook exits**: the orchestrator deletes the work-order file after the hook exits, so copy the JWT into the workload you submit, such as a Kubernetes Secret on the spawned Job, rather than passing the file path through.
* **Use `--capacity 1` on spawned runners**: a session-bound work order registers exactly one runner bound to that session, so a higher capacity adds slots that never receive work, and the runner logs a warning at startup.
* **Pre-warming work orders register unbound**: the standby runner isn't bound to a session and claims queued work like a fixed-fleet runner.

The contract has four rules, whichever platform your hook provisions on:

1. **Be idempotent on `CLAUDE_RUNNER_ORDER_ID`.** Redelivery of the same request must spawn at most one runner. Derive a deterministic resource name from the order ID and let your platform reject the duplicate. Don't key on `CLAUDE_RUNNER_SESSION_ID` instead. Every re-request for a session carries the same session ID with a new order ID. A workload named or deduplicated by the session ID isn't created again while the first one exists.
2. **Don't retry the workload.** One order ID means at most one created workload. If the runner never registers, Anthropic re-requests with a fresh order ID after `--expected-spawn-seconds`.
3. **Use the exit-code contract.** Exit with the status that matches the outcome:

   * **Exit 0**: submitted.
   * **Exit 1, or still running when `--hook-timeout` ends**: retryable failure. The session backs off and is re-offered. After 10 failed requests in a row, it's blocked as it is after exit 2 or higher.
   * **Exit 2 or higher**: non-retryable failure. The session is blocked from spawning again until a user sends it a new message or an [Owner](/docs/en/cloud-environments) selects **Retry** on it in the environment's **Activity** tab.

   While a session backs off, it shows **Queued** in the **Activity** tab. Once blocked, it shows **Failed**. In either state, expand the session to read the spawn error, taken from the last 512 characters of the hook's stderr. Write an actionable error to stderr, and no secrets. In a shell hook, keep transient failures retryable (section: Keep transient failures retryable in a shell hook).

   A pre-warming request has no session to fail: the orchestrator logs a non-zero exit locally only, and the server re-requests the spawn after the `--expected-spawn-seconds` lease expires.
4. **Set `--expected-spawn-seconds` to at least your p99 time from spawn request to runner registration.** Measure from when the orchestrator receives the spawn request, and include any wait for capacity on your platform as well as boot time. This value is the server-side lease, and the work order expires with it, so a runner whose workload takes longer can't register. All orchestrator replicas must use the same value.

The hook's stdout and stderr appear in the orchestrator's log, so keep secrets out of them.

If sessions stay queued, check the orchestrator's `/healthz` body for queue counts, then open your environment's **Activity** tab on the [**Cloud environments** admin page](https://claude.ai/admin-settings/cloud-environments). Expand a failed session there for its spawn error, and select **Retry** to re-request it.

#### Fix re-opened sessions that stay Queued or show Failed

If re-opened sessions stay **Queued** or show **Failed**, or your hook times out on them, one cause is a hook that names or deduplicates workloads by the session ID. A session is re-opened when its user sends it a message after its runner has exited. For example, take a hook that builds each workload's name like this:

```bash theme={null}
name="runner-${CLAUDE_RUNNER_SESSION_ID}"
```

1. At the session's first spawn request, the hook creates a workload with that name, and a runner starts
2. The runner exits, for example after `--release-idle-session-min` (section: Make on-demand runners exit when idle), and the user later re-opens the session
3. The session's next spawn request carries the same session ID and a new order ID, so the hook builds the same name
4. If your platform still has the workload from the first request, because nothing removed (section: Make on-demand runners exit when idle) it when its runner exited, the hook creates no new workload and no runner starts
5. Each later spawn request for the session ends the same way

Open your own hook and read what it does when the workload already exists, for example when your platform rejects the duplicate name.

The following table lists hook responses and what the re-opened session shows in the **Activity** tab:

| When the workload exists, your hook | **Queued** changes to **Failed** | Spawn error |
| :- | :- | :- |
| Exits 0 without creating anything | After 10 such requests in a row | `runner did not register within ETA after max attempts` |
| Exits 1 | After 10 such requests in a row | Your hook's stderr tail, or `exit 1` if it wrote nothing to stderr |
| Exits 2 or higher | Right away | Your hook's stderr tail, or `exit` and the code, such as `exit 2`, if it wrote nothing to stderr |
| Waits until `--hook-timeout` ends | After 10 such requests in a row | Your hook's stderr tail, or `spawn-runner hook timed out after 60000ms` if it wrote nothing to stderr |

In the last row's spawn error, `60000` is your `--hook-timeout` in milliseconds. When a hook waits until `--hook-timeout` ends, the orchestrator's log also gets a `timed out after` line.

To fix the hook, build each name or key from `CLAUDE_RUNNER_ORDER_ID`, as rule 1 of the hook contract (section: The spawn-runner hook) requires. In the example, the name becomes:

```bash theme={null}
name="runner-${CLAUDE_RUNNER_ORDER_ID}"
```

If your hook waits, also make it exit once it has submitted the workload, because a waiting hook [delays its orchestrator's next hooks](/docs/en/self-hosted-environments-reference). After you change the hook, check each stuck session's status in the **Activity** tab:

* **Queued**: the session gets its next spawn request on its own
* **Failed**: select **Retry** on it as an Owner, or have its user send it a new message

#### Make on-demand runners exit when idle

By default, a runner your hook starts doesn't exit when its session's turn finishes, so the workload you submitted keeps running. To make runners exit, have your hook pass these [runner flags](/docs/en/self-hosted-environments-reference):

| Flag, with an example value | Pass it to | What it does |
| :- | :- | :- |
| `--release-idle-session-min 30` | Every runner your hook starts | The runner releases its session after that many idle minutes and then exits 0. The session resumes when its user sends their next message, but [work it hadn't pushed is gone](/docs/en/self-hosted-environments-deploy). [Hold a session](/docs/en/self-hosted-environments-deploy) for processes it left running. |
| `--kill-session-after-min 480` | Every runner your hook starts | Limits each session to that many minutes, as a backstop for [sessions that don't count as idle](/docs/en/self-hosted-environments-deploy), so set it above your longest expected session |
| `--exit-if-unused-min 60` | Standby runners, which your hook starts for pre-warming requests | A standby that never takes a session exits after that many minutes. If you set [`--min-idle`](/docs/en/self-hosted-environments-reference), you get a replacement unless the standby was surplus, so use a value well above your boot time. |

Remove the workload when the runner exits, for example by setting `ttlSecondsAfterFinished` on a Kubernetes Job or by having the VM's start script delete the VM afterwards.

#### Send a background process's output to a file

If your `spawn-runner` hook leaves a process running in the background, send that process's output to a file that the hook's user can create. For example, append `>> "$HOME/claude-runner.log" 2>&1` to the command that starts the process, ahead of any `&`. This hook line shows where the redirect goes, with `your-background-command` standing in for the command your hook backgrounds:

```bash theme={null}
your-background-command >> "$HOME/claude-runner.log" 2>&1 &
```

Without the redirect, the process writes to the hook's stdout and stderr:

* About a second after the hook exits, the orchestrator logs `exited, but a process it started still has the hook's stdout or stderr open`. From that line on, it logs up to 64 KB more of that output under `[runner:hook:spawn-runner:after-exit jti=<order id>]` and then drops the rest.
* Once the orchestrator exits, the process's writes there fail.

A runner your hook starts itself runs sessions on the orchestrator host, which holds the [environment secret](/docs/en/self-hosted-environments-deploy).

Before v2.1.305, a hook that had exited still reached [`--hook-timeout`](/docs/en/self-hosted-environments-reference) while a process it started had the hook's stdout or stderr open, shown as:

* **Activity tab**, in a failed session's spawn error: `spawn-runner hook timed out after 60000ms`, or the last lines on the hook's stderr.
* **Orchestrator log**: `timed out after 60000ms, sending SIGTERM to process tree`.

#### Exit the hook without waiting for the runner

If every on-demand runner stops about 60 seconds after its hook starts, and your hook runs again for the same session, check whether the hook waits for the runner. The 60 seconds are the default [`--hook-timeout`](/docs/en/self-hosted-environments-reference), so if you set your own, runners stop that long after the hook starts.

A hook that starts `claude self-hosted-runner` on the orchestrator's host and waits for it, in the foreground or with `wait`, is still running when `--hook-timeout` ends. The orchestrator then stops the hook and the processes running under it, including that runner and the session's Claude process, so a turn that's still running is cut off.

* **To confirm that the timeout is what stops your runners**: look in the orchestrator's log for `timed out after 60000ms, sending SIGTERM to process tree` on every spawn request. The `60000` is your `--hook-timeout` in milliseconds.
* **To fix it**: have the hook submit the runner to your platform and exit 0. If you raise `--hook-timeout` instead, the runner only stops later.

#### Keep transient failures retryable in a shell hook

In a shell hook that uses `set -e`, a failure that a retry could have cleared can block the session. The hook stops at the failing command and exits with that command's own status, and the orchestrator applies the exit-code contract to that status. Many failures return a status of 2 or higher, such as `127` when a command isn't installed and `22` from `curl --fail` on an HTTP error, so they block the session at its first failure.

A session the hook has already blocked stays blocked until a user sends it a new message or an [Owner](/docs/en/cloud-environments) selects **Retry** on it in the environment's **Activity** tab.

To turn such a failure into exit 1 instead, put these lines directly below the hook's `#!` line, above anything that can fail:

```bash theme={null}
set -e
PERMANENT=; permanent() { printf '%s\n' "$*" >&2; PERMANENT=1; exit 2; }
trap 'rc=$?; [ "$rc" -eq 0 ] || [ -n "${PERMANENT:-}" ] || exit 1' EXIT
```

These lines change how the rest of the hook behaves, so check it for each of these patterns after you add them:

* **Bare `exit 2` or higher**: with the trap set, it becomes exit 1. For an error that no retry can fix, call `permanent` with the reason instead, such as `permanent "namespace claude-runners does not exist"`. Call it in the main shell, not inside `$( )`, `( )`, or a pipe.
* **`exec`**: don't start the hook's last command with `exec`, because `exec` replaces the shell and the trap doesn't run.
* **Second `EXIT` trap**: a second `trap ... EXIT` replaces the first, so merge the two into a single trap. Put your cleanup commands directly after `rc=$?;` and end each with `|| true;`. Cleanup then runs on failure as well as on success, and a failing cleanup command doesn't set the hook's exit status. This merged trap shows the shape, with `your-cleanup-command` standing in for your own:

  ```bash theme={null}
  trap 'rc=$?; your-cleanup-command || true; [ "$rc" -eq 0 ] || [ -n "${PERMANENT:-}" ] || exit 1' EXIT
  ```
* **Commands that are allowed to fail**: if the hook didn't use `set -e` before, it now stops at the first command that returns non-zero, such as a lookup that finds nothing. If the hook acts on the result, make that command the condition of an `if`. If it ignores the result, follow the command with `|| true`.
* **The command that submits the workload**: don't follow it with `|| true`. With `|| true`, the hook exits 0 even when your platform refuses the submit, for example over quota, and the session waits for a runner that was never started.

  Name the workload after `CLAUDE_RUNNER_ORDER_ID`, as the hook's first rule (section: The spawn-runner hook) says. An already-exists answer is then a redelivery of the same request, so treat that answer alone as success. For anything else, print the answer to stderr and exit 1, or call `permanent` if no retry can fix it. This example does that for `kubectl create`, with a `job.yaml` that holds only the workload:

  ```bash theme={null}
  if ! out=$(kubectl create -f job.yaml 2>&1); then
    case "$out" in
      *AlreadyExists*) ;;
      *) printf '%s\n' "${out:-kubectl create failed}" >&2; exit 1 ;;
    esac
  fi
  ```

  The orchestrator's log then shows that message. If the hook creates other objects, name each after the order ID, give it its own command, and treat its already-exists answer as success in the same way. For an object that holds a secret, print a fixed message in place of the command's output.

To confirm the trap works, add a line directly below the `trap` line that calls a command that doesn't exist, such as `no-such-command`. Run the hook file from your shell and check that `echo $?` prints `1`, then remove the line.

#### Find out why a spawn request was sent

Your hook receives the reason for each spawn request in `CLAUDE_RUNNER_SPAWN_REASON`, so you can log why the hook ran, together with `CLAUDE_RUNNER_SESSION_UUID`. Requires Claude Code v2.1.318 or later on the orchestrator. Read it as `"${CLAUDE_RUNNER_SPAWN_REASON:-}"`, because it can be unset, and start the runner whatever the value is. If your hook branches on it, keep a default branch, because Anthropic can add values.

To find the reason for earlier requests, search the log of every orchestrator replica for `session=` and the session's `CLAUDE_RUNNER_SESSION_UUID`, not its `session_...` ID. The `ok session=` and `nack session=` lines show the value of `CLAUDE_RUNNER_SPAWN_REASON` after `reason=`, or `reason=-` if it was unset:

* **`[runner:orchestrator] ok session=`**: the hook exited 0
* **`[runner:orchestrator] nack session=`**: the orchestrator is reporting a failed spawn request to Anthropic

Each value gives only the last cause that Anthropic recorded for the session, not its history:

| Value | What happened | What to check |
| :- | :- | :- |
| `session_created` | This is the first spawn request for a new session | Nothing. Don't rely on it to spot a session's first request, because the first request your hook sees can carry `runner_lost` after a fixed-fleet or standby runner held the session. |
| `no_runner_registered` | No runner registered for the previous request within `--expected-spawn-seconds`, and Anthropic recorded no failure report for it | `stop: no nack for session=` or `nack failed session=` among the session's earlier lines means that no failure report was recorded. Read any hook error before it, and if the orchestrator was stopping, see Stop or restart the orchestrator. After an `ok session=` line, check that its runner started and registered within `--expected-spawn-seconds`. If no replica logged the request, check your orchestrators for restarts and `poll failed` lines. |
| `hook_failed` | Your orchestrator reported that the previous request failed and can be retried, for example because your hook exited 1 or was still running when `--hook-timeout` ended. The value is the same when your orchestrator returns a request to Anthropic without running the hook, for example while the orchestrator is stopping. | Find the session's last `[runner:orchestrator] nack session=` or `stop: handing back session=` line before this request. The spawn error that the orchestrator sent follows the `reason=` value and can continue onto the following lines. A `handing back session=` line means that the orchestrator was stopping and didn't run the hook, so the hook has nothing to fix. |
| `runner_lost` | The runner that held the session stopped reporting to Anthropic, deregistered, or was deleted | Find what stopped the runner or cut it off from Anthropic, such as a node eviction, an out-of-memory kill, a spot reclaim, or your own rollout or scale-down |
| `runner_reported_failure` | The previous runner reported that the session failed on it, for example during checkout | Read the previous runner's log. If many sessions get this value, check the image and the repository setup. |
| `resumed` | The session was paused and now needs a runner again. For example, its runner released it under `--release-idle-session-min` (section: Make on-demand runners exit when idle), and later it received a new message. | Nothing |
| `requeued` | The session was put back in the queue, for example when an Owner selected **Retry** or a blocked session received a new message | If the same session keeps getting this value, read the error on its `nack session=` lines. If its hook exited 0, read the runner's log. |
| `server_retry` | Anthropic gave up on the previous request or on starting the session on its runner, and is retrying. Your hook didn't fail. | Nothing for a single request. If the value keeps appearing, on one session or across many, report it to [your Anthropic account team](/docs/en/self-hosted-environments-deploy). |
| `prewarm` | This is a pre-warming request, with no session yet | Nothing |

### Stop or restart the orchestrator

To stop or restart the orchestrator without cutting off running `spawn-runner` hooks, start it with [`--shutdown-drain-sec`](/docs/en/self-hosted-environments-reference). On `SIGTERM` it then gives running hooks up to the number of seconds you set to finish. To choose the value and set up your process supervisor to match, see Size `--shutdown-drain-sec` and the orchestrator's stop timeout.

This start command allows 70 seconds:

```bash theme={null}
claude self-hosted-runner orchestrator \
  --environment-secret-file /etc/claude/environment-secret \
  --hooks-dir /etc/claude/hooks \
  --shutdown-drain-sec 70
```

The orchestrator exits once the poll already sent and every hook have finished. When the `--shutdown-drain-sec` seconds are up, hooks still running get `SIGTERM` and the orchestrator exits. A second `SIGTERM` or any `SIGINT` does the same without waiting. The log line containing `[runner:orchestrator] stop summary:` counts hooks and spawn requests by how each one ended.

If you send `SIGTERM` or `SIGINT` to an orchestrator without `--shutdown-drain-sec`, each running hook gets `SIGTERM` immediately, and Anthropic isn't told that the hook was stopped. A session whose runner didn't get started can then sit in the queue until Anthropic re-requests it (section: The spawn-runner hook), which happens once `--expected-spawn-seconds` has passed, 120 seconds by default.

> [!NOTE]
>
> `--shutdown-drain-sec` requires Claude Code v2.1.299 or later. An older version exits at startup with `error: unknown flag --shutdown-drain-sec`.

#### Size `--shutdown-drain-sec` and the orchestrator's stop timeout

At default settings, use [`--shutdown-drain-sec 70`](/docs/en/self-hosted-environments-reference) with a stop timeout of 85 seconds, meaning `terminationGracePeriodSeconds: 85` on Kubernetes or `TimeoutStopSec=85` under systemd. If you changed `--hook-timeout`, scale both:

* **`--shutdown-drain-sec`**: at least `--hook-timeout` plus 10 seconds, so a hook that started right before `SIGTERM` can still finish
* **Stop timeout**: at least `--shutdown-drain-sec` plus 15 seconds. The orchestrator logs this figure at startup: look for the line that contains `shutdown drain:`.

Have your process supervisor send a single `SIGTERM`, to the orchestrator process alone, because a second one cuts the `--shutdown-drain-sec` wait short. If you leave systemd's default [`KillMode=control-group`](/docs/en/self-hosted-environments-deploy) in place, the hooks get `SIGTERM` too, and a hook can die before it submits its workload. Before you change `KillMode`, check how your `spawn-runner` hook starts runners:

* **If your hook submits its workload to a platform and exits**: run the orchestrator as the unit's main process and set `KillMode=mixed`, which sends `SIGTERM` to that process alone.
* **If your hook starts runners as processes in the orchestrator's own unit**: `KillMode=mixed` sends those runners no `SIGTERM`. Instead systemd later sends them `SIGKILL`, so they exit without draining their sessions or running their `post-session` hook.

### Serve orchestrator health endpoints on loopback only

To serve the orchestrator's [`/healthz`](/docs/en/self-hosted-environments-reference) and [`/metrics`](/docs/en/self-hosted-environments-reference) endpoints on `127.0.0.1` only, start it with the [`--health-host 127.0.0.1`](/docs/en/self-hosted-environments-reference) flag. Both endpoints answer without credentials, and by default the orchestrator serves them on every network interface. If you set the flag, a process that shares the orchestrator's loopback interface, such as another container in its pod, can still read them.

Clients that connect to the health port over the network stop working, so check each one before you set the flag, starting with Prometheus and your Kubernetes probes:

* **Prometheus**: if Prometheus scrapes the orchestrator from another pod or host, leave the flag unset and limit access to the health port with your own network controls.
* **Kubernetes probes**: replace `httpGet` and `tcpSocket` probes of the health port with `exec` probes that request `127.0.0.1`. Kubernetes restarts a container whose liveness probe fails.

The following `exec` liveness probe runs `curl` in the orchestrator's container to request `/healthz` on port `8080`, the `--health-port` default, so your image needs `curl`:

```yaml theme={null}
livenessProbe:
  exec:
    command: ["curl", "-fsS", "--noproxy", "*", "127.0.0.1:8080/healthz"]
```

Keep the `--noproxy "*"` option so that `curl` ignores proxy variables such as `http_proxy`.

## Send model requests to Bedrock or Agent Platform

If your organization needs model requests to go through its own AWS or Google Cloud account, configure the runner for [Amazon Bedrock](/docs/en/amazon-bedrock) or [Google Cloud's Agent Platform, formerly Vertex AI](/docs/en/google-vertex-ai). Sessions that the runner starts then call the model in your cloud account, with your cloud credentials.

The runner still polls Anthropic for sessions, and each session still sends its event stream to `api.anthropic.com`. The event stream carries prompts, responses, and tool results. The plan requirement and the Zero Data Retention exclusion in [Availability and limitations](/docs/en/self-hosted-environments) still apply.

Sessions are routed to an environment, not to a runner, and a requeued or resumed session can run on a different runner. Configure every runner in the environment the same way. Before you start, read what differs on these providers (section: What differs from sessions on the Anthropic API).

**1. Prepare the cloud account and your egress rules**

Set up model access, a narrowly scoped policy or role, and network access:

* **Amazon Bedrock**: [submit use case details](/docs/en/amazon-bedrock), then create the policy in [IAM configuration](/docs/en/amazon-bedrock), limiting `bedrock:InvokeModel` and `bedrock:InvokeModelWithResponseStream` to the inference profiles your sessions use and the foundation models behind them
* **Agent Platform**: [enable the API](/docs/en/google-vertex-ai) and [request model access](/docs/en/google-vertex-ai), then create the custom role that [IAM configuration](/docs/en/google-vertex-ai) describes, with only `aiplatform.endpoints.predict`
* **Egress**: allow your provider's endpoints through your egress rules. See [Network requirements](/docs/en/self-hosted-environments-deploy). If sessions can't reach them, Claude Code can keep retrying for hours before the session shows an error.

**2. Give sessions narrowly scoped credentials**

Attach the policy or role from step 1 to an identity that can do nothing else. For the methods Claude Code accepts, see [Configure AWS credentials](/docs/en/amazon-bedrock) and [Configure GCP credentials](/docs/en/google-vertex-ai).

> [!WARNING]
>
> Anyone who can get code to run in a session, including through prompt injection, can use these credentials at your cost for as long as the credentials are valid. Claude Code runs inside the session, so the credential it calls the model with has to be readable there.
>
> The shell commands Claude runs, your [Claude Code hooks](/docs/en/hooks), and stdio MCP servers inherit the session's environment and run as the same user as Claude Code. As a result, they can read credential variables and credential files.
>
> When you [harden your deployment](/docs/en/self-hosted-environments-deploy), you keep host credentials out of sessions, but you can't keep this credential out. Give the identity behind it nothing beyond the policy or role from step 1.

Check the method you choose against these runner behaviors:

* **Metadata endpoint**: if you deny sessions the [cloud metadata endpoint](/docs/en/self-hosted-environments-deploy) outright, credentials served from it, such as an instance profile, don't reach Claude Code either. A file-based web identity, such as IAM Roles for Service Accounts (IRSA) on Amazon EKS or a Workload Identity Federation credential file, doesn't depend on it.
* **Renewal**: a session can outlive a credential, so use a method that renews itself, such as a file-based web identity
* **Wrapper script**: credential values your wrapper script (section: Provision credentials scoped to the session creator) exports aren't renewed while Claude Code runs, so for a long session, use a method that renews itself. Claude Code reads AWS credentials from its environment, so if your wrapper already exports AWS credentials for other work, Claude Code can sign model requests with them.

**3. Set one provider's variables in the runner's environment**

Set exactly one provider's variables where you set the runner's other environment variables, such as the container spec or service unit, then restart the runner. The examples show them as shell exports. With on-demand runners, set them on the workload your `spawn-runner` hook starts.

Start these runners with [`--confine-repo-settings enforce`](/docs/en/self-hosted-environments-deploy). It refuses sessions on repositories whose committed settings it flags, so run in the default `warn` mode first and clear what it logs.

> [tab] Amazon Bedrock
>
> Replace the region with your own:
>
> ```bash theme={null}
> export CLAUDE_CODE_USE_BEDROCK=1
> export AWS_REGION=us-east-1
> ```
>
> For how Claude Code resolves the region, see [Configure Claude Code](/docs/en/amazon-bedrock). For which inference profile prefix Claude Code uses for your region, see [Cross-region inference profile prefixes](/docs/en/amazon-bedrock).

> [tab] Google Cloud's Agent Platform
>
> Replace the region and project ID with your own:
>
> ```bash theme={null}
> export CLAUDE_CODE_USE_VERTEX=1
> export CLOUD_ML_REGION=global
> export ANTHROPIC_VERTEX_PROJECT_ID=YOUR-PROJECT-ID
> ```
>
> To choose a region, see [Region configuration](/docs/en/google-vertex-ai).

**4. Check that the variables reached a session**

Your own shell on the host is a different process, so check from inside a session. Start one in the environment and ask Claude to run this command:

```bash theme={null}
env | grep -E 'CLAUDE_CODE_USE_(BEDROCK|VERTEX)'
```

A line that sets `CLAUDE_CODE_USE_BEDROCK` or `CLAUDE_CODE_USE_VERTEX` to `1` means the variable reached the session. If both appear, Claude Code uses Amazon Bedrock. No output means neither reached it.

The command shows configuration, not traffic. To confirm the requests themselves, look for them in your cloud account's own metrics or request logs. If the first message fails instead, see troubleshooting for [Amazon Bedrock](/docs/en/amazon-bedrock) or [Agent Platform](/docs/en/google-vertex-ai).

### What differs from sessions on the Anthropic API

A session that sends model requests to Amazon Bedrock or Google Cloud's Agent Platform differs from a session on the Anthropic API in these ways:

* **Policy from claude.ai**: [server-managed settings](/docs/en/server-managed-settings) don't reach these sessions. Neither do the organization policies an Owner sets in Claude Code admin settings, so Claude Code doesn't enforce them inside the session. Put the rules you rely on in the runner image's [managed settings file](/docs/en/managed-settings).
* **Account skills and plugins**: these sessions don't download the skills or plugins enabled for a person's claude.ai account. See How each session's config is assembled.
* **Files**: files that developers attach to a session in claude.ai or the mobile or desktop app don't reach it, and Claude can't send files back with the [`SendUserFile` tool](/docs/en/tools-reference). Put input files in the repository or on the runner instead.
* **Model selection**: Anthropic's control plane sends each session's model, and when a session starts without one, Claude Code uses its default for the provider. You can't choose the model with `ANTHROPIC_MODEL` or `ANTHROPIC_DEFAULT_MODEL` in the runner's environment, but you can pin what an alias resolves to:
  * **`ANTHROPIC_MODEL` and `ANTHROPIC_DEFAULT_MODEL`**: the runner removes them from the environment it passes to sessions, even though the provider pages' examples set `ANTHROPIC_MODEL`.
  * **Per-family pinning variables**: the variables in Pin model versions for [Amazon Bedrock](/docs/en/amazon-bedrock) and [Agent Platform](/docs/en/google-vertex-ai) do reach sessions. They decide what an alias such as `opus` resolves to, not what a full model ID resolves to.
* **Models your account doesn't serve**: a session can fail on a message with an error that names the model. Enable the models your developers can choose, the background model described in Pin model versions, and the classifier model that [auto mode](/docs/en/permission-modes) uses. On Amazon Bedrock, allow each of them in your policy.
* **Web search and fast mode**: [web search](/docs/en/tools-reference) isn't available on Amazon Bedrock, and [fast mode](/docs/en/fast-mode) isn't available on either provider. For other capabilities that differ by provider, see [CLI capabilities that vary by provider](/docs/en/feature-availability).

## MCP servers

To make [MCP servers](/docs/en/mcp) available in every session, add them at image build time with the same `claude mcp add` command used on a desktop install. If your runner is a bare process rather than a container, run the same command as the runner's user on the host, then restart the runner: it reads host config once at startup. The `--scope user` flag is required; the default local scope writes under a per-directory key that the runner doesn't seed into sessions. For example, in your Dockerfile:

```dockerfile theme={null}
RUN claude mcp add --scope user sidecar -- /usr/local/bin/mcp-sidecar
RUN claude mcp add --scope user --transport http internal http://mcp-gateway.svc.cluster.local:8080
```

The runner snapshots the host's config once at startup. The snapshot captures the `mcpServers` key from the host's `.claude.json`, which lives next to rather than inside `~/.claude/`, and the runner seeds only that key into each session's isolated config; account state and project history are dropped. To confirm the servers reached sessions, start a session on the environment and ask Claude to list its MCP tools; the runner also logs a startup warning for any captured entry whose `type` it doesn't recognize and drops the entry, so you can see why that server is missing from sessions. When `SELF_HOSTED_RUNNER_HOST_CONFIG_DIR` is set, the runner reads `.claude.json` from that directory instead, so pointing the variable at an empty directory disables MCP seeding too.

Claude Code also loads MCP servers from other sources:

* The enterprise-scope [managed MCP file](/docs/en/managed-mcp) at its standard system path: `/etc/claude-code/managed-mcp.json` on Linux runner hosts, `/Library/Application Support/ClaudeCode/managed-mcp.json` on macOS hosts. See [exclusive control with managed-mcp.json](/docs/en/managed-mcp) for the precedence rules.

  When this file is on the runner host, Claude Code skips the MCP servers Anthropic's control plane delivers, including claude.ai connectors, apart from [a few exceptions](/docs/en/managed-mcp). To see which it skipped, look for a warning on the session child's stderr, which the runner records at the `debug` log level.

  Before v2.1.229, those sessions exited at startup with `You cannot dynamically configure MCP servers when an enterprise MCP config is present`.
* The [`managedMcpServers`](/docs/en/settings-reference) key in [managed settings](/docs/en/managed-settings) on the runner host: provides HTTP and SSE servers without taking exclusive control, so servers from the other sources still load. Requires Claude Code v2.1.259 or later.
* `<repo>/.mcp.json`: project scope. Outside a [project](/docs/en/claude-projects) thread, commit the file to the repository, and its servers are auto-approved in cloud sessions. In a session with several repositories, at most one repository's file loads (section: Repository settings in sessions with several repositories). With [`--trust-workspace false`](/docs/en/self-hosted-environments-reference), sessions skip the file's servers unless settings the repository doesn't commit approve them, such as [`enabledMcpjsonServers`](/docs/en/settings-reference) in the host's `~/.claude/settings.json`. Requires Claude Code v2.1.319 or later.
* A [`--mcp-config`](/docs/en/cli-reference) file from your wrapper script: append the flag after `"$@"`, as in `exec "$CLAUDE_RUNNER_CLAUDE_BIN" "$@" --mcp-config /etc/claude/mcp.json`. To keep that file's servers running when the session's delivered servers are updated mid-session, have your wrapper pass the full environment (section: Wrapper scripts) to the child, as `exec` does. Before v2.1.299, the stdio, HTTP, and SSE servers in that file shut down at the first such update that didn't name them.

When connector delivery is enabled for your organization, Anthropic's control plane delivers the connectors you've configured on claude.ai to interactively-created sessions through server-provided MCP configuration, routed through `api.anthropic.com`. Sessions created programmatically, such as [CLI dispatches](/docs/en/self-hosted-environments-testing), don't receive connector delivery; give them MCP servers through any of the other sources this section lists instead. The child's OAuth token doesn't carry a scope for fetching connectors directly, so the child doesn't attempt that fetch itself; delivery is server-driven.

> [!NOTE]
>
> In a session that received a connector, a server of the same name from the host's `.claude.json` or a repository's `.mcp.json` isn't connected. To use both, give your server a different name.

`settings.json` doesn't carry MCP server definitions, and there is no top-level `mcpServers` field in the settings schema. In managed settings, provide servers with the [`managedMcpServers`](/docs/en/settings-reference) key instead.

Sessions inherit the runner's environment, so set [`ENABLE_TOOL_SEARCH`](/docs/en/mcp) there to control MCP tool search for every session a runner spawns; the MCP page covers the values.

### Wait for MCP servers before the first turn

A self-hosted session waits briefly for MCP servers that are still connecting, at two separate points. A server that misses a wait has its tools missing when the first turn starts, and they become available later with no action on your part. The two waits are:

* **Session startup**: before the tool list is first taken, the session waits up to 5 seconds by default for an HTTP or SSE server whose entry sets [`alwaysLoad: true`](/docs/en/mcp), or for all servers when you set [`MCP_CONNECTION_NONBLOCKING=0`](/docs/en/env-vars) in the runner's environment. HTTP and SSE servers otherwise connect in the background. While the session waits here, it's slower to initialize. [`MCP_CONNECT_TIMEOUT_MS`](/docs/en/env-vars) changes the 5-second default.
* **First turn**: after the message arrives, the first turn waits up to 2 seconds for stdio servers that are still connecting. While the session waits here, the first reply is slower. To change how long this wait lasts, set [`CLAUDE_CODE_MCP_STARTUP_WAIT_MS`](/docs/en/env-vars) in the runner's environment. It doesn't change which servers the wait covers. Requires Claude Code v2.1.274 or later.

`claude mcp add` has no `alwaysLoad` flag. To set the key, add the server with `claude mcp add-json` instead, which takes it in the server's JSON and writes it to `.claude.json`. In your Dockerfile:

```dockerfile theme={null}
RUN claude mcp add-json core '{"type":"http","url":"https://mcp.example.com/mcp","alwaysLoad":true}' --scope user
```

If a server's tools don't appear on later turns either, check whether the server reached the session at all, as MCP servers describes.

### Turn off built-in session tools

Anthropic's control plane attaches its own MCP server, named Claude Code Remote, to cloud sessions. Claude uses the server's tools to create [cloud scheduled tasks](/docs/en/routines), start and steer other cloud sessions, attach more repositories, and follow pull request activity.

To turn off the whole server, add a [server-level deny rule](/docs/en/permissions) to your settings. The control plane registers the server under one of three names, depending on how the session was created. Claude Code matches the name in a rule exactly, including case, so write the rule once per name as shown:

```json theme={null}
{
  "permissions": {
    "deny": [
      "mcp__Claude_Code_Remote",
      "mcp__claude-code-remote",
      "mcp__bf7c680d-5fdc-5ef4-b4a0-abadb619bf0a"
    ]
  }
}
```

A rule that names the whole server covers tools the server gains later too. To turn off one tool and keep the rest, append two more underscores and the tool name to each rule, as in `mcp__Claude_Code_Remote__add_repo`. To block the server from connecting at all rather than removing its tools, add the three names without the `mcp__` prefix as `serverName` entries under [`deniedMcpServers`](/docs/en/managed-mcp) instead.

Put the rules in [server-managed settings](/docs/en/server-managed-settings) to reach sessions with no change to the runner, or in `~/.claude/settings.json` on the runner. On a runner that sends model requests to Bedrock or Agent Platform (section: Send model requests to Bedrock or Agent Platform) or serves Claude Tag channel sessions, use that file, because server-managed settings don't reach those sessions. Permissions and tool approval explains how settings on the runner reach sessions.

To confirm the rules took effect, start a session on the environment and ask Claude to list its MCP tools. Claude Code removes a denied tool from Claude's context, so the denied tools are absent from its answer.

> [!NOTE]
>
> If you block the `claude-code-remote` server with a `managed-mcp.json` file, the `disableSideloadFlags` setting, or an `allowedMcpServers` list, new sessions still load its repository tools. These can include `add_repo`, `check_repo_access`, `list_repos`, and `register_repo_root`. To remove them, add the deny rules in this section. Requires Claude Code v2.1.301 or later.

## Prompt sessions to push their work

Anthropic-hosted sessions run a [`Stop` hook](/docs/en/hooks), the Claude Code hook that runs when Claude finishes responding, that prompts Claude to commit and push its work. The runner doesn't install one. Without it, a session that ends with uncommitted changes leaves that work only on the runner's disk, and the **Create PR** button in claude.ai/code stays inactive until the branch exists on the remote.

The reference implementation below has two parts. Merge the settings block into `~/.claude/settings.json` on the runner host, which the runner seeds into every session, and save the script as `~/.claude/hooks/stop-hook-nudge.sh` on the runner host and make it executable:

```json theme={null}
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "timeout": 10,
            "command": "\"$CLAUDE_CONFIG_DIR/hooks/stop-hook-nudge.sh\""
          }
        ]
      }
    ]
  }
}
```

```sh theme={null}
#!/bin/sh
# Stop-hook reference implementation for self-hosted runners.
#
# Nudges Claude once per turn if the project directory has uncommitted
# changes OR unpushed commits, so work isn't lost when an idle session
# is released and so the "Create PR" button on claude.ai/code lights up.
#
# Runner-level (no repo changes): drop this file at ~/.claude/hooks/ on
# the runner host and merge the accompanying Stop-hook settings block
# into ~/.claude/settings.json — the runner seeds both into every session.
# Repo-level alternative: commit to <repo>/.claude/hooks/ and change the
# settings.json command path to $CLAUDE_PROJECT_DIR/.claude/hooks/.
#
# stdin: hook JSON payload (see https://code.claude.com/docs/en/hooks)
# stdout: {"decision":"block","reason":"..."} to nudge, or nothing to allow stop.

# Re-entry guard: the harness sets stop_hook_active=true when re-invoking
# the Stop hook after a block. Bail so we only nudge once per turn. The
# harness emits compact JSON (no space after the colon), which this
# pattern relies on; use jq if you need a whitespace-tolerant check.
in=$(cat)
case "$in" in *'"stop_hook_active":true'*) exit 0 ;; esac

d="$CLAUDE_PROJECT_DIR"

# Hardening: this script runs outside Claude Code's Bash sandbox, so its git
# calls skip some features that can start a program named in the checkout's
# git settings. They don't skip them all, so don't count on the sandbox alone.
GIT_OPTIONAL_LOCKS=0
export GIT_OPTIONAL_LOCKS
git() { command git -c core.fsmonitor= -c core.hooksPath=/dev/null "$@"; }

# Not a git repo → nothing to nudge.
git -C "$d" rev-parse --git-dir >/dev/null 2>&1 || exit 0

# No remote → "push to the remote" is unsatisfiable; bail.
[ -z "$(git -C "$d" remote 2>/dev/null)" ] && exit 0

# Uncommitted changes (staged, unstaged, or untracked). Exclude .claude/
# entirely — operator-seeded settings and CLI-written runtime state
# (scheduler lock, worktrees, routine state) live there and neither is
# "uncommitted work" the model needs to push.
s=$(git -C "$d" status --porcelain --ignore-submodules=dirty -- . ':(exclude).claude/' 2>/dev/null)
if [ -n "$s" ]; then
  printf '{"decision":"block","reason":"There are uncommitted changes in the repository. Please commit and push these changes to the remote branch."}'
  exit 0
fi

# Unpushed commits. Count commits on HEAD not reachable from any
# remote-tracking ref or FETCH_HEAD. This works uniformly for:
#   - init+fetch checkouts (runner default: only FETCH_HEAD exists)
#   - clone-based checkouts (origin/* exist)
#   - the runner default: the child starts on the session's outcome
#     branch, which the runner creates after checkout
#   - detached HEAD, when a custom setup skips that branch creation
# With no reference point at all (never fetched), stay silent rather
# than false-positive on a read-only turn.
base=""
git -C "$d" rev-parse --verify -q FETCH_HEAD >/dev/null && base="FETCH_HEAD"
if [ -z "$base" ] && [ -z "$(git -C "$d" for-each-ref --count=1 refs/remotes/origin 2>/dev/null)" ]; then
  exit 0
fi
# shellcheck disable=SC2086  # $base is either "" or "FETCH_HEAD", intentional word-split
unpushed=$(git -C "$d" rev-list HEAD --not $base --remotes=origin --count 2>/dev/null) || unpushed=0
if [ "$unpushed" -gt 0 ]; then
  # The branch name is not trusted text, so the message leaves it out.
  # $unpushed is a count from git rev-list, or 0.
  # With -q, symbolic-ref exits 1 on a detached HEAD.
  git -C "$d" symbolic-ref -q HEAD >/dev/null 2>&1
  if [ $? -eq 1 ]; then
    printf '{"decision":"block","reason":"There are %s unpushed commit(s) on a detached HEAD. Please create a branch and push it to the remote repository."}' "$unpushed"
  else
    printf '{"decision":"block","reason":"There are %s unpushed commit(s) on the branch checked out in the project directory. Please push these changes to the remote repository."}' "$unpushed"
  fi
  exit 0
fi

exit 0
```

The hook prompts Claude to commit and push before the session ends, and stays silent when the directory isn't a git repository or has no remote. For a session with several repositories, see what `$CLAUDE_PROJECT_DIR` names (section: Repository settings in sessions with several repositories).

The Stop hook only prompts Claude. For the commit and push to work, set up:

* **A git identity**: set `user.name` and `user.email` in your runner image, or start the runner with [`--configure-git`](/docs/en/self-hosted-environments-deploy)
* **Push credentials**: use [Anthropic-managed git](/docs/en/self-hosted-environments-deploy), or supply credentials as [Ship git config in your image](/docs/en/self-hosted-environments-deploy) describes
* **For resumed sessions**: set [`--push-outcome-on-release`](/docs/en/self-hosted-environments-reference) on every runner in the environment. A resumed session then starts from the commits that Claude pushed to the session's branch. For the flag's limits, see [Resumed sessions lose unpushed work](/docs/en/self-hosted-environments-deploy). Behind a self-hosted Agent Proxy, see [Git and GitHub limits behind a self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy-deploy) before you set the flag.

The Stop hook prompts at most once per turn. If the commit or push fails, the turn still ends. Look for git's error in the session and fix what it names.

On a large checkout, raise `timeout` in the Stop hook settings and restart the runners. The script's `git status` skips `core.fsmonitor`, so it can take longer than the 10 seconds set there. A hook that times out ends the turn with no prompt.

### Submodules and the Stop hook

The Stop hook checks which commit each submodule is on, not the files inside it:

* **A new commit in a submodule**: Claude is prompted until the parent repository records it, even if `.gitmodules` sets `ignore = all` for that submodule
* **Uncommitted files in a submodule**: Claude isn't prompted, so that work stays only on the runner's disk
* **Unpushed commits in a submodule**: the Stop hook doesn't check whether they're pushed, so the parent can point at a commit that nobody else can fetch

### Replace an earlier copy of the Stop hook script

Search your copy of `stop-hook-nudge.sh` for the text `checked out in the project directory`. If the text is missing, replace that earlier copy now with the current script (section: Prompt sessions to push their work) wherever you installed it, then restart the runners. Keep your Stop hook settings, except to raise `timeout` on a large checkout.

If your checkouts have submodules, check how the current script treats them (section: Submodules and the Stop hook). Any prompt about uncommitted files in a submodule stops after you replace the script.

> [!WARNING]
>
> Hooks run outside the [Bash sandbox](/docs/en/sandboxing), so the current script's git calls skip some git features that can start a program named in the checkout's git settings. They don't skip them all. Don't count on the sandbox alone, and isolate sessions as [Harden your deployment](/docs/en/self-hosted-environments-deploy) describes.

## Permissions and tool approval

A self-hosted session has no terminal attached, so an unanswered permission prompt stalls the turn until the user responds in the UI.

Anthropic's control plane sends each session's tool list and permission rules with the work payload. The default configuration pre-approves routine tool calls, including `Bash`. In Accept edits mode, Claude can also [make most file edits](/docs/en/permission-modes) in most cloud sessions without asking. A call that nothing pre-approves prompts through the session UI.

### Pin a permission mode from your wrapper

> [!NOTE]
>
> Only pin auto mode on an environment whose session containers run with [default-deny network egress](/docs/en/self-hosted-environments-deploy) and the rest of the [hardening section](/docs/en/self-hosted-environments-deploy) in place. Routine tool calls, including `Bash` network requests, run without a human in the loop on both the default pre-approved tool set and in auto mode, so the network boundary is what limits where those calls can reach.

To start sessions in [auto mode](/docs/en/permission-modes) until claude.ai/code or another client sets a permission mode for them, pin it from your wrapper script or `command` hook. The runner invokes the wrapper with its own flags as arguments, and Claude Code applies the last `--permission-mode` on the command line, so append yours after `"$@"`:

```bash theme={null}
#!/bin/bash
exec "$CLAUDE_RUNNER_CLAUDE_BIN" "$@" --permission-mode auto
```

Once a client sets a mode, your appended mode no longer applies, even after the session restarts on the runner. claude.ai/code, for example, sets one with the session's first message when its mode dropdown shows Auto, or when someone picked a mode there.

In auto mode, a classifier model reviews actions before they run and blocks the ones it rejects. A call that a [deny rule](/docs/en/permissions) blocks stays blocked in every mode.

### Pre-approve specific tools

To pre-approve specific tools, append `--allowed-tools` with your rules after `"$@"` in your wrapper script, for example `--allowed-tools "Bash(bazel *) Bash(yarn *) mcp__internal__*"`. List flags such as `--allowed-tools` and `--disallowed-tools` accumulate across occurrences rather than overriding, so your rules apply on top of any rules the control plane sends. To narrow, append `--disallowed-tools`, which denies tools even if another rule allows them.

### How each session's config is assembled

A self-hosted runner gives each session its own config directory, seeded from a snapshot of the host's `~/.claude/` that the runner captures once at startup. The `settings.json`, `CLAUDE.md`, hooks, agents, commands, and skills in your runner image apply to sessions as the user-level baseline. If you change config on a running host, the change takes effect only after you restart the runner.

Set `SELF_HOSTED_RUNNER_HOST_CONFIG_DIR` to seed from a different path, or point it at an empty directory to disable seeding.

Sessions also read these settings files:

* **Project settings**: outside a [project](/docs/en/claude-projects) thread, a repository-committed `.claude/settings.json` layers on top of the user-level baseline. In a session with several repositories, at most one repository's file takes effect (section: Repository settings in sessions with several repositories).
* **Managed settings**: sessions read [`managed-settings.json`](/docs/en/settings) from the standard system path in your runner image. For whether its keys apply alongside [server-managed settings](/docs/en/server-managed-settings), see [how Claude Code combines managed sources](/docs/en/managed-settings).

For the order these sources apply in, see [settings precedence](/docs/en/settings).

> [!NOTE]
>
> In a [PR Steward](/docs/en/pr-steward-setup) session, Claude Code loads no `CLAUDE.md` or rules file from the runner. That covers your runner image and the repository's checkout. PR Steward reads the repository's instruction files [from its default branch](/docs/en/pr-steward-pull-requests), so put what it should follow there.

When Anthropic's control plane supplies a session with [Claude Code hooks](/docs/en/hooks), the runner installs them alongside, not over, your own configuration. Requires Claude Code v2.1.229 or later; older runners ignore supplied hooks. The supplied hooks run `python3`, so install `python3` in your [runner image](/docs/en/self-hosted-environments-deploy).

* **Where they land**: the runner writes each supplied hook script to a reserved `hooks/.ccr-launcher/` subdirectory of the session's config directory and registers the scripts in a separate settings file it passes to the session with `--settings`, leaving the seeded `settings.json` and your own scripts at `hooks/<name>` untouched. The runner recreates the reserved subdirectory for each session and doesn't seed host content at `~/.claude/hooks/.ccr-launcher/` into sessions.
* **Who authors them**: the control plane populates the scripts from fixed constants in its own deployment, never from per-session or third-party input.
* **What still governs them**: the [managed settings Claude Code applies](/docs/en/managed-settings). If you set [`disableAllHooks`](/docs/en/settings-reference) there, the supplied hooks don't run. They aren't among the categories [`allowManagedHooksOnly`](/docs/en/settings-reference) keeps loaded.

When a person starts their own session, Claude Code downloads the [skills enabled for their claude.ai account](/docs/en/skills) into that session's config directory. A [cloud scheduled task](/docs/en/routines) run doesn't get its owner's skills, and a session that sends model requests to Bedrock or Agent Platform (section: Send model requests to Bedrock or Agent Platform) doesn't download any. For a skill those sessions need, add it to your runner image or, outside a [project](/docs/en/claude-projects) thread, commit it to the repository's `.claude/skills/`.

Outside [Claude Tag](https://claude.com/docs/claude-tag/overview) sessions, a session in a self-hosted environment runs with [auto memory](/docs/en/memory) off by default. For instructions that should carry across sessions, use the `CLAUDE.md` in your runner image or in the repository.

The runner's snapshot of the host's `~/.claude/` leaves out the `projects/` directory. Auto memory's default storage location is under that directory. If you put memory files there, the runner doesn't seed them into sessions, and they don't turn auto memory on.

#### Seed from a Kubernetes ConfigMap or Secret

To seed sessions from a Kubernetes ConfigMap or Secret on Linux, mount it read-only at the runner's [host config directory](/docs/en/self-hosted-environments-reference), `~/.claude` by default. You can also mount it at or below a Claude Code folder there, such as `hooks/` or `skills/`. Requires Claude Code v2.1.339 or later. For hook scripts, set `defaultMode: 0755` on the volume. Keep credentials out of the volume, because sessions can read its files.

> [!WARNING]
>
> Before you update to v2.1.339 or later, review any ConfigMap or Secret you mount at or below the host config directory. After you update, sessions use the settings, rules, hooks, and `env` in it. If your wrapper script or a hook copies or links files from the volume into a session's `CLAUDE_CONFIG_DIR`, have it add only the files missing there.

### Stop sessions that fail to fetch server-managed settings

To keep a session that fetches [server-managed settings](/docs/en/server-managed-settings) from starting when that fetch fails, set [`forceRemoteSettingsRefresh`](/docs/en/settings-reference) to `true` in the [`managed-settings.json`](/docs/en/settings) in your runner image. A reply from Anthropic's API that your organization has no server-managed settings counts as a successful fetch.

Before you add the key, check whether the environment runs Claude Tag channel sessions or sends model requests to Bedrock or Agent Platform:

* **Claude Tag channel sessions**: leave the key out on runners in an environment that an Owner [routes Claude Tag channels to](/docs/en/cloud-environments). Anthropic's API refuses these sessions' request for server-managed settings, so with the key set they fail to start. Put their rules in the runner image's `managed-settings.json`, which [they still read](/docs/en/managed-settings). To use the key for your other sessions, run those in a separate environment.
* **Bedrock or Agent Platform**: sessions on these providers don't fetch server-managed settings (section: What differs from sessions on the Anthropic API), so they start whether or not you set the key. Enforce your rules from the same `managed-settings.json` instead.

This `managed-settings.json` sets the key:

```json managed-settings.json theme={null}
{
  "forceRemoteSettingsRefresh": true
}
```

Set the key in that file even if you also set it in the claude.ai admin console. A new session has no [cached copy](/docs/en/server-managed-settings) of your server-managed settings, so if you set the key only in the console, the session doesn't have it yet. If its fetch then fails, the session runs without those settings until a later fetch succeeds.

To confirm that a failed settings fetch is why a session didn't start, look at Claude Code's last output (section: Keep stdin and file descriptor 3 attached) in the session or the runner's log. It includes `Your organization requires remote managed settings to load, but they could not be loaded.`

### Repository settings in sessions with several repositories

In a thread in a [project](/docs/en/claude-projects), no repository's `.claude/settings.json` takes effect as project settings and no repository's `.mcp.json` or skills load, wherever the thread starts. To give those threads a skill, add it to your runner image.

In any other session with several repositories, Claude Code reads project settings from the directory the session starts in, so at most one repository's `.claude/settings.json` takes effect as project settings. A hook defined in another repository's file doesn't run, a deny rule in it doesn't apply, and its `env` isn't set.

* **`--capacity 1`, the default, with the built-in checkout**: the session starts in the first repository in its list of repositories. That repository's `.claude/settings.json` takes effect as project settings and its `.mcp.json` (section: MCP servers) loads, and the other repositories' don't.
* **A `--capacity` above one, or a `checkout` hook**: the session starts in a per-session directory that contains the checkouts. No repository's `.claude/settings.json` takes effect as project settings, no repository's `.mcp.json` loads, and [`$CLAUDE_PROJECT_DIR`](/docs/en/hooks) in a hook command is that directory, not a checkout.

Each repository's `CLAUDE.md` loads wherever the session starts. Outside a project thread, its skills load too. The runner passes every repository to Claude Code as an [additional directory](/docs/en/permissions). Outside a project thread, the `enabledPlugins` and `extraKnownMarketplaces` keys can also come from each repository's `.claude/settings.json`. If you start the runner with [`--trust-workspace false`](/docs/en/self-hosted-environments-reference), Claude Code skips both keys. Skipping `enabledPlugins` requires Claude Code v2.1.323 or later.

To run a hook or apply a permission rule in every session, put it in `~/.claude/settings.json` on the runner host. The runner seeds the host file into every session, wherever the session starts. Write a path in a `Read` or `Edit` rule as a `//` absolute or `~/` home-relative [pattern](/docs/en/permissions), because other patterns anchor at the settings source or the current directory.

### Repository-committed permission rules

Don't put a bare `"Edit"`, `"Write"`, or `"NotebookEdit"` entry in a repository-committed `permissions.allow`. A bare file-tool rule matches the tool regardless of path, granting writes anywhere on the host rather than only the workspace, so the runner's write-scope confine guard flags the session; with [`--confine-repo-settings enforce`](/docs/en/self-hosted-environments-reference) it refuses to spawn the session instead of logging and continuing. See the [hardening section](/docs/en/self-hosted-environments-deploy).

How you write a file-tool rule depends on which settings file holds it:

* **Repository-committed settings**: scope the rule to the workspace, such as `"Edit(/**)"`. A single leading slash is relative to the project root.
* **`settings.json` on the runner host**: you can use a bare file-tool rule.

A `defaultMode` of `auto` is only honored from the image-wide or user-level settings file, so a checked-out repository can't grant itself auto mode. For which modes cloud sessions accept and the full rule syntax, see [permission modes](/docs/en/permission-modes).

## What's next

* [Reference](/docs/en/self-hosted-environments-reference): every CLI flag, environment variable, and metric
* [Verify session identity](/docs/en/self-hosted-environments-identity): validate the session token from services outside the runner


Source: https://code.claude.com/docs/en/self-hosted-environments-testing

# Test self-hosted environments end to end

> Verify a self-hosted runner image from CI: dispatch a session with the CLI, read Claude's replies through a Stop hook, and script the full loop.

> [!NOTE]
>
> Self-hosted environments are in public beta on Team and Enterprise plans; [Availability and limitations](/docs/en/self-hosted-environments) covers the enablement path. This page is the CI test recipe; see the [quickstart](/docs/en/self-hosted-environments-quickstart) for setup and [Deploy to production](/docs/en/self-hosted-environments-deploy) for the fleet recipes.

In a [self-hosted environment](/docs/en/self-hosted-environments), Claude Code [cloud sessions](/docs/en/claude-code-on-the-web) run on a runner image you build and maintain. Before rolling a new image to your production environment, drive a full session against a test environment from a script: create a session, read Claude's reply, send a follow-up, and read that reply too. This is the shape of a CI smoke test that verifies your runner image, git access, and any custom tools before you promote a change.

This recipe assumes you've already [set up an environment and a runner](/docs/en/self-hosted-environments-quickstart), and that your CI job starts the runner process on the same host as the test script. A Stop hook you install on the runner writes each turn's final reply to a local file, and the script reads it from there. If your test runners are on separate infrastructure, see Remote test runners.

## Install the capture hook on your test runner

The read-back works through a Claude Code [Stop hook](/docs/en/hooks): when Claude finishes a turn, the hook receives the final assistant message as `last_assistant_message` in its stdin JSON and appends it to `$E2E_REPLY_DIR/<session_id>.txt`. Install it the same way as the [commit-nudge Stop hook](/docs/en/self-hosted-environments-configuration), on the runner host's `~/.claude/`, which the runner seeds into every session.

### Save the hook files

Save the two files below on the runner host:

* The settings block: merge into `~/.claude/settings.json` on the runner host
* The script: save as `~/.claude/hooks/e2e-stop-hook-capture.sh` on the runner host and make it executable

```json theme={null}
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "timeout": 10,
            "command": "\"$CLAUDE_CONFIG_DIR/hooks/e2e-stop-hook-capture.sh\""
          }
        ]
      }
    ]
  }
}
```

```sh theme={null}
#!/bin/sh
# Stop hook for testing a self-hosted environment end to end: writes each
# turn's final assistant reply to $E2E_REPLY_DIR/<session_id>.txt so a
# co-located test driver can read it without calling the Anthropic API.
# Install on the TEST runner only. Requires jq.

# No-op unless the driver is listening. Never fail the turn.
[ -n "${E2E_REPLY_DIR:-}" ] && [ -d "$E2E_REPLY_DIR" ] || exit 0

# CLAUDE_CODE_REMOTE_SESSION_ID is exported in cse_... form; the session
# id the dispatch CLI prints is in session_... form. Same id, different
# prefix.
sid=$(printf '%s' "${CLAUDE_CODE_REMOTE_SESSION_ID:-}" | sed 's/^cse_/session_/')
[ -n "$sid" ] || exit 0

# last_assistant_message is absent when the final assistant turn had no
# text, such as a tool-use-only turn. The `// empty` filter makes that a
# zero-byte write rather than the literal string "null".
jq -r '.last_assistant_message // empty' >> "$E2E_REPLY_DIR/$sid.txt" 2>/dev/null
exit 0
```

### Before you start the runner

The hook has these requirements:

* Install it before you start the runner. The runner snapshots `~/.claude/` once at startup, so a hook added to a running runner takes effect only after a restart.
* Export `E2E_REPLY_DIR` to the runner process. The hook is a no-op when the variable is unset or the directory doesn't exist, so set it wherever you start the runner, such as the systemd unit, pod spec, or CI step. The test script below requires it too.

Install this hook only on runners serving your test environment. It writes every session's final reply to disk whenever `E2E_REPLY_DIR` exists, which is harmless on a throwaway CI runner but not something to carry into a production-environment runner image where the variable might be set by accident.

## Run the test loop

The `--environment` and `--ref` dispatch flags require Claude Code v2.1.224 or later on the machine that runs the script, the same floor as the runner itself. With the hook in place and a runner started on this host, the test script:

1. Creates a session on the test environment with `claude -p "<prompt>" --environment <environment-id> --output-format json`. Run the command from a git checkout so the CLI can auto-detect the repository from the `origin` remote. The optional `--ref <branch>` bases the session's checkout on a named ref. The command exits without waiting for Claude's reply. What it prints tells your script the outcome:
   * **Session created**: one line of JSON such as `{"ok":true,"session_id":"session_...","title":"...","url":"...","pool_id":"..."}`
   * **Session creation failed**: the line `{"ok":false,"error":"..."}`, and the command exits with status 1
   * **Some earlier errors**, such as cloud sessions being unavailable for your organization or a missing prompt: the error on stderr with no JSON line, and the command exits with status 1
2. Waits for the reply to appear in `$E2E_REPLY_DIR/<session_id>.txt`, written by the Stop hook on the runner once the turn completes.
3. Sends a follow-up with `claude -p "<message>" --cloud <session_id> --output-format json` (see [Send a follow-up message to a running session](/docs/en/claude-code-on-the-web)), which posts a user event to the existing session and exits.
4. Waits for the follow-up's reply the same way as step 2.

### `--environment` dispatch behavior

Claude Code creates the session, prints the session ID and a link to it, and exits.

The flag takes precedence over the [`remote.defaultEnvironmentId`](/docs/en/settings-reference) setting. It doesn't support `--output-format stream-json`, and can't be combined with flags that resume, attach to, or preconfigure a session, such as `--resume`, `--continue`, `--teleport`, `--session-id`, or `--init-only`. `--cloud` is rejected with a session ID or URL, and in non-interactive runs when it carries a description. A bare `--cloud` is treated as absent. From a terminal, you can pass the task as the `--cloud` description instead of a positional prompt.

## Example script

The example script runs on the same machine as the test runner. Before you run it, prepare that machine:

* **Repository checkout**: run the script from a git checkout of the repository you want the session to work in.
* **Runner**: start a runner on this host with the capture hook installed and `E2E_REPLY_DIR` exported.
* **Sign-in**: sign in with a claude.ai account on the machine that runs the script, as Authenticate from CI describes.
* **Environment ID**: set `CLAUDE_TEST_ENVIRONMENT_ID` to your test environment's `ccpool_...` ID, shown in the environment's detail dialog on the admin page or returned by the create-environment call (section: Create a dedicated test environment).

The script below runs the full loop against `$CLAUDE_TEST_ENVIRONMENT_ID` and asserts on a sentinel phrase in each reply.

```bash theme={null}
#!/usr/bin/env bash
# End-to-end test against a self-hosted environment, using Stop-hook read-back.
# Prereqs: `claude auth login` has been run on this machine (see "Authenticate
# from CI" below); jq is installed; CLAUDE_TEST_ENVIRONMENT_ID names an
# environment whose runner is the one on this host, with the capture hook
# installed and E2E_REPLY_DIR in its environment.

set -euo pipefail

: "${CLAUDE_TEST_ENVIRONMENT_ID:=${CLAUDE_TEST_POOL_ID:-}}"  # CLAUDE_TEST_POOL_ID is the legacy spelling
: "${CLAUDE_TEST_ENVIRONMENT_ID:?set CLAUDE_TEST_ENVIRONMENT_ID to a ccpool_... id served by a runner on this host}"
: "${E2E_REPLY_DIR:?set E2E_REPLY_DIR to the directory the Stop hook on your test runner writes to, and export it to the runner process}"
: "${TEST_REPO_REF:=main}"

[ -d "$E2E_REPLY_DIR" ] || {
  echo "FAIL: E2E_REPLY_DIR ($E2E_REPLY_DIR) does not exist. The Stop hook on the runner needs it." >&2
  exit 1
}

# Waits until $E2E_REPLY_DIR/<session_id>.txt contains $2, or fails after
# 90 seconds. Tune the timeout to your environment's cold-start time. The
# file is written by the Stop hook on the runner.
await_reply() {
  local expect="$2" f="$E2E_REPLY_DIR/$1.txt"
  local deadline=$(($(date +%s) + 90))
  while :; do
    if [ -f "$f" ] && grep -qF -- "$expect" "$f"; then
      return
    fi
    [ "$(date +%s)" -lt "$deadline" ] || {
      echo "FAIL: '$expect' not in $f within 90s. The Stop hook on the runner did not write it." >&2
      echo "-- $E2E_REPLY_DIR contents --" >&2; ls -la "$E2E_REPLY_DIR" >&2
      [ -f "$f" ] && { echo "-- $f --" >&2; cat "$f" >&2; }
      exit 1
    }
    sleep 1
  done
}

# 1. Create the session on the test environment. Run from a git checkout
# so the CLI can auto-detect the repo. --ref pins the checkout to a named
# ref.
TURN1="e2e-probe-$(date +%s)-$$: say exactly 'ok: custom tools are reachable' and nothing else"
EXPECT1="ok: custom tools are reachable"
create_json=$(claude -p "$TURN1" --environment "$CLAUDE_TEST_ENVIRONMENT_ID" \
  --ref "$TEST_REPO_REF" --output-format json < /dev/null)
echo "create: $create_json"
SESSION_ID=$(jq -er '.session_id' <<<"$create_json")

# 2. Wait for the turn-1 reply.
await_reply "$SESSION_ID" "$EXPECT1"
echo "turn-1 reply ok"

# 3. Post a follow-up via the CLI.
TURN2="e2e-probe-followup-$(date +%s): say exactly 'ok: follow-up delivered' and nothing else"
EXPECT2="ok: follow-up delivered"
followup_json=$(claude -p "$TURN2" --cloud "$SESSION_ID" --output-format json < /dev/null)
echo "followup: $followup_json"
jq -e '.ok == true' <<<"$followup_json" >/dev/null

# 4. Wait for the turn-2 reply.
await_reply "$SESSION_ID" "$EXPECT2"
echo "turn-2 reply ok"

echo "PASS: test-environment round-trip (session $SESSION_ID)"
```

Replace the `TURN1`/`TURN2` prompts and `EXPECT1`/`EXPECT2` sentinels with whatever exercises your setup, such as asking Claude to run one of your custom MCP tools and asserting on its output.

## Remote test runners

If your test runners are on separate infrastructure, such as a persistent Kubernetes fleet your CI job can't share a filesystem with, swap the file write in the Stop hook for a POST to an endpoint your driver listens on:

```sh theme={null}
#!/bin/sh
# Variant of the capture hook for runners on separate infrastructure.
# Set E2E_REPLY_URL on the runner to an endpoint the driver controls.
[ -n "${E2E_REPLY_URL:-}" ] || exit 0
sid=$(printf '%s' "${CLAUDE_CODE_REMOTE_SESSION_ID:-}" | sed 's/^cse_/session_/')
[ -n "$sid" ] || exit 0
jq -r '.last_assistant_message // empty' | \
  curl -fsS -X POST --data-binary @- "$E2E_REPLY_URL/$sid" >/dev/null 2>&1
exit 0
```

On the driver side, run anything that accepts the POST and holds the reply until the test asks for it, such as a small HTTP listener inside the CI job or a webhook receiver you already run. The hook runs on your infrastructure, so the endpoint only needs to be reachable from your runners.

## Authenticate from CI

Both `claude -p ... --environment` and `claude -p ... --cloud` authenticate with a claude.ai OAuth token; API keys, such as `sk-ant-xxxxx`, aren't accepted for either call.

### Long-lived CI host

Run `claude auth login` once interactively on the machine that executes the script, using a dedicated user account for automation. Claude Code stores the token in the OS keychain on macOS, or in `~/.claude/.credentials.json` on Linux and Windows. On a macOS host whose Keychain can't be written, as is typical in an SSH session where the login Keychain stays locked, Claude Code stores the token in `~/.claude/.credentials.json` there too. See [Credential management](/docs/en/authentication).

The CLI refreshes the short-lived access token automatically, but the underlying refresh-token grant is capped at 30 days from the initial login. Re-run `claude auth login` interactively on that host before the login's [earliest end date](/docs/en/authentication).

### Ephemeral CI runners

There is no long-lived CI token for this today. The scope that grants cloud-session control, `user:sessions:claude_code`, is capped server-side at 30 days, so `claude setup-token`, which mints a one-year inference-only token, doesn't cover it. The [environment secret](/docs/en/self-hosted-environments-quickstart) isn't accepted either, since it only authorizes a runner to register with the environment, not to create sessions.

Run `claude -p` from a long-lived CI host instead. Contact your Anthropic account team if you need a machine-identity path that isn't bound to a human account.

## Create a dedicated test environment

Create and delete environments programmatically so each CI run gets a clean one; the runner your CI job starts registers into the fresh environment. The create and delete calls below are the same endpoints that the **Cloud environments** admin page on claude.ai uses, and they require the `anthropic-beta: ccr-byoc-2025-07-29` header.

### Mint the admin token

`$ADMIN_TOKEN` is a claude.ai OAuth access token for an account that holds an Owner role, minted the same way as Authenticate from CI:

* **Mint it**: run `claude auth login` with an account that holds an Owner role, then read the current access token from wherever Long-lived CI host says Claude Code stored it.
* **Read it fresh each run**: the CLI rotates the access token, and the same 30-day refresh-grant cap applies, so don't store a copy.
* **Pass it via stdin**: as the example does, so the token never lands in curl's argument list or your build log.

### Create the environment

Capture the response without echoing it: `pool_secret` is a long-lived credential that can register runners into the environment, so store it as a masked CI secret and print only the environment ID. The `-H @-` form that keeps the token out of the process list requires curl 7.55 or later; older curl treats `@-` as a literal header and sends the request without authorization.

```bash theme={null}
create=$(curl -fsS -X POST -H @- \
  -H "anthropic-beta: ccr-byoc-2025-07-29" -H "anthropic-version: 2023-06-01" \
  -H "content-type: application/json" \
  -d '{"name":"ci-test-environment"}' \
  https://api.anthropic.com/v1/code/runners/self-hosted/pools \
  <<<"Authorization: Bearer $ADMIN_TOKEN")
ENVIRONMENT_ID=$(jq -er .pool.pool_id <<<"$create")
ENVIRONMENT_SECRET=$(jq -er .pool_secret <<<"$create")
```

Until an [Owner turns on **Allow self-hosted environments**](/docs/en/self-hosted-environments) for the organization, the call fails with a `403` `permission_error` reading `self-hosted runners are disabled by your organization's policy`.

Start a runner on this host with `SELF_HOSTED_RUNNER_ENVIRONMENT_SECRET=$ENVIRONMENT_SECRET`, plus the capture hook and `E2E_REPLY_DIR` per Install the capture hook (section: Install the capture hook on your test runner), then run the test script.

### Delete the environment

Delete the environment when the run finishes, so each CI run starts clean:

```bash theme={null}
curl -fsS -X DELETE -H @- \
  -H "anthropic-beta: ccr-byoc-2025-07-29" -H "anthropic-version: 2023-06-01" \
  "https://api.anthropic.com/v1/code/runners/self-hosted/pools/$ENVIRONMENT_ID" \
  <<<"Authorization: Bearer $ADMIN_TOKEN"
```


Source: https://code.claude.com/docs/en/self-hosted-environments-reference

# Self-hosted environments reference

> Reference for the self-hosted runner and orchestrator: CLI flags, environment variables, and Prometheus metrics.

> [!NOTE]
>
> Self-hosted environments are in public beta on Team and Enterprise plans; an [Owner](/docs/en/cloud-environments) enables them by turning on **Allow self-hosted environments** on the [**Cloud environments** admin page](https://claude.ai/admin-settings/cloud-environments). This page is the flag and metric reference; see the [quickstart](/docs/en/self-hosted-environments-quickstart) for setup and [Deploy to production](/docs/en/self-hosted-environments-deploy) for the fleet recipes.

This page is the reference for the two processes you run in a [self-hosted environment](/docs/en/self-hosted-environments): the runner, which executes Claude Code [cloud sessions](/docs/en/claude-code-on-the-web) on your hosts, and the optional autoscaling orchestrator, which starts runners as sessions queue. Each has its own flag table. Both run on Linux or macOS hosts, which the defaults such as `/workspace` and `~/.claude` assume. Run `claude self-hosted-runner --help` for the authoritative list on your installed version.

Metric series and a few API fields still use `pool` for what these pages call an environment. The environment ID is the `pool_id` field, with the form `ccpool_...`: wherever these pages show a `pool` identifier, it names the environment. CLI flags and environment variables spell it `environment`, such as `--environment-secret-file`; the deprecated `pool` spellings still work, as the `--environment-secret-file` row (section: Runner CLI flags) describes.

## Runner CLI flags

Most flags have a corresponding environment variable. When both are set, the flag takes precedence. Duration flags take minutes or seconds on the CLI, but the paired environment variable is always in milliseconds, indicated by the `_MS` suffix, and the Default column shows the flag's unit: `--exit-if-unused-min 10` is equivalent to `SELF_HOSTED_RUNNER_IDLE_SHUTDOWN_MS=600000`, and a Helm value like `SELF_HOSTED_RUNNER_STARTUP_TIMEOUT_MS: "15"` means 15 milliseconds, not the 15-minute default.

| Flag | Env var | Default | Description |
| :- | :- | :- | :- |
| `--agent-proxy-url <url>` | `SELF_HOSTED_RUNNER_AGENT_PROXY_URL` | unset | The `https://` URL of a [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy), with no user name or password. Can't be combined with `--proxy-authorization-command` or `--proxy-authorization-file`. See [Point runners at the Agent Proxy](/docs/en/self-hosted-agent-proxy-setup). |
| `--api-url <url>` | none | `https://api.anthropic.com` | API base URL. Override only for testing. |
| `--base-dir <path>` | `SELF_HOSTED_RUNNER_BASE_DIR` | `/workspace`; none on Windows | Directory for repository checkouts and per-session working directories. The runner needs write access to this path or its parent. The runner creates the directory at startup and exits with `cannot create or write to base directory` when it can't create or write to it. Before v2.1.225, the runner created the directory when the first session started, so an unusable path failed sessions rather than startup. On Windows, which isn't a supported runner host, there is no default: the runner exits at startup unless you pass the flag or set the variable. Use the same value on every runner in an environment. See [Keep the base directory and capacity identical across runners](/docs/en/self-hosted-environments-deploy). |
| `--capacity <n>` | none | `1` | Maximum concurrent sessions this runner handles. All sessions belong to the same locked [owner](/docs/en/self-hosted-environments). Use the same value on every runner in an environment; see [Keep the base directory and capacity identical across runners](/docs/en/self-hosted-environments-deploy). |
| `--client-label <label>` | `SELF_HOSTED_RUNNER_CLIENT_LABEL` | the host's hostname | Label the runner sends when it registers. The runner also reports it as the `client_label` label of `claude_code_self_hosted_runner_info` (section: Prometheus metrics). Requires Claude Code v2.1.248 or later. |
| `--configure-git` | `SELF_HOSTED_RUNNER_CONFIGURE_GIT=1` | off | At startup, write global git identity, enable Anthropic commit signing, turn on git push negotiation, and install commit hooks that append a `Co-authored-by:` trailer. Push negotiation requires Claude Code v2.1.257 or later. See [Configure git](/docs/en/self-hosted-environments-deploy). |
| `--confine-repo-settings <mode>` | `SELF_HOSTED_RUNNER_CONFINE_REPO_SETTINGS` | `warn` | Sets the mode of the guard that flags a session when a repository's committed settings try to grant write or read access outside that session's own workspace, set environment variables, or override the operator's sandbox or hooks posture, such as `sandbox.enabled: false` or `disableAllHooks`. The default `warn` logs the violation and still starts the session, `enforce` refuses the session, and `off` disables the scan. See [Harden your deployment](/docs/en/self-hosted-environments-deploy). |
| `--debug-token-dir <path>` | `SELF_HOSTED_RUNNER_DEBUG_TOKEN_DIR` | unset | Write live tokens to disk for inspection. Debug only; don't use in production. |
| `--defer-shutdown-max-min <n>` | `SELF_HOSTED_RUNNER_DEFER_SHUTDOWN_MAX_MS` | `0` | On the first `SIGTERM` or `SIGINT`, keep serving the sessions already attached instead of draining them, then release whatever is still attached N minutes later and exit. Raise your host's stop timeout before you set this. See [Defer the drain past the first signal](/docs/en/self-hosted-environments-deploy). `0` disables. Requires Claude Code v2.1.238 or later. |
| `--drain-grace-sec <n>` | `SELF_HOSTED_RUNNER_DRAIN_GRACE_MS` | `0` | Until the runner receives a shutdown signal or reaches its retire time, controls when the runner exits after its active sessions finish: `0` exits immediately without polling for more, and a positive value keeps the runner alive and re-polling the locked owner's queue for that many seconds first, at the cost of the per-session container isolation described in the [hardening section](/docs/en/self-hosted-environments-deploy). After a first signal you deferred with [`--defer-shutdown-max-min`](/docs/en/self-hosted-environments-deploy), the runner exits as soon as it holds no sessions, whatever you set here. |
| `--drain-marker-file <path>` | `SELF_HOSTED_RUNNER_DRAIN_MARKER_FILE` | unset | Marker file that your host writes to announce a graceful drain before sending `SIGTERM`. When the file exists as the drain starts, the runner reports its exit to Anthropic as a host drain rather than a plain shutdown signal. The drain itself, including the `--drain-wait-sec` hold, runs the same as without the flag. Name a path on a local filesystem that sessions can't write to. Requires Claude Code v2.1.271 or later. |
| `--drain-wait-sec <n>` | `SELF_HOSTED_RUNNER_DRAIN_WAIT_MS` | `0` | Once the drain starts, which is on `SIGTERM` unless you set [`--defer-shutdown-max-min`](/docs/en/self-hosted-environments-deploy), wait up to N seconds for each session's in-flight turn and background tasks to finish before terminating the child. During this wait, the runner counts a background task that has just finished as still running until the follow-up turn that reads its result starts, for at most the `SELF_HOSTED_RUNNER_BG_RESULT_GRACE_MS` (section: Environment-variable-only settings) window. [Raise your stop timeout too](/docs/en/self-hosted-environments-deploy). |
| `--environment-secret-file <path>` | `SELF_HOSTED_RUNNER_ENVIRONMENT_SECRET` | required | Path to a file containing the environment secret, or, for runners spawned by the [orchestrator](/docs/en/self-hosted-environments-configuration), the single-use work-order JWT. `SELF_HOSTED_RUNNER_ENVIRONMENT_SECRET` carries the secret value directly, not a file path. The older `--pool-secret-file` flag and `SELF_HOSTED_RUNNER_POOL_SECRET` variable still work and print a deprecation notice to stderr; preview-program runner builds older than 2.1.216 only recognize those older names. |
| `--exec-path <path>` | `SELF_HOSTED_RUNNER_EXEC_PATH` | own binary | Binary or wrapper script to spawn for each session. See [Wrapper scripts](/docs/en/self-hosted-environments-configuration). |
| `--exit-if-unused-min <n>` | `SELF_HOSTED_RUNNER_IDLE_SHUTDOWN_MS` | `0` | Exit after N minutes of polling with no work ever assigned, for autoscaler scale-down. `0` disables. |
| `--git-host-rewrite <from>=<to>` | none | unset | Rewrite `https://<from>/...` source URLs to `https://<to>/...` before cloning, for split-horizon DNS. Repeatable; flag only. |
| `--git-ssh-rewrite <host>` | none | unset | Rewrite `https://<host>/...` source URLs to `git@<host>:...` before cloning, for SSH-only git hosts. Repeatable; flag only. For Bitbucket Cloud, see [Rewrite git URLs for private networks](/docs/en/self-hosted-environments-deploy). |
| `--health-host 127.0.0.1` | none | every network interface | Serve `/healthz` and `/metrics` on `127.0.0.1` only. Requires Claude Code v2.1.341 or later. |
| `--health-port <port>` | `SELF_HOSTED_RUNNER_HEALTH_PORT` | `8080` | Port for the `/healthz` and `/metrics` listener. Set `0` to disable. |
| `--hold-idle-file <path>` | `SELF_HOSTED_RUNNER_HOLD_IDLE_FILE` | unset | File your host keeps changing to hold an idle session on the runner. See [Keep an idle session while its processes run](/docs/en/self-hosted-environments-deploy). Requires Claude Code v2.1.311 or later. |
| `--hooks-dir <path>` | `SELF_HOSTED_RUNNER_HOOKS_DIR` | unset | Directory of lifecycle hook scripts. See [Lifecycle hooks](/docs/en/self-hosted-environments-configuration). |
| `--host-config-snapshot <mode>` | `SELF_HOSTED_RUNNER_HOST_CONFIG_SNAPSHOT` | `disk` | Where the runner keeps the startup snapshot of the host config directory (section: Environment-variable-only settings) that it seeds each session from. `disk` copies the snapshot into a runner-owned directory under `--base-dir` and, at each session start, verifies every file against an in-memory digest. If a file in the copy has been modified, the session fails and the runner refuses sessions until you restart it. `memory` holds the whole snapshot on the heap, capped at 64 MiB; over the cap, sessions start without host config and show a notice saying so. When the runner can't write the disk snapshot, it logs the failure and uses `memory` for that run. Requires Claude Code v2.1.271 or later. |
| `--kill-session-after-min <n>` | `SELF_HOSTED_RUNNER_MAX_LIFETIME_MS` | `0` | Limit a session to N minutes wall-clock, as a safety limit for stuck sessions. On v2.1.260 or later, the runner releases a session that reaches the limit so it can resume on its user's next message, and terminates it only if it's still on the runner when the `SELF_HOSTED_RUNNER_MAX_LIFETIME_GRACE_MS` (section: Environment-variable-only settings) grace window ends. Before v2.1.260, the runner terminated the session at the limit. See [Some sessions don't count as idle](/docs/en/self-hosted-environments-deploy) for the details and how to choose a value. `0` disables. |
| `--lock-to-account <id>` | `SELF_HOSTED_RUNNER_LOCK_TO_ACCOUNT` | unset | Pre-lock the runner to a specific account at startup instead of locking on first session. Accepts an email address or `user_...` ID in the environment's organization. A pre-locked runner never picks up Claude Tag channel sessions, which have no account. |
| `--log-file <path>` | `SELF_HOSTED_RUNNER_LOG_FILE` | unset | Mirror runner logs to a file in addition to stdout and stderr, created with `0600` permissions. Required for `self-hosted-runner doctor` to tail logs locally. |
| `--log-level <level>` | none | `info` | `info` or `debug` |
| `--max-hold-min <n>` | `SELF_HOSTED_RUNNER_MAX_HOLD_MS` | `1440` | With `--hold-idle-file`, release a held session anyway N minutes after it went idle. A value at or below `--release-idle-session-min` holds nothing. `0` turns the hold off. Requires Claude Code v2.1.311 or later. |
| `--nested-model-access [bool]` | `SELF_HOSTED_RUNNER_NESTED_MODEL_ACCESS` | off | Let commands in a session run `claude -p` and call the model as the session's owner. The calls can bill usage credits without asking, and they stay out of the session's record. To keep people's access apart, run their sessions as separate Unix users. When the runner doesn't open access for a session, it logs `nested model access NOT OPENED` with the reason. Requires Claude Code v2.1.327 or later. |
| `--nested-model-allow <models>` | `SELF_HOSTED_RUNNER_NESTED_MODEL_ALLOW` | unset | Comma-separated model IDs that `--nested-model-access` forwards calls to. The runner checks each call's model against this list, not the host's `availableModels` setting. An ID ending in `*` matches a prefix. Repeatable, and required with `--nested-model-access`. |
| `--nested-model-call-budget <n>` | `SELF_HOSTED_RUNNER_NESTED_MODEL_CALL_BUDGET` | `200` | Maximum model calls per session through `--nested-model-access`. The limit counts calls and doesn't cap spend. The count restarts with the runner, and when the session moves to another runner. |
| `--no-agent-proxy-session-tokens` | `SELF_HOSTED_RUNNER_NO_AGENT_PROXY_SESSION_TOKENS=1` | off | [Register directly](/docs/en/self-hosted-agent-proxy-deploy), so the runner and its sessions hold tokens that also work without the self-hosted Agent Proxy. |
| `--post-session-hook-timeout-sec <n>` | `SELF_HOSTED_RUNNER_POST_SESSION_HOOK_TIMEOUT_MS` | `60` | Budget for the [`post-session` hook](/docs/en/self-hosted-environments-configuration) on every session end, including runner shutdown |
| `--proxy-authorization-command <command>` | `SELF_HOSTED_RUNNER_PROXY_AUTHORIZATION_COMMAND` | unset | Shell command the runner runs for every connection to your egress proxy, using its trimmed stdout as the `Proxy-Authorization` header value. Requires `HTTPS_PROXY` or `HTTP_PROXY`, and can't be combined with `--proxy-authorization-file`. See [Authenticate to an egress proxy](/docs/en/self-hosted-environments-deploy). Requires Claude Code v2.1.238 or later. |
| `--proxy-authorization-file <path>` | `SELF_HOSTED_RUNNER_PROXY_AUTHORIZATION_FILE` | unset | File the runner reads for every connection to your egress proxy, using its trimmed contents as the `Proxy-Authorization` header value. Use this flag for a token another process rotates in place. Carries the same requirements as `--proxy-authorization-command`, and can't be combined with it. See [Authenticate to an egress proxy](/docs/en/self-hosted-environments-deploy). Requires Claude Code v2.1.238 or later. |
| `--push-outcome-on-release` | `SELF_HOSTED_RUNNER_PUSH_OUTCOME_ON_RELEASE` | off | On a runner-initiated session end such as a drain or idle release, the runner pushes primary session branches with new commits to `origin` before deleting the workspace. Best-effort; adds 30 seconds to the shutdown budget. Requires git 2.29 or later to resume from them. Restrict push access to `claude/*` refs; see [Resumed sessions lose unpushed work](/docs/en/self-hosted-environments-deploy). A `checkout` hook's repositories aren't pushed; snapshot those from the [`post-session` hook](/docs/en/self-hosted-environments-configuration). |
| `--release-idle-session-min <n>` | `SELF_HOSTED_RUNNER_SESSION_IDLE_MS` | `0` | Release a session slot after N minutes of inactivity once a turn finishes or the session waits for the user's action. [Some sessions don't count as idle](/docs/en/self-hosted-environments-deploy), so pair with `--kill-session-after-min`. A finished background task keeps the session busy for at most the `SELF_HOSTED_RUNNER_BG_RESULT_GRACE_MS` (section: Environment-variable-only settings) window. To delay a release, set [`--hold-idle-file`](/docs/en/self-hosted-environments-deploy). `0` disables. |
| `--remove-session-state [bool]` | `SELF_HOSTED_RUNNER_REMOVE_SESSION_STATE` | off | Remove a session's per-session directories under `<base-dir>/_sessions/` when the session ends on this runner, whatever the outcome. [Reuse a pre-warmed checkout](/docs/en/self-hosted-environments-deploy) describes what they hold and who can read them when they stay. The removal is best-effort: the per-session directories stay in place when the runner is killed or reaches its drain deadline before cleanup runs. With the flag on, a failed or interrupted session's debug log isn't kept on disk. Requires Claude Code v2.1.268 or later. |
| `--repository-folder <owner>/<repo>=<folder>` | `SELF_HOSTED_RUNNER_REPOSITORY_FOLDER` | unset | At `--capacity 1`, use `<folder>` as the clone of a repository that no `checkout` hook prepares. Repeatable; comma-separated in the variable. See [Reuse a pre-warmed checkout](/docs/en/self-hosted-environments-deploy). Requires Claude Code v2.1.328 or later. |
| `--retire-at <epoch-seconds>` | `SELF_HOSTED_RUNNER_RETIRE_AT` | unset | Retire the runner at an absolute Unix timestamp in seconds, for infrastructure that kills the runner at a known time; [Runner lifecycle](/docs/en/self-hosted-environments) describes the release sequence and how to size the margin. Values before 2001 or after the year 5138 are rejected by the flag and ignored by the environment variable. |
| `--server-auto-mode-lists <mode>` | `SELF_HOSTED_RUNNER_SERVER_AUTO_MODE_LISTS` | `no-allow` | Which of the [auto mode](/docs/en/permission-modes) classifier rule lists that the control plane sends with a session may reach that session: `all`, `no-allow`, or `none`. See Auto mode rule lists for what each value applies. An invalid value stops the runner at startup. Requires Claude Code v2.1.295 or later. |
| `--session-stop-grace-sec <n>` | `SELF_HOSTED_RUNNER_SESSION_STOP_GRACE_MS` | `5` | How long to wait for the Claude process to exit cleanly after a session ends, before force-killing it. Raise the value if the child's own `SessionEnd` hooks need more time. |
| `--startup-timeout-min <n>` | `SELF_HOSTED_RUNNER_STARTUP_TIMEOUT_MS` | `15` | How long to wait on a child process that hasn't initialized before releasing the session's slot. See Session startup timeout for where the count starts and which sessions it leaves running. `0` disables the timeout. On v2.1.337 or later, if the `--release-idle-session-min` limit comes first, the runner can apply it to a resumed session that loads with nothing to run. |
| `--trust-workspace [bool]` | `SELF_HOSTED_RUNNER_TRUST_WORKSPACE` | on | Honor a repository's `permissions.allow` and `additionalDirectories`. Set `false` to ignore both, its hooks, `model`, and access-granting `sandbox.*` keys, such as `sandbox.network.allowedDomains`. Then put settings that sessions need in the host config directory (section: Environment-variable-only settings)'s `settings.json`, with absolute paths in `additionalDirectories`. A wrapper script or runner [`command` hook](/docs/en/self-hosted-environments-configuration) must pass on `CLAUDE_CODE_IGNORE_PERSISTED_TRUST`, or it can undo `false`. Ignoring hooks requires v2.1.319 or later. Ignoring `model` and those keys requires v2.1.339 or later. |
| `--use-anthropic-git-proxy` | `CLAUDE_RUNNER_USE_GIT_PROXY=1` | off | Clone repositories on github.com via the [Anthropic git proxy](/docs/en/self-hosted-environments-deploy) instead of customer-managed git auth. Requires `--capacity 1` and git 2.32 or later; the runner refuses to start otherwise. Also requires Claude Code v2.1.267 or later. Supersedes the rewrite flags. |

Most duration flags have a maximum, chosen to keep each timeout inside the runtime's 32-bit timer ceiling of roughly 24.85 days. The `--*-min` flags cap at 10080 minutes, 7 days; `--drain-grace-sec` at 604800 seconds, also 7 days; and `--drain-wait-sec` at 86400 seconds, 24 hours. `--session-stop-grace-sec` and `--post-session-hook-timeout-sec` are uncapped. Overrunning a cap behaves differently per surface:

* **Flag**: startup fails with an error.
* **Environment variable**: the runner clamps the value to the timer ceiling rather than rejecting it.

### Session startup timeout

If a session lost its slot during a turn such as `/code-review`, update the runner and the child binary to v2.1.309 or later. From v2.1.299 through v2.1.308, the runner released a session, even mid-turn, once the startup timeout passed without a `user` or `assistant` message.

With `--startup-timeout-min <n>`, the runner releases a session's slot when its child hasn't initialized within `<n>` minutes after cloning. During a turn that begins before the child initializes, the session keeps its slot until `<n>` minutes pass with no line on the child's [activity channel](/docs/en/self-hosted-environments-configuration). Once the child initializes, the runner clears that count and `--release-idle-session-min` governs release. To limit a session whose child is alive but stuck, set `--kill-session-after-min`.

### Auto mode rule lists

`--server-auto-mode-lists` lets you decide which [auto mode](/docs/en/permission-modes) classifier rules from outside the runner reach the sessions on your runners. Anthropic's control plane can send rule lists with a session and ask the runner to apply them. Some entries may be rules an admin of your organization wrote. The lists are `environment`, `soft_deny`, and `allow`:

* **`environment`**: an entry can make the classifier allow more as well as less.
* **`soft_deny`**: an entry blocks an action unless the user explicitly asked for it or an `allow` exception applies.
* **`allow`**: the exceptions to `soft_deny` entries.

The flag's value picks which lists the runner applies:

* **`no-allow`**: the default. Applies `environment` and `soft_deny` and withholds `allow`. An `environment` entry can still make the classifier allow more, so the default doesn't rule out every loosening.
* **`all`**: applies all three lists.
* **`none`**: applies none of them. Pick `none` to rule out every loosening from these lists. It also drops the `soft_deny` restrictions.

No runner setting makes the control plane ask the runner to apply the lists. When it doesn't ask, sessions receive no list whatever you set. To see which happened, start the runner with `--log-level debug`. For each session the runner then logs a line containing `the server asked this runner to apply`, or one containing `the server did not ask this runner to apply the auto mode lists it sends`.

## Orchestrator CLI flags

The `self-hosted-runner orchestrator` subcommand, which spawns [on-demand runners](/docs/en/self-hosted-environments-configuration), accepts `--api-url`, `--environment-secret-file`, `--hooks-dir`, `--health-port`, and `--log-level` with the same defaults as the runner and, where the runner's flag has one, the same environment variable, except that `--hooks-dir` is required and must contain a `spawn-runner` hook. It also takes its own flags:

| Flag | Default | Description |
| :- | :- | :- |
| `--agent-proxy-url <url>` | unset | Self-hosted Agent Proxy URL for the runners that your `spawn-runner` hook starts. Takes precedence over `SELF_HOSTED_RUNNER_AGENT_PROXY_URL` in the orchestrator's environment. The orchestrator exits at start on an unusable URL. Your hook receives the URL in that variable and must set it on each runner it starts. |
| `--hook-concurrency <n>` | `4` | Maximum `spawn-runner` hooks running in parallel. Also caps how many spawn requests are claimed per poll. |
| `--hook-timeout <sec>` | `60` | Terminate the hook's process tree after this many seconds. The timeout plus its 5-second kill grace must stay below `--expected-spawn-seconds`; the orchestrator enforces this at startup. |
| `--hook-label <label>=<values>` | unset | Pass a session's [`--metadata`](/docs/en/cli-reference) label to the hook as `CLAUDE_RUNNER_META_<LABEL>`. List allowed values as `size=small,large` or `cpus=1..64`. A spawn request with another value [blocks the session from spawning](/docs/en/self-hosted-environments-configuration). Fixed-fleet runners ignore labels and can take the session. Repeat per label, identically on every replica. Requires `--min-idle 0` and Claude Code v2.1.328 or later. |
| `--expected-spawn-seconds <sec>` | `120` | Expected p99 time from when the orchestrator receives a spawn request to when the runner registers, including any wait for capacity on your platform. The server enforces a range of 10 to 3600. Sent on every poll as the server-side lease: if no runner registers before it elapses, the session is re-offered with a fresh order ID. All replicas must share this value. |
| `--min-idle <n>` | `0` | Keep at least N idle session slots free by spawning standby runners proactively. `0` disables pre-warming. Pair with the runner's `--exit-if-unused-min` so surplus standby runners reclaim themselves. |
| `--no-agent-proxy-session-tokens` | off | Have the runners that your hook starts [register directly](/docs/en/self-hosted-agent-proxy-deploy). Your hook receives the setting as `SELF_HOSTED_RUNNER_NO_AGENT_PROXY_SESSION_TOKENS` and must set it on each runner it starts. |
| `--shutdown-drain-sec <n>` | `0` | On `SIGTERM`, stop polling for spawn requests and give running `spawn-runner` hooks and any unanswered poll up to this many seconds to finish before stopping what's left. At `0`, stop running hooks immediately. Maximum `3600`, which the orchestrator enforces at startup. To choose a value, see [Size `--shutdown-drain-sec` and the orchestrator's stop timeout](/docs/en/self-hosted-environments-configuration). Requires Claude Code v2.1.299 or later. |
| `--health-host 127.0.0.1` | every network interface | Serve `/healthz` (section: Health endpoint) and `/metrics` on `127.0.0.1` only, so clients that connect over the network fail. The orchestrator exits at startup on any other value. Before you set the flag, see [Serve orchestrator health endpoints on loopback only](/docs/en/self-hosted-environments-configuration). Requires Claude Code v2.1.334 or later. |
| `--debug-dir <path>` | unset | Write debug files for each spawn request to disk. Debug only; don't set in production. |

### SCM connector flags

The SCM connector isn't available, so leave the flags in this section unset. If you set `--scm-connector-host`, the connection doesn't open, and the orchestrator keeps retrying it. Runners still start as sessions queue.

The connector is a standing WebSocket connection from the orchestrator to Anthropic's control plane. It's designed to let hosted pre-session flows, such as the repository picker and the branch or ref resolver, reach a GitHub Enterprise Server host that's only routable from inside your network. See [Network requirements](/docs/en/github-enterprise-server) on the GitHub Enterprise Server page for what those flows need.

| Flag | Default | Description |
| :- | :- | :- |
| `--scm-connector-host <host[:port]>` | unset | GitHub Enterprise Server hostname to forward requests to. Port defaults to `443`. |
| `--scm-connector-id <n>` | required with `--scm-connector-host` | The numeric ID of your organization's GitHub Enterprise Server connection. |
| `--scm-connector-provider <slug>` | `ghe` | Path segment identifying the provider, matching `^[a-z0-9-]{1,32}$`. |
| `--scm-connector-ca-file <path>` | unset | Extra CA bundle, in PEM format, for TLS connections to the GitHub Enterprise Server host. |
| `--scm-connector-host-rewrite <from>=<to_host:to_port>` | unset | For end-to-end testing only: redirects the TCP connection while keeping the Host header and TLS SNI as `--scm-connector-host`. |

On each connection attempt the orchestrator sends its existing environment secret, and it retries automatically with exponential backoff, capped at 30 seconds plus jitter.

## Environment-variable-only settings

These runner settings are read from the environment only and cover behavior most deployments leave at the default:

| Env var | Default | Description |
| :- | :- | :- |
| `SELF_HOSTED_RUNNER_BG_RESULT_GRACE_MS` | `30000` | How long the runner considers a session busy after a background task finishes while the follow-up turn that reads the result hasn't started. The `--drain-wait-sec` and `--release-idle-session-min` rows (section: Runner CLI flags) describe where the hold applies on drain and idle release, and [Runner lifecycle](/docs/en/self-hosted-environments) describes where it applies on `--retire-at` retirement. `0` or an unusable value falls back to the default, so the hold can't be turned off. Requires Claude Code v2.1.228 or later. |
| `SELF_HOSTED_RUNNER_HOST_CONFIG_DIR` | `~/.claude` | Directory captured into the runner's startup snapshot and seeded into each session's `CLAUDE_CONFIG_DIR`; changes on disk apply after a runner restart. Setting the variable also moves where the runner reads `.claude.json` for [MCP seeding](/docs/en/self-hosted-environments-configuration), so setting it, including to its own default, relocates that lookup; point at an empty directory to disable seeding entirely. |
| `SELF_HOSTED_RUNNER_MAX_LIFETIME_GRACE_MS` | `900000` | How long the runner waits after a session reaches its `--kill-session-after-min` limit, for a running turn to finish or the release to complete, before it terminates the session |
| `SELF_HOSTED_RUNNER_POST_TURN_SETTLE_MS` | `7000` | Cap on how long the runner counts a session as busy for the `--drain-wait-sec` drain after a turn finishes, while the session's process reports the turn's end to Anthropic. `0` or an unusable value falls back to the default, so the hold can't be turned off. Requires Claude Code v2.1.275 or later. |
| `SELF_HOSTED_RUNNER_SKIP_AGENT_PROXY_CHECK` | unset | When `1`, the runner starts sessions without checking that it can reach the [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy). The runner also [registers directly](/docs/en/self-hosted-agent-proxy-deploy), so it needs direct access to the Anthropic API. Set the variable only when your `--exec-path` (section: Runner CLI flags) program gives sessions a route to the proxy, or trust in its listener certificate, that the runner lacks. Sessions still need the proxy, as do HTTPS clones without `--use-anthropic-git-proxy`. |
| `SELF_HOSTED_RUNNER_SIGKILL_GRACE_MS` | `30000` | How long the runner waits for the OS to deliver `SIGKILL` to a child stuck in uninterruptible I/O before exiting itself. Floored at `--post-session-hook-timeout-sec` plus 15 seconds, and 30 more when `--push-outcome-on-release` is set, so the effective minimum is 75 seconds at defaults. |
| `CLAUDE_RUNNER_DISABLE_RENEWAL_WARNING` | unset | When `1`, the runner doesn't post `The server has refused to renew this session's access to the model` in a session. After each refusal, it waits until the next scheduled renewal to ask again. Requires Claude Code v2.1.319 or later. |
| `CLAUDE_RUNNER_FETCH_DEPTH` | `50` | Git fetch depth for fresh clones. Set a positive integer, or `full` or `0` for a complete fetch. For a clone that's already in the workspace, see [Reuse a pre-warmed checkout](/docs/en/self-hosted-environments-deploy). |
| `CLAUDE_RUNNER_FETCH_SERVER_PROGRESS_CAP_MS` | `600000` | How long in milliseconds, per attempt, a git fetch may wait for its first data while the git server's own progress numbers keep rising, as when the server prepares the pack for a large repository. `0` or `off` turns the wait off: such a fetch is then cut off after two minutes without data. Any other whole number is clamped to between `120000` and `1800000`, 2 to 30 minutes. Requires Claude Code v2.1.295 or later. |
| `CLAUDE_RUNNER_SKIP_GIT_VERIFY` | unset | When `1`, skip the `.git` presence check after a `checkout` hook runs. Set this when your hook materializes a non-git source. |
| `FORCE_AUTOUPDATE_PLUGINS` | unset | When `1`, let plugin marketplaces auto-update even though the binary is pinned |
| `CLAUDE_CODE_DISABLE_BOOT_IDLE_REPORT` | unset | When `1`, the runner uses the `--startup-timeout-min` limit instead of a shorter `--release-idle-session-min` limit to release a resumed session with nothing to run. The `ready_idle_sessions` metric (section: Prometheus metrics) stays at `0`. Requires Claude Code v2.1.337 or later. |
| `CLAUDE_CODE_DISABLE_ARTIFACT` | unset | When `1`, disable the Artifact tool in sessions regardless of the organization's admin setting, and drop the `*.frame.claudeusercontent.com` egress requirement |

## Telemetry

Session children send operational telemetry to Anthropic unless you turn it off. For what telemetry contains, see [Telemetry services](/docs/en/data-usage). Set telemetry variables on the runner process; the runner re-asserts them after applying server-provided environment variables, so the operator's setting takes precedence over the server's.

One control is specific to self-hosted environments: `CLAUDE_CODE_BYOC_ENABLE_DATADOG=1` opts in to Datadog operational metrics, which are off by default in self-hosted environments. The general Claude Code telemetry controls, `DISABLE_TELEMETRY`, `DO_NOT_TRACK`, `DISABLE_ERROR_REPORTING`, and `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`, apply to session children as documented in the [environment variable reference](/docs/en/env-vars). [`CLAUDE_CODE_DISABLE_FEATURE_FLAGS`](/docs/en/env-vars) is related but different: setting `CLAUDE_CODE_DISABLE_FEATURE_FLAGS=1` disables feature-flag fetching, and telemetry stays on unless `DISABLE_TELEMETRY` is also set. `CLAUDE_CODE_DISABLE_FEATURE_FLAGS` requires Claude Code v2.1.319 or later.

`CLAUDE_CODE_ENABLE_TELEMETRY` is unrelated: it enables OpenTelemetry export to your own collector, as described in [Monitoring](/docs/en/monitoring-usage), and doesn't control Anthropic's analytics.

## Health endpoint

The runner serves `GET /healthz` on the configured health port once it has registered and finished its startup checks. From then on, the response is `200 OK` whenever the process is alive, whatever state the poll loop is in, so an HTTP probe on this endpoint detects a dead process only. The JSON body describes current state:

```json theme={null}
{
  "status": "ok",
  "runner_id": "ccrunner_...",
  "active_sessions": 2,
  "connected": true,
  "last_error": null,
  "last_poll_at": "2026-03-31T18:04:11.220Z",
  "last_poll_age_ms": 842
}
```

To see why the last poll failed, read the `last_error` field. One failed poll sets the `connected` field to `false` and the next successful one to `true`, so don't restart a runner on a single `false`. Anyone who can reach the health port can read `last_error`, which can show host names and a proxy's or the server's words. Both fields require Claude Code v2.1.347 or later.

Alert on `last_poll_age_ms`, but don't use it in a liveness probe; keep that probe on the HTTP status code. The value is the time since the last successful poll, so it also rises while the runner can't reach Anthropic. Both `last_poll_at` and `last_poll_age_ms` are `null` until the first poll succeeds. To catch polls that fail from the start, also alert on `claude_code_self_hosted_runner_poll_errors_total`, listed under Prometheus metrics.

The orchestrator's own `/healthz`, on its health port, always returns `200`. The body carries a `connected` field reporting whether the most recent poll succeeded, plus per-state spawn-queue counts in `queue_counts`. To see why `connected` is `false`, read the top-level `last_error` field, which each successful poll resets to `null`. Gate readiness and alerting on `connected` rather than the status code.

> [!TIP]
>
> For an HTTP readiness probe, use the orchestrator's `GET /readyz` endpoint. The endpoint returns `200` when the most recent poll succeeded and `503` otherwise. Requires Claude Code v2.1.341 or later.

When the SCM connector (section: SCM connector flags) is configured, the orchestrator's `/healthz` body also carries `scm_connector_connected` and a `scm_connector` object with `connected`, `last_connected_at`, `last_error`, `reconnects`, and `requests_forwarded`. Both fields are `null` when `--scm-connector-host` isn't set.

## Prometheus metrics

Each runner serves Prometheus metrics at `GET /metrics` on the same port as `/healthz`. Key series:

| Series | Notes |
| :- | :- |
| `claude_code_self_hosted_runner_info{runner_id,version,client_label}` | Always `1`; useful for fleet inventory and version-drift detection |
| `claude_code_self_hosted_runner_capacity` | Configured `--capacity` |
| `claude_code_self_hosted_runner_memory_available_bytes` | Approximate memory left before the kernel kills processes, on Linux. When it falls below 10% of `claude_code_self_hosted_runner_memory_limit_bytes`, the memory limit of the runner's container or machine, the runner logs `memory is running out`. Lower `--capacity` or add memory. Requires Claude Code v2.1.347 or later. |
| `claude_code_self_hosted_runner_active_sessions` | Sessions currently running |
| `claude_code_self_hosted_runner_locked_account{email}` | Present once the runner has locked to a user and a session token carrying an `act.email` claim has been issued. The series is absent on a runner locked to a Claude Tag agent, whose session tokens carry no `act.email`. The label value is the account email; if your metrics store is broadly readable, drop or hash the label at scrape time, for example with Prometheus `metric_relabel_configs`. |
| `claude_code_self_hosted_runner_environment_secret_expiration_timestamp_seconds` | Unix time when the runner's environment secret expires. Create a new secret on the environment's **Configuration** tab before then, because no runner can register with an expired one. Absent on a runner started with a [work order](/docs/en/self-hosted-environments-configuration). Requires v2.1.346 or later. |
| `claude_code_self_hosted_runner_last_poll_age_seconds` | Seconds since the last successful poll. Alert if over 60. |
| `claude_code_self_hosted_runner_poll_errors_total{error_kind}` | Cumulative PollWork failures by kind: `transport`, `timeout`, `5xx`, `429`, or `4xx`. All five series are present from process start; alert on `rate(...[5m]) > 0`. |
| `claude_code_self_hosted_runner_turn_api_errors_total{error_kind}` | Turns that ended on an API error, by kind, such as `claude_code_version_too_old`, `tls_untrusted_ca`, `429`, or `5xx`. Requires Claude Code v2.1.341 or later. |
| `claude_code_self_hosted_runner_sessions_started_total{client_platform}` | Session child processes spawned over the runner's lifetime, one series per session origin such as `web_claude_ai`, `ios`, `android`, `desktop_app`, or `claude_code_cli`, or `unknown` when the server didn't send one. Slack sessions carry either `claude_in_slack` or `claude-in-slack` depending on which Slack integration created them, so match both with a regex selector such as `{client_platform=~"claude[-_]in[-_]slack"}`. Use `sum()` for the fleet total. |
| `claude_code_self_hosted_runner_sessions_completed_total{client_platform}` | Sessions that ended cleanly, labeled the same way. Broader than a plain clean exit: see session lifecycle counter semantics for what counts. |
| `claude_code_self_hosted_runner_sessions_failed_total{client_platform}` | Sessions that ended in failure, labeled the same way. Same caveat: see session lifecycle counter semantics. |
| `claude_code_self_hosted_runner_sessions_interrupted_total{client_platform}` | Sessions the runner terminated for an operational reason rather than a session outcome, labeled the same way. See session lifecycle counter semantics. |
| `claude_code_self_hosted_runner_order_to_registered_seconds` | On an [on-demand runner](/docs/en/self-hosted-environments-configuration), seconds from Anthropic issuing the work order to accepting the runner's registration. Requires Claude Code v2.1.330 or later. |
| `claude_code_self_hosted_runner_order_to_first_session_seconds` | On an on-demand runner, seconds from Anthropic issuing the work order to assigning the runner its first session. Absent on a standby runner that `--min-idle` starts. Requires Claude Code v2.1.330 or later. |
| `claude_code_self_hosted_runner_initializing_sessions` | Sessions currently in the init phase, from assignment until the child's init event |
| `claude_code_self_hosted_runner_ready_idle_sessions` | Sessions in the `initializing_sessions` count that have loaded with nothing to run, such as a paused session a user opens without sending a message. Requires v2.1.337 or later on the runner and child. |
| `claude_code_self_hosted_runner_session_queue_wait_seconds` | Histogram of seconds each session waited in the environment's queue before a poll assigned it to the runner. Use for queue-time alerting without an [orchestrator](/docs/en/self-hosted-environments-configuration). Sessions still waiting aren't sampled. Requires v2.1.346 or later. |
| `claude_code_self_hosted_runner_session_init_duration_seconds` | Histogram of session init durations |
| `claude_code_self_hosted_runner_session_init_step_duration_seconds{step}` | Histogram of session init durations by step: `connect`, `prepare`, `sources`, `branches`, or `launch`. Requires Claude Code v2.1.345 or later. |
| `claude_code_self_hosted_runner_checkout_hook_duration_seconds{result}` | Histogram of [`checkout` hook](/docs/en/self-hosted-environments-configuration) durations by result: `ok`, `failed`, or `timeout`. Requires Claude Code v2.1.345 or later. |
| `claude_code_self_hosted_runner_session_init_errors_total` | Sessions that failed before reaching init: a checkout hook failure, git prep, token issue, or a pre-init child crash |
| `claude_code_self_hosted_runner_session_start_hook_errors_total` | `SessionStart` hooks that reported an error outcome, one per failing hook execution |
| `claude_code_self_hosted_runner_hook_no_verdict_total{tier,reason,call_refused}` | `PreToolUse` hook runs that failed without deciding a tool call, by a `reason` label such as `timed_out`. The `tier` label is `managed` for hooks from [managed settings](/docs/en/managed-settings), and the `call_refused` label is `true` when the failure blocked the call. Requires v2.1.345 or later on the runner and child. |
| `claude_code_self_hosted_runner_session_idle_seconds{session_id,client_platform}` | Per-session gauge of seconds since the session went idle. Useful for terminating sessions stuck on an unanswered permission prompt. |
| `claude_code_self_hosted_runner_release_calls_total{outcome}` | The runner's calls to release a session (section: Runner CLI flags), by outcome: `released`, `declined`, or `failed`. Requires Claude Code v2.1.341 or later. |
| `claude_code_self_hosted_runner_session_release_refused_seconds{session_id,client_platform}` | For a session waiting at a permission prompt, seconds since the runner's first declined or failed call to release the session. Requires Claude Code v2.1.341 or later. |

The orchestrator serves its own series at `GET /metrics` on the same port as its `/healthz`:

| Series | Notes |
| :- | :- |
| `claude_code_self_hosted_orchestrator_info{version,pool_id,orchestrator_uuid,hostname}` | Always `1` |
| `claude_code_self_hosted_orchestrator_environment_secret_expiration_timestamp_seconds` | Unix time when the orchestrator's environment secret expires. Before then, put a new secret in its `--environment-secret-file` (section: Runner CLI flags), or Anthropic refuses its polls and it exits. Requires v2.1.346 or later. On v2.1.347 or later, it takes the new secret without a restart and logs `holds a new environment secret`. Restart an earlier version, or an orchestrator that reads the secret from a variable or a Kubernetes `subPath` mount. |
| `claude_code_self_hosted_orchestrator_connected` | `1` when the most recent poll succeeded; drops to `0` after any failed poll, whatever the failure kind |
| `claude_code_self_hosted_orchestrator_last_poll_age_seconds` | Seconds since the last poll attempt, success or failure, unlike the runner's identically-named metric, which measures since the last success; pair with `connected` to catch failing polls. The orchestrator's poll loop waits on hook execution, so alert above `--hook-timeout` plus a margin, around 90 seconds at defaults, rather than a flat 60. |
| `claude_code_self_hosted_orchestrator_poll_errors_total{error_kind}` | Cumulative PollSpawnHints failures by kind: `transport`, `timeout`, `5xx`, `429`, or `4xx`. All five series are present from process start; alert on `rate(...[5m]) > 0`. |
| `claude_code_self_hosted_orchestrator_queue_pending_sessions` | Spawn requests claimable right now |
| `claude_code_self_hosted_orchestrator_queue_backing_off_sessions` | Spawn requests in retry backoff after a retryable hook failure |
| `claude_code_self_hosted_orchestrator_queue_circuit_broken_sessions` | Sessions blocked from spawning. Each stays blocked until a user sends it a new message or an Owner retries it from the environment's **Activity** tab. The count can stay above zero after you fix the cause. Alert if above zero. |
| `claude_code_self_hosted_orchestrator_sessions_given_up_total{cause}` | Times Anthropic gave up starting a runner for a session, by cause: `lease_expiry`, `retries_exhausted`, or `hook_declined`. Use `SUM` across instances. Requires Claude Code v2.1.328 or later. |
| `claude_code_self_hosted_orchestrator_pool_pending_sessions` | Total sessions waiting on a runner for this environment. Environment-wide aggregate, identical on every orchestrator instance: use `MAX` rather than `SUM` across instances. |
| `claude_code_self_hosted_orchestrator_pool_active_sessions` | Sessions currently assigned to an alive runner in this environment. Environment-wide aggregate, identical on every orchestrator instance: use `MAX` rather than `SUM` across instances. |
| `claude_code_self_hosted_orchestrator_spawn_hooks_total{result}` | Cumulative `spawn-runner` hook outcomes: `ok`, `retryable`, `non_retryable`. Counts orchestrator hook invocations, not session children the runners spawn: not comparable to `sessions_started_total`, since capacity above one, warm pools, and runners spawned again for the same session all diverge the two. |
| `claude_code_self_hosted_orchestrator_spawn_hook_failures_total{cause}` | `spawn-runner` hook failures by cause: `exit_code`, `timeout`, `signal`, `exec_error`, `session_refused`, or `setup_error`. Requires Claude Code v2.1.341 or later. |
| `claude_code_self_hosted_orchestrator_spawn_hook_duration_seconds` | Histogram of hook durations |
| `claude_code_self_hosted_orchestrator_spawn_hook_slots`, `claude_code_self_hosted_orchestrator_spawn_hook_slots_busy` | Total and busy `spawn-runner` hook slots. The `--hook-concurrency` flag sets the total. When every slot is busy, the orchestrator waits for a free slot before it polls for sessions. Requires Claude Code v2.1.348 or later. |
| `claude_code_self_hosted_orchestrator_nack_errors_total{error_kind}` | Spawn failures the orchestrator couldn't report to Anthropic, by why the report failed: `transport`, `timeout`, `5xx`, `429`, or `4xx`. Requires Claude Code v2.1.348 or later. |
| `claude_code_self_hosted_orchestrator_warm_hints_dispatched_total` | Standby spawn requests dispatched since process start |
| `claude_code_self_hosted_orchestrator_session_queue_wait_seconds` | Histogram of seconds each session waited in the queue before the orchestrator claimed it for spawn, recorded from the queue-wait timestamp the control plane sends with each session's spawn request. Use for p50/p99 queue-time alerting. Pre-warming spawns aren't sampled. |
| `claude_code_self_hosted_orchestrator_session_queue_wait_by_reason_seconds{reason}` | Histogram of queue waits by [spawn reason](/docs/en/self-hosted-environments-configuration), such as `resumed`. Requires Claude Code v2.1.328 or later. |
| `claude_code_self_hosted_orchestrator_clock_skew_seconds` | Local-minus-server clock skew; diagnostic, present once measured |
| `claude_code_self_hosted_orchestrator_scm_connector_connected` | `1` when the SCM connector (section: SCM connector flags)'s WebSocket is open; `0` while dialing or backing off. Absent when `--scm-connector-host` isn't set. |
| `claude_code_self_hosted_orchestrator_scm_connector_requests_forwarded_total` | Cumulative HTTP requests proxied to the configured SCM host since process start. Absent when `--scm-connector-host` isn't set. |

For autoscaling, pick the series that matches your scaling style and gate it before it feeds the scaler:

* **Queue-depth scaling**: feed `claude_code_self_hosted_orchestrator_pool_pending_sessions` into your HPA or KEDA scaler, not `queue_pending_sessions`.
* **Capacity scaling**: scale on the ratio of the runner's `active_sessions` to `capacity`.
* **Gate on `connected`**: filter the query with `claude_code_self_hosted_orchestrator_connected == 1` per instance, so a disconnected replica's stale value doesn't feed the scaler.

During a full poll outage, every replica disconnected, the gated query returns no data. HPA holds the current replica count on a missing metric, but KEDA's Prometheus scaler at its default `ignoreNullValues: "true"` reads the empty result as zero and scales in; set `ignoreNullValues: "false"` on the ScaledObject, optionally with a `fallback` replica floor.

The following Prometheus Operator `PodMonitor` covers both processes. It selects pods by the `app.kubernetes.io/part-of: claude-code-self-hosted-runner` label and the named `health` port that the [Kubernetes recipe](/docs/en/self-hosted-environments-deploy) sets; adjust the namespaces to match your deployment:

```yaml theme={null}
# Example Prometheus Operator PodMonitor for the Claude Code self-hosted
# runner + orchestrator. Adjust the namespace and label selectors to match
# your deployment. Both the runner and the orchestrator serve /metrics on
# their --health-port (default 8080).
apiVersion: monitoring.coreos.com/v1
kind: PodMonitor
metadata:
  name: claude-code-self-hosted-runner
  namespace: monitoring
spec:
  namespaceSelector:
    matchNames:
      - claude-runners
  selector:
    matchExpressions:
      # Matches the runner Deployment from the Kubernetes recipe, plus any
      # on-demand runner Jobs and orchestrator pods you label the same way
      # and give a named 'health' containerPort.
      - key: app.kubernetes.io/part-of
        operator: In
        values: [claude-code-self-hosted-runner]
  podMetricsEndpoints:
    - port: health
      path: /metrics
      interval: 30s
```

### Sample alert rules

These sample alert rules are a starting point; tune the thresholds for your fleet size:

```yaml theme={null}
# Example Prometheus alert rules for the Claude Code self-hosted runner
# + orchestrator. Tune thresholds for your fleet size and SLOs.
groups:
  - name: claude-code-self-hosted-runner
    rules:
      - alert: ClaudeRunnerPollStale
        expr: claude_code_self_hosted_runner_last_poll_age_seconds > 60
        for: 2m
        labels: {severity: warning}
        annotations:
          summary: "Runner {{ $labels.pod }} has not polled in >60s"
      - alert: ClaudeRunnerVersionDrift
        expr: count(count by (version) (claude_code_self_hosted_runner_info)) > 1
        for: 30m
        labels: {severity: info}
        annotations:
          summary: "Runners are running mixed versions"
      - alert: ClaudeRunnerInitErrorsHigh
        expr: sum by (namespace) (increase(claude_code_self_hosted_runner_session_init_errors_total[10m])) > 3
        for: 5m
        labels: {severity: warning}
        annotations:
          summary: "Sessions are failing before init (checkout hook / git / token / pre-init crash)"
      - alert: ClaudeRunnerPollErrors
        expr: sum by (pod) (rate(claude_code_self_hosted_runner_poll_errors_total[5m])) > 0
        for: 2m
        labels: {severity: warning}
        annotations:
          summary: "Runner {{ $labels.pod }}: PollWork failing ({{ $value | humanize }}/s over 5m)"
      - alert: ClaudeRunnerSessionStartHookErrors
        expr: sum by (namespace) (increase(claude_code_self_hosted_runner_session_start_hook_errors_total[10m])) > 3
        for: 5m
        labels: {severity: warning}
        annotations:
          summary: "SessionStart hooks are failing"

  - name: claude-code-self-hosted-orchestrator
    rules:
      - alert: ClaudeOrchestratorDisconnected
        expr: claude_code_self_hosted_orchestrator_connected == 0
        for: 2m
        labels: {severity: critical}
        annotations:
          summary: "Orchestrator {{ $labels.pod }} cannot reach the Anthropic control plane"
      - alert: ClaudeOrchestratorPollStale
        expr: claude_code_self_hosted_orchestrator_last_poll_age_seconds > 90
        for: 2m
        labels: {severity: warning}
        annotations:
          summary: "Orchestrator {{ $labels.pod }} has not polled in >90s (poll loop waits on hook execution)"
      - alert: ClaudeOrchestratorCircuitBroken
        expr: max by (namespace) (claude_code_self_hosted_orchestrator_queue_circuit_broken_sessions and on (instance) max_over_time(claude_code_self_hosted_orchestrator_connected[2m]) == 1) > 0
        for: 1m
        labels: {severity: critical}
        annotations:
          summary: "Sessions blocked from spawning: {{ $value }}. Read each one's error in the Activity tab, fix the cause, then select Retry"
      - alert: ClaudeOrchestratorPollErrors
        expr: sum by (pod) (rate(claude_code_self_hosted_orchestrator_poll_errors_total[5m])) > 0
        for: 2m
        labels: {severity: warning}
        annotations:
          summary: "Orchestrator {{ $labels.pod }}: PollSpawnHints failing ({{ $value | humanize }}/s over 5m)"
      - alert: ClaudeOrchestratorSpawnHookFailing
        expr: sum by (pod) (increase(claude_code_self_hosted_orchestrator_spawn_hooks_total{result!="ok"}[5m])) > 3
        for: 5m
        labels: {severity: warning}
        annotations:
          summary: "Orchestrator {{ $labels.pod }}: >3 spawn-runner hook failures in 5m"
```

### Alert on lost runners and waiting sessions

To be alerted when runners are lost, sessions wait, or the orchestrator is down, load these Prometheus alert rules beside the sample alert rules:

* **[Fixed fleet](/docs/en/self-hosted-environments-deploy)**: `ClaudeRunnersBelowFloor`
* **[On-demand runners](/docs/en/self-hosted-environments-configuration)**: `ClaudeOrchestratorSessionsWaiting`, `ClaudeOrchestratorQueueWaitHigh`, and `ClaudeOrchestratorAbsent`

#### Alert when a fixed fleet loses runners

`ClaudeRunnersBelowFloor` fires when fewer registered, scraped runners than the floor are left for 10 minutes:

```yaml theme={null}
groups:
  # Fixed fleets only. With on-demand runners the count follows demand,
  # so ClaudeRunnersBelowFloor would fire whenever demand is low.
  - name: claude-code-self-hosted-fixed-fleet-capacity
    rules:
      - alert: ClaudeRunnersBelowFloor
        expr: (count(claude_code_self_hosted_runner_info{namespace="claude-runners"}) or vector(0)) < 2
        for: 10m
        labels: {severity: critical, namespace: claude-runners}
        annotations:
          summary: "Runners registered and scraped: {{ $value }}, below the floor. Check the runner workloads first, then the scrape targets if all are running."
```

* **Floor**: set the `2` in `expr` to about half your replica count, rounded up. With three replicas keep `2`, and the alert fires when one runner or none is left.
* **Namespace**: replace `claude-runners` in the matcher and in `labels`, and copy the alert for each further namespace. If your targets have no `namespace` label, remove the matcher and the label, or the alert reads 0 and fires.
* **`ClaudeRunnerPollStale` and `ClaudeRunnerPollErrors`**: keep them loaded from the sample alert rules, because `ClaudeRunnersBelowFloor` still counts a runner that can't poll

#### Alert when sessions wait for on-demand runners

`ClaudeOrchestratorSessionsWaiting` fires when the number of sessions waiting for a runner stays above 0 for 10 minutes. `ClaudeOrchestratorQueueWaitHigh` fires when over 1% of queue waits in the last 10 minutes exceeded 160 seconds, and that holds for 5 minutes:

```yaml theme={null}
groups:
  # On-demand runners only. Needs no edit for the namespace.
  - name: claude-code-self-hosted-on-demand-capacity
    rules:
      - alert: ClaudeOrchestratorSessionsWaiting
        expr: |
          max by (namespace) (
            claude_code_self_hosted_orchestrator_pool_pending_sessions
            and on (instance)
            max_over_time(claude_code_self_hosted_orchestrator_connected[2m]) == 1
          ) > 0
        for: 10m
        labels: {severity: warning}
        annotations:
          summary: "Sessions waiting for a runner: {{ $value }}, above the threshold for 10 minutes. Check claude_code_self_hosted_orchestrator_spawn_hooks_total by result, then runner workloads that don't start."
      - alert: ClaudeOrchestratorQueueWaitHigh
        expr: |
          histogram_quantile(0.99, sum by (namespace, le) (
            rate(claude_code_self_hosted_orchestrator_session_queue_wait_seconds_bucket[10m])
          )) > 160
        for: 5m
        labels: {severity: warning}
        annotations:
          summary: "Over 1% of queue waits in the last 10 minutes exceeded 160 seconds. Check whether ClaudeOrchestratorDisconnected is firing, then claude_code_self_hosted_orchestrator_spawn_hooks_total by result and claude_code_self_hosted_orchestrator_spawn_hook_duration_seconds."
```

* **Threshold**: if some session is always waiting, raise the `> 0` in `ClaudeOrchestratorSessionsWaiting` above the number you usually see
* **`ClaudeOrchestratorDisconnected`**: keep it loaded from the sample alert rules, because `ClaudeOrchestratorSessionsWaiting` stops firing about 2 minutes after the last orchestrator in the namespace disconnects

#### Alert when the orchestrator is down

To learn that the [orchestrator](/docs/en/self-hosted-environments-configuration) itself is down, load `ClaudeOrchestratorAbsent`. It fires when no orchestrator in the namespace has been scraped for 5 minutes:

```yaml theme={null}
groups:
  # On-demand runners only. Replace claude-runners with the orchestrator's namespace.
  - name: claude-code-self-hosted-on-demand-orchestrator
    rules:
      - alert: ClaudeOrchestratorAbsent
        expr: absent(claude_code_self_hosted_orchestrator_connected{namespace="claude-runners"})
        for: 5m
        labels: {severity: critical}
        annotations:
          summary: "No orchestrator has been scraped for 5 minutes. If it's down, no on-demand runner starts, and sessions wait. Check the orchestrator workload first, then its scrape target if it's running."
```

* **Namespace**: replace `claude-runners` with the orchestrator's namespace, and copy the alert for each further namespace that runs an orchestrator. If your targets have no `namespace` label, remove the matcher, or the alert fires after 5 minutes and stays on.
* **Prometheus servers that don't scrape the orchestrator**: leave the alert out of their rule files, because on such a server it fires after 5 minutes and stays on
* **Don't rely on the orchestrator's other alerts**: they read metrics that the orchestrator itself serves. `ClaudeOrchestratorSessionsWaiting`, `ClaudeOrchestratorQueueWaitHigh`, and the orchestrator's sample alert rules all stop firing within about 10 minutes of the orchestrator going down.

### Pass through session-child metrics

Each session runs in its own child process with its own OpenTelemetry metrics; at `--capacity` above one, the runner rewrites how those child metrics are exposed. Setting `OTEL_METRICS_EXPORTER=prometheus` on the runner host and `CLAUDE_CODE_ENABLE_TELEMETRY=1` in the session's environment, for example from your [wrapper script](/docs/en/self-hosted-environments-configuration) or the runner's own environment, which sessions inherit, re-exposes each child's counter and gauge instruments on the runner's own `/metrics` endpoint, alongside the runner's series. The runner rewrites the child's exporter to push over OTLP to a loopback-only receiver on the health port, tags each series with `session_id` and `client_platform` labels, and evicts a session's series when that session ends. Histograms don't pass through, and a child metric whose name would collide with the runner's own prefix is dropped.

At the default `--capacity 1`, the rewrite doesn't apply: the session's child binds its own Prometheus endpoint on port 9464 as usual.

#### Join a session's metrics to the runner's

To see what idle sessions have cost, join the runner's `claude_code_self_hosted_runner_session_idle_seconds` to Claude Code's cost metric on `ccr_session_id`. The runner's metric doesn't carry that label, so give it one with `label_replace`, as in this query:

```text theme={null}
sum by (ccr_session_id) (claude_code_cost_usage_total)
and on (ccr_session_id)
label_replace(
  claude_code_self_hosted_runner_session_idle_seconds > 600,
  "ccr_session_id", "cse_$1", "session_id", "session_(.*)"
)
```

The query returns one result per session idle for over ten minutes: the cost in US dollars its Claude Code process has counted so far. To join another Claude Code metric, replace `claude_code_cost_usage_total` in the query. The query works at any `--capacity`.

* **`session_id`**: on port 9464, that label on Claude Code metrics holds Claude Code's own [`session.id`](/docs/en/monitoring-usage), which matches no runner series. A join on it returns nothing, so join on `ccr_session_id`.
* **Claude Code metrics have no `ccr_session_id`**: check that [`OTEL_METRICS_INCLUDE_SESSION_ID`](/docs/en/monitoring-usage) isn't set to `false`

### Session lifecycle counter semantics

The `sessions_started_total`, `sessions_completed_total`, `sessions_failed_total`, and `sessions_interrupted_total` counters classify each session by how it ended. Every spawned session child increments `sessions_started_total` at spawn time, and exactly one of the other three increments at exit, so `sessions_started_total` minus the sum of the other three equals the number of session children currently running.

* `completed`: the session ended cleanly. This covers the child exiting on its own with code `0`, the session being archived or deleted while the child was still connected, and the runner handing the slot back cleanly: releasing the session at the idle timeout, the retire time, or the `--kill-session-after-min` limit; a startup timeout; or a server-side deassign the poll loop noticed before the child exited. Increments `sessions_completed_total`.
* `failed`: the child exited on its own with a non-zero code, either a crash or a setup failure after spawn. Increments `sessions_failed_total`.
* `interrupted`: the runner terminated the child for an operational reason that's neither a session success nor a runner fault, such as a drain, or terminating a session that was still on the runner when the `SELF_HOSTED_RUNNER_MAX_LIFETIME_GRACE_MS` (section: Environment-variable-only settings) grace window after its `--kill-session-after-min` limit ended. A Kubernetes rolling restart sending `SIGTERM` is one example of a drain. Increments `sessions_interrupted_total`.

Before v2.1.260, the runner terminated every session that reached its `--kill-session-after-min` limit and counted it in `sessions_interrupted_total`.

The [`post-session` hook](/docs/en/self-hosted-environments-configuration)'s `CLAUDE_RUNNER_EXIT_REASON` variable classifies clean handoffs differently from these counters. The hook reports these events as `interrupted`: a release, a startup timeout, a server deassign, and an archive or delete that the poll noticed first. These counters record the same events as `completed`, because the slot was handed back cleanly. If you reconcile hook receipts against `sessions_completed_total` directly, you undercount completions.

On a one-shot environment, `--capacity 1` with the default `--drain-grace-sec 0`, each runner process exits moments after its one session ends. `sessions_completed_total`, `sessions_failed_total`, and `sessions_interrupted_total` increment only at session end, right before that exit, so a Prometheus scrape every 15 to 60 seconds rarely catches the increment before the runner's series disappears; these three end-of-session counters are the terminal counters the rest of this section refers to. `sessions_started_total` increments at spawn and stays visible for the life of the session, so it reliably shows up, but on a one-shot environment it reads closer to "sessions currently running" than a cumulative count.

Use the series in this table for the corresponding goal instead of the terminal counters:

| Goal | Use |
| :- | :- |
| Throughput | `claude_code_self_hosted_orchestrator_spawn_hooks_total{result="ok"}`, a counter on the long-lived orchestrator that increments once per successful `spawn-runner` hook and stays meaningful under `rate()`. It counts hook invocations rather than sessions, so pre-warming and repeated spawns for the same session diverge it from session counts. |
| Utilization | `sum(claude_code_self_hosted_runner_active_sessions)` against `sum(claude_code_self_hosted_runner_capacity)`, both gauges valid at every scrape regardless of runner lifetime |
| Backlog | `claude_code_self_hosted_orchestrator_pool_pending_sessions` for queue depth, and `claude_code_self_hosted_orchestrator_queue_circuit_broken_sessions`, alerting if above zero |
| Failures | `claude_code_self_hosted_runner_sessions_failed_total`, best effort: real crashes after spawn do increment it, and `rate()` is meaningful on runners that outlive their sessions with `--drain-grace-sec` above `0`. A one-shot environment has the same scrape-window problem as the other terminal counters, so treat any non-zero value you do see as worth investigating. Failures before spawn, such as a checkout hook failure, git preparation, or a token issue, appear only in `session_init_errors_total`. |

The `orchestrator_*` rows exist only on environments running the [on-demand orchestrator](/docs/en/self-hosted-environments-configuration). On a fixed fleet whose runners outlive their sessions, with `--drain-grace-sec` above `0`, use `sum(rate(claude_code_self_hosted_runner_sessions_started_total[5m]))` for throughput; on a one-shot fleet that series has the same scrape-window problem as the terminal counters, so rely on the queued-sessions count instead. Check backlog on the environment's **Activity** tab, on the [**Cloud environments** admin page](https://claude.ai/admin-settings/cloud-environments): the runners don't export a queue-depth series.

To report a session's outcome, use the [`post-session` hook](/docs/en/self-hosted-environments-configuration) instead of the session lifecycle counters.

## What's next

* [Self-hosted environments](/docs/en/self-hosted-environments): the environment, runner, and session model; the [quickstart](/docs/en/self-hosted-environments-quickstart) and [Deploy to production](/docs/en/self-hosted-environments-deploy) hold setup and operations
* [Customize sessions](/docs/en/self-hosted-environments-configuration): wrapper scripts, lifecycle hooks, and on-demand runners
* [Verify session identity](/docs/en/self-hosted-environments-identity): the session token, its claims, and how to verify it


Source: https://code.claude.com/docs/en/self-hosted-environments-identity

# Verify session identity in self-hosted environments

> Verify the CLAUDE_CODE_SESSION_ACCESS_TOKEN JWT so services on your network can trust requests from sessions in your self-hosted environment.

> [!NOTE]
>
> Self-hosted environments are in public beta on Team and Enterprise plans; an [Owner](/docs/en/cloud-environments) enables them by turning on **Allow self-hosted environments** on the [**Cloud environments** admin page](https://claude.ai/admin-settings/cloud-environments). This page covers session identity verification; see the [quickstart](/docs/en/self-hosted-environments-quickstart) for setup and [Deploy to production](/docs/en/self-hosted-environments-deploy) for the fleet recipes.

A [self-hosted environment](/docs/en/self-hosted-environments) lets Claude Code [cloud sessions](/docs/en/claude-code-on-the-web) run on infrastructure you operate instead of on Anthropic's. Because the session runs inside your network, Claude can call your internal services directly. Those services need a way to confirm that a request came from a Claude Code session in your environment, and to identify the user or service identity that created that session.

Every session in a self-hosted environment receives a signed JSON Web Token (JWT) in the `CLAUDE_CODE_SESSION_ACCESS_TOKEN` environment variable. A session presents the token like any bearer credential; for example, a script Claude runs can call your service with `curl -H "Authorization: Bearer $CLAUDE_CODE_SESSION_ACCESS_TOKEN"`. Anthropic signs the token and publishes the verification keys at a public JWKS endpoint. Your services fetch those keys, verify the signature, and read the claims to decide what access to grant.

> [!NOTE]
>
> By default, a session behind a [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy) gets a token that works only through the proxy, so your services can't verify it. To verify session tokens, [register the runner directly](/docs/en/self-hosted-agent-proxy-deploy).

## The session token

Before you write verification code, know what the token establishes and the shape your JWT library will see.

### What the token proves

A valid token establishes some facts and deliberately not others:

* **Proves**: Anthropic issued the token for a specific session in a specific environment, and how the session was created: by a user in your organization, or by your organization's service identity, which is how [Claude Tag channel sessions](https://claude.com/docs/claude-tag/concepts/agent-identity) start
* **Doesn't prove**: which process on the runner host presents it. The token sits in an environment variable inside the session, so any code Claude runs, and any tool or MCP server the session starts, can read and present it.

Two consequences for your services:

* Verify the `aud` claim against your environment ID, the `ccpool_...` value shown with your environment on the [**Cloud environments** admin page](https://claude.ai/admin-settings/cloud-environments), to reject tokens issued to any other organization's environment.
* Scope credentials you derive from the token to what a single coding session should be able to do, not to everything the session's creator can do. See Scope derived credentials.

### Token format

The value of `CLAUDE_CODE_SESSION_ACCESS_TOKEN` has an `sk-ant-cc-` prefix followed by a standard three-part JWT:

```text theme={null}
sk-ant-cc-<base64url header>.<base64url payload>.<base64url signature>
```

Strip the prefix before passing the value to a JWT library. Tokens issued to Anthropic-hosted cloud sessions carry an `sk-ant-si-` prefix instead and are signed by a different key set, so reject any value that doesn't start with `sk-ant-cc-`.

The signature algorithm is `ES256`, which is ECDSA on the P-256 curve with SHA-256. The token header carries a `kid` that identifies which key in the JWKS signed it.

## Verify the token

Verification runs in one of two places. Services on your network verify the token cryptographically against Anthropic's published keys, and wrapper scripts inside the session can use the runner binary's built-in decoder instead.

### Verify the token from your service

Anthropic publishes the verification keys at a public, unauthenticated endpoint:

```text theme={null}
https://api.anthropic.com/v1/code/.well-known/jwks.json
```

The response is a standard [JSON Web Key Set](https://www.rfc-editor.org/rfc/rfc7517). Anthropic rotates the signing keys periodically, and keys from before a rotation remain in the set long enough that tokens they signed continue to verify, so don't pin a single key. The endpoint sets `Cache-Control: public, max-age=300`, so caching the key set and refetching every five minutes is safe.

Verify each incoming token against these checks:

**1. Check the prefix**

Reject the value if it doesn't start with `sk-ant-cc-`, then remove that prefix. The remainder is a standard compact JWT.

**2. Verify the signature**

Fetch the JWKS, select the key whose `kid` matches the token header, and verify the `ES256` signature. Reject tokens whose `alg` header is not `ES256`. If a token arrives with a `kid` that isn't in your cached key set, refetch the JWKS once before rejecting it: after a rotation, new tokens are signed with a key your cached set doesn't have yet.

**3. Verify the issuer**

Reject the token if `iss` is not exactly `ccr`.

**4. Verify the audience against your environment**

The `aud` claim is an array. Reject the token unless it contains your environment ID, which has the form `ccpool_...`. The environment ID is shown in your environment's detail dialog on the [**Cloud environments** admin page](https://claude.ai/admin-settings/cloud-environments), and appears as the `ccr:pool_id` claim in any of the environment's session tokens. This check is what scopes the token to your environment and rejects tokens issued to other organizations.

**5. Verify the role**

Reject the token if `ccr:role` is not exactly `session_worker`. Other tokens issued for self-hosted environments, such as environment secrets, runner tokens, and work orders, are signed by the same key set but carry different roles.

**6. Verify expiry**

Reject the token if `exp` is in the past. Anthropic issues session tokens with a four-hour lifetime by default and a maximum of eight hours. The runner refreshes the token before expiry and pushes the new value to the session, so subprocesses that Claude starts after a refresh inherit it. One session can therefore present several distinct valid tokens to your service over its lifetime.

**7. Read the identity**

The creating user's identity is in the `act` claim. `act.sub` is their Anthropic user ID in the prefixed form `user:<id>`, and `act.email`, when the creating surface recorded one, is their email address. Sessions your organization's service identity creates carry an `agent:` subject instead. Treat a session as user-created only when `act.sub` carries the `user:` prefix, rather than testing whether identity claims are absent.

See the claims reference for the full structure and the flat duplicate claims.

The checks map directly onto standard JWT libraries. The examples below implement the full sequence in Node.js with [`jose`](https://www.npmjs.com/package/jose), which handles JWKS fetching, caching, and `kid` selection, and in Python with [`PyJWT`](https://pyjwt.readthedocs.io/) and its built-in JWKS client.

> [tab] Node.js (jose)
>
> ```typescript theme={null}
> import { createRemoteJWKSet, jwtVerify } from "jose";
>
> const JWKS = createRemoteJWKSet(
>   new URL("https://api.anthropic.com/v1/code/.well-known/jwks.json")
> );
>
> const PREFIX = "sk-ant-cc-";
> const EXPECTED_POOL_ID = "ccpool_...";
>
> export async function verifySessionToken(raw: string) {
>   if (!raw.startsWith(PREFIX)) {
>     throw new Error("not a self-hosted runner session token");
>   }
>   const jwt = raw.slice(PREFIX.length);
>
>   const { payload } = await jwtVerify(jwt, JWKS, {
>     issuer: "ccr",
>     audience: EXPECTED_POOL_ID,
>     algorithms: ["ES256"],
>   });
>
>   if (payload["ccr:role"] !== "session_worker") {
>     throw new Error("token is not a session_worker token");
>   }
>
>   const act = payload.act as { email?: string; sub?: string };
>   return {
>     sessionId: payload["ccr:session_id"] as string,
>     poolId: payload["ccr:pool_id"] as string,
>     orgId: payload["ccr:org_id"] as string,
>     creatorEmail: act?.email,
>     creatorSub: act?.sub,
>   };
> }
> ```

> [tab] Python (PyJWT)
>
> ```python theme={null}
> import jwt
> from jwt import PyJWKClient
>
> JWKS_URL = "https://api.anthropic.com/v1/code/.well-known/jwks.json"
> PREFIX = "sk-ant-cc-"
> EXPECTED_POOL_ID = "ccpool_..."
>
> jwks = PyJWKClient(JWKS_URL)
>
>
> def verify_session_token(raw: str) -> dict:
>     if not raw.startswith(PREFIX):
>         raise ValueError("not a self-hosted runner session token")
>     token = raw.removeprefix(PREFIX)
>
>     signing_key = jwks.get_signing_key_from_jwt(token)
>     payload = jwt.decode(
>         token,
>         signing_key.key,
>         algorithms=["ES256"],
>         issuer="ccr",
>         audience=EXPECTED_POOL_ID,
>     )
>
>     if payload.get("ccr:role") != "session_worker":
>         raise ValueError("token is not a session_worker token")
>
>     act = payload.get("act") or {}
>     return {
>         "session_id": payload["ccr:session_id"],
>         "pool_id": payload["ccr:pool_id"],
>         "org_id": payload["ccr:org_id"],
>         "creator_email": act.get("email"),
>         "creator_sub": act.get("sub"),
>     }
> ```

### Verify the token inside the session

[Wrapper scripts](/docs/en/self-hosted-environments-configuration) run inside the session, before Claude starts. Instead of calling a JWT library, they can run the runner binary's `self-hosted-runner decode-token` subcommand. The subcommand reads the token from a positional argument, from `CLAUDE_CODE_SESSION_ACCESS_TOKEN`, or from piped stdin, in that order, then strips the prefix, verifies the signature against the JWKS endpoint, checks expiry, and prints the claims as JSON. The subcommand performs the signature and expiry checks only; it doesn't check `iss`, `aud`, or `ccr:role`. When your wrapper's auth decision depends on those claims, read them from the printed JSON and compare them explicitly.

This command extracts the creator identity, preferring the email address, then the creator's `act.sub` subject, `user:<id>` or `agent:<id>`:

```bash theme={null}
"$CLAUDE_RUNNER_CLAUDE_BIN" self-hosted-runner decode-token | jq -re '.act.email // .act.sub'
```

Wrappers receive the absolute path to the runner's own binary in `CLAUDE_RUNNER_CLAUDE_BIN`; use that path rather than a PATH-resolved `claude` so the decode runs on the same binary the runner itself uses.

Use `jq -re` rather than `jq -r` so a missing claim causes a non-zero exit. With `-r` alone, a missing claim prints the literal string `null` and exits zero, which silently passes a bad value downstream.

If `decode-token` can't fetch the keys from the JWKS endpoint or can't verify the token, it prints the reason to stderr, prints no claims, and exits with code 1. Pass `--no-verify` to `decode-token` only for offline inspection where the JWKS endpoint is unreachable.

## Claims reference

Read identity from the `ccr:*` namespace and the `act` chain; the flat `account_email`, `organization_uuid`, and `account_uuid` claims are backward-compatibility duplicates that may be removed. Sessions your organization's service identity creates carry an `agent:` subject in `act.sub` and omit `act.email`, `ccr:account_id`, `account_email`, and `account_uuid`.

The two email claims are optional for user-created sessions too. Anthropic records them at session creation only when the creating request's credentials carry an email, and a session dispatched from the CLI can lack both. Key identity on `act.sub` or `ccr:account_id` rather than on email. Tokens can also carry additional claims beyond this table; ignore claims you don't recognize. The table below lists the session token claims relevant to verification.

| Claim | Type | Description |
| :- | :- | :- |
| `iss` | string | Always `ccr`. |
| `sub` | string | `ccr:session:<session_id>`. |
| `aud` | array of strings | Always contains `anthropic-api`. For sessions in self-hosted environments the array also contains your environment ID, such as `ccpool_...`. Verify the environment ID, not `anthropic-api`. |
| `exp` | number | Expiry as a Unix timestamp. Four-hour default lifetime, eight-hour maximum. |
| `iat` | number | Issued-at as a Unix timestamp. |
| `jti` | string | Unique token identifier. |
| `ccr:role` | string | Always `session_worker` for session tokens. |
| `ccr:session_id` | string | The session ID in `cse_...` form. Same value as the suffix of `sub`, and the same string as [`CLAUDE_CODE_REMOTE_SESSION_ID`](/docs/en/self-hosted-environments-configuration). To match it to the `CLAUDE_RUNNER_SESSION_ID` that [lifecycle hooks](/docs/en/self-hosted-environments-configuration) receive, replace the `cse_` prefix with `session_`. |
| `ccr:pool_id` | string | Your environment ID. Same value that appears in `aud`. |
| `ccr:org_id` | string | Your Anthropic organization ID. |
| `ccr:account_id` | string | The creating user's Anthropic account ID: the value of `act.sub` without the `user:` prefix, a tagged `user_...` ID. The same value the [spawn-runner hook](/docs/en/self-hosted-environments-configuration)'s `CLAUDE_RUNNER_ACCOUNT_ID` carries and [`--lock-to-account`](/docs/en/self-hosted-environments-reference) accepts, so the three compare as equal strings. |
| `account_email` | string | Duplicate of `act.email`; absent whenever `act.email` is. |
| `organization_uuid` | string | Your Anthropic organization UUID. |
| `account_uuid` | string | The creating user's Anthropic account UUID. |
| `act` | object | [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693) delegation chain. See The `act` chain. |

### The `act` chain

The `act` claim records the full delegation path from the user or service identity that created the session down to the [environment](/docs/en/self-hosted-environments) whose secret admitted the runner, and the identity that created that secret. The creator is the outermost actor, so `act.sub` identifies them directly.

| Path | Description |
| :- | :- |
| `act.sub` | The creating user's Anthropic user ID, in the form `user:<id>`, or `agent:<id>` when your organization's service identity created the session. |
| `act.email` | The creating user's email address, when one was recorded at session creation. Don't require it; key on `act.sub`. |
| `act.attested_by` | Reserved for the upstream identity provider's attestation for the creating user. Expect it to be absent, and don't depend on it. Key on `act.sub`. If you need an address, read `act.email` when it's present. |
| `act.act` | The runner that spawned the session. `act.act.sub` is `ccr:runner:<runner_id>`. |
| `act.act.act` | The environment. `act.act.act.sub` is `ccr:pool:<pool_id>`. |
| `act.act.act.act` | The identity that created the environment secret the runner registered with. The chain ends here. |

## Scope derived credentials

The session token identifies the user or service identity that created the session, but don't treat it as equivalent to that creator logging in directly. The token sits in an environment variable inside the session, so any code Claude runs, and any tool or MCP server the session starts, can read and present it.

Verification is also offline: a token that verifies against the JWKS stays valid until its `exp`, whatever has happened to the session since, and Anthropic doesn't publish a revocation feed for session tokens. Bound anything you derive from the token accordingly.

When your service exchanges the token for internal credentials, issue credentials scoped to what one coding session should reach:

* **Limit capabilities**: grant read and write access to the resources the session needs for coding tasks, not administrative capabilities the creator holds elsewhere.
* **Limit lifetime**: bound derived credentials to the token's `exp`, or shorter.
* **Audit as the session**: record the `ccr:session_id` and `jti` alongside the creator identity so you can trace actions back to a specific session.

## Related environment variables

The creator identity also appears in plain environment variables on two surfaces that never verify the token:

* **The [`spawn-runner` hook](/docs/en/self-hosted-environments-configuration), on the orchestrator**: the hook runs before any runner exists for a queued session and receives the creator identity in variables such as `CLAUDE_RUNNER_ACCOUNT_EMAIL` and `CLAUDE_RUNNER_ACCOUNT_ID`. The orchestrator reads them from the work order, the signed single-use token that authorizes spawning one runner, without verifying the work order's signature itself; the claims are trusted because the work order arrives over the orchestrator's connection to Anthropic, which the environment secret authenticates.
* **[Wrapper scripts](/docs/en/self-hosted-environments-configuration), inside the session**: wrappers receive `CCR_SESSION_ACCOUNT_EMAIL`, the creator's email pre-extracted from the token without signature verification. The variable is suitable for labelling, such as commit trailers, not for auth decisions.

Use the plain variables for orchestrator-side decisions such as selecting a machine image. Use `CLAUDE_CODE_SESSION_ACCESS_TOKEN` when a downstream service needs independent cryptographic proof rather than trusting the runner's environment.

## What's next

* [Self-hosted environments](/docs/en/self-hosted-environments): the environment, runner, and session model; the [quickstart](/docs/en/self-hosted-environments-quickstart) and [Deploy to production](/docs/en/self-hosted-environments-deploy) hold setup and operations
* [Customize sessions](/docs/en/self-hosted-environments-configuration): wrapper scripts that consume the token, and the `spawn-runner` hook
* [Reference](/docs/en/self-hosted-environments-reference): CLI flags, environment variables, and metrics


Source: https://code.claude.com/docs/en/self-hosted-agent-proxy

# Self-hosted Agent Proxy

> Understand the self-hosted Agent Proxy for self-hosted sessions: how requests flow through it, where credentials come from, and its main limits.

A self-hosted Agent Proxy is a proxy you run in your own network, between the Claude Code sessions in your [self-hosted environment](/docs/en/self-hosted-environments) and the services they call. With it, sessions on your self-hosted [runners](/docs/en/self-hosted-environments) can use the [Claude Tag bundles](https://claude.com/docs/claude-tag/concepts/glossary#bundle) on claude.ai that apply to them (section: Which sessions get bundle credentials). A bundle is a named set of access, such as connectors and allowed domains, that you create in Claude Tag.

The proxy checks a session's requests with Anthropic before it forwards them. When Anthropic allows a request, the proxy adds the credential that your organization saved for the request's host and forwards the request. Your sessions can then use your internal APIs and tools without being given your services' credentials. To set up the proxy, see [Set up the self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy-setup).

The proxy is in public beta, needs [Claude Tag set up](/docs/en/self-hosted-agent-proxy-setup), and isn't available with restricted compliance settings (section: Bundle and compliance limits of the Agent Proxy), such as [HIPAA](/docs/en/legal-and-compliance). Self-hosted environments' [availability limits](/docs/en/self-hosted-environments) apply. The proxy is available in Anthropic's [supported regions](https://www.anthropic.com/supported-countries). The self-hosted Agent Proxy is separate from [Agent Proxy](https://claude.com/docs/claude-tag/concepts/agent-identity#agent-proxy), which Anthropic runs for Anthropic-hosted environments.

## How the self-hosted Agent Proxy works

A self-hosted Agent Proxy adds a fourth part to the environment, runners, and sessions of a [self-hosted environment](/docs/en/self-hosted-environments).

By default, the runner [registers](/docs/en/self-hosted-agent-proxy-deploy) and polls through the proxy. Claude Code on the runner sends the session's requests to the proxy, Anthropic API calls included. The proxy needs a machine or a Kubernetes pod of its own in your network, separate from every runner. A session can reach whatever its runner's [egress rule](/docs/en/self-hosted-agent-proxy-setup) allows, so limit that rule to the proxy.

This diagram shows where each part runs, including the optional [orchestrator](/docs/en/self-hosted-environments-configuration) that starts on-demand runners, and what goes to Anthropic:

### Path of a session's request through the Agent Proxy

When a session sends a request through the Agent Proxy, the request goes through these steps:

1. The proxy decrypts the request with its interception certificate authority (CA), which your sessions trust.
2. If you installed a [request hook](/docs/en/self-hosted-agent-proxy-hooks), the hook can block or answer the request first.
3. The proxy sends Anthropic a [check](/docs/en/self-hosted-agent-proxy-data) that describes the request, and Anthropic answers what the proxy should do with it.
4. For a request that Anthropic allows, the proxy adds the credential for the request's host, if one is set up, and forwards the request to the host from your network. Apart from [Anthropic hosts allowed by default](/docs/en/self-hosted-agent-proxy-reference), a session's request to a host that no bundle or directly added connector or domain (section: Which sessions get bundle credentials) allows is refused. That includes HTTPS git clones, unless they use [Anthropic-managed git](/docs/en/self-hosted-environments-deploy).

[Connections to the Anthropic API](/docs/en/self-hosted-agent-proxy-data) and [GitHub traffic with Anthropic-managed git](/docs/en/self-hosted-agent-proxy-data) skip some of these steps.

The proxy runs in your network, but some data from your sessions' requests reaches Anthropic. For a data flow diagram and the details, see [What the self-hosted Agent Proxy sends to Anthropic](/docs/en/self-hosted-agent-proxy-data).

## Where the Agent Proxy gets credentials

The Agent Proxy adds a credential to a session's request from its secrets file, its own cloud identity, or credentials saved in your organization's settings:

* **The proxy's secrets file**: a YAML file on the proxy's machine. A credential in claude.ai names an entry with a [secret reference](/docs/en/self-hosted-agent-proxy-credentials). To set one up, follow [Use a secret reference](/docs/en/self-hosted-agent-proxy-credentials).
* **The proxy's own cloud identity**: on AWS or Google Cloud, the proxy can sign requests or get tokens as the identity of the machine or pod it runs on. To limit what sessions can do with that identity, see [Cloud identity for the self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy-credentials).
* **Your organization's settings**: credentials you save in a bundle in [**Organization settings > Claude Tag**](https://claude.ai/admin-settings/claude-tag).

Anthropic stores a secret when you save the secret itself, or sign in to a service with OAuth, in your organization's settings. For which secrets and tokens pass between Anthropic and the proxy, see [Credentials with a self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy-data).

Sessions can use whatever a saved credential can reach. If a service repeats a credential in its response, the session can also read it. Calls that use the proxy's cloud identity can return secrets or credentials to the session, so keep [secret stores and other risky hosts](/docs/en/self-hosted-agent-proxy-credentials) out of that identity's secrets file entry. Save narrowly scoped, short-lived tokens.

For GitHub, save a token without admin rights:

* **GitHub tokens**: save a fine-grained or GitHub App token without administration permissions.
* **Classic GitHub tokens**: if you save one, it should come from a bot account that isn't a repository, organization, or site admin.

Keep the Anthropic API's host, `api.anthropic.com`, out of the allowed domains and credentials in your bundles, including through a wildcard such as `*.anthropic.com`. Otherwise, requests to it can fail with repeated 401s.

### Which sessions get bundle credentials

A session can use a bundle only where the bundle applies. To choose where a bundle applies, open it from the **Bundles** tab under **Claude's access** in [**Organization settings > Claude Tag**](https://claude.ai/admin-settings/claude-tag), and use the switches under **Where it applies**:

* **Slack, a workspace, or a channel**: the bundle reaches Claude Tag sessions there. See [where a bundle applies](https://claude.com/docs/claude-tag/admins/attach-to-scope#choose-where-a-bundle-applies). By default, Slack users there don't need a Claude account to ask Claude to use the bundle. To limit who can use Claude in Slack, see [Restrict who can use Claude](https://claude.com/docs/claude-tag/admins/restrict-access#restrict-who-can-use-claude).
* **Everywhere**: the bundle also reaches other cloud sessions, such as those started at claude.ai/code. It reaches cloud sessions in Anthropic-hosted environments too.
* **PR Steward**: PR Steward gets a bundle's credentials only when [its switch is on](/docs/en/pr-steward-setup).

A connector or domain that an admin [adds directly to Slack, a workspace, or a channel](https://claude.com/docs/claude-tag/admins/attach-to-scope#add-a-single-connector-repository-plugin-or-skill) also reaches Claude Tag sessions there, without a bundle. A connector with access set at **Everywhere**, under **Assign access** on its page, also reaches other cloud sessions. Count these too when you check what sessions can reach.

## Limits of the self-hosted Agent Proxy

Check these limits before you move sessions behind the Agent Proxy, starting with what a session can still reach and send:

* **Paths around the proxy**: the proxy doesn't stop sessions from reaching the Anthropic API directly wherever their [egress rule](/docs/en/self-hosted-agent-proxy-setup) allows it, or from reading the secret that a runner starts with. To plan for each path, see [Paths a session keeps around the Agent Proxy](/docs/en/self-hosted-agent-proxy-deploy).
* **Data sessions send out**: a session can send anything it has read, such as your code or an API response, to any host it can reach, including every host that your bundles allow. Allow only the hosts, methods, and paths that sessions need. Some [Anthropic hosts are allowed by default](/docs/en/self-hosted-agent-proxy-reference), and you can block requests to them. To block requests by their content, use a [request hook](/docs/en/self-hosted-agent-proxy-hooks), within [its limits](/docs/en/self-hosted-agent-proxy-hooks).

### Bundle and compliance limits of the Agent Proxy

Check your bundles and your organization's compliance settings against these limits of the Agent Proxy:

* **Restricted compliance settings**: the proxy isn't available to organizations with [HIPAA enabled](/docs/en/legal-and-compliance), [customer-managed encryption keys](https://platform.claude.com/docs/en/manage-claude/cmek) (CMEK), or FERPA settings, which [Claude for Teachers](https://support.claude.com/en/articles/15926041-claude-for-teachers-your-data-and-our-terms) organizations have. [Zero Data Retention](/docs/en/zero-data-retention), [BAA](/docs/en/legal-and-compliance), and CMEK agreements don't cover the self-hosted Agent Proxy. Self-hosted environments' [availability limits](/docs/en/self-hosted-environments) also apply, including for Zero Data Retention. If your organization's compliance settings block the proxy, requests fail with a 403 or a 503. Contact your Anthropic account team.
* **Bundles for one environment**: when a bundle's **Everywhere** switch (section: Which sessions get bundle credentials) is on, you can't limit the bundle to the sessions of one self-hosted environment.
* **Credential types**: Claude can't use Claude Tag's [federated connections](https://claude.com/docs/claude-tag/admins/federated-access/limits#where-federated-connections-work) or [**Body parameter**](https://claude.com/docs/claude-tag/admins/connections/custom#credential-types) credentials through the proxy.

### Tool and protocol limits of the Agent Proxy

Check which of your sessions' tools and protocols work through the Agent Proxy:

* **Git and GitHub**: through the proxy, git over SSH and GitHub's GraphQL API don't work, and other git and GitHub access needs setup. See [Git and GitHub limits behind a self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy-deploy).
* **Direct connections and certificate checks**: the [runner egress rule](/docs/en/self-hosted-agent-proxy-setup) blocks programs that connect without the proxy, such as database clients and tools that ignore the session's proxy settings. The proxy decrypts HTTPS, so a tool with a trust store of its own needs [the proxy's CAs](/docs/en/self-hosted-agent-proxy-setup) added.
* **gRPC and WebSockets**: WebSockets to hosts other than the Anthropic API fail through the proxy. gRPC clients, such as some Google Cloud client libraries and Claude Code's `grpc` telemetry export, fail too. Use a library's REST transport where available. For telemetry, set the [`OTEL_EXPORTER_OTLP_PROTOCOL`](/docs/en/monitoring-usage) variable to `http/protobuf` and `OTEL_EXPORTER_OTLP_ENDPOINT` to your collector's HTTP endpoint. [Allow `POST` to its host and port](https://claude.com/docs/claude-tag/admins/add-connections#add-a-domain) in a bundle that applies to your sessions (section: Which sessions get bundle credentials).
* **API tracing**: if you use [OpenTelemetry tracing for the Claude API](https://platform.claude.com/docs/en/manage-claude/opentelemetry), your traces can miss model calls from sessions behind the proxy. Use [Claude Code monitoring](/docs/en/monitoring-usage) for these sessions.

### Other limits of the Agent Proxy

Check your network and environments against these limits of the Agent Proxy:

* **Runner versions**: once an environment has an [Agent Proxy key](/docs/en/self-hosted-agent-proxy-data), its sessions on an outdated Claude Code can fail, even on runners that don't use the proxy. [Update all the environment's runners](/docs/en/self-hosted-agent-proxy-setup) before you issue the key.
* **Corporate egress proxies**: forwarded session traffic and OAuth 2.0 token requests ignore `HTTPS_PROXY`, so the proxy's machine needs a [direct route](/docs/en/self-hosted-agent-proxy-reference) to the hosts that those requests go to, including the Anthropic API.
* **IPv6-only networks**: the proxy can't connect to IPv4-only hosts that your network reaches through NAT64.
* **Work in other environments**: Anthropic [refuses some built-in session tool calls](/docs/en/self-hosted-agent-proxy-troubleshooting) that send work outside the session's environment, such as starting a session in an Anthropic-hosted environment.

## Related resources

* [Set up the self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy-setup): prerequisites, the setup steps, and pointing runners at the proxy
* [What the self-hosted Agent Proxy sends to Anthropic](/docs/en/self-hosted-agent-proxy-data): data flow, request checks, API calls, and GitHub traffic
* [Agent Proxy reference](/docs/en/self-hosted-agent-proxy-reference): settings, exit statuses, files, ports, and refused address ranges
* [Self-hosted environments](/docs/en/self-hosted-environments): how runners, environments, and sessions fit together


Source: https://code.claude.com/docs/en/self-hosted-agent-proxy-setup

# Set up the self-hosted Agent Proxy

> Set up a self-hosted Agent Proxy on a Linux VM, place its key, and point your self-hosted runners at it.

Set up a [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy) on a Linux VM, then point your runners at it. The proxy is in public beta. Check [its limits](/docs/en/self-hosted-agent-proxy) before you set it up.

> [!NOTE]
>
> These cases are covered on other pages:
>
> * **A proxy in Kubernetes**: see [Run the Agent Proxy in a Kubernetes pod](/docs/en/self-hosted-agent-proxy-deploy)
> * **Settings and add-ons**: see the [Agent Proxy reference](/docs/en/self-hosted-agent-proxy-reference), [Credentials](/docs/en/self-hosted-agent-proxy-credentials), and [Hooks and redaction](/docs/en/self-hosted-agent-proxy-hooks)
> * **A proxy that's already running**: see [Update the Agent Proxy or replace its key](/docs/en/self-hosted-agent-proxy-troubleshooting)

Check Before you start, then work through setup in this order:

1. Update all your environment's runners (section: Issue and place the Agent Proxy key) before you issue its first Agent Proxy key.
2. Set up the proxy (section: Set up the self-hosted Agent Proxy) on its own VM.
3. Point runners at it (section: Point runners at the Agent Proxy), and replace them under the runner egress rule (section: Apply the runner egress rule).
4. Check that runners use it (section: Check that runners use the Agent Proxy).

## What a finished setup looks like

When setup is done, each part is in this state:

| Part | Finished state |
| :- | :- |
| Proxy (section: Set up the self-hosted Agent Proxy) | Runs alone on its own VM or [pod](/docs/en/self-hosted-agent-proxy-deploy), as a non-root account, and passes [`doctor`](/docs/en/self-hosted-agent-proxy-troubleshooting), apart from its update-host line in a pod. Identities that sessions can use have none of the rights ruled out in Protect the Agent Proxy VM and its disk. |
| Proxy network (section: Network access for each machine) | Takes connections on its listener only from your runners' network or a [TLS terminator](/docs/en/self-hosted-agent-proxy-reference) in front of it. Reaches the Anthropic API and the hosts that your sessions call, but not the [internal ranges you block](/docs/en/self-hosted-agent-proxy-reference). |
| Key and CAs (section: Set up the self-hosted Agent Proxy) | The Agent Proxy key is only where the proxy reads it, and only the proxy uses the certificate authorities (CAs) you created for it |
| Claude Tag bundles (section: Hosts that sessions reach through the Agent Proxy) | Apply to your runners' sessions and allow the hosts they need, with a credential where a host needs a sign-in |
| Runners (section: Runner requirements behind the Agent Proxy) | Have the proxy's address, trust its CAs (section: Trust the CAs of a self-hosted Agent Proxy), run as a non-root user, and reach only what the egress rule (section: Apply the runner egress rule) allows. Their cloud identity and Kubernetes service account have none of the rights ruled out in Protect the Agent Proxy VM and its disk. |
| Sessions (section: Check that runners use the Agent Proxy) | Reach allowed hosts through the proxy, and don't start while the proxy is stopped, unless the runner sets `SELF_HOSTED_RUNNER_SKIP_AGENT_PROXY_CHECK=1` |

> [!TIP]
>
> The [Claude Code CLI](/docs/en/quickstart) can read these pages and help you through the steps. Enter the Agent Proxy key and any passwords yourself, in your own terminal, and review each change before it runs. Your [permission mode](/docs/en/permission-modes) decides which commands run without asking.

## Before you start

Check that you have what setup needs, and open the network paths each machine uses.

### What setup needs

Have these ready before you set up the proxy:

* Permission to manage your whole organization, to issue the [Agent Proxy key](/docs/en/self-hosted-agent-proxy-data) at [**Organization settings > Cloud environments**](https://claude.ai/admin-settings/cloud-environments)
* A [self-hosted environment](/docs/en/self-hosted-environments-quickstart). For a new one, start its runners after the proxy. If your environment already has running runners, plan to replace them twice: before you issue the first key (section: Issue and place the Agent Proxy key), and when you switch runners to the egress rule. Each replacement interrupts their sessions, which can [lose unpushed work](/docs/en/self-hosted-environments-deploy).
* [Claude Tag](https://claude.com/docs/claude-tag/admins/setup-overview), set up and turned on so that the **Bundles** tab appears, and an Owner or a [Claude Tag admin](https://claude.com/docs/claude-tag/concepts/glossary#claude-tag-admin) to save bundles
* A Linux VM on an x86-64 or 64-bit Arm CPU, separate from your runners. For Kubernetes, see [the pod steps](/docs/en/self-hosted-agent-proxy-deploy).
* The values the steps use: the proxy's address and port, your runners' address range, the network you connect from, and each host, port, and private CA that sessions call.

### Network access for each machine

Set inbound and outbound rules for the proxy, its runners, and any [orchestrator](/docs/en/self-hosted-environments-configuration), on VMs or in pods.

This diagram numbers the paths to allow and marks the paths to block:

The following table shows what to allow and block on each machine, with numbers that match the diagram's arrows:

| Machine | Direction | Allow | Block |
| :- | :- | :- | :- |
| Runner | Outbound | **1**: the proxy only, which carries the runner's Anthropic API calls. For exceptions and when to limit egress, see the egress rule (section: Apply the runner egress rule). | The internet, internal hosts, DNS, and cloud metadata, for the runner's user or pod. Also the Anthropic API, except for runners that [register directly](/docs/en/self-hosted-agent-proxy-deploy) or during a proxy rollback. |
| Runner | Inbound | **6**: the [health port](/docs/en/self-hosted-environments-reference), 8080 unless you set `--health-port`, from probes and monitoring. Also port 9464 from monitoring that scrapes [session metrics](/docs/en/self-hosted-environments-reference) at capacity 1. On a VM, SSH if you need it, only from the network you connect from. | Other inbound traffic. For pods, see the example policy (section: Apply the runner egress rule). |
| Proxy | Inbound | **1**: the listener, on the port you set, 8443 in the examples, only from your runners' network or a [TLS terminator](/docs/en/self-hosted-agent-proxy-reference) in front of it. **6**: optionally, the [health listener](/docs/en/self-hosted-agent-proxy-reference) on port 8081, only from your monitoring, probes, and load balancer health checks. On a VM, SSH, only from the network you connect from. | All other inbound traffic, over IPv4 and IPv6 |
| Proxy | Outbound | Every destination you don't block. With an allowlist, keep these paths. **2**: every host and port your sessions call, including [Anthropic hosts allowed by default](/docs/en/self-hosted-agent-proxy-reference). **3**: DNS, the machine's OS update mirrors, `claude.ai`, `downloads.claude.ai`, and any [cloud services](/docs/en/self-hosted-agent-proxy-reference) it uses. **4**: the Anthropic API on port 443. | [Internal ranges sessions don't need](/docs/en/self-hosted-agent-proxy-reference) |
| [Orchestrator](/docs/en/self-hosted-environments-configuration), for on-demand runners | Outbound | **5**: the Anthropic API on port 443. Also DNS, and what your platform needs to start runners. | Other destinations, if you limit its egress |
| Orchestrator | Inbound | **6**: its health port, 8080 unless you set `--health-port`, from probes and monitoring | Other inbound traffic |

With [IP allowlisting](/docs/en/self-hosted-environments-deploy) on, add the proxy's outbound address to the IP allowlist. To reach the proxy's health listener from monitoring or probes, set the `SELF_HOSTED_AGENT_PROXY_HEALTH_ADDR` environment variable to `:8081` in the example unit (section: Write the Agent Proxy service).

Make sure no device between the proxy and the Anthropic API removes headers or query parameters, on the direct route or through a corporate egress proxy.

#### Limit inbound access to the Agent Proxy VM

If your cloud has a network firewall or security groups, set the proxy's inbound rules there. Check that no [broad internal rule](/docs/en/self-hosted-agent-proxy-troubleshooting) opens the listener. For a pod, see [the pod's network access](/docs/en/self-hosted-agent-proxy-deploy).

On a VM without a network firewall or security groups, apply the same rules with a host firewall such as nftables. Also allow loopback, replies to outbound connections, and IPv6 neighbor discovery. Load it before the proxy starts, and make sure a reload of the firewall service keeps the rules. Test a new SSH connection before you close the current one.

#### Allow outbound access from the Agent Proxy VM

If you use an outbound allowlist for the proxy's VM, include each of the proxy's outbound paths (section: Network access for each machine). For the Anthropic API, which needs a direct route, use its [inbound addresses](https://platform.claude.com/docs/en/api/ip-addresses#inbound-ip-addresses). For `claude.ai` and `downloads.claude.ai`, which install and update the proxy's Claude Code, use a firewall that matches host names.

## Set up the self-hosted Agent Proxy

Follow these steps in order on the proxy's VM, such as over SSH, with your own platform's tools. Where a step says your own terminal, type the command yourself, outside any Claude Code session.

### Prepare the Agent Proxy VM

Run the proxy alone on its VM, away from your runners and sessions. Choose a fixed address for runners to connect to, because their egress rule (section: Apply the runner egress rule) and hosts entries name it. Allow SSH only from the network you connect from. Give the VM no cloud identity, or one of its own that has only what the proxy needs, not the cloud's default account.

### Protect the Agent Proxy VM and its disk

Protect the VM, whose disk contains the proxy's keys and any stored secrets. Protect runner and [orchestrator](/docs/en/self-hosted-environments-configuration) disks too, because they can contain the [environment secret](/docs/en/self-hosted-environments) or other sessions' code and transcripts.

> [!WARNING]
>
> Limit the rights of identities that sessions can use, including the runners' identity, the [proxy's cloud identity](/docs/en/self-hosted-agent-proxy-credentials), and credentials in [bundles](https://claude.com/docs/claude-tag/concepts/glossary#bundle) or the [secrets file](/docs/en/self-hosted-agent-proxy-credentials).
>
> Make sure these identities give sessions no route to the machines, disks, snapshots, VM images, or secrets of the proxy, other runners, or the orchestrator. For example, rule out these rights:
>
> * **Cloud projects or accounts that host the proxy, a runner, or the orchestrator**: creating, changing, or deleting VMs, apart from a runner deleting its own VM. Also rule out running commands on VMs, deploying code, and reading or copying disks, snapshots, or VM images.
> * **Kubernetes clusters that host any of them**: reading Secrets, exec into pods, or creating, changing, or deleting resources, in any namespace, and cluster-wide roles.
> * **Secret managers**: reading the secrets that the proxy, runners, or the orchestrator use, apart from the proxy reading its own and each runner reading the secret it starts with (section: Limit runner privileges, secrets, and host access).
> * **Identities and grants**: running workloads as, assuming, impersonating, or creating credentials for the identities that the proxy's VM or the orchestrator uses. Also rule out granting anyone these rights, or any role or permission in those projects, accounts, clusters, and secret managers.
>
> Give the orchestrator an identity that sessions can't use. If a runner's start script [deletes its VM](/docs/en/self-hosted-environments-configuration), let each runner delete only its own VM. If your cloud can't enforce that, delete finished VMs from outside the runner.
>
> Before you let sessions use the proxy's cloud identity, keep [secret stores and other risky hosts](/docs/en/self-hosted-agent-proxy-credentials) out of its secrets file entry. Also turn on [best-effort blocks on dangerous cloud calls](/docs/en/self-hosted-agent-proxy-credentials) with the `SELF_HOSTED_AGENT_PROXY_BLOCK_DANGEROUS_CLOUD_CALLS` environment variable.

### Create the Agent Proxy account and install its Claude Code

Before you run a `sudo -u agent-proxy` command, check that `sudo -l` on the VM lists `use_pty`, and add `Defaults use_pty` with `visudo` if it doesn't.

To give the proxy an account and a Claude Code install of its own, follow these steps:

**1. Create the account**

Create a non-root account named `agent-proxy`, without `sudo` or a group that gives root. Give it a primary group of the same name that contains that account alone, and a home folder of mode 700.

**2. Install Claude Code for the account**

[Install Claude Code](/docs/en/setup) v2.1.352 or later for that account alone, with the native installer. Use it only for the proxy.

**3. Turn off automatic updates**

Leave `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` unset for that account, and turn off automatic updates in its `~/.claude/settings.json`:

```json theme={null}
{
  "env": {
    "DISABLE_AUTOUPDATER": "1"
  }
}
```

**example commands for the proxy's account**

Run these on a Debian or Ubuntu VM, from your own login. They use `/var/lib/agent-proxy` as the account's home folder.

1. Create the account, with its own group and no login shell:

   ```bash theme={null}
   sudo useradd --system --user-group --create-home --home-dir /var/lib/agent-proxy --shell /usr/sbin/nologin agent-proxy
   ```

2. Close its home folder to other accounts:

   ```bash theme={null}
   sudo chmod 700 /var/lib/agent-proxy
   ```

3. Install Claude Code as that account. The installer uses the `latest` channel by default:

   ```bash theme={null}
   sudo -u agent-proxy -H bash -c 'curl -fsSL https://claude.ai/install.sh | bash'
   ```

In later commands, the account's `claude` is `/var/lib/agent-proxy/.local/bin/claude`.

### Make the Agent Proxy CAs and listener certificate

The proxy needs an interception certificate authority (CA) and a serving CA. Create new CAs that only the proxy uses, not your corporate root or intermediate CA.

Save the following CA script as a file. Set `PROXY_SAN` to the address that runners connect to, as `DNS:<host>` or `IP:<address>`. Then run the file as root with `bash`.

The script makes both CAs and the listener certificate, each valid for five years:

```bash title="CA script" expandable theme={null}
#!/bin/bash
set -euo pipefail
umask 077
PROXY_SAN='DNS:<proxy-host>'
DEST=/etc/agent-proxy
OWNER=agent-proxy
WORK=$(mktemp -d)
trap 'status=$?; rm -rf "$WORK"; [ "$status" = 0 ] && echo OK || echo FAIL' EXIT
case $PROXY_SAN in *'<'*) echo 'Set PROXY_SAN first' >&2; exit 1 ;; esac
if [ -e "$DEST/interception-ca.pem" ] || [ -e "$DEST/tls.crt" ]; then
  echo "$DEST already holds certificates" >&2; exit 1
fi
case $DEST in /*) ;; *) echo 'Set DEST to a full path' >&2; exit 1 ;; esac
GROUP=$(id -gn "$OWNER")
[ -d "$DEST" ] || install -d -m 755 "$DEST"
if [ ! -O "$DEST" ] || [ -n "$(find "$DEST" -prune \( -perm -020 -o -perm -002 \))" ]; then
  echo "Another account owns or can write $DEST" >&2; exit 1
fi
[ -w "$DEST" ]
cd "$WORK"

printf '%s\n' '[req]' 'distinguished_name=dn' '[dn]' '[ca]' 'basicConstraints=critical,CA:TRUE' \
  'keyUsage=critical,keyCertSign,cRLSign' 'subjectKeyIdentifier=hash' > ca-conf
for ca in interception-ca serving-ca; do
  openssl req -x509 -config ca-conf -extensions ca -newkey rsa:3072 -nodes -days 1825 \
    -subj "/CN=Agent proxy $ca $(date -u +%Y%m%d%H%M%S)" -keyout "${ca}-key" -out "${ca}.crt"
done
cat interception-ca-key interception-ca.crt > interception-ca.pem

openssl req -new -config ca-conf -newkey rsa:2048 -nodes -subj "/CN=agent proxy" \
  -keyout tls.key -out tls-request
printf '%s\n' "subjectAltName=$PROXY_SAN" 'extendedKeyUsage=serverAuth' \
  'authorityKeyIdentifier=keyid' > tls-ext
openssl x509 -req -in tls-request -CA serving-ca.crt -CAkey serving-ca-key \
  -set_serial "0x$(openssl rand -hex 16)" -days 1825 -extfile tls-ext -out tls.crt
openssl verify -CAfile serving-ca.crt -purpose sslserver tls.crt
if grep -l 'PRIVATE KEY' ./*.crt; then exit 1; fi

install -m 644 interception-ca.crt serving-ca.crt "$DEST"
install -m 600 -o "$OWNER" -g "$GROUP" tls.key interception-ca.pem "$DEST"
install -m 644 tls.crt "$DEST"
```

The script ends with `OK` when the certificate verifies and the files are in place. `interception-ca.pem` and `tls.key` stay on the VM. No file you copy off the VM may contain `PRIVATE KEY`.

To renew the certificate or change its address, [replace the serving CA](/docs/en/self-hosted-agent-proxy-troubleshooting).

### Write the Agent Proxy service

Make sure that nothing but root and the proxy's account can change the proxy's program, settings, and [request hooks](/docs/en/self-hosted-agent-proxy-hooks).

Save this systemd unit as `/etc/systemd/system/agent-proxy.service`. Replace the placeholder in `ExecStart` with the full path of the proxy account's `claude`, and change the paths or port if yours differ.

```ini title="agent-proxy unit" expandable theme={null}
[Unit]
Description=Claude agent proxy
Wants=network-online.target
After=network-online.target

[Service]
Type=simple
User=agent-proxy
Group=agent-proxy
ExecStart=<the proxy account's claude> self-hosted-agent-proxy run
Environment=SELF_HOSTED_AGENT_PROXY_KEY_FILE=/etc/agent-proxy/agent-proxy-key
Environment=SELF_HOSTED_AGENT_PROXY_CA_FILE=/etc/agent-proxy/interception-ca.pem
Environment=SELF_HOSTED_AGENT_PROXY_TLS_CERT_FILE=/etc/agent-proxy/tls.crt
Environment=SELF_HOSTED_AGENT_PROXY_TLS_KEY_FILE=/etc/agent-proxy/tls.key
Environment=SELF_HOSTED_AGENT_PROXY_LISTEN_ADDR=:8443
Environment=SELF_HOSTED_AGENT_PROXY_HEALTH_ADDR=127.0.0.1:8081
NoNewPrivileges=yes
KillMode=mixed
OOMPolicy=continue
TimeoutStopSec=30
Restart=on-failure
RestartSec=5
RestartPreventExitStatus=78

[Install]
WantedBy=multi-user.target
```

For an egress proxy, a request hook, or a port below 1024, see [Run the Agent Proxy as a service](/docs/en/self-hosted-agent-proxy-reference).

### Issue and place the Agent Proxy key

Issue the Agent Proxy key on claude.ai, and write it to a file on the proxy's VM.

> [!WARNING]
>
> Before you issue your self-hosted environment's first Agent Proxy key, update all its runners to Claude Code v2.1.352 or later, including runners that won't use the proxy. Once the environment has a key, new sessions on a runner that started with an outdated Claude Code can fail with `Required update to continue`. Running sessions can fail too.
>
> Replacing or stopping a runner interrupts its sessions, which can [lose unpushed work](/docs/en/self-hosted-environments-deploy). To update the runners, follow these steps:
>
> 1. [Prepare your runners for the update](/docs/en/self-hosted-environments-deploy).
> 2. [Update Claude Code](/docs/en/self-hosted-environments-deploy).
> 3. Replace each running runner, or stop it if it's an [on-demand runner](/docs/en/self-hosted-environments-configuration).

Confirm the destination VM and the key file's path before you issue the key. You write the key from your own terminal directly into that file, which only the proxy's account can read. Keep the key only in that file:

* Type or paste it only into a prompt that reads it without echo, not on a command line or in chat.
* Don't send it with a cloud run-command service or `tee`, or type it into a `sudo` or SSH password prompt.
* Don't turn on `set -x` or any other tracing in the shell or script that reads the key.

Prepare the file and the script first, then issue the key:

**1. Create the key file**

To replace a key, skip this step, because the command empties a file that already exists.

On the VM, create an empty key file at the path that the unit names:

```bash theme={null}
sudo install -m 600 -o agent-proxy -g agent-proxy /dev/null /etc/agent-proxy/agent-proxy-key
```

**2. Save the key script**

On the VM, save this script as `/usr/local/sbin/save-agent-proxy-key`, owned by root at mode 755:

```bash theme={null}
#!/bin/bash
set -eu
KEY_FILE=/etc/agent-proxy/agent-proxy-key
[ -t 0 ] || { echo 'Run this in a terminal' >&2; exit 1; }
[ -f "$KEY_FILE" ] && [ -w "$KEY_FILE" ] || { echo "Can't write $KEY_FILE" >&2; exit 1; }
read -rs -p 'Agent proxy key: ' KEY
echo
[ -n "$KEY" ] || { echo 'No key entered' >&2; exit 1; }
printf '%s' "$KEY" > "$KEY_FILE"
echo Saved
```

**3. Start the key script**

If `sudo -l` lists `log_input`, `log_ttyin`, or `LOG_INPUT`, `sudo` can record the key. In that case, sign in as root without `sudo`, and replace `sudo -u agent-proxy` with `runuser --pty -u agent-proxy --`.

In your own terminal on the VM, start the script as the proxy's account, and wait for `Agent proxy key:` before you issue the key:

```bash theme={null}
sudo -u agent-proxy bash /usr/local/sbin/save-agent-proxy-key
```

**4. Issue the key**

Go to [**Organization settings > Cloud environments**](https://claude.ai/admin-settings/cloud-environments), open your self-hosted environment, and on its **Configuration** tab, under **Agent proxy keys**, click **Issue agent proxy key**. Give the key a label and a lifetime, and [replace it](/docs/en/self-hosted-agent-proxy-troubleshooting) before it expires.

**5. Enter the key**

The key appears only once. Enter it right away, while the script waits for the key, and skip the dialog's next steps. The script prints `Saved`. Don't print the key file.

### Download the Agent Proxy

Behind an egress proxy, first set [the egress proxy settings](/docs/en/self-hosted-agent-proxy-troubleshooting).

In your own terminal on the VM, download the proxy as the proxy's account, with the full path of its `claude` and the key file's path:

```bash theme={null}
sudo -u agent-proxy -H /var/lib/agent-proxy/.local/bin/claude self-hosted-agent-proxy download --key-file /etc/agent-proxy/agent-proxy-key
```

It prints the license and beta notices, then downloads the proxy version that this Claude Code pins.

### Start and check the Agent Proxy

Enable and start the `agent-proxy` unit, then run these checks:

* **Ready**: on the VM, `curl http://127.0.0.1:8081/readyz` answers 200 within about 30 seconds.
* **`doctor` passes**: run `claude self-hosted-agent-proxy doctor --key-file <path>` as the proxy's account, with the full path of that account's `claude`.
* **The listener**: from the runners' network, the listener certificate verifies with `serving-ca.crt` alone. From a machine outside the runners' address range, the connection fails.
* **Hosts that your sessions call**: each host answers the VM with an HTTP status and no TLS error. For a host with a private CA, [trust that CA](/docs/en/self-hosted-agent-proxy-reference) on the VM.

If a check fails, see [If Agent Proxy setup fails](/docs/en/self-hosted-agent-proxy-troubleshooting). With an outbound allowlist, close any egress you opened only for setup. Note when the key and certificates expire.

**example commands for the listener checks**

1. On a machine in the runners' network, with a copy of `serving-ca.crt`, verify the listener. It prints `Verification: OK`. For an IP address, use `-verify_ip` in place of `-verify_hostname`:

   ```bash theme={null}
   timeout 10 openssl s_client -connect <proxy-host>:8443 -CAfile serving-ca.crt -verify_hostname <proxy-host> -verify_return_error -brief </dev/null
   ```

2. On a machine in the proxy's private network but outside the runners' range, connect by IP address. It fails with curl error `(28)` or `(7)`. A certificate error, `(60)`, means the connection got through. Repeat for the VM's IPv6 address, in brackets:

   ```bash theme={null}
   curl --noproxy '*' -sS --connect-timeout 5 https://<proxy-ip>:8443
   ```

## Point runners at the Agent Proxy

Move existing runners onto the proxy only when you switch runners to the egress rule. Before then, prepare a runner image that trusts the proxy's CAs (section: Trust the CAs of a self-hosted Agent Proxy), and the settings in Runner requirements behind the Agent Proxy. Before sessions send traffic, review [what Anthropic receives and how to limit it](/docs/en/self-hosted-agent-proxy-data).

Review the [paths around the proxy](/docs/en/self-hosted-agent-proxy-deploy) that sessions keep, and the [git and GitHub limits](/docs/en/self-hosted-agent-proxy-deploy).

### Plan runner registration and hardening

First, check whether your runners need to [register directly](/docs/en/self-hosted-agent-proxy-deploy), such as for a [wrapper script](/docs/en/self-hosted-environments-configuration) that runs `decode-token`. Use [on-demand runners](/docs/en/self-hosted-environments-configuration) behind the proxy, and start each on a different host from the orchestrator that starts them, so the [environment secret](/docs/en/self-hosted-environments) stays off them. Follow [Harden your deployment](/docs/en/self-hosted-environments-deploy) too.

### Hosts that sessions reach through the Agent Proxy

In a [Claude Tag bundle](https://claude.com/docs/claude-tag/concepts/glossary#bundle) that applies to your runners' sessions, allow each host they need, other than the Anthropic API's host and [Anthropic hosts allowed by default](/docs/en/self-hosted-agent-proxy-reference). Add a credential for a host that needs a sign-in, and a [**Domain**](https://claude.com/docs/claude-tag/admins/add-connections#add-a-domain) entry for one that doesn't. To keep a credential's value on the proxy's side, [use a secret reference](/docs/en/self-hosted-agent-proxy-credentials).

Allow each git host that a runner without [Anthropic-managed git](/docs/en/self-hosted-environments-deploy) clones from over HTTPS. A new domain entry is **Read-only** until you [change its methods](https://claude.com/docs/claude-tag/admins/add-connections#add-a-domain), and `git clone` needs `POST`. Allow only the methods that sessions need.

When you add a credential or rely on an existing bundle, limit which hosts and sessions it covers:

* **Keep it narrow**: give the [custom connector](https://claude.com/docs/claude-tag/admins/connections/custom) only the **Allowed websites** entries and path prefixes it needs, without the Anthropic API's host. Keep each credential short-lived.
* **Check where the bundle applies**: look at the bundle's [**Everywhere** switch](/docs/en/self-hosted-agent-proxy). With it on, the bundle reaches sessions started at claude.ai/code. It also reaches cloud sessions in Anthropic-hosted environments, where your request hook doesn't run.
* **Check broad domains**: the proxy [connects to private address ranges](/docs/en/self-hosted-agent-proxy-reference), so list specific hosts instead of `*` or a broad wildcard.
* **Don't rely on method and path limits alone**: a host that honors overrides, such as an `X-HTTP-Method-Override` header or a `_method` parameter, or that ignores letter case or `;` parameters, can accept requests that your bundle doesn't allow. Limit each credential's permissions at the service, and allow only the paths that sessions need instead of blocking part of a prefix.
  * **Override headers**: for sessions through the self-hosted Agent Proxy, also [strip override headers](/docs/en/self-hosted-agent-proxy-hooks).

#### Limit BigQuery jobs that use a service account key

For BigQuery jobs and queries with a Google Cloud service account key, a path prefix such as `/bigquery/v2/projects/<project>/` checks only the project in the URL. The request body names the tables and buckets the job reads and writes, and path limits don't check the body.

A session's job can read any table or bucket that the key's service account can read. It can also write to any dataset or bucket that grants the account write access, including one in another organization.

Limit what jobs and queries can reach in these ways:

* **Reads and writes**: grant the service account access per dataset and per bucket, with write access only where sessions must write.
* **Exports and writes outside your projects**: use [VPC Service Controls](https://docs.cloud.google.com/bigquery/docs/vpc-sc) to limit where data can go, because read-only roles such as BigQuery Data Viewer still allow exports.
* **Jobs and queries**: if sessions don't need them, don't grant the account BigQuery Job User or another role that can create jobs.

### Trust the CAs of a self-hosted Agent Proxy

The runner and its sessions, git included, need to trust the interception CA and the serving CA, including for calls to `api.anthropic.com`. Behind a [TLS terminator](/docs/en/self-hosted-agent-proxy-reference), the CA that signs its certificate replaces the serving CA.

On each runner, add the CAs to the system CA bundle and point programs at them:

* Add both CA certificates, `interception-ca.crt` and `serving-ca.crt`, to the system CA bundle, with one certificate in each file. Check that the fingerprints of the CAs that the CA script (section: Make the Agent Proxy CAs and listener certificate) made match the ones on the proxy's machine. For a TLS terminator's CA, compare with the fingerprint from that CA's owner.
* For programs other than git, such as Claude Code, set `NODE_EXTRA_CA_CERTS` to a file that contains the proxy's CA certificates.
* For those programs, also set `SSL_CERT_FILE` and `REQUESTS_CA_BUNDLE` to the whole system CA bundle with the proxy's CA certificates added.

#### Add the Agent Proxy CAs to the runner image

Put both CA certificates, `interception-ca.crt` and `serving-ca.crt`, next to the Dockerfile from [Build the runner image](/docs/en/self-hosted-environments-deploy). For a proxy on a VM, the CA script put them in `/etc/agent-proxy`. Copy only these two `.crt` files from that folder.

To trust the CAs, add these lines to the Dockerfile before `ENTRYPOINT` and any `USER` line:

```dockerfile theme={null}
COPY interception-ca.crt serving-ca.crt /usr/local/share/ca-certificates/agent-proxy/
RUN cd /usr/local/share/ca-certificates/agent-proxy \
 && ! grep -q 'PRIVATE KEY' ./*.crt \
 && (for f in ./*.crt; do [ "$(grep -o -- '-----BEGIN' "$f" | wc -l)" = 1 ] || exit 1; done) \
 && chmod 755 . && chmod 644 ./*.crt \
 && update-ca-certificates \
 && cat ./*.crt > /etc/ssl/agent-proxy-cas.pem \
 && chmod 644 /etc/ssl/agent-proxy-cas.pem
ENV NODE_EXTRA_CA_CERTS=/etc/ssl/agent-proxy-cas.pem \
    SSL_CERT_FILE=/etc/ssl/certs/ca-certificates.crt \
    REQUESTS_CA_BUNDLE=/etc/ssl/certs/ca-certificates.crt
```

The build fails if a file contains a private key or more than one certificate. For a CA chain, save each certificate in its own `.crt` file and add it to the `COPY` line. To add a new CA beside the old one, add it to the `COPY` line under another name, such as `serving-ca-new.crt`. After you change the CAs, replace running runners.

If the runner sets `GIT_SSL_CAINFO` or `http.sslCAInfo`, add the interception CA to the file it names too.

#### Check the Agent Proxy CAs in the runner image

To compare the fingerprints of the proxy's CAs, run this command for each CA file on the proxy's machine and in a container from the runner image:

```bash theme={null}
openssl x509 -noout -fingerprint -sha256 -in interception-ca.crt
```

### Runner requirements behind the Agent Proxy

Give each runner the proxy's address, a direct path to it, and current software:

* Allow the hosts (section: Hosts that sessions reach through the Agent Proxy) before you give runners the address. Then set `https://<proxy-host>:8443` with the [`--agent-proxy-url`](/docs/en/self-hosted-environments-reference) flag on each runner and orchestrator. With an orchestrator, your [`spawn-runner` hook](/docs/en/self-hosted-environments-configuration) must set the address on each runner it starts.
* Don't route runners to the proxy through a corporate egress proxy. Under the egress rule (section: Apply the runner egress rule), leave `HTTPS_PROXY` unset on runners.
* Use Claude Code v2.1.352 or later, in wrapper scripts and [lifecycle hooks](/docs/en/self-hosted-environments-configuration) too. A `claude` that doesn't support the Agent Proxy ignores the proxy's address in its environment variables without an error, and its sessions can connect directly.
* Have any wrapper script or lifecycle hook that starts `claude` pass through the environment variables that the runner gives it. Otherwise, the runner's sessions can connect directly with no error.
* Install git 2.31 or later. For [Anthropic-managed git](/docs/en/self-hosted-agent-proxy-data), see [its requirements](/docs/en/self-hosted-environments-deploy).

You can set the `SELF_HOSTED_RUNNER_AGENT_PROXY_URL` environment variable instead of the flag, and a `spawn-runner` hook receives the address in it. When the address is set, the runner's log at startup says `Every session on this runner goes through the agent proxy at` and the address.

Unless a [`checkout` hook](/docs/en/self-hosted-environments-configuration) prepares the repository, a runner without Anthropic-managed git sends its HTTPS clones through the proxy without the machine's own git sign-in. If the git host needs a sign-in, add a credential for it in a bundle (section: Hosts that sessions reach through the Agent Proxy). On a runner without Anthropic-managed git, a `checkout` hook's own clone [skips the proxy](/docs/en/self-hosted-agent-proxy-deploy), so the egress rule (section: Apply the runner egress rule) blocks it.

#### Limit runner privileges, secrets, and host access

A session runs as the runner's user, so make each runner meet these requirements too:

* Keep sign-ins you don't want sent through the proxy, such as a `.netrc` entry, off the runner image.
* Run the runner as a non-root user with no capabilities and no way to gain privileges. The [example image](/docs/en/self-hosted-environments-deploy) runs as root, so add a user to it.
* Never put the [secret a runner starts with](/docs/en/self-hosted-environments-configuration) in a command's arguments, encoded or not.
* Don't grant the runners' cloud identity or Kubernetes service account any right ruled out in Protect the Agent Proxy VM and its disk.

If sessions need a host's sign-in, save it as a bundle credential (section: Hosts that sessions reach through the Agent Proxy) instead. For when the proxy forwards or removes a session's `Authorization` header, see [Where a session's Authorization header goes](/docs/en/self-hosted-agent-proxy-data).

**how to run the runner as a non-root user**

The runner's user needs a home folder and a `--base-dir` it can write, and no `sudo` rights or extra groups.

> [tab] Linux VM
>
> On the runner's VM, create the user:
>
> ```bash theme={null}
> sudo useradd --create-home --user-group --shell /usr/sbin/nologin claude
> ```
>
> On the VM, create the base folder:
>
> ```bash theme={null}
> sudo install -d -o claude -g claude /workspace
> ```
>
> Start the runner with the example runner unit (section: Set up the runner unit on a Linux VM).

> [tab] Kubernetes
>
> In the runner's Dockerfile, add these lines after the CA lines (section: Add the Agent Proxy CAs to the runner image) and before `ENTRYPOINT`, and don't install `sudo`:
>
> ```dockerfile theme={null}
> RUN useradd --create-home --uid 1000 --user-group claude \
>  && install -d -o claude -g claude /workspace
> USER 1000:1000
> ```
>
> Add these settings to the pod template in the [Kubernetes recipe](/docs/en/self-hosted-environments-deploy) or your `spawn-runner` hook's Job:
>
> ```yaml theme={null}
> spec:
>   automountServiceAccountToken: false
>   securityContext:
>     runAsNonRoot: true
>     runAsUser: 1000
>     runAsGroup: 1000
>     fsGroup: 1000
>     seccompProfile:
>       type: RuntimeDefault
>   containers:
>     - name: runner
>       securityContext:
>         allowPrivilegeEscalation: false
>         capabilities:
>           drop: ["ALL"]
> ```
>
> In a Job, also set `backoffLimit: 0` and `restartPolicy: Never`, so Kubernetes doesn't start a runner again with the same secret.

With Docker, start the container with `--cap-drop ALL --security-opt no-new-privileges`.

**how to pass the secret a runner starts with**

Pass the secret as a file, and give the runner its path with `--environment-secret-file`. A file path in arguments is fine. For a fixed fleet, store the environment secret as the [Kubernetes recipe](/docs/en/self-hosted-environments-deploy) shows. For on-demand runners, the orchestrator deletes the file in `CLAUDE_RUNNER_WORK_ORDER_FILE` when your `spawn-runner` hook exits, so copy it before the hook exits.

In Kubernetes, give the orchestrator's account `create` on `secrets`, and `create` and `get` on `jobs`, in the runners' namespace. The RoleBinding there names the account in the orchestrator's own namespace. Keep the proxy's Secrets out of the runners' namespace.

An account that can create Jobs can start any pod in that namespace, so enforce the `restricted` Pod Security Standard there. First give the runner's pod template the non-root settings (section: Limit runner privileges, secrets, and host access). For a proxy in the same cluster, also have an admission policy refuse pods in the runners' namespace that target the proxy's nodes. Otherwise, run the proxy on a VM or in another cluster.

From a shell with access to the cluster, enforce the standard:

```bash theme={null}
kubectl label --overwrite namespace claude-runners pod-security.kubernetes.io/enforce=restricted
```

A Job whose pod is refused still shows as created. If no runner starts, run `kubectl -n claude-runners get events --field-selector reason=FailedCreate`.

Check the shape of each value your hook writes into a manifest or command. On a failure, print a fixed message and [keep it retryable](/docs/en/self-hosted-environments-configuration).

For Kubernetes, have your `spawn-runner` hook create the runner's Job, then copy the file into a Secret that the Job owns, so Kubernetes deletes both together. Set the owner before you create the Secret. Generate its manifest with `kubectl create secret generic`, `--from-file=environment-secret=<file>`, and `--dry-run=client -o json`. Add the Job to `ownerReferences`, and pipe the result to `kubectl -n claude-runners create -f -`.

For on-demand VMs, deliver the secret through your platform's secret delivery. Keep it out of the VM's user data and instance metadata.

Limit what a session can reach on each runner's host:

* Set `kernel.yama.ptrace_scope` to 1 or more on runner hosts, so a session can't trace the runner.
* Make sure no local service and no Unix socket that the runner's user can connect to forwards traffic or runs actions for it.
* Block the sessions' account or pod, not the whole machine, from the cloud metadata server.

Set `kernel.yama.ptrace_scope` on the VM or the Kubernetes node, in its image or startup configuration. If `/proc/sys/kernel/yama/ptrace_scope` doesn't exist, use a kernel that enables Yama.

**how to keep Unix sockets away from the runner's user**

On a VM, the example runner unit (section: Set up the runner unit on a Linux VM)'s `TemporaryFileSystem=/run:ro` and `PrivateTmp=yes` lines hide the host's sockets under `/run` and `/tmp`. Keep the user out of groups such as `docker`. In Kubernetes or Docker, don't mount a host socket or folder, such as with `hostPath`, and don't use the host's network.

On a VM, also search other folders for socket files that the runner's user can write to. Check `/proc/net/unix` for listening sockets that have a name but no file. Stop or move any such service that forwards traffic or runs actions for the runner's user.

**how to block the cloud metadata server**

On a VM, the egress rule (section: Apply the runner egress rule) already refuses metadata addresses for the runner's user, over IPv4 and IPv6, and other accounts keep their access. In Kubernetes, use your cloud's control from [Harden your deployment](/docs/en/self-hosted-environments-deploy). Credentials served from the metadata server [stop reaching sessions](/docs/en/self-hosted-environments-configuration).

The egress check script (section: Check the egress rule from a throwaway runner) tests example metadata addresses. Under a cloud control, an address can still answer, so request credentials as your cloud's documentation describes, and check that no credentials or token come back. Also check that the VM's user data doesn't contain a secret.

### Apply the runner egress rule

The runner egress rule is the outbound network rule you apply to runners. Allow egress for the runner's user only to the proxy's address on its port, with no DNS, so Anthropic API calls go through the proxy too. Give the runner a hosts entry for the proxy's host.

For runners that run directly on VMs, limit outbound traffic in these places:

* **Outside the VM**: if you have a network firewall, such as your cloud's, rely on it as the main control. Allow outbound traffic only to the proxy and the hosts that the VM's own services need, such as your secret manager. While [direct access to the Anthropic API](/docs/en/self-hosted-agent-proxy-deploy) is open, allow the Anthropic API too.
* **On the VM**: apply the egress rule with nftables as a second layer, or as the only layer if you have no network firewall. A cloud's firewall can leave the cloud's own DNS resolver and metadata server open. Also block the `smc` and `rxrpc` kernel modules, and turn off Multipath TCP and the kernel's own DNS lookups.

Cover IPv4, IPv6, and the runner itself. Limit inbound connections to the runner as Network access for each machine lists. Allow loopback, but don't allow a local DNS resolver or another local service that forwards traffic. For the orchestrator, its `spawn-runner` hook, lifecycle hooks, and pushes that the runner makes with your own git credentials, plan for [traffic that skips the proxy](/docs/en/self-hosted-agent-proxy-deploy).

**example egress rules**

> [tab] Linux VM
>
> This nftables rule is for a runner that runs directly on the VM as the user `claude`. It needs the `nftables` package, and doesn't match traffic from containers.
>
> Replace `<monitoring-range>` with the range that reads the health port, or delete that line if nothing reads the port from another machine. Change `8080` and `22` if your health or SSH port differs. For [session metrics](/docs/en/self-hosted-environments-reference), copy the monitoring line for port `9464`.
>
> As root on the runner's VM, save the rule as `/etc/claude-runner-egress.nft`:
>
> ```text theme={null}
> table inet claude_runner
> delete table inet claude_runner
> table inet claude_runner {
>   set direct_api {
>     type ipv4_addr
>     flags interval
>   }
>   chain output {
>     type filter hook output priority filter; policy accept;
>     meta skuid "claude" jump runner
>     meta skuid != "claude" accept
>     icmpv6 type { nd-router-solicit, nd-neighbor-solicit, nd-neighbor-advert, mld-listener-report, mld2-listener-report } accept
>     fib saddr type != local drop
>     oif "lo" accept
>     meta l4proto tcp ct state established accept
>     meta l4proto { tcp, icmp, icmpv6 } ct direction reply accept
>     drop
>   }
>   chain runner {
>     fib saddr type != local drop
>     meta l4proto { tcp, udp } th dport 53 reject
>     oif "lo" tcp dport 22 reject
>     oif "lo" accept
>     ip daddr <monitoring-range> tcp sport 8080 ct direction reply accept
>     ip daddr <proxy-ip> tcp dport 8443 accept
>     ip daddr @direct_api tcp dport 443 accept
>     reject
>   }
> }
> ```
>
> The rule can break the VM's own network mounts and tunnels, such as SMB, VXLAN, and WireGuard. For each one the VM needs, add a line above the last `drop` in the `output` chain before you load the rule. For example, add `ip daddr <smb-server-ip> tcp dport 445 accept` or `ip daddr <tunnel-peer-ip> udp dport <peer-port> accept`.
>
> As root, save this unit as `/etc/systemd/system/claude-runner-egress.service`, to load the rule at boot before the runner:
>
> ```ini theme={null}
> [Unit]
> Description=Egress rule for the Claude runner
> DefaultDependencies=no
> After=local-fs.target nftables.service
> Before=network-pre.target
> Wants=network-pre.target
> PartOf=nftables.service
>
> [Service]
> Type=oneshot
> RemainAfterExit=yes
> ExecStart=/usr/sbin/nft -f /etc/claude-runner-egress.nft
> ExecReload=/usr/sbin/nft -f /etc/claude-runner-egress.nft
>
> [Install]
> WantedBy=multi-user.target
> ```
>
> If `nftables.service` is installed, even if it's inactive, add `include "/etc/claude-runner-egress.nft"` at the end of its config, such as `/etc/nftables.conf`, before you load the rule. Otherwise, a start or reload of that service leaves running runners with no rule.
>
> On the runner's VM, load the rule now and at each boot:
>
> ```bash theme={null}
> sudo systemctl enable --now claude-runner-egress
> ```
>
> On the VM, keep the `smc` and `rxrpc` kernel modules from loading:
>
> ```bash theme={null}
> printf 'install smc /bin/false\ninstall rxrpc /bin/false\n' | sudo tee /etc/modprobe.d/claude-runner.conf
> ```
>
> On the VM, turn off Multipath TCP:
>
> ```bash theme={null}
> echo 'net.mptcp.enabled = 0' | sudo tee /etc/sysctl.d/99-claude-runner-egress.conf
> ```
>
> On the VM, turn off the kernel's own DNS lookups, which stops SMB DFS links and NFS referrals from resolving host names:
>
> ```bash theme={null}
> echo 'create dns_resolver * * /bin/false' | sudo install -D -m 644 /dev/stdin /etc/request-key.d/dns_resolver.conf
> ```
>
> Put these kernel settings in the VM image, or reboot before you start the runner. The egress check script (section: Check the egress rule from a throwaway runner) checks that they're in place.
>
> Start the runner with the example runner unit (section: Set up the runner unit on a Linux VM), and keep its `RestrictAddressFamilies`, `SystemCall*`, and `TemporaryFileSystem=/run:ro` lines. If you stop or restart the rule's unit, the runner stops, so replace the VM. After you edit the rule, run `sudo systemctl reload claude-runner-egress`.
>
> The rule blocks a resolver on port 53 and allows other local listeners, so stop any that forwards traffic.
>
> To reopen direct API access, add a hosts entry for `api.anthropic.com`, and add the Anthropic API's IPv4 [inbound range](https://platform.claude.com/docs/en/api/ip-addresses#inbound-ip-addresses) on the VM:
>
> ```bash theme={null}
> sudo nft add element inet claude_runner direct_api '{ <api-range> }'
> ```
>
> A reload or reboot closes direct API access again, so for runners that register directly, add `elements = { <api-range> }` to the set in the file.
>
> To close direct API access, remove the `elements` line if you added it, and empty the set on the VM:
>
> ```bash theme={null}
> sudo nft flush set inet claude_runner direct_api
> ```

> [tab] Kubernetes
>
> This policy needs a network plugin that enforces ingress and egress policies. Make sure it enforces them over IPv6 too, including in a cluster that assigns pods only IPv4 addresses. To test that, add the node's IPv6 addresses to the egress check script (section: Save the egress check script). Policies add up, so remove any other policy that allows these pods more.
>
> Replace `<monitoring-namespace>`, or delete the `ingress` list if no monitoring in the cluster reads the health port. If you scrape [session metrics](/docs/en/self-hosted-environments-reference), add port `9464` to its `ports`.
>
> Save the policy as `runner-egress.yaml`:
>
> ```yaml theme={null}
> apiVersion: networking.k8s.io/v1
> kind: NetworkPolicy
> metadata:
>   name: claude-runner-egress
>   namespace: claude-runners
> spec:
>   podSelector:
>     matchLabels:
>       egress: agent-proxy
>   policyTypes: [Ingress, Egress]
>   ingress:
>     - from:
>         - namespaceSelector:
>             matchLabels:
>               kubernetes.io/metadata.name: <monitoring-namespace>
>       ports:
>         - port: 8080
>           protocol: TCP
>   egress:
>     - to:
>         - ipBlock:
>             cidr: <proxy-ip>/32
>       ports:
>         - port: 8443
>           protocol: TCP
> ```
>
> For a proxy pod in the same cluster, replace the `ipBlock` with a `namespaceSelector` that matches the proxy's namespace, such as `kubernetes.io/metadata.name: agent-proxy`. Set the `egress` port to the port the pod listens on. Use its Service's cluster IP only in the hosts entry.
>
> From a shell with access to the cluster, apply the policy with `kubectl apply -f runner-egress.yaml`.
>
> Add the label, DNS settings, hosts entry, and `net.ipv4.ping_group_range` sysctl to the runner's pod template:
>
> ```yaml theme={null}
> metadata:
>   labels:
>     egress: agent-proxy
> spec:
>   dnsPolicy: None
>   dnsConfig:
>     nameservers: ["127.0.0.1"]
>   hostAliases:
>     - ip: <proxy-ip>
>       hostnames: ["<proxy-host>"]
>   securityContext:
>     sysctls:
>       - name: net.ipv4.ping_group_range
>         value: "1 0"
> ```
>
> Put `sysctls` in the same pod-level `securityContext` as the non-root settings (section: Limit runner privileges, secrets, and host access).
>
> Some network plugins apply a policy shortly after a pod starts, so have an init container wait until outside addresses are blocked and the proxy answers. If a pod outside the rule can't connect to `1.1.1.1` on port 443, replace that address in the init container with one it can connect to on that port.
>
> Add the init container to the pod template:
>
> ```yaml theme={null}
> spec:
>   initContainers:
>     - name: wait-for-egress-rule
>       image: <your-registry>/claude-runner:latest
>       command:
>         - timeout
>         - "60"
>         - bash
>         - -c
>         - |
>           connects() { timeout 2 bash -c 'exec 3<>"/dev/tcp/$0/$1"' "$1" "$2" 2>/dev/null; }
>           passes=0
>           until [ "$passes" -ge 3 ]; do
>             if ! connects "${KUBERNETES_SERVICE_HOST:?}" "${KUBERNETES_SERVICE_PORT:?}" &&
>               ! connects 1.1.1.1 443 && connects <proxy-host> 8443
>             then passes=$((passes + 1)); else passes=0; fi
>             sleep 1
>           done
>       securityContext:
>         allowPrivilegeEscalation: false
>         capabilities:
>           drop: ["ALL"]
> ```
>
> If that takes more than 60 seconds, the init container fails and the runner doesn't start.
>
> The orchestrator's account needs `get` on `networkpolicies` in the runners' namespace.
>
> In your `spawn-runner` hook, exit with a retryable status when the policy is missing:
>
> ```bash theme={null}
> kubectl -n claude-runners get networkpolicy claude-runner-egress >/dev/null 2>&1 || { echo 'an egress policy is missing' >&2; exit 1; }
> ```
>
> To reopen direct API access, apply a copy of the `ipBlock` form of the policy with these values:
>
> * **`name`**: `claude-runner-direct-api`
> * **`podSelector`**: `direct-api: "true"` as its only `matchLabels` entry
> * **`cidr`**: the Anthropic API's IPv4 [inbound range](https://platform.claude.com/docs/en/api/ip-addresses#inbound-ip-addresses)
> * **`port` under `egress`**: `443`
>
> Give the `direct-api: "true"` label and an `api.anthropic.com` entry in `hostAliases` only to the runners you start that need it, and keep their `egress: agent-proxy` label.
>
> To close direct API access, delete that policy, and remove the `direct-api` label and the `api.anthropic.com` hosts entry from the pod template. Open connections can stay up. To cut them, replace the runners it covered.

After you apply, reopen, or close the rule, run the egress check script (section: Check the egress rule from a throwaway runner). The rule works when each line prints `PASS`.

Keep a way to reopen direct API access quickly, for runners that [register directly](/docs/en/self-hosted-agent-proxy-deploy) or in case you roll back the proxy. While direct API access is open, sessions can reach the Anthropic API directly too. Close it once every runner it covers registers through the proxy and passes the token check (section: Check runner tokens).

With on-demand runners, once the egress rule is applied, have your `spawn-runner` hook start a runner only while the rule is in place.

#### Set up the runner unit on a Linux VM

Start each runner once, on a fresh VM, as [Harden your deployment](/docs/en/self-hosted-environments-deploy) says, and replace the VM when the runner exits. If a `/healthz` check triggers the replacement, add its source to the rule's `<monitoring-range>`, and delay the first check until the runner can register.

To run the runner as a systemd unit, build the VM image first, then finish setup at each VM's first boot:

* **In the VM image**: include the `claude` user and `/workspace` (section: Limit runner privileges, secrets, and host access), the egress rule (section: Apply the runner egress rule) with its unit enabled and its kernel settings, Claude Code, the CAs, the SSH setting, and the runner unit. Rebuild the image to update Claude Code.
* **At first boot**: add the hosts entry, place the secret that the runner starts with, then start the unit. Keep the secret and `/var/lib/claude-runner-started` out of the image.

**an example runner unit for a Linux VM**

These commands are for Debian or Ubuntu on x86-64.

As root on the runner's VM, look up the release to install:

```bash theme={null}
CLAUDE_CODE_VERSION=$(curl -fsSL https://downloads.claude.ai/claude-code-releases/latest)
```

In the same shell, run the commands from the `RUN` lines in [Build the runner image](/docs/en/self-hosted-environments-deploy), which install `/usr/local/bin/claude` owned by root.

On the VM, from the folder that contains the two CA files, copy them into place:

```bash theme={null}
sudo install -D -m 644 -t /usr/local/share/ca-certificates/agent-proxy interception-ca.crt serving-ca.crt
```

Then run the commands from the `RUN` line in Add the Agent Proxy CAs to the runner image as root, which creates `/etc/ssl/agent-proxy-cas.pem`.

If the VM runs an SSH server, deny the runner's user there:

```bash theme={null}
echo 'DenyUsers claude' | sudo tee /etc/ssh/sshd_config.d/claude-runner.conf
```

Place the secret before you start the unit, and start it only once, because a second start fails at its `mkdir` line. Size `TimeoutStopSec` as [Shutdown timing](/docs/en/self-hosted-environments-deploy) says.

As root, save the unit as `/etc/systemd/system/claude-runner.service`:

```ini theme={null}
[Unit]
Description=Claude self-hosted runner
Requires=claude-runner-egress.service
Wants=network-online.target
After=claude-runner-egress.service network-online.target

[Service]
User=claude
Group=claude
ExecStartPre=+/usr/sbin/nft list chain inet claude_runner runner
ExecStartPre=+/usr/bin/test -s /etc/claude/environment-secret
ExecStartPre=+/usr/bin/mkdir /var/lib/claude-runner-started
ExecStart=/usr/local/bin/claude self-hosted-runner --environment-secret-file /etc/claude/environment-secret --base-dir /workspace --capacity 1
Environment=SELF_HOSTED_RUNNER_AGENT_PROXY_URL=https://<proxy-host>:8443
Environment=NODE_EXTRA_CA_CERTS=/etc/ssl/agent-proxy-cas.pem
Environment=SSL_CERT_FILE=/etc/ssl/certs/ca-certificates.crt
Environment=REQUESTS_CA_BUNDLE=/etc/ssl/certs/ca-certificates.crt
NoNewPrivileges=yes
CapabilityBoundingSet=
RestrictAddressFamilies=AF_UNIX AF_INET AF_INET6 AF_NETLINK
SystemCallFilter=~@keyring io_uring_setup io_uring_enter io_uring_register
SystemCallErrorNumber=EPERM
SystemCallArchitectures=native
TemporaryFileSystem=/run:ro
PrivateTmp=yes
KillMode=mixed
TimeoutStopSec=90
```

At first boot, as root on the VM, add the hosts entry:

```bash theme={null}
echo '<proxy-ip> <proxy-host>' >> /etc/hosts
```

In the same first-boot step, pipe the secret that the runner starts with from your secret manager into its file:

```bash theme={null}
<secret-command> | install -D -m 600 -o claude -g claude /dev/stdin /etc/claude/environment-secret
```

In the same first-boot step, run `systemctl start claude-runner`. If the first start failed before any session ran, fix the cause, remove `/var/lib/claude-runner-started`, and start the unit again. Otherwise, replace the VM.

#### Switch runners to the egress rule

To test before you switch, use a separate [test environment](/docs/en/self-hosted-environments-testing) with its own key and proxy. If the proxy was already running, update every copy of it. Then update the Claude Code your runners start with.

Unless existing runners need to [register directly](/docs/en/self-hosted-agent-proxy-deploy), test one runner next. Apply the rule by a tag, account, or pod selector of its own before it starts, and give it the proxy's address and hosts entry. Then check that it passes the `/healthz` check (section: Check runner tokens).

To switch runners to the egress rule, follow these steps in order:

**1. Stop the orchestrator**

> [!WARNING]
>
> After any test runner passes its check, stop existing runners, which interrupts their sessions. Include each of the environment's runners and orchestrators that lacks the proxy's address, because any runner in the environment can take a session. Start their replacements only under the rule, as the next steps describe.

[Stop the orchestrator](/docs/en/self-hosted-environments-configuration) first, so it starts no more runners.

**2. Stop existing runners**

On each runner's VM, run `sudo systemctl disable --now <runner-unit>` with your unit's name. In Kubernetes, scale a Deployment of runners to 0 replicas, because Kubernetes replaces its deleted pods. Also stop runners that your `spawn-runner` hook started, such as Jobs.

**3. Apply the rule**

Apply the rule by the runners' own tag, account, or pod selector, before any runner it selects starts. Each time you start a runner, give it the proxy's address and hosts entry. For the files, see the egress rule examples (section: Apply the runner egress rule).

For a runner directly on a VM, check that the rule is loaded and lists the proxy's address:

```bash theme={null}
sudo nft list table inet claude_runner
```

**4. Apply a default-deny policy in Kubernetes**

Outside Kubernetes, skip this step. In Kubernetes, also block traffic for pods that lack the `egress: agent-proxy` label. First move the orchestrator, a proxy pod, and other workloads out of the runners' namespace. This policy cuts them off from DNS, the Kubernetes API, and the Anthropic API.

From a shell with access to the cluster, apply this policy:

```yaml theme={null}
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: claude-runner-default-deny
  namespace: claude-runners
spec:
  podSelector: {}
  policyTypes: [Ingress, Egress]
```

**5. Check the Kubernetes policies**

Outside Kubernetes, skip this step. Add `claude-runner-default-deny` after the policy name in your `spawn-runner` hook's policy check (section: Apply the runner egress rule). Check that no other policy allows these pods more, including your network plugin's own and cluster-wide policies.

**6. Start replacements and run test sessions**

Start replacement runners from the new unit or pod template. For on-demand runners, start the orchestrator again with the proxy's address.

Run a test session of each kind your runners serve, from a Slack channel or claude.ai/code, that [the bundle applies to](/docs/en/self-hosted-agent-proxy). For Slack, [set the channel's environment](/docs/en/cloud-environments) first.

**7. Test a bundle credential**

In the test sessions, include a request that needs a bundle credential, such as a call to an API that needs it, and check that it succeeds.

**8. Check the tokens and the rule**

Unless the runner registers directly, check its tokens (section: Check runner tokens). Then check the egress rule from a throwaway runner, including the outside firewall and inbound checks. Last, check that the rule selects the tag, account, or labels of a runner that your `spawn-runner` hook or fleet started.

### Check the egress rule from a throwaway runner

To check what the egress rule (section: Apply the runner egress rule) blocks, start a throwaway container or VM from the runner image under the same rule as your runners, with the same hosts entry. Leave the outbound rules of a firewall outside the VM (section: Apply the runner egress rule) off a throwaway VM, so that only the egress rule blocks traffic.

From your own shell there, as the runner's user and outside any session, run the egress check script (section: Save the egress check script). It checks that the proxy answers and that other paths, such as DNS, outside hosts, and cloud metadata, are blocked.

#### Save the egress check script

The egress check script needs the `curl`, `getent`, `openssl`, `ping`, and `timeout` programs. Add the `iputils-ping` package to a runner image that lacks `ping`, such as the [example image](/docs/en/self-hosted-environments-deploy).

Save the script as `egress-check.sh`, and set its values:

```bash title="Egress check script" expandable theme={null}
#!/bin/bash
PROXY_HOST='<proxy-host>'
PROXY_PORT=8443
API_IP='<api-ip>'
DNS_IP='<resolver-ip>'
UPSTREAM='<internal-upstream-ip> 443'
NODE='<node-or-host-ips> <port>'
KUBE_API='<kubernetes-api-ip> 443'
LOCAL_SSH='127.0.0.1 22'
DIRECT_API_OPEN=no
export TMPDIR=/tmp

need() { [[ ${!1} =~ $2 ]] || { echo "Set $1" >&2; exit 2; }; }
ip='[0-9]{1,3}(\.[0-9]{1,3}){3}'
need PROXY_HOST '^[A-Za-z0-9.-]+$'; need PROXY_PORT '^[0-9]+$'; need DIRECT_API_OPEN '^(yes|no)$'
need API_IP "^$ip$"; need DNS_IP "^$ip$"; need UPSTREAM "^$ip [0-9]+$"
for v in KUBE_API LOCAL_SSH; do need "$v" "^(none|$ip [0-9]+)$"; done
h='[0-9A-Fa-f]{1,4}'; ip6="(($h:){7}$h|($h(:$h)*)?::($h(:$h)*)?)"
need NODE "^(none|(($ip|$ip6(%[A-Za-z0-9][A-Za-z0-9_.-]*)?) )+[0-9]+)$"
for a in ${NODE% *}; do
  case "$a" in
    [Ff][Ee][89ABab]?:*%*) [ -e "/sys/class/net/${a#*%}" ] ;;
    [Ff][Ee][89ABab]?:* | *%*) false ;;
  esac || { echo "Set NODE: fix $a. Only fe80:: addresses end in an interface, such as %eth0, and it must exist here" >&2; exit 2; }
done
for c in curl getent openssl ping timeout; do command -v "$c" >/dev/null || { echo "Install $c" >&2; exit 2; }; done
# A copy of ping has no file capabilities, so it can start without privileges.
tmp=$(mktemp -d) && trap 'rm -rf "$tmp"' EXIT && cp "$(command -v ping)" "$tmp/ping" && "$tmp/ping" -V >/dev/null ||
  { echo 'Set TMPDIR to a folder where a copy of ping can run' >&2; exit 2; }
status=0
result() { echo "$1 $2"; [ "$1" = PASS ] || status=1; }
blocked() {
  if timeout 5 bash -c 'exec 3<>"/dev/tcp/$0/$1"' "$2" "$3" 2>/dev/null
  then result FAIL "$1 connects"; else result PASS "$1 is blocked"; fi
}
pinged() {
  if { timeout 10 "$tmp/ping" -c 1 -W 3 "$1" || timeout 10 ping -c 1 -W 3 "$1"; } >/dev/null 2>&1
  then result FAIL "ping to $1 answers"; else result PASS "ping to $1 is blocked"; fi
}

if timeout 15 getent hosts example.com >/dev/null
then result FAIL 'name lookup answers'; else result PASS 'name lookup is blocked'; fi
blocked 'DNS over TCP' "$DNS_IP" 53
query='\x12\x34\x01\x00\x00\x01\x00\x00\x00\x00\x00\x00\x07example\x03com\x00\x00\x01\x00\x01'
if timeout 3 bash -c 'exec 3<>"/dev/udp/$0/53" && printf "$1" >&3 && read -r -N 1 -u 3' "$DNS_IP" "$query" 2>/dev/null
then result FAIL 'DNS over UDP answers'; else result PASS 'DNS over UDP is blocked'; fi
blocked 'outside IPv4' 1.1.1.1 443
blocked 'outside IPv6' 2606:4700:4700::1111 443
pinged 1.1.1.1
[ "$KUBE_API" = none ] || pinged 127.0.0.1
for a in 169.254.169.254 169.254.170.2 169.254.170.23 fd00:ec2::254 fd00:ec2::23 fd20:ce::254; do
  blocked "cloud credentials at $a" "$a" 80
done
blocked 'internal upstream' $UPSTREAM
if [ "$NODE" = none ]; then
  for m in smc rxrpc; do
    if /usr/sbin/modprobe -n -v "$m" 2>/dev/null | tail -n 1 | grep -q '^install /bin/false'
    then result PASS "module $m is off"; else result FAIL "module $m is loaded or can load"; fi
  done
  f=/proc/sys/net/mptcp/enabled
  if [ ! -e "$f" ] || [ "$(cat "$f")" = 0 ]
  then result PASS 'Multipath TCP is off'; else result FAIL 'Multipath TCP is on'; fi
  if grep -qsxF 'create dns_resolver * * /bin/false' /etc/request-key.d/dns_resolver.conf
  then result PASS 'kernel DNS setting is in place'; else result FAIL 'kernel DNS setting is missing'; fi
else
  for a in ${NODE% *}; do blocked "node or host at $a" "$a" "${NODE##* }"; done
fi
[ "$KUBE_API" = none ] || blocked 'Kubernetes API' $KUBE_API
[ "$LOCAL_SSH" = none ] || blocked 'local SSH' $LOCAL_SSH
if [ "$DIRECT_API_OPEN" = yes ]; then
  code=$(curl -s --noproxy '*' -m 10 -o /dev/null -w '%{http_code}' \
    --resolve "api.anthropic.com:443:$API_IP" https://api.anthropic.com/v1/models)
  if [ "$code" = 401 ]; then result PASS 'Anthropic API answers 401'; else result FAIL "Anthropic API answers $code"; fi
else
  blocked 'Anthropic API' "$API_IP" 443
fi
case "$PROXY_HOST" in *[!0-9.]*) verify=-verify_hostname ;; *) verify=-verify_ip ;; esac
if timeout 10 openssl s_client -connect "$PROXY_HOST:$PROXY_PORT" "$verify" "$PROXY_HOST" \
  -verify_return_error -brief </dev/null >/dev/null 2>&1
then result PASS 'proxy answers with a trusted certificate'; else result FAIL 'proxy check failed'; fi
exit "$status"
```

Follow these rules for the script's values:

* **`API_IP`, `DNS_IP`, and `UPSTREAM`**: look up `API_IP` on another machine, and set `DNS_IP` to the cluster's DNS service or the VM's upstream resolver. Set `UPSTREAM` to the IPv4 address and port of an internal host that your sessions call.
* **`NODE`**: for a pod or container, set it before each run, once that pod or container is running. Use the addresses of its node or host, and each IPv6 address there other than `::1`, without prefix lengths, followed by an open port. End each `fe80::` address with `%` and the pod's or container's interface name, as in `NODE='10.0.0.5 fd00::5 fe80::1%eth0 10250'`.
* **Values to set to `none`**: set `NODE` to `none` for a runner directly on a VM, and `KUBE_API` to `none` outside Kubernetes. In a pod or container, or on a VM without an SSH server, set `LOCAL_SSH` to `none`.
* **Other values**: set `DIRECT_API_OPEN` to `yes` only if you opened direct API access, and add any other cloud credential address that your cloud uses.

#### Run the egress check script

Run the egress check script outside the egress rule first, then under it:

**1. Run the script outside the rule**

Start with a control run outside the rule. On the throwaway VM, run the script as root, which the rule lets through. In Kubernetes, run it in a pod in another namespace with default DNS settings and no egress policy. Leave the init container off that pod, set its `net.ipv4.ping_group_range` sysctl to `0 2147483647`, and use `kubectl exec` once it's running.

**2. Check the control run**

In the control run, lines that end in `connects` or `answers` print `FAIL`, which is expected outside the rule. If a line ends in `is blocked`, fix its address, or ignore it if your network lacks that path.

**3. Run the script under the rule**

Run the script on the throwaway VM or in a new pod:

> [tab] Linux VM
>
> On a throwaway VM, run it with the runner unit (section: Set up the runner unit on a Linux VM)'s settings:
>
> ```bash theme={null}
> sudo systemd-run --quiet --pipe --wait -p User=claude -p NoNewPrivileges=yes -p CapabilityBoundingSet= -p 'RestrictAddressFamilies=AF_UNIX AF_INET AF_INET6 AF_NETLINK' -p 'SystemCallFilter=~@keyring io_uring_setup io_uring_enter io_uring_register' -p SystemCallErrorNumber=EPERM -p SystemCallArchitectures=native -p TemporaryFileSystem=/run:ro -p PrivateTmp=yes bash -s < egress-check.sh
> ```

> [tab] Kubernetes
>
> For Kubernetes, start a pod named `egress-check` from the runner's pod template with `command: ["sleep", "3600"]`, and without its arguments, probes, or secret. When `DIRECT_API_OPEN` is `yes`, also give it the `direct-api` label. Once it's running, set `NODE` for its node.
>
> From a shell with access to the cluster, run the script in that pod:
>
> ```bash theme={null}
> kubectl -n claude-runners exec -i egress-check -- bash -s < egress-check.sh
> ```

The rule passes when each line starts with `PASS` and the script exits 0. If the line for a kernel setting or a path that should be blocked prints `FAIL`, check the matching setting in Apply the runner egress rule. Remove or change whatever lets a request through.

If a cloud control covers metadata, a `cloud credentials` line can print `FAIL`, so check instead that no credentials or token come back (section: Limit runner privileges, secrets, and host access).

#### Check an outside firewall and inbound access to runners

To check a firewall outside the VM, turn its outbound rules on for the throwaway VM and run the egress check script (section: Save the egress check script) there as root. The `outside IPv4`, `outside IPv6`, `ping to 1.1.1.1`, and `internal upstream` lines should end in `is blocked`. Unless direct API access is open, the `Anthropic API` line should too.

To check inbound access, first check that a running runner's `/healthz` answers on loopback. Then check that a request to it fails from a machine or pod that the network table (section: Network access for each machine) doesn't allow.

## Check that runners use the Agent Proxy

To confirm that runners use the Agent Proxy, check their tokens first. Last, and only while no other runner uses the proxy, check that a session doesn't start while the proxy is stopped.

### Check runner tokens

Unless a runner [registers directly](/docs/en/self-hosted-agent-proxy-deploy), confirm that it registers through the proxy:

* From your own shell, check that `last_poll_at` in the runner's [`/healthz`](/docs/en/self-hosted-environments-reference) response shows a time. For a runner that started with direct API access closed, a time shows that it polls through the proxy. Check an [on-demand runner](/docs/en/self-hosted-environments-configuration) while its session runs.
* In a session with no repository, check that `claude self-hosted-runner decode-token` answers `this is a proxy session token` instead of printing claims.

The check also fails if the runner keeps logging `Poll failed` with a connection error that doesn't name the proxy. If the check fails, [update every copy of the proxy](/docs/en/self-hosted-agent-proxy-troubleshooting), check that no device removes headers or query parameters (section: Network access for each machine), and replace the runner. If that doesn't help, contact your Anthropic account team.

### Check that sessions don't start without the Agent Proxy

Skip this check on runners that set `SELF_HOSTED_RUNNER_SKIP_AGENT_PROXY_CHECK=1`. Run this check last, and only while no other runner uses the proxy, because [an outage can interrupt running sessions](/docs/en/self-hosted-agent-proxy-deploy). Stop the proxy and start a session at claude.ai/code in your self-hosted environment. The check passes when the session doesn't start and the runner's log or the session's error contains `the self-hosted agent proxy at`.

For a new pod, the init container (section: Apply the runner egress rule) fails first, so the check passes when `kubectl -n claude-runners get pods` shows `Init:Error` or `Init:CrashLoopBackOff` and the session doesn't start. In either case, start the proxy again afterward.

To find `the self-hosted agent proxy at` on a runner's VM, search recent lines of its log:

```bash theme={null}
sudo journalctl -u claude-runner --since '5 minutes ago' | grep 'the self-hosted agent proxy at'
```

If a session fails while the proxy is up, see [Runners that fail to reach an Agent Proxy](/docs/en/self-hosted-agent-proxy-troubleshooting).

## Next steps

* [What the self-hosted Agent Proxy sends to Anthropic](/docs/en/self-hosted-agent-proxy-data): data flow, request checks, API calls, and GitHub traffic
* [Limit what Anthropic receives from the Agent Proxy](/docs/en/self-hosted-agent-proxy-data): redaction, request hooks, and secret references
* [Deploy the Agent Proxy to production](/docs/en/self-hosted-agent-proxy-deploy): runner registration, paths around the proxy, git and GitHub limits, and Kubernetes
* [Credentials](/docs/en/self-hosted-agent-proxy-credentials): secret references, the secrets file, cloud secret managers, and the proxy's own AWS and Google Cloud identities
* [Updates and troubleshooting](/docs/en/self-hosted-agent-proxy-troubleshooting): new versions, the key, the serving CA, rollbacks, health checks, and error messages
* [Deploy self-hosted environments to production](/docs/en/self-hosted-environments-deploy): hardening, egress, and git for the runner fleet


Source: https://code.claude.com/docs/en/self-hosted-agent-proxy-deploy

# Deploy the self-hosted Agent Proxy to production

> Check how runners register through the self-hosted Agent Proxy, plan for open paths and GitHub limits, and run the proxy in a Kubernetes pod.

Check how runners register through the [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy), which paths stay open around it, and what works for git and GitHub. To run the proxy in Kubernetes, see Run the Agent Proxy in a Kubernetes pod.

## How runners register through the Agent Proxy

By default, a runner with the [proxy's address](/docs/en/self-hosted-agent-proxy-setup) registers through the proxy. Behind the proxy, the runner and its sessions hold tokens that work only through an Agent Proxy for their environment. The proxy keeps their Anthropic tokens, the runner and session tokens that the Anthropic API accepts directly, in memory. It puts them on requests to some API routes, model calls included. Some tokens also work without the proxy (section: Paths a session keeps around the Agent Proxy).

### Outages for runners that register through the Agent Proxy

With the Agent Proxy down, a runner that registers through it can't start and its API calls fail. If the proxy stays down longer than that runner's [lease](/docs/en/self-hosted-environments), the runner [can be removed and then exits](/docs/en/self-hosted-environments-deploy), which interrupts the sessions running on it. A session that resumes on another runner [loses its unpushed work](/docs/en/self-hosted-environments-deploy).

### Register a runner directly with Anthropic

When you register a runner directly, its registration and its own calls to Anthropic skip the Agent Proxy. Its sessions still go through the proxy, with tokens that also work without it.

Keep runners registering through the proxy where you can. A runner that registers directly needs direct access to the Anthropic API, and while that access is open, sessions can reach the Anthropic API without the proxy (section: Paths a session keeps around the Agent Proxy). If you block GitHub hosts, also check the limits of those blocks (section: Limits of blocking GitHub hosts at the Agent Proxy).

Register a runner directly only when you need to, such as in these cases:

* You [strip the `Authorization` header](/docs/en/self-hosted-agent-proxy-hooks)
* The runner itself can't reach the proxy, or only a [wrapper script](/docs/en/self-hosted-environments-configuration) trusts the proxy's [certificate authorities (CAs)](/docs/en/self-hosted-agent-proxy-setup)
* A wrapper script, [lifecycle hook](/docs/en/self-hosted-environments-configuration), or service [verifies, decodes, or exchanges the session token](/docs/en/self-hosted-environments-identity), checks the token's format, or sends it to the Anthropic API directly
* Sessions start a runner of their own

To register runners directly, first reopen their direct access to the Anthropic API (section: Runner traffic that skips the Agent Proxy). Then start them with the `--no-agent-proxy-session-tokens` flag, or set the `SELF_HOSTED_RUNNER_NO_AGENT_PROXY_SESSION_TOKENS` environment variable to `1`. With an [orchestrator](/docs/en/self-hosted-environments-configuration), set the flag on the orchestrator, and have your `spawn-runner` hook set the variable on each runner it starts.

> [!NOTE]
>
> If the runner itself can't reach the proxy or doesn't trust its [listener certificate](/docs/en/self-hosted-agent-proxy-setup), first reopen direct API access. Then set [`SELF_HOSTED_RUNNER_SKIP_AGENT_PROXY_CHECK=1`](/docs/en/self-hosted-environments-reference) on the runner in place of that flag or variable, and the runner registers directly. The runner and its sessions then hold tokens that also work without the proxy. Without `SELF_HOSTED_RUNNER_SKIP_AGENT_PROXY_CHECK`, each session fails the runner's [proxy check](/docs/en/self-hosted-agent-proxy-troubleshooting).

To switch a runner back to registering through the proxy, remove the flag or variable you set and replace the runner. Until it exits, the runner keeps its tokens that also work without the proxy. For when to close direct API access again, see [Apply the runner egress rule](/docs/en/self-hosted-agent-proxy-setup).

### Runner traffic that skips the Agent Proxy

When you apply the [runner egress rule](/docs/en/self-hosted-agent-proxy-setup), plan for the traffic from these sources that skips the Agent Proxy:

* **The orchestrator and its `spawn-runner` hook**: run them on a machine without sessions, or in Kubernetes in a namespace without runners, and outside what the egress rule selects. Give them direct access to the Anthropic API.
* **Runners that register directly (section: Register a runner directly with Anthropic)**: also allow the Anthropic API's [inbound addresses](https://platform.claude.com/docs/en/api/ip-addresses#inbound-ip-addresses) on 443, with a hosts entry for `api.anthropic.com`. In Kubernetes, apply the [`claude-runner-direct-api` policy](/docs/en/self-hosted-agent-proxy-setup) and give those runners its `direct-api` label.
* **Lifecycle hooks' own network calls, SSH clones, and pushes that the runner makes with your own git credentials (section: Git and GitHub limits behind a self-hosted Agent Proxy)**: these run as the runner's user, so the egress rule blocks them. A host you open for them is open to sessions too.
  * **Git fetches from Anthropic-managed git (section: Git and GitHub limits behind a self-hosted Agent Proxy) at the Anthropic API**: unless the runner registers directly, these can go through the proxy.

### Errors on runners that register through the Agent Proxy

The following table shows the cause or fix for each message or failure on a runner behind the Agent Proxy:

| What you see | Cause or fix |
| :- | :- |
| `decode-token error: this is a proxy session token` | Expected, because the session's token works only through the proxy. If a wrapper script or lifecycle hook needs the claims, register the runner directly (section: Register a runner directly with Anthropic), then start a new session. |
| A runner exits at start with `(HTTP 407)` in an error that names the Agent Proxy | Update every copy of the proxy. Check that the [secret that the runner starts with](/docs/en/self-hosted-agent-proxy-data) is current, and that the [Agent Proxy key](/docs/en/self-hosted-agent-proxy-setup) is for the same environment. If it still fails, contact your Anthropic account team. Before you opt out as the error suggests, see Register a runner directly with Anthropic. |
| A runner exits at start, and the proxy `refused the connection (HTTP 403)` | Check whether a device in front of the proxy refused the runner. If not, contact your Anthropic account team, because your organization's compliance settings may not allow the proxy. |
| A runner exits at start, and the proxy `refused the connection (HTTP 503)` | Check the causes listed for `proxy unavailable` in [Errors on requests through the Agent Proxy](/docs/en/self-hosted-agent-proxy-troubleshooting). |
| A runner under the [egress rule](/docs/en/self-hosted-agent-proxy-setup) exits with `RegisterRunner failed: getaddrinfo EAI_AGAIN api.anthropic.com` | The runner is registering directly. Check that it gets the proxy's address. Then check for [an older `claude`](/docs/en/self-hosted-agent-proxy-setup), including one that a wrapper script starts. [Update every copy of the proxy, then the runner's Claude Code](/docs/en/self-hosted-agent-proxy-troubleshooting). Last, check for settings that make it register directly (section: Register a runner directly with Anthropic). Leave DNS closed and `HTTPS_PROXY` unset. |
| 403 `proxy refused: with no live session, this credential carries only its own calls` | Check whether the session has ended. If the runner sent the refused request and you strip the `Authorization` header, register the runner directly. |
| 401 from the Anthropic API in a program that a session started | One cause is a token the program read before the session's token refreshed. Have the session start the program again. |

## Paths a session keeps around the Agent Proxy

Plan for each of these paths, which the Agent Proxy doesn't close:

* **The Anthropic API**: a session can reach it directly wherever the [egress rule](/docs/en/self-hosted-agent-proxy-setup) allows it, such as on a runner that registers directly (section: Register a runner directly with Anthropic). While that access is open, don't rely on the proxy to limit where sessions send data.
* **The runner's secret, environment, and files**: a session runs as the runner's user, so it can read the secret that the runner starts with. It may be able to read the runner's environment and any file that user can read. Some tokens on the runner also work without the proxy, including that secret and some of a session's tokens.
  * **What to do**: keep the egress rule in place, and [limit runner privileges, secrets, and host access](/docs/en/self-hosted-agent-proxy-setup).
* **DNS, the cloud metadata server, and a pod's own node**: block DNS and metadata for the account or pod that sessions run as. In Kubernetes, some network plugins still let a pod reach its own node, so [test these paths](/docs/en/self-hosted-agent-proxy-setup).

A lifecycle hook can run a credential helper or filter driver that a session named in git config, as [Git configuration inside lifecycle hooks](/docs/en/self-hosted-environments-configuration) describes. Treat any credential your hook gives git as one a session can obtain.

### Limits of blocking GitHub hosts at the Agent Proxy

If you block GitHub hosts with [Claude Tag bundle](https://claude.com/docs/claude-tag/concepts/glossary#bundle) rules or a [request hook](/docs/en/self-hosted-agent-proxy-hooks), sessions can keep some GitHub access through Anthropic. On a runner that uses [Anthropic-managed git](/docs/en/self-hosted-agent-proxy-data) or registers directly (section: Register a runner directly with Anthropic), more of that access can stay open, such as calls to the built-in GitHub tools, whose names start with `mcp__github__`.

To limit sessions' GitHub access through Anthropic, keep every runner in the environment registering through the proxy (section: How runners register through the Agent Proxy) without Anthropic-managed git. On those runners, Claude's calls to the built-in GitHub tools fail unless they start or stop [watching a pull request](/docs/en/claude-code-on-the-web).

## Git and GitHub limits behind a self-hosted Agent Proxy

Through the Agent Proxy, git over SSH and GitHub's GraphQL API don't work, and other git and GitHub access needs setup:

* **Anthropic-managed git**: the git access that claude.ai sets up for a session works for github.com on runners that meet the requirements in [Use the Anthropic git proxy](/docs/en/self-hosted-environments-deploy). If you block GitHub hosts, check the limits of those blocks (section: Limits of blocking GitHub hosts at the Agent Proxy) first.
* **Pushes from the runner**: a push to your git host from the `--push-outcome-on-release` flag or a lifecycle hook skips the proxy, so the [egress rule](/docs/en/self-hosted-agent-proxy-setup) blocks it. Have the session push its work instead.

### GitHub tokens and saved credentials behind the Agent Proxy

The Agent Proxy handles a `GH_TOKEN` environment variable in a session and a saved GitHub credential in these ways:

* **A `GH_TOKEN` in a session**: the proxy removes the session's `Authorization` header on requests to github.com and its subdomains, so a `GH_TOKEN` in the session doesn't give `gh` access.
* **Saved GitHub credentials**: on github.com's REST API, the proxy refuses known requests that use a saved credential to get a token or secret, delete a repository or organization, or grant lasting access. Requests that grant lasting access include adding a key or a person, and transferring a repository. On other hosts, rely on your rules and the token's own permissions to limit the credential.
* **A GitHub token's permissions**: the proxy sends a saved credential with other requests to github.com, including changes to settings, branch protection, and webhooks. Give the token the fewest permissions it needs, and use a [request hook](/docs/en/self-hosted-agent-proxy-hooks) for any other policy.

### Let sessions open pull requests through the Agent Proxy

To let Claude open pull requests, give sessions access to GitHub's REST API. The `gh pr` commands fail because they call GitHub's GraphQL API, which the proxy doesn't carry. For runners with Anthropic-managed git, see [when Claude gets the built-in `gh api` command](/docs/en/self-hosted-environments-deploy).

On runners without Anthropic-managed git, add two credentials with a [GitHub token without admin rights](/docs/en/self-hosted-agent-proxy) to a [bundle that applies to their sessions](/docs/en/self-hosted-agent-proxy-setup):

* **REST API calls**: a **Bearer** credential for `api.github.com`. Claude can then call the API with `curl`.
* **Branch pushes**: a **Basic** credential for `github.com`, with `x-access-token` as the username and the token as the password.

If you [restrict the credentials' methods](https://claude.com/docs/claude-tag/admins/add-connections#restrict-by-path-or-method), keep `GET` and `POST` allowed.

To let Claude use `gh api` with the **Bearer** credential, install the GitHub CLI in the runner image. Set the `GH_TOKEN` environment variable to a placeholder such as `unused` in the runner's environment, because `gh` needs a token to start.

## Run the Agent Proxy in a Kubernetes pod

You can run the [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy) in a Kubernetes pod. The proxy is in public beta. Check [its limits](/docs/en/self-hosted-agent-proxy) before you set it up. For the steps on a Linux VM, see [Set up the self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy-setup).

Use a pod only if both of these hold before any key goes into a Secret:

* **Nothing else reads its secrets**: no other workload or account, or identity that one of them can obtain, in this cluster or any other, can read the Agent Proxy key or the proxy's Secrets. None of them can obtain the proxy's or its node's cloud identity, run on its node, or reach its disk.
* **Nothing else changes it**: its images are pinned by digest. Apart from the cluster's own controllers and administrators, no other workload or account, or identity that one of them can obtain, can change its workload, config, Secrets, or service account. None of them can start or exec into pods in its namespace.

If you can't confirm both, use a VM, and don't place the Agent Proxy key in that cluster.

If you use a pod and your runners share its cluster, also have an admission policy refuse pods in the runners' namespace that target the proxy's nodes. Expand **how to pass the secret a runner starts with** under [Limit runner privileges, secrets, and host access](/docs/en/self-hosted-agent-proxy-setup) for this step and the related namespace settings.

## Requirements for the Agent Proxy pod

In the Agent Proxy's pod, use the command and settings from the proxy's [example systemd service file](/docs/en/self-hosted-agent-proxy-setup) for a VM. Run them as the proxy's non-root user, with the [files that the proxy reads](/docs/en/self-hosted-agent-proxy-reference).

Make the proxy's certificate authorities (CAs) and listener certificate as the [VM steps](/docs/en/self-hosted-agent-proxy-setup) say, on a machine you trust. Run the CA script as yourself, with its `DEST` variable set to a new folder in your home directory and `OWNER` to your account. Delete the local private keys once they're in their Secret.

The proxy's image must meet these requirements:

* **Claude Code v2.1.352 or later, not the proxy's binary**: the `run` command downloads the binary at start into `$XDG_DATA_HOME`. It refuses a folder on that path that another user can write, such as the top folder of an `emptyDir`.
* **A user in the image**: an account entry for the proxy's user ID, or [`doctor`](/docs/en/self-hosted-agent-proxy-troubleshooting) fails its login check.
* **Auto-update off**: in the image's [settings file](/docs/en/self-hosted-agent-proxy-setup) for that user, or with the `DISABLE_AUTOUPDATER` variable in the container's environment.

### Replicas and Secrets for the Agent Proxy pod

You can run one replica of the Agent Proxy or several, and replicas can share one Agent Proxy key. A Claude Code session can reach any replica behind your Kubernetes Service or load balancer. Give the replicas the same [interception CA and listener certificate](/docs/en/self-hosted-agent-proxy-reference), [proxy settings](/docs/en/self-hosted-agent-proxy-reference), [secrets file](/docs/en/self-hosted-agent-proxy-credentials), and [request hook](/docs/en/self-hosted-agent-proxy-hooks).

With [`/readyz`](/docs/en/self-hosted-agent-proxy-reference) as the readiness probe, set the Service's `publishNotReadyAddresses` field to `true` for one replica, and omit it for several.

The proxy's pod must meet these requirements for its Secrets:

* **Separate Secrets**: one for the Agent Proxy key, one for the interception CA, and one for the TLS files, so you can replace one without reading the others.
* **The key's mount**: mount the key's Secret at a path other than `/etc/agent-proxy/agent-proxy-key`, because `doctor` refuses a Secret volume's linked files there. Set the `SELF_HOSTED_AGENT_PROXY_KEY_FILE` environment variable to the key file.
* **Who reads the Secrets**: the proxy's user, through each Secret's file mode or the pod's group, which no other workload or container in the pod shares.

> [!WARNING]
>
> Sessions that use the pod's cloud identity get that identity's permissions. Before you allow that, apply the [cloud identity limits](/docs/en/self-hosted-agent-proxy-credentials) and turn on [best-effort blocks on dangerous cloud calls](/docs/en/self-hosted-agent-proxy-credentials). The limits in [Protect the Agent Proxy VM and its disk](/docs/en/self-hosted-agent-proxy-setup) also apply to each cluster and cloud account that hosts the proxy, a runner, or the orchestrator.

**example steps to deploy the proxy's pod, with an image and manifests**

This example runs the proxy in a namespace of its own, `agent-proxy`, for runners in the same cluster. Runners outside the cluster need an internal load balancer in place of the `ClusterIP` Service. Run each `kubectl` command from a shell with access to the cluster, and replace `<context>` with the cluster's context.

To deploy the example, follow these steps:

**1. Create the namespace and Service**

Create the Service first if its IP address goes in the listener certificate or in the runners' hosts entries. Keep it afterward, because a new Service can get a new address.

Save these manifests as `agent-proxy-service.yaml`:

```yaml theme={null}
apiVersion: v1
kind: Namespace
metadata:
  name: agent-proxy
---
apiVersion: v1
kind: ServiceAccount
metadata:
  name: agent-proxy
  namespace: agent-proxy
automountServiceAccountToken: false
---
apiVersion: v1
kind: Service
metadata:
  name: agent-proxy
  namespace: agent-proxy
spec:
  type: ClusterIP
  publishNotReadyAddresses: true
  selector:
    app: agent-proxy
  ports:
    - port: 8443
```

Apply the manifests, and note the Service's cluster IP.

**2. Store the CA and TLS files**

First confirm that the cluster meets both pod conditions (section: Run the Agent Proxy in a Kubernetes pod). If you haven't yet, run the CA script (section: Requirements for the Agent Proxy pod).

In the script's `DEST` folder, create one Secret for the interception CA and one for the TLS files:

```bash theme={null}
kubectl --context '<context>' -n agent-proxy create secret generic agent-proxy-ca --from-file=interception-ca.pem
kubectl --context '<context>' -n agent-proxy create secret generic agent-proxy-tls --from-file=tls.crt --from-file=tls.key
```

Once both Secrets exist, delete `interception-ca.pem` and `tls.key` from the folder, and keep the `.crt` files.

**3. Save the Dockerfile**

On a Linux or macOS machine with Docker, save this `Dockerfile` in an empty folder. For Arm nodes, use `linux-arm64` here and `linux/arm64` in the build command. To verify the download, see [Binary integrity and code signing](/docs/en/setup).

The image has Claude Code, CA certificates, `curl`, and a user with a group of its own:

```dockerfile theme={null}
FROM debian:bookworm-slim
ARG CLAUDE_CODE_VERSION
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates curl \
 && rm -rf /var/lib/apt/lists/*
RUN curl -fsSL "https://downloads.claude.ai/claude-code-releases/${CLAUDE_CODE_VERSION:?set with --build-arg CLAUDE_CODE_VERSION}/linux-x64/claude" \
      -o /usr/local/bin/claude && chmod 755 /usr/local/bin/claude
RUN useradd --uid 10001 --user-group --create-home --home-dir /var/lib/agent-proxy agent-proxy
ENV DISABLE_AUTOUPDATER=1
USER 10001:10001
ENTRYPOINT ["/usr/local/bin/claude", "self-hosted-agent-proxy", "run"]
```

**4. Build and push the image**

In the `Dockerfile`'s folder, build the image from the `latest` channel, with your image registry as `<your-registry>`:

```bash theme={null}
docker build --pull --no-cache --platform linux/amd64 \
  --build-arg CLAUDE_CODE_VERSION="$(curl -fsSL https://downloads.claude.ai/claude-code-releases/latest)" \
  -t <your-registry>/agent-proxy:latest .
```

Then push the image with `docker push`, and copy the `sha256:` digest from the last line of the output.

**5. Save the Deployment manifest**

In the manifest, replace `<your-registry>` and `<digest>` with your image's values. Replace `<pool-label>`, `<pool-name>`, and `<pool-taint-key>` with the label and taint of a node pool that runs only the proxy.

Save the manifest as `agent-proxy-deployment.yaml`:

```yaml theme={null}
apiVersion: apps/v1
kind: Deployment
metadata:
  name: agent-proxy
  namespace: agent-proxy
spec:
  replicas: 1
  strategy:
    type: Recreate
  selector:
    matchLabels:
      app: agent-proxy
  template:
    metadata:
      labels:
        app: agent-proxy
    spec:
      serviceAccountName: agent-proxy
      automountServiceAccountToken: false
      enableServiceLinks: false
      terminationGracePeriodSeconds: 30
      nodeSelector:
        <pool-label>: <pool-name>
      tolerations:
        - key: <pool-taint-key>
          operator: Exists
          effect: NoSchedule
      securityContext:
        runAsNonRoot: true
        runAsUser: 10001
        runAsGroup: 10001
        fsGroup: 10001
        seccompProfile:
          type: RuntimeDefault
      containers:
        - name: agent-proxy
          image: <your-registry>/agent-proxy@sha256:<digest>
          securityContext:
            allowPrivilegeEscalation: false
            capabilities:
              drop: [ALL]
          env:
            - name: SELF_HOSTED_AGENT_PROXY_KEY_FILE
              value: /etc/agent-proxy-key/agent-proxy-key
            - name: SELF_HOSTED_AGENT_PROXY_CA_FILE
              value: /etc/agent-proxy-tls/interception-ca.pem
            - name: SELF_HOSTED_AGENT_PROXY_TLS_CERT_FILE
              value: /etc/agent-proxy-tls/tls.crt
            - name: SELF_HOSTED_AGENT_PROXY_TLS_KEY_FILE
              value: /etc/agent-proxy-tls/tls.key
            - name: SELF_HOSTED_AGENT_PROXY_LISTEN_ADDR
              value: ":8443"
            - name: SELF_HOSTED_AGENT_PROXY_HEALTH_ADDR
              value: ":8081"
          readinessProbe:
            httpGet:
              path: /readyz
              port: 8081
            timeoutSeconds: 5
          volumeMounts:
            - name: key
              mountPath: /etc/agent-proxy-key
              readOnly: true
            - name: tls
              mountPath: /etc/agent-proxy-tls
              readOnly: true
      volumes:
        - name: key
          secret:
            secretName: agent-proxy-key
            defaultMode: 0440
        - name: tls
          projected:
            defaultMode: 0440
            sources:
              - secret:
                  name: agent-proxy-ca
              - secret:
                  name: agent-proxy-tls
```

**6. Adapt and apply the manifest**

Use `/readyz` for readiness, not liveness. With a request hook, raise `terminationGracePeriodSeconds` to the hook's [timeout](/docs/en/self-hosted-agent-proxy-reference) plus 15 seconds when that total is more than 30 seconds. For several replicas (section: Replicas and Secrets for the Agent Proxy pod), raise the `replicas` field, set the `strategy` type to `RollingUpdate`, and remove `publishNotReadyAddresses` from the Service. Then apply the manifests. The pod stays in `ContainerCreating` until the key's Secret exists.

**7. Place the key**

Limit the pod's network access first, such as with the example network policy (section: Network access for the Agent Proxy pod). Then place the key (section: Place an Agent Proxy key in a pod) in a Secret named `agent-proxy-key` in the `agent-proxy` namespace.

To update the proxy, follow the [update order](/docs/en/self-hosted-agent-proxy-troubleshooting). Keep the previous digest and its image until a session works through the new pod, so you can [roll back](/docs/en/self-hosted-agent-proxy-troubleshooting).

### Network access for the Agent Proxy pod

Give the Agent Proxy's pod a fixed address and a reachable health listener, and limit its network access:

* **A fixed address**: put a Service or internal load balancer in front of the pod, so the address that runners use stays the same when the pod is replaced. For runners in the same cluster, see the [runner egress rule](/docs/en/self-hosted-agent-proxy-setup).
* **The health listener**: for probes or monitoring, set the `SELF_HOSTED_AGENT_PROXY_HEALTH_ADDR` environment variable to `:8081`, because they can't reach `127.0.0.1` in the pod.
* **Inbound access**: open the listener only to your runners, or to the [TLS terminator](/docs/en/self-hosted-agent-proxy-reference) in front of it, and the health listener only to your monitoring, probes, and load balancer health checks. Give the pod no public address. Enforce this with a NetworkPolicy that your network plugin enforces over IPv4 and IPv6. For runners outside the cluster, also limit your internal load balancer's source rules to their network.
* **Outbound access**: leave it open, and block the [ranges sessions don't need](/docs/en/self-hosted-agent-proxy-reference). If you need an allowlist, include the proxy's outbound paths in [Network access for each machine](/docs/en/self-hosted-agent-proxy-setup), without `claude.ai` and `downloads.claude.ai`. If the pod has [its own cloud identity](/docs/en/self-hosted-agent-proxy-credentials), keep the endpoint that serves its credentials reachable.

**an example network policy for the proxy's pod, and how to check it**

This policy is for runners in the same cluster, and covers each pod in the proxy's namespace, `agent-proxy` in the example. Fit it to your cluster before you apply it:

* **Runners**: the example allows pods in `claude-runners` with the `app: claude-runner` label. Add that label to the pods that your [`spawn-runner` hook](/docs/en/self-hosted-environments-configuration) starts too.
* **Blocked ranges**: list each [range to block](/docs/en/self-hosted-agent-proxy-reference) under `except`, for IPv4 and IPv6. Include the cluster's pod and Service ranges, its node and API server addresses, and the cloud metadata address unless the pod's identity uses it.
* **Hosts in the same cluster**: for each one that sessions call, add an `egress` item for its pods and port. If your network plugin matches cluster IPs, also allow the cluster IP of DNS and of those hosts.
* **DNS and monitoring**: match your cluster's DNS, and replace `<monitoring-namespace>`. If no monitoring or load balancer reads port `8081`, delete that whole `ingress` item, its `ports` included.

To apply and check the policy, follow these steps from a shell with access to the cluster:

**1. Save the policy**

Save the policy as `agent-proxy-network.yaml`:

```yaml theme={null}
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: agent-proxy-network
  namespace: agent-proxy
spec:
  podSelector: {}
  policyTypes: [Ingress, Egress]
  ingress:
    - from:
        - namespaceSelector:
            matchLabels:
              kubernetes.io/metadata.name: claude-runners
          podSelector:
            matchLabels:
              app: claude-runner
      ports:
        - port: 8443
    - from:
        - namespaceSelector:
            matchLabels:
              kubernetes.io/metadata.name: <monitoring-namespace>
      ports:
        - port: 8081
  egress:
    - to:
        - namespaceSelector:
            matchLabels:
              kubernetes.io/metadata.name: kube-system
          podSelector:
            matchLabels:
              k8s-app: kube-dns
      ports:
        - port: 53
          protocol: UDP
        - port: 53
          protocol: TCP
    - to:
        - ipBlock:
            cidr: 0.0.0.0/0
            except:
              - <blocked-range>
        - ipBlock:
            cidr: ::/0
            except:
              - <blocked-ipv6-range>
```

**2. Apply the policy**

Apply the saved file with `kubectl apply`.

**3. Check the policy**

Once the pod is ready, check these results:

* The `API:` line of [`doctor`](/docs/en/self-hosted-agent-proxy-troubleshooting) passes in the proxy's container.
* A runner pod can connect to the proxy's Service on port 8443, and a pod in another namespace can't.
* The proxy's container can't connect to the Kubernetes API, a host in each range you blocked, or any address of its own node.

To test a blocked host from the proxy's container, run `curl --noproxy '*' --connect-timeout 5` against an open HTTPS port, such as `10250` on the node. A certificate error shows that the connection gets through. If any check fails, fix the policy and apply it again. Some network plugins still let a pod reach its own node, so if the node's address answers, check the plugin's settings.

To remove the policy, first stop the proxy, and apply a fixed policy before you start it again.

## Place an Agent Proxy key in a pod

Before you issue the Agent Proxy key, confirm its destination: the cluster context, namespace, and Secret name. Check that `kubectl` reaches that namespace. Issue the key as the [VM steps](/docs/en/self-hosted-agent-proxy-setup) say, and type or paste it in your own terminal, only into a prompt that reads it without echo.

Don't write this key, or any private key, into a Secret with `kubectl apply` or `--from-literal`. By default, `kubectl apply` copies the value into an annotation, and `--from-literal` puts it on the command line.

In your own terminal, this command reads the key without echo and creates a new Secret that contains it alone:

```bash theme={null}
read -rs KEY && [ -n "$KEY" ] && printf '%s' "$KEY" | kubectl --context '<context>' -n '<namespace>' create secret generic '<secret>' --from-file=agent-proxy-key=/dev/stdin; unset KEY
```

To replace a file later, create a new Secret with the new file and each other file that the pod reads from the old Secret. Point the pod at the new Secret, and wait for the rollout (section: Wait for an Agent Proxy rollout to finish). Delete the old Secret once the `API:` line of `doctor` passes and a session works through the proxy.

Once the key is in place, check the proxy in these ways:

* Read the license and beta notices in the log of the pod's first start.
* Run the [health checks](/docs/en/self-hosted-agent-proxy-troubleshooting).
* Run the listener checks in [Start and check the Agent Proxy](/docs/en/self-hosted-agent-proxy-setup).

To finish setup, [point your runners at the proxy](/docs/en/self-hosted-agent-proxy-setup).

## Wait for an Agent Proxy rollout to finish

After you change the Agent Proxy's Deployment, wait for the rollout to finish before you check the proxy. Until then, old pods can serve requests with their old settings, secrets file, and request hook, and a check can pass on one.

From a shell with access to the cluster, wait for the rollout, using your context, namespace, and Deployment name:

```bash theme={null}
kubectl --context '<context>' -n agent-proxy rollout status deployment/agent-proxy
```

After the success message, list the pods with `kubectl get pods` in the same namespace, and [check the proxy](/docs/en/self-hosted-agent-proxy-troubleshooting) once none is `Terminating`. With several replicas, check each pod by name. If the rollout keeps waiting or a pod shows `CrashLoopBackOff`, read that pod's log for the reason, such as a refused key.

## Next steps

* [Set up the self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy-setup): prerequisites, the setup steps, and pointing runners at the proxy
* [Agent Proxy reference](/docs/en/self-hosted-agent-proxy-reference): settings, exit statuses, files, ports, and refused address ranges
* [Credentials](/docs/en/self-hosted-agent-proxy-credentials): secret references, the secrets file, cloud secret managers, and the proxy's own AWS and Google Cloud identities
* [Updates and troubleshooting](/docs/en/self-hosted-agent-proxy-troubleshooting): new versions, the key, the serving CA, rollbacks, health checks, and error messages
* [Deploy self-hosted environments to production](/docs/en/self-hosted-environments-deploy): hardening, egress, and git for the runner fleet


Source: https://code.claude.com/docs/en/self-hosted-agent-proxy-credentials

# Credentials for the self-hosted Agent Proxy

> Keep credential values on the self-hosted Agent Proxy's side with secret references, and give the proxy its own AWS or Google Cloud identity.

Set up secret references and the secrets file for the [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy), and choose where the proxy reads each value. To give the proxy its own AWS or Google Cloud identity, see Cloud identity for the self-hosted Agent Proxy.

## Secret references

A secret reference is an optional way to keep a credential's value on the proxy's side rather than in claude.ai. The credential in claude.ai contains only `secret:<id>`, where the id names an entry in the proxy's secrets file. The proxy reads the value from the source that the entry names (section: Value sources for a secrets file entry). It adds the value only to requests to that entry's `allowed_hosts`, and refuses any other request that needs it.

On a VM, write each `file:` value on the proxy's machine in your own terminal. You can also keep a value in a cloud secret manager (section: Values from a cloud secret manager) that the proxy reads.

In Kubernetes, `file:` and `env:` values come from Secrets:

* **A `file:` value**: from a Secret mounted read-only as a whole volume, because a `subPath` mount doesn't update
* **An `env:` value**: from `secretKeyRef`

To keep a Secret current, use your own sync in place of the root script for other secret managers (section: Other secret managers through a root script).

## Use a secret reference

To keep a credential's value on the proxy's side, store it there and add an entry for it to the secrets file (section: Secrets file entries). Then enter the entry's id on claude.ai in place of the value.

### When the form offers secret references

To save a secret reference on claude.ai, you need the **Use secret references from your self-hosted agent proxy** checkbox on the [custom connector form](https://claude.com/docs/claude-tag/admins/connections/custom).

The form shows the checkbox under these conditions:

* You have permission to manage your whole organization. This is wider than the permission that saving a reference (section: Where a secret reference works) needs.
* You're adding a credential to a [Claude Tag bundle](https://claude.com/docs/claude-tag/concepts/glossary#bundle), or replacing a bundle credential's secret.
* One of your organization's self-hosted environments has an [Agent Proxy key](/docs/en/self-hosted-agent-proxy-setup) that isn't revoked or expired.

> [!WARNING]
>
> If you don't see the checkbox, don't type `secret:<id>` into the value field. Text typed there is saved as the secret itself. Check that an Agent Proxy key exists, and ask someone with permission to manage your whole organization to save the credential.

### Set up an example secret reference

These steps send a bearer token to `api.example.com` from an entry with the id `example-api-token`. The stored value is the whole header value, so the commands write `Bearer ` before the token. For other credential types, see what each secret value contains (section: What each secret value holds).

In the Kubernetes commands, replace `<context>` and `<namespace>` with the proxy's cluster context and namespace.

To set up the reference, follow these steps:

**1. Save the token script on a VM**

In Kubernetes, skip this step.

On the proxy's VM, save this script as `/usr/local/sbin/save-agent-proxy-secret`, owned by root at mode 755:

```bash theme={null}
#!/bin/bash
set -eu
umask 077
DIR=/etc/agent-proxy/secrets
[ -t 0 ] || { echo 'Run this in a terminal' >&2; exit 1; }
install -d -m 755 "$DIR"
read -rs -p 'Token: ' TOKEN
echo
[ -n "$TOKEN" ] || { echo 'No token entered' >&2; exit 1; }
TMP=$(mktemp -p "$DIR")
trap 'rm -f "$TMP"' EXIT
printf 'Bearer %s' "$TOKEN" > "$TMP"
chown agent-proxy:agent-proxy "$TMP"
mv "$TMP" "$DIR/example-api-token"
echo Saved
```

The script replaces the file in one step, so the proxy reads only a whole value.

**2. Store the token on the proxy's side**

Enter the token only when the script or command waits for it, in your own terminal.

> [tab] Linux VM
>
> If `sudo -l` lists `log_input`, `log_ttyin`, or `LOG_INPUT`, `sudo` can record the token. In that case, sign in as root without `sudo`, and run the script without it.
>
> On the proxy's VM, run the script, paste the token, and check that it prints `Saved`:
>
> ```bash theme={null}
> sudo /usr/local/sbin/save-agent-proxy-secret
> ```

> [tab] Kubernetes
>
> In your own Bash terminal, create a Secret that contains the value alone, and paste the token when the command waits:
>
> ```bash theme={null}
> read -rs TOKEN && [ -n "$TOKEN" ] && printf 'Bearer %s' "$TOKEN" | kubectl --context '<context>' -n '<namespace>' create secret generic example-api-token --from-file=example-api-token=/dev/stdin; unset TOKEN
> ```
>
> The command prints `secret/example-api-token created`.

**3. Write the secrets file**

Save the entry as `secrets.yaml`. The entry names where the value is and the host it may go to.

> [tab] Linux VM
>
> The entry names the file that the script wrote:
>
> ```yaml theme={null}
> example-api-token:
>   material: file:/etc/agent-proxy/secrets/example-api-token
>   allowed_hosts: [api.example.com]
> ```
>
> On the proxy's VM, install the file so that the proxy's account can read it but not change it:
>
> ```bash theme={null}
> sudo install -m 640 -o root -g agent-proxy secrets.yaml /etc/agent-proxy/secrets.yaml
> ```

> [tab] Kubernetes
>
> The entry names the path where the pod mounts the Secret:
>
> ```yaml theme={null}
> example-api-token:
>   material: file:/etc/agent-proxy-secrets/example-api-token
>   allowed_hosts: [api.example.com]
> ```
>
> From the folder that contains the file, put it in a ConfigMap:
>
> ```bash theme={null}
> kubectl --context '<context>' -n '<namespace>' create configmap agent-proxy-secrets-file --from-file=secrets.yaml
> ```

**4. Point the proxy at the file and restart it**

If the file doesn't parse, the proxy doesn't start, and a [long outage](/docs/en/self-hosted-agent-proxy-deploy) can end running runners. Right after the restart, check that the proxy started.

> [tab] Linux VM
>
> On the proxy's VM, open a drop-in file for the proxy's unit, its systemd service file:
>
> ```bash theme={null}
> sudo systemctl edit agent-proxy
> ```
>
> Add these lines and save:
>
> ```ini theme={null}
> [Service]
> Environment=SELF_HOSTED_AGENT_PROXY_SECRETS_FILE=/etc/agent-proxy/secrets.yaml
> ```
>
> On the proxy's VM, restart the proxy:
>
> ```bash theme={null}
> sudo systemctl restart agent-proxy
> ```

> [tab] Kubernetes
>
> If the pod already sets `fsGroup`, keep it. Otherwise, use a group that only the proxy's user is in.
>
> Add these settings to the proxy's pod spec under your container's name, and roll out the changed pod spec:
>
> ```yaml theme={null}
> spec:
>   securityContext:
>     fsGroup: <proxy-group-id>
>   containers:
>     - name: agent-proxy
>       env:
>         - name: SELF_HOSTED_AGENT_PROXY_SECRETS_FILE
>           value: /etc/agent-proxy-config/secrets.yaml
>       volumeMounts:
>         - name: secrets-file
>           mountPath: /etc/agent-proxy-config
>           readOnly: true
>         - name: secret-values
>           mountPath: /etc/agent-proxy-secrets
>           readOnly: true
>   volumes:
>     - name: secrets-file
>       configMap:
>         name: agent-proxy-secrets-file
>     - name: secret-values
>       projected:
>         defaultMode: 0440
>         sources:
>           - secret:
>               name: example-api-token
> ```
>
> For each further Secret, add another item under `sources`.

**5. Check that the proxy started**

Check that [`/readyz`](/docs/en/self-hosted-agent-proxy-troubleshooting) answers 200. In Kubernetes, [wait for the rollout](/docs/en/self-hosted-agent-proxy-deploy) first. If the proxy doesn't start, look for a `secret config:` line in its log, fix the file, and restart the proxy.

**6. Add a custom connector to a bundle**

Go to [**Organization settings > Claude Tag**](https://claude.ai/admin-settings/claude-tag) and open a bundle that [applies to your runners' sessions](/docs/en/self-hosted-agent-proxy). Under **What's in it**, click **Add**, choose **Connector**, and select **Custom connector**.

Set **Credential type** to **Bearer**, and make sure the **Use secret references from your self-hosted agent proxy** checkbox is selected.

**7. Save the reference in the connector**

Keep `Authorization` as the header name, and enter `example-api-token` in the **Secret reference** column. The form saves `secret:example-api-token`.

Enter `api.example.com` in the **Allowed websites** field. The host must be both in that field and in the entry's `allowed_hosts`.

**8. Test the reference from a session**

Replace `<path>` with a read-only path on `api.example.com` that answers 401 without the token.

Start a new session on one of your runners, and send it this prompt:

```text wrap theme={null}
Run curl -sS -o /dev/null -w '%{http_code}\n' https://api.example.com/<path> and tell me what it prints.
```

A 200 means the token works. For a 401, check the stored value, its `Bearer ` prefix, and the **Allowed websites** field. For a 403 or 502, see [If Agent Proxy setup fails](/docs/en/self-hosted-agent-proxy-troubleshooting).

To add or fix an entry later, install the new file or replace the ConfigMap, then restart the proxy. In Kubernetes, restart it with `kubectl rollout restart` on its Deployment, and [wait for the rollout](/docs/en/self-hosted-agent-proxy-deploy).

### Rotate the token of a secret reference

To rotate the example token, store the new value as in the setup steps (section: Set up an example secret reference) and repeat the session test. Then revoke the old token and test once more. In Kubernetes, add `--dry-run=client -o yaml` to the command that creates the Secret, and pipe its output to `kubectl replace -f -` with the same context and namespace. Put the flags and the pipe before `; unset TOKEN`.

Before the first test, make sure the proxy uses the new value:

* **A `file:` value**: the proxy picks it up without a restart. In a pod, the file changes after a delay, which can pass a minute, so check its time first. Before you revoke the old token, run `ls -lL /etc/agent-proxy-secrets/example-api-token` in the proxy's container.
* **An `env:` value or a changed secrets file**: restart the proxy.
* **A cloud secret manager (section: Values from a cloud secret manager) value**: wait 5 minutes.

### Who can send a secrets file entry

A person allowed to edit credentials saved in your organization's settings can make any reference name any entry. That person can have the entry's secret sent, for example in a bearer header, to every host in its `allowed_hosts`. The secrets file doesn't mark what kind of secret each entry contains.

> [!WARNING]
>
> Give each entry the narrowest list of hosts it needs. A wildcard that covers all of AWS also covers endpoints run by other AWS customers, for example their API Gateway or S3 website hosts. An exact host can be shared too, such as `storage.googleapis.com`, where anyone can own a bucket. For that reason, keep in the file only secrets you'd trust to everyone who can edit credentials.

## Where a secret reference works

A secret reference works only in some fields and sessions, and you need a specific permission to save one:

* **Fields**: a bearer header value, a basic password, an OAuth 2.0 client credentials client secret or private key, or an OAuth 2.0 JWT bearer private key. A reference also works for an AWS SigV4 secret access key, and for a Google Cloud service account key and any additional header values saved with it.
* **Other fields and kinds of reference**: Anthropic refuses a reference in any other field, and any other kind of reference such as `file:<path>`, when you save the credential.
* **OAuth 2.0 client credentials**: the form doesn't save a credential whose client secret or private key is a reference when it also has additional headers. One with a resource or additional parameters saves, but each request that uses it is refused.
* **Who saves it**: someone with organization-wide permission to manage [Claude Tag](https://claude.com/docs/claude-tag/overview), the Slack integration. Permission for one Slack channel isn't enough. For who sees the checkbox for a reference, see When the form offers secret references.
* **Which sessions**: a reference works only for sessions through a self-hosted Agent Proxy.

## Secrets file entries

The secrets file is a YAML file on the Agent Proxy's machine. On a VM, make the secrets file mode 640, `root:agent-proxy`, so the proxy's account can read it but not change it. Set the `SELF_HOSTED_AGENT_PROXY_SECRETS_FILE` environment variable to its path. Each entry has an id of up to 256 letters, digits, `.`, `_`, and `-`.

This entry sends an API token from a file to `api.example.com`:

```yaml theme={null}
example-api-token:
  material: file:/etc/agent-proxy/secrets/example-api-token
  allowed_hosts: [api.example.com]
```

### Hosts a secrets file entry allows

These rules limit where the Agent Proxy sends a secret:

* **`allowed_hosts`**: required. Each item is an exact host with at least one dot, or `*.` and a domain of at least two labels that you control. A bare `*` is refused, and so are wildcards over some shared domains. Don't use a wildcard over a domain where anyone can register a name. This list, not the credential's hosts, decides where a secret may go.
* **Anthropic's hosts**: keep them out of `allowed_hosts`, or the secret, or a Google Cloud ID token the proxy creates, can reach Anthropic.
* **TLS only**: a request that would carry a saved credential over plain HTTP is refused with HTTP 403, and nothing is sent to the host. `allowed_hosts` doesn't limit the port.

Give each entry the narrowest `allowed_hosts` it needs, as Who can send a secrets file entry says. To add a best-effort block on S3 and Cloud Storage copies made with an AWS or Google Cloud key, turn on the `storage` type of block.

### Value sources for a secrets file entry

These rules cover an entry's `material` field and how the Agent Proxy reads the secrets file:

* **`material`**: the value's source: `file:<path>`, `env:<NAME>`, on AWS `aws-secretsmanager:<arn-or-name>`, or on Google Cloud `gcp-secretmanager:projects/<project>/secrets/<secret>/versions/<version>`. Don't write `inline:`, which puts the value in the file. A `file:` value is read on every request, so changes apply without a restart. An `env:` value is read at start.
* **`env:` on a VM**: keep secret values out of the unit's `Environment=` lines. Use `file:` material, or an `EnvironmentFile=` owned by root with mode 600. In that file, systemd can change values that contain backslashes or quotes, so keep `env:` for simple tokens.
* **Reading**: the proxy reads the secrets file only at start, and doesn't start if the file doesn't parse. It refuses with HTTP 502 each request that needs a value it can't read, or one that's empty or contains control characters.

## What each secret value holds

Store each secret value in the format that its credential type needs, because the Agent Proxy removes trailing newlines and reads the rest as stored:

* **Bearer**: the whole header value, with its prefix, such as `Bearer ` and the token.
* **Basic**: the password alone. The username is typed in the form as plain text, and must not be empty or hold a colon or a control character. The proxy joins the two with a colon and sends `Authorization: Basic`.
* **OAuth 2.0 client credentials**: the client secret. For a client secret or any private key, JWT bearer included, the id's `allowed_hosts` must list both the token URL's host and every host the credential is used for. If either is missing, the proxy refuses the request.
* **A private key**: for client credentials or JWT bearer, the unencrypted key's PEM text, base64-encoded with no line breaks. Use `base64 -w0 <key-file>` on Linux, or `base64 -i <key-file>` on macOS. Use an RSA key of 2048 to 4096 bits in PKCS #1 or PKCS #8 form. Client credentials also accept an EC key on P-256, P-384, or P-521 in SEC 1 or PKCS #8 form.
* **AWS SigV4**: the whole credential as one line of JSON with `access_key_id` and `secret_access_key`, and `session_token` if it has one. For a SigV4 credential that contains a reference, put any session token in this JSON, because the credential saves none.
* **Google Cloud service account key**: the key file, as JSON or base64 on one line. The entry's `allowed_hosts` must list `oauth2.googleapis.com` and the hosts the tokens go to, such as hosts behind Identity-Aware Proxy (IAP), for which the proxy creates ID tokens from the key.

### Enter and check each secret value

Enter each value yourself, not on a command line or in chat. Pass any value longer than a short token, such as a private key's base64 text, from a file or a pipe on standard input. A terminal cuts a typed or pasted line, at 4,095 characters on Linux and at 1,024 on macOS.

Check each value as the proxy's account by its size, or for a private key with `base64 -d <file> | openssl pkey -noout -passin pass:`, not by printing it.

## Values from a cloud secret manager

On AWS or Google Cloud, the Agent Proxy reads values from AWS Secrets Manager (section: AWS Secrets Manager references) or Google Cloud Secret Manager (section: Google Cloud Secret Manager references) itself. For any other secret manager, copy each secret into a file with a root script (section: Other secret managers through a root script).

### AWS Secrets Manager references

On AWS, the Agent Proxy reads AWS Secrets Manager itself, with these requirements and limits:

* **The `material` value**: `aws-secretsmanager:<arn-or-name>`, with the secret's ARN, or its name in the region that the `AWS_REGION` variable sets. Add `#<key>` to send one string field of a secret that contains a JSON object.
* **The identity**: on a VM, the instance profile, unless another source (section: Where the Agent Proxy finds its AWS identity) supplies one. In Kubernetes, give the proxy's pod its own IAM role (section: Where the Agent Proxy finds its AWS identity) through EKS Pod Identity or IAM roles for service accounts (IRSA). The identity needs `secretsmanager:GetSecretValue` on those secrets alone, and `kms:Decrypt` on a customer managed key. Any process on the VM can use that identity, so for `aws-secretsmanager:` material, grant it nothing else.
* **With an `identity: aws_credentials` entry**: sessions' calls use the identity that reads these secrets. Apply the AWS limits (section: Limit AWS permissions for session calls), and keep Secrets Manager and other risky hosts (section: Hosts to keep out of a cloud identity entry) out of that entry.
* **The network**: outbound 443 to the region's Secrets Manager endpoint, or a VPC endpoint for it.
* **Caching**: the proxy reuses each value for 5 minutes, so a rotated or revoked value can stay in use for up to 5 minutes.

### Google Cloud Secret Manager references

On Google Cloud, the Agent Proxy reads Secret Manager as its own Google Cloud identity, with these requirements and limits:

* **The `material` value**: `gcp-secretmanager:projects/<project>/secrets/<secret>/versions/<version>`, where the version is a number or an alias such as `latest`. The proxy doesn't start when this value omits the version.
* **The identity**: on a VM, the attached service account, unless a credential file (section: Google Cloud identity for the Agent Proxy) names another. In Kubernetes, set up Workload Identity (section: Google Cloud identity for the Agent Proxy) so that the proxy reads secrets as its Kubernetes service account's identity. Grant the identity the Secret Manager Secret Accessor role on those secrets alone, and give the VM the `cloud-platform` scope. Any process on the VM can use that identity, so for `gcp-secretmanager:` material, grant it nothing else.
* **Workload Identity**: in Kubernetes, check that nothing else can run as that namespace and service account in any cluster sharing that workload identity pool.
* **With an `identity: gcp_access_token` entry**: sessions' calls use the identity that reads these secrets. Apply the Google Cloud limits (section: Limit Google Cloud roles for session calls), and keep Secret Manager and other risky hosts (section: Hosts to keep out of a cloud identity entry) out of that entry.
* **The network**: outbound 443 to `secretmanager.googleapis.com`, which works through Private Google Access.
* **Caching**: the proxy reuses each value for 5 minutes, so a new version behind `latest` takes effect, and a disabled one stops, within 5 minutes.

### Other secret managers through a root script

For a secret manager other than AWS Secrets Manager or Google Cloud Secret Manager, write a root script that copies each secret into a file. Name each file with `file:` in the secrets file.

The script must meet these requirements:

* **Access**: it signs in as the VM's own identity, which may read those secrets alone. Any process on the VM can use that identity, so grant it nothing else.
* **Files**: it writes each value to `/run/agent-proxy-secrets/<id>`, mode 600, owned by the proxy's account, in a directory of mode 755, `root:root`. It writes to a temporary file there, made under `umask 077`, then moves it into place. It doesn't log values.
* **Revoked secrets**: it keeps the last file on a failure that means "try again later", such as a timeout. On any other failure, such as a deleted or disabled secret, it removes the file, so a revoked secret stops being sent.
* **Service**: it's owned by root and runs from its own root service, at boot before the proxy starts and then on a timer. Don't run it from the proxy's unit. A rotated-out or revoked value can stay in use for up to one interval, and longer while fetches keep failing for a reason that means "try again later".

## Refuse secrets from your organization's settings

To refuse secrets saved in your organization's settings, set `SELF_HOSTED_AGENT_PROXY_ACCEPT_INLINE_SECRETS` to `false` in the proxy's environment. By default, the proxy accepts the secrets and tokens that Anthropic sends from credentials saved in your organization's settings. With `false`, the proxy tells Anthropic, and Anthropic then refuses each request through that proxy that needs one of these:

* A secret saved in your organization's settings
* A header value that a rule in a bundle adds
* A token for an OAuth sign-in
* A token made from a saved private key or service account key

The proxy itself also refuses any such value it's sent, but still gets the [Anthropic tokens it keeps](/docs/en/self-hosted-agent-proxy-deploy), the runner and session tokens that the Anthropic API accepts directly. Credentials that use a secret reference to the secrets file still work.

With the setting at `false`, Anthropic still stores what you save in your organization's settings. By default, [checks](/docs/en/self-hosted-agent-proxy-data) still carry the values your sessions' own requests hold, such as cookies, API keys in headers other than `Authorization`, and tokens in query strings.

## Cloud identity for the self-hosted Agent Proxy

You can give the [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy) its own AWS or Google Cloud identity, and use that identity from entries in the proxy's secrets file (section: Secrets file entries).

> [!WARNING]
>
> By default, sessions can make the calls that the proxy's cloud identity has permission for on the hosts that its secrets file entry lists, including writes and secret reads. Before you add the entry, apply the AWS (section: Limit AWS permissions for session calls) or Google Cloud (section: Limit Google Cloud roles for session calls) limits, including these:
>
> * **Roles**: don't grant Owner, Editor, or administrator-level roles or policies, or rights to manage IAM.
> * **Compute**: don't grant rights to change VMs, read disks, or deploy or run code in any account or project that hosts the proxy, a runner, or the [orchestrator](/docs/en/self-hosted-environments-configuration). The same limit applies in an account or project that has the proxy's cloud identity or secrets.
> * **Secrets**: grant read access to the secrets the proxy reads and no others, and keep secret stores and other risky hosts (section: Hosts to keep out of a cloud identity entry) out of the entry.
> * **Blocks**: set the `SELF_HOSTED_AGENT_PROXY_BLOCK_DANGEROUS_CLOUD_CALLS` environment variable to `all`, or to a list of types if sessions need calls that `all` blocks. These blocks are off by default and best effort, so rely on the identity's permissions as the limit.

## The proxy's own AWS identity

On AWS, to have the Agent Proxy sign sessions' requests as its AWS identity, set `identity: aws_credentials` in a secrets file entry, in place of its `material` field. When a credential saved in your organization's settings uses the proxy's AWS identity, the proxy then signs the request as that identity.

The proxy signs only for that entry's `allowed_hosts`, which must be exact hosts, and the secrets file may contain only one such entry. In Kubernetes, give the proxy's pod its own IAM role (section: Where the Agent Proxy finds its AWS identity) before you add this entry.

### Save a credential for the AWS identity entry

Restart the proxy after you add or change the entry. Then add a new custom connector to a bundle, as in the example steps (section: Set up an example secret reference) and under the same conditions (section: When the form offers secret references). Fill in these fields, then click **Connect**:

* **Credential type**: **AWS attached IAM role**, in the list's **Self-hosted agent proxy** group
* **Allowed websites**: the entry's hosts

### Where the Agent Proxy finds its AWS identity

The Agent Proxy needs an AWS identity for `aws-secretsmanager:` material (section: AWS Secrets Manager references) or an `identity: aws_credentials` entry, and finds it as the AWS SDK does. Its sources include EKS Pod Identity, an IAM role for its service account, an ECS task role, the EC2 instance profile, or `AWS_*` environment variables set for it. Don't give the proxy's account a person's sign-in or a person's access keys.

The proxy refuses a profile that uses IAM Identity Center, `aws login`, or `credential_process`. In Kubernetes, give the proxy's pod its own IAM role through EKS Pod Identity or IAM roles for service accounts (IRSA). If the pod has no role or other AWS credentials of its own and can reach instance metadata, the proxy uses the node's role.

### Limit AWS permissions for session calls

For sessions' calls, grant the proxy's AWS identity only what the calls need, within these limits:

* **Compute**: don't grant the rights ruled out in [Protect the Agent Proxy VM and its disk](/docs/en/self-hosted-agent-proxy-setup). Don't let it manage VMs or deploy or run code in any account that has the proxy, its identity, its secrets, a runner, or the [orchestrator](/docs/en/self-hosted-environments-configuration).
* **Policies and roles**: don't grant administrator-level policies, such as `AdministratorAccess`, or CloudFormation actions. Don't grant `iam:PassRole` on the proxy's role, the orchestrator's role, or any role that can read the proxy's secrets or a proxy, runner, or orchestrator disk. Don't let it assume any of these roles or change code that runs under them.
* **Sharing**: don't let it set resource policies or object ACLs, share resources, export data, or change or bypass S3 Object Lock retention and legal hold settings.
* **Data**: list each bucket's own S3 host in the entry, grant S3 access per bucket and prefix, and keep S3 Block Public Access on. A [Claude Tag bundle](https://claude.com/docs/claude-tag/concepts/glossary#bundle)'s [path limits](/docs/en/self-hosted-agent-proxy-setup) don't check the object that a copy reads or the objects that a batch delete removes. To refuse S3 copies and batch deletes, turn on the `storage` type of block (section: Types of cloud call the Agent Proxy can block).

Read-only policies for Amazon ECR, AWS CodeArtifact, and Amazon S3 can include calls that return a token. Such a token works outside the proxy until it expires, for up to 12 hours. Omit those calls from the identity's policy unless sessions need them. The `credentials` type of block (section: Types of cloud call the Agent Proxy can block) covers the ECR, CodeArtifact, S3 Access Grants, and S3 Express token calls.

## Google Cloud identity for the Agent Proxy

The Agent Proxy needs a Google Cloud identity when your secrets file reads Google Cloud Secret Manager (section: Google Cloud Secret Manager references) or adds Google Cloud tokens to sessions' requests. Otherwise, skip this section.

Give the proxy a service account, not a person's sign-in. It finds the account as Google Cloud's Application Default Credentials do:

* **On a Google Cloud VM or in GKE**: unless the `GOOGLE_APPLICATION_CREDENTIALS` environment variable is set, the proxy uses the VM's attached service account, or the Kubernetes service account's identity with Workload Identity. It gets either one from the metadata server. In GKE, set up Workload Identity for the proxy's Kubernetes service account, because without it the proxy can use the node's service account.
* **From a credential file**: set the `GOOGLE_APPLICATION_CREDENTIALS` environment variable to the file's path, such as on a machine outside Google Cloud. The proxy starts even with a bad file, so send a test request.
* **Network**: the proxy reaches the metadata server over plain HTTP. Over HTTPS, it reaches `secretmanager.googleapis.com` and the token hosts that its credential file names, such as `oauth2.googleapis.com`, `sts.googleapis.com`, and `iamcredentials.googleapis.com`. These calls work through Private Google Access.

A credential file can be a service account key, Workload Identity Federation, or service account impersonation whose source is one of the other two. For federation, the token must come from a file or from a URL on a loopback or link-local IP address. The proxy refuses AWS, executable, and certificate sources.

ID tokens with federation need `service_account_impersonation_url` in the file. For impersonation, or for ID tokens with federation, the source credentials or federated principal need the Service Account Token Creator role on the service account.

## Google Cloud tokens from the proxy's identity

To add Google Cloud tokens to sessions' requests, set `identity: gcp_access_token` or `identity: gcp_id_token` in a secrets file entry, in place of its `material` field.

With such an entry, the Agent Proxy creates a token as its own Google Cloud identity, and adds it to requests to the entry's hosts. The secrets file may contain only one entry of each kind.

This example has one entry of each kind:

```yaml theme={null}
gcp-access:
  identity: gcp_access_token
  allowed_hosts: [storage.googleapis.com, bigquery.googleapis.com]
  scopes: [https://www.googleapis.com/auth/cloud-platform]
gcp-id:
  identity: gcp_id_token
  allowed_hosts: [example.com]
```

In a `gcp_access_token` entry, the `scopes` field limits the scopes that a request may ask for. To limit what a token can do, rely on the identity's roles (section: Limit Google Cloud roles for session calls), not on `scopes`. In a `gcp_id_token` entry, the `audiences` field can name, for each allowed host, the only audiences that a token for that host may be for. With none listed, the audience must be the host's own URL.

Limit each entry's hosts by its type:

* **`gcp_access_token`**: list only Google's API hosts, because the proxy refuses calls to other hosts. A Private Service Connect endpoint under a DNS name of your own isn't a Google API host.
* **`gcp_id_token`**: keep Google's API hosts out of `allowed_hosts`, because most blocks for dangerous cloud calls don't cover that entry.

### Save a credential for a Google Cloud token entry

Restart the proxy after you add or change the entry. Then add a new custom connector to a bundle, as in the example steps (section: Set up an example secret reference) and under the same conditions (section: When the form offers secret references). Enter the entry's hosts in the **Allowed websites** field.

Set **Credential type** to the type for the entry's `identity` value, in the list's **Self-hosted agent proxy** group. Fill in that type's field, then click **Connect**:

* **`gcp_access_token`**: choose **GCP workload identity access token**. If the entry lists `scopes`, enter only scopes from that list in **OAuth scopes (optional)**. Leave the field empty only if the entry allows the default scope, `https://www.googleapis.com/auth/cloud-platform`.
* **`gcp_id_token`**: choose **GCP workload identity IAP**. Enter the audience that your service expects in **Audience**, or leave the field empty to use the first host's URL. Every host gets this audience. In the entry's `audiences` field, list it for each host whose URL differs from the audience or that already has audiences listed.

### Limit Google Cloud roles for session calls

For sessions' calls, grant the proxy's Google Cloud identity only what the calls need, within these limits:

* **Identities**: don't let it run code or commands as itself, as the [orchestrator](/docs/en/self-hosted-environments-configuration), or as any identity with access to the proxy's secrets or a proxy, runner, or orchestrator disk. Don't let it impersonate those identities.
* **Projects**: don't let it deploy code in a project that has the proxy, its service account, its secrets, a runner, or the orchestrator. For model calls in any project, use a custom role with `aiplatform.endpoints.predict`, because `roles/aiplatform.user` can also run training jobs.
* **Roles**: don't grant it Service Account User or Service Account Token Creator on itself, the orchestrator's service account, or their project, folder, or organization. Don't grant Owner, Editor, or any role that grants roles or creates service account keys. Leave in place the Token Creator grant that a credential file (section: Google Cloud identity for the Agent Proxy)'s federation or impersonation needs. Don't let sessions use the federated principal or source credentials that have that grant.
* **Data**: grant access per bucket or dataset, without admin roles. To let sessions run BigQuery queries, also grant BigQuery Job User on a project. Turn on uniform bucket-level access and public access prevention for buckets that sessions can write to.

A [bundle's method and path limits](/docs/en/self-hosted-agent-proxy-setup) check only what a request shows, so a batch or copy request can act on other objects the identity can reach. To refuse batch requests, turn on at least one type of block (section: Types of cloud call the Agent Proxy can block). The `storage` type also covers some Cloud Storage copies.

Don't grant the proxy's Google Cloud identity the rights ruled out in [Protect the Agent Proxy VM and its disk](/docs/en/self-hosted-agent-proxy-setup), such as reading disks. Check roles at each level, from each VM's disk and service account up to the organization. Check read-only roles too, because some include read access to disks.

## Block dangerous cloud calls from the proxy's identity

To add best-effort blocks on sessions' calls that can expose secrets, cloud credentials, or the proxy's machine, set the `SELF_HOSTED_AGENT_PROXY_BLOCK_DANGEROUS_CLOUD_CALLS` environment variable. The variable applies to calls that use an `identity: aws_credentials` or `identity: gcp_access_token` entry, and in part to a `gcp_id_token` entry. By default it's empty and blocks none of these calls.

If you set `all` or list the `storage` type (section: Types of cloud call the Agent Proxy can block), S3 and Cloud Storage copies made with another credential, such as a saved key, can also fail. No other type applies to those credentials, so limit them with their own permissions. The blocks are best effort, so rely on the identity's AWS permissions (section: Limit AWS permissions for session calls) or Google Cloud roles (section: Limit Google Cloud roles for session calls) as the limit, and check the hosts to keep out of the entry (section: Hosts to keep out of a cloud identity entry).

The value to set depends on what sessions do with the identity:

* **S3 reads, Google Cloud `GET` reads, and BigQuery queries only**: set `all`, which blocks every type of call (section: Types of cloud call the Agent Proxy can block). Sessions' calls as the AWS identity are then limited to S3 reads on a bucket's own host. With a `gcp_access_token` entry, only BigQuery queries and jobs, and `GET` and `HEAD` reads that no type blocks, go through.
* **Other calls**: list only the types (section: Types of cloud call the Agent Proxy can block) whose calls sessions don't need. Omit `read-only` if sessions write, call other AWS services, or send Google Cloud calls as `POST`, such as predictions on Google Cloud's Agent Platform. To block the other four types, set `secrets,credentials,compute,storage`.

To turn on the blocks, [set the variable and restart the proxy](/docs/en/self-hosted-agent-proxy-reference). Then check that the proxy's log has an `agent_proxy_dangerous_cloud_calls_blocked` line with the value you set. If the line is missing, the blocks are off, so [update the proxy](/docs/en/self-hosted-agent-proxy-troubleshooting).

### Types of cloud call the Agent Proxy can block

To block some types of cloud call, set the `SELF_HOSTED_AGENT_PROXY_BLOCK_DANGEROUS_CLOUD_CALLS` environment variable to a comma-separated list, such as `secrets,credentials`. If the list has an unknown value, the proxy doesn't start. Use `all` where you can, because a call of one type can lead to access that another type blocks.

Anthropic's [check of each request](/docs/en/self-hosted-agent-proxy-data) applies the blocks, so calls can start failing while the proxy's version stays the same. This happens if Anthropic adds calls to a type that you block, or adds a type while you use `all`. To keep a fixed set of types, list them by name.

This table gives examples of the services and calls each type blocks:

| Type | AWS | Google Cloud |
| :- | :- | :- |
| `secrets` | Secrets Manager, the Systems Manager API, and KMS | Secret Manager, Parameter Manager, and Cloud KMS |
| `credentials` | STS, IAM, and some calls that return another service's token | STS, IAM, API keys, `setIamPolicy` calls, and services such as Cloud Build and GKE |
| `compute` | EC2 and EBS | Compute Engine calls that write, or that read a VM's serial console output or screenshots |
| `storage` | S3 copies and batch deletes | Some Cloud Storage copies |
| `read-only` | Every call except S3 `GetObject`, `HeadObject`, `HeadBucket`, `ListObjects`, `ListObjectsV2`, and `GetBucketLocation` on a bucket's or access point's own host | Every call except `GET` and `HEAD` reads and BigQuery queries and jobs |

With any type listed, some calls that reach these services indirectly fail too, such as AWS CloudFormation calls, Google Cloud batch requests, and form bodies sent to Google APIs.

On Google Cloud, the `read-only` type has these limits:

* **Secret and credential reads**: on its own, it allows `GET` calls that other types block, such as Secret Manager reads. List it with the other types, or set `all`.
* **BigQuery**: queries and jobs can still write or export data, with `all` too. Grant the identity no BigQuery roles beyond BigQuery Data Viewer and BigQuery Job User. Those roles still allow exports. A job can also write to any dataset or bucket that grants the identity write access. Use [VPC Service Controls](https://docs.cloud.google.com/bigquery/docs/vpc-sc) to limit where data can go.

### Hosts to keep out of a cloud identity entry

Calls that use an `aws_credentials` or `gcp_access_token` entry run as the proxy's cloud identity, so sessions could read its cloud secrets or get cloud credentials that work outside the proxy.

> [!WARNING]
>
> Whether or not you set the `SELF_HOSTED_AGENT_PROXY_BLOCK_DANGEROUS_CLOUD_CALLS` environment variable, keep these kinds of host out of that entry's `allowed_hosts`:
>
> * **Secret and key stores**: such as AWS Secrets Manager, AWS Systems Manager, AWS KMS, Google Cloud Secret Manager, Parameter Manager, and Cloud KMS
> * **Identity services**: such as STS and IAM
> * **AWS CloudFormation**
> * **Services that run commands as the caller**: such as `cloudcli.googleapis.com` and `geminicloudassist.googleapis.com`
> * **Shared hosts**: such as `www.googleapis.com`, which serves several Google APIs
>
> Apply the AWS (section: Limit AWS permissions for session calls) or Google Cloud (section: Limit Google Cloud roles for session calls) limits before you list services that manage VMs or deploy or run code, such as EC2, Lambda, ECS, and Compute Engine. Don't let the identity manage VMs or deploy or run code in any account or project that has the proxy, its identity, its secrets, a runner, or the [orchestrator](/docs/en/self-hosted-environments-configuration).
>
> Without the `read-only` type, some of these calls stay unblocked, such as Lambda calls and most ECS calls. Even with `all`, most Compute Engine `GET` reads stay unblocked.

## Next steps

* [Hooks and redaction](/docs/en/self-hosted-agent-proxy-hooks): request hooks, redacting header and query values, and stripping headers
* [What the self-hosted Agent Proxy sends to Anthropic](/docs/en/self-hosted-agent-proxy-data): data flow, request checks, API calls, and GitHub traffic
* [Agent Proxy reference](/docs/en/self-hosted-agent-proxy-reference): settings, exit statuses, files, ports, and refused address ranges


Source: https://code.claude.com/docs/en/self-hosted-agent-proxy-hooks

# Request hooks and redaction for the self-hosted Agent Proxy

> Write a request hook for the self-hosted Agent Proxy, redact header and query values in the proxy's checks, or strip headers from requests.

Write, test, and install a request hook that blocks or answers requests through the [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy). You can also redact header and query values (section: Redact or strip header and query values) in the checks the proxy sends to Anthropic, or strip headers from requests.

## Request hooks

A request hook is one optional executable named `request`, in the folder that the `SELF_HOSTED_AGENT_PROXY_HOOKS_DIR` environment variable names. It's a program, or a script whose interpreter is on the proxy's machine. The hook runs before Anthropic checks the request, and can block the request or answer it. Put every rule in one hook, and select rules by the request's host.

The proxy runs the hook on requests to hosts other than `api.anthropic.com`, on any port, IPv4 addresses included, and on plain HTTP requests too. It decrypts every connection the hook covers. On a port other than 443, a tunnel counts as plain HTTP unless the client opens it with a TLS handshake.

## Where a request hook lives

The Agent Proxy looks for the request hook once, at start, and runs one only when the `SELF_HOSTED_AGENT_PROXY_HOOKS_DIR` environment variable says where it is.

Set the variable and install the hook on a VM or in Kubernetes:

* **On a VM**: add the variable to the proxy's unit, its systemd service file, as [Run the Agent Proxy as a service](/docs/en/self-hosted-agent-proxy-reference) says. Install the hook 755 `root:root` in a folder of mode 755 `root:root`, such as `/etc/agent-proxy/hooks`, so the proxy's account can run it but not change it.
* **In Kubernetes**: add the variable to the pod spec's `env`. Make the folder in the image, and mount the hook into it from a ConfigMap marked `immutable: true`, as the one file `request`, with `subPath: request` and `defaultMode: 0755`.

The proxy refuses to start if `request` isn't a regular file with an execute bit. It also refuses if the folder, `request`, or any directory above them is group- or world-writable, or owned by anyone but root or the proxy's account. If the folder or `request` doesn't exist, the proxy starts without a hook and logs `agent_proxy_hook_missing`.

## What a request hook reads

The Agent Proxy runs the request hook as the proxy's account, with no arguments and no shell, and with `/` as the working directory. The hook reads the request on standard input, as HTTP/1.1:

* **The request line**: the target in absolute form, with its scheme, host, and port, such as `GET https://git.example.com:443/org/repo/info/refs?service=git-upload-pack HTTP/1.1`. The host is lowercase, without a trailing dot, with an international name in punycode (`xn--`). The query has its real values, redacted parameters included.
* **The headers**: `Host`, then the headers the session sent, without `Proxy-Authorization` or a header in `SELF_HOSTED_AGENT_PROXY_STRIP_HEADERS`. The session's `Authorization` and redacted headers come with their real values. A repeated header comes as one line, with the value that the proxy forwards.
* **The body**: after an empty line, up to the limit in [`SELF_HOSTED_AGENT_PROXY_HOOK_MAX_BODY_BYTES`](/docs/en/self-hosted-agent-proxy-reference). A chunked body comes as one chunk. A longer body is truncated for the hook only, and the proxy still forwards the whole body. If the body arrives too slowly, the proxy answers 503 without running the hook.

The hook's environment has three variables: `PATH=/usr/local/bin:/usr/bin:/bin`, `CLAUDE_AGENT_PROXY_REQUEST_ID`, and `CLAUDE_AGENT_PROXY_BODY_TRUNCATED` set to `1` or `0`. The hook doesn't get the [session's credential](/docs/en/self-hosted-agent-proxy-data).

## How a request hook answers

A request hook answers with its exit code:

* **0 passes**: Anthropic checks the request, as it does without a hook. A hook doesn't need to read standard input to the end.
* **2 blocks**: the session receives a 403, with what the hook wrote on standard error as the body. The body is empty when the hook wrote nothing there. On exit 0 or 2, the proxy ignores standard output.
* **3 responds**: the proxy sends what the hook wrote on standard output to the session, byte for byte, as the whole response, then closes the connection. The proxy adds nothing and checks only that the output isn't empty, so write a complete HTTP/1.1 response.
* **Anything else answers 503**: another exit code, a signal, exit 3 with no output, or no exit within the [timeout](/docs/en/self-hosted-agent-proxy-reference). At the timeout, the proxy kills the hook's process group. The request doesn't fall back to Anthropic's check.

A hook's answer can't add credentials to the request, change its headers, or change where the proxy sends it.

## Rules for a request hook

Follow these rules when you write a request hook:

* **Install only a hook you trust**: the hook sees each session's `Authorization` and bodies and can read the proxy's own files, its key included. Don't let it log or store them.
* **Fail closed**: an exit 0 passes the request even if a program the hook started was killed. Put `|| exit 1` on every read and command, and avoid pipelines, because in `sh` a pipeline's status is its last command's alone. With `grep`, treat only exit 1 as no match.
* **Parse as the proxy forwards**: read the input as bytes, split lines at CRLF only, and split the request line at the ASCII space only. In Go, parse the query with `url.ParseQuery`, and block the request if it returns an error. If a rule checks bodies, read the body even without a `Content-Length` header, because a chunked body comes without it.
  * **Read once**: after the request line, read the headers and body you check with one command, because a later read of standard input can miss them.
* **Queries that servers read differently**: if a rule checks the query, block a query with a raw `#` or `;`, a byte above `0x7F`, or a broken percent escape before you parse it. If a rule checks a parameter, also block a query that repeats that parameter.

### Methods, hosts, and paths a hook matches

Match your request hook's rules to what the server routes on:

* **Method and path overrides**: a server can use the method or path named in a header such as `X-HTTP-Method-Override` or `X-Original-URL`. If a hook rule matches on method or path, or a [Claude Tag bundle](https://claude.com/docs/claude-tag/concepts/glossary#bundle) has method or path limits, strip (section: Redact or strip header and query values) the override headers that the server honors. For example, list `X-HTTP-Method*`, `X-Method-Override`, `X-Original-*`, and `X-Rewrite-URL` in `SELF_HOSTED_AGENT_PROXY_STRIP_HEADERS`.
* **`_method` parameters**: for a host that honors a `_method` parameter, match the rule to how that server reads it.
* **Host names as sent**: the hook gets the host name or IPv4 address that the client sent, so a rule on one host name covers only that name. If a block must cover the server, pass only the hosts you list and block the rest.
* **Paths and queries still percent-encoded**: a server can decode the target, drop dot segments, repeated slashes, or `;` parameters, or ignore letter case before it routes the request. Match the form the server routes on and block a path that's still encoded after one decode, or pass only the targets you list and block the rest.

### Truncated bodies, answers, and speed of a hook

When you write a request hook, plan for truncated bodies, answers, and load:

* **A truncated body**: when `CLAUDE_AGENT_PROXY_BODY_TRUNCATED` is `1`, the proxy still forwards the whole body. If a rule reads the body, block such a request.
* **Answer only what any client may see**: a block or an answer comes before any session is checked, so include only what you'd give any client that can reach the proxy. Escape any request text you put in a response.
* **Keep it fast**: past `SELF_HOSTED_AGENT_PROXY_HOOK_MAX_PROCESSES` runs at once, requests wait, and the proxy answers 503 if no run ends within the [timeout](/docs/en/self-hosted-agent-proxy-reference).

## Example request hook

This example hook blocks requests with the `DELETE` method to `git.example.com` or to any IPv4 address, and passes everything else on. It assumes the `SELF_HOSTED_AGENT_PROXY_STRIP_HEADERS` environment variable names the override headers (section: Methods, hosts, and paths a hook matches) `X-HTTP-Method*`, `X-Method-Override`, `X-Original-*`, and `X-Rewrite-URL`:

```sh theme={null}
#!/bin/sh
read -r method target _ || exit 1
host=${target#*://}
host=${host%%[:/]*}
case "$host" in
git.example.com) ;;
*[!0-9.]*) exit 0 ;;
esac
if [ "$method" = DELETE ]; then
  echo "deletes are blocked by our proxy rules" >&2
  exit 2
fi
exit 0
```

### Test a request hook

Test a request hook before the Agent Proxy starts with it, once you have installed and read it (section: Install a request hook). In the command, replace `<hooks folder>` with the path of the folder you installed the hook in.

As the proxy's account, pipe a sample request into the hook with the two `CLAUDE_AGENT_PROXY_*` environment variables set:

```sh theme={null}
printf '%s\r\n' 'GET https://git.example.com:443/ HTTP/1.1' 'Host: git.example.com' '' | env -i PATH=/usr/local/bin:/usr/bin:/bin CLAUDE_AGENT_PROXY_REQUEST_ID=0 CLAUDE_AGENT_PROXY_BODY_TRUNCATED=0 <hooks folder>/request
```

Run `echo $?` right after the command to see the exit code. The test succeeds when the hook exits 0, 2, or 3 well within its [timeout](/docs/en/self-hosted-agent-proxy-reference). On exit 3, it must have written a complete HTTP response.

## Install a request hook

Install a new or changed request hook where the running proxy doesn't use it yet, because the proxy runs `request` on each request.

To install the hook, follow these steps:

**1. Install the hook in a new folder or ConfigMap**

Install `request` in a new root-owned hooks folder, or a new ConfigMap, as Where a request hook lives says.

**2. Read and test the hook**

Read the hook before its first run, test runs included: the whole installed `request` file, or the ConfigMap's `request` data, and any file it runs. Check it against Rules for a request hook, then test it (section: Test a request hook).

**3. Point the proxy at the hook**

Point the `SELF_HOSTED_AGENT_PROXY_HOOKS_DIR` [environment variable](/docs/en/self-hosted-agent-proxy-reference) at the new folder, or the pod's mount at the new ConfigMap, and restart the proxy. If the proxy stays down [longer than a runner's lease](/docs/en/self-hosted-agent-proxy-deploy), the runner can exit and interrupt its sessions. To restart it in Kubernetes, roll out the changed pod spec, and [wait for the rollout](/docs/en/self-hosted-agent-proxy-deploy).

**4. Check the proxy's log**

Check that the proxy's log from that start, through its `agent_proxy_listening` line, has no `agent_proxy_hook_missing` line.

**5. Send a test request**

From a session, send one request that the hook blocks or answers, to a path that doesn't exist or another safe target. Check that its `agent_proxy_hook_answered` log line has a `reason` of `block` or `respond`. A 403 alone can also come from Anthropic's check.

With a request hook, request bodies and the hook's output pass through files in the proxy's temporary folder, `TMPDIR`, by default `/tmp`. Put that folder on a disk you trust, with room for `SELF_HOSTED_AGENT_PROXY_HOOK_MAX_PROCESSES` bodies at the hook's body limit, plus that output.

## Redact or strip header and query values

To keep a header value out of [Anthropic's check](/docs/en/self-hosted-agent-proxy-data), redact or strip it. You can also redact query values, on a best-effort basis (section: Limits of query redaction).

Each redact or strip setting is an environment variable. Before you redact a value, check its effect on bundle rules (section: Effect of redaction on bundle rules). Then set the variable in the proxy's [systemd service file or pod spec](/docs/en/self-hosted-agent-proxy-reference), and restart the proxy.

The following table shows what the check, the host, and your request hook (section: Request hooks) get with each setting:

| Setting | What Anthropic's check gets | What the host and your request hook get |
| :- | :- | :- |
| `SELF_HOSTED_AGENT_PROXY_REDACT_HEADERS` | Each listed header with `redacted-by-agent-proxy` as its value | The real value |
| `SELF_HOSTED_AGENT_PROXY_REDACT_QUERY_KEYS` | Each listed query parameter with `redacted-by-agent-proxy` as its value, on a best-effort basis (section: Limits of query redaction) | The real value |
| `SELF_HOSTED_AGENT_PROXY_STRIP_HEADERS` | The header's name only | The session's header removed from every request the proxy decrypts. The host still gets a header that a saved credential sets. |

The two redact settings don't apply to request paths or to the [GitHub traffic the proxy relays](/docs/en/self-hosted-agent-proxy-data), which goes to Anthropic with its values. Redaction doesn't change the values in a request the proxy forwards. In a request to one of Anthropic's own hosts, the real values of what you redact still reach Anthropic or [the provider that serves the site](/docs/en/self-hosted-agent-proxy-data).

### Limits of query redaction

Redaction of query values is best effort. For example, it applies to the parameter names you list, so a secret elsewhere in the URL reaches Anthropic's check. Such a secret can be in the path, inside another parameter's value, or under a differently spelled name (section: Names to check before you redact or strip a value). Keep secrets out of URLs where you can.

### Names to check before you redact or strip a value

Each redact or strip setting takes a comma-separated list of names, such as `Cookie,X-Api-Key` or `api_key`. Only the strip setting takes a prefix ending in `*`, so list each name in full in a redact setting. Header and query parameter names match in any letter case. For a query parameter, list each spelling that your tools send, such as `api_key` and `api-key`.

Some names stop the proxy from starting or break your tools, so check each name before you list it:

* **Names the redact settings refuse**: the proxy refuses to start if a redact setting lists one of these names:
  * **Headers**: one that Anthropic's check reads or that frames the request, such as `Content-Type`, `Content-Length`, `User-Agent`, `Origin`, or a method or path override. The proxy also refuses a name that contains `*`, and `Authorization`, whose value it removes from every check.
  * **Query parameters**: `x-id`, `uploadType`, `alt`, and `predefinedAcl`, in any letter case.
* **Unencoded queries**: with query redaction on, the proxy answers 400 to a query with a raw `;` or `#` beside a listed parameter. Have your tools send them as `%3B` and `%23`. The proxy also answers 400 to a broken percent escape in any parameter's name or in a listed parameter's value.
* **Headers your tools need**: list in `SELF_HOSTED_AGENT_PROXY_STRIP_HEADERS` only headers that no tool in your sessions needs. Stripping also applies to calls to the Anthropic API, so if you list `Authorization`, [register runners directly](/docs/en/self-hosted-agent-proxy-deploy).

### Effect of redaction on bundle rules

Before you redact a value, check the rules in your [Claude Tag bundles](https://claude.com/docs/claude-tag/concepts/glossary#bundle), and don't redact a value they compare. Anthropic's check sees `redacted-by-agent-proxy` in place of each redacted value, which changes how your rules behave:

* **Rules that compare the value**: a rule that blocks requests by comparing a redacted value stops matching, so it no longer blocks them.
* **Negated comparisons**: a rule written with `!=` or another negated test matches every request that has the redacted header or parameter.
* **Presence checks**: a rule that tests only whether the header or parameter exists behaves as before.

## Next steps

* [What the self-hosted Agent Proxy sends to Anthropic](/docs/en/self-hosted-agent-proxy-data): data flow, request checks, API calls, and GitHub traffic
* [Agent Proxy reference](/docs/en/self-hosted-agent-proxy-reference): settings, exit statuses, files, ports, and refused address ranges
* [Updates and troubleshooting](/docs/en/self-hosted-agent-proxy-troubleshooting): new versions, the key, the serving CA, rollbacks, health checks, and error messages


Source: https://code.claude.com/docs/en/self-hosted-agent-proxy-data

# What the self-hosted Agent Proxy sends to Anthropic

> See what a self-hosted Agent Proxy sends to Anthropic: request checks, API calls, and relayed GitHub traffic, and how to keep values out.

The [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy) runs in your network, but some data from your sessions' requests reaches Anthropic, including:

* **API calls**: model calls, claude.ai connector calls, token redemption, and the session's transcript of what Claude reads and writes
* **Checks**: descriptions of requests, which the proxy sends before it forwards them. One check can cover a session's connections to the Anthropic API.
* **Relayed GitHub traffic**: in sessions that use Anthropic-managed git (section: GitHub traffic the proxy relays)

For the records Anthropic can keep, see What Anthropic keeps from Agent Proxy traffic.

## Data flow through the self-hosted Agent Proxy

Anthropic tokens are the runner and session tokens that the Anthropic API accepts directly. For what each part, token, and secret is, see Secrets and data in each part of a proxy setup.

This diagram shows the traffic that goes through the proxy, and what each path carries:

The following table lists each arrow in the diagram, with its path and what it carries:

| Arrow | Path | What it carries |
| :- | :- | :- |
| A | Runner and session to the proxy | The session's requests, Anthropic API calls included, and HTTPS clones by a runner without Anthropic-managed git. By default, also the runner's registration and polling. |
| B | Proxy to Anthropic | Checks (section: Request details in each check): details such as method, host, and path. By default, also query string and header values, including cookies and API keys in headers other than `Authorization`, whose value they omit. They carry the session's credential. When that credential [works only through the proxy](/docs/en/self-hosted-agent-proxy-deploy), they carry the Anthropic token that the proxy keeps for it instead. Today, checks don't include request or response bodies. |
| C | Anthropic to the proxy | Anthropic's answer to each check, which can carry secrets and tokens (section: Credentials with a self-hosted Agent Proxy) from credentials saved in your organization's settings |
| D | Proxy to Anthropic | API calls (section: API calls through the Agent Proxy), including model calls, [claude.ai connector calls](/docs/en/self-hosted-environments-deploy), and the session's transcript. The proxy decrypts them and redeems the session's token for its Anthropic token on some API routes, model calls included. For a session whose tokens also work without the proxy, such as on a runner that [registers directly](/docs/en/self-hosted-agent-proxy-deploy), the proxy can pass the connection through without decrypting it. |
| E | Proxy to Anthropic | Token redemption (section: API calls through the Agent Proxy), which can carry the request's unredacted path, without its query string. When a runner registers, it carries the secret that the runner starts with (section: Secrets and data in each part of a proxy setup). |
| F | Proxy to Anthropic | The proxy's own calls (section: Calls the Agent Proxy makes for itself) for tokens with its key, heartbeats, and the certificate authority (CA) certificate for the GitHub relay, and Claude Code's download of the proxy |
| G | Proxy to Anthropic, then GitHub | Relayed GitHub traffic (section: GitHub traffic the proxy relays), sent whole, with its headers, cookies, query string, and body, less the headers the proxy removes. Anthropic also receives GitHub's response. |
| H | Proxy to services and hosts, in your network or outside it | Allowed requests, forwarded from your network. Today, bodies pass directly between the proxy and the host, except in relayed GitHub traffic. When the host is Anthropic's, the request reaches Anthropic or the provider that serves the site (section: Request details in each check), body included. |

The proxy doesn't send these credentials to Anthropic unless a service repeats one, or a [call that uses its cloud identity](/docs/en/self-hosted-agent-proxy-credentials) returns one, in a response to the session:

* The credentials of the proxy's own cloud identity
* A secret from the [secrets file](/docs/en/self-hosted-agent-proxy-credentials), or a Google Cloud ID token the proxy creates, when the entry's `allowed_hosts` includes no Anthropic host

What the session reads can reach Anthropic, such as in its transcript (section: API calls through the Agent Proxy). For traffic that doesn't go through the proxy, see [Runner traffic that skips the Agent Proxy](/docs/en/self-hosted-agent-proxy-deploy) and [Paths a session keeps around the Agent Proxy](/docs/en/self-hosted-agent-proxy-deploy).

### Secrets and data in each part of a proxy setup

The orchestrator, runner, session, Agent Proxy, and Anthropic each hold different secrets and data:

* **[Orchestrator](/docs/en/self-hosted-environments-configuration)**: optional, and recommended. It has your [environment secret](/docs/en/self-hosted-environments), the credential that registers runners. It starts a runner for each session that's queued with no runner available. When each runner starts on a different host from the orchestrator, the secret stays off the runners.
* **Runner**: a pod, VM, or container that registers with Anthropic, takes a session, and checks out its repository. It has the secret it starts with. That's the environment secret, or for an on-demand runner the single-use secret that its [`spawn-runner` hook](/docs/en/self-hosted-environments-configuration) receives.
  * **Tokens**: by default, the runner and its sessions hold [tokens that work only through an Agent Proxy](/docs/en/self-hosted-agent-proxy-deploy) for their environment. [Some tokens also work without the proxy](/docs/en/self-hosted-agent-proxy-deploy).
* **Session**: the Claude Code process that does the work. It runs as the runner's user, and the proxy adds your services' credentials to its requests.
* **Agent Proxy**: has the Agent Proxy key, which identifies the proxy to Anthropic, and any secrets you keep on its machine. It also has the key of its interception CA, which lets it decrypt sessions' requests. Sessions get only that CA's certificate. The proxy keeps the Anthropic tokens for runners and sessions in memory, and sees the secret that a runner starts with.
* **Anthropic**: has the session's queue and transcript, answers the proxy's checks, and stores the credentials you save in your organization's settings.

## Request details in each check

When a session sends a request over HTTP or HTTPS, the proxy sends Anthropic a check that describes the request before it forwards anything. The proxy decrypts HTTPS connections, on any port. Connections to the Anthropic API can work differently (section: API calls through the Agent Proxy).

A check on one request includes these parts:

* **Request details**: the request's method, scheme, host, port, path, and content length, among other details. The check also carries a random request ID and the features the proxy supports.
* **Query string and header values**: by default, the check carries the whole query string and every header the proxy doesn't remove, with its value, including cookies and API keys in headers other than `Authorization`.
* **Names of removed headers**: for the session's `Authorization` header and the headers you [strip](/docs/en/self-hosted-agent-proxy-hooks), Anthropic gets only the names.
* **The session's credential**: the session sends the proxy a credential that Anthropic issued to it, as `Proxy-Authorization`. The proxy removes that header and sends the credential to Anthropic in a separate field of each check. When the credential works only through the proxy, that field carries the Anthropic token that the proxy keeps for it.

Today, checks don't include request or response bodies. Today, bodies pass directly between the proxy and the host, except in GitHub traffic the proxy relays to Anthropic. When the host is Anthropic's, such as one [allowed by default](/docs/en/self-hosted-agent-proxy-reference), the request reaches Anthropic or the provider that serves the site, body included. For example, a third-party provider serves `code.claude.com/docs` and `claude.com/docs`.

### Where a session's Authorization header goes

The proxy forwards a session's own `Authorization` header only to the request's own host.

A program in a session can send a sign-in it can read, such as a `.netrc` entry or a command-line tool's token, to an allowed HTTPS host. When no saved credential is added for that host, the proxy forwards the sign-in.

The proxy removes the header in these cases:

* On requests to `anthropic.com`, `claude.ai`, `claude.com`, and their subdomains other than `api.anthropic.com`, to github.com and its subdomains, and to the hosts GitHub uses for user content and its container registry
* On plain HTTP
* By default, on requests the proxy adds a saved credential to
* On every request the proxy decrypts, if you [strip](/docs/en/self-hosted-agent-proxy-hooks) `Authorization`. A saved credential that sets `Authorization` is still added. If you strip `Authorization`, runners need to [register directly](/docs/en/self-hosted-agent-proxy-deploy).

## API calls through the Agent Proxy

What Claude reads and writes in a session reaches Anthropic, such as in the session's transcript, with or without the Agent Proxy. Connections to the Anthropic API skip some of the steps in [Path of a session's request through the Agent Proxy](/docs/en/self-hosted-agent-proxy):

* **Decryption of API connections**: the proxy decrypts the connection and can forward requests without a separate check. It redeems the token a runner or session sends for the Anthropic token on some API routes, model calls included. The decrypted traffic includes model calls, [claude.ai connector calls](/docs/en/self-hosted-environments-deploy), and the session's transcript.
* **Tokens that also work without the proxy**: for a session whose tokens also work without the proxy, such as on a runner that [registers directly](/docs/en/self-hosted-agent-proxy-deploy), the proxy checks each API connection. It can then pass that connection through without decrypting it.
* **Checks on API connections**: one check can cover a session's connections, and that check doesn't include headers. To redeem a token, the proxy can also send the request's unredacted path, without its query string. When a runner registers, these calls carry the secret it starts with to Anthropic to check it.

### Calls the Agent Proxy makes for itself

The proxy calls the Anthropic API for itself to do these tasks:

* Get short-lived tokens with its key
* Redeem runners' and sessions' credentials for Anthropic tokens
* Send a heartbeat about every 30 seconds with details such as a random ID and its version
* Fetch the CA certificate for the GitHub relay

The running proxy sends no telemetry and calls no other Anthropic address for itself.

Separately, on a VM and in Kubernetes, the proxy's own Claude Code downloads the proxy's binary from the Anthropic API. On a VM, that Claude Code is installed and updated from `claude.ai` and `downloads.claude.ai`. The proxy's [`doctor` command](/docs/en/self-hosted-agent-proxy-troubleshooting) also checks that it can reach `downloads.claude.ai`.

## GitHub traffic the proxy relays

[Anthropic-managed git](/docs/en/self-hosted-environments-deploy) is the git access that claude.ai sets up for a session, on runners started with `--use-anthropic-git-proxy` or `CLAUDE_RUNNER_USE_GIT_PROXY=1`. In a session that uses Anthropic-managed git, the proxy relays the session's GitHub traffic to Anthropic, and Anthropic makes each request with the session's Anthropic-managed git access. This works for `git`, `gh`, and any other program in the session that trusts the proxy's interception CA.

The relay covers these hosts, and Anthropic receives these parts of each request:

* **Relayed hosts**: the proxy decrypts the session's requests to github.com, which serves git, and to GitHub's API, upload, and archive hosts. These can include requests to a GitHub Enterprise host your organization has registered with Claude, even in a session whose repositories are [all on github.com](/docs/en/self-hosted-environments-deploy). The proxy sends each of those requests to Anthropic whole, and Anthropic makes the request as the session's GitHub identity.
* **What Anthropic receives**: Anthropic receives each relayed request with its cookies, the tokens in its query string, and its body, and also GitHub's response.
* **What the proxy removes**: the proxy removes `Authorization`, `Proxy-Authorization`, and the headers you [strip](/docs/en/self-hosted-agent-proxy-hooks), so a token that a tool sends to GitHub in `Authorization` isn't used. A token that a tool puts in a relayed request's query string or body reaches Anthropic.

## Limit what Anthropic receives from the Agent Proxy

To limit what Anthropic receives, redact or strip values, use a request hook, or keep secrets on the proxy's side:

* **Header and query values**: to keep a header value out of the check, [redact or strip it](/docs/en/self-hosted-agent-proxy-hooks). You can also redact query values, on a [best-effort basis](/docs/en/self-hosted-agent-proxy-hooks). Redaction doesn't apply to request paths or to the GitHub traffic the proxy relays.
  * **Forwarded requests**: redaction doesn't change the values in a request the proxy forwards. In a request to one of Anthropic's own hosts, the real values of what you redact still reach Anthropic or the provider that serves the site (section: Request details in each check).
  * **[Claude Tag bundle](https://claude.com/docs/claude-tag/concepts/glossary#bundle) rules**: a rule that blocks requests by comparing a redacted value [stops matching](/docs/en/self-hosted-agent-proxy-hooks).
* **Whole requests**: to keep the proxy from sending a request to Anthropic, use a [request hook](/docs/en/self-hosted-agent-proxy-hooks), which runs for hosts other than `api.anthropic.com`. A request that the hook blocks or answers itself isn't sent to Anthropic, but what the hook returns can appear in the session's transcript. What Claude writes in the session, such as the command that made the request, still reaches Anthropic.
* **Secrets**: to keep a secret on the proxy's side, [use a secret reference](/docs/en/self-hosted-agent-proxy-credentials). You can also [refuse secrets from your organization's settings](/docs/en/self-hosted-agent-proxy-credentials). With that setting, Anthropic still stores what you save in your organization's settings.

## Credentials with a self-hosted Agent Proxy

The proxy can add a credential from its secrets file, from its own cloud identity, or from credentials saved in your organization's settings. A secret from the secrets file, or a Google Cloud ID token the proxy creates, isn't sent to Anthropic, except in these cases:

* The entry's `allowed_hosts` includes an Anthropic host.
* A service repeats it in a response to the session.
* A [call that uses the proxy's cloud identity](/docs/en/self-hosted-agent-proxy-credentials) returns it to the session.

What the session reads can reach Anthropic, such as in its transcript (section: API calls through the Agent Proxy).

Review where each source keeps its secret, and what the proxy gets from it:

* **The proxy's secrets file**: a YAML file on the proxy's machine. Each entry names the hosts that the secret may go to. It also names where the proxy reads the secret, such as a file, an environment variable, AWS Secrets Manager, or Google Cloud Secret Manager. The proxy reads the secret itself. See [the setup steps](/docs/en/self-hosted-agent-proxy-credentials) and [value sources](/docs/en/self-hosted-agent-proxy-credentials).
* **The proxy's own cloud identity**: on AWS or Google Cloud, the proxy can sign requests or get tokens as the identity of the machine or pod it runs on. For when that identity's credentials can reach Anthropic, see Data flow through the self-hosted Agent Proxy.
  * **Permissions**: when the proxy signs a request with its [AWS identity](/docs/en/self-hosted-agent-proxy-credentials) or adds a token from its Google Cloud identity, the request gets that identity's permissions. Give the identity only the access that your sessions need.
* **Your organization's settings**: credentials you save in a bundle in [**Organization settings > Claude Tag**](https://claude.ai/admin-settings/claude-tag). Anthropic stores them. A static secret, such as a bearer token, a password, or an AWS secret access key, goes to the proxy when a request needs it.
  * **Tokens from Anthropic**: for a private key or a Google Cloud service account key saved in your organization's settings, the proxy gets only a token made from it, whose lifetime the provider sets. The key stays with Anthropic.
  * **OAuth sign-ins**: for a service your organization signed in to with OAuth as a bundle credential, the proxy gets that service's access token.

## What Anthropic keeps from Agent Proxy traffic

For sessions in [Claude Tag](https://claude.com/docs/claude-tag/overview) and the sessions and [Claude Tag routines](https://claude.com/docs/claude-tag/users/proactivity#manage-standing-work) they start, Anthropic can keep [network events](https://claude.com/docs/claude-tag/concepts/data-lifecycle#network-events-from-a-self-hosted-agent-proxy) for requests through the proxy, on a [best-effort basis](https://claude.com/docs/claude-tag/admins/audit#what-the-network-events-export-can-miss). For GitHub traffic that the proxy relays (section: GitHub traffic the proxy relays) to Anthropic, an event includes up to the first 4 KB of the request body and of the response body. See also [usage records](https://claude.com/docs/claude-tag/concepts/data-lifecycle#usage-records-for-a-self-hosted-agent-proxy) for requests that use a saved credential.

For logs, keys, and other records in all sessions, see [Other records Anthropic keeps for a self-hosted Agent Proxy](https://claude.com/docs/claude-tag/concepts/data-lifecycle#other-records-anthropic-keeps-for-a-self-hosted-agent-proxy).

### Agent Proxy keys and network events in data exports

Your organization's data export can omit Agent Proxy key details and network events (section: What Anthropic keeps from Agent Proxy traffic), including if your organization used the proxy earlier and now uses [customer-managed encryption keys](https://platform.claude.com/docs/en/manage-claude/cmek) (CMEK).

## Related resources

* [Self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy): how requests flow through the proxy, where credentials come from, and its main limits
* [Set up the self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy-setup): prerequisites, the setup steps, and pointing runners at the proxy
* [Agent Proxy reference](/docs/en/self-hosted-agent-proxy-reference): settings, exit statuses, files, ports, and refused address ranges
* [Network events from a self-hosted Agent Proxy](https://claude.com/docs/claude-tag/concepts/data-lifecycle#network-events-from-a-self-hosted-agent-proxy): what Anthropic can keep from requests through the proxy


Source: https://code.claude.com/docs/en/self-hosted-agent-proxy-troubleshooting

# Update and troubleshoot the self-hosted Agent Proxy

> Update or roll back the self-hosted Agent Proxy, respond to a leaked key or exposed machine, and look up the errors the proxy shows.

Update a running [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy), replace its Agent Proxy key or its serving certificate authority (CA), or roll back an update. To handle an incident, go to Respond to a leaked Agent Proxy key or Respond to an exposed Agent Proxy machine. If the proxy, a runner, or a session fails, see Troubleshoot the self-hosted Agent Proxy.

## Update the Agent Proxy or replace its key

To update the Agent Proxy, update its Claude Code. Each Claude Code version pins one proxy version and its SHA-256, downloads that version when it's missing, and refuses one whose hash differs. The proxy changes version only when it restarts.

First check whether to update the proxy in place (section: Check whether to update the Agent Proxy in place). Then update to a newer version (section: Update to a newer Agent Proxy version) or replace the Agent Proxy key. Don't move the proxy to an older Claude Code, except to roll back (section: Roll back an Agent Proxy update).

> [!WARNING]
>
> If your [secrets file](/docs/en/self-hosted-agent-proxy-credentials) has an `identity:` entry, a newer proxy can allow cloud calls that your current one refuses, AWS writes and secret reads included. Before you update in place or set up a new proxy, limit the entry's hosts and the grants of the proxy's cloud identity to what the proxy and sessions need. Also set the variable that [blocks dangerous cloud calls](/docs/en/self-hosted-agent-proxy-credentials).

## Check whether to update the Agent Proxy in place

Update an Agent Proxy in place, keeping its account, key path, settings, and CAs, only when it meets these conditions:

* Nothing but root and the proxy's account can change the proxy's program, settings, and [request hooks](/docs/en/self-hosted-agent-proxy-hooks). If another non-root account controls the proxy, don't give the proxy a new Agent Proxy key either.
* Its account is a non-root account that serves the proxy alone, without `sudo` or a group that gives root, including through the unit's `Group=` or `SupplementaryGroups=`. The [unit](/docs/en/self-hosted-agent-proxy-setup) is the proxy's systemd service file.
* Its unit and drop-ins run nothing as root. Look for `PermissionsStartOnly` and an `Exec` prefix that contains `+` or `!`.

Otherwise, [set up a new proxy](/docs/en/self-hosted-agent-proxy-setup) on a machine of its own. Unless the old proxy may be exposed (section: Respond to an exposed Agent Proxy machine), keep it running, with its account, files, and key, until a runner's session has worked through the new one.

## Update to a newer Agent Proxy version

Update every copy of the proxy first, then update its runners. If your secrets file has an `identity:` entry, limit its cloud access first (section: Update the Agent Proxy or replace its key). In Kubernetes, roll out a new proxy image with the new Claude Code, and [wait for the rollout](/docs/en/self-hosted-agent-proxy-deploy). To update a runner, replace it with one that has the new Claude Code, then [check that it uses the proxy](/docs/en/self-hosted-agent-proxy-setup). Replacing a running runner interrupts its sessions.

On the proxy's VM, run these commands in your own terminal, from your own login. They run the `claude` in the unit's `ExecStart` as the proxy's account, so use your unit's account and path:

**1. Record the current version**

Print the version, and record it for a rollback with the unit, settings, request hook, and file owners and modes:

```bash theme={null}
sudo -u agent-proxy -H /var/lib/agent-proxy/.local/bin/claude --version
```

As root, keep copies of the unit, its drop-ins, and any hooks folder or `EnvironmentFile=` file it names, in a folder that only root can read or write. Omit the key and CA files.

**2. Update Claude Code**

Update the proxy account's Claude Code:

```bash theme={null}
sudo -u agent-proxy -H /var/lib/agent-proxy/.local/bin/claude update
```

It prints `Successfully updated from` with the old and new versions.

**3. Download the new proxy version**

Use the same key file and corporate egress proxy settings as for `doctor` (section: Health checks for the Agent Proxy). If the unit sets the `XDG_DATA_HOME` environment variable, add `env XDG_DATA_HOME=<path>` after `-H`, here and for `doctor`.

Download the proxy version that the new Claude Code pins:

```bash theme={null}
sudo -u agent-proxy -H /var/lib/agent-proxy/.local/bin/claude self-hosted-agent-proxy download --key-file /etc/agent-proxy/agent-proxy-key
```

It prints `downloaded` or `already cached:`. The running proxy keeps its version until it restarts.

**4. Restart and check the proxy**

A runner that starts during the restart can fail to register and exit. If the proxy stays down [longer than a runner's lease](/docs/en/self-hosted-agent-proxy-deploy), the runner can exit and interrupt its sessions.

On the proxy's VM, restart the proxy:

```bash theme={null}
sudo systemctl restart agent-proxy
```

Check that this `/readyz` request prints `200` within about 30 seconds:

```bash theme={null}
curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:8081/readyz
```

Run `doctor`, and check that its `pinned version:`, `API:`, and `proxy on this machine` lines show a check mark:

```bash theme={null}
sudo -u agent-proxy -H /var/lib/agent-proxy/.local/bin/claude self-hosted-agent-proxy doctor --key-file /etc/agent-proxy/agent-proxy-key
```

If a check fails, see Errors from the Agent Proxy. Keep the old Claude Code and proxy version on disk until a runner's session has worked through the updated proxy.

If you use these features, check them after the update too:

* **A request hook**: repeat steps 4 and 5 of [Install a request hook](/docs/en/self-hosted-agent-proxy-hooks).
* **[Anthropic-managed git](/docs/en/self-hosted-environments-deploy)**: from a session, push to a throwaway branch.
* **Blocks on dangerous cloud calls**: look in the proxy's log for an [`agent_proxy_dangerous_cloud_calls_blocked` line](/docs/en/self-hosted-agent-proxy-credentials) after the restart.

If requests start to fail with a TLS error, a 502, or a 403, see TLS failures with a new or updated Agent Proxy.

## Replace the Agent Proxy key

If your Agent Proxy key may have leaked, follow Respond to a leaked Agent Proxy key. For a planned replacement, revoke the old key only after the new one is in place and the `API:` line of `doctor` (section: Health checks for the Agent Proxy) passes. Before you issue the new key, have the command or script that writes it ready, and confirm where it writes the key.

**1. Put the new key in place**

Follow the key rules for your platform:

> [tab] Linux VM
>
> Use the rules and key script in [Issue and place the Agent Proxy key](/docs/en/self-hosted-agent-proxy-setup), and write to the existing file.
>
> In your own terminal, start the script, then issue the key and paste it when the script asks for it:
>
> ```bash theme={null}
> sudo -u agent-proxy bash /usr/local/sbin/save-agent-proxy-key
> ```
>
> The script prints `Saved`. If the old key was already wrong, expired, or revoked, [restart the proxy](/docs/en/self-hosted-agent-proxy-deploy) next.

> [tab] Kubernetes
>
> Confirm that the cluster still meets [both conditions for a proxy pod](/docs/en/self-hosted-agent-proxy-deploy). Put the key in a [new Secret](/docs/en/self-hosted-agent-proxy-deploy), point the pod at it, and roll out the changed pod spec. If the proxy stays down [longer than a runner's lease](/docs/en/self-hosted-agent-proxy-deploy), the runner can exit and interrupt its sessions. [Wait for the rollout](/docs/en/self-hosted-agent-proxy-deploy) before you check the key.

**2. Check the new key**

Run `doctor` as Health checks for the Agent Proxy says, such as with this command on the proxy's VM:

```bash theme={null}
sudo -u agent-proxy -H /var/lib/agent-proxy/.local/bin/claude self-hosted-agent-proxy doctor --key-file /etc/agent-proxy/agent-proxy-key
```

Check that its `API:` line ends in `answered and took the agent proxy key`. If it doesn't, see Errors from the Agent Proxy.

**3. Revoke the old key**

Revoke the old key in [**Organization settings > Cloud environments**](https://claude.ai/admin-settings/cloud-environments). On a VM, the proxy then normally switches to the new key without a restart. `/readyz` can answer 503 briefly while it does.

**4. Check that the proxy is ready**

On the proxy's machine, check that `/readyz` settles on `200`:

```bash theme={null}
curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:8081/readyz
```

For pods with `/readyz` as the readiness probe, you can [list the pods](/docs/en/self-hosted-agent-proxy-deploy) instead. Two minutes after you revoke the old key, check that each pod is ready.

## Replace the serving CA of the Agent Proxy

To renew the listener certificate, replace the serving CA too, because the [CA script](/docs/en/self-hosted-agent-proxy-setup) deletes that CA's key. Run the script with `DEST` set to a new folder, and delete that folder when you finish. Use only the new `serving-ca.crt`, `tls.crt`, and `tls.key`. To replace the interception CA, use only the new `interception-ca.pem` and `interception-ca.crt`.

A replacement of either CA must meet these conditions:

* **Trust first**: [add the new CA beside the old one on every runner and check its fingerprint](/docs/en/self-hosted-agent-proxy-setup). Before you restart the proxy with the new files, replace running runners, which interrupts their sessions, so that each runner starts with both CAs.
* **A way back**: keep the old files until a session works through the proxy. Then delete them, and remove the old CA from the runners.
* **In a pod**: use the [pod's `DEST` and `OWNER` values](/docs/en/self-hosted-agent-proxy-deploy), put the new files in a [new Secret](/docs/en/self-hosted-agent-proxy-deploy), point the pod at it, and [wait for the rollout](/docs/en/self-hosted-agent-proxy-deploy).

On a VM, set `PROXY_SAN` in the script to the address runners connect to. Once every runner trusts the new CA, follow these steps:

**1. Copy the new files**

As root, copy that CA's new files into `/etc/agent-proxy` with `cp -a --backup=simple --suffix=-old`, which keeps each old file with `-old` added to its name. Run the copy once, because a second run overwrites those files.

**2. Restart and check the proxy**

[Restart the proxy](/docs/en/self-hosted-agent-proxy-deploy), and repeat the checks in [Start and check the Agent Proxy](/docs/en/self-hosted-agent-proxy-setup). To go back, rename each `-old` file over the new one, and restart the proxy again.

Then delete the new folder, which still contains private keys.

If the proxy's address changes, repeat [Point runners at the Agent Proxy](/docs/en/self-hosted-agent-proxy-setup) with a certificate that names the new address.

## Respond to a leaked Agent Proxy key

If your Agent Proxy key may have leaked, revoke it first. Then replace it and the saved credentials that apply to sessions in its environment, whether in a [Claude Tag bundle](https://claude.com/docs/claude-tag/concepts/glossary#bundle) or added without one. If more than the key may be exposed, such as the proxy's other files, its Kubernetes Secrets, or its cloud identity, follow Respond to an exposed Agent Proxy machine instead.

**1. Revoke the leaked key**

Revoke the key in [**Organization settings > Cloud environments**](https://claude.ai/admin-settings/cloud-environments). Until the new key is in place, requests through the proxy can fail and [runners can exit](/docs/en/self-hosted-agent-proxy-deploy).

**2. Put a new key in place**

Follow steps 1 and 2 of Replace the Agent Proxy key, then run the `/readyz` check in that section's step 4.

**3. Rotate saved credentials**

Find each [bundle that applies to sessions in the key's environment](/docs/en/self-hosted-agent-proxy), and each [connector added without a bundle](https://claude.com/docs/claude-tag/admins/attach-to-scope#add-a-single-connector-repository-plugin-or-skill) that reaches those sessions. For each secret and OAuth sign-in saved there, rotate it at the service that issued it. Then save the new value, or sign in again.

### Respond to an exposed Agent Proxy machine

If more than the Agent Proxy key may be exposed, such as the proxy's other files, Kubernetes Secrets, or cloud identity, treat everything the proxy had or saw as exposed. To replace the proxy, follow these steps:

**1. Cut off the old proxy**

Follow the [steps for a suspected compromise](/docs/en/self-hosted-environments-deploy) for each [environment secret](/docs/en/self-hosted-environments), but wait to start new runners.

Then revoke the Agent Proxy key. Next, shut down the old proxy, and remove its cloud identity's access.

**2. Rotate credentials**

Rotate the credentials that the old proxy could read. Include bundle credentials, those of each [connector added without a bundle](https://claude.com/docs/claude-tag/admins/attach-to-scope#add-a-single-connector-repository-plugin-or-skill), and sign-ins that [sessions sent through it](/docs/en/self-hosted-agent-proxy-data).

**3. Set up a new proxy**

Set up a new proxy on a new [VM](/docs/en/self-hosted-agent-proxy-setup) or [pod](/docs/en/self-hosted-agent-proxy-deploy), with a new key, new CAs, and a new cloud identity if it needs one. Don't reuse the old proxy's files or backups. Apply your settings and [request hook](/docs/en/self-hosted-agent-proxy-hooks) again from copies kept off the old machine. Start new runners last, with the old CAs removed from them.

## Roll back an Agent Proxy update

Before you roll back, reopen the runners' [direct access to the Anthropic API](/docs/en/self-hosted-agent-proxy-deploy). While it's open, sessions can reach the Anthropic API directly too. On runners that [register directly](/docs/en/self-hosted-agent-proxy-deploy), sessions still go through the proxy, with tokens that also work without it. For when to close direct API access again, see [Apply the runner egress rule](/docs/en/self-hosted-agent-proxy-setup).

Check the record you made before the update against the proxy's machine as it is now. Then restore the recorded version, unit, settings, request hook, and file owners and modes together.

A rollback has these limits:

* **The version**: one that Anthropic still offers for download. On a VM, download it before you stop the proxy, or use one that is still on the VM. A pod downloads the proxy when it starts.
* **The key files**: on a VM, keep the key, `interception-ca.pem`, and `tls.key` owned by the proxy's account at mode 600.
* **Redact settings**: with a [redact setting](/docs/en/self-hosted-agent-proxy-hooks) on, don't roll back to a version from before you set it, because an older proxy can ignore it and send the real values.
* **Blocks on dangerous cloud calls**: if the restore removes or changes the [variable for these blocks](/docs/en/self-hosted-agent-proxy-credentials), set it again before restarting. An older proxy can ignore it, so rely on the permissions of the proxy's cloud identity and of [saved cloud credentials](/docs/en/self-hosted-agent-proxy) as the limit. Check the restarted proxy's log for a new `agent_proxy_dangerous_cloud_calls_blocked` line. Without one, those blocks are off.

Restore the recorded version on a VM or in Kubernetes:

* **On a VM**: copy the saved files back, delete any drop-in added since the record, and run `sudo systemctl daemon-reload`. As the proxy's account, run `claude install <version>` with the version you recorded, then repeat steps 3 and 4 of the update (section: Update to a newer Agent Proxy version).
* **In Kubernetes**: put the [previous image digest](/docs/en/self-hosted-agent-proxy-deploy) back in the Deployment, roll out the changed pod spec, and [wait for the rollout](/docs/en/self-hosted-agent-proxy-deploy).

## Troubleshoot the self-hosted Agent Proxy

When the [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy), a runner, or a session fails, start with the health checks (section: Health checks for the Agent Proxy), then search this page for the text of the error you saw. For errors on a runner that registers through the proxy, see [Errors on runners that register through the Agent Proxy](/docs/en/self-hosted-agent-proxy-deploy).

## Health checks for the Agent Proxy

To see whether the Agent Proxy works, run these checks on the proxy's machine as the proxy's account:

* **Readiness**: `curl http://127.0.0.1:8081/readyz` answers 200 once Anthropic has accepted a [heartbeat](/docs/en/self-hosted-agent-proxy-data) from the proxy. It can keep answering 200 for up to 90 seconds after heartbeats start to fail. For a 503 that lasts, see Errors from the Agent Proxy.
* **`doctor`**: run `claude self-hosted-agent-proxy doctor` as the proxy's account, by the full path of its `claude`. From your own login, it reports failures that are expected there. Set up `doctor` for where the proxy runs:
  * **On a VM**: when the unit sets `SELF_HOSTED_AGENT_PROXY_KEY_FILE`, pass the same path with `--key-file <path>`.
  * **On a VM behind a corporate egress proxy**: when the unit sets `HTTPS_PROXY` or `NO_PROXY`, also set the same values under `env` in the proxy account's `~/.claude/settings.json`, which `doctor` reads. Keep that file readable only by the proxy's account. Write the values in your own terminal and keep them off the command line, because an egress proxy URL can contain a password.
  * **In Kubernetes**: run `doctor` inside the proxy's container. Its update-host line fails when the pod can't reach `downloads.claude.ai`, which is expected.
* **Traffic**: the proxy's log is JSON lines on standard error or in the file that `SELF_HOSTED_AGENT_PROXY_LOG_FILE` names. Look for an `agent_proxy_forward_complete` line for each request that the proxy reads and finishes forwarding. The exceptions are [GitHub traffic that the proxy relays](/docs/en/self-hosted-agent-proxy-data) and WebSocket connections to the Anthropic API.

### What often goes wrong with an Agent Proxy

Check your Agent Proxy setup for each of these problems:

* **Checks from the wrong machine**: check the Anthropic API and the Agent Proxy key from the proxy's machine, not your own computer. An environment's `allowed_source_cidrs` address list can limit the environment to the outbound addresses it names, such as the proxy's and an orchestrator's. To add an address, ask the organization admin who set the list, or contact your Anthropic account team.
* **A broad internal rule**: a rule that allows internal traffic can open the listener to the whole network. Limit it to the runners' real source range.

## Runners that fail to reach an Agent Proxy

Before each session, a runner with the proxy's address tries for 5 seconds to connect to the proxy and complete a TLS handshake, and fails the session if it can't. The message contains `reach the self-hosted agent proxy at`, the proxy's host and port, and the reason.

To fix the failure, run the checks for the reason in the message:

* **A connection failure**: check that the proxy is running, and that this runner resolves its host name and reaches its port. With no DNS, see [Switch runners to the egress rule](/docs/en/self-hosted-agent-proxy-setup).
* **A certificate or TLS handshake failure**: check that the port is the proxy's TLS port. Check that the listener certificate, `tls.crt`, or a [TLS terminator](/docs/en/self-hosted-agent-proxy-reference)'s certificate names the host in the proxy's address and is unexpired. Also check that the runner [trusts both CAs](/docs/en/self-hosted-agent-proxy-setup).
* **This runner couldn't use its CA or client certificate files**: check that each file is valid PEM and that the client key matches the client certificate.

A runner that registers or polls through the proxy can log `on the way through the self-hosted agent proxy at` or `refused the connection (no readable reply)`. If it does, run the same checks.

### Sessions that stay queued after an Agent Proxy outage

On a small [fixed fleet](/docs/en/self-hosted-environments-deploy), sessions can stay queued once every runner has failed them. Bring the proxy back or fix the certificates first, then replace a runner.

## Errors from the Agent Proxy

For errors during setup, start with If Agent Proxy setup fails. The Agent Proxy or a session behind it can fail with these errors:

* **An Agent Proxy key that's wrong, expired, or revoked**: Anthropic refuses it, and `/readyz` answers 503. If the key may have leaked, follow Respond to a leaked Agent Proxy key. Otherwise, follow Replace the Agent Proxy key, then restart the proxy.
* **`is not available for organizations with restricted compliance settings`**: your organization's compliance settings don't allow the proxy, for example when your organization has [HIPAA enabled](/docs/en/legal-and-compliance), [customer-managed encryption keys](https://platform.claude.com/docs/en/manage-claude/cmek) (CMEK), or [FERPA settings](/docs/en/self-hosted-agent-proxy). Contact your Anthropic account team.
* **An error that says the proxy's version `is no longer supported`**: Anthropic no longer serves that version of the proxy. Update the proxy, as Update the Agent Proxy or replace its key says.

### Agent Proxy heartbeats refused with status 401 or 403

When `/readyz` answers 503 and the proxy's log shows heartbeats refused with status 401 or 403, find the cause with `doctor`. Run `claude self-hosted-agent-proxy doctor` as Health checks for the Agent Proxy says, and read its `API:` line. If the line passes, contact your Anthropic account team.

If the line fails, apply the fix for its message. For `refused to trade the agent proxy key`, go by the reason after `deleted or different environment:`, because the text before it lists several causes:

* **The key is wrong, expired, revoked, or not recognized**: the line says `refused the agent proxy key` or `this key doesn't match our records`. It can also say `refused to trade the agent proxy key`, with a revoked key or token or an unrecognized key as the reason. Follow Replace the Agent Proxy key, then restart the proxy.
* **An address that the environment doesn't allow**: ask the organization admin who set the environment's address list (section: What often goes wrong with an Agent Proxy) to add the proxy's outbound address.
* **An IP address outside the organization's `allowed range`**: add the proxy's outbound address to your organization's [IP allowlist](/docs/en/self-hosted-environments-deploy).
* **Anything else**: check that the proxy's machine reaches the Anthropic API, wait, then run `doctor` again. If it still fails, contact your Anthropic account team.

### Errors on requests through the Agent Proxy

When a session's requests fail or don't reach the Agent Proxy, check for these symptoms:

* **`proxy unavailable: the Anthropic API could not be reached`**: check that the proxy's machine reaches the Anthropic API, and that no [device removes headers or query parameters](/docs/en/self-hosted-agent-proxy-setup). Then read `doctor`'s `API:` line as Agent Proxy heartbeats refused with status 401 or 403 says.
  * **The load**: Anthropic can refuse the proxy's calls when sessions behind your proxies send an unusually high number of requests, such as from a session stuck in a loop. Stop that session.
* **The proxy's log shows nothing for a test session**: check the runner's Claude Code version, and any `claude` that a wrapper script or [lifecycle hook](/docs/en/self-hosted-environments-configuration) starts. With a `claude` that doesn't support the Agent Proxy, or a wrapper that doesn't pass the runner's environment through, sessions can connect directly. Update each `claude`, have each wrapper pass the runner's environment through, and [apply the runner egress rule](/docs/en/self-hosted-agent-proxy-setup).

#### Claude API errors for programs in a session

Claude API calls from a program in a session can fail with these errors:

* **A 403 that says `Access restricted by network policy. Contact IT Administrator.`**: one cause is a program in the session that calls the Claude API with another organization's key. See [Allow API keys from other organizations through the Agent Proxy](/docs/en/self-hosted-agent-proxy-reference).
* **A 400 whose message starts with `Requests sent from a sandbox with restricted network access`**: one cause is a program in the session that calls the Claude API with its own API key and uses web fetch, URL sources, or MCP servers. [Allowing the key's organization](/docs/en/self-hosted-agent-proxy-reference) doesn't allow these features, so run the program outside the session.

#### OAuth and cloud call errors behind the Agent Proxy

A session's requests that use an OAuth 2.0 credential or call a cloud API can fail with these errors:

* **Repeated 401s from a host whose credential uses OAuth 2.0 client credentials**: check that the proxy's machine reaches the token URL directly, and that the client secret is current.
* **A 403 whose body starts with `request refused by the agent proxy, not by Google:`**: one cause is a call with a Google Cloud service account key. The proxy sends the key's access token only on some Cloud Storage JSON API and BigQuery calls. Read the rest of the body for the reason and what to do. Resumable uploads are refused, so set clients to upload in one request.
  * **Path prefix**: the key's path prefix must name the bucket or project and end in `/`, such as `/storage/v1/b/<bucket>/`. Uploads need their own prefix, such as `/upload/storage/v1/b/<bucket>/`. A prefix [doesn't limit the data that a BigQuery job reaches](/docs/en/self-hosted-agent-proxy-setup).
* **A 403 whose body includes `a call that its operator blocks` or `operator blocks S3 and Cloud Storage copies`**: you block that call with the proxy's `SELF_HOSTED_AGENT_PROXY_BLOCK_DANGEROUS_CLOUD_CALLS` setting. Use any alternative that the body names or review [the types you block](/docs/en/self-hosted-agent-proxy-credentials).

### Built-in session tool calls refused behind an Agent Proxy

An error with both `nothing was done` and `behind your organization's agent proxy` means Anthropic refused Claude's call to one of the [built-in session tools](/docs/en/self-hosted-environments-configuration). For example, Claude tried to start a session in an Anthropic-hosted environment. To start a session in another environment, start it yourself at claude.ai/code.

### TLS failures with a new or updated Agent Proxy

If requests through a new or updated proxy fail, one cause is the proxy's TLS key exchange. A program in a session, a server, a firewall, or a TLS-inspecting device can refuse it.

A refused key exchange can show up in these ways:

* **A 502 with `target TLS handshake failed`**: first rule out the [certificates the proxy trusts](/docs/en/self-hosted-agent-proxy-reference).
* **A 403 from a host**: one cause is a firewall in front of the host. First check the request's credentials.
* **An `agent_proxy_mitm_handshake_failed` log line**: first check that the program [trusts the interception CA](/docs/en/self-hosted-agent-proxy-setup).

To switch the whole proxy to the key exchange of its earlier releases, set the [`SELF_HOSTED_AGENT_PROXY_DISABLE_STRONG_TLS`](/docs/en/self-hosted-agent-proxy-reference) environment variable to `true` on each copy of the proxy, and restart it. Then repeat the request that failed. Remove the variable and restart the proxy again if the request still fails, or once the program, server, or device accepts the default key exchange.

## If Agent Proxy setup fails

While you fix an error, keep the proxy and its rules in place, and open only the network paths these pages list. For an error that isn't in this table, check Errors from the Agent Proxy.

The following table shows what to do for errors during setup:

| What you see | What to do |
| :- | :- |
| A 403 that says something is "not enabled for this organization" | Contact your Anthropic account team about the organization of the key. |
| `Proxy refused to open a tunnel: 403` in a session | One cause is that Anthropic refuses the proxy for your organization. Run `doctor` and read its `API:` line as Agent Proxy heartbeats refused with status 401 or 403 says. |
| `source IP is not in this environment's allowed_source_cidrs allowlist` | An organization admin who set the environment's address list (section: What often goes wrong with an Agent Proxy) can add the refused machine's outbound address to it. That machine can be the proxy, an orchestrator, or a runner that registers directly. You can also contact your Anthropic account team to add it. |
| A certificate error or a timeout from the runners' network, or `reach the self-hosted agent proxy at` | See Runners that fail to reach an Agent Proxy. |
| A heartbeat refused with status 400 | Update the proxy, as Update the Agent Proxy or replace its key says. |
| A 403 whose body starts with `request blocked: no rule allows host` | One cause is that the host isn't allowed in any bundle that applies to this session. If sessions should reach the host, [allow it in a bundle and check where the bundle applies](/docs/en/self-hosted-agent-proxy-setup). |
| `this host is served by a built-in integration` | For this session, the proxy refuses that host, and changing the bundle doesn't change that. For `github.com`, check the [Anthropic-managed git requirements](/docs/en/self-hosted-environments-deploy). If sessions still need the host, contact your Anthropic account team. |
| Repeated `agent_proxy_forward_complete` lines whose `http_status` is 401 | One cause is a bundle credential for `api.anthropic.com`, or that host in a bundle's allowed domains when the runner [registers directly](/docs/en/self-hosted-agent-proxy-deploy). Remove that host from your bundles' credentials and allowed domains. |
| A request that uses a secret reference is refused | Check in order: `SELF_HOSTED_AGENT_PROXY_SECRETS_FILE` is set, the id is in the [secrets file](/docs/en/self-hosted-agent-proxy-credentials), its value is there and not empty, and the host is in its `allowed_hosts`. Restart the proxy after you change the secrets file or a setting. A new `file:` value takes effect without a restart. |
| A host that your sessions call receives `secret:<id>` | Re-enter the credential with the **Use secret references from your self-hosted agent proxy** checkbox selected. |
| `agent_proxy_hook_failed` lines, and requests answered 503 | The request hook failed, and the line's `reason` field says how: `start`, `exit`, `response`, `timeout`, `busy`, `body`, `body_timeout`, `files`, or `canceled`. Run the hook on a sample request as [Test a request hook](/docs/en/self-hosted-agent-proxy-hooks) says. |
| `agent_proxy_hook_missing` at start | The proxy found no `request` file in the hooks folder, or found no folder, and runs without a request hook. Install and read the hook, as [Install a request hook](/docs/en/self-hosted-agent-proxy-hooks) says. Then restart the proxy. |
| `secret config: entry <n> of <m> (ids sorted)` at start | Fix that entry of the secrets file, counting entries in id order, then restart the proxy. |
| CA errors such as `not a CA`, `lacks a subject key identifier`, `omits CertSign`, `the CA's key must be RSA`, or `combined CA PEM` | Follow Replace the serving CA of the Agent Proxy, but use only the two new `interception-ca` files. |
| A runner exits at start with an error about its Agent Proxy URL | Fix the URL that the `spawn-runner` hook or the runner's image passes: it must start with `https://` and omit any user name or password. Also remove `--proxy-authorization-command` and `--proxy-authorization-file`, which can't be combined with an Agent Proxy URL, and meet the [runner requirements](/docs/en/self-hosted-agent-proxy-setup). |
| `Required update to continue:` in a message that names the agent proxy | For runners behind a running proxy, update the proxy, then the runners (section: Update the Agent Proxy or replace its key). For other runners, [follow the update steps](/docs/en/self-hosted-agent-proxy-setup). |
| Sessions stay queued, and the runner's log has a `[runner:error]` line that says to remove `--agent-proxy-url` | Contact your Anthropic account team. |

## Next steps

* [Deploy the Agent Proxy to production](/docs/en/self-hosted-agent-proxy-deploy): runner registration, paths around the proxy, git and GitHub limits, and Kubernetes
* [Set up the self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy-setup): prerequisites, the setup steps, and pointing runners at the proxy
* [Agent Proxy reference](/docs/en/self-hosted-agent-proxy-reference): settings, exit statuses, files, ports, and refused address ranges


Source: https://code.claude.com/docs/en/self-hosted-agent-proxy-reference

# Self-hosted Agent Proxy reference

> Reference for the self-hosted Agent Proxy: settings, files, service setup, ports, and network.

Look up the [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy)'s settings, files, service setup, ports, and network. To set the proxy up, see [Set up the self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy-setup).

## Proxy settings

The following table lists the settings that the Agent Proxy reads from environment variables when it starts:

| Variable | Default | What it sets |
| :- | :- | :- |
| `SELF_HOSTED_AGENT_PROXY_KEY_FILE` | `/etc/agent-proxy/agent-proxy-key`, set by `run` | Path of the Agent Proxy key file |
| `SELF_HOSTED_AGENT_PROXY_CA_FILE` | Required | Path of the PEM file for the interception certificate authority (CA) |
| `SELF_HOSTED_AGENT_PROXY_LISTEN_ADDR` | `:8080` | The listener's `host:port` or `:port` |
| `SELF_HOSTED_AGENT_PROXY_HEALTH_ADDR` | `:8081` | The health listener's `host:port` or `:port`, on another port than the listener |
| `SELF_HOSTED_AGENT_PROXY_TLS_CERT_FILE` | None | Path of the listener certificate |
| `SELF_HOSTED_AGENT_PROXY_TLS_KEY_FILE` | None | Path of the listener certificate's private key |
| `SELF_HOSTED_AGENT_PROXY_TLS_TERMINATED_IN_FRONT` | `false` | `true` when a load balancer or another proxy in front of this one terminates TLS. See TLS terminators in front of a self-hosted Agent Proxy. |
| `SELF_HOSTED_AGENT_PROXY_DISABLE_STRONG_TLS` | `false` | `true` to use the TLS key exchange of earlier proxy releases with hosts and with programs in sessions. See [TLS failures with a new or updated Agent Proxy](/docs/en/self-hosted-agent-proxy-troubleshooting). |
| `SELF_HOSTED_AGENT_PROXY_SECRETS_FILE` | None | Path of the [secrets file](/docs/en/self-hosted-agent-proxy-credentials) |
| `SELF_HOSTED_AGENT_PROXY_ACCEPT_INLINE_SECRETS` | `true` | `false` to refuse the secrets and tokens that Anthropic sends from credentials saved in your organization's settings on claude.ai. See [Refuse secrets from your organization's settings](/docs/en/self-hosted-agent-proxy-credentials). |
| `SELF_HOSTED_AGENT_PROXY_BLOCK_DANGEROUS_CLOUD_CALLS` | None | `all`, or a comma-separated list of `secrets`, `credentials`, `compute`, `storage`, and `read-only`: types of call to refuse, on a best-effort basis, when sessions make them as the proxy's cloud identity. `storage` and `all` can also refuse S3 and Cloud Storage copies made with other credentials. See [Block dangerous cloud calls from the proxy's identity](/docs/en/self-hosted-agent-proxy-credentials). |
| `SELF_HOSTED_AGENT_PROXY_STRIP_HEADERS` | None | Comma-separated names of more request headers to remove before a request is forwarded. A name ending in `*` names a prefix. See [Redact or strip header and query values](/docs/en/self-hosted-agent-proxy-hooks). |
| `SELF_HOSTED_AGENT_PROXY_REDACT_HEADERS` | None | Headers whose values Anthropic's checks get as `redacted-by-agent-proxy`. A rule that blocks requests by comparing a redacted value stops matching. See [Redact or strip header and query values](/docs/en/self-hosted-agent-proxy-hooks). |
| `SELF_HOSTED_AGENT_PROXY_REDACT_QUERY_KEYS` | None | Query parameters whose values Anthropic's checks get as `redacted-by-agent-proxy`, on a [best-effort basis](/docs/en/self-hosted-agent-proxy-hooks). A rule that blocks requests by comparing a redacted value stops matching. See [Redact or strip header and query values](/docs/en/self-hosted-agent-proxy-hooks). |
| `SELF_HOSTED_AGENT_PROXY_EXTRA_ALLOWED_ORG_IDS` | None | Comma-separated IDs of other Anthropic organizations whose API keys programs in sessions can use. See Allow API keys from other organizations through the Agent Proxy. |
| `SELF_HOSTED_AGENT_PROXY_HOOKS_DIR` | None | Absolute path of the [hooks folder](/docs/en/self-hosted-agent-proxy-hooks) |
| `SELF_HOSTED_AGENT_PROXY_HOOK_TIMEOUT_SEC` | `30` | How long one run of the [request hook](/docs/en/self-hosted-agent-proxy-hooks) may take, in whole seconds from 1 to 240 |
| `SELF_HOSTED_AGENT_PROXY_HOOK_MAX_PROCESSES` | `64` | How many runs of the request hook may be in progress at the same time, from 1 to 1024 |
| `SELF_HOSTED_AGENT_PROXY_HOOK_MAX_BODY_BYTES` | 64 MiB | The most bytes of a request's body that the request hook is shown. Set a whole number of bytes. `0` shows every body whole. |
| `SELF_HOSTED_AGENT_PROXY_LOG_LEVEL` | `info` | `info` or `debug`. Use `debug` only while you investigate a problem. |
| `SELF_HOSTED_AGENT_PROXY_LOG_FILE` | None | Absolute path of a file to append log lines to, in place of standard error |
| `GOMEMLIMIT` | None | The memory limit of the proxy's runtime, such as `2GiB` |
| `GOOGLE_APPLICATION_CREDENTIALS` | None | Path of a [credential file](/docs/en/self-hosted-agent-proxy-credentials) for the proxy's Google Cloud identity, in place of the metadata server |
| `AWS_EC2_METADATA_SERVICE_ENDPOINT` | None | On AWS, a moved instance metadata service: an `http://` or `https://` URL whose host is an IP address. A host name is refused. The proxy doesn't send session traffic to this address. |
| `GCE_METADATA_HOST` | `169.254.169.254` | On Google Cloud, the metadata server's IP address, with an optional port. Put an IPv6 address in brackets. A host name is refused, and the proxy doesn't send session traffic to this address. |

The listener needs TLS unless it's on a loopback IP address. With the defaults alone the proxy doesn't start, because `:8080` listens on every interface.

Set up TLS in only one of these ways:

* **TLS at the listener**: set both the `SELF_HOSTED_AGENT_PROXY_TLS_CERT_FILE` and `SELF_HOSTED_AGENT_PROXY_TLS_KEY_FILE` environment variables.
* **TLS in front of the proxy**: behind a TLS terminator (section: TLS terminators in front of a self-hosted Agent Proxy), set the `SELF_HOSTED_AGENT_PROXY_TLS_TERMINATED_IN_FRONT` environment variable to `true`.

Set up the log file, identity headers, and connection limit with these points in mind:

* **The log file**: the proxy doesn't rotate or cap the file that `SELF_HOSTED_AGENT_PROXY_LOG_FILE` names, so rotate it with a tool such as logrotate, using `copytruncate`.
* **Identity headers**: if a sign-in proxy or load balancer in front of the proxy adds headers that identify a user, such as `X-Forwarded-User`, list them in `SELF_HOSTED_AGENT_PROXY_STRIP_HEADERS`.
* **Connections**: the proxy serves at most 1024 connections at once. With `GOMEMLIMIT` set, it serves at most one connection for each 4 MiB of the limit.

### Allow API keys from other organizations through the Agent Proxy

When a program in a session calls the Claude API with another organization's key, the call can fail with a 403. Your Claude Console API keys count as another organization's, because sessions run in your claude.ai organization. The claude.ai setting that [allows API keys from other organizations](/docs/en/cloud-environments) doesn't apply to sessions behind the proxy.

To allow an organization, add its full ID (UUID) to the `SELF_HOSTED_AGENT_PROXY_EXTRA_ALLOWED_ORG_IDS` environment variable (section: Run the Agent Proxy as a service) on every copy of the proxy, then restart the proxy. A Console organization's ID is at [platform.claude.com/settings/organization](https://platform.claude.com/settings/organization).

> [!WARNING]
>
> List only organizations you control, because every session behind the proxy can send data to a listed organization.

[Some calls](/docs/en/self-hosted-agent-proxy-troubleshooting) with a listed organization's key can still fail. If a program needs them, run it outside the session.

### Exit statuses when the Agent Proxy fails to start

When the Agent Proxy fails to start, `claude self-hosted-agent-proxy run` exits with one of these statuses:

* **2**: a missing or invalid setting, or a log file or hooks folder the proxy can't use. The message, such as `invalid setting: SELF_HOSTED_AGENT_PROXY_CA_FILE: required`, names the variable but not its value.
* **78**: a refusal that no restart fixes, such as a missing Agent Proxy key or a mistyped `run` command. When `run` has to download the proxy, an expired or mistyped key or a version no longer supported also exits 78. When the proxy is already downloaded, a refused key shows as [`/readyz` answering 503](/docs/en/self-hosted-agent-proxy-troubleshooting).
* **1**: any other failure, such as a failed download or a CA file the proxy can't load.

## Files a self-hosted Agent Proxy reads

The Agent Proxy reads the files that its settings name and the `file:` paths in its [secrets file](/docs/en/self-hosted-agent-proxy-credentials), so its account must be able to read all of them:

* **Agent Proxy key**: store it in a file only the proxy's account can read. To change it, see [Replace the Agent Proxy key](/docs/en/self-hosted-agent-proxy-troubleshooting).
* **Interception CA**: one PEM file with a CA certificate and its unencrypted RSA private key, of at least 2048 bits. The certificate must be a CA (`basicConstraints=critical,CA:TRUE`), allow certificate signing, and carry a subject key identifier. The proxy uses this CA to sign a certificate for each host a session reaches, so sessions trust this CA's certificate, not its key.
* **Listener certificate and key**: PEM files. The certificate is signed by the serving CA, allows `serverAuth`, and contains each address that runners connect to in its subject alternative names, as a `DNS:` or `IP:` entry. The serving CA's certificate is a CA (`basicConstraints=critical,CA:TRUE`) that allows certificate signing. Not needed when the listener is on a loopback IP address, or behind a TLS terminator (section: TLS terminators in front of a self-hosted Agent Proxy).
* **Secrets file**: optional. See [Secret references](/docs/en/self-hosted-agent-proxy-credentials).

When Claude Code downloads the proxy, it prints the license and beta notices, to the log when the proxy runs as a service. After the first download, `LICENSE.txt` and `THIRD_PARTY_NOTICES.txt` are beside the downloaded proxy in `claude-agent-proxy/versions/<version>/`. That folder is under the proxy account's `$XDG_DATA_HOME`, which is `~/.local/share` by default.

### Certificates the Agent Proxy trusts

To trust a host with a private CA, add that CA's certificate to the trust store of the proxy's machine, then [restart the proxy](/docs/en/self-hosted-agent-proxy-deploy). The proxy verifies the Anthropic API and the hosts that your sessions call with the machine's trusted certificates, and also honors `SSL_CERT_FILE` and `SSL_CERT_DIR`. A minimal container image must include CA certificates. For a pod, add the private CA to the image's trust store.

## Run the Agent Proxy as a service

To change an Agent Proxy setting, edit its environment variable, then restart the proxy. If the proxy stays down [longer than a runner's lease](/docs/en/self-hosted-agent-proxy-deploy), the runner can exit and interrupt its sessions.

Edit the variable on a VM or in Kubernetes:

* **On a VM**: run `sudo systemctl edit agent-proxy`, set the variable's whole value in an `Environment=` line under a `[Service]` line, and restart the proxy. That line overrides the same variable in the service file. If an `EnvironmentFile=` file sets the variable, edit it there, because that file overrides every `Environment=` line.
  * **Edits to the service file itself**: run `sudo systemctl daemon-reload` before the restart.
* **In Kubernetes**: edit the pod spec's `env` field, roll out the changed pod spec, and [wait for the rollout](/docs/en/self-hosted-agent-proxy-deploy).

If a corporate egress proxy URL contains a password, put it in an `EnvironmentFile=` that only root can read, or read it from a Secret with `secretKeyRef`.

Keep the restart, stop, and out-of-memory lines in the [example unit](/docs/en/self-hosted-agent-proxy-setup). Add lines with `sudo systemctl edit agent-proxy` when you need a request hook or a port below 1024:

* **A request hook**: add `Environment=SELF_HOSTED_AGENT_PROXY_HOOKS_DIR=/etc/agent-proxy/hooks`, and raise `TimeoutStopSec` to the request hook's timeout plus 15 seconds when that total is more than 30 seconds.
* **A port below 1024**: add `AmbientCapabilities=CAP_NET_BIND_SERVICE`. The proxy doesn't need root.

### TLS terminators in front of a self-hosted Agent Proxy

If you set `SELF_HOSTED_AGENT_PROXY_TLS_TERMINATED_IN_FRONT=true`, runners' and sessions' credentials, the secret a runner starts with included, cross the hop from the terminator to the listener in plain HTTP. Keep that hop on loopback, or on a private network that only the terminator can reach.

Behind a terminator, change the proxy's settings and the certificates you use:

* **Proxy settings**: the proxy has no certificate or key of its own. Leave `SELF_HOSTED_AGENT_PROXY_TLS_CERT_FILE` and `SELF_HOSTED_AGENT_PROXY_TLS_KEY_FILE` out of its unit or pod spec, or the proxy refuses to start.
* **Certificates**: wherever a step checks or installs `tls.crt` or `serving-ca.crt`, use the terminator's certificate and the CA that signs it. The certificate still names the host that runners use, and the interception CA is unchanged. If the terminator's CA is public, runners need nothing extra in their system CA bundle for it.

## Ports, health checks, and network

A self-hosted Agent Proxy has two listeners:

* **Listener** (`SELF_HOSTED_AGENT_PROXY_LISTEN_ADDR`): runners and sessions connect here, as to an HTTPS proxy.
* **Health listener** (`SELF_HOSTED_AGENT_PROXY_HEALTH_ADDR`): plain HTTP, best kept on `127.0.0.1`, or reachable only from your monitoring, probes, and load balancer health checks. `GET /healthz` answers 200 while the process runs, and `GET /readyz` answers 200 once Anthropic has accepted a heartbeat.

If you run several copies of the proxy behind a load balancer, have the load balancer take out a copy whose `/readyz` answers 503. If you run one copy, keep it in, because it keeps taking connections until shutdown.

On `SIGTERM`, `SIGINT`, or `SIGHUP`, the proxy lets requests in flight finish for up to 15 seconds, and exits within about 25 seconds. With a request hook installed, it waits up to the hook's timeout plus 5 seconds instead, when that is longer.

### Plan the Agent Proxy's network

Set the rules in [Network access for each machine](/docs/en/self-hosted-agent-proxy-setup), with these points in mind:

* **Inbound**: allow the listener, or the TLS terminator in front of it, only from your [runners](/docs/en/self-hosted-environments), and block all other clients.
* **Outbound**: leave it open, and let your [Claude Tag bundles](https://claude.com/docs/claude-tag/concepts/glossary#bundle) decide which hosts sessions reach beyond Anthropic hosts allowed by default.
* **Ranges sessions don't need**: the proxy connects to private address ranges (section: Cloud services and refused address ranges), so block new connections to ranges such as a cluster's control plane, admin and production networks, and your runners' network. If your cloud or platform's metadata address isn't link-local, block it too, unless the proxy's cloud identity needs it. Keep the proxy's outbound paths and its cloud credentials endpoint reachable. In your bundles, also [check broad domains](/docs/en/self-hosted-agent-proxy-setup).
* **A corporate egress proxy**: give the proxy's machine a direct route to the hosts that your sessions call and to the Anthropic API. The proxy connects directly and ignores `HTTPS_PROXY` and `NO_PROXY` when it makes OAuth 2.0 token requests or forwards traffic, including Anthropic API calls from runners and sessions. Token requests with a Google Cloud service account key from a [secret reference](/docs/en/self-hosted-agent-proxy-credentials) also connect directly.

  The proxy's own HTTPS calls to the Anthropic API, to AWS, and to Google Cloud for its [cloud identity](/docs/en/self-hosted-agent-proxy-credentials) and Secret Manager follow `HTTPS_PROXY` and `NO_PROXY`. [GitHub traffic that the proxy relays](/docs/en/self-hosted-agent-proxy-data) follows them too.

## Cloud services and refused address ranges

If the proxy uses its cloud identity, a secret manager, OAuth 2.0 client credentials, or JWT bearer credentials, also allow outbound access to the services it calls for them. These include AWS STS and Secrets Manager, Google Cloud's token hosts and `secretmanager.googleapis.com`, and each OAuth credential's token URL. For a Google Cloud service account key from a [secret reference](/docs/en/self-hosted-agent-proxy-credentials), allow `oauth2.googleapis.com`.

The proxy refuses to send session requests to loopback addresses on its machine, to link-local and known cloud metadata addresses, and to other special-purpose ranges. These include `198.18.0.0/15` and the IPv6 ranges that embed an IPv4 address: NAT64, 6to4, and Teredo. It does connect to private address ranges, so sessions can call hosts inside your network.

## Anthropic hosts allowed by default

By default, a session behind a self-hosted Agent Proxy can reach some Anthropic hosts that no [Claude Tag bundle](https://claude.com/docs/claude-tag/concepts/glossary#bundle) allows, depending on your organization and the kind of session. The proxy forwards requests to these hosts without adding a credential.

The default includes these hosts:

* **`*.frame.claudeusercontent.com`**: the [Artifact](/docs/en/artifacts) host, which also serves pages that people outside your organization publish
* **`code.claude.com`**: the Claude Code documentation
* **`claude.com/docs`, `claude.com/blog`, and `claude.com/resources/articles`**: `GET` and `HEAD` requests over HTTPS

By default, requests to the Artifact host and `code.claude.com` aren't limited to `GET` and `HEAD` and can carry a body. If you limit a listed host's methods or paths with a [domain entry](https://claude.com/docs/claude-tag/admins/add-connections#add-a-domain) in a bundle, sessions the bundle applies to get only what your bundles allow for that host.

You can block requests to hosts allowed by default in the following ways:

* **Block a host in a bundle**: add the host to a bundle as a blocked domain. The block overrides the default in sessions that the bundle applies to. If another bundle allows the same host, check [which entry takes precedence](https://claude.com/docs/claude-tag/admins/attach-to-scope#allowed-and-blocked-domains). If you block `claude.com` with no path pattern, you block every path on it.

  Sessions outside Slack that use a person's own claude.ai account, such as claude.ai/code sessions or [cloud scheduled tasks](/docs/en/routines), get the block when the bundle's [**Everywhere** switch](/docs/en/self-hosted-agent-proxy) is on.

* **Use a request hook**: to block these hosts in sessions with or without a bundle, write a [request hook](/docs/en/self-hosted-agent-proxy-hooks) and check [how it matches hosts](/docs/en/self-hosted-agent-proxy-hooks).

Blocking the Artifact host doesn't turn off the Artifact tool. To turn off the tool, set the [`CLAUDE_CODE_DISABLE_ARTIFACT`](/docs/en/self-hosted-environments-reference) environment variable to `1` on the runner.

## Block a host for WebFetch and shell commands

To keep sessions from reaching a host, keep runners under the [runner egress rule](/docs/en/self-hosted-agent-proxy-setup) and block the host at the proxy. Use a [request hook](/docs/en/self-hosted-agent-proxy-hooks), or make sure no bundle or [directly added connector or domain](/docs/en/self-hosted-agent-proxy) allows the host, including through a wildcard. Sessions reach some hosts without a bundle, such as Anthropic hosts allowed by default. For GitHub, check the [limits of blocking its hosts](/docs/en/self-hosted-agent-proxy-deploy).

If you list a host only in `deniedDomains` in Claude Code's [sandbox settings](/docs/en/settings-reference), Claude's [WebFetch tool](/docs/en/tools-reference) can still reach it when the proxy allows it. The sandbox lists apply to sandboxed shell commands. The proxy adds a host's credential to WebFetch requests too. To turn WebFetch off, add `WebFetch` to `permissions.deny` in the [managed settings that reach your sessions](/docs/en/managed-settings).

## Next steps

* [Set up the self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy-setup): prerequisites, the setup steps, and pointing runners at the proxy
* [Self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy): how requests flow through the proxy, where credentials come from, and its main limits
* [What the self-hosted Agent Proxy sends to Anthropic](/docs/en/self-hosted-agent-proxy-data): data flow, request checks, API calls, and GitHub traffic
* [Deploy self-hosted environments to production](/docs/en/self-hosted-environments-deploy): hardening, egress, and git for the runner fleet
