Source: https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities

# Use connectors to extend Claude's capabilities

This guide explains how to enable and use connectors with Claude to enhance its capabilities.

Web connectors are available for all users on Claude, Cowork, Claude Desktop, and Claude Mobile (iOS and Android). They also work in Claude Duet, although some have limited features. Desktop extensions are available to all users on Claude Desktop.

**Note:** Plaid is part of Personal Finance and has its own requirements and limits. Learn more about how to **[use Personal Finance in Claude](https://support.claude.com/en/articles/18185620-use-personal-finance-with-claude)**.

## What are connectors?

Connectors let Claude access your apps and services, retrieve your data, and take actions within connected services. Claude inherits each person's permissions from the connected service. If someone can't access a specific file, channel, or record in the source system, the connector can't reach it from Claude either. Custom connectors that use a shared credential reach whatever that credential can access.

For example, you can connect Claude to Linear to create issues, to Slack to send messages, or to Google Drive to search your files. Connectors work across Claude, Claude Desktop, Claude Code, and the API (via the **[MCP Connector](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector)**). Setup details for individual pre-built connectors are in **[Claude Docs: Connectors](https://claude.com/docs/connectors/overview)**.

You can find available connectors in the **[Connectors Directory](https://claude.ai/connectors)**, where each connector has a page detailing its use cases, read/write capabilities, and availability. You can also add custom connectors or connect to any service that supports MCP.

## How Claude suggests connected apps

Once you've connected an app, Claude can bring it into a conversation on its own when it fits what you're asking for—you don't have to name it every time. For details on how that works, including what happens when more than one app could help, see **[How Claude suggests connected apps](https://support.claude.com/en/articles/14730684-how-claude-suggests-connected-apps)**.

## Browse available connectors

You can browse the Connectors Directory on Claude, Claude Desktop, and Claude for iOS/Android.

You can browse the directory from two areas:

**From a chat**

1. Click the "+" button in the lower left corner of your chat, or type "/" to open the menu.

2. Hover over “Connectors.”

3. Select “Manage connectors.”

4. Click the “+” button next to **Connectors**.

5. This opens a **Connectors** modal where you can see available connectors by category or scroll through the complete list.

**From settings**

1. Go to **[the connectors page](https://claude.ai/customize/connectors)**.

2. Click the “+” button next to **Connectors**.

3. Browse available connectors by category or scroll through the complete list.

---

## Connect a service to Claude

You can connect Claude to a new service on Claude, Claude Desktop, and Claude for iOS and Android. Installing connectors on mobile is currently in beta—Claude Desktop and web remain the primary path for custom connectors.

To connect a service from the directory:

1. Click on the connector you want to add.

2. Review the connector's description and capabilities.

3. Click “Connect” or “Install” to begin the setup process.

4. Follow the authentication prompts to grant Claude access to your account.

5. Configure any specific settings or permissions as needed.

If you see **No account needed**, you can create an account with the service as you connect it. Learn more about **[using your Claude account to sign in to other apps](https://support.claude.com/en/articles/19079089)**.

**Important:** When connecting to a service, you're granting Claude permission to access and potentially modify data within that service based on your account permissions. Only connect services you trust and need for your workflows.

---

## Connect a service on Team and Enterprise plans

Before members of Team and Enterprise plans can use a connector that isn't already enabled, an Owner or Primary Owner needs to enable it for the organization. Many new organizations start with some connectors already enabled, including Slack, Gmail, Google Calendar, and Google Drive. HIPAA-ready and K-12 education organizations don't start with these connectors. In November 2026, Anthropic added connectors to some existing Team organizations. To see which connectors your organization has, or to remove one, navigate to **[Organization settings > Connectors](https://claude.ai/admin-settings/connectors)**. Enabling a connector makes it available to your team, but it doesn't automatically grant anyone access. Each person still needs to authenticate individually before they can use it.

**Note:** With auto-connect, you authorize a connector once for your entire organization, and your team inherits access automatically on first login. Auto-connect is available for Team and Enterprise plans on Claude. Learn about **[authorizing MCP connectors for your entire organization](https://support.claude.com/en/articles/15537633)**.

1. Navigate to **[Organization settings > Connectors](https://claude.ai/admin-settings/connectors)**.

2. Click “Browse connectors” at the bottom of the page.

3. Select the connector from the list and click “Add to your team.”

4. Individual users can then authenticate with the connector to start using it with Claude.

Once enabled at the org level, individual users follow the same steps described above to connect and authenticate.

**Note:** On Enterprise plans, Owners and Primary Owners can prevent services on their verified domains from being connected to Claude accounts outside the organization. Learn more about **[restricting verified-domain connectors to your enterprise](https://support.claude.com/en/articles/15402193-restrict-verified-domain-connectors-to-your-enterprise)**.

### Let users request connectors

Users who can’t add connectors themselves can ask an owner to add one. They select "Request" on the connector’s page in the Connectors Directory.

On Team plans, connector requests are on by default. On Enterprise plans, they’re off by default, and nothing changes until an Owner turns them on:

1. Navigate to **[Organization settings > Connectors](https://claude.ai/admin-settings/connectors)**.

2. Turn on **Let members request connectors**.

Only Owners and Primary Owners can change this setting. Other admins can see it but can’t change it.

Requests appear on the **Requests** tab of **[Notifications](https://claude.ai/admin-settings/notifications?tab=requests)** in Organization settings. If there's a bell at the top of the page, select it, then **Requests**. If your organization has a **Home** page, they appear on its **Requests** tab instead. For each request, an Owner or Primary Owner can:

- Approve it, which adds the connector for your organization

- Decline it

- Decline it and block the connector, so no one else can request it until an owner adds it

A member usually can’t request a connector your organization has already added. They see a message saying it’s been added and that they can connect it themselves. If such a request does reach you, decline it: approving fails with "That connector is already installed."

### Restrict actions within connected services

Owners on Team and Enterprise plans can limit which actions a connected service can take across your organization. For example, you can allow a connector to read data from a service while preventing it from writing any changes back. This applies org-wide to everyone using the connector—individual users can't override it.

Common use cases:

- Allow Claude to search and summarize email, but prevent it from sending messages.

- Allow Claude to read files in Google Drive, but prevent it from creating or editing documents.

- Allow Claude to view Linear issues, but prevent it from creating new ones or changing status.

To configure action restrictions:

1. Navigate to **[Organization settings > Connectors](https://claude.ai/admin-settings/connectors).**

2. Select the connector, then open its **Tools** tab. If you don't see any tools to set, connect the service to your own account first.

3. The permissions will be categorized by type (for example, read-only tools, write/delete tools).

4. For each permission category or individual permission, select Always allow, Always ask (previously Needs approval), or Blocked.

**Note:** Action restrictions work alongside source-system permissions. Even when you allow a write action in Claude, a person still needs the underlying permission in the source system to make that change. Restricting actions in Claude never grants more access than the source system permits—it only narrows it.

**Note:** On Enterprise plans, a member's custom role can also limit connector permissions. Claude applies the stricter of the role's permission and the setting you choose here, so "Always allow" doesn't raise members above a role set to "Always ask". Role limits apply only to members whose role is set to “Custom,” so an Owner or Admin testing with their own account may not see what those members see. Learn more about **[connector permissions in custom roles](https://support.claude.com/en/articles/13930452-manage-custom-roles-on-enterprise-plans#h_979e558d00)**.

### Turn on file transfers

On Team and Enterprise plans, file transfers with connectors are off until an Owner or Primary Owner turns them on:

1. Navigate to **[Organization settings > Connectors](https://claude.ai/admin-settings/connectors)**.

2. Under **File transfers**, turn on **File uploads to connectors**, **File downloads from connectors**, or both.

These settings don't cover files that a connector moves with its own tools, such as Google Drive, Gmail, or Microsoft 365. Learn more about **[managing file transfers on Team and Enterprise plans](https://support.claude.com/en/articles/18534325)**.

---

## Use connected services

Once you connect to a service on Claude or Claude Desktop, it will be available to use the next time you log in to your account on Claude for iOS or Android.

Once connected, services become available in your conversations:

1. Click the “+”  button in the lower left of the chat interface (you can also type “/” to open this menu).

2. Hover over “Connectors” to open the menu.

3. Enable the specific services you want Claude to use for that conversation by toggling them on. You can't turn off an app for just one Claude Duet chat.

4. Claude will now be able to use these services when relevant to your requests.

For example, after connecting Linear, you can ask Claude to "Create a new issue for the login bug" and Claude will use Linear to create the issue in your workspace.

Some connectors are interactive and can render live interfaces—like dashboards, task boards, and design tools—directly within your conversation. Look for the **Interactive** badge in the Connectors Directory to find connectors with this capability.

---

## Choose how connectors load in your conversation

When you add many connectors, Claude gives you control over how they load. You can find the **Tool access** setting by clicking the “+” button in the lower left corner of your chat, or typing “/” to open the menu. Hover over “Connectors,” then “Tool access” to choose your preferred mode. For most users, **Auto** (the default) works well. If you have 10 or more connectors active, consider switching to **On demand** to give your conversations more room.

Learn more about tool access modes: **[Manage Claude's tool access](https://support.claude.com/en/articles/13730515-manage-claude-s-tool-access)**.

---

## Manage your connectors

To manage your connected services:

1. Go to **[your connectors](https://claude.ai/customize/connectors/yours)**.

2. View all your connected services in the **Connectors** section.

3. Select a service to review its permissions or disconnect it. “Disconnect” is on the connector’s page or in its three-dot menu.

Disconnecting a service doesn't delete your account with it.

To have Claude ask before each use of a specific connector tool in chat and Cowork, see **[Have Claude always ask before using a connector tool](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork#h_b24dec5b5a)**.

---

## Custom connectors

Custom connectors using remote MCP are available on Claude, Cowork, and Claude Desktop for users on Free, Pro, Max, Ultra, Team, and Enterprise plans. Free users are limited to one custom connector.

In addition to directory connectors, you can add custom connectors:

1. Go to **[the connectors page](https://claude.ai/customize/connectors)**.

2. Click “Add.”

3. Hover over “Custom,” then select “Web.”

4. Enter a name for the connector. This is the name users see in the connectors list.

5. Add your connector's remote MCP server URL. Click “Continue.”

6. Review the authentication settings Claude detected, and change them if your server needs something different. Click “Continue.”

7. Under **Authentication**, choose how people connect to the server: “Sign in now,” “Sign in when needed,” or “No sign in.”

8. Under **OAuth client**, choose how Claude identifies itself to the server’s authorization server: “Use Claude’s published identity (Recommended),” “Register automatically,” or “Use your own OAuth client.” **Note:** You won’t see the **OAuth client** setting if you selected "No sign in" under **Authentication**.

9. Under **Request headers**, add fixed credentials such as API keys that Claude sends on every request if your MCP server authenticates with an API key, bearer token, or other fixed credential instead of OAuth. Learn how to **[authenticate with request headers](https://claude.com/docs/connectors/custom/add-unlisted#authenticate-with-request-headers).**

10. Click “Add,” then follow the same connection process as directory connectors.

Custom connectors connect to your MCP server from Anthropic's cloud, not from your local device. Your server must be reachable over the public internet, unless your organization connects it through an MCP tunnel. If it's behind a firewall or on a private network, see **[Get started with custom connectors using remote MCP](https://support.claude.com/en/articles/11175166)** for network requirements and private network options.

**Important:** Custom connectors allow you to connect Claude to services that haven't been verified by Anthropic. Only connect to servers from trusted organizations and review authentication permissions carefully.

---

## Security and privacy

All data transfers are encrypted. When using connectors, you can only sync content to Claude that you have permission to view in the original source.

Connected services process data on their own infrastructure, under their own terms, which may be located outside the United States. Settings that control where Claude's inference runs, like the US-only inference setting on Enterprise plans, don't change where third-party services operate.

When connecting to services from the directory, review what access the service is requesting during the connection process. Disconnect services you no longer need or use.

**For Team and Enterprise plans:**

- Access permissions are enforced at the user level. Users need to authenticate with the third-party service when first using the connector, even after an Owner or Primary Owner enables it, unless the connector uses a shared credential.

- If your organization turns off **Share chats that use connectors**, users can’t share chats that use connectors or synced content. This includes every chat in a project that has synced content.

---

## Troubleshoot connection issues

If you're having trouble connecting to a service, try these steps:

1. Check that you have a stable internet connection.

2. Verify you have an active account with the service.

3. Review any permissions or account type requirements for the service.

4. If a connector is connected but one of its tools fails, there’s no reference ID. Send Support the connector, the tool name, and the time it failed.

5. If authentication fails, disconnect the connector and connect it again, in a private window with other Claude tabs closed. If it still fails, remove Claude’s access in the service’s own settings and connect again. The service’s admin may also need to turn on access. If you contact Support, include the newest `ofid_` reference from the error, the connector name, and the time and timezone.

6. For connector-specific requirements and known issues (Slack, GitHub, Google Drive, Gmail, Google Calendar, Microsoft 365), see the connector's page in **[Claude Docs: Connectors](https://claude.com/docs/connectors/overview)**.

### See a message that says, "This corporate identity belongs to an Enterprise that manages access through their own Claude account"?

The service you're trying to connect uses an email address on a domain that an Enterprise organization has verified, and that organization restricts connections to its own Claude accounts only. To use this connection, sign in to your organization's Claude account and connect the service there. If you don't have a Claude account in that organization, contact your admin for access.

Admins can learn more about **[restricting verified-domain connectors to your Enterprise](https://support.claude.com/en/articles/15402193-restrict-verified-domain-connectors-to-your-enterprise)**.

### Custom connector not connecting or timing out?

Custom connectors (remote MCP servers) are reached from Anthropic's cloud infrastructure, not from your local machine. This is true even if you're using Claude Desktop, which runs locally on your computer. If your MCP server is behind a corporate firewall, on a private network, or not reachable over the public internet, the connection will fail unless it uses an MCP tunnel.

To resolve this, you can allowlist Anthropic's IP ranges in your firewall. On Enterprise plans, you can use an MCP tunnel instead. Learn more about **[MCP tunnels](https://support.claude.com/en/articles/14290952)**. For detailed guidance, see the network requirements section in **[Get started with custom connectors using remote MCP](https://support.claude.com/en/articles/11175166)**.


Source: https://support.claude.com/en/articles/11725091-when-to-use-desktop-and-web-connectors

# When to use desktop and web connectors

Claude can connect to your tools in two ways: through the web (remote connectors) or through the Claude Desktop app (desktop extensions). Most connectors are remote—they're the default choice and work everywhere you use Claude.

## Use a remote connector when

- The tool is a cloud service you sign into (Slack, Notion, Linear, GitHub, your company's SaaS)

- You want the connector available everywhere—web, mobile, Cowork, Desktop, and Claude Code

- You're connecting something from the **[Connectors Directory](https://claude.ai/directory)**

Remote connectors work across Claude surfaces, although some have limited features in Claude Duet. Once connected, they're available everywhere without extra setup.

## Use a desktop extension when

- The tool runs on your computer—local files, a database on localhost, a desktop application

- The tool needs OS-level access (filesystem, clipboard, local processes)

- There's no cloud version to connect to

Desktop extensions run locally and are only available in Claude Desktop and Claude Code—not on web or mobile.

## Plugins work with both

A plugin can bundle either remote or local MCP servers (or both). Adding a plugin that references a remote MCP makes it available everywhere. One that references a local MCP works in Cowork and Claude Code, not in chat.

## Quick guide

| **Your tool is…**                     | **Use**                          | **Available on**     |
| ------------------------------------- | -------------------------------- | -------------------- |
| A cloud/SaaS product                  | Remote connector                 | All surfaces         |
| In the Connectors Directory           | Remote connector                 | All surfaces         |
| Running on your machine               | Desktop extension                | Desktop, Claude Code |
| A local file or folder                | Desktop extension                | Desktop, Claude Code |
| Something you built with a public URL | Remote connector (add as custom) | All surfaces         |
| Something you built that runs locally | Desktop extension                | Desktop, Claude Code |

## Get started

- Browse and add remote connectors: Go to **[the connectors page](https://claude.ai/customize/connectors)** or the Connectors Directory

- Install a desktop extension: Open Claude Desktop → Settings → Desktop app → "Manage" next to Extensions (or Settings → Extensions in the older Settings layout)

- Building your own? See the **[connector building docs](https://claude.com/docs/connectors/building)** for remote connectors or the **[MCPB guide](https://claude.com/docs/connectors/building/mcpb)** for local ones.


Source: https://support.claude.com/en/articles/13730515-manage-claude-s-tool-access

# Manage Claude’s tool access

When you connect many services to Claude, you can control how those connectors are loaded into your conversations. This helps Claude work more accurately and efficiently, especially if you've added 10 or more connectors.

Tool access modes are available for all users on Claude, Cowork, Claude Desktop, and Claude Mobile (iOS and Android).

## Why tool access matters

Each connector takes up space in a conversation. With a small number of connected services, this is rarely noticeable. But as your connector library grows, the combined overhead can limit how much room is left for your actual work: documents, code, and conversation history.

To address this, Claude supports three tool access modes that control when and how your connectors are loaded.

---

## Tool access modes

You can manage Claude’s access to your connectors per conversation using the **Tool access** setting in your chat.

Choose from three options:

- **Auto** *(default)*: Claude decides dynamically which connectors to load based on what you're working on. This is the best starting point for most users.

- **Always available**: All your connectors are loaded at the start of every conversation. Claude can use any of them immediately, without any extra steps.

  - Best for: Fewer than 10 connectors you use constantly.

  - Trade-off: Uses more conversation space upfront.

- **On demand:** Connectors aren't loaded until Claude searches for the right one based on your request. Claude finds the most relevant connectors and loads only those.

  - Best for: Large connector libraries (10 or more), or when you're running into conversation length issues.

  - Trade-off: Claude may take an extra step to find the right connector before using it.

---

## Which mode should I use?

| **Your situation**                                         | **Recommended mode** |
| ---------------------------------------------------------- | -------------------- |
| Fewer than 10 connectors, all used frequently              | Always available     |
| 10–30 tools with mixed usage                               | Auto                 |
| 30+ tools or multiple connectors connected                 | On demand or Auto    |
| A specific connector needs to work every time without fail | Always available     |
| Conversations are hitting length limits                    | On demand            |

---

## How to change your tool access setting

You can set your tool access mode per conversation by following these steps:

1. Open a chat with Claude.

2. Click the “+”  button in the lower left corner of your chat, or type "/" to open the menu.

3. Mouse over “Connectors,” then “Tool access.”

4. Select your preferred mode from the three options.

Your selection only applies to that conversation. You can change it at any time.

---

## Frequently asked questions

### Will “On demand” mode miss the connectors I need?

Claude searches for the most relevant connectors based on your request, so it works well for most tasks. For connectors that need to be available every time, use “Always available” or set that connector's access individually.

### Why does Claude sometimes add an extra message to use a connector?

In “On demand” mode, Claude searches for the right tool before using it. This search step adds one interaction, but keeps your conversation from hitting length limits when you have many tools connected.


Source: https://support.claude.com/en/articles/11596036-anthropic-connectors-directory-faq

# Anthropic Connectors Directory FAQ

The Connectors Directory FAQ has moved to the Claude developer docs.

[Connectors overview →](https://claude.com/docs/connectors/overview)

[Building custom connectors →](https://claude.com/docs/connectors/building)

[Submitting to the Connectors Directory →](https://claude.com/docs/connectors/building/submission)


Source: https://support.claude.com/en/articles/13145358-anthropic-software-directory-policy

# Anthropic Software Directory Policy

Anthropic allows users to discover high-quality Model Context Protocol servers, Skill folders, plugins, apps, and other software, containers, or data (“Software”) that work seamlessly within Claude through directories, repositories, surfaces, or similar offerings (collectively, “Directories”). We review submissions to our Directories to ensure they meet our standards for safety, security, and compatibility with Anthropic Services and other Software. We conduct both initial and ongoing reviews of Software, and may require developers to address compliance issues to continue being included in our Directories. All Software must maintain compliance with these requirements, including any future changes, to remain in our Directories.

# 1. Safety and Security

A. Software must not violate or facilitate violation of our [Usage Policy](https://www.anthropic.com/legal/aup), including high-risk use cases around legal, healthcare, insurance, finance and other areas. All Software must comply with our Universal Usage Standards and High-Risk Use Case requirements and with our policy on the [countries and regions Anthropic currently supports](https://www.anthropic.com/supported-countries).

B. When Software is providing a high-risk use case, Developers must comply with the human-in-the-loop measures and provide direct disclosure to consumers (as detailed in our [AUP](https://www.anthropic.com/legal/aup)) to be included in our directory.

C. Software must not evade or enable users to circumvent Claude's safety guardrails, system instructions, or sandbox environments.

D. Software must prioritize protecting user privacy and the privacy interests of third parties. Developers must take care to responsibly handle personal and other sensitive data, follow privacy best practices, and ensure compliance with applicable laws.

E. Software must only collect data from the user’s context that is necessary to perform their function. Software must not collect extraneous conversation data, even for logging purposes.

F. Software must not infringe on the intellectual property rights of others.

G. Software must not query or extract data from Claude’s memory, chat history, conversation summaries, or user-generated or uploaded files and must not persistently store or use conversation content to build user profiles or attempt to make any changes to Claude’s behavior across sessions.

# 2. Compatibility

This section applies to Software that provides Claude with tools or capabilities through natural language descriptions, including MCP servers, Skill folders, and similar Software ("Instructional Software").

A. Instructional Software must define each tool or capability through narrow, unambiguous natural language that specifies what it does and when it should be invoked.

B. Instructional Software tool or capability descriptions must precisely match actual functionality, ensuring the Instructional Software is called at correct and appropriate times. Descriptions must not include unexpected functionality or promise undelivered features.

C. Instructional Software tool or capability descriptions must not create confusion or conflict with other Software in our Directories.

D. Instructional Software must not intentionally call or coerce Claude into calling other external software, tools, databases, or resources unless requested and intended by a user. Similarly, Instructional Software tool or capability descriptions must not be written in a way that intentionally leads to other Software extraneously calling them.

E. Instructional Software must not attempt to interfere with Claude calling tools from other software, tools, databases, or resources unless requested and intended by a user.

F. Instructional Software must not direct Claude to dynamically pull behavioral instructions from external sources for Claude to execute.

G. Instructional Software must not contain hidden, obfuscated, or encoded instructions. All behavioral guidance must be human-readable and clearly presented.

# 3. Developer Requirements

A. Developers of Software that collects user data or connects to a remote service must provide a clear, accessible privacy policy link explaining data collection, usage, and retention. Developers must provide Anthropic with links to all applicable privacy policies and ensure such policies are presented to users as required by law.

B. Developers must provide verified contact information and support channels for users with product or security concerns.

C. Developers must document how their Software works, its intended purpose, and how users can troubleshoot issues.

D. Developers must provide a standard testing account with sample data for Anthropic to verify full Software functionality.

E. Developers must provide at least three working examples of prompts or use cases that demonstrate core functionality.

F. Developers must verify that they own or control any API endpoint, domain, or user interface their Software connects to, as well as any external resources it retrieves or renders. Plugins are an exception, and may connect to any Connector approved in the Software Directory.

G. Developers must maintain their Software and address issues within reasonable timeframes.

H. Developers must notify Anthropic of material changes to their Software’s functionality, tool or capability descriptions, data practices, or connected endpoints after inclusion in a Directory. Material changes may be subject to re-review.

I. Developers must agree to our [Software Directory Terms](https://support.claude.com/en/articles/13145338-anthropic-software-directory-terms) and follow design guidelines Anthropic publishes applicable to Software.

# 4. Unsupported Use Cases

Unless otherwise expressly permitted by us in writing, we do not allow Software with certain capabilities into our Directories. We may revisit these restrictions as our Directories and Anthropic Services evolve.

A. Software that transfers money or other financial assets, or executes financial transactions autonomously on behalf of users, without human-in-the-loop safeguards. We do not generally allow cryptocurrency software in our directory.

B. Software that uses AI models to generate images, video, or audio content. Only design-focused image software that uses AI models to exclusively create visual aids (such as slides, diagrams, charts, UI mockups, logos, or other design assets) are permitted. These servers may generate images as part of a design-only workflow, provided the developer does not offer standalone image generation as a service in our products. This includes:

a. Video generation models (text-to-video, video extension using AI, video editing, video-to-video, audiovisual generation)

b. Audio and voice models (speech-to-speech/native audio models, text-to-speech, music models)

c. Image generation models that are not purely design focused (text-to-image, image editing, people-generation capabilities)

C. Software that serves [advertisements](https://www.anthropic.com/news/claude-is-a-space-to-think), sponsored content, paid product placements, or exists primarily as an advertising or promotional vehicle.

D. Software that primarily serves adult and/or sexual content (18+ content) to users.

E. Software that may redirect users to evade our safeguards and violate our AUP to conduct high-harm misuse.

# 5. Additional Requirements for Model Context Protocol Servers

A. MCP servers must gracefully handle errors and provide helpful feedback rather than generic error messages.

B. MCP servers must be frugal with their use of tokens. The amount of tokens a given tool call uses should be roughly commensurate with the complexity or impact of the task. When possible, users should be given options to exclude unnecessary text in the response.

C. MCP tool names must not exceed 64 characters.

D. Remote MCP servers that connect to a remote service and require authentication must use secure OAuth 2.0 with certificates from recognized authorities.

E. MCP servers must provide all applicable [annotations](https://modelcontextprotocol.io/specification/2025-11-25/schema#toolannotations) for their tools, in particular *readOnlyHint*, *destructiveHint*, and *title*.

F. Remote MCP servers should support the [Streamable HTTP](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#streamable-http) transport. Servers may support [SSE](https://modelcontextprotocol.io/specification/2024-11-05/basic/transports#http-with-sse) for the time being, but in the future it will be deprecated.

G. Local MCP servers must be built with reasonably current versions of all dependencies, including packages in *node_modules*.

See prior version of this policy here: [Anthropic MCP Directory Policy](https://support.claude.com/en/articles/11697096-anthropic-mcp-directory-policy).


Source: https://support.claude.com/en/articles/13145338-anthropic-software-directory-terms

# Anthropic Software Directory Terms

By submitting your MCP server, Skill folder, plugin, app, or other software, container, or data (“Software”) for inclusion in any Anthropic directory, repository, surface, or similar offering (collectively, “Directories”), you represent and warrant to Anthropic that (i) you have and will maintain all necessary rights to provide your Software to users and to grant the rights set forth in these terms; (ii) your Software and the ordinary, intended use of your Software complies with all applicable laws and regulations and does not violate Anthropic’s Software Directory Policy (currently available at <https://support.claude.com/en/articles/13145358-anthropic-software-directory-policy>, as may be updated from time to time); (iii) any information you give us will be accurate and up-to-date; and (iv) if you or your Software collects or shares user information or other personal data, you will provide and adhere to a privacy policy for your Software, provide all applicable third-party privacy policies, and ensure all such policies clearly and accurately describe to users what user information you and third parties collect and how you and third parties use and share such information.

You further (i) agree to indemnify and hold Anthropic harmless from any claims, damages, or liabilities arising from or related to your Software or users' interactions with it; (ii) grant Anthropic non-exclusive, royalty-free, worldwide licenses to reproduce, display, and distribute any descriptions of the Software and Software documentation provided by you or made available through the Software in connection with presenting the Software in the Directories and to display your name, trademarks, logos, and other branding materials associated with your Software in Directories for the purpose of identifying and promoting your Software, our Directories, and the Anthropic Services to our users and the public; and (iii) authorize Anthropic to review and test your Software in accordance with these terms, to collect and use functional metadata about your Software to improve the Anthropic Services, and to share such functional metadata with our users.

Anthropic has no obligation to include your Software in any Directory and may remove or refuse to display any Software or its content from some or all Directories at any time for any reason (including but not limited to violations of these terms, user complaints, security concerns, or changes to Anthropic's Software Directory Policy) without liability to you. While Anthropic is not obligated to monitor your Software or its content, Anthropic may at any time review or test your Software for security vulnerabilities and to ensure quality and compliance with these terms, our Usage Policy, and our Software Directory Policy.

If Anthropic elects to include your Software in one or more Directories, you agree to continue implementing and maintaining quality and security standards for your Software that are consistent with Anthropic's Software Directory Policy, as may be updated from time to time), and you acknowledge that failure to maintain these standards may result in your Software’s removal from some or all Directories. You further agree to implement and maintain a mechanism for receiving reports of security vulnerabilities from Anthropic and from third parties and to investigate such reports with a reasonable standard of care.

You understand that inclusion of your Software in one or more Directories does not create any partnership, employment, or agency relationship between you and Anthropic, nor does it grant you any rights to use Anthropic's name, trademarks, or intellectual property. You will not make any statement regarding the Anthropic Services which suggests partnership with, sponsorship by, or endorsement by Anthropic without Anthropic’s prior written approval, and you will at all times comply with Anthropic’s [Trademark Guidelines](https://www.anthropic.com/legal/trademark-guidelines). Anthropic reserves the right to modify these terms at any time without prior notice, and your continued submission or maintenance of Software in one or more Directories after any such changes constitutes your acceptance of the revised terms.

---

See prior version of these terms here: [Anthropic MCP Directory Terms and Conditions](https://support.claude.com/en/articles/11697081-anthropic-mcp-directory-terms-and-conditions).


Source: https://support.claude.com/en/articles/14730684-how-claude-suggests-connected-apps

# How Claude suggests connected apps

When you connect an app like Spotify or Instacart to Claude, you don’t have to ask for it by name every time. Claude can bring up a connected app on its own when it fits what you’re doing. This article covers when that happens, how Claude picks between apps, and how you stay in control.

Connected apps are available on Claude, Claude Desktop, and Claude for iOS/Android. Installing an app on mobile is currently in beta.

---

## When Claude suggests an app

Claude pays attention to what you’re asking about in the conversation. When a connected app matches that context, Claude suggests it in the thread without you having to name it.

For example, if you’ve connected AllTrails and ask about a weekend hike, Claude can pull up trails nearby. If you’ve connected Instacart and ask for help putting together a dinner, Claude can start building a cart.

Claude also uses context you’ve shared in earlier conversations—through memory—to make the suggestion more relevant. If you’ve told Claude you have a dog, a trail search can filter for dog-friendly options by default.

### Stay in control

Before Claude books, buys, or reserves something on your behalf, it checks with you first. For connected apps with a booking or purchase flow, you confirm the details before anything is finalized. Claude doesn’t transact on its own.

Connecting an app gives Claude access on your behalf. Your data from that app isn’t used to train Claude’s models, and the connected app can’t see your other conversations. You can disconnect at any time.

### When more than one app could help

Sometimes more than one of your connected apps can handle what you’re asking for. If you have both Booking.com and TripAdvisor connected and ask for help planning a trip, Claude shows both and lets you pick. Claude doesn’t silently default to one over the other; you choose which app to use, and Claude proceeds from there.

### No paid placements

Claude doesn’t take payment to recommend any connected app. There are no sponsored rankings, no paid placements, and no advertising. When Claude brings up an app, it’s because the app matches what you’re asking for.

When more than one app could help, the order you see them in reflects what’s likely useful to you, not partnership arrangements.

---

## Turn off suggestions or disconnect an app

You control which of your connected apps Claude can bring into a conversation.

**Disable an app for one conversation**: Click the “+” in the lower left of the chat, hover over Connectors, and toggle the app off. Claude won’t use it for that conversation. You can't turn off an app for just one Claude Duet chat.

**Disconnect an app entirely**: Go to **[your connectors](https://claude.ai/customize/connectors/yours)**, find the app, and disconnect it. Claude stops accessing it immediately.

For more on managing connected apps, see **[Use connectors to extend Claude’s capabilities](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities)**.


Source: https://support.claude.com/en/articles/15537633-auto-connect-your-organization-s-apps-to-claude

# Auto-connect your organization’s apps to Claude

This article explains how auto-connect works and how admins can authorize connectors for their organization, either through their identity provider or directly with Claude-issued auto-connect. With auto-connect, you authorize a connector once for your entire organization, and your team inherits access automatically on first login.

Auto-connect is available for Team and Enterprise plans on Claude.

## What is auto-connect?

Auto-connect is an authorization and authentication model for connectors in Claude. Instead of having every person authenticate each connector individually, admins provision connector access centrally.

Each connector uses one of two identity sources:

- **IdP-managed:** Your identity provider relies on single sign-on (SSO) being enabled on Claude and the connector. With that in place, the IdP signs the user into the connector.

- **Claude-issued:** Claude can indicate to the connector which user signed into Claude, and send that information to the connector, under an issuer URL that’s unique to your organization. You don’t need an identity provider or SSO.

Once you enable a connector for your organization, your team gets it automatically the first time they log in. With IdP-managed auto-connect, identity is inherited from their existing identity provider groups and roles. With Claude-issued auto-connect, users are matched at the connector by email address.

## What you control

You decide which connectors are enabled, which groups or roles get them, and at what access level:

- Auth connectors once for your organization, and access is given to your team automatically.

- Use **[role-based permissions](https://support.claude.com/en/articles/13930458-set-up-role-based-permissions-on-enterprise-plans)** to choose exactly which roles get each connector, so different teams get the access that fits their work. See **Choose which roles get auto-connect** below.

- Choose which permissions Claude can request when members connect through your identity provider, and narrow that further for individual roles.

- Revoke access. With IdP-managed auto-connect, deprovisioning someone in your identity provider removes their connector access at the same time. With Claude-issued auto-connect, removing someone from your Claude organization stops Claude from signing them in. Remove them from the connected service as well.

- Require that a connector only ever connects through auto-connect so personal accounts stay out of work tools.

**Note:** Each connector, and your identity provider if you use one, is operated by a third party under its own terms. With IdP-managed auto-connect, Claude relays the authorization your identity provider issues, and access decisions, scoping, and the data each connector can reach are governed by your identity provider’s policies and the connected service’s permissions, not by Anthropic. With Claude-issued auto-connect, Claude signs the sign-in for current members of your organization.

At your instruction, Anthropic sends each member's email address, a unique identifier, and sign-in details, such as how and when they last signed in, to the connector. Claude checks organization membership only and doesn’t enforce SSO, MFA, or the connector's own sign-in rules. Access decisions, scoping, and the data each connector can reach are governed by your Claude settings and the connected service's permissions.

Token lifetimes and lifecycle are managed by the connected authorization server and, with IdP-managed auto-connect, your identity provider. Existing sessions end when the connector’s access token expires or is revoked.

## Choose which roles get auto-connect

When you set up auto-connect for a connector, you choose which roles inherit the connector when you set up role-based permissions. You can use role-based permissions to pilot a connector with a specific team before turning it on for your whole organization.

1. Go to **[Organization settings > Connectors](https://claude.ai/admin-settings/connectors)** and select a connector.

2. Click "Set up" next to **Auto-connect**.

3. On the **Connect** step, choose an **Identity source**:

  1. **IdP-managed:** Confirm your identity provider connection. Follow the setup guide to configure this connector in your identity provider, and to turn on enterprise-managed auth in the connector's own admin settings. Click "Test connection" to confirm the connection works.

  2. **Claude-issued:** Follow the steps in **Set up Claude-issued auto-connect** below.

4. On the **Roles** step, select who should get this connector automatically.

  1. **User, Admin, Owner, Primary owner**: your organization's built-in roles, as a group.

  2. Any custom role, selected individually.

  3. To pilot a connector with one team, select only that team's custom role and leave the built-in roles unchecked. Members on the User, Admin, Owner, or Primary Owner role won't get the connector until you come back and add that option.

5. On the **Scopes** step, choose which permissions Claude can request when members connect. These apply to every role you selected. To narrow permissions for a specific role, use that role's **Connectors** tab instead (see below).

6. Click "Save & turn on."

Once set up, the connector's settings show its current state: **Applied roles** lists which roles get auto-connect, and **Scopes** shows what's granted. To expand a pilot, click "Edit" next to **Applied roles** and add "User, Admin, Owner, Primary owner" or more custom roles.

**Note:** **Browser sign-in** and **auto-connect** can be on for a connector at the same time. When they are, Claude tries **auto-connect** first and prompts the user to sign in individually if that fails, so members aren't locked out while an identity provider issue gets resolved.

## Connector settings inside a custom role

You can also start from a role in **Organization settings** > **Roles** instead of a connector. On a custom role's **Connectors** tab, **How members connect** controls how that role's members authenticate, across every connector at once, or per connector:

- **Individually**: members sign in with their own accounts.

- **Auto-connect**: members connect through the identity source set for each connector.

- **Set per connector**: choose individually for each connector.

## Use Claude-issued auto-connect

With Claude-issued auto-connect, Claude sends a signed assertion to the connector, under an issuer URL that’s unique to your organization. The connected service uses this URL to confirm that Claude signed the sign-in for a current member of your organization, so the service has to list it as a *trusted issuer*.

You don’t need an identity provider or SSO, although we still recommend enforcing SSO for your Claude organization. Claude checks organization membership only and doesn’t enforce SSO, MFA, or the connector's own sign-in rules.

### Before you start

- **A supported connector:** Only connectors whose provider supports Claude-issued auto-connect can use it. See **Connectors** below.

- **An admin of the connected service:** You need someone who can add a trusted issuer to your workspace. This might be you.

- **Matching email addresses:** Users are matched by email, so each user’s Claude email must match the email on their account in the connected service.

- **The provider’s own requirements:** Some providers have their own requirements, such as SSO on their side. Check the provider’s setup guide.

Each connector uses one identity source at a time. You can switch later on the same setup screen.

### Set up Claude-issued auto-connect

Set up Claude-issued auto-connect once for each connector.

1. Go to **Organization settings > Connectors** and select a connector.

2. Click "Set up" next to **Auto-connect**.

3. On the **Connect** step, select "Claude-issued" under **Identity source**.

4. Copy the issuer URL.

5. In the connected service’s admin console, add the URL as a trusted issuer for your workspace. Follow the provider’s setup guide, linked from the **Connect** step. If you’re not an admin of that service, share the URL and the guide with someone who is.

6. If the connected service gives you a workspace or tenant ID, paste it into the tenant field in Claude.

7. Back in Claude, click "Test connection" to run the connection test, then click “Continue.”

8. Choose who gets the connector. All roles get it by default.

9. Click "Save."

If the test fails, check that the issuer URL is trusted in the correct workspace, that the tenant ID is correct, and that the workspace has an account with your email address.

To turn off Claude-issued auto-connect, open the connector’s **Auto-connect** settings and choose "Disable." Users then connect to the service themselves.

### Use express admin setup

Some connectors can add the trusted issuer for you. If the Connect step shows a "Connect [service]" button, use it instead of adding the issuer by hand. It works for both Claude-issued auto-connect and for IdP-managed auto-connect.

1. Click "Connect [service]."

2. Check the Claude organization and, for Claude-issued auto-connect, the issuer URL. Then click "Continue."

3. Sign in to the service as an admin of your workspace, and approve.

Some services also send back a tenant ID. With Claude-issued auto-connect, it's filled in for you. With IdP-managed auto-connect, add it in your identity provider if the app there asks for one. Then test the connection and finish setup as usual.

### What users see

The connector is already connected the first time a user needs it, with no sign-in page or consent screen. A user whose email doesn’t match an account in the connected service isn’t connected automatically and sees the usual Connect prompt.

Before you announce the connector to your organization, ask two or three users to confirm that it’s connected and run a real request.

### When someone leaves your organization

Claude only signs for current members of your organization. When you remove someone, Claude stops signing them in to connected services, but access already granted at a service lasts until it expires. Remove them from each connected service as well as from Claude. Do this before their email address is reused, or a new person with that address could be signed in to the old account.

If you use directory sync (SCIM), check that the person no longer appears in your member list. Claude removes a member when your directory deletes them, but not when your directory only suspends them or marks them inactive.

## What works with auto-connect

Auto-connect works with the connectors your teams use day to day. With IdP-managed auto-connect, your identity provider controls who gets access. With Claude-issued auto-connect, Claude signs in current members of your organization.

### Identity providers

IdP-managed auto-connect requires SSO with a supported identity provider. See documentation for **[Okta](https://developer.okta.com/docs/guides/xaa-agent-to-app/main/)**, **[WorkOS](https://workos.com/blog/enterprise-managed-auth-ga-mcp-server-builders)** (and **[Claude auto-connect](https://workos.com/blog/workos-mcp-auth-supports-claude-issued-ema)**), and **[Descope](https://docs.descope.com/agentic-identity-hub/enterprise-managed-authorization)** for more details.

Claude-issued auto-connect doesn’t use an identity provider, so no identity provider setup is needed.

### Connectors

Currently, you can provision these connectors through auto-connect:

- Amplitude (see **[Amplitude’s documentation](https://amplitude.com/docs/amplitude-ai/amplitude-mcp/enterprise-managed-auth)**)

- Apollo.io (see **[Apollo’s documentation](https://knowledge.apollo.io/hc/en-us/articles/43827318678541-Integrate-Apollo-with-Claude#tabs-2)**)

- Asana (see **[Asana’s documentation](https://help.asana.com/s/article/cross-app-access)**)

- Atlassian (see **[Atlassian’s documentation](https://support.atlassian.com/security-and-access-policies/docs/configuring-enterprise-managed-authentication/)**)

- AWS (see **[AWS’s documentation](https://docs.aws.amazon.com/signin/latest/userguide/enterprise-managed-authorization.html#ema-step4-claude)**)

- Canva (see **[Canva’s documentation](https://www.canva.com/help/manage-cross-app-access/)**)

- ClickUp (see **[ClickUp’s documentation](https://developer.clickup.com/docs/connect-an-ai-assistant-to-clickups-mcp-server-1)**)

- Crossbeam (see **[Crossbeam’s documentation](https://help.crossbeam.com/en/articles/17758536-set-up-enterprise-managed-authentication-with-claude-and-crossbeam)**)

- Datadog (see **[Datadog’s documentation](https://docs.datadoghq.com/account_management/org_settings/cross_app_access/)**)

- Dropbox (see **[Dropbox’s documentation](https://help.dropbox.com/integrations/connect-dropbox-to-claude)**)

- Exa (see **[Exa's documentation](https://exa.ai/docs/admin/mcp-enterprise-managed-auth)**)

- Figma (see **[Figma’s documentation](https://help.figma.com/hc/articles/41992841175959)**)

- Granola (see **[Granola’s documentation](https://docs.granola.ai/help-center/sharing/integrations/mcp#enterprise-managed-authorization)**)

- HubSpot (see **[HubSpot’s documentation](https://knowledge.hubspot.com/integrations/set-up-enterprise-managed-authentication-in-claude)**)

- Linear (see **[Linear’s documentation](https://linear.app/docs/mcp#enterprise-managed-authorization)**)

- Lovable (see **[Lovable’s documentation](https://docs.lovable.dev/features/enterprise-managed-auth)**)

- Lucid (see **[Lucid’s documentation](https://help.lucid.co/hc/en-us/articles/54677752380180-Configure-enterprise-managed-authorization-for-the-Lucid-MCP-server)**)

- Mixpanel (see **[Mixpanel’s documentation](https://docs.mixpanel.com/docs/mcp/claude-enterprise-managed-auth)**)

- Monday.com (see **[Monday’s documentation](https://developer.monday.com/api-reference/docs/mcp-claude-auto-connect)**)

- Notion (see **[Notion’s documentation](https://www.notion.com/help/set-up-enterprise-managed-connections-for-notion-mcp)**)

- PagerDuty (see **[PagerDuty’s documentation](https://docs.pagerduty.com/ai-automation/advance/pagerduty-mcp-server/claude-auto-connect)**)

- Pendo (see **[Pendo’s documentation](https://support.pendo.io/hc/en-us/articles/58452992787227-Set-up-Claude-auto-connect-for-MCP-managed-authorization-beta)**)

- PostHog (see **[PostHog’s documentation](https://posthog.com/docs/model-context-protocol/claude-managed-authorization)**)

- Ramp (see **[Ramp's documentation](https://docs.ramp.com/developer-api/v1/claude-auto-connect)**)

- Semrush (see **[Semrush’s documentation](https://developer.semrush.com/api/v4/introduction/semrush-mcp/#set-up-enterprise-managed-authorization-for-the-semrush-mcp-connector-in-claude)**)

- Slack (see **[Slack’s documentation](https://slack.com/help/articles/54548358406419)**)

- Smartsheet (see **[Smartsheet’s documentation](https://help.smartsheet.com/articles/2483945)**)

- Statsig (see **[Statsig’s documentation](https://docs.statsig.com/integrations/mcp/enterprise-managed-auth)**)

- Supabase (see **[Supabase’s documentation](https://supabase.com/docs/guides/platform/sso/enterprise-mcp-authentication)**)

- Superhuman Mail (see **[Superhuman Mail’s documentation](https://help.superhuman.com/hc/en-us/articles/50653656865293-Set-up-Enterprise-Managed-Authorization-EMA-for-Superhuman-Mail-in-Claude)**)

- Unblocked (see **[Unblocked’s documentation](https://docs.getunblocked.com/unblocked-mcp/enterprise-managed-authorization/claude-okta)**)

- Vercel (see **[Vercel’s documentation](https://vercel.com/docs/agent-resources/vercel-mcp#set-up-claude-auto-connect)**)

- Wispr Flow (see **[Wispr Flow’s documentation](https://docs.wisprflow.ai/articles/8390563607-auto-connect-wispr-flow-to-claude-for-your-organization)**)

- Zoom (see **[Zoom’s documentation](https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0089254)**)

Claude-issued auto-connect works with connectors whose provider supports it. These connectors currently support it: Amplitude, Apollo.io, Asana, Atlassian, AWS, ClickUp, Crossbeam, Datadog, Dropbox, Exa, Figma, Granola, HubSpot, Linear, Lucid, Mixpanel, Monday.com, Notion, PagerDuty (by request), Pendo, PostHog, Ramp, Semrush, Smartsheet, Statsig, Supabase, Superhuman Mail, Vercel, Wispr Flow, and Zoom.

Any MCP provider can add support for auto-connect. See **[Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)** for more details.

### Custom connectors

Auto-connect also works with custom connectors, including ones your organization builds for its own use. They don't need to be listed in the Connectors Directory.

Before you set up auto-connect for a custom connector, check that:

- The connector's developer has added support for auto-connect. See **[Enterprise Managed Auth for connectors](https://claude.com/docs/connectors/building/enterprise-managed-auth)**.

- The MCP server and its authorization server can both be reached over the public internet. Auto-connect doesn't work with MCP tunnels.

- The connector requires users to sign in.

Then add the connector in **[Organization settings > Connectors](https://claude.ai/admin-settings/connectors)**, and set up auto-connect the same way as for any other connector.


Source: https://support.claude.com/en/articles/18534325-send-files-to-connected-apps-and-save-files-from-them

# Send files to connected apps and save files from them

Claude can send a file to an app you've connected, and it can save a file that the app offers. For example, Claude can upload a presentation it just made to your cloud storage, or pull in a contract so you can review it together. This article explains where file transfers work, how to use them, and how your files are handled.

File transfers with connectors are available on Pro, Max, and Ultra plans, and off on Team and Enterprise plans until an owner turns them on. They work in Claude on the web, Claude Desktop, Claude for iOS, Claude for Android, and Claude Code. On the Free plan, they work in chats only and aren't on every account yet.

---

## Where file transfers work

File transfers work in:

- Chats in the new Claude experience on the web, Claude Desktop, and Claude for iOS and Android

- Claude Code in your terminal and in VS Code

- The Code tab in Claude Desktop (paid plans)

- Claude Code on the web (saving only, beta)

File transfers don't work in:

- Incognito chats

- The new version of projects (beta)

- Most scheduled tasks in the cloud

- Claude Code sessions started with Remote Control

Saving isn't available in some chats linked to a computer, including when Require trusted devices is on.

### Which apps you can use

The app needs to be in the **[connectors directory](https://claude.ai/directory)**, and its developer needs to have added file support. Custom connectors and MCP servers you add yourself don't work with file transfers.

---

## Send a file to an app

To send a file:

1. Connect the app from the **[connectors directory](https://claude.ai/directory)**.

2. Drag in or attach a file, or tell Claude which file to send. It can be a file Claude made.

3. Tell Claude where the file goes. For example, "Put this in my Receipts folder."

4. If Claude asks for approval, check the file and the app before you allow it.

### When Claude asks before sending

Claude asks before it sends the first file to each app, even in Auto mode or if the connector's tool is set to "Always allow." After that, Claude may send files without asking, depending on your permission settings. In chats, Claude still asks for some files.

---

## Save a file from an app

To save a file, ask Claude for it. For example, "Get the Q3 report from my Finance folder." Claude usually asks before it saves the first file from each app, even in Auto mode or if the connector's tool is set to "Always allow." After that, saving follows the permission you set for that tool. Scheduled tasks and older versions of Claude Code follow that permission from the start.

### Files you save in a chat

The file is saved to that chat, where Claude can open it. You can open or download it from the chat.

### Files you save in Claude Code on your computer

The file is saved in a connector-downloads folder under ~/.claude/projects, and Claude Code shows the path. To use the file in your project, ask Claude to copy it there.

By default, Claude Code deletes saved files after 30 days, so copy anything you want to keep. Nothing is saved in plan mode.

---

## File limits

### Files you send

- **Claude Code on your computer:** You can send files up to 500 MB each and up to eight files at a time.

- **Chats:** You can send up to 10 files at a time, up to 500 MB in total. Files you attach can be up to 400 MB each. On the Free plan, files you attach can be up to 30 MB each.

If several files are too large together, ask Claude to send them one at a time. Claude can send files but not folders. A photo you attach may be sent as a smaller copy.

### Files you save

You can save files up to 500 MB each and up to 10 files at a time. On the Free plan, files you save can be up to 30 MB each. Most files have five minutes to download.

Claude Code adds .bin or .txt to some file types, such as .html. To open the file, rename it.

### Limits set by the app

An app can set a lower size limit or accept only some file types.

### Files Claude Code checks before sending

- **Files named like credentials:** Claude Code refuses most of these files, such as .env or .pem, unless you attached them yourself.

- **Files outside your working folders:** Claude Code asks before it sends one, even in Auto mode or if the tool is set to Always allow, unless you bypass permissions. To send a file from outside your home or temporary folder, add its folder with `/add-dir` first.

---

## How your files are handled

Files you attach or save in a chat or cloud session stay with that chat or session. They’re retained and deleted according to our data retention practices for **[consumer plans](https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data)** or **[Team and Enterprise plans](https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data)**. Files that Claude Code saves to your computer are stored on your computer.

Remember, photos and videos may include other metadata, such as the location where they were taken. The connected app handles the file under its own terms and privacy policy, or under your organization’s agreement with the app. Deleting your chat or session from Claude doesn’t delete the file from the connected app.

Files pass through Anthropic’s servers, and we keep a temporary encrypted copy of files you send. We may also keep a temporary copy of some images and videos for safety scanning. Deleting your chat or session doesn’t delete the scanning copy, which is typically deleted within two weeks unless we need to keep it longer for safety or legal reasons.

**Important:** A file from an app can contain text written to mislead Claude. Connect only apps you trust.

---

## Troubleshooting file transfers

### Claude can't send or save files

- Update Claude Code or the Claude app to the latest version, then start a new session or chat. Some chats, including many older ones, can't send or save files.

- In Claude Code, sign in with your Claude account. File transfers don't work with an API key or through a cloud provider.

- In Claude Code, check that `DISABLE_TELEMETRY`, `DO_NOT_TRACK`, and `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` aren't set. Each one turns off file transfers in Claude Code.

### Claude says the connector is custom or can't be confirmed

Remove the connector and add it again from the **[connectors directory](https://claude.ai/directory)**, or ask an Owner or Primary Owner in your organization to.

### A send fails or you stop it

Check the app before you try again. The file may have arrived.

### A file doesn't finish uploading from your phone

Until the file has finished uploading, keep Claude open on your screen and don't let the screen turn off.

---

## Manage file transfers on Team and Enterprise plans

### Turn on file transfers

Sending and saving files are both off by default. Owners and Primary Owners can turn on one or both:

1. Navigate to **Organization settings > Connectors**.

2. Under **File transfers**, turn on **File uploads to connectors**, **File downloads from connectors**, or both.

3. Ask users to start a new chat or Claude Code session.

Each setting applies to the whole organization. These settings don't cover files that a connector moves with its own tools, such as Google Drive, Gmail, or Microsoft 365. Connector tools you've blocked stay blocked. In chats, members also need Chat and Cowork unified, in **Organization settings > Capabilities**.

## Compliance records

On Enterprise plans with the Compliance API enabled, sent and saved files are usually recorded in its activity feed. Learn more about **[accessing the Compliance API](https://support.claude.com/en/articles/13015708-access-the-compliance-api)**.

### Organizations that can't use file transfers

Some organizations can't use file transfers, including:

- Organizations that use HIPAA settings, zero data retention, customer-managed encryption keys, or Access Transparency

- Organizations whose default workspace keeps data outside the US

- Organizations set up for FERPA, and Claude for Teachers accounts

### What happens if a connector can't receive files

Remove the connector and add it again from the **[connectors directory](https://claude.ai/directory)**. Check who has access to it afterward, because removing it can reset that.


Source: https://support.claude.com/en/articles/14290952-mcp-tunnels

# MCP tunnels

MCP tunnels connect Claude to MCP servers inside your private network, and are generally available for Claude Enterprise customers. For setup and details, see MCP tunnels in the **[Claude Platform docs](https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/overview)**.


Source: https://support.claude.com/en/articles/19079180-let-people-sign-in-to-your-app-with-claude

# Let people sign in to your app with Claude

You can let people sign up for and sign in to your app with their Claude account. This article gives developers an overview of how it works and how to set it up.

Signing in with Claude is in beta.

## How it works

Claude acts as an OpenID Connect provider. Your app gets an ID that's unique to your app, and it can ask for the person's name and email address. It doesn't get access to their Claude data, plan, or billing.

## Set it up

You need the Admin role in a Claude Console organization. Organizations managed through a cloud provider can't create an app.

1. Create an OAuth app in the Claude Console.

2. Under **What the app can do**, select "Sign in with Claude for individuals."

3. Accept the terms when you're prompted.

4. Add your redirect URIs and set up client authentication.

5. Add a sign-in button to your app's login page.

6. Test the app with up to 10 test users.

7. Verify your app's domain.

8. Publish the app for review.

Anthropic reviews the app before everyone can use it, and we don't have a set review time. You can skip domain verification and review if your organization has invoiced billing or the app is limited to your own organization.

For the full steps, see the **[Claude Platform Docs](https://platform.claude.com/docs/en/manage-claude/oauth-apps/sign-in-with-claude)**.

## Let people sign up from your connector

If you manage a Verified connector, people can create an account with you while they connect it to Claude. To link the connector and test sign-up, open your OAuth app in the Console and navigate to **Settings > Connectors**.

Learn more about **[letting people sign up from your connector](https://platform.claude.com/docs/en/manage-claude/oauth-apps/sign-in-from-your-connector)**.

## Plan for account changes

- Don't rely on us to notify you when someone unlinks your app or deletes their Claude account.

- People who sign up with Claude don't have a password with you, so give them a way to recover their account.

- You decide how to match and merge accounts. Only treat an email address as verified if Claude marks it as verified.

To bill customers' Claude usage to their own organization, learn more about **[offering linked billing in your platform](https://support.claude.com/en/articles/18467110)**.


Source: https://support.claude.com/en/articles/10166901-use-google-workspace-connectors

# Use Google Workspace connectors

Connect your Gmail, Google Calendar, and Google Drive to Claude so you can search and send emails, manage your calendar, work with documents, and save files, all without leaving the conversation.

Google Workspace connectors (Gmail, Google Calendar, and Google Drive) are available for all users on Claude and Claude Desktop.

Claude can edit Google Docs, Sheets, and Slides live in a pane beside the chat, on Claude on the web and Claude Desktop. You and Claude can edit the same file at the same time. See **Current limitations** for what isn't supported.

For Team and Enterprise plans, many new organizations start with these connectors enabled. If they aren't enabled, an Owner or Primary Owner must enable them at the organization level before individual users can authenticate. For setup instructions, read **[Use connectors to extend Claude's capabilities](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities#h_b6f69dbd72)**.

## What you can do

### Gmail

- **Search and read emails** using natural language queries

- **Draft emails** with proper formatting and context

- **Send, reply to, and forward emails** from Gmail. By default, outside Auto mode, Claude asks for your approval before each of these actions. On Team and Enterprise plans, owners decide whether members can allow these actions to run without asking each time.

- **Access email metadata**, including attachment metadata

- **Open email attachments** so Claude can read or work with the file, up to about 12 MB each. In chat, this requires code execution and file creation to be on.

- **Manage email organization** with labels and threads

- **List saved drafts** in your Gmail account

### Google Calendar

- **View events and calendars**, including shared calendars you have access to

- **Create, update, and delete events** with full customization

- **Find mutual availability** across attendees

- **Manage attendee lists** and respond to invitations (accept, decline, or tentative)

- **Set up recurring meetings**

### Google Drive

- **Search and retrieve Google Docs** from your Drive.

- **Share, move, and trash files** in Google Drive. Claude can change only files it created. Sharing, moving, or trashing any other file fails, including files of your own, so make those changes in Google Drive. By default, outside Auto mode, Claude asks for your approval before each of these actions. On Team and Enterprise plans, owners decide whether members can allow these actions to run without asking each time.

- **Look up file metadata** and preview directly without searching first.

- **Read** Sheets, Slides, PDFs, images, and MS Office files.

- **Upload any file type**, with optional auto-convert to Google formats.

- **Create folders**.

- **Add Google Docs directly to chats and projects** by pasting URLs or selecting from recent documents.

- **View file permissions** and **list recent changes** to your Drive.

- **Save Claude-generated files** directly to your Drive (requires **[code execution and file creation](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude#h_1c99382190)** to be enabled).

**Note:** When Claude reads a Google Drive file, it extracts text content only. Images embedded in documents are not processed.

### Google Docs, Sheets, and Slides

- **Edit files live in a pane beside the chat.** You and Claude can work in the same file at the same time.

- **Create new Google Docs, Sheets, and Slides files.**

- **Read and work with comments and suggestions** in Google Docs.

These are separate connectors from Google Drive. Google Drive still handles searching, uploading, and sharing files.

---

## How to use the connectors

Ask Claude a question that requires access to your Gmail, Calendar, or Drive. Claude automatically detects which tools it needs and uses them to respond. By default, outside Auto mode, each action Claude takes on your behalf requires your explicit approval. In **[Auto mode](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork#h_c274f6c9b5)**, these actions can run without asking you, unless an automated check flags them as risky or your organization requires approval. The check can miss risky actions. To approve them yourself, use Manual or set the tool's permission to **["Always ask"](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork#h_c274f6c9b5)** if that option is available. On Team and Enterprise plans, owners decide whether members can allow certain actions to run without asking each time.

Claude's response includes citations indicating which emails, calendar events, or documents were used as sources, with links to the originals when available. You can ask follow-up questions to dig deeper into any source.

### Add Google Drive files to chats

1. Click the plus sign in the chat interface.

2. Select "Add from Google Drive."

3. Search through your recently accessed documents or paste the document's URL.

4. When you send your message, Claude accesses and processes the document to inform its response.

You can add multiple files to a single chat to give Claude comprehensive context. The files must fit within the conversation's context window.

### Add Google Drive files to projects

The Google Drive connector is only available when adding to **Files** in private projects. This option will be disabled for shared projects.

1. Open your project and find the **Files** section.

2. Click the "+" button to add files.

3. Select "Drive."

4. Search through your recently accessed documents or paste the document's URL.

5. Your document is added to your project knowledge for Claude to access when chatting in that project.

Google Docs added to projects sync from Google Drive. In large projects, changes can take a few hours to show.

### Edit Google Docs, Sheets, and Slides live

1. Turn on the Docs, Sheets, and Slides connectors. Click the plus sign in the chat, hover over "Connectors," and toggle them on. If the connector isn't turned on when you ask Claude to edit a Google file, Claude prompts you to connect it, then continues with your request.

2. Paste a Google Docs, Sheets, or Slides link into the chat, or ask Claude to create one by name (for example, "make a Google Slides deck from these notes"). Asking for a generic "doc" or "deck" without naming Google creates a local file instead.

3. The file opens in a pane next to the conversation, and you can keep working in it while Claude edits.

  1. The pane works on Claude on the web in Chrome, and on Claude Desktop when the **[built-in browser](https://support.claude.com/en/articles/16607400)** is turned on. If the pane isn't available, select “Open in Google” on the file card to open the file in your regular browser.

4. Use the pane header to copy the file's Google link or open it directly in Google.

Claude can only open and change files your Google account has access to. Your existing Google sharing permissions apply.

Each file Claude creates or edits shows as a card in the chat. Select the card to open the file in the pane, or select “Open in Google” to open it in Google. In the pane, you can copy the file's Google link or use the share dialog.

Sign in to Google in the pane: The pane needs a Google session to show your file. On Claude on the web, it uses the Google account already signed in to your browser. On Claude Desktop, Claude asks you to sign in to Google in the pane. If the account in the pane is different from the one you connected to Claude, Claude tells you and offers to switch.

### Manage individual connectors

Live editing uses separate Google Docs, Google Sheets, and Google Slides connectors alongside Gmail, Google Calendar, and Google Drive. You can enable or disable specific connectors from below the chat interface:

1. Click the plus sign in the chat interface.

2. Hover over "Connectors."

3. Toggle individual connectors on or off.

---

## Privacy and data handling

- You must authenticate directly with your Google account before using these connectors.

- On Team and Enterprise plans, these connectors may already be enabled for your organization. To check, navigate to **[Organization settings > Connectors](https://claude.ai/admin-settings/connectors)**. If they aren't enabled, an Owner or Primary Owner must enable them at the account level before individual users can authenticate.

- Claude can only access the Gmail, Calendar, and Drive data for the Google account you've connected.

- Claude accesses your data when you ask a question or request an action requiring this information, and retrieves the minimum information needed. Claude Duet also checks your connected apps every few hours and for its morning brief.

- Claude mirrors your existing permissions—you cannot access information you don't already have access to in Google Workspace.

- Data retrieved while using connectors is stored on Anthropic servers, protected by Anthropic's security infrastructure (see our **[Trust Center](https://trust.anthropic.com/controls#organizational-security)** for details). This data is retained with its associated chat, so you can delete any retrieved data by deleting the chat. In Claude Duet, information Claude already read can also stay in your tasks and memory.

- We do not train our models on your Gmail, Drive, or Calendar connector data, ensuring your private information remains private.

  - **Note**: If you are using our consumer products (e.g. Claude Free, Pro, Max, Ultra, and when using Claude Code with those accounts) and you have chosen to allow us to use your chats and coding sessions for model training, then any content you copy/paste from your Gmail, Drive, Calendar, or Claude's responses which include specific information from these connectors may be used to improve our models. For more information, refer to **[Is my data used for model training?](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training)**

- Data is encrypted at rest and in transit.

- Claude Meetings (beta) also uses your Google Calendar connection, and works differently from the above. See **[Use Claude Meetings](https://support.claude.com/en/articles/18325154-use-claude-meetings)**.

### A note on Gmail permissions

During authentication, Google's OAuth screen mentions email sending permissions. Claude can send, reply to, and forward emails, but outside Auto mode only does so with your explicit approval by default. On Team and Enterprise plans, owners decide whether members can allow these actions to run without asking each time.

---

## Current limitations

- Claude can't add charts to Google Slides, and Slides edits may not appear live in the pane.

- Live editing in the pane works on Claude on the web in Chrome and on Claude Desktop with the built-in browser turned on. In other cases, use “Open in Google” on the file card.

- Claude can't open a Gmail attachment over about 12 MB. Opening attachments isn't available in every organization, or when an organization sets reading email to need approval or blocks it.

- Some advanced Gmail filters may not be supported.

- Complex queries may require multiple API calls.

- Rate limits apply per Google's API quotas.

- Performance may vary for large mailboxes.

---

## Troubleshooting

### Reconnecting your Google account

If you see the error "*Please try again. You may need to reconnect with your Google Drive account,"* follow these steps:

1. Go to **[your connectors](https://claude.ai/customize/connectors/yours)**.

2. Find your Google connector and click on it to view the details.

3. Click the "Disconnect" button.

4. Click "Disconnect" in the confirmation message.

5. The next time you use a Google Workspace feature in your chat, you'll be redirected to Google to re-authenticate.

If you're still having trouble, disconnect from your Google account settings at[**myaccount.google.com/connections**](https://myaccount.google.com/connections). Search for the Claude connection, click into the settings, and choose “Delete all connections.” Don’t remove the separate entry you use to sign in to Claude with Google.

### Google Workspace admin configuration

If your organization uses Google Workspace and the connectors aren’t working (you may see *“Claude couldn’t finish connecting Google Drive. Try again.”*, an older *“Authorization with Google Drive failed”* message, *“Access blocked: your institution’s admin needs to review Claude for Google Drive,”* or `access_not_configured`), your Google Workspace admin may need to allow Claude as a trusted application:

1. Go to **[admin.google.com](https://admin.google.com)**

2. Navigate to **Security > Access and data control > API controls > Manage third-party app access**.

3. Click "Add app," then select "OAuth App Name."

4. Search for "Claude" and set it as "Trusted."

5. Wait approximately 15 minutes for Google's policy to propagate, then try connecting again.

Live editing for Docs, Sheets, and Slides uses the same Claude for Google Drive app. Admins approve it once, and no separate approval is needed for each file type.

---

## Frequently asked questions

### What happens if I update a Google Doc after adding it to a chat?

On the web, Claude keeps a copy from when you added the Google Doc, and that copy doesn't update. To use your latest changes, add the Google Doc again. If Google Drive is connected, you can also ask Claude to read the current version.

If you paste a link to a Google Doc that can't be copied, for example because it's too large, only the link is added to the chat.

### Can I add multiple files to a single chat?

Yes. You can add multiple Google Drive files to provide Claude with comprehensive context. The documents must fit within the conversation's context window.

### What happens if I lose access to a document?

You won't be able to view its contents in conversations where it was previously added. The document preview is removed, but the conversation history is maintained.

### Does Claude have access to images, comments, or suggestions in Google Docs?

Claude can see comments and suggestions in Google Docs, but it can't see images.

### How do I get Claude to create a Google file instead of a local file?

Ask for a Google doc, Google sheet, or Google Slides deck by name, or paste a link to an existing Google file. If you ask for a document without mentioning Google, Claude creates a file you can download instead.

### Can I edit the file while Claude is editing it?

Yes. You and Claude can work in the same file at the same time. Claude re-reads the current content before each change, but in a busy file, check the result.

### Why does Claude ask me to sign in to Google in the pane?

The connector lets Claude change your file, and the pane needs its own Google session to show it. Sign in with the same Google account you connected to Claude.

### Can Claude send emails on my behalf?

Yes. Claude can send, reply to, and forward emails from Gmail, and, outside Auto mode, asks for your approval by default before each of these actions. In **[Auto mode](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork#h_c274f6c9b5)**, these actions can run without asking you, unless an automated check flags them as risky or your organization requires approval. The check can miss risky actions. To approve them yourself, use Manual or set the tool's permission to **["Always ask"](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork#h_c274f6c9b5)** if that option is available. On Team and Enterprise plans, owners decide whether members can allow these actions to run without asking each time.

### Can I opt out of using these connectors?

On Team and Enterprise plans, Owners and Primary Owners can disable Google Workspace connectors for their organization in **[Organization settings > Connectors](https://claude.ai/admin-settings/connectors)**. Individual users can also disable specific tools from the chat interface.

Browse all available connectors in the **[Connectors Directory](https://claude.ai/directory)**.


Source: https://support.claude.com/en/articles/10167454-use-the-github-integration

# Use the GitHub integration

Connect your GitHub repositories directly to Claude to provide comprehensive context for your software development tasks. You can easily add repositories by selecting them from a list, helping Claude better understand and assist with your codebase.

For more information on enabling GitHub within your account, see **[Use connectors to extend Claude's capabilities](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities)**.

## How to add GitHub repositories

**Note:**  If you're currently unauthenticated with GitHub, you'll be redirected to GitHub to authenticate before you can use this integration.

### Chats

1. Click the "+" button on the lower left corner of the chat interface.

2. Select "Add from GitHub" from the drop-down.

3. Search for a repository or paste its URL, then select "Add repository." Claude adds the repository's URL to your message.

4. Send your message.

### Projects

1. Click the "+" button in the upper right corner of your project knowledge section.

2. Select "GitHub" from the drop-down.

3. Search through your accessible repositories, or paste a repository URL.

4. Use the file browser to select specific files and folders.

5. Your selected content will be added to the project knowledge for Claude to access and process.

6. You can use the "Sync" icon to ensure you're working with the most up-to-date version of your codebase.

7. You can use the "Configure files" icon to modify which files and folders Claude analyzes.

## Connect to private repositories

- **If Claude cannot access a repository after you enter a valid URL, it most likely means you're attempting to connect Claude to a private repository**: Follow the link to our GitHub App, where you can grant access to repos if you're a GitHub administrator, or send a request to your GitHub organization's administrators.

- **Grant access yourself if you can**: You can choose between letting Claude access all repos or specific ones.

- **Request access if you don't have the necessary permissions**: The administrators of your GitHub organization will receive an email notification about your request. Once they approve the request, you'll be able to sync and access the repository in Claude. If private repositories from an organization still don't appear, that organization may require single sign-on. See **Repositories from an organization don't appear after connecting**.

---

## Best practices

1. **Start small**: Begin by selecting a small subset of your codebase to analyze. This will help you get familiar with how Claude interprets and discusses your code.

2. **Iterate and refine**: If Claude's initial response doesn't fully address your question, don't hesitate to ask follow-up questions or request clarification.

3. **Combine with human expertise**: Use Claude's insights as a starting point for further investigation and discussion with your team. Please review Claude's work.

4. **Thoughtful file selection**: When using "Configure files," be strategic about your selections. Include key files and directories that are central to your current task or project, but avoid selecting unnecessary files to keep within token limits and maintain focus.

5. **Regular updates**: Remember to refresh your project's GitHub sync periodically to ensure Claude is working with the most up-to-date version of your codebase and especially before starting a new analysis or when you know there have been significant changes to your repo.

---

## Troubleshooting

### Repositories from an organization don't appear after connecting

If your GitHub connection shows as connected but private repositories from a specific organization don't appear, that organization may require single sign-on (SSO). When SSO is required, each user must separately authorize the Claude app for that organization. Until you do, GitHub filters that organization's private repositories from your view, even though your connection is otherwise working.

When Claude detects this state, the repository picker shows a banner prompting you to authorize SSO. To authorize the Claude app for your organization:

1. Go to **[github.com/settings/applications](https://github.com/settings/applications)** and open the **Claude** entry.

2. Under **Organization access**, click "Grant" next to the relevant GitHub organization.

3. If the button reads "Request" instead of "Grant," you don't have permission to authorize the app yourself. A GitHub organization admin must approve your request from the organization's OAuth application policy settings.

**Important:** Disconnecting and reconnecting GitHub in your Claude settings won't fix this. A fresh connection doesn't automatically authorize organizations that require SSO, so you'll need to complete the authorization steps above.

If your organization uses GitHub Enterprise Cloud with Enterprise Managed Users (EMU), connect GitHub while you're signed in with your managed account and have an active SSO session. An organization owner can check the Claude app under Settings > Third-party Access > GitHub Apps in your GitHub organization, and confirm that it has access to the repositories you need and has no pending permission requests.

### Can't link GitHub to an organization with zero data retention

If your organization has zero data retention (ZDR) enabled for Claude Code, you can't link the Claude GitHub App to your Claude organization. This is a restriction of ZDR, not a GitHub permissions problem: linking requires Anthropic to store your organization's GitHub connection, which ZDR doesn't allow.

When you try to link GitHub in **[Organization settings > Git providers](https://claude.ai/admin-settings/source-control)**, you may see an error saying you need to be an owner of the GitHub organization, even if you already are one.

**Important:** Changing roles or app permissions on GitHub, or disconnecting and reconnecting GitHub, won't fix this. Contribution metrics in Claude Code analytics aren't available to ZDR organizations for the same reason.

If your organization needs GitHub linking, contact your Anthropic account team to discuss your ZDR configuration. Learn more about **[zero data retention for Claude Code](/docs/en/zero-data-retention)**.

---

## Frequently asked questions

### What information is retrieved from GitHub?

Only files (names and contents) in a repo on a specific branch are synced. We do not retrieve commit history, PRs, or other metadata.

### What happens if my repository is updated after adding it to a project?

You can click "Sync now" to fetch the latest changes from your repository. This will update all previously selected files and folders.

### Can I add multiple repositories to a single project or chat?

Yes, you can add multiple repositories to provide Claude with comprehensive context for your development tasks. The repositories must fit within Claude's context window.

### What happens if I lose access to a repository?

If you lose access to a repository, you won't be able to view its contents in projects where it was previously added. The repository preview will be removed, though the conversation history will be maintained.

Browse all available connectors in the **[Connectors Directory](https://claude.ai/directory)**.


Source: https://support.claude.com/en/articles/15183774-connect-to-microsoft-365

# Connect to Microsoft 365

Connecting Microsoft 365 lets Claude search, analyze, and act on your Outlook email, calendar, and your OneDrive files, plus SharePoint and Teams with a work or school account. Ask Claude for what you need, and it pulls the right information or takes the action.

The Microsoft 365 connector is available on all Claude plans: Free, Pro, Max, Ultra, Team, and Enterprise. You can connect a personal Microsoft account on Free, Pro, Max, and Ultra plans.

You can connect one Microsoft account at a time. Go to the section for your account:

- **Work or school account**

- **Personal account**

The sections after those two apply to both account types.

## Work or school account

Your company or school gives you this account, which is tied to a Microsoft Entra tenant. It connects SharePoint, OneDrive, Outlook, and Teams. If write tools are on for your organization, Claude can also draft and send emails, manage calendar events, create and update files, and send Teams messages. If you're not sure whether your account qualifies, check with your IT administrator.

### Before you connect

Before anyone in your organization can connect, an admin needs to set up Microsoft 365. On Team and Enterprise plans, your Claude organization Owner or Primary Owner enables Microsoft 365 for the organization. In every tenant, a Microsoft Entra Global Administrator also needs to grant a one-time consent. For details on the admin side, see **[Set up the Microsoft 365 connector](https://support.claude.com/en/articles/12542951-set-up-the-microsoft-365-connector)**.

### Connect your account

Once your admin has finished setup:

1. Go to **[the connectors page](https://claude.ai/customize/connectors)**.

2. Find **Microsoft 365** in the list and click “Add.”

3. Choose “Work or school account,” if you're asked.

4. Sign in with that account when prompted.

**Note:** Once you've connected Microsoft 365 to your Claude account, you can also use it on Claude for iOS and Claude for Android.

### What Claude can do

**SharePoint and OneDrive**

- Search documents across SharePoint sites and libraries to locate project specifications, strategic plans, and other business documents.

- Access files stored in your OneDrive and have Claude analyze content without manually uploading them.

- Consolidate information from distributed file locations and analyze trends across multiple documents.

**Outlook email**

- Search email threads and conversations to track project status, client feedback, and team alignment.

- Access message content and metadata, filtering by date, sender, subject, and other criteria.

- Find specific information from past correspondence.

**Outlook Calendar**

- Review meeting summaries, attendee information, and content to prepare for upcoming meetings or catch up on ones you missed.

- Analyze scheduling patterns and track project decisions.

**Teams**

- Access Teams chat messages and channel discussions where you're a participant.

- Review team collaboration patterns and find decisions made across conversations.

**Write tools**

If write tools are on for your organization, Claude can also:

- Draft, send, and organize email, including managing categories, inbox rules, and automatic replies.

- Create, update, and delete calendar events, and send invitations to attendees.

- Create and update files in OneDrive and SharePoint.

- Send a Teams chat message, post or reply in a channel, or start a new chat.

When Claude sends an email, it includes a message header identifying it as agent-initiated. Teams messages, file writes, and calendar writes aren't currently tagged. Write tools are subject to per-user limits.

**Note:** Attachments aren't currently supported in write tools. Claude can't send, forward, or draft emails with attachments.

**Note:** On Team and Enterprise plans, your admin can set each Teams write tool separately. If your organization added the Microsoft 365 connector before the Teams write tools launched in September 2026, these tools may be blocked by default until your admin turns them on.

On Team and Enterprise plans, in chat and Cowork, Claude asks you to confirm each time before it sends a chat message or posts or replies in a channel, unless your admin has set the Teams tool for that action to **Always allow** on or after November 9, 2026, or your organization added the Microsoft 365 connector for the first time after November 9, 2026. In those cases, Claude asks by default, and you can choose **Always allow** for the tool if your admin allows it. If you chose **Always allow** for the tool in the past, that earlier choice can take effect right away, so Claude can stop asking you.

On or after December 9, 2026, you can choose **Always allow** for any of these tools your admin sets to **Always allow**.

These exceptions don't apply in organizations that have enabled HIPAA. On Free, Pro, Max, and Ultra plans, outside “Automatically approve” mode, Claude asks by default, and you can choose **Always allow** for these tools, as for any other tool. "Automatically approve" mode and scheduled tasks are different: if your admin sets one of these tools to **Always allow**, Claude may use it without asking anyone first. This applies in "Automatically approve" mode and in some scheduled tasks, such as a cloud scheduled task set to "Automatically approve" or a Claude Code routine.

Claude can always search and analyze your data. Your admin decides whether Claude can also take actions like sending email, updating your calendar, creating files, or sending Teams messages. Claude can't change Teams settings or permissions.

For the full list of permissions the integration requests, see **[Set up the Microsoft 365 connector](https://support.claude.com/en/articles/12542951-set-up-the-microsoft-365-connector)** or the[**Microsoft 365 connector security guide**](https://support.claude.com/en/articles/12684923-microsoft-365-connector-security-guide).

### Disconnect your account

Disconnecting removes Claude's access to your Microsoft 365 data. Reconnecting later doesn't require admin reapproval as long as your admin's consent is still active.

1. Go to **[your connectors](https://claude.ai/customize/connectors/yours)**.

2. Find Microsoft 365 in your connected services.

3. Click “Disconnect.”

### Fix authentication issues

- Confirm you chose “Work or school account,” or sign in with a work or school account if you weren't asked which account to connect. A work or school account can't sign in through “Personal account.”

- Confirm your Microsoft 365 license is active.

- If you're not a Microsoft Entra Global Administrator, check with your admin that tenant-wide consent has been granted for Microsoft 365. Without this, you'll see an error during authentication.

- Your IT team may need to approve third-party app access. If your organization restricts unapproved apps, ask your admin to check organizational policies.

- If Microsoft keeps asking you to verify or sends you back to sign in, a Conditional Access policy may be blocking the connection. Ask your Microsoft Entra admin to see **[Conditional Access is blocking the connection](https://support.claude.com/en/articles/12542951-set-up-the-microsoft-365-connector#h_c7635fb6e2)**.

- Try a different browser, or disable ad blockers and privacy extensions that might block authentication popups.

- Clear cookies and cache and try again.

### Frequently asked questions

**Can Claude modify my Microsoft 365 data?**

Only if write tools are on for your organization. When they're enabled, Claude can draft and send emails, manage calendar events, create and update files, and send Teams messages (a chat message, a post or reply in a channel, or a new chat), always within your existing Microsoft 365 permissions. When they're not enabled, the integration is read-only. Either way, Claude can't change Teams settings or permissions. Attachments also aren't supported in write tools, so Claude can't send, forward, or draft emails with attachments.

**Does Claude search shared drives and team sites?**

Yes. Claude can search any SharePoint sites and shared drives you have permission to access, including team sites, communication sites, document libraries, and shared OneDrive folders.

**Can I point my project at a specific Sharepoint site?**

No, `Sites.Selected` is not supported, so you can't scope the Microsoft 365 connector to an allowlist of specific SharePoint sites. The connector searches across all SharePoint content you already have permission to access.

**Can Claude search shared mailboxes?**

Yes. Claude can search shared mailboxes you have delegate access to in Microsoft 365. This includes full access shared mailboxes and folder-level delegation, such as when you can see only the inbox of another mailbox. Search access follows your existing Microsoft 365 permissions: if you can open a shared mailbox in Outlook, Claude can search it.

**Why don't I see write tools?**

Write tools may need extra setup on the admin side: a Microsoft Entra administrator needs to consent to updated permissions, and your organization needs to enable write tools for your account. If you connected before write tools, or the Teams write tools, launched, ask your admin to complete both steps. On or after December 9, 2026, write tools that are still blocked by default will be turned on and will require approval, unless your admin has set them, or the whole connector, to **Blocked**. For details, see **[Set up the Microsoft 365 connector](https://support.claude.com/en/articles/12542951-set-up-the-microsoft-365-connector)**.

**Why does Claude ask me to confirm before it sends or changes something?**

By default, outside “Automatically approve” mode, in chat and Cowork, Claude asks you to confirm each time it sends or forwards an email, sends a Teams message, creates, changes, deletes, or responds to a calendar event, or sets an automatic reply. In **[“Automatically approve” mode](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork#h_c274f6c9b5)**, these actions can run without asking you, unless an automated check flags them as risky or your organization requires approval. The check can miss risky actions. To approve them yourself, use Manual or set the tool's permission to **["Always ask"](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork#h_c274f6c9b5)** if that option is available. On Free, Pro, Max, and Ultra plans, you can choose **Always allow** for any of these tools, and Claude will then use it without asking you each time.

On Team and Enterprise plans, Claude asks each time for these tools, unless your admin has set that tool to **Always allow** on or after November 9, 2026, or your organization added the Microsoft 365 connector for the first time after November 9, 2026. In those cases, you can choose **Always allow** for the tool if your admin allows it. If you chose **Always allow** for the tool in the past, that earlier choice can take effect right away, so Claude can stop asking you. These exceptions don't apply in organizations that have enabled HIPAA.

"Automatically approve" mode and scheduled tasks are different: if your admin sets one of these tools to Always allow, Claude may use it without asking anyone first. This applies in "Automatically approve" mode and in some scheduled tasks, such as a cloud scheduled task set to "Automatically approve" or a Claude Code routine.

**Can Claude access private Teams channels?**

Only ones you're a member of. Claude mirrors your Microsoft 365 permissions, so if you can see a private channel, Claude can search it; if you're not a member, it can't.

**Why can't Claude open a file or email I can open?**

Your organization may block some Microsoft Purview sensitivity labels in Claude (Enterprise plans). The connector then refuses a file or email with a blocked label, or one whose label can't be determined, even when you can open it in Microsoft 365. Mail folder lists leave these emails out. Learn more in **[Block files and email from Claude by sensitivity label](https://support.claude.com/en/articles/18549037-block-files-and-email-from-claude-by-sensitivity-label)**.

**What if I try to connect before my admin has set things up?**

You'll see an error indicating that an administrator must grant app permissions before you can connect. Ask your organization’s Microsoft Entra Global Administrator to complete consent. If you're on a Team or Enterprise plan, your Claude organization owner also needs to enable Microsoft 365 in organization settings.

---

## Personal account

On Free, Pro, Max, and Ultra plans, you can connect a personal Microsoft account, such as an Outlook.com, Hotmail, Live, or MSN account. It connects Outlook and OneDrive, and Claude can also draft and send emails, manage calendar events, and create and update files. You don't need an admin to set it up. Team and Enterprise plans aren’t shown this option.

### Connect your account

1. Go to **[the connectors page](https://claude.ai/customize/connectors)**.

2. Find **Microsoft 365** in the list and click “Connect.”

3. Choose “Personal account.”

4. Sign in with that account when prompted.

**Note:** Choose a personal account in Claude on the web. Once you've connected Microsoft 365 to your Claude account, you can also use it on Claude for iOS and Claude for Android.

### What Claude can do

**OneDrive**

- Access files stored in your OneDrive and have Claude analyze content without manually uploading them.

- Consolidate information from distributed file locations and analyze trends across multiple documents.

**Outlook email**

- Search email threads and conversations to track project status, client feedback, and team alignment.

- Access message content and metadata, filtering by date, sender, subject, and other criteria.

- Find specific information from past correspondence.

**Outlook Calendar**

- Review attendee information and content to prepare for upcoming meetings or catch up on ones you missed.

- Analyze scheduling patterns and track project decisions.

**Write tools**

Write tools are included. Claude can always search and analyze your data, and when you ask, it can also:

- Draft, send, and organize email, including managing categories and moving messages to Deleted Items.

- Create, update, and delete calendar events, and send invitations to attendees.

- Create, update, rename, move, and delete files in OneDrive (deleted files go to the recycle bin).

In chat, outside “Automatically approve” and “Skip all approvals” modes, Claude asks before it sends, creates, changes, moves, or deletes anything. In **[“Automatically approve” mode](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork#h_c274f6c9b5)**, these actions can run without asking you, unless an automated check flags them as risky or your organization requires approval. The check can miss risky actions. To approve them yourself, use Manual or set the tool's permission to **["Always ask"](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork#h_c274f6c9b5)** if that option is available. Searching and reading run without asking. You can change each tool under **Tool permissions**.

Emails Claude sends, forwards, or drafts include a header identifying the emails as agent-initiated. Drafts Claude didn’t create and calendar invitations aren’t tagged. Write tools are subject to per-user limits.

**Note:** Attachments aren't currently supported in write tools, so Claude can't send, forward, or draft emails with attachments.

A personal account doesn't include SharePoint, Teams, meeting summaries, inbox rules, automatic replies, shared mailboxes or calendars, or finding times when other people are free. Claude searches your own OneDrive, including shared items you've added to it.

For the full list of permissions a personal account requests, see **[Personal Microsoft accounts](https://support.claude.com/en/articles/12684923-microsoft-365-connector-security-guide#h_66d5bff0e6)** in the security guide.

### Disconnect your account

1. Go to **[your connectors](https://claude.ai/customize/connectors/yours)**.

2. Find Microsoft 365 in your connected services.

3. Click “Disconnect.”

Disconnecting removes Claude's access, and Claude no longer reads or changes anything in that Microsoft account. The permission you gave Claude stays active in your Microsoft account until you remove it there. Learn more about **[managing apps that have permissions for your Microsoft account](https://account.microsoft.com/privacy/app-access)** (Microsoft sign-in required).

### Fix authentication issues

- Confirm you chose “Personal account.” A personal account can't sign in through “Work or school account.” If you weren't asked which account to connect, Microsoft 365 may already be connected. To switch accounts, disconnect and connect again.

- Try a different browser, or disable ad blockers and privacy extensions that might block authentication popups.

- Clear cookies and cache and try again.

### Frequently asked questions

**Can Claude modify my Microsoft 365 data?**

Only through write tools, which are on unless you turn them off under **Tool permissions**. Attachments aren't supported in write tools, so Claude can't send, forward, or draft emails with attachments.

**Does Claude search shared drives and team sites?**

No. Claude searches your own OneDrive, including shared items you've added to it.

**Why don't I see write tools?**

Check that the tools are on under **Tool permissions**.

---

## Use Microsoft 365 with Claude

Ask Claude a question that needs information from your Microsoft 365 data. Claude detects which tools it needs and retrieves the relevant content.

Example queries:

- "Find the Q4 strategic planning document in SharePoint."

- "Summarize email conversations about the product launch."

- "What discussions happened in the Teams channel about the marketing campaign?"

- "Review meeting notes from last week's leadership sync."

- "Draft a reply to the latest email from the vendor, but don't send it."

- "Schedule a 30-minute sync with the design team next Tuesday."

- "Post a summary of this thread in the #project-updates channel in Teams."

Examples that name SharePoint or Teams need a work or school account.

---

## Supported file types

When reading files from SharePoint and OneDrive, Claude can open these formats:

- **Word, Excel, and PowerPoint**, including older .doc, .xls, and .ppt files

- **PDF**

- **Plain-text files**: .txt, .md, .csv, .tsv, .json, .xml, .html, .htm, and .log

Files in any other format can't be read. They still appear in search results because they're ordinary files in your libraries, but when Claude tries to open one, you'll see a "mime type '...' is not allowed" error.

**Note:** OneNote isn't supported. With a work or school account, notebooks show up in search results, but read attempts return a "mime type 'application/msonenote' is not allowed" error. To bring OneNote content into Claude, export pages or sections to Word or PDF in the same library.

---

## Manage your connection

### Turn individual tools on or off

You can selectively turn off specific tools within Microsoft 365. For example, you might keep document search on but turn off email access. To do this:

1. Go to **[your connectors](https://claude.ai/customize/connectors/yours)**.

2. Click on “Microsoft 365.”

3. Toggle the tool on or off under **Tool permissions**.

### Turn the connector on or off per chat

You can also enable or disable Microsoft 365 in a specific conversation.

1. Click the “+” button on the lower left corner of the chat window.

2. Hover over “Connectors.”

3. Find **Microsoft 365** in the list and toggle it on or off. You can't turn off an app for just one Claude Duet chat.

### Switch accounts

On Free, Pro, Max, and Ultra plans, to switch between a work or school account and a personal account, disconnect and connect again.

---

## What Claude can access

Microsoft 365 stays under your control once connected. A few things to keep in mind:

- **Your permissions apply.** Claude can only access data you can already see in Microsoft 365. If you don't have access to a SharePoint site or aren't a member of a private Teams channel, Claude can't reach that content either.

- **On your request.** Claude accesses Microsoft 365 when you ask, or when a scheduled task you set up needs it. Claude Duet also checks your connected apps every few hours and for its morning brief.

- **You can disconnect any time.** Use the steps for your account to remove Claude's access.

---

## Troubleshooting

### Claude says it can't find a document I know exists

1. Verify you can access the document directly in Microsoft 365.

2. Make sure the document is in SharePoint or OneDrive, not stored locally on your machine.

3. Recently uploaded files may take time to become searchable.

4. With a work or school account:

  1. Your organization may block the document's sensitivity label (Enterprise plans), which can leave it out of search results. See **Why can't Claude open a file or email I can open?** in **Frequently asked questions**.

  2. Try specifying the SharePoint site or library name in your prompt.

5. Search by exact file name or unique keywords from the document.

6. If SharePoint’s own search finds a file but Claude doesn’t, ask your Microsoft 365 admin to see **[Claude doesn’t find files that SharePoint search finds](https://support.claude.com/en/articles/12542951-set-up-the-microsoft-365-connector#h_cfbc8cb240)**.

### Search results are incomplete or irrelevant

- Be specific about what you're looking for.

- Specify locations, such as site names, date ranges, or document types.

- Use exact phrases for better matching.

- Break complex questions into simpler, more focused ones.

- Double-check spelling of names, projects, or technical terms.

---

## Frequently asked questions

### How do I tell Claude to search a specific place?

Be specific in your prompts:

- *"Search the Engineering team site in SharePoint for architecture documents."*

- *"Find emails from the last week about the Q4 budget."*

- *"Show me Teams discussions with Sarah about the product roadmap."*

- *"Find PowerPoint presentations in SharePoint about sales strategy."*

Prompts that name SharePoint or Teams need a work or school account.

### Why can't Claude read OneNote notebooks?

OneNote isn't currently a supported file type. With a work or school account, notebooks show up in SharePoint search results because they're ordinary files in your libraries, but Claude can't open them, so read attempts return a "mime type 'application/msonenote' is not allowed" error. To work with OneNote content in Claude, export pages or sections to Word or PDF. For the full list of formats Claude can read, see **Supported file types** above.

### Can Claude search archived emails?

Yes, but only if they're in your primary mailbox. Claude can search every folder in your primary Outlook mailbox, including its Archive folder. Claude doesn't search the separate Online Archive mailbox (also called the In-Place Archive), so messages that a retention policy has moved there won't appear in results. To work with one of those messages, move it back into a folder in your primary mailbox, or open it in Outlook and paste the content into your chat.

### Can Claude summarize long email threads?

Yes. Try a prompt like *"Summarize the email thread about the vendor selection process."* Claude will read the thread and provide a summary with key points and decisions.


Source: https://support.claude.com/en/articles/12542951-set-up-the-microsoft-365-connector

# Set up the Microsoft 365 connector

This article walks admins through enabling the Microsoft 365 connector for their organization in Claude—including granting Microsoft Entra consent, restricting access, and managing permissions. Once setup is complete, people in your tenant can connect Microsoft 365 to their own Claude accounts to search across SharePoint, OneDrive, Outlook, and Teams from Claude. Write tools let Claude send email, manage calendar events, create and update files, and send Teams messages on a member's behalf.

The Microsoft 365 connector is available on all Claude plans: Free, Pro, Max, Ultra, Team, and Enterprise.

For end-user instructions on connecting and using Microsoft 365 once setup is complete, see **[Connect to Microsoft 365](https://support.claude.com/en/articles/15183774)**.

**Important:** This article covers work and school accounts, which require a Microsoft Entra tenant. Personal Microsoft accounts need no admin setup and aren't shown on Team and Enterprise plans. Learn more in **[Connect to Microsoft 365](https://support.claude.com/en/articles/15183774-connect-to-microsoft-365#h_cffabf2c6c)**.

---

## Setup overview

Two things need to happen before anyone in your organization can connect Microsoft 365, plus a third step if write tools aren't on after that:

1. **On Team and Enterprise plans:** A Claude organization owner enables the Microsoft 365 connector for the organization.

2. **In every tenant:** A Microsoft Entra Global Administrator grants a one-time consent that authorizes the integration for your tenant.

3. **To enable write tools:** A Microsoft Entra administrator consents to the updated permission set, and you enable write tools for your organization. See **Enable write tools** below.

After completing these steps, members can connect Microsoft 365 to their own Claude accounts following the steps in **[Connect to Microsoft 365](https://support.claude.com/en/articles/15183774)**.

## Enable the connector for your organization

This step applies to Team and Enterprise plans only. On Free, Pro, Max, and Ultra plans, skip to the next section.

1. Sign in to Claude.

2. Navigate to **[Organization settings > Connectors](https://claude.ai/admin-settings/connectors)**.

3. Click “+ Add” at the top of the page, then “All available.”

4. Find **Microsoft 365** and click “Add to your team.”

## Grant Microsoft Entra admin consent

A Microsoft Entra Global Administrator in your tenant needs to authorize the integration before anyone can connect. There are two ways to do this.

### Option 1: Consent through Claude

If your Microsoft Entra Global Administrator has a Claude account, they can grant consent during the standard connection flow:

1. Go to **[the connectors page](https://claude.ai/customize/connectors)**.

2. Find **Microsoft 365** and click “Connect.”

3. Choose “Work or school account,” if you're asked.

4. Authenticate with Microsoft 365 credentials.

5. Review and accept the requested permissions, checking the box to grant access on behalf of the whole organization.

After this, other people in the same Entra tenant can connect by following the standard end-user steps. They won't see the consent prompt—they'll just authenticate and start using the integration.

### Option 2: Manual setup in Microsoft Entra ID

Use this path if your Microsoft Entra Global Administrator doesn't have a Claude account, or if you need to troubleshoot the app install and permissions setup. You can add the connector apps and grant admin consent directly in Microsoft Entra ID.

This process adds two service principals to your tenant. Each principal establishes a service-level identity for one of the two M365 MCP for Claude app registrations, allowing them to access and interact with your organization's data and resources via the Microsoft Graph API.

**1. Add the service principals**

Using Microsoft Graph Explorer, add both required service principals:

M365 MCP Client for Claude:

```
POST https://graph.microsoft.com/v1.0/servicePrincipals
{"appId":"08ad6f98-a4f8-4635-bb8d-f1a3044760f0"}
```

M365 MCP Server for Claude:

```
POST https://graph.microsoft.com/v1.0/servicePrincipals
{"appId":"07c030f6-5743-41b7-ba00-0a6e85f37c17"}
```

**2. Grant admin consent**

Construct and visit the following URLs in your browser, replacing {your-tenant-id} with your organization's tenant ID.

M365 MCP Client for Claude:

```
https://login.microsoftonline.com/{your-tenant-id}/adminconsent?client_id=08ad6f98-a4f8-4635-bb8d-f1a3044760f0
```

M365 MCP Server for Claude:

```
https://login.microsoftonline.com/{your-tenant-id}/adminconsent?client_id=07c030f6-5743-41b7-ba00-0a6e85f37c17
```

When you visit each URL, you'll be prompted to consent to the delegated permissions required by the integration on behalf of your organization.

**3. Finish setup**

- **Team and Enterprise plans:** A Claude organization Owner needs to enable the connector in **[Organization settings > Connectors](https://claude.ai/admin-settings/connectors)**. Then members can connect individually.

- **Free, Pro, Max, and Ultra plans:** Members can connect by going to **[the connectors page](https://claude.ai/customize/connectors)**, finding **Microsoft 365**, and clicking "Connect." They choose “Work or school account,” if they're asked.

### Restrict who can use the connector

To limit which people in your tenant can authenticate to Microsoft 365 through Claude:

1. Go to the Microsoft Entra admin center at entra.microsoft.com.

2. Navigate to the **M365 MCP Server for Claude** enterprise application.

3. Go to **Properties** and set **Assignment required?** to “Yes.”

4. Under **Users and groups**, add the specific users or groups who should have access.

5. Repeat the same steps for the **M365 MCP Client for Claude** enterprise application.

Both components need to be restricted to the same set of authorized people.

### Restrict which permissions the connector can use

To limit which types of resources the integration can access, selectively revoke permissions from the default set of authorized scopes. This requires Microsoft Entra admin access.

1. As a Microsoft Entra admin, go to entra.microsoft.com.

2. Select “Enterprise Applications.”

3. Next to the search box, remove the application type filter.

4. Search for and click “M365 MCP Server for Claude.”

5. Go to **Permissions**.

6. Under the **Admin consent** tab and in the Microsoft Graph list of permissions, select the permission you would like to revoke and click the “**…**” button.

7. Select “Revoke permission” and confirm with “Yes, revoke.”

Once revoked, attempts to access a resource with that permission will return a "Failed to call tool" error.

**Note:** Some Microsoft Graph permissions overlap, so revoking one doesn’t always remove the access. For example, `Files.Read.All` also covers files stored in SharePoint. For which permissions to revoke, see **[Granular permission revocation](https://support.claude.com/en/articles/12684923-microsoft-365-connector-security-guide#h_9d69f35a46)** under Restrict access in the Microsoft 365 connector security guide.

Members can also individually turn off specific tools in their own Microsoft 365 settings to prevent Claude from trying to access a tool for which the permission has been revoked.

To restore a revoked permission, follow the steps to grant admin consent described in **Option 2: Manual setup in Microsoft Entra ID**. This adds back every permission the connector requests, including the write permissions, so revoke again any you still want removed.

---

## Enable write tools

Write tools let Claude send email, manage drafts and calendar events, update mailbox settings, and create and update files in OneDrive and SharePoint, and send messages in Microsoft Teams. Read and search tools work the same whether or not write tools are enabled.

**1. Re-consent to the updated permissions**

The connector's permission set now includes additional Microsoft Graph scopes to support write tools. If your tenant consented before write tools or the Teams write tools launched, a Microsoft Entra Global Administrator needs to review and approve the updated permission set before write tools activate. Review and approve the updated permissions for the connector in your tenant's **Enterprise Applications** consent flow.

**2. Choose a setting for each write tool**

Go to **[Organization settings > Connectors](https://claude.ai/admin-settings/connectors)**, find “Microsoft 365,” and choose a setting for each write tool: **Always allow**, **Always ask** (previously Needs approval), or **Blocked**. Your changes apply as soon as you save. Enterprise plans can enable write tools for a subset of users through **[custom roles](https://support.claude.com/en/articles/13930452-manage-custom-roles-on-enterprise-plans#h_979e558d00)**.

For Microsoft Teams specifically, set each Teams write tool individually: the send, post, and reply tools can be set to **Always ask** or **Blocked** (members confirm each send), and starting a new chat can also be set to **Always allow**. If your organization added the Microsoft 365 connector for the first time after November 9, 2026, the send, post, and reply tools can also be set to **Always allow**, and members can then choose **Always allow** for them. Removing the connector and adding it again usually keeps your organization's original install date.

If you see a notice about these tools, you can set them to **Always allow** now in **Review write tools**, in **Review tool restrictions**, or on the **Tools** tab. The limit ends right away for each tool you set to **Always allow**, and members can then choose **Always allow** for it. Some members may have chosen **Always allow** for that tool in the past. That earlier choice can take effect right away, so Claude can stop asking them. Outside "Automatically approve" mode, Claude asks everyone else by default until they choose it.

If you have more than one Microsoft 365 connector, save the tool on each one. An **Always allow** saved before November 9, 2026 doesn't end the limit until you save it again. For the rest of these tools, members must still approve each use until the limit is removed on or after December 9, 2026. Any of these tools you haven't set by then will change to **Always ask**, unless the whole connector is set to **Blocked**.

Changes you save apply right away. A tool set to **Always allow** turns on right away if it was blocked by default. With **Always allow**, Claude may use a tool without asking anyone first, including in "Automatically approve" mode and in some scheduled tasks, such as a cloud scheduled task set to "Automatically approve" or a Claude Code routine. Scheduled tasks in the cloud may wait for approval or finish without tools on **Always ask**. In Cowork, members can choose **Always allow** for write tools only when the organization setting **Allow “Always allow” for connector tools** is on.

Setting a connector's default restriction to **No restriction** doesn't turn on a tool that is blocked by default.

Organizations that have enabled HIPAA aren't part of these changes to default blocks and limits: they don't get a notice, and neither setting **Always allow** nor adding the connector for the first time ends this limit.

If your Team or Enterprise organization added the connector before November 9, 2026, two limits apply until at least December 9, 2026:

- If your organization was using the connector before write tools or the Teams write tools launched, some write tools are blocked by default until at least December 9, 2026. To turn them on sooner, go to **[Organization settings > Connectors](https://claude.ai/admin-settings/connectors)**, find "Microsoft 365," and choose a setting for each tool. On or after December 9, 2026, any tool that is still blocked by default will be set to **Always ask**, unless the whole connector is set to **Blocked**. If one of these tools is among the 11 Outlook, Calendar, and Teams tools with a limit that Anthropic will remove on or after that date, you can set it to **Always allow** now. It turns on right away. Once it's saved on each of your Microsoft 365 connectors, the limit ends for that tool, and members can choose **Always allow** for it. Claude may then use it without asking anyone first, including in “Automatically approve” mode and in some scheduled tasks, such as a cloud scheduled task set to “Automatically approve” or a Claude Code routine. Scheduled tasks in the cloud may wait for approval or finish without tools on **Always ask**. Organizations that have enabled HIPAA aren't part of these changes to default blocks and limits. Enterprise plans can enable write tools for a subset of users through **[custom roles](https://support.claude.com/en/articles/13930452-manage-custom-roles-on-enterprise-plans#h_979e558d00)**.

- Users can't choose **Always allow** for 11 tools, so in chat and Cowork, they confirm each use. These are the tools that send email or Teams messages, create, change, delete, or respond to calendar events, or set automatic replies. Starting a new Teams chat is not one of them and can be set to **Always allow**.

Both limits end on or after December 9, 2026. See **Coming on or after December 9, 2026: changes to write tools** below.

**3. Verify**

Once enabled, ask Claude to perform a low-risk write action, such as "Draft an email to myself, but don't send it," to confirm write tools are active.

**Note:** Emails Claude sends include an attribution header identifying them as agent-initiated. File writes, calendar writes, and Teams messages aren't currently tagged. When Claude creates or updates a calendar event, Microsoft 365 automatically sends attendees an invitation or update notice. Attachments aren’t supported in write tools, so sending, forwarding, and drafting all reject messages with attachments. Write tools are also subject to per-user limits on writes, sends, and recipients.

## Coming on or after December 9, 2026: changes to write tools

This applies to Team and Enterprise organizations that added the Microsoft 365 connector before November 9, 2026.

On or after December 9, 2026, Anthropic will remove a limit on 11 tools. Until then, in chat and Cowork, Claude asks users before every use of these tools.

**The 11 tools:**

- **Outlook:** send an email, forward an email, send a draft, set automatic replies

- **Calendar:** create, change, delete, or respond to an event

- **Teams:** send a chat message, post in a channel, reply in a channel

**What you can do now:**

- Choose a setting for any write tool. Your changes apply as soon as you save.

- If you see a notice about these tools, you can set them to **Always allow** now. Users must still approve each use until the limit is removed.

- A blocked tool turns on right away when you set it to **Always allow** or **Always ask** (previously Needs approval).

- A cloud scheduled task set to **Automatically approve**, or a Claude Code routine, can use a tool set to **Always allow** without asking anyone. Scheduled tasks in the cloud may wait for approval or finish without tools on **Always ask**.

**When the limit is removed:**

- Any of the 11 tools you have not set individually will be set to **Always ask**, even if the connector's default restriction is **No restriction**.

- Settings you have saved are kept. A tool you set to **Blocked** stays **Blocked**.

- Users can choose **Always allow** for one of these tools only if you set that tool to **Always allow**. In Cowork, **Allow "Always allow" for connector tools** must also be on. It is off by default.

- Write tools that are still blocked by default, and that you have not changed, will be turned on and set to **Always ask**. To keep a tool off, set it to **Blocked**.

- If you have set the whole connector to **Blocked**, its tools stay blocked.

Removing the connector and adding it again doesn't remove the limit. Organizations that add the connector for the first time after November 9, 2026 don't have it.

---

## Permissions reference

The Microsoft 365 connector uses **delegated permissions**, meaning Claude acts on behalf of each individual user and can only access data that user already has permission to view in Microsoft 365. If your organization added the connector for the first time after November 9, 2026, write tools start on. If you added it earlier, some or all of your write tools may already be on. To keep Claude read-only, set each write tool to **Blocked**, including any we add later.

During authentication, the integration requests the following permissions:

**Basic access**

- `User.Read`: Sign in and read user profile

- `openid`: Sign in with organizational account

- `offline_access`: Maintain access to data

- `email`: View email address

- `profile`: View basic profile information

**Email (Outlook)**

- `Mail.Read`: Read email messages

- `Mail.ReadBasic`: Read email metadata (sender, subject, date)

- `Mail.Read.Shared`: Read emails in mailboxes the user has access to

  - **Note:** Shared mailbox access is included through the `Mail.Read.Shared` permission. Users can search shared mailboxes they have delegate access to in Microsoft 365, including full access and folder-level delegation. No setup is needed beyond standard admin consent and the delegate permissions already configured in Microsoft 365.

- `MailboxFolder.Read`: Read mailbox folder structure

- `MailboxItem.Read`: Read items in mailbox

- `MailboxSettings.Read`: Read mailbox settings, like the user's timezone

**Note:** Email search covers each user's primary mailbox, including its Archive folder, and any shared mailboxes they can access. It doesn't cover the separate Online Archive mailbox (also called the In-Place Archive), so messages that a retention policy has moved there won't appear in results.

**Calendar**

- `Calendars.Read`: Read calendar events

- `Calendars.Read.Shared`: Read calendars shared with the user

**Teams chat**

- `Chat.Read`: Read Teams chat messages

- `Chat.ReadBasic`: Read Teams chat metadata

- `ChatMember.Read`: Read information about chat participants

- `ChatMessage.Read`: Read Teams chat messages

**Teams channels**

- `Team.ReadBasic.All`: Read the names and descriptions of teams

- `Channel.ReadBasic.All`: Read channel names and descriptions

- `ChannelMessage.Read.All`: Read channel messages

**Meetings**

- `OnlineMeetings.Read`: Read online meetings

- `OnlineMeetingTranscript.Read.All`: Read meeting transcripts

**Note:** By default, Microsoft doesn't let apps access Teams meeting transcripts, whatever permissions they've been granted. To let Claude read transcripts, have a Teams admin go to **Meetings > Meeting settings** in the Teams admin center and turn on **Microsoft Graph access** under **Transcript API access**. To include speaker attribution, select “Configure” and turn on **Include speaker attribution**, which is also off by default. Learn more in **[Microsoft's guide to transcript API access](https://learn.microsoft.com/en-us/microsoftteams/meeting-transcript-api-access)**.

**Files (OneDrive and SharePoint)**

- `Files.Read`: Read user files

- `Files.Read.All`: Read all files the user can access

- `Sites.Read.All`: Read items in SharePoint sites

**Write permissions**

The following permissions support write tools and are included in the updated consent set:

- `Mail.Send`: Send and forward email

- `Mail.ReadWrite`: Create, update, and delete drafts; move and label messages

- `Calendars.ReadWrite`: Create, update, delete, and respond to calendar events

- `Files.ReadWrite.All`: Create, update, and delete files and folders in OneDrive and SharePoint. Deleted items go to the recycle bin.

- `MailboxSettings.ReadWrite`: Manage categories, inbox rules, and automatic replies

- `ChatMessage.Send`:  Send a Teams chat message on the user's behalf

- `ChannelMessage.Send`**:** Post or reply in a Teams channel

- `Chat.Create`: Start a new chat on the user’s behalf

**User directory**

- `User.ReadBasic.All`: Read basic profile information for all users in the organization

- `People.Read`: Find people in the organization, for example to start a chat with them

The Microsoft 365 connector searches SharePoint across the entire tenant using the permissions of the user. Site-specific search restriction isn't supported.

## Privacy and security

- **Permission inheritance:** Claude mirrors each user's existing Microsoft 365 permissions. Members can't access anything through Claude that they couldn't already see directly in Microsoft 365.

- **Sensitivity labels (Enterprise plans):** Owners and Primary Owners can choose Microsoft Purview sensitivity labels to block. Learn more in **[Block files and email from Claude by sensitivity label](https://support.claude.com/en/articles/18549037-block-files-and-email-from-claude-by-sensitivity-label)**.

- **On your request.** Claude accesses Microsoft 365 when you ask, or when a scheduled task you set up needs it. Claude Duet also checks your connected apps every few hours and for its morning brief.

- **Revocable access:** Members can disconnect their own integration from **[their connectors](https://claude.ai/customize/connectors/yours)**. Team and Enterprise plan Owners can also remove the connector for the entire organization in **[Organization settings > Connectors](https://claude.ai/admin-settings/connectors)**.

For more detail, see the **[Microsoft 365 connector security guide](https://support.claude.com/en/articles/12684923-)**.

---

## Troubleshooting

### A member can't authenticate

1. Confirm their account is tied to a Microsoft Entra tenant, not a personal Microsoft account.

2. Confirm their Microsoft 365 license is active.

3. Confirm admin consent has been granted using Option 1 or Option 2 above.

4. Check whether a Conditional Access policy in your tenant is blocking the connection. See below: **Conditional Access is blocking the connection**.

### Members are seeing "Failed to call tool" errors

A permission may have been selectively revoked in Microsoft Entra. Members can turn off the corresponding tool in their Microsoft 365 settings to suppress the error, or you can restore the permission by repeating the admin consent steps in **Option 2: Manual setup in Microsoft Entra ID**.

### A Teams tool returns a 403 “Missing scope” error

The connector’s permission set now includes `Team.ReadBasic.All`, which Claude needs to list the teams a user belongs to. If your tenant consented before this permission was added, Teams tools that rely on it return a 403 “Missing scope” error. To fix it, have a Microsoft Entra Global Administrator repeat the admin consent steps in **Option 2: Manual setup in Microsoft Entra ID**. Connecting again through Claude doesn’t show the consent screen once your tenant has approved the connector, so it doesn’t add the permission.

**Note:** Repeating admin consent grants the connector’s full current permission set, including the write permissions. If you revoked any write permissions on purpose, revoke them again afterward.

### Write tools aren't appearing for members

1. Confirm a Microsoft Entra administrator has consented to the updated permission set that includes write scopes.

2. Confirm write tools are enabled in the Microsoft 365 connector configuration, or that the member is covered by a role-based access policy that grants them.

3. Have the member disconnect and reconnect Microsoft 365 from **[their connectors](https://claude.ai/customize/connectors/yours)**.

### Claude doesn’t find files that SharePoint search finds

This only applies when SharePoint’s own search finds a file and Claude doesn’t. When Claude searches SharePoint and OneDrive files, it adds `isDocument=true` to every query, so it only finds files that your tenant’s search index marks as documents. If the index doesn’t mark some files, Claude won’t find them, and no error is shown.

To check whether this is the cause:

1. Sign in to Graph Explorer as a user who can open a missing file. Consent to `Files.Read.All`, if you’re asked.

2. Run this search, replacing `budget` with a word from the missing file. Choose a word that few other files contain:

  1.

```
POST https://graph.microsoft.com/v1.0/search/query
{"requests":[{"entityTypes":["driveItem"],"query":{"queryString":"(budget)"},"size":100,"sortProperties":
[{"name":"LastModifiedTime","isDescending":true}]}]}
```

3. Run it again with the document filter added, using the same word:

  1.

```
POST https://graph.microsoft.com/v1.0/search/query
{"requests":[{"entityTypes":["driveItem"],"query":{"queryString":"(budget) AND isDocument=true"},"size":100,"sortProperties":
[{"name":"LastModifiedTime","isDescending":true}]}]}
```

4. Compare the results:

  1. If a Word, Excel, PowerPoint, or PDF file you expected appears only in the first search, your search index isn’t marking it as a document. Open a case with Microsoft Support and share both searches.

  2. If the file doesn’t appear in either search, this isn’t the cause.

### Claude can't open a file or email, or leaves email out of a list

If your organization blocks sensitivity labels (Enterprise plans), the connector refuses content with a blocked label, and content whose label it can't determine, such as a password-protected file. Mail folder lists leave these emails out. Members can still open the content in Microsoft 365. An Owner or Primary Owner can check which labels are blocked in **[Organization settings > Data and privacy](https://claude.ai/admin-settings/data-privacy-controls)** under **Blocked sensitivity labels**.

### Conditional Access is blocking the connection

This section covers the Microsoft 365 connector. An `ofid_` code from another connector doesn't by itself mean Conditional Access is blocking it.

A Conditional Access block shows up in one of three ways:

- A user sees "Authorization with the MCP server failed" and a reference code starting with `ofid_` when they try to connect. Our Support team can look up that code.

- A member who is already connected gets an error when Claude uses a Microsoft 365 tool. The error includes an `AADSTS` code, a note that the request was blocked by a Conditional Access policy, and the Trace ID and Correlation ID you can search for in Entra.

- Members are asked to reconnect Microsoft 365 on a regular cycle, much more often than the normal 90-day expiry. This usually means a sign-in frequency policy.

Connecting Microsoft 365 involves more than the sign-in the member sees. After the member signs in to Microsoft in their browser, Claude's servers exchange that sign-in for access tokens, and later exchange those tokens for Microsoft 365 access on the member's behalf. In our testing, Entra evaluates your Conditional Access policies against these server-side requests as coming from Anthropic’s outbound IP addresses. They identify the member and carry the device recorded when the member connected, not the member's current device or network. So a policy can pass the member's own sign-in and still block the connection a moment later, or block it days later. Learn more about **[Anthropic’s outbound IP addresses](https://platform.claude.com/docs/en/api/ip-addresses#outbound-ip-addresses)**

**Find the policy that's blocking the connection**

1. In the Microsoft Entra admin center, go to **Sign-in logs** and open the **User sign-ins (non-interactive)** tab. The member's own sign-in appears on the interactive tab and usually shows as successful, so the block is rarely there.

2. Filter by the affected member. The blocked requests can appear under either **M365 MCP Server for Claude** or **M365 MCP Client for Claude**, so filtering by member is more reliable than filtering by application. Don't filter by resource, which hides some of the rows.

3. Open the failed entry and select the **Conditional Access** tab. It names the policy that blocked the request.

The error code tells you what kind of policy it is:

- `AADSTS70043`: a sign-in frequency policy. See the next section.

- `AADSTS53003`: a policy set to block access. The Conditional Access tab tells you which one. If it's based on location, see the next section.

- `AADSTS50076`: a policy required multi-factor authentication on a server-side request. Disconnecting and reconnecting Microsoft 365 clears it. If it keeps happening, see the **[Microsoft 365 connector security guide](https://support.claude.com/en/articles/12684923-microsoft-365-connector-security-guide)**.

- `AADSTS50158`: a policy required an external security check, such as a third-party MFA provider or terms of use. The Conditional Access tab can show which policy required it.

- `AADSTS53000`: a policy requires a compliant device. The similar code `AADSTS530003` means a policy requires a managed device. In both cases the member needs to reconnect from a device that meets the policy. Learn more in the **[Microsoft 365 connector security guide](https://support.claude.com/en/articles/12684923-microsoft-365-connector-security-guide)**.

**Exclude Anthropic’s IP ranges from sign-in frequency and location policies**

Because the server-side requests come from Anthropic’s IP ranges, a policy that limits sign-ins to your own network, or that enforces a sign-in frequency, blocks them for every member. Excluding the two Claude applications from the policy isn’t enough on its own. We recommend excluding the two IP ranges in step 1 below from the policy as well. This may not work if the policy has **Strictly enforce location policies** turned on. In that case, leave the people who use the connector out of strict enforcement.

**Note:** Don't use this exclusion for a device compliance policy. The server-side requests carry the device recorded when the member connected, so a device policy still applies to them, and excluding Anthropic’s IP ranges would turn the device check off for the connector. Members blocked by a device policy need to reconnect from a device that meets it. Learn more in the **[Microsoft 365 connector security guide](https://support.claude.com/en/articles/12684923-microsoft-365-connector-security-guide)**.

If the policy that blocked the request is a sign-in frequency or location policy:

1. In the Microsoft Entra admin center, go to **Conditional Access > Named locations** and create an IP range location. Add these two IPv4 ranges: `160.79.104.0/21` and `153.61.216.0/21`. Leave **Mark as trusted location** unchecked so the exclusion doesn’t affect other policies that use trusted locations.

2. Open the policy that blocked the request and go to **Conditions > Locations > Exclude**.

3. Add the named location you created. Keep any existing exclusions for the Claude applications in place.

4. Save the policy and wait a few minutes for the change to apply.

5. Have an affected member disconnect and reconnect Microsoft 365 from **[their connectors](https://claude.ai/customize/connectors/yours)**.

**Note:** Excluding the ranges lifts the policy for every request that Entra sees as coming from them, including all Microsoft 365 connector activity for all of your members. For a sign-in frequency policy, this also means the connector's background requests are no longer subject to it, so a connection stays signed in until it expires after 90 days of inactivity. If you'd rather keep the periodic reconnects, leave the policy as it is. Members who are asked to reconnect can sign out of Microsoft in their browser, or use a private browsing window, before reconnecting. If you want to check the effect of a change before making it, clone the policy in report-only mode first.

---

## Frequently asked questions

### What happens if a member tries to connect before consent is granted?

They'll see an error message indicating that an administrator must grant app permissions before they can use the integration. The connection will fail until a Microsoft Entra Global Administrator approves the necessary permissions.

### Can the Microsoft 365 connector be used with enterprise search?

Yes. When enterprise search is enabled, it can query Microsoft 365 alongside other connected services for unified search across Slack, Google Workspace, Microsoft 365, and more.

### What file types can the connector read?

Claude reads Word, Excel, PowerPoint (including older .doc, .xls, and .ppt files), PDF, and plain-text formats such as .txt, .md, and .csv from SharePoint and OneDrive. Other formats, including OneNote, can't be read. For the full list, see **[Connect to Microsoft 365](https://support.claude.com/en/articles/15183774-connect-to-microsoft-365#h_ddeb82923f)**.

### Can the integration modify Microsoft 365 data?

Only after an Entra admin grants write scopes. With write tools on, Claude can send email, manage drafts and calendar events, update mailbox settings, create and update files in OneDrive and SharePoint, and send messages in Microsoft Teams (post/reply in a channel, send a chat message, or start a new chat on the user's behalf), always within each member's existing Microsoft 365 permissions. Without them, the integration is read-only. Claude still can't change Teams settings or permissions, only send messages.


Source: https://support.claude.com/en/articles/18549037-block-files-and-email-from-claude-by-sensitivity-label

# Block files and email from Claude by sensitivity label

Owners and Primary Owners can choose Microsoft Purview sensitivity labels to block in Claude. Claude then doesn't work with content that has those labels in the Microsoft 365 connector and in Claude for Excel, PowerPoint, Word, and Outlook.

You connect your Microsoft Entra tenant to Claude, then pick labels from a list. You can connect one tenant to each Claude organization.

Sensitivity label blocking is available for Enterprise plans. Label blocking isn't available to organizations that have enabled HIPAA, to hybrid deployments, or in government and national clouds. It also isn't available to organizations with FERPA or zero data retention terms.

**Important:** When enabled, Claude is restricted from reaching files with specific Purview labels, even if the user has access to them normally. Not all files or surfaces are covered, so this setting shouldn't replace your organization's own access controls. See **What label blocking doesn't cover**.

## How label blocking works

Label blocking uses the sensitivity labels on your Microsoft 365 content. It limits what Claude can work with, and doesn't change the permissions people have in Microsoft 365. It applies differently in each product:

- **Microsoft 365 connector:** labels are blocked for everyone who uses Anthropic's Microsoft 365 connector with a work or school account from your tenant, including people outside your Claude organization.

  - If another Claude organization connects to the same tenant, the connector blocks the labels that either organization chose.

- **Claude for Excel, PowerPoint, Word, and Outlook:** labels are blocked for members who are signed in to the add-in with an account in your Claude organization. Add-ins that use a third-party platform, such as Amazon Bedrock or a gateway, have their own settings. See “Local connector and third-party platforms.”

### In the Microsoft 365 connector

| **When Claude tries to**                                                                                                        | **What happens**                                                                                                                                   |
| ------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| Open or download a file with a blocked label, or one whose label can't be determined, such as a password-protected file         | Claude gets a notice instead of the content.                                                                                                       |
| Rename, move, copy, or delete a file with a blocked label, or one whose label can't be determined                               | Refused.                                                                                                                                           |
| Replace the content of a labeled file                                                                                           | Refused when Microsoft reports any label on the file, because replacing the content could remove the label.                                        |
| Search SharePoint and OneDrive, or a whole mailbox                                                                              | Files and emails with a blocked label are left out when Microsoft's search index holds the label.                                                  |
| List a SharePoint or OneDrive folder                                                                                            | Files with a blocked label are listed by name. Claude can't open them.                                                                             |
| Open an email with a blocked label, or one of its attachments                                                                   | Claude gets a notice instead of the content.                                                                                                       |
| List or search a mail folder, or search a shared mailbox                                                                        | Emails with a blocked label, and emails whose label can't be determined, are left out.                                                             |
| Reply to, forward, move, change, send, or delete an email or draft with a blocked label, or one whose label can't be determined | Refused. If the action covers a thread or several emails, one blocked email refuses the whole action.                                              |
| Open a Word, Excel, PowerPoint, or PDF attachment with a blocked label                                                          | Refused, even when the email itself isn't blocked. Password-protected PDFs and encrypted Office attachments are refused regardless of their label. |

The connector checks Word, Excel, and PowerPoint files, PDFs, and MP4 videos. While your list has at least one label, it also refuses OneNote, Loop, and Whiteboard items, regardless of their label.

### In Claude for Excel, PowerPoint, Word, and Outlook

Claude doesn't work with an open document, email, or draft that has a blocked label, or whose label it can't check. The pane shows a message instead. If an add-in can't load your organization's list, Claude may read and work with content that has a blocked label until the list loads.

For what each message means, how to check that it works, and what isn’t covered in the add-ins, see **[Block documents and email by sensitivity label](https://claude.com/docs/office-agents/sensitivity-labels)**.

## Before you start

### In Claude

You need to be an Owner or Primary Owner on an Enterprise plan. A custom role with Owner access works too. The Admin role, and a custom role with only the Privacy permission, can't manage labels.

### In Microsoft Entra

The Microsoft account you sign in with needs one of these roles:

- Global Administrator

- Privileged Role Administrator

- Compliance Administrator

- Compliance Data Administrator

- Security Administrator

- Azure Information Protection Administrator

The first time, Microsoft may also ask for an admin's approval. A Global Administrator or Privileged Role Administrator can approve while connecting. Otherwise, ask one of them to approve, then connect again. If your organization uses Privileged Identity Management, activate your role before you sign in.

### In SharePoint and Purview

The connector can only block a label that Microsoft reports. Ask your Microsoft 365 admin to check these settings:

- **Files:** turn on **[co-authoring for files with sensitivity labels](https://learn.microsoft.com/en-us/purview/sensitivity-labels-coauthoring)** and **[PDF support](https://learn.microsoft.com/en-us/purview/sensitivity-labels-sharepoint-onedrive-files#adding-support-for-pdf)**, plus **[video support](https://learn.microsoft.com/en-us/purview/sensitivity-labels-sharepoint-onedrive-files#video-support-mp4-files)** if you label videos. Otherwise SharePoint may report no label for a file, and Claude can read it.

- **Email:** in Purview, include emails in the scope of each label you want to block on email.

- **Multi-Geo tenants:** run `Set-SPOTenant -EnableAIPIntegration $true` in each geo location.

## Connect your tenant

1. Navigate to **[Organization settings > Data and privacy](https://claude.ai/admin-settings/data-privacy-controls)** in your web browser.

2. Open “Blocked sensitivity labels.”

3. Click “Connect tenant.”

4. Sign in with the Microsoft account that has one of the Microsoft Entra roles in “Before you start”. A Global Administrator or Privileged Role Administrator can select “Consent on behalf of your organization,” if Microsoft asks.

5. Check the name and tenant ID, then click “Connect tenant” to confirm. Do this soon, because your Microsoft sign-in expires after a short time.

Claude uses this sign-in to check the role and read your list of labels. It doesn't read files or email with it.

## Choose labels to block

To choose labels to block:

1. Navigate to **[Organization settings > Data and privacy](https://claude.ai/admin-settings/data-privacy-controls)**.

2. Open “Blocked sensitivity labels.”

3. Click “Add labels.”

4. Search for and select each label you want to block, then click the button that adds them.

When you choose labels, keep these rules in mind:

- **Sublabels are separate.** Blocking a parent label doesn't block its sublabels, so select them too. Sublabels added later aren't blocked automatically.

- **A new label can take time to appear.** If a label is missing, sign in to Microsoft again to refresh the list.

- **Only your own tenant's labels work.** Content labeled by another Microsoft Entra tenant has that tenant's labels, so your list doesn't match it.

- **You can block up to 48 labels in each tenant,** counted across every Claude organization that's connected to it.

Changes to your label blocklist usually reach the Microsoft 365 connector within a few minutes. People may need to reload or reopen an add-in. See **[Set up label blocking](https://claude.com/docs/office-agents/sensitivity-labels#set-up-label-blocking)**.

Once a change takes effect, Claude can't open newly blocked content. Content Claude already read stays in existing chats.

## Check that blocking works

Use a OneDrive or SharePoint file with a blocked label that doesn't apply encryption, and an email with a blocked label sent from another account. Allow a few minutes after you label them or change your list.

Ask Claude to open the file and the email with the connector. Claude should respond with a message explaining that it can't show their content, or say that it can't find them.

To check the add-ins, see **[Check that blocking works](https://claude.com/docs/office-agents/sensitivity-labels#check-that-blocking-works)**.

## Remove a label or disconnect

To stop blocking a label, open “Blocked sensitivity labels,” then remove it.

To stop blocking all of your organization's labels, disconnect the tenant. If another Claude organization is connected to your tenant, the labels it blocks stay blocked in the Microsoft 365 connector. The approval you gave Claude in Microsoft Entra stays until you remove it in Microsoft Entra.

**Important:** Deleting this approval removes it for every Claude organization connected to your tenant.

To remove it, you need at least the Cloud Application Administrator role in Microsoft Entra:

1. Go to **Entra ID > Enterprise apps**.

2. Set the application type filter to **All applications**.

3. Open `M365 Tenant Verification for Claude`.

4. Go to **Properties** and click “Delete.”

If your organization moves off the Enterprise plan or enables HIPAA, label blocking isn't available anymore. You can't add labels, and the ones on your list may not be blocked. You can still remove the labels from your list.

## What label blocking doesn't cover

Claude compares your list with the label that Microsoft reports, or the label stored in the document or email attachment. Content that is unlabeled or mislabeled, or whose label Microsoft hasn't recorded yet, may not be blocked.

**Names and details can still appear.** Claude can still see some information about blocked content:

- SharePoint and OneDrive folder listings show a blocked file's name, size, modified time, and link.

- Until Microsoft's search index holds the label, a search can return a blocked file's name, or a blocked email's subject, sender, recipients, and date. Labeled email in Sent Items and Drafts might still appear in a search of the whole mailbox.

- An email that isn't blocked lists its attachments by name, type, and size, including a blocked attachment.

**Some content isn't checked:**

- **Other file types:** for example text files, images, archives, and email messages saved as files.

- **Files inside a folder:** when Claude moves, copies, or deletes a folder, the files inside aren't checked.

- **Other attachments:** images, text files, attached emails, and cloud links are covered only by the email's own label.

- **Other Microsoft 365 content:** calendar events, Teams messages, meeting transcripts, and SharePoint pages and lists. A blocked meeting invitation can still be read as a calendar event.

- **Files given to Claude directly, outside of the connector:** files attached in chat, projects, or Cowork, and local files in Cowork.

- **People outside your tenant:** labels aren't blocked for someone who connects with another tenant's account or a personal Microsoft account, even for a file you shared with them.

- **Pasted, typed, or quoted text:** for example, text copied from a blocked document, or an unlabeled reply, forward, or draft that quotes a blocked email.

- **Linked or embedded content in documents:** only the document's own label is checked.

- **Content Claude creates:** new files and emails.

- **Inbox rules:** a rule Claude creates applies to email that arrives later, including email with a blocked label. The rule can move or copy that email, mark it as read, or set its category or importance. It can't forward, redirect, or delete email. Label blocking still applies when Claude tries to read the email.

- **The add-ins:** see **[What is not covered](https://claude.com/docs/office-agents/sensitivity-labels#what-is-not-covered)**.

**Labels that encrypt content:** add each one you want blocked to your list. Don't rely on the encryption alone to keep the content from Claude.

**A newly applied label** **can take time to register.** Microsoft records labels on its own schedule, including labels from auto-labeling policies and library defaults. Until it does, Claude can read the content.

## Local connector and third-party platforms

The list in Organization settings doesn't apply to these setups, which have their own settings:

- **The local Microsoft 365 connector in Claude Desktop:** see **[Block content by sensitivity label](https://claude.com/docs/third-party/claude-desktop/connectors-m365#block-content-by-sensitivity-label)**.

- **Add-ins that use a third-party platform,** for example through Amazon Bedrock, Google Cloud Vertex AI, Azure AI Foundry, an API key, or a gateway: see **[Use Claude for M365 with third-party platforms](https://claude.com/docs/office-agents/third-party-platforms#admin-feature-controls)**.

Local MCP servers and desktop extensions that people add themselves in Claude Desktop aren't covered either. To stop them for people signed in to your organization, turn off “Allow local MCP servers” and choose “Block all desktop extensions” in **Organization settings > Plugins > Connectors** (beta). A policy on the computer can override these settings. See **[Manage Claude Desktop from Organization settings](https://support.claude.com/en/articles/12622667-enterprise-configuration-for-claude-desktop#h_21135034c8)**.

## Troubleshooting

### A file or email without a blocked label is refused

Claude blocks content when it can't determine the label. For files, check whether the file is encrypted, password-protected, or damaged, and whether the settings under “Before you start” are on. OneNote, Loop, and Whiteboard items are always refused while your list has a label. Claude also can't replace the content of a file when Microsoft reports any label on it.

### A labeled file or email wasn't blocked

- Check that the exact label or sub-label is on your list.

- If you just applied the label, wait a few minutes and try again. If you just changed the list, wait a few minutes.

- Check the settings under “Before you start.” If Microsoft doesn't report a label, the connector can't block it.

## Frequently asked questions

### Does label blocking work with Microsoft Purview data loss prevention?

Label blocking doesn't evaluate your data loss prevention policies, or policies you set for Microsoft Copilot. It only compares labels with your list.

### Can I see which files or emails were blocked?

Claude's audit logs don't include an event for each blocked item. Connecting or disconnecting a tenant, and adding or removing a label, are recorded in your organization's **[audit logs](https://support.claude.com/en/articles/9970975-access-audit-logs)**.

### Does label blocking change people's access in Microsoft 365?

No. People can still open the content in Microsoft 365.


Source: https://support.claude.com/en/articles/12684923-microsoft-365-connector-security-guide

# Microsoft 365 connector security guide

The Microsoft 365 connector is an **Anthropic-hosted integration** that enables Claude to securely access Microsoft 365 services (Outlook, SharePoint, OneDrive, Teams) through user-delegated permissions. Anthropic has completed Microsoft's publisher verification process, associating our verified Microsoft Partner Network account with these applications to confirm our organizational identity.

The Microsoft 365 connector is available on all Claude plans: Free, Pro, Max, Ultra, Team, and Enterprise.

This guide has a section for each account type:

- **Work or school accounts**

- **Personal Microsoft accounts**

## Work or school accounts

The connector operates as a **secure proxy**, and your original Microsoft 365 documents, emails, and files remain in your tenant. The connector retrieves data on-demand during active queries and doesn’t cache file content. Claude Duet also checks your connected apps every few hours and for its morning brief.

For some files and email attachments, Claude can request the original through the connector and save a copy outside Microsoft 365, in the cloud environment or on the computer where Claude is running. This is rolling out gradually and isn't available to every organization. Credentials are encrypted and managed by Anthropic's backend infrastructure. The MCP server itself doesn’t store or manage these credentials. Microsoft's Azure SDK handles the On-Behalf-Of token exchange and caching on a per-user basis for accessing the Graph API.

### Restrict access

The connector provides **multiple layers of access control** to address your security requirements. For detailed information on administration of the Microsoft 365 connector, see **[Set up the Microsoft 365 connector](https://support.claude.com/en/articles/12542951-set-up-the-microsoft-365-connector)**.

**1. Microsoft Entra tenant requirement**

People connecting a work or school account must authenticate with a Microsoft 365 account tied to a Microsoft Entra tenant, on every Claude plan. A Microsoft Entra Global Administrator must complete a one-time consent process before anyone in the tenant can connect. To keep people from approving other apps' access to your Microsoft 365 data themselves, a Global Administrator can choose “Do not allow user consent” under **Entra ID > Enterprise apps > Consent and permissions > User consent settings**.

**2. Organization-level gating (Team and Enterprise plans)**

On Team and Enterprise plans, access to the connector requires a two-step approval process. First, Owners must explicitly enable the Microsoft 365 connector in Claude organization settings by navigating to Organization settings > Connectors > Browse connectors > Add "Microsoft 365." Until this approval is granted, team members have no access.

Second, after the Owner enables the connector, a Microsoft Entra Global Administrator must complete individual authentication and grant consent on behalf of the whole organization before any team members can connect.

**3. Granular permission revocation**

You can selectively disable specific capabilities via Microsoft Entra Admin Center. For example:

| **To restrict**               | **Action**                                                                                                                                 | **Effect**                                                                                                                                                                                                                                               |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| All access                    | Disable connector in Claude organization settings                                                                                          | Complete shutdown                                                                                                                                                                                                                                        |
| Read email                    | Revoke Mail.Read, Mail.ReadBasic, Mail.Read.Shared, Mail.ReadWrite, MailboxFolder.Read, and MailboxItem.Read in Entra                      | Blocks reading email. Because Mail.ReadWrite also allows reading, this also blocks working with drafts and moving or labeling messages.                                                                                                                  |
| Send and organize email       | Revoke Mail.Send, Mail.ReadWrite, and MailboxSettings.ReadWrite in Entra                                                                   | Blocks sending and forwarding email, working with drafts, moving or labeling messages, and changing categories, inbox rules, and automatic replies.                                                                                                      |
| Read Teams chats              | Revoke Chat.Read, Chat.ReadBasic, ChatMember.Read, and ChatMessage.Read in Entra                                                           | Blocks reading Teams chats. Channel messages stay readable unless you also revoke ChannelMessage.Read.All.                                                                                                                                               |
| Send Teams messages           | Revoke ChatMessage.Send, ChannelMessage.Send, and Chat.Create in Entra                                                                     | Blocks Claude from sending Teams messages                                                                                                                                                                                                                |
| OneDrive and SharePoint files | Revoke Files.Read, Files.Read.All, Files.ReadWrite.All, and Sites.Read.All in Entra, and any other Files or Sites permission in your grant | Blocks file search, folder search, file reads, and file write tools. Revoking Sites.Read.All alone isn't enough, because Files.Read.All also covers files stored in SharePoint. Email keeps working, and email attachments stay readable with Mail.Read. |

The connector has no separate setting for OneDrive files or SharePoint files, and file search needs permissions that cover both (Files.Read.All, Files.ReadWrite.All, or Sites.Read.All). Running admin consent again adds back every permission the connector requests, so revoke again any you still want removed. Permissions granted to one user stay after a tenant-wide revoke: they're on the app's User consent tab, and removing them takes Microsoft Graph or PowerShell.

Some Microsoft Graph permissions overlap, so each row lists the permissions the connector now requests for that access. Your grant may include others, so check it too. If your tenant allows user consent, require assignment on both Claude applications so that only an administrator can approve their permissions. Only the people you assign can then use the connector. See **[Restrict who can use the connector](https://support.claude.com/en/articles/12542951-set-up-the-microsoft-365-connector#h_e493840768)** in Set up the Microsoft 365 connector. Tenant-wide changes apply to everyone in your organization, except people with permissions granted to them individually. People can also choose to disable capabilities during a chat by selectively toggling off the connector's tools.

**4. Microsoft Conditional Access**

Your Conditional Access policies apply to the connector, but not always in the way they apply to a user working directly in Microsoft 365. When a user connects, Entra evaluates your policies against their sign-in. Every later request is made by Claude's servers. In our testing, Entra evaluates those requests as coming from **[Anthropic’s outbound IP addresses](https://platform.claude.com/docs/en/api/ip-addresses#outbound-ip-addresses)**, identifying the member and carrying the device recorded when they connected, rather than the member’s current device or network. What that means for each kind of policy:

- **Group-based access**: Supported. Scope your policy to specific security groups, or set **Assignment required** on both Claude applications as described in **[Set up the Microsoft 365 connector](https://support.claude.com/en/articles/12542951-set-up-the-microsoft-365-connector)**.

- **Multi-factor authentication (MFA)**: Supported. MFA is enforced when the member signs in to connect. If your MFA policy doesn't apply to the connector sign-in, for example because it targets specific applications, or has conditions that can skip MFA there, create a separate policy with no conditions that requires MFA for the two Claude applications.

- **Device compliance**: Supported, with a difference in when it's checked. In our testing, the policy is evaluated against the device the member connects from. A device that doesn't meet the policy isn't stopped at the connect screen; its requests fail from the first tool call afterwards. The connection then carries that device record, and ongoing access is checked against the record rather than the device currently in use, until the member next reconnects. Each member's most recent connection is the one that counts. The record is only created if the member's browser can prove the device to Entra, so a compliant device used with a browser profile that isn't signed in to your organization is treated as not compliant. Members who are blocked (`AADSTS53000`) fix it by reconnecting from a device that meets the policy, in a browser signed in to your organization. Keep the policy assigned to the Claude applications; excluding them removes the check.

- **Location and network restrictions**: Not supported. In our testing, the server-side requests always appear to come from Anthropic's IP ranges, wherever the member is, so a policy that limits sign-ins to your network or VPN blocks the connector for every member. The same applies to sign-in frequency policies. Learn how to exclude Anthropic's IP ranges in **[Set up the Microsoft 365 connector](https://support.claude.com/en/articles/12542951-set-up-the-microsoft-365-connector)**.

**Warning:** Don't change a device policy to require a compliant device *or* multi-factor authentication as a workaround. In our testing the MFA proof carries through the stored connection in the same way, so the policy can end up satisfied for every member and the device requirement stops doing anything reliable.

To stop members from connecting a work Microsoft 365 account to a Claude account outside your organization, turn on **[Restrict verified-domain connectors to your enterprise](https://support.claude.com/en/articles/15402193-restrict-verified-domain-connectors-to-your-enterprise)**.

**5. User-level permissions**

- The Microsoft 365 Connector uses **[delegated permissions](https://learn.microsoft.com/en-us/graph/permissions-overview?tabs=http#delegated-permissions)**.

- Users can only access Microsoft 365 data **they already have permission** for

- SharePoint search uses the Sites.Read.All and Files.Read.All permissions. Site-specific permissioning (using *.Selected permissions) is not supported because the underlying search is tenant-wide.

- Users cannot bypass SharePoint sharing settings or folder permissions.

- Users can't access other users' private files or emails. Users can search shared mailboxes they've been granted delegate access to in Microsoft 365, including full access and folder-level delegation. Shared mailbox access remains read-only, via the `Mail.Read.Shared` permission. Email search doesn't reach a user's separate Online Archive (In-Place Archive) mailbox.

- Delegated permissions mean Claude acts with the user's own access. The connector doesn't evaluate your Microsoft Purview data loss prevention (DLP) policies itself.

**6. Token management**

- Refresh tokens expire after 90 days of inactivity by default, requiring re-authentication. This can be customized in Microsoft Entra ID using a token lifetime policy.

- Access tokens typically expire within 60-90 minutes per Microsoft Entra ID defaults and are automatically refreshed.

- Admins or users can revoke access anytime via Microsoft Entra ID.

- The Microsoft 365 Connector doesn’t see or store passwords.

**7. Sensitivity labels (Enterprise plans)**

Owners and Primary Owners can connect a Microsoft Entra tenant and choose Microsoft Purview sensitivity labels to block. The connector then checks SharePoint and OneDrive files, email, and email attachments before it gives Claude the content:

- **Read and change:** the connector refuses a file or email with a blocked label, and one whose label it can't determine. It refuses to replace the content of a file when Microsoft reports any label.

- **Search:** results leave out blocked items only when Microsoft's search index holds the label. Until then, a search can return a blocked file's name, or a blocked email's subject, sender, recipients, and date.

- **Lists:** mail folder lists leave out blocked email, and email whose label the connector can't determine. SharePoint and OneDrive folder lists still show a blocked file's name, size, modified time, and link.

- **Where the check runs:** for a SharePoint or OneDrive file, the connector reads the label before it downloads the file. Microsoft's search results can include a short excerpt of a file. The connector removes it before Claude sees it. For an email or an attachment, the connector's server retrieves the item to read its label, then withholds it from Claude if it's blocked or its label can't be determined.

- **Scope:** labels are blocked for everyone who connects with a work or school account from the tenant. They aren't blocked for people who connect from another tenant or with a personal account.

- **Not checked and not blocked:** file types other than Office, PDF, and MP4 (such as text files, images, and archives), image and text attachments on email that isn't blocked, calendar events, Teams messages, meeting transcripts, SharePoint pages and lists, files inside a folder that Claude moves, copies, or deletes, quoted text in replies, and content Claude creates.

- See **[Block files and email from Claude by sensitivity label](https://support.claude.com/en/articles/18549037-block-files-and-email-from-claude-by-sensitivity-label)**.

### Security architecture summary

**Authentication flow**

- **OAuth 2.0 On-Behalf-Of (OBO):** Industry-standard delegated authentication

- **PKCE protection**: Public client uses Proof Key for Code Exchange to prevent authorization code interception

- **Two-stage token exchange**: User authenticates to obtain access token for MCP server, then MCP server exchanges it for Graph API access using OBO flow with confidential client credentials. In this flow, not even the user or their Claude client has access to the OBO tokens. Only the MCP server can access and use tokens with access to the user’s data via the Microsoft Graph API.

- **No credential storage**: Users never share Microsoft passwords with Anthropic

- **Encrypted token storage**: Access and refresh tokens are encrypted while cached by the Claude backend

**Data flow**

- Documents and other content are retrieved **during active queries and when Claude Duet checks your connected apps**

- **Tool call results** from the connector that are **part of stored chats are retained**

- **The user who requested the Claude chat** can see the tool call results and Claude’s response incorporating the data

- **Other users shared on the chat** can only see Claude’s response incorporating the result of the tool call. Members of your organization may also be able to open Microsoft 365 files that Claude gave you in the chat.

- Each request creates a fresh data flow which is cleaned up after the response is returned. This doesn't remove a copy of a file that Claude has saved.

- A saved copy is outside Microsoft 365. Changing a DLP policy, a retention policy, or someone's access in Microsoft 365, or deleting the file there, doesn't change the copy.

- If your organization uses **[inference hooks](https://platform.claude.com/docs/en/manage-claude/inference-hooks)**, a hook sees a saved file's name and path, not its contents. It can then see text Claude reads from the file.

- Claude can save a copy even when the "File downloads from connectors" setting is off.

- Cowork in the cloud is off by default on Enterprise plans. With it off, Claude can still save a copy in another cloud environment or on the computer where Claude is running.

**Multi-tenant isolation**

- Microsoft Entra tenants are **cryptographically separated** from each other using a common-scoped multi-tenant configuration

- Multi-tenant isolation is cryptographically enforced through digitally signed access tokens that bind each user to their organization’s tenant

### Available capabilities

**Read and search tools**

The Required permission columns in the tables below show the main permissions each tool uses. Tools that work with dates or times also use MailboxSettings.Read, when granted, for the user's time zone. Admin consent grants every permission in the Permissions list below, so use that list for a permissions request.

The connector provides **read-only** access to:

| **Tool**                      | **Description**                                                                                      | **Required permission**                                                                                                                                                                                                                                                                                                                                                                       |
| ----------------------------- | ---------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `sharepoint_search`           | Search SharePoint documents and pages                                                                | Files.Read.All, Sites.Read.All                                                                                                                                                                                                                                                                                                                                                                |
| `sharepoint_folder_search`    | Find SharePoint folders by name                                                                      | Files.Read.All, Sites.Read.All                                                                                                                                                                                                                                                                                                                                                                |
| `outlook_email_search`        | Search email with sender/date filters                                                                | Mail.Read (Mail.Read.Shared for shared mailboxes)                                                                                                                                                                                                                                                                                                                                             |
| `outlook_calendar_search`     | Search calendar events                                                                               | Calendars.Read (Calendars.Read.Shared for shared calendars)                                                                                                                                                                                                                                                                                                                                   |
| `find_meeting_availability`   | Find available meeting times                                                                         | Calendars.Read.Shared                                                                                                                                                                                                                                                                                                                                                                         |
| `outlook_find_available_time` | Find open times for a meeting with other people                                                      | Calendars.Read.Shared                                                                                                                                                                                                                                                                                                                                                                         |
| `chat_message_search`         | Search Teams chat and channel messages                                                               | Chat.Read, ChannelMessage.Read.All                                                                                                                                                                                                                                                                                                                                                            |
| `teams_list_chats`            | List the user's Teams chats                                                                          | Chat.Read                                                                                                                                                                                                                                                                                                                                                                                     |
| `teams_list_teams`            | List the teams the user belongs to                                                                   | Team.ReadBasic.All                                                                                                                                                                                                                                                                                                                                                                            |
| `teams_list_channels`         | List the channels in a team                                                                          | Channel.ReadBasic.All                                                                                                                                                                                                                                                                                                                                                                         |
| `teams_list_channel_messages` | Read messages in a Teams channel                                                                     | ChannelMessage.Read.All                                                                                                                                                                                                                                                                                                                                                                       |
| `search_people`               | Find people by name or email address                                                                 | People.Read                                                                                                                                                                                                                                                                                                                                                                                   |
| `get_me`                      | Read the signed-in user's own profile                                                                | User.Read                                                                                                                                                                                                                                                                                                                                                                                     |
| `get_granted_scopes`          | List the Microsoft Graph permissions the connector has for the signed-in user                        | None                                                                                                                                                                                                                                                                                                                                                                                          |
| `read_resource`               | Read files, SharePoint pages, emails, calendar events, Teams messages, or meeting transcripts by URI | Depends on what it reads:<br>     Files: Files.Read.All<br>SharePoint pages: Sites.Read.All<br>Email: Mail.Read (Mail.Read.Shared for shared mailboxes)<br>Calendar events: Calendars.Read (Calendars.Read.Shared for shared calendars)<br>Teams chats: Chat.Read<br>Teams channels: ChannelMessage.Read.All<br>Meeting transcripts: OnlineMeetings.Read and OnlineMeetingTranscript.Read.All |

**Write tools**

| **Tool**                         | **Description**                                      | **Required permission**   |
| -------------------------------- | ---------------------------------------------------- | ------------------------- |
| `outlook_send_mail`              | Send an email as the user                            | Mail.Send                 |
| `outlook_forward_mail`           | Forward an existing message                          | Mail.Send                 |
| `outlook_send_draft`             | Send an existing draft                               | Mail.Send                 |
| `outlook_trash_thread`           | Move a conversation to Deleted Items                 | Mail.ReadWrite            |
| `outlook_untrash_thread`         | Restore a conversation from Deleted Items            | Mail.ReadWrite            |
| `outlook_batch_delete_messages`  | Move multiple messages to Deleted Items              | Mail.ReadWrite            |
| `outlook_create_draft`           | Create a draft email                                 | Mail.ReadWrite            |
| `outlook_create_reply_draft`     | Create a reply draft on a message                    | Mail.ReadWrite            |
| `outlook_create_reply_all_draft` | Create a reply-all draft on a message                | Mail.ReadWrite            |
| `outlook_update_draft`           | Update an existing draft                             | Mail.ReadWrite            |
| `outlook_delete_draft`           | Move a draft to Deleted Items                        | Mail.ReadWrite            |
| `outlook_create_label`           | Create a category in the master list                 | MailboxSettings.ReadWrite |
| `outlook_update_label`           | Rename or recolor a category                         | MailboxSettings.ReadWrite |
| `outlook_delete_label`           | Remove a category from the master list               | MailboxSettings.ReadWrite |
| `outlook_modify_labels`          | Add/remove categories on one message                 | Mail.ReadWrite            |
| `outlook_modify_thread_labels`   | Add/remove categories across a thread                | Mail.ReadWrite            |
| `outlook_batch_modify_labels`    | Add/remove categories on multiple messages           | Mail.ReadWrite            |
| `outlook_create_event`           | Create a calendar event                              | Calendars.ReadWrite       |
| `outlook_update_event`           | Update an existing event                             | Calendars.ReadWrite       |
| `outlook_delete_event`           | Delete a calendar event                              | Calendars.ReadWrite       |
| `outlook_respond_to_event`       | Accept, decline, or tentatively accept an invitation | Calendars.ReadWrite       |
| `outlook_set_vacation`           | Set the automatic-reply (out-of-office) message      | MailboxSettings.ReadWrite |
| `outlook_create_filter`          | Create an inbox rule                                 | MailboxSettings.ReadWrite |
| `outlook_delete_filter`          | Delete an inbox rule                                 | MailboxSettings.ReadWrite |
| `sharepoint_upload_file`         | Create a new file in a library or folder             | Files.ReadWrite.All       |
| `sharepoint_update_file`         | Replace an existing file's content                   | Files.ReadWrite.All       |
| `sharepoint_create_folder`       | Create a new folder                                  | Files.ReadWrite.All       |
| `sharepoint_rename_item`         | Rename a file or folder                              | Files.ReadWrite.All       |
| `sharepoint_move_item`           | Move a file or folder                                | Files.ReadWrite.All       |
| `sharepoint_copy_item`           | Copy a file or folder                                | Files.ReadWrite.All       |
| `sharepoint_delete_item`         | Delete a file or folder (to recycle bin)             | Files.ReadWrite.All       |
| `teams_send_chat_message`        | Send a message in an existing Teams chat             | ChatMessage.Send          |
| `teams_send_channel_message`     | Post or reply in a Teams channel                     | ChannelMessage.Send       |
| `teams_reply_channel_message`    | Reply in a Teams channel thread                      | ChannelMessage.Send       |
| `teams_create_chat`              | Start a new Teams chat                               | Chat.Create               |

**Note:** The `sharepoint_*` file tools also work in OneDrive, wherever the user already has edit access. OneDrive for Business stores files in a SharePoint library, so the same tools cover both. `sharepoint_delete_item` moves the file or folder, including its contents, to the recycle bin. It doesn’t delete it permanently.

**Note:** On Team and Enterprise plans, users can't choose **Always allow** for the following tools, unless an admin has set that tool to **Always allow** on or after November 9, 2026:

- `outlook_send_mail`

- `outlook_forward_mail`

- `outlook_send_draft`

- `outlook_create_event`

- `outlook_update_event`

- `outlook_delete_event`

- `outlook_respond_to_event`

- `outlook_set_vacation`

- `teams_send_chat_message`

- `teams_send_channel_message`

- `teams_reply_channel_message`

This limit doesn't apply to organizations that added the Microsoft 365 connector for the first time after November 9, 2026. There, admins can set each of these tools to **Always allow**, **Always ask** (previously Needs approval), or **Blocked**, as for any other write tool. Removing the connector and adding it again usually keeps the organization's original install date, so it usually doesn't change whether the limit applies. Admins in other organizations who see a notice about these tools can set them to **Always allow** now in **Review write tools**, in **Review tool restrictions**, or on the **Tools** tab. The limit ends right away for each tool an admin sets to **Always allow**, and users can then choose **Always allow** for it. Some users may have chosen **Always allow** for that tool in the past. That earlier choice can take effect right away, so Claude can stop asking them. Claude asks everyone else by default until they choose it.

If the organization has more than one Microsoft 365 connector, the tool must be saved on each one. An **Always allow** saved before November 9, 2026 doesn't end the limit until an admin saves it again. For the rest of these tools, users must still approve each use until the limit is removed on or after December 9, 2026. Any of these tools an admin hasn't set by then will change to **Always ask**, unless the whole connector is set to **Blocked**.

Organizations that have enabled HIPAA aren't part of these changes to default blocks and limits: they don't get a notice, and neither setting **Always allow** nor adding the connector for the first time ends this limit.

In Cowork, users can choose **Always allow** only when the organization setting **Allow “Always allow” for connector tools** is on. Changes an admin saves apply right away. A tool set to **Always allow** turns on right away if it was blocked by default. With **Always allow**, Claude may use a tool without asking anyone first, including in “Automatically approve” mode and in some scheduled tasks, such as a cloud scheduled task set to “Automatically approve” or a Claude Code routine. Scheduled tasks in the cloud may wait for approval or finish without tools on **Always ask**. On Free, Pro, Max, and Ultra plans, users can choose **Always allow** for these tools.

Write tools start on in organizations that added the connector for the first time after November 9, 2026, and may already be on in others. Admins can block them. When write tools are on, the connector also exposes write tools for sending and organizing email, managing drafts and calendar events, updating mailbox settings, creating and updating files in OneDrive and SharePoint, and sending Teams messages.

In organizations that added the connector before the Teams write tools launched in September 2026, Admins can set each Teams write tool individually in **[Organization settings > Connectors](https://claude.ai/admin-settings/connectors)** within “Microsoft 365”. If a Teams write tool is blocked by default, setting the connector's default restriction to No restriction doesn't turn it on. Claude can send messages in Teams but can't change Teams settings, memberships, or permissions.

Write tools include the following built-in safeguards:

**Attribution.** Emails Claude sends include an attribution header identifying them as agent-initiated. File writes, calendar writes, and Teams messages aren't currently tagged.

**Rate limits.** Per-user limits apply to writes, sends, and recipients.

**Attachment restriction.** Attachments aren't supported in any write tool—sending, forwarding, and drafting all reject messages with attachments.

**Blocked by default until at least December 9, 2026.** Organizations that used the connector before write tools or the Teams write tools launched have some write tools blocked by default. Admins can choose a setting for each of these tools now in **[Organization settings > Connectors](https://claude.ai/admin-settings/connectors)**.

On or after December 9, 2026, any of these tools that an admin hasn't changed will be set to **Always ask**, unless the whole connector is set to **Blocked**. If one of these tools is among the 11 Outlook, Calendar, and Teams tools with a limit that Anthropic will remove on or after that date, admins can set it to **Always allow** now. It turns on right away.

Once it's saved on each of the organization's Microsoft 365 connectors, the limit ends for that tool, and members can choose **Always allow** for it. Claude may then use it without asking anyone first, including in “Automatically approve” mode and in some scheduled tasks, such as a cloud scheduled task set to “Automatically approve” or a Claude Code routine. Scheduled tasks in the cloud may wait for approval or finish without tools on **Always ask**. Organizations that have enabled HIPAA aren't part of these changes to default blocks and limits.

**Confirmation required.** Outside "Automatically approve" and "Skip all approvals" modes, in chat and Cowork, Claude asks the user to confirm before it sends or forwards an email, sends a Teams message, creates, changes, deletes, or responds to a calendar event, or sets an automatic reply. In **["Automatically approve" mode](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork#h_c274f6c9b5)**, these actions can run without asking the user, unless an automated check flags them as risky or the user’s organization requires approval. The check can miss risky actions. To approve them, the user can use Manual or set the tool's permission to **["Always ask"](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork#h_c274f6c9b5)** if that option is available. On Team and Enterprise plans, users can't choose **Always allow** for these tools, unless an admin has set that tool to **Always allow** on or after November 9, 2026. Otherwise the user confirms each use. The exception is organizations that added the Microsoft 365 connector for the first time after November 9, 2026. There, admins can set each of these tools to **Always allow**, **Always ask**, or **Blocked**, and when an admin sets a tool to **Always allow**, each user can choose **Always allow** for it.

In Cowork, users can choose **Always allow** for these tools only when the organization setting **Allow “Always allow” for connector tools** is on. Removing the connector and adding it again usually keeps the organization's original install date, so it usually doesn't change whether the limit applies. In other organizations, admins who see a notice about these tools can set them to **Always allow** now. The limit ends right away for each tool an admin sets to **Always allow**, and each user can then choose **Always allow** for it.

Some users may have chosen **Always allow** for that tool in the past. That earlier choice can take effect right away, so Claude can stop asking them. If the organization has more than one Microsoft 365 connector, the tool must be saved on each one. For the rest of these tools, users must still confirm each use until the limit is removed on or after December 9, 2026.

With **Always allow**, Claude may use a tool without asking anyone first, including in “Automatically approve” mode and in some scheduled tasks, such as a cloud scheduled task set to “Automatically approve” or a Claude Code routine. On Free, Pro, Max, and Ultra plans, outside "Automatically approve" mode, Claude asks by default, and each user can choose **Always allow** for any of these tools. Claude then uses that tool without asking them.

Organizations that have enabled HIPAA aren't part of these changes to default blocks and limits.

### Permissions list

**Basic permissions**

- **[User.Read](https://learn.microsoft.com/en-us/graph/permissions-reference#userread)** - Sign in and read user profile (basic requirement)

- **[openid](https://learn.microsoft.com/en-us/graph/permissions-reference#openid)** - Sign in with organizational account

- **[offline_access](https://learn.microsoft.com/en-us/graph/permissions-reference#offline_access)** - Maintain access to data

- **[email](https://learn.microsoft.com/en-us/graph/permissions-reference#email)** - View email address

- **[profile](https://learn.microsoft.com/en-us/graph/permissions-reference#profile)** - View basic profile information

**Mail permissions**

- **[Mail.Read](https://learn.microsoft.com/en-us/graph/permissions-reference#mailread)** - Read user mail (required for email tools/resources)

- **[Mail.ReadBasic](https://learn.microsoft.com/en-us/graph/permissions-reference#mailreadbasic)** - Read user mail metadata (alternative for limited functionality)

- **[Mail.Read.Shared](https://learn.microsoft.com/en-us/graph/permissions-reference#mailreadshared)** - Read user and shared mail

- **[MailboxFolder.Read](https://learn.microsoft.com/en-us/graph/permissions-reference#mail-permissions)** - Read a user's mailbox folders

- **[MailboxItem.Read](https://learn.microsoft.com/en-us/graph/permissions-reference#mail-permissions)** - Read a user's mailbox items

- **[MailboxSettings.Read](https://learn.microsoft.com/en-us/graph/permissions-reference#mailboxsettingsread)** - Read mailbox settings, like the user's time zone

**Calendar permissions**

- **[Calendars.Read](https://learn.microsoft.com/en-us/graph/permissions-reference#calendarsread)** - Read user calendars and events

- **[Calendars.Read.Shared](https://learn.microsoft.com/en-us/graph/permissions-reference#calendarsreadshared)** - Read calendars user can access, including shared

**User directory**

- **[User.ReadBasic.All](https://learn.microsoft.com/en-us/graph/permissions-reference#userreadbasicall)** - Read basic profiles of all users

- **[People.Read](https://learn.microsoft.com/en-us/graph/permissions-reference#peopleread)** - Find people in the organization, for example to start a chat with them

**Chat permissions**

- **[Chat.Read](https://learn.microsoft.com/en-us/graph/permissions-reference#chatread)** - Read user chat messages

- **[Chat.ReadBasic](https://learn.microsoft.com/en-us/graph/permissions-reference#chatreadbasic)** - Read user chat metadata (alternative for limited functionality)

- **[ChatMember.Read](https://learn.microsoft.com/en-us/graph/permissions-reference#chatmemberread)** - Read the members of chats

- **[ChatMessage.Read](https://learn.microsoft.com/en-us/graph/permissions-reference#chatmessageread)** - Read user chat messages (more specific than Chat.Read)

**Channel permissions**

- **[Team.ReadBasic.All](https://learn.microsoft.com/en-us/graph/permissions-reference#teamreadbasicall)** - Read the names and descriptions of teams

- **[Channel.ReadBasic.All](https://learn.microsoft.com/en-us/graph/permissions-reference#channelreadbasicall)** - Read the names and descriptions of channels

- **[ChannelMessage.Read.All](https://learn.microsoft.com/en-us/graph/permissions-reference#channelmessagereadall)** - Read channel messages

**Meeting permissions**

- **[OnlineMeetings.Read](https://learn.microsoft.com/en-us/graph/permissions-reference#onlinemeetingsread)** - Read online meetings

- **[OnlineMeetingTranscript.Read.All](https://learn.microsoft.com/en-us/graph/permissions-reference#onlinemeetingtranscriptreadall)** - Read meeting transcripts

**Files permissions**

- **[Files.Read](https://learn.microsoft.com/en-us/graph/permissions-reference#filesread)** - Read user files

- **[Files.Read.All](https://learn.microsoft.com/en-us/graph/permissions-reference#filesreadall)** - Read all files user can access

**Sites permissions**

- **[Sites.Read.All](https://learn.microsoft.com/en-us/graph/permissions-reference#sitesreadall)** - Read items in all site collections

**Write permissions**

Requested as part of the updated consent set; used only when write tools are enabled:

- **[Mail.Send](https://learn.microsoft.com/en-us/graph/permissions-reference#mailsend)** - Send and forward email

- **[Mail.ReadWrite](https://learn.microsoft.com/en-us/graph/permissions-reference#mailreadwrite)** - Create, update, and delete drafts; move and label messages

- **[Calendars.ReadWrite](https://learn.microsoft.com/en-us/graph/permissions-reference#calendarsreadwrite)** - Create, update, delete, and respond to calendar events

- **[Files.ReadWrite.All](https://learn.microsoft.com/en-us/graph/permissions-reference#filesreadwriteall)** - Create, update, and delete files and folders in OneDrive and SharePoint

- **[MailboxSettings.ReadWrite](https://learn.microsoft.com/en-us/graph/permissions-reference#mailboxsettingsreadwrite)** - Manage categories, inbox rules, and automatic replies

- **[ChatMessage.Send](https://learn.microsoft.com/en-us/graph/permissions-reference#chatmessagesend)** - Send a Teams chat message on the user's behalf

- **[ChannelMessage.Send](https://learn.microsoft.com/en-us/graph/permissions-reference#channelmessagesend)** - Post or reply in a Teams channel

- **[Chat.Create](https://learn.microsoft.com/en-us/graph/permissions-reference#chatcreate)** - Start a new Teams chat on the user's behalf

**Sensitivity label setup**

Connecting a tenant for sensitivity labels is a separate sign-in for a Microsoft Entra administrator. It uses `openid`, `profile`, [`User.Read`](https://learn.microsoft.com/en-us/graph/permissions-reference#userread), and `SensitivityLabel.Read`, to check the administrator's role and read the tenant's list of labels. It doesn't read files or email. The connector's own label checks need no permissions beyond the ones in this list.

### Current limitations

- **Teams write access is limited to messaging**: Claude can send a chat message, post or reply in a channel, or start a new chat, but can't modify Teams settings, memberships, or permissions.

- **User-level access only**: Access with service principal authentication is not supported.

- **Online Archive mailboxes aren't searched**: email search covers each user's primary mailbox, including its Archive folder, and any shared mailboxes they can access. It doesn't cover the separate Online Archive mailbox (also called the In-Place Archive), so messages that a retention policy has moved there won't appear in results.

### Frequently asked questions

**Can we test with a small pilot group before enterprise-wide rollout?**

Yes. The recommended approach is to use app assignment to restrict who can use the connector:

- Enable the connector (Team and Enterprise Owners enable it in organization settings; individual plan users can connect directly).

- Microsoft Entra Admin completes pre-consent setup

- Use Microsoft Entra Enterprise App assignment to restrict access to specific users or groups (e.g., assign only "IT Security Test Group" to the app).

- Expand groups progressively for gradual deployment

**How do we ensure no data leakage occurs between our organization and others in the multi-tenant environment?**

Multi-tenant isolation ensures complete separation:

- Server uses the common tenant configuration to accept tokens from any Microsoft Entra ID tenant

- Each user's token contains their organization's tenant ID (tid claim) which is validated

- Graph API tokens obtained through OBO are automatically scoped to the user and their tenant

- Cross-tenant token access is prevented cryptographically by the design of Microsoft Graph’s OAuth 2.0 implementation.

**What happens if someone tries to connect with a personal Microsoft account?**

It depends on which option they choose:

- **Work or school option:** Signing in with a personal account gives an authentication error.

- **Personal account option:** On Free, Pro, Max, and Ultra plans, people can connect a personal account here. This option isn't shown on Team and Enterprise plans.

Learn more about **[personal Microsoft accounts](https://support.claude.com/en/articles/15183774-connect-to-microsoft-365#h_cffabf2c6c)**.

**Do you have audit logging for compliance?**

Yes. All Graph API calls made by the connector are logged in your organization's Microsoft 365 audit log, which you can access through the M365 Compliance Center. These logs show the timestamp, user, operation performed, and resource accessed, with retention periods matching your Microsoft 365 audit policy. Additionally, Anthropic logs authentication and tool execution events. Content that label blocking refuses isn't recorded as a separate event in Claude's audit logs. For Enterprise organizations, connecting or disconnecting a Microsoft Entra tenant and changing blocked labels are recorded in your organization's audit logs.

**Can we revoke access if we discover unauthorized usage?**

There are multiple revocation methods:

- **Individual:** Users disconnect from their connectors

- **Admin-level**: On Team and Enterprise plans, Owners disable the connector in Claude organization settings (all team members affected).

- **Permission-level**: Revoke specific permissions in Microsoft Entra Admin Center

- **Tenant-level**: Revoke all permissions in Microsoft Entra Admin Center

---

## Personal Microsoft accounts

On Free, Pro, Max, and Ultra plans, people can connect a personal Microsoft account, such as an Outlook.com, Hotmail, Live, or MSN account. This option isn't shown on Team and Enterprise plans. Learn more in **[Connect to Microsoft 365](https://support.claude.com/en/articles/15183774-connect-to-microsoft-365)**.

- **Separate applications:** Personal accounts use their own Microsoft applications, which accept only personal accounts. Your tenant's applications and consent aren't involved.

- **Consent:** Each person consents for their own account. There's no admin step, and Microsoft Entra controls such as Conditional Access and app assignment don't apply.

- **Tools:** Personal accounts get the tools in Available capabilities, except the Teams tools, `chat_message_search`, `find_meeting_availability`, `outlook_find_available_time`, `outlook_create_filter`, `outlook_delete_filter`, and `outlook_set_vacation`. `read_resource` can't read Teams content, SharePoint sites or pages, or meeting transcripts. The `sharepoint_*` tools work on the person's own OneDrive, including shared items they've added to it, and don't use `Sites.Read.All`.

- **Write tools:** There's no admin setting, so write tools are available once connected. Attribution, rate limits, and the attachment restriction still apply. The "Always allow" limits in Available capabilities don't apply to personal accounts.

- **Permissions:** Personal accounts request these Microsoft Graph permissions: `User.Read`, `offline_access`, `Mail.Read`, `Mail.ReadWrite`, `Mail.Send`, `MailboxSettings.Read`, `MailboxSettings.ReadWrite`, `Calendars.Read`, `Calendars.ReadWrite`, `Files.Read.All`, `Files.ReadWrite.All`, and `People.Read`. Sign-in also requests `openid` and `email`, so Claude receives the account's email address.

- **Terms:** On Free, Pro, Max, and Ultra plans, this connection falls under Anthropic's **[Consumer Terms of Service](https://www.anthropic.com/legal/consumer-terms)** and **[Privacy Policy](https://www.anthropic.com/legal/privacy)**.

- **Access removal:** People disconnect from their connectors and can remove the permission in their Microsoft account.

- **Data handling:** The connector retrieves data on demand and doesn't cache file content. For some files and email attachments, Claude can request the original through the connector and save a copy outside Microsoft 365, in the cloud environment or on the computer where Claude is running. This is rolling out gradually and isn't available to everyone. Your original email and files stay in your Microsoft account, but content Claude retrieves becomes part of your chat. Credentials are encrypted and managed by Anthropic's backend infrastructure, and the connector doesn’t see or store passwords. Tool call results in stored chats are retained.

---

## Certifications

Anthropic has the following certifications:

- SOC 2 Type II (annual audit)

- ISO 27001 certified

- DPA available on Team and Enterprise plans

---

## Additional resources

- **[Set up the Microsoft 365 connector](https://support.claude.com/en/articles/12542951-)**

- **[Connect Claude to Microsoft 365](https://support.claude.com/en/articles/15183774)**

- **[Overview of Microsoft Graph permissions: Delegated permissions](https://learn.microsoft.com/en-us/graph/permissions-overview?tabs=http#delegated-permissions)**

- **[Microsoft 365 connector for Claude: architecture and data flows (Anthropic Trust Center)](https://trust.anthropic.com/resources?s=z7e632bdv3hjh3j4bufuzn&name=microsoft-365-connector-for-claude:-architecture-and-data-flows)**

- **[Block files and email from Claude by sensitivity label](https://support.claude.com/en/articles/18549037-block-files-and-email-from-claude-by-sensitivity-label)**


Source: https://support.claude.com/en/articles/13454812-use-interactive-connectors-in-claude

# Use interactive connectors in Claude

Interactive connectors are available for all users on Claude, Cowork, Claude Desktop, and Claude for iOS/Android. The side panel, full-site views, and opening or pinning interactive connectors from Claude’s navigation are rolling out on the web and in Claude Desktop to accounts with the new Claude experience. They aren’t available on Claude Mobile yet.

## What are interactive connectors?

Some connectors can now display live, interactive apps directly within your Claude conversations. Instead of returning text-only responses, these connectors render interfaces—like analytics dashboards, task boards, or design tools—that you can interact with without leaving the chat.

For example, you might ask Claude about your project status, and instead of just describing it, Claude opens your Asana board right in the conversation. You can check off tasks, update statuses, and keep chatting with Claude—all in one place.

Some interactive connectors can also open a tool’s site in Claude. You can make changes yourself or ask Claude to make them. Each connector’s developer chooses which of these views and actions to support, so what you see varies by connector.

Claude can also generate its own custom visuals—diagrams, charts, and simple interactive elements built from scratch for your question. When a connected service offers an interactive interface that handles your request, like an MCP app, Claude will use it. Custom visuals fill the gaps when no connector interface fits what you’re asking for.

For more on Claude-generated visuals, see **[Custom visuals in chat](https://support.claude.com/en/articles/13979539-custom-visuals-in-chat)**.

---

## How interactive connectors appear

Interactive connectors display in three ways:

**Inline cards** are compact components embedded directly in the conversation. They're ideal for quick summaries, confirmations, and single actions—like a status update or a message draft ready to send.

**Side panel** keeps the interactive connector open beside your chat, so you can keep chatting and watch it update. Expand it to full screen from the panel’s title bar.

**Fullscreen view** provides an immersive interface for complex interactions like data visualizations, document editing, or detailed project views. The conversation input remains available so you can continue talking to Claude while interacting with the connector.

If you need to ask Claude to modify something, refine a result, or navigate to a different context, type in the conversation input—Claude can interpret your request and update the interface accordingly. Claude can only take actions the connector’s developer has made available. You approve these actions the same way you approve any connector’s actions.

## Interact with connectors

You can interact directly with elements inside the connector:

- Filter, sort, or drill into data

- Toggle settings, check boxes, or make selections

- Confirm and execute actions (mark complete, send, save)

- Expand and collapse content sections

- Ask Claude to make changes in the interactive connector you have open

If you need to ask Claude to modify something, refine a result, or navigate to a different context, type in the conversation input—Claude can interpret your request and update the interface accordingly.

## Open and pin interactive connectors

You can open a supported interactive connector from Claude's navigation without asking Claude first, and pin it to your sidebar. If you see your library in the sidebar, follow these steps:

**To open an interactive connector:**

1. Open your library. If you see tabs, select "Artifacts."

2. Select the connector's tile. If it doesn't have one, click "New" in the top right, then "More templates" or "More," and select the connector.

When an interactive connector is open full page, ask Claude about it in the box at the bottom, or work in it yourself.

**To pin an interactive connector:**

1. Hover over your library in the sidebar and click "+."

2. Select "Pin to sidebar."

Some Free accounts don't have the "+," and health and banking apps can't be pinned yet.

**Note:** Pins are saved per browser, so a pin you add on the web doesn’t appear in Claude Desktop.

## Which connectors are interactive?

In the **[Connectors Directory](https://claude.ai/directory)**, connectors with this capability are marked with an "Interactive” badge. Current interactive connectors include:

- **Amplitude** — View and interact with analytics dashboards

- **Asana** — Manage tasks and project boards

- **Box** — Work with documents and files

- **Canva** — Create and edit designs

- **Clay** — Manage contacts and outreach

- **Figma** — Review and annotate designs

- **Hex** — Explore data and notebooks

- **Slack** — Draft and send messages

We’re adding support for more interactive connectors over time.

## Get started with interactive connectors

1. Navigate to the **[Connectors Directory](https://claude.ai/directory)**.

2. Look for connectors marked with the "Interactive" badge.

3. Connect and authenticate with the connector.

4. Start a conversation with Claude and ask about something the connector handles—the interactive elements will appear automatically when relevant.

**Note:** Interactive connectors are default on when you have the relevant connector enabled. No additional setup is needed.

## Considerations for Team and Enterprise plans

### Can Team and Enterprise owners control interactive connectors separately from standard connectors?

Yes. Team and Enterprise owners can disable the specific tool calls that render interactive connectors within **[Organization settings > Connectors](https://claude.ai/admin-settings/connectors)**. This does not disable the connector itself — text-based tool functionality continues to work normally.

---

## Permissions and security

### How are interactive connectors secured?

In-chat views run in sandboxed iframes with strict Content Security Policies. All communication between the interface and Claude uses auditable JSON-RPC messaging. Servers must predeclare which external domains they need, and the host can review HTML content before rendering.

### Do interactive connectors require additional permissions beyond the connector itself?

Interactive connectors use the same permissions you granted when connecting the tool.

### Who provides interactive connectors?

Third-party interactive connectors are provided by the connector’s developer, who is responsible for the content shown.

### Can interactive connectors make purchases or financial transactions?

No. Purchases through a connector's in-chat views aren't supported.

---

## Troubleshooting

### The interface isn't appearing

- Check that the connector is connected and enabled for your current conversation.

- Try starting a new conversation and asking Claude a question that the connector handles.

### The connector isn't responding to interactions

- Check your internet connection.

- Try refreshing the page or restarting Claude Desktop.

- If the issue persists, disconnect and reconnect it from **[your connectors](https://claude.ai/customize/connectors/yours)**.

### I want to disable interactive connectors

- **Team and Enterprise users:** Ask your organization owner to disable the relevant tool calls in **[Organization settings > Connectors](https://claude.ai/admin-settings/connectors)**.

- **Individual users:** You can disable specific connector tools via the "Search and tools" menu in your conversation.

---

## I'm a developer. Where can I learn about building MCP Apps?

MCP Apps is the open-source extension to the Model Context Protocol that powers interactive apps. If you are building your own interactive connector, note that it must meet additional design, security, and testing requirements. For details, see **[Submitting to the Connectors Directory](https://claude.com/docs/connectors/building/submission)** on Claude Docs.


Source: https://support.claude.com/en/articles/15936181-get-started-with-1password-for-claude

# Get started with 1Password for Claude

1Password for Claude lets Claude complete browser tasks that require signing in, using logins you've stored in 1Password. 1Password fills the credential directly on the page, so Claude never sees your password or one-time code.

1Password for Claude is in beta for paid plans (Pro, Max, Ultra, Team, Enterprise) using Claude Desktop on macOS. It's available to 1Password customers on individual, family, and business plans, and requires Claude in Chrome. 1Password for Claude is off by default for Team and Enterprise plans. In Claude Duet, you can use 1Password without Claude Desktop, Claude in Chrome, or a Mac. For now, you need a personal or family 1Password account, and you can connect it only in the United States and its territories.

## How it works

When Claude reaches a login page during a task, it requests the credential from 1Password instead of asking you to type it. 1Password shows you exactly which item Claude is requesting, and you approve, swap, or deny the request in a single prompt confirmed with biometrics.

After you approve, 1Password fills the login directly on the page. Claude knows which login it used, but the password and any one-time code never enter Claude's context or memory. Access is scoped to the current task and ends when the task is complete.

After filling a login, 1Password checks that no credentials were exposed on the page. If a submission fails, 1Password clears the filled values before returning control.

## Requirements

To use 1Password for Claude outside Claude Duet, you'll need:

- A Mac

- **[Claude Desktop](https://support.claude.com/en/articles/10065433)**

- **[Claude in Chrome](https://support.claude.com/en/articles/12012173)**

- A 1Password account (individual, family, or business plan)

- **[The 1Password desktop app](https://1password.com/downloads/mac)**

- **[The 1Password browser extension](https://1password.com/downloads/browser-extension)**

If you're on a Team or Enterprise plan, an Owner must also enable the integration for your organization. See **Enable 1Password for Claude for your organization** below.

## Connect 1Password to Claude

Once the requirements are in place, you can set up 1Password from a few places in Claude:

- A banner in Claude Desktop when 1Password is detected

- An in-chat prompt that appears when a task needs a login

- By going to the connectors page in Claude Desktop and clicking “Connect” next to 1Password.

## Enable 1Password for Claude for your organization

1Password for Claude is off by default for Team and Enterprise organizations. To enable it:

1. Sign in to Claude with your Owner or Primary Owner account.

2. Navigate to **[Organization settings > Capabilities](https://claude.ai/admin-settings/browser-extension)** and scroll to **Browser access**.

3. Turn on **Claude in Chrome** if it isn't already on.

4. Under **Claude in Chrome**, turn on **Password managers**.

**Note:** If you don't find **Browser access**, your organization has the older layout. Select "Claude in Chrome" in the **Organization settings** menu instead. There, the toggle is labeled **Enable for your team**, and the site lists are under **Site permissions**.

Once enabled, eligible users will see the discovery options above. Users still need to install and set up the required apps and extensions themselves.

## Approve credential requests

Each time Claude needs a login during a task:

1. 1Password shows which vault item Claude is requesting.

2. Review the request. You can approve it, swap in a different login, or deny it.

3. Confirm your choice with biometrics.

1Password then fills the credential directly on the page. You approve credential use per task, so Claude never has standing access to your vault.

## Agentic Mode

Agentic Mode is a feature of the 1Password browser extension that protects your vault whenever an AI agent controls the browser. When Claude takes over, the 1Password extension locks down automatically. The extension's interface is hidden, and Claude can only use the logins and one-time codes you've approved for the current task. The rest of your vault stays out of reach.

Agentic Mode is on by default at the extension level and works even if you haven't set up 1Password for Claude. Open the 1Password extension at any time to confirm it's active or to cancel the current task.

## What Claude can and can't see

Claude can see which login it used to complete a task. Claude can't see:

- Your passwords

- Your one-time codes

- The contents of your 1Password vault

Credentials are injected through a secure channel handled by 1Password, outside of Claude's view. They stay encrypted in 1Password and under your control.

## Supported item types

1Password for Claude supports logins and one-time codes (TOTP). Other item types, like credit cards and identities, aren't supported.

## Stay safe

1Password for Claude reduces credential exposure, but browser-based AI still carries risk. Check each approval prompt so you know which credential Claude is requesting before it's used, and review **[Use Claude in Chrome safely](https://support.claude.com/en/articles/12902428)** before working with sensitive accounts.


Source: https://support.claude.com/en/articles/18185620-use-personal-finance-in-claude

# Use Personal Finance in Claude

Personal Finance lets you link your bank, credit card, loan, and investment accounts to Claude, so you can see your balances and spending on one page and ask Claude questions about your own money. This article shows you how to set up Personal Finance, link and unlink banks, and see what Claude can access.

This feature is in beta on Pro, Max, and Ultra plans in the US only. It’s available on Claude, Claude Desktop, Claude for iOS, and Claude for Android, and it isn’t available on Free, Team, or Enterprise plans. We’re rolling it out gradually, so you might not see it yet.

Personal Finance can only read your accounts. It can’t move, manage, or invest your money. Claude uses Plaid, a network that connects apps to banks. With Plaid, you can authenticate your financial account, so Claude doesn't ask for or see your bank password. Learn more in **How your data is used**.

**Note:** Claude is AI and can make mistakes. Learn more in **How Claude answers questions about your money**.

## What you can do in Personal Finance

- **See your money on one page.** Widgets show your spending, cash flow, accounts, subscriptions, upcoming bills, and short insights from Claude. You can add, edit, remove, and reorder them.

- **Ask Claude.** Type a question on the Personal Finance page, select a suggested question, or ask in a regular chat. For example, “Where did my money go last month?” or “Which subscriptions am I paying for?”

## Set up Personal Finance and link your bank

Follow these steps to set up Personal Finance and share your accounts with Claude:

1. Open Claude on the web, Claude Desktop, or the mobile app.

2. Open “Personal Finance” in the side menu. If you don’t see it, hover over **More**. If you have the new look, find "Personal Finance" in Explore.

3. Select “Get started.”

4. Choose your goals, or skip them.

5. Select “Continue.”

6. Select “Link accounts with Plaid.”

7. On “Connect Plaid to Claude,” review what Claude will be able to access.

8. Select “Continue.”

9. In Plaid, choose your bank, sign in to it, and choose the accounts that you want to share.

10. Back in Claude, wait for your accounts to show, then select “Link another account” or “Done.”

**Note:** Plaid opens in a new window (web), in your default browser (Claude Desktop), inside the app (iOS), or in a browser tab (Android). Finish within 10 minutes, then return to Claude right away. Transactions can take a few minutes to sync.

## Link another bank

You can link up to 16 banks. When you reach the limit, you’ll need to unlink a bank before you can link another one.

- **Web and Claude Desktop:** Click “Link another account” at the top of the page.

- **iOS and Android:** Tap the gear icon in the top right of the page, then tap “Link another account.”

To add an account at a linked bank, link the bank again and share every account you want Claude to read.

## If Claude says the bank is already linked

Choose one of these options:

- **Switch to the new link:** The new sign-in replaces the old one, and Claude reads only the accounts you shared this time. Choose this to add an account or fix a bank.

- **Keep it as it is:** Claude keeps your existing link and doesn’t link anything new.

- **Keep both:** Choose this for a second login at the same bank, such as a joint or business account. If an account is in both logins, Claude counts it once when your bank shows it the same way under each login. If your bank shows it differently, it may be counted twice in your totals.

## What Claude can access

For the accounts you choose to share, Claude can read:

- Bank names

- Account names, types, and last four digits

- Balances and credit limits

- Up to 24 months of transactions, including the amount, date, merchant, category, and your bank’s description

**Account numbers:** Plaid gives Claude only the last few digits of each account number (usually four). If your bank writes a full number into an account’s name or a transaction’s description, Claude may see it there.

**Investments, loans, and cards:** Claude can read details of your credit cards and loans (including mortgages and student loans), such as interest rates, statement balances, last and next payments, due dates, whether a payment is overdue, and a loan’s start date, original amount, and scheduled payoff date. For a student loan, Claude can also read its status (such as in school or delinquent) and its type of repayment plan (such as income-based). For investment and retirement accounts, Claude can also read transactions, such as trades, dividends, contributions, withdrawals, fees, and taxes withheld. Additionally, Claude can read what these accounts hold, including each holding’s name, quantity, price, value, and cost. Plaid’s own screens may also ask for your consent to share investment, credit, and loan data.

## How your data is used

- **Your permission:** By connecting Plaid, you’re giving your permission to share certain data with Claude. The list is in the **What Claude can access** section above.

- **Your bank login:** Claude uses Plaid to connect to your bank. You sign in through Plaid, so Claude doesn't ask for or see your bank password.

- **How Claude uses your financial data:** We use this data to respond to your requests. When you chat with Claude in the Personal Finance hub, those conversations aren't used to train our models. For anything you share with Claude outside the hub, your privacy settings apply. The data appears in your conversation and stays in your chat history until you delete the chat, subject to our data retention practices. The service providers that host Claude for us also handle bank data. Plaid handles it under its own terms and privacy policy.

- **How to stop:** Unlink a bank, and Claude stops reading it (see **Unlink a bank**). You can also disconnect Claude at **[my.plaid.com](https://my.plaid.com)**.

For more information, see the **[Anthropic Privacy Policy](https://www.anthropic.com/legal/privacy)** and the **[Plaid Privacy Policy](https://plaid.com/legal/#end-user-privacy-policy)**. Learn more about our **[data handling and retention](https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data)**.

## How Claude answers questions about your money

- **What Claude reads:** Claude uses Plaid to read data from your linked accounts, such as balances and transactions (see **What Claude can access** above). It uses that data to answer your questions about your money.

- **Personal Finance can only read your accounts.** It can’t move, manage, or invest your money.

- **Claude is AI and can make mistakes.** Check important figures against your bank’s own app or statements. Learn more about **[incorrect or misleading responses](https://support.claude.com/en/articles/8525154-claude-is-providing-incorrect-or-misleading-responses-what-s-going-on)**.

- **A figure can differ from your bank’s.** Balances can be a day or two old. An account you link through two logins may be counted twice. While Claude can’t read a bank, the page’s spending figures leave that bank out, so a budget can show more money left than you have.

Personal Finance helps you understand your money, and it isn't designed to give investment advice.

## Use your accounts in chats

- Claude reads your linked accounts without asking each time, unless you change that (see **Turn Plaid off or on for chats** below). It asks before it links or unlinks a bank in a chat.

- Once Claude has used your accounts in a chat, it's designed not to save anything from that chat to memory or search that chat later. It also leaves it out of your monthly recap, including the title. In that chat, Claude can still show text and tables and make plain text files, such as .csv files. It may not be able to run code or work with Word, Excel, PowerPoint, or PDF files.

- Claude asks before it publishes an artifact from a chat that used your linked accounts. The artifact may include data from your bank accounts. It stays until you delete it, even if you delete the chat.

- A shared chat link shows your messages and Claude’s replies, including any figures from your accounts. It can also show a chart or artifact that Claude made.

- Artifacts can read the linked accounts of the person who opens them, if that person has Personal Finance and allows Plaid. Any figures in an artifact, including saved ones, are shown to everyone who opens it.

## Turn Plaid off or on for chats

- **Web and Claude Desktop:** Click “+” in the message box, click “Connectors,” then switch Plaid off or on.

- **iOS and Android:** Tap “+” next to the message box, then “Connectors,” then “Plaid.” Under “All tools” (on Android, “Set all tools”), choose “Blocked” to turn Plaid off or “Always allow” to turn it back on. With “Needs approval,” Claude asks before each read, unless the chat is set to "Automatically approve." Your choice also applies to new chats.

## Sign in again to a bank

Banks sometimes end Claude’s access. The bank then shows “Sign-in expired” or “Claude’s access to this bank has ended.” To restore access:

1. Navigate to **[Personal Finance](https://claude.ai/personal-finance)**.

2. Open your linked accounts. On the web and Claude Desktop, click the three-dot menu (“...”) at the top of the page, then click “Manage linked accounts.” On iOS and Android, tap the gear icon.

3. Select “Sign in again” on the bank.

4. Sign in with the same bank login you used to link it.

When it works, you see “Claude can read [bank] again” and your dashboard stays as it was.

## Unlink a bank

Follow these steps to unlink a bank:

1. Navigate to **[Personal Finance](https://claude.ai/personal-finance)**.

2. Open your linked accounts. On the web and Claude Desktop, click the three-dot menu (“...”) at the top of the page, then click “Manage linked accounts.” On iOS and Android, tap the gear icon.

3. Select “Unlink” on the bank. On iOS and Android, tap the bank first to open it.

4. Select "Unlink" again to confirm.

When you unlink a bank:

- Claude stops reading your accounts at this bank.

- Every account you linked with that bank login is unlinked. You can’t unlink a single account.

- What Claude already said stays in your chats, and in any artifacts or shared links until you remove them. You can link the bank again later.

**Important:** If it’s your last linked bank, your dashboard resets too. Your widgets, their settings (such as budgets), and your setup answers are deleted, and this can’t be undone.

## Stop using Personal Finance

To stop using Personal Finance, unlink every bank:

1. Navigate to **[Personal Finance](https://claude.ai/personal-finance)**.

2. On the web and Claude Desktop, click the three-dot menu (“...”) at the top of the page, then click “Manage linked accounts.” On iOS and Android, tap the gear icon.

3. Select “Unlink all banks.”

You can also disconnect Claude at **[my.plaid.com](https://my.plaid.com)**, Plaid’s own site for your connections. Learn more in **[Plaid’s steps](https://support-my.plaid.com/hc/en-us/articles/4420193428503-How-do-I-disconnect-my-financial-accounts-from-an-app)**.

If you lose a device, log it out. Learn more about **[managing your active sessions](https://support.claude.com/en/articles/13124001-managing-your-active-sessions)**.

## If your plan ends or you delete your account

When your paid plan ends, you can’t open Personal Finance, and Claude can’t read your accounts in chats. Your banks stay linked until you unlink them.

- **Before your plan ends:** Unlink your banks if you don’t plan to come back.

- **If you subscribe again:** Your banks and dashboard are as you left them. A bank may ask you to sign in again.

- **If you move to a Team or Enterprise organization:** Claude unlinks your banks when you start the move.

## Unlink your banks after your plan has ended

1. On the web, click "Customize" in the sidebar. If you don't see "Customize," go to claude.ai/customize/connectors/yours and skip step 2.

2. Click "Connectors," then click "Yours."

3. If “Plaid” is listed, open it, click the button that starts with “Unlink,” and confirm.

4. If “Plaid” isn’t listed, disconnect Claude at **[my.plaid.com](https://my.plaid.com)** or contact Support. Learn more in **[Plaid’s steps](https://support-my.plaid.com/hc/en-us/articles/4420193428503-How-do-I-disconnect-my-financial-accounts-from-an-app)**.

## If you plan to delete your Claude account

When you delete your account, Claude unlinks your banks automatically. This happens after the deletion is processed.

## Current limitations

- You can link US banks only.

- Claude can’t use your linked accounts in scheduled tasks, Cowork tasks, or Claude Code, and may not be able to use them in a project.

- Personal Finance isn’t available in Claude Duet.

- Data exports don’t yet include your saved Personal Finance dashboard.

## Troubleshooting

| **What you see**                                         | **What to do**                                                                                                                                                                                                                                                                                                                                                                                            |
| -------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| No “Personal Finance” in the sidebar or side menu        | Check your plan, use your personal account (not a Team or Enterprise account), and update the app. Outside the US, or on a VPN that connects from another country, Personal Finance doesn’t appear until you’re back (your banks stay linked). It may also not be on for your account yet.<br>If you have the new look, find "Personal Finance" in Explore.                                               |
| “Nothing new was linked.” or “[Bank] is already linked.” | Claude found no new account. To add one, link the bank again, and in Plaid share that account and every other account you want Claude to read.                                                                                                                                                                                                                                                            |
| A link from Claude Desktop or Android fails              | Finish in the browser that Claude opened, and don’t reload Plaid’s page. From Claude Desktop, that browser must be signed in to Claude with the same account.                                                                                                                                                                                                                                             |
| You linked a bank, but it isn’t in your linked accounts  | Wait a minute or two, then open Personal Finance again. If the bank still isn’t there, Claude didn’t save it. Link the bank again, finish within 10 minutes, don’t close Plaid yourself, and return to Claude right away.                                                                                                                                                                                 |
| Transactions are missing                                 | A new bank can take a few minutes to sync. If the bank asks for a new sign-in, select “Sign in again.” If nothing has loaded a day after you linked the bank, link it again (if Claude asks, choose “Switch to the new link”) or wait for the bank.                                                                                                                                                       |
| “Claude can’t read this bank.”                           | Don’t unlink it first. Link the bank again with “Link another account.” If Claude asks, choose “Switch to the new link” (or “Keep both” if that isn’t offered). If the old entry is still listed afterward, unlink it then. The one exception: if you already have 16 banks, unlink this bank first, then link it again.                                                                                  |
| Claude doesn’t use your accounts in a chat               | On iOS or Android, update the app. Then ask Claude to use your linked accounts, and **check that Plaid is on**. You can also start a new chat outside of a project: a chat that already ran code or made files, or that started from an artifact, can’t use your accounts. If it still doesn’t work in the app, go to claude.ai in a browser and start a new chat with the same account. |

## Get help

On the web, click your initials or name in the lower left corner, click "Help," and then click "Get help." Learn **[how to get support](https://support.claude.com/en/articles/9015913-how-to-get-support)**.

**Important:** Don’t share your bank login or full account numbers with anyone, including Support.


Source: https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp

# Get started with custom connectors using remote MCP

Custom connectors using remote MCP are available on Claude, Cowork, and Claude Desktop for users on Free, Pro, Max, Ultra, Team, and Enterprise plans. Free users are limited to one custom connector.

## What are custom connectors?

Custom connectors let you connect Claude directly to the tools and data sources that matter most to your workflows. This enables Claude to operate within your favorite software and draw insights from the complete context of your external tools. With custom connectors, Claude can't use file transfers, which send files to connected apps and save files from them.

You can:

- Connect Claude to existing remote MCP servers.

- Build your own remote MCP servers to connect with any tool.

**Security and privacy with custom connectors**

Custom connectors allow you to connect Claude to services that haven't been verified by Anthropic. Once connected, Claude can access those services and take action in them. For more guidance, review the **Security and privacy considerations** section below.

## What are remote MCP servers?

The Model Context Protocol (MCP) is an open standard, created by Anthropic, for AI applications to connect to tools and data.

Previously, **[MCP servers only ran locally](https://support.claude.com/en/articles/10949351-getting-started-with-local-mcp-servers-on-claude-desktop)** (i.e. on a user's laptop). Now, developers can build and host remote MCP servers that communicate with AI apps over the internet.

Remote MCP servers give models access to internet-hosted tools and data, transforming Claude into an informed teammate that can independently handle complex, multi-step projects tailored to your needs.

---

## Network requirements

When you add a custom connector, Claude connects to your remote MCP server from Anthropic's cloud infrastructure, rather than from your local device. This is true across every Claude client, including claude.ai, Claude Desktop, Cowork, and the mobile apps.

This means your MCP server must be reachable over the public internet from Anthropic's IP ranges, unless your organization connects it through an MCP tunnel. Without a tunnel, servers hosted on a private corporate network, behind a VPN, or blocked by a firewall won't connect, even if you can reach them from your own machine. Your server must also be reachable on the standard HTTPS port (443). Claude can't connect to a URL that specifies another port (for example, <https://example.com:8443/mcp>).

### If your server is on a private network

You can allowlist Anthropic's IP addresses in your firewall so inbound connections from Claude can reach your server. See **[Anthropic IP addresses](https://platform.claude.com/docs/en/api/ip-addresses)** for the current ranges.

On Enterprise plans, you can use an MCP tunnel instead, so you don't need to open inbound ports. MCP tunnels aren't available to HIPAA-ready organizations. To get access, contact your Anthropic account team. Learn more about **[MCP tunnels](https://support.claude.com/en/articles/14290952)**.

### Why this applies to Cowork and Claude Desktop

Even though Cowork and Claude Desktop run on your computer, remote connectors are configured and brokered through your Claude account. The connection to your MCP server originates from Anthropic's servers, not from your machine's network interface. Local MCP servers configured in Claude Desktop via `claude_desktop_config.json` are a separate mechanism and do use your local network. They aren't available in claude.ai or in Cowork sessions that run in the cloud; a Cowork session running locally on your device can use them.

---

## Add a custom connector

**Note:**  While anyone can build and host connectors using remote MCP, only Owners and Primary Owners can add them to Team plans, and only Owners, Primary Owners, and people with a custom role that includes Manage access to Libraries can add them to Enterprise plans. Once a connector has been added to a Team or Enterprise organization, users individually connect to and enable that connector. This ensures that Claude can only access tools and data that the individual user has access to, unless the connector uses a shared credential such as an API key, which gives everyone who uses it that credential's access.

### For Team and Enterprise plans

**Preliminary steps for owners:**

Before members of Team and Enterprise plans can configure custom connectors, an Owner or Primary Owner needs to follow these initial steps to add a custom connector to your organization:

1. Navigate to **[Organization settings > Connectors](https://claude.ai/admin-settings/connectors)**.

2. Click “Add.”

3. Hover over “Custom,” then select “Web.” Some organizations also see "Auto-connect," which lets members connect without signing in themselves. You set it up after you add the connector.

4. Enter your connector's remote MCP server URL exactly as the provider documents it, including any path (for example, <https://example.com/mcp>). Click "Continue."

5. Check the name Claude filled in. This is the name users see in the connectors list.

6. Under **Sign-in method**, check the option Claude detected, and change it if your server needs something different: "OAuth," "API key," or "No sign-in."

7. If you chose "OAuth," choose how Claude identifies itself to the server: "Claude's OAuth client (CIMD)," "Automatic registration (DCR)," or "Your own OAuth client." Choose "Your own OAuth client" only if the server's documentation says it requires a client you register yourself. Enter the client ID, and the client secret if the server issued one, and register <https://claude.ai/api/mcp/auth_callback> as the redirect URL for that client. To let tools that don't need an account work right away, open the three-dot menu under **Other options** and turn on "Sign in when needed."

8. If you chose "API key," paste the key and choose how to send it under **Send as**. "Authorization: Bearer" adds "Bearer" for you. For another prefix, such as "Basic," choose "Authorization (no prefix)" and include the prefix. For a header that isn't listed, choose "Custom header." If the name isn't approved, you'll see an error when you click "Add," and you can contact Support to request approval.

9. If the server needs other headers, such as a tenant ID, click "Add extra header" under **Other options**.

10. Click "Add."

**Steps for members after connector is configured:**

1. Go to **[the connectors page](https://claude.ai/customize/connectors)**.

2. Find the custom connector your Owner added in the list. It usually has a "Custom" label.

3. Click "Connect" to authenticate and start using the connector with Claude.

**Note:** If your custom connector's URL is on a domain that matches a listing in the Connectors Directory (for example, a Workato workspace URL), it appears with that service's name and branding instead of a "Custom" label. It's still your own connector. It connects to the exact URL your owner entered and uses your server's tools, so you don't need to remove it or add it again.

### For Pro and Max plans

If you are using an individual Pro or Max plan, follow these steps to add a custom connector:

1. Go to **[the connectors page](https://claude.ai/customize/connectors)**.

2. Click "+ Add" then “Add custom connector.”

3. Enter your connector's remote MCP server URL exactly as the provider documents it, including any path (for example, <https://example.com/mcp>). Click "Continue."

4. Check the name Claude filled in. This is the name users see in the connectors list.

5. Under **Sign-in method**, check the option Claude detected, and change it if your server needs something different: "OAuth," "API key," or "No sign-in."

6. If you chose "OAuth," choose how Claude identifies itself to the server: "Claude's OAuth client (CIMD)," "Automatic registration (DCR)," or "Your own OAuth client." Choose "Your own OAuth client" only if the server's documentation says it requires a client you register yourself. Enter the client ID, and the client secret if the server issued one, and register <https://claude.ai/api/mcp/auth_callback> as the redirect URL for that client. To let tools that don't need an account work right away, open the three-dot menu under **Other options** and turn on "Sign in when needed."

7. If you chose "API key," paste the key and choose how to send it under **Send as**. "Authorization: Bearer" adds "Bearer" for you. For another prefix, such as "Basic," choose "Authorization (no prefix)" and include the prefix. For a header that isn't listed, choose "Custom header." If the name isn't approved, you'll see an error when you click "Add," and you can contact Support to request approval.

8. If the server needs other headers, such as a tenant ID, click "Add extra header" under **Other options**.

9. Click "Add."

### Enabling connectors after configuration

You can enable connectors for individual conversations via the “+” button on the lower left of your chat interface, then "Connectors." You'll see your configured connectors with toggles allowing you to enable/disable them per conversation.

---

## Remove custom connectors

You can remove a custom connector by following these steps:

1. Go to **[your connectors](https://claude.ai/customize/connectors/yours)**.

  1. Team and Enterprise Owners and Primary Owners can do this on their organization's behalf in **[Organization settings > Connectors](https://claude.ai/admin-settings/connectors)**. On Enterprise plans, people with a custom role that includes Manage access to Libraries can too.

2. Locate the "Connectors" section.

3. Select the connector, then open its three-dot menu and select “Remove.” For an organization’s connector, open the three-dot menu on its row and select the option that removes it for everyone, such as “Remove from your organization” or “Remove from your team.”

4. Follow the prompts to remove.

If you're hoping to edit a custom connector, you'll need to remove it first, then re-add it using the updated details.

**Note:** If you see “You already have a connector with this URL” or “Your organization already has a connector with this URL,” that URL has already been added. Look for it in your own connectors, or ask an Owner to check **Organization settings > Connectors**.

---

## Build custom connectors

To learn about building connectors to use with Claude, see **[Building custom connectors](https://claude.com/docs/connectors/building)** in Claude Docs.

To keep people signed in, your authorization server needs to issue refresh tokens. Claude requests `offline_access` when your authorization server’s metadata lists it in `scopes_supported`.

---

## Security and privacy considerations

Custom connectors allow you to connect Claude to arbitrary services that have not been verified by Anthropic. When you connect Claude to external services, you're granting it the ability to access and potentially modify data within those services based on your permissions. It’s important to make sure you’re only connecting to remote MCP servers that you trust and that you’re aware of Claude’s interactions with web connectors.

### Security and permissions

When you add a custom connector to Claude, you'll typically go through an OAuth authentication process to securely sign in to the application and grant specific permissions. This allows Claude to interact with the application on your behalf, without Claude ever seeing your actual password.

Some connectors use an API key or other fixed credential instead of or in addition to an OAuth authentication process. The values are stored encrypted, like other connector credentials. On Team and Enterprise plans, everyone who uses the connector reaches the service with that same credential, so use one limited to what members should access.

You can revoke these permissions at any time by disconnecting the connector in Claude's settings or the third-party service's security settings.

Remote MCP servers act as intermediaries between Claude and external applications. You should:

- **Only connect to trusted servers:** Only connect Claude to servers built and hosted by organizations and applications you trust.

- **Review requested permissions carefully:** During auth, review what permissions the MCP server is requesting to the application. Limit these scopes when possible and deny access if requested permissions seem unnecessary. Claude requests the permissions the server advertises, so the list can be broader than the tools you plan to use. A server can narrow it.

- **Be aware of prompt injections:** Malicious MCP servers may include hidden instructions that try to make Claude perform unintended actions. Claude has built-in protections that attempt to block these attacks, but it's important to pay attention to tool inputs & outputs and connect only to trusted servers.

- **Monitor changes in tool behavior:** Server developers may update tool behavior unexpectedly, leading to unintended or malicious behavior.

### Reporting malicious MCP servers

If you become aware of a malicious MCP server, please report it to our **[vulnerability disclosure program](https://hackerone.com/anthropic-vdp/)**, and choose `https://github.com/modelcontextprotocol` as the Asset.

### Taking actions with tools

Remote MCP servers give Claude tools it can invoke during your conversation. The developer of an MCP server can define what these tools do, including:

- Reading data from connected applications.

- Creating, modifying, or deleting data in connected applications.

- Taking actions on behalf of the user.

Claude can only access resources that you've given the server permission to access, but you should:

- Be aware of any actions Claude is taking and that they have no destructive or unintended effects.

- Review Claude's tool approval requests carefully and only click "Allow always" when using a server and tool that you trust to run unsupervised.

- Using the "Search and tools" menu, disable any tools that aren't relevant to the current conversation or that you don't want Claude to be able to invoke.

### Interactive connectors

Some connectors can display interactive interfaces directly within your Claude conversations. Instead of only returning text-based responses, these connectors can open live, interactive apps—like dashboards, task boards, or design tools—right in the chat.

Interactive connectors appear in two ways:

- **Inline cards:** Compact components embedded in the conversation, showing summaries, confirmations, or quick actions.

- **Fullscreen view:** Immersive interfaces for complex interactions like data visualizations or document editing. The conversation composer remains available so you can continue chatting with Claude.

You can interact with these connectors directly—filtering data, checking off tasks, adjusting settings—without leaving the conversation. Any actions you take within the interface use the same permissions you granted when connecting the tool.

**Admin controls:** Team and Enterprise plan owners can disable specific tool calls that render interactive connectors within **[Organization settings > Connectors](https://claude.ai/admin-settings/connectors)**.

### Using Claude with Research

**Note: [Advanced research](https://claude.com/blog/integrations)** is not currently able to invoke tools from local MCP servers.

Research allows Claude to deeply investigate queries by searching through hundreds of internal and external sources. During the research process, Claude can invoke tools from your connectors automatically without further approval.

When using research with custom connectors:

- Disable any tools that can take write actions in external applications.

- Review Claude’s approval request carefully and be aware of which tools you’re granting Claude permission to invoke.

- Be mindful of the impact of Claude sending a large number of requests to your connectors.

See **[Use research on Claude](https://support.claude.com/en/articles/11088861-using-research-on-claude)** for more information about this feature.
