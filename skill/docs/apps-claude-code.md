Source: https://support.claude.com/en/articles/11940350-claude-code-model-configuration

# Claude Code model configuration

You can choose which Claude model Claude Code uses, and you can switch at any time. This article covers the quickest way to switch models in your terminal and in Claude Desktop.

## Switch models in your terminal

1. Start a session by running `claude`.

2. Type `/model` and press **Enter** to open the model picker.

3. Highlight a model, then press **Enter** to switch and save it as your default, or press **s** to switch for this session only.

**Note:** To check which model you're using, run `/status`.

## Switch models in Claude Desktop

In the Code tab, choose a model from the model picker below the prompt box. You can also change it during a session.

## More ways to set your model

For model aliases, the `--model` flag, environment variables, and settings files, see **[Model configuration](/docs/en/model-config)** in the Claude Code docs.

If you set `ANTHROPIC_MODEL` in your shell profile, such as `~/.zshrc` or `~/.bashrc`, new terminal sessions start on that model instead of the default you saved with `/model`. To use your saved default, remove that line and open a new terminal window.


Source: https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-max-or-ultra-plan

# Use Claude Code with your Pro, Max, or Ultra plan

This article applies to individual consumers using Pro, Max, or Ultra plan subscriptions to access Claude Code. If you’re a member of a Team or Enterprise plan organization, see **[Use Claude Code with your Team or Enterprise plan](https://support.claude.com/en/articles/11845131)**.

## What is Claude Code?

Claude Code is a coding tool that gives you access to Claude models directly in your terminal or supported IDE, allowing you to delegate complex coding tasks while maintaining transparency and control. With Pro, Max, and Ultra plans, you now have access to both Claude on the web, desktop, and mobile apps and Claude Code in your terminal with one unified subscription.

### Why use Claude and Claude Code?

Use two powerful AI products in one simple subscription.

- Use Claude for writing, research, analysis, and more—at work and at home.

- Use Claude Code for your terminal-based coding workflows.

---

## How to connect Claude Code to your Pro, Max, or Ultra plan

1. **Ensure you have an active Pro, Max, or Ultra plan subscription**

  - If you're not already subscribed, upgrade at **[claude.ai/upgrade](https://claude.ai/upgrade)**

2. **Install Claude Code**

  - Visit the **[Claude Code page in our Claude Docs](/docs/en/quickstart)** to download and install Claude Code.

  - Follow the installation instructions for your operating system.

3. **Authenticate with your Claude credentials**

  - When prompted during setup or first use, log in with the same credentials you use for Claude.

  - This will connect your Pro, Max, or Ultra plan subscription to Claude Code.

  - If you're already logged in to Claude Code via Claude Console PAYG, run /login from within Claude Code to switch to your subscription plan.

### Having trouble using your Pro, Max, or Ultra plan to access Claude Code?

If you're not seeing the option to authenticate with your preferred account, follow these steps to update Claude Code:

1. Log out of your active session completely using the /logout command.

2. Run claude update.

3. Restart your terminal completely for the change to take effect.

4. Run claude and select the correct account to use Claude Code.

**Important:** If you have an ANTHROPIC_API_KEY environment variable set on your system, Claude Code will use this API key for authentication instead of your Claude subscription (Pro, Max, Ultra, Team, or Enterprise plans), resulting in API usage charges rather than using your subscription's included usage. See this article for more information: **[Managing API key environment variables in Claude Code](https://support.claude.com/en/articles/12304248-managing-api-key-environment-variables-in-claude-code).**

## Use Claude Code in your IDE

Your Pro, Max, or Ultra plan also covers Claude Code in supported IDEs, including VS Code, Cursor and other VS Code forks, and JetBrains IDEs like IntelliJ and PyCharm. Log in with the same Claude credentials you use in the terminal. IDE usage counts toward the same usage limits shared across Claude and Claude Code.

To install and set up the extension for your IDE, see **[Platforms and integrations](/docs/en/platforms)** in our Claude Code Docs.

---

## What happens when you hit usage limits

Pro and Max plans have a five-hour session limit and a weekly limit. Ultra plans have a weekly limit, and verified Ultra accounts don't have a five-hour session limit. Learn more.

Max and Ultra plans also have a separate weekly limit for Fable. These limits are shared across Claude and Claude Code, meaning all activity in both tools counts against the same limits. To help you monitor your usage, you’ll see warning messages as you approach any limit.

If you reach your five-hour session limit while Claude Code is partway through a response, it may keep working briefly so it can finish the step in progress instead of stopping mid-step. While this happens, you’ll see “Usage limit reached · wrapping up” in Claude Code. This wrap-up allowance is small and capped, and the usage counts toward your weekly limit. It applies only to a response that’s already in progress, not to a new message you send after reaching your limit.

On the Pro plan, it applies up to once per weekly usage period. On the Max plan, it can apply each time you reach a five-hour session limit, within your weekly limit. Verified Ultra accounts don't have a five-hour limit, so the wrap-up allowance doesn't apply. If your Ultra account has a temporary limit, the wrap-up allowance works the same way as on the Max plan until the limit is removed.

It’s rolling out gradually, so it may not be available on your account yet. Learn more about the **[Claude Code wrap-up allowance](https://support.claude.com/en/articles/17040437)**.

When you reach your usage limits, you can select from a few options based on your needs:

### Pro plan users

- Consider upgrading to the Max plan if you consistently hit limits and need more capacity for larger repositories.

- **[Enable usage credits](https://support.claude.com/en/articles/12429409-)** to keep using Claude with your Pro plan after you reach your five-hour session limit or your weekly limit.

- Switch to a Claude Console account and **[purchase API usage credits](https://support.claude.com/en/articles/8977456-how-do-i-pay-for-my-claude-api-usage)** for intensive coding sprints.

- Wait until your usage limits reset.

### Max plan users

- Consider upgrading to the Ultra plan if you consistently hit limits.

- **[Enable usage credits](https://support.claude.com/en/articles/12429409-)** to keep using Claude with your Max plan after you reach your five-hour session limit, your general weekly limit, or your separate weekly limit for Fable.

- Switch to a Claude Console account and **[purchase API usage credits](https://support.claude.com/en/articles/8977456-how-do-i-pay-for-my-claude-api-usage)** for intensive coding sprints.

- Monthly API credits included with the Max plan can’t be used in Claude Code or the Claude apps, including for usage credits. Learn more about **[monthly API credits for Max, Ultra, and Team plans](https://support.claude.com/en/articles/17154008)**.

- Wait until your usage limits reset.

### Ultra plan users

- Enable usage credits to keep using Claude with your Ultra plan after you reach your general weekly limit, or your separate weekly limit for Fable.

- Switch to a Claude Console account and **[purchase API usage credits](https://support.claude.com/en/articles/8977456-how-do-i-pay-for-my-claude-api-usage)** for intensive coding sprints.

- Monthly API credits included with the Ultra plan can’t be used in Claude Code or the Claude apps, including for usage credits. Learn more about **[monthly API credits for Max, Ultra, and Team plans](https://support.claude.com/en/articles/17154008)**.

- Wait until your usage limits reset.

For more details on efficient usage, refer to our **[Usage limit best practices](https://support.claude.com/en/articles/9797557-usage-limit-best-practices)**.

---

## Claude Code billing

### Understanding two distinct systems

It's important to recognize these are separate systems:

- **Claude Code:** Presents options for continuing usage through API credits.

- **Claude Console / Claude API:** Contains optional auto-reload settings for API credit management where your terminal is located.

### Choosing to use API credits

If you want to use API credits through Claude Code:

- Usage will be billed at **[standard API rates](https://claude.com/pricing#api)** (distinct from Pro/Max/Ultra plan pricing).

- If auto-reload is enabled in your Console account, additional credits will be automatically added when your balance runs low.

### Staying within your plan

To maintain usage strictly within your Pro, Max, or Ultra plan allocation:

- Decline the API credit option when presented.

- Allow your usage period to reset before continuing to use Claude Code.

- Monitor your remaining allocation using the /status command.

### Opting out of API credits for Claude Code

If you prefer to prevent the API credit option from appearing entirely:

- Run claude auth logout in your terminal.

- Run claude auth login and authenticate using only your Pro, Max, or Ultra plan credentials.

- Avoid adding any Claude Console credentials during the login process.

After this, Claude Code uses your plan instead of API credits, and you won't be prompted to use API credits when you reach your limits. If you have usage credits turned on, Claude Code can still use them. To use only your plan allocation, turn off usage credits in **[Settings > Usage](https://claude.ai/settings/usage)**.

### Managing auto-reload settings

Auto-reload functionality is managed within your Claude Console account, not through Claude Code:

- Review your **[Console Billing settings](https://platform.claude.com/spending/billing)** to check auto-reload status.

- Adjust these settings in the Console if you prefer to avoid automatic credit purchases.

- Remember, auto-reload only applies when you've chosen to use API credits.

## Summary

- Claude Code maintains strict user control over billing decisions.

- Auto-reload is an independent Claude Console feature.

- To maintain your Pro, Max, or Ultra plan budget, simply decline API credit options when offered.


Source: https://support.claude.com/en/articles/11932705-automated-security-reviews-in-claude-code

# Automated security reviews in Claude Code

Claude Code now includes automated security review features to help you identify and fix vulnerabilities in your code. This guide explains how to use the `/security-review` command and GitHub Actions to improve your code security.

**Note:** While automated security reviews help identify many common vulnerabilities, they should complement, not replace, your existing security practices and manual code reviews.

## Overview

Automated security reviews in Claude Code help developers catch vulnerabilities before they reach production. These features check for common security issues including SQL injection risks, cross-site scripting (XSS) vulnerabilities, authentication flaws, insecure data handling, and dependency vulnerabilities.

You can use security reviews in two ways: through the `/security-review` command for on-demand checks in a Claude Code session, or through GitHub Actions for automatic review of pull requests.

## Availability

These features are available for all Claude Code users, including:

- Users on individual paid plans (Pro, Max, or Ultra).

- Individual users or enterprises with pay-as-you-go API Console accounts.

## Use the /security-review command

The `/security-review` command lets you run security analysis directly from Claude Code before committing code.

### Run a security review

To check your code for vulnerabilities:

1. Open a Claude Code session in your project, in the “Code” tab of Claude Desktop or by running `claude` in your project directory in the terminal.

2. Run `/security-review`.

3. Claude will analyze your codebase and identify potential security concerns.

4. Review the detailed explanations provided for each issue found.

### Implement fixes

After Claude identifies vulnerabilities, you can ask it to implement fixes directly. This keeps security reviews integrated into your development workflow, allowing you to address issues when they're easiest to resolve.

### Customize the command

You can customize the `/security-review` command for your specific needs. See the[security review documentation](https://github.com/anthropics/claude-code-security-review/tree/main?tab=readme-ov-file#security-review-slash-command) for configuration options.

## Set up GitHub Actions for automated PR reviews

After installing and configuring the GitHub action, it will automatically review every pull request for security vulnerabilities when it's opened.

### Installation

To set up automated security reviews for your repository:

1. Navigate to your repository's GitHub Actions settings

2. Follow the[step-by-step installation guide](https://github.com/anthropics/claude-code-security-review) in our documentation

3. Configure the action according to your team's security requirements

### How it works

Once configured, the GitHub action:

- Triggers automatically when new pull requests are opened.

- Reviews code changes for security vulnerabilities.

- Applies customizable filtering rules to reduce false positives.

- Posts inline comments on the PR with identified concerns and recommended fixes.

This creates a consistent security review process across your entire team, ensuring code is checked for vulnerabilities before merging.

### Customization options

You can customize the GitHub action to match your team's security policies, including setting specific rules for your codebase and adjusting sensitivity levels for different vulnerability types.

## What security issues can be detected?

Both the `/security-review` command and GitHub action check for common vulnerability patterns:

- **SQL injection risks**: Identifies potential database query vulnerabilities.

- **Cross-site scripting (XSS)**: Detects client-side script injection vulnerabilities.

- **Authentication and authorization flaws**: Finds issues with access control.

- **Insecure data handling**: Identifies problems with data validation and sanitization.

- **Dependency vulnerabilities**: Checks for known issues in third-party packages.

## Get started

To start using automated security reviews:

- **For the `/security-review` command**: Update Claude Code to the latest version (run), then run `/security-review` in your project directory.

  - Claude Code automatically keeps itself up to date to ensure you have the latest features and security fixes, but you can also run `claude update` to update manually.

- **For the GitHub actions**: Visit our[documentation](https://github.com/anthropics/claude-code-security-review) for installation and configuration instructions.

## Best practices

For optimal results, we recommend running `/security-review` before committing significant changes and configuring the GitHub action for all repositories containing production code. Consider adjusting the filtering rules based on your team's specific security requirements and codebase characteristics.


Source: https://support.claude.com/en/articles/12304248-manage-api-key-environment-variables-in-claude-code

# Manage API key environment variables in Claude Code

When using Claude Code, it's important to understand how authentication methods are prioritized to avoid unexpected API charges and ensure you're using your intended account.

## How authentication works

- Claude Code prioritizes environment variable API keys over authenticated subscriptions.

- This is intentional behavior designed to give you flexibility in choosing your authentication method.

- When an API key is set as an environment variable, you'll be charged via API pay-as-you-go rates using the API account associated with that key.

- This happens even if you're logged into Claude Code with a claude.ai subscription or a different Console account.

## Best practices

**To use Claude Code with your Claude subscription:** Keep the ANTHROPIC_API_KEY environment variable unset.

- This prevents unexpected API charges and ensures you're using your subscription's included usage.

- If you need to use a specific API key occasionally, set it temporarily only when needed.

- Run /status in Claude Code periodically to verify your current authentication method.

## Authentication conflict warnings

Claude Code will notify you when there's a conflict between your authenticated subscription and an environment variable API key:

1. During initial setup, if an API key is detected in your environment variables, Claude Code will ask you to confirm which authentication method you want to use.

2. After successful login, you'll see a notification if both credentials are active, alerting you to the potential for unexpected API charges.

## Check your current configuration

To verify if an API key is set as an environment variable, run /status in Claude Code. This will show you which authentication method is currently active.

To check your environment variable directly, run one of these commands in a terminal (outside of Claude Code):

macOS/Linux:

```
echo $ANTHROPIC_API_KEY
```

Windows CMD:

```
echo %ANTHROPIC_API_KEY%
```

Windows PowerShell:

```
echo $env:ANTHROPIC_API_KEY
```

## Set an API key temporarily

If you need to use an API key for the current terminal session only:

macOS/Linux:

```
export ANTHROPIC_API_KEY='your-api-key-here'
```

Windows CMD:

```
set ANTHROPIC_API_KEY=your-api-key-here
```

Windows PowerShell:

```
$env:ANTHROPIC_API_KEY="your-api-key-here"
```

## Set an API key environment variable permanently

macOS/Linux:

```
For zsh (default on macOS):
bash
# Add to shell config file
echo 'export ANTHROPIC_API_KEY="your-api-key-here"' >> ~/.zshrc

# Apply changes
source ~/.zshrc
For bash:
bash
# Add to shell config file
echo 'export ANTHROPIC_API_KEY="your-api-key-here"' >> ~/.bash_profile

# Apply changes
source ~/.bash_profile
```

Windows:

1. Open System Properties → Advanced → Environment Variables

2. Under "User variables", click "New"

3. Variable name: ANTHROPIC_API_KEY

4. Variable value: your-api-key-here

5. Click OK and restart your terminal

## Remove an API key environment variable

macOS/Linux (temporary):

```
unset ANTHROPIC_API_KEY
```

macOS (permanent):

```
# Remove from config file
sed -i '' '/ANTHROPIC_API_KEY/d' ~/.zshrc
source ~/.zshrc
```

If you use bash, run the same command on `~/.bash_profile` instead.

Linux (permanent)

```
sed -i '/ANTHROPIC_API_KEY/d' ~/.zshrc
```

If you use bash, run the same command on `~/.bash_profile` instead.

Windows CMD:

```
set ANTHROPIC_API_KEY=
```

Windows PowerShell:

```
Remove-Item Env:ANTHROPIC_API_KEY
```

Windows (permanent): Delete the variable from System Environment Variables settings.

## Common issues to avoid

- Setting environment variables in shell configuration files and forgetting about them.

- Not restarting your terminal after changing environment variables.

- Assuming you're using your subscription when an API key is configured in your environment.

If you have any questions, please **[contact our Support team](https://support.claude.com/en/articles/9015913-how-to-get-support)**.


Source: https://support.claude.com/en/articles/12386420-claude-code-faq

# Claude Code FAQ

This article is a compilation of commonly-asked questions about Claude Code related to authentication, integrations, configuration, and more. If you're interested in learning more about Claude Code, please refer to our Claude Docs here: **[Claude Code overview](https://docs.claude.com/en/docs/claude-code/overview)**.

## How do I set up single sign-on (SSO) for Claude Code?

We have detailed instructions for setting up single sign-on on a Team, Enterprise, or Console organization here: **[Set up single sign-on (SSO)](https://support.claude.com/en/articles/13132885-set-up-single-sign-on-sso)**.

## Is there a way to disable Opus model access across our entire organization in Claude Code?

If you are a Claude Console user, this can be configured through rate limiting in your Console organization. If you are using Bedrock or Vertex, set the Opus rate limit to 0 in your Vertex/Bedrock project settings. Note that even if disabled in Vertex, users may be able to switch models in Claude Code, so rate limiting is the most effective approach.

## What are Claude Code dynamic workflows, and how do we control access?

Dynamic workflows (available for Claude Enterprise plans) let Claude run large engineering tasks—migrations, audits, codebase-wide bug hunts—from start to finish in a single Claude Code session. They become available and turn on by default for your whole Enterprise organization on June 8, 2026. Because a single run can last for hours and use more tokens than a typical session, admins should decide who has access before that date.

You have three ways to control access:

1. **At the role level (Enterprise plans with custom roles):** Grant or restrict the Claude Code dynamic workflows capability per group. This only affects members whose role is set to "Custom." See **[Manage custom roles on Enterprise plans](https://support.claude.com/en/articles/13930452)**.

2. **Disable org-wide via `managed-settings.json`:** Add `"disableWorkflows": true` to your managed settings. This holds before and after June 8.

3. **Organization-wide:** After June 8, an owner can disable dynamic workflows for everyone by going to **[Organization settings > Claude Code](https://claude.ai/admin-settings/claude-code)** and toggling **Workflows** off.

We apply the more restrictive of your managed settings and custom role permissions on a per-user basis. If either one disables workflows for a given user, that user won't have access.

## Does Claude Code support Microsoft Visual Studio IDE integration (not VS Code)?

No current Visual Studio 2022 integration exists. Claude Code currently supports VS Code, Cursor (and other VS Code forks), Intellij, Pycharm (and other Jetbrains IDEs).

## How can we implement PR review automation with Claude Code?

While there isn't a turnkey PR reviewer solution yet, you can use the **[Claude Code GitHub Actions integration](https://support.claude.com/en/articles/11932705-automated-security-reviews-in-claude-code)** for automated reviews. For now, you can use the security review action as a template and customize it for general PR reviews. This is also a good use case for the **[Claude Code SDK](https://docs.claude.com/en/docs/claude-code/sdk/sdk-overview)**.

## I’m getting an error message that Claude Max, Ultra, or Pro is required to connect to Claude Code but I should have access through my organization’s Team or Enterprise plan. How can I troubleshoot?

This indicates that you selected the wrong login method from the Claude Code setup screen. Try running /login again and selecting the account associated with your primary work email address. If you’re still unable to connect, see **[Having trouble using your Team or Enterprise account to access Claude Code?](https://support.claude.com/en/articles/11845131-using-claude-code-with-your-team-or-enterprise-plan#h_540f9e65d8)**

## What data is sent to Anthropic when using Claude Code with Bedrock/Vertex API keys?

When configured with Bedrock/Vertex and CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC is set, only essential telemetry is sent. All model API requests go directly to your Bedrock/Vertex endpoints. Review the **[data flow documentation](https://docs.claude.com/en/docs/claude-code/security)** for complete details.

## Is there a way to access Claude Code via Bedrock/Vertex without exposing a secret key/access key?

Yes. Our setup guides for **[Bedrock](https://docs.claude.com/en/docs/claude-code/amazon-bedrock)** and **[Vertex](https://docs.claude.com/en/docs/claude-code/google-vertex-ai)** show how you can enable this. For example, in the Bedrock case you can run `aws configure` to configure the AWS CLI before adding the necessary **[configs](https://docs.claude.com/en/docs/claude-code/amazon-bedrock#3-configure-claude-code)** and running Claude Code with the Bedrock, or you can use Bedrock API keys, which is a new feature from AWS that enables API keys for Bedrock usage that don’t require full AWS credentials.

## How can we deploy Claude Code with custom environment variables and permissions across our organization?

Create wrapper scripts that set environment variables before running Claude Code. For permissions, use .claude/settings.json files with allow/deny lists. Note that wildcard patterns (*) don't always match as expected - test permissions thoroughly. Enterprise teams often inject standardized Claude.md files for consistent configurations.

## Does Claude Code have public code filtering or attribution capabilities on the roadmap?

No, public code filtering and attribution capabilities are not currently on the roadmap. Some customers use BlackDuck for code scanning, though feedback on cost and false positives has been mixed. We are aware that this is a blocker for scaling Claude Code to more users and are looking into solutions.

## Are subagents available in Claude Code SDK and GitHub Actions?

Subagents are available via the **[Claude Code SDK](https://docs.claude.com/en/docs/claude-code/sdk/sdk-overview)**. They're not yet integrated into GitHub Actions, but we are considering this. The UX collapses outputs when more than three subagents run in parallel to manage complexity.

## Can subagents be configured to use specific MCP tools?

Yes, when creating a subagent, you can specify which tools it has access to using the `tools` field in the configuration. In the subagent configuration file, you can either omit the tools field to inherit all tools from the main thread, or you can specify individual tools as a comma-separated list for more granular control. Learn more about this in our Claude Docs: **[Subagents - Available tools](https://docs.claude.com/en/docs/claude-code/sub-agents#available-tools)**.

## How can we manage Claude Code costs, especially for automated workflows?

For automated workflows like security reviews, switch from Opus to Sonnet using the **[claude --model <alias|name> configuration option](https://docs.claude.com/en/docs/claude-code/model-config)** for cost savings. You can also monitor usage through your console dashboard and set appropriate rate limits. Note that you can use Workspaces to set more granular spend limits for different user groups. Read more about Workspaces here: **[Creating and managing Workspaces in the Claude Console](https://support.claude.com/en/articles/9796807-creating-and-managing-workspaces-in-the-claude-console)**. We also allow you to view spend per API key in the Console. Refer to this article for more information: **[Cost and Usage Reporting in the Claude Console](https://support.claude.com/en/articles/9534590-cost-and-usage-reporting-in-the-claude-console)**.

## Can Claude Code work through corporate proxies like LiteLLM?

Yes, Claude Code supports corporate proxy configurations as long as they support the Anthropic API spec. Follow the proxy setup instructions in our Claude Docs: **[Proxy configuration](https://docs.claude.com/en/docs/claude-code/network-config#proxy-configuration)**. Common issues arise from port restrictions in restricted environments.

## How do we add users to Claude Code when using a Console account?

Add users directly to your Console organization with a Claude Code User or Developer role - that's all that's needed. Users then run /login from within Claude Code and select the intended Console account. Do not try to manually create API keys in the Claude Code workspace.

## Is there team-based memory or knowledge sharing beyond Claude.md files?

Currently, Claude.md files are the primary mechanism. IT teams can inject standardized Claude.md files into every machine's .claude directory for org-wide configurations. More advanced team memory features are being explored but not yet available.

## How do permissions work in Claude Code, and why aren’t my allow lists being respected?

Permissions use pattern matching in .claude/settings.json or settings.local.json. Wildcard syntax can be tricky - "Bash(atlassian-api:*)" should work but may need exact command matching. Use "Yes, and don't ask again for similar commands" to build up permissions incrementally. Check both global (~/.claude/settings.json) and local settings files.

## Does Claude Code index my entire codebase or use a vector database to store information about my codebase?

No. Claude Code has access to a system prompt and a series of tools that it can use to navigate your codebase on command. For example, if Claude Code needs to understand something about your codebase, it will use a search tool to search through your codebase and read files on command. We find that this is more effective and flexible than full codebase indexing: Claude Code is *really* good at knowing how to sift through a codebase to gather context it needs on the fly!

## Can Claude Code integrate with CI/CD, version control, and observability platforms?

Yes, Claude Code integrates with GitHub Actions for CI/CD, supports git operations, and can connect to various platforms via MCP servers. See our Claude Docs for more information:

- **[Claude Code GitHub Actions](https://docs.claude.com/en/docs/claude-code/github-actions)**

- **[Claude Code GitLab CI/CD](https://docs.claude.com/en/docs/claude-code/gitlab-ci-cd)**

## Why am I seeing "Workflow validation failed" errors in GitHub Actions?

This typically occurs with reusable workflows. Check that your workflow syntax is correct and that all required parameters are passed. If the error persists, file an issue here with your workflow configuration: **[github.com/anthropics/claude-code-action](https://github.com/anthropics/claude-code-action)**.


Source: https://support.claude.com/en/articles/12618689-use-claude-code-in-the-cloud

# Use Claude Code in the cloud

A cloud session is a Claude Code session that runs on cloud infrastructure instead of on your machine, working with code from your GitHub repositories. You can start one from Claude Desktop, from Claude Code on the web at claude.ai/code, from Claude Mobile, or from your terminal with `claude --cloud`. This article explains how cloud sessions work, when to use them instead of a local session in Claude Desktop, your terminal, or your IDE, and what workflows they enable.

## What cloud sessions provide

Cloud sessions let you delegate tasks to Claude that run without your active supervision. You select a GitHub repository, describe what you want done, and Claude works on the task in the cloud. Once Claude Code has started working on a task, you can leave the page completely; Claude will continue its work. When finished, Claude will automatically create a pull request with changes for you to review.

This feature works with repositories you may not have on your local machine. You can kick off tasks on any GitHub repository you have access to without needing to clone it locally or set up a development environment. This makes it useful for projects you contribute to occasionally or for exploring codebases you're still learning about.

Cloud sessions enable asynchronous development workflows. In a local session in your terminal or editor, you typically work synchronously: you make a request, wait for Claude to respond, review the changes, then make another request. Synchronous work like this gives you fine-grained control but requires your attention throughout the process. A cloud session handles this differently: you can assign a larger task, let Claude work independently, and return later to review the completed work.

You can also run multiple tasks in parallel. Since each task runs in its own isolated environment, you can have Claude working on several different issues or repositories simultaneously. Each task proceeds independently and creates its own pull request when complete. More than one task can work on the same repository at the same time.

---

## How it works

When you start a cloud session, Claude Code creates an isolated virtual machine for your work. Your GitHub repository is cloned into this environment, which comes pre-configured with common development tools and language ecosystems.

Claude prepares the environment by running any setup commands you've defined in your repository's configuration. This includes installing dependencies, setting up databases, or running other initialization steps your project needs. If your task requires network access, maybe to install packages or fetch data, you can configure the level of internet access the environment has.

Once the environment is ready, Claude begins working on your task. Claude reads your code, makes changes, writes tests, and runs commands to verify the work. You can monitor progress and provide guidance through the web interface if needed.

When Claude completes the task, it pushes the changes to a new branch in your GitHub repository. You receive a notification and can review the changes, then create a pull request directly from the interface. The pull request includes all of Claude's work, ready for your review and any additional changes you want to make.

Each task runs in complete isolation. The virtual machine exists only for that specific task and includes security controls like restricted network access and protected credential handling. Your GitHub authentication is managed through a secure proxy, so credentials never exist directly in the environment where Claude is working.

---

## When to use cloud sessions vs. local sessions

Some tasks are well suited to running asynchronously in the cloud, while others are best run locally in Claude Desktop, your terminal, or your IDE.

### Use cloud sessions for:

- **Well-defined tasks with clear requirements:** When you can describe exactly what needs to be done and don't expect to need to steer Claude mid-task, a cloud session lets you start the work and return when it's complete.

- **Background work on bug backlogs:** You can assign Claude multiple issues from your backlog and let them run in parallel. Each task proceeds independently, allowing you to tackle several fixes at once without monitoring each one individually.

- **Repositories you don't have locally:** If you need to make changes to a repository you haven't cloned or don't want to set up on your machine, a cloud session handles the environment setup for you.

- **Tasks you want to queue up:** When you have a list of changes to make but don't want to work on them right now, you can start them in the cloud and review the results later. This lets you batch similar work or delegate tasks during times when you're focused on something else.

### Use local sessions in Claude Desktop, your terminal, or your IDE for:

- **Tasks needing frequent course correction:** When you're not sure exactly what the right approach is or expect you'll need to redirect Claude based on what you see, a local session gives you immediate feedback. You can adjust direction as Claude works rather than waiting for a complete result.

- **Exploratory work with unclear requirements:** If you're figuring out how to solve a problem or investigating different approaches, a local session lets you refine your request as you learn. The back-and-forth helps clarify requirements that weren't obvious at the start.

- **Local development with uncommitted changes:** When you're actively developing and have uncommitted work in your local repository, using Claude Code locally keeps everything in one place. You can iterate quickly on changes without needing to commit or push work that isn't ready yet.

- **Tasks requiring immediate feedback:** If you need to see results quickly and want to iterate rapidly, a local session provides lower latency. You can watch Claude work in real-time and stop or redirect if something goes wrong early in the process.

---

## Example use cases

### Backend changes with test-driven development

Let Claude write tests that define the expected behavior, then implement the code to make those tests pass. This works particularly well for backend changes where behavior can be validated through automated testing.

**Example prompt:**

```
Add rate limiting to the /api/search endpoint.

The rate limiter should:
- Allow 100 requests per minute per API key
- Return 429 status when limit exceeded
- Reset limits after 60 seconds
- Track different API keys independently

Use a TDD approach: write comprehensive tests first, then implement the rate limiting logic to pass them.
```

**When to use this approach:** This works well in a cloud session because the tests give Claude clear validation criteria to work towards. You don't need to monitor Claude's progress since the tests will catch issues and guide iteration toward a working solution. The self-contained nature of the task, where Claude writes tests then makes them pass, doesn't require your input once started.

**What makes this effective:** Claude can iterate on the implementation without your supervision, using test failures to identify and fix problems. The task runs longer than a simple code change, but you can let it complete in the background. When you review the pull request, both the tests and implementation are ready, and you have confidence the solution works because the tests pass.

### Documentation updates

Generate or update technical documentation such as README files, API documentation, code comments, or user guides.

**Example prompt:**

```
Update CHANGELOG.md with all changes since the v2.3.0 release:
  - Review commits on main branch since that tag.
  - Categorize changes into "Added, "Changed, "Fixed", and "Removed" sections.
  - Include the commit hash for each entry.
```

**When to use this approach:** Changelog updates are well suited to a cloud session because Claude can review commit history independently and format entries without guidance. The task is tedious to do manually but straightforward enough that Claude can complete it without questions about which commits to include or how to categorize them.

**What makes this effective:** You can delegate the entire changelog update and review the result when complete. Claude reads through commits, extracts meaningful changes, and follows your existing changelog format.

### Refactoring with clear scope

Restructure code to improve organization or readability when you can define clear boundaries for the change. This includes extracting code, splitting up large files, or organizing module structure.

**Example prompt:**

```
The UserService class in /src/services/user.go has 800 lines long.
Split it into three focused services:
  - UserAuthService (login/logout/sessions)
  - UserProfileService (profile CRUD operations)
  - UserPreferencesService (settings/preferences)

Ensure all tests still pass.
```

**When to use this approach:** Refactoring with clear constraints works well in a cloud session because you can set clear boundaries for Claude to follow. Test suites can provide validation, allowing Claude to verify the refactor didn't break any existing functionality.

**What makes this effective:** The task takes time, but doesn't need your active input once the structure is defined. You can start the refactor and review the organized result later, rather than monitoring Claude as it works through the task. The clear scope means Claude is unlikely to need guidance mid-task.

---

## Tips for effective use

- Consider adding a test suite to your repository so Claude more easily verify that it has successfully completed a task

- Specify success criteria rather than vague goals like "improve" or "fix"

- Define what should change and what should stay the same in your prompt

- Scope tasks with clear boundaries so Claude doesn't need guidance mid-task

- f you’re thinking “I’ll need to see how this goes first,” consider a local session instead

- Use "Open in CLI" if you realize mid-task that you need to provide guidance


Source: https://support.claude.com/en/articles/14233555-set-up-code-review-for-claude-code

# Set up Code Review for Claude Code

Code Review analyzes your GitHub pull requests and posts findings as inline comments on the lines of code where it found issues. A fleet of specialized agents examine the code changes in the context of your full codebase, looking for logic errors, security vulnerabilities, broken edge cases, and regressions.

This article covers how to enable Code Review, configure review triggers, customize what gets flagged, and troubleshoot common setup issues.

**Note:** Code Review is available on Team and Enterprise plans. It isn’t available for organizations with zero data retention enabled. Code Review usage is billed separately through usage credits and doesn’t count against your plan’s included usage.

---

## How Code Review works

Once an organization enables Code Review, it can trigger automatically when a pull request opens, on every push, or only when someone manually requests a review. When a review runs, multiple agents analyze the diff and surrounding code in parallel. Each agent looks for a different class of issue, then a verification step checks results against actual code behavior to filter out false positives.

Findings are deduplicated, ranked by severity, and posted as inline comments on the specific lines where issues were found. If no issues are found, Claude posts a short confirmation comment on the PR. Reviews don’t approve or block your PR, so existing review workflows stay intact.

Reviews scale in cost with PR size and complexity, completing in 20 minutes on average.

### Severity levels

Each finding is tagged with a severity level:

| **Marker** | **Severity** | **Meaning**                                                        |
| ---------- | ------------ | ------------------------------------------------------------------ |
| 🔴          | Normal       | A bug that should be fixed before merging                          |
| 🟡          | Nit          | A minor issue, worth fixing but not blocking                       |
| 🟣          | Pre-existing | A bug that exists in the codebase but wasn’t introduced by this PR |

Findings include a collapsible extended reasoning section you can expand to see why Claude flagged the issue and how it verified the problem.

### What Code Review checks

By default, Code Review focuses on correctness: bugs that would break production, not formatting preferences or missing test coverage. You can expand what it checks by adding guidance files to your repository.

---

## Set up Code Review

The steps below cover setup for repositories on github.com. If your repositories are on a self-hosted GitHub Enterprise Server (GHES) instance, see **[Claude Code with GitHub Enterprise Server](/docs/en/github-enterprise-server)** for the full setup guide.

Owners and Primary Owners of Team and Enterprise plans can enable Code Review once for the organization and select which repositories to include. In addition to an owner role within your Claude organization, you’ll need permission to install GitHub Apps in your GitHub organization.

1. Go to **[Organization settings > Claude Ship](https://claude.ai/admin-settings/claude-ship)**.

2. Turn on the switch under Review, then click "Turn on." If a "Connect GitHub" window opens, click "Connect" and authorize Claude on GitHub. If Code Review turns on right away and no other window opens, your organization has already linked the Claude GitHub App or added repositories. To add repositories, click "Add" above the repositories table.

3. Follow the prompts to install the Claude GitHub App to your GitHub organization. The app requests read and write permissions for contents, issues, and pull requests.

4. Choose which repositories to enable for Code Review. If you don’t see a repository, confirm you gave the Claude GitHub App access to it during installation.

5. Set a review trigger for each repository using the **Review Behavior** dropdown (see the next section for details on each option).

To verify setup, open a test PR. If you chose an automatic trigger, a check run named **Claude Code Review** should appear within a few minutes. If you chose Manual, comment “@claude review” on the PR to start the first review.

---

## Choose a review trigger

After setup, the **Code Review** section shows your repositories in a table. For each repository, choose when reviews run:

- **Once after PR creation:** The review runs once when a PR is opened or marked ready for review.

- **After every push:** The review runs on every push to the PR branch, catching new issues as the PR evolves. Claude auto-resolves threads when you fix previously flagged issues. This runs the most reviews and costs the most.

- **Manual:** Reviews start only when someone comments “@claude review” on a PR. Useful for high-traffic repos where you want to select which PRs get reviewed.

The repositories table also shows the average cost per review for each repo based on recent activity.

---

## Manually trigger reviews

Comment "@claude review" on a pull request to start a single review without opting that PR into push-triggered reviews. This works regardless of the repository's configured trigger.

Comment "@claude review always" to start a review and opt that PR into push-triggered reviews going forward. Comment "@claude review stop" to turn them off.

For the comment to trigger a review:

- Post it as a top-level PR comment, not an inline comment on a diff line.

- Put “@claude review” at the start of the comment.

- You must have write access to the repository.

- The PR must be open and not a draft.

If a review is already running, the request is queued until the in-progress review completes.

---

## Customize reviews

Code Review reads two files from your repository to guide what it flags. Both are additive on top of the default correctness checks.

### CLAUDE.md

Code Review reads your repository’s CLAUDE.md files and treats newly introduced violations as nit-level findings. If your PR changes code in a way that makes a CLAUDE.md statement outdated, Claude flags that the docs need updating too.

Claude reads CLAUDE.md files at every level of your directory hierarchy, so rules in a subdirectory’s CLAUDE.md apply only to files under that path.

### REVIEW.md

Add a REVIEW.md file to your repository root for review-specific rules. Use it to encode:

- Company or team style guidelines

- Language- or framework-specific conventions not covered by linters

- Things Claude should always flag (for example, “any new API route must have an integration test”)

- Things Claude should skip (for example, “don’t comment on generated code”)

Claude auto-discovers REVIEW.md at the repository root. No configuration is needed.

---

## Pricing and usage

Code Review is billed based on token usage. Each review averages $15–25 in cost, scaling with PR size, codebase complexity, and how many issues require verification.

Code Review usage is billed separately through usage credits and doesn’t count against your plan’s included usage. The review trigger you choose affects total cost:

- **Once after PR creation** runs once per PR.

- **After every push** runs on each push, multiplying cost by the number of pushes.

- **Manual** incurs no cost until someone comments “@claude review.” That comment runs one review. Additional pushes to the PR trigger reviews automatically only after someone comments "@claude review always."

Costs appear on your Anthropic bill regardless of whether your organization uses AWS Bedrock or Google Vertex AI for other Claude Code features.

To set a monthly spend cap, go to **[Organization settings > Usage](https://claude.ai/admin-settings/usage)** and configure the limit for the Claude Code Review service.

Monitor spend via the weekly cost chart in the analytics dashboard or the per-repo average cost column in admin settings.

### View usage

Go to the **[Code Review analytics dashboard](https://claude.ai/analytics/code-review)** to see activity across your organization. The dashboard shows:

- **PRs reviewed:** Daily count of pull requests reviewed over the selected time range.

- **Cost weekly:** Weekly spend on Code Review.

- **Feedback:** Count of review comments that were auto-resolved because someone addressed the issue.

- **Repository breakdown:** Per-repo counts of PRs reviewed and comments resolved.

---

## Troubleshooting

### Repositories don’t appear after installing the GitHub App

If you’ve installed the Claude GitHub App but your repositories don’t appear in the admin panel:

1. Confirm the Claude GitHub App has access to the repositories you expect. Go to your GitHub organization’s settings, find the Claude GitHub App under **Installed GitHub Apps**, and check whether it has access to all repositories or only selected ones.

2. If your organization uses GitHub Enterprise Cloud with Enterprise Managed Users (EMU), authorize Claude while you're signed in with your managed account and have an active SSO session. There's no separate enterprise-level approval step.

3. Try disconnecting and reconnecting your GitHub account in Claude. Go to **[your connectors](https://claude.ai/customize/connectors/yours)**, disconnect GitHub, and connect it again. Which repositories the App can access is managed on GitHub's side, covered in step 1.

4. If the issue persists, **[contact our Support team](https://support.claude.com/en/articles/9015913-how-to-get-support)** with your organization name and GitHub organization name so we can investigate.

### Code Review doesn’t start on a new PR

If no check run appears after opening a PR:

- Confirm the repository is listed and enabled in your admin settings.

- Check the review trigger setting. If it’s set to Manual, you’ll need to comment “@claude review” on the PR to start a review.

- Make sure the PR isn’t a draft. Code Review doesn’t run on draft PRs.

- Verify the Claude GitHub App still has access to the repository in your GitHub organization’s settings.

### GitHub Enterprise Cloud with IP restrictions

If your GitHub Enterprise Cloud organization restricts access by IP address, the Claude GitHub App may be unable to access your repositories. To fix this, **[enable IP allow list inheritance for installed GitHub Apps](https://docs.github.com/en/enterprise-cloud@latest/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/managing-allowed-ip-addresses-for-your-organization#allowing-access-by-github-apps)** in your GitHub enterprise settings. The Claude GitHub App registers its IP ranges, so enabling this setting allows access without manual configuration. To **[add the ranges to your allow list manually](https://docs.github.com/en/enterprise-cloud@latest/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/managing-allowed-ip-addresses-for-your-organization#adding-an-allowed-ip-address)** instead, or to configure other firewalls, see the **[Anthropic API IP addresses](https://platform.claude.com/docs/en/api/ip-addresses)**.

### GitHub Enterprise Server (self-hosted)

Self-hosted GitHub Enterprise Server (GHES) is supported through a separate setup flow. See **[Claude Code with GitHub Enterprise Server](/docs/en/github-enterprise-server)** for full instructions.

Common GHES setup issues:

- **"Public cannot be private" error during setup:** Your GHES hostname must resolve to a publicly routable IP address. Code Review reaches your server over the internet, so internal or private network addresses won't work. Update DNS or your network configuration so the hostname resolves to a public IP, then retry.

- **GitHub Enterprise Cloud with Data Residency is a different product.** GitHub Enterprise Cloud with data residency (.ghe.com) is also supported. An Owner follows the GitHub Enterprise Server admin setup and enters the `ghe.com` hostname.

---

## Frequently asked questions

### Is Code Review available as a capability when creating a custom role?

No, Code Review is not available to add to a **[custom role](https://support.claude.com/en/articles/13930452-manage-custom-roles-on-enterprise-plans)** at this time.

---

## Related resources

- **[Plugins](/docs/en/discover-plugins)** — Browse the plugin marketplace, including a code-review plugin for running on-demand reviews locally before pushing.

- **[GitHub Actions](/docs/en/github-actions)** — Run Claude in your own GitHub Actions workflows for custom automation beyond Code Review.

- **[GitLab CI/CD](/docs/en/gitlab-ci-cd)** — Self-hosted Claude integration for GitLab pipelines.


Source: https://support.claude.com/en/articles/15924927-use-claude-code-cli-with-a-screen-reader

# Use Claude Code CLI with a screen reader

The screen reader mode brings Claude Code back to the basic terminal experience: plain, sequential text with added labels and cues and no visual embellishments. It was built with and for screen reader users, and it's useful to anyone who wants plain output for braille displays, slow connections, or transcripts.

## Turn on the screen reader mode

The screen reader mode requires Claude Code version 2.1.181 or later and it can be enabled in multiple ways:

- For one session: run `claude --ax-screen-reader`

- For every session in a terminal: set the environment variable `CLAUDE_AX_SCREEN_READER=1`

- Permanently: add `"axScreenReader": true` to your Claude Code settings file (`~/.claude/settings.json`)

The first line of the session announces that the screen reader mode is on. In Claude Code v2.1.206 and later it announces: `[Screen Reader Mode: on via flag]` (or `via env` / `via settings`).

## What to expect

- **Your prompts and Claude’s responses are labeled.** Your messages start with `you:` and Claude's replies start with `claude:`. Tool activity starts with `tool:` and permission prompts with `Permission Required:`. The labels are also searchable, so you can use your terminal's search to jump between parts of the conversation.

- **Menus become numbered lists.** Instead of moving a highlight with the arrow keys, you hear each option as a numbered line, then type the number of the option you want and press Enter. For yes-or-no prompts, type `y` or `n` and press Enter.

- **Visual decorations are removed.** Spinners, progress animations, and in-place redraws become plain text that reads in order, and decorative characters such as box-drawing lines are removed.

- **A terminal bell tells you when Claude needs you.** You'll hear your terminal's alert sound when Claude finishes a reply, when a permission prompt appears, and when a long-running tool finishes. If you don't hear it, check the bell setting in your terminal application—some terminals keep the alert sound off by default. Claude Code's own notification channel can be set with `/config` under notifications.

To explore comprehensive documentation regarding line markers, list navigation, and existing constraints, visit the **[Accessibility section of the Claude Code guide](/docs/en/accessibility)**.

## Report an issue

​​If something doesn't work with your screen reader or terminal, open an issue at **[the Claude Code GitHub repository](https://github.com/anthropics/claude-code/issues)** and mention your screen reader in the title. Please include your operating system, terminal application, and screen reader name and version.

**Note:** One setting that's easy to mix up: `CLAUDE_CODE_ACCESSIBILITY=1` is a different, unrelated setting—it keeps the terminal cursor visible for screen magnifiers and does not turn on screen reader mode. For a screen reader, use the methods above.


Source: https://support.claude.com/en/articles/14552382-your-first-day-in-claude-code

# Your first day in Claude Code

**Goal:** In about 15 minutes, you’ll open Claude Code, sign in, and complete your first AI-assisted change. This guide covers only what you need on day one; links to deeper material appear at the end.

---

## Step 1: Open Claude Code (2 minutes)

**Recommended:** Download **Claude Desktop**, sign in with your paid plan, and open the “Code” tab. Claude Desktop includes Claude Code, so there’s nothing else to install. Follow the **desktop quickstart** in the Claude Code docs for your first session, then skip to Step 3.

To use the terminal instead, pick the command that matches your machine and paste it into a terminal.

| **Your setup**       | **Command**                                      |
| -------------------- | ------------------------------------------------ |
| macOS / Linux / WSL  | `curl -fsSL https://claude.ai/install.sh | bash` |
| Windows (PowerShell) | `irm https://claude.ai/install.ps1 | iex`        |
| Homebrew             | `brew install --cask claude-code`                |
| npm (Node 18+)       | `npm install -g @anthropic-ai/claude-code`       |

**Tip:** Do not run the npm install with `sudo`, as this causes file-permission problems later.

Verify the installation:

```
claude --version
```

---

## Step 2: Sign in (2 minutes)

If you’re using Claude Desktop, you’re already signed in and Claude Code uses the same account. Skip to Step 3.

In the terminal, how you authenticate depends on how your organization has provisioned access. Pick one of the following:

| **If your organization uses…** | **Do this**                                                                                                                    |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------ |
| A paid Claude plan             | Run `claude`, then `/login` and approve the request in your browser (including SSO if prompted). This is the most common path. |
| An Anthropic Console API key   | Run `export ANTHROPIC_API_KEY=sk-ant-…`, then run `claude`.                                                                    |
| Amazon Bedrock                 | Run `export CLAUDE_CODE_USE_BEDROCK=1`, configure your AWS credentials, then run `claude`.                                     |
| Google Vertex AI               | Run `export CLAUDE_CODE_USE_VERTEX=1`, configure your GCP credentials, then run `claude`.                                      |

If you are unsure which method applies, check with your administrator or try `/login` first, which is the default for most organizations.

---

## Step 3: Open a project (1 minute)

In Claude Desktop, start a new session in the “Code” tab and choose the folder for the repository you want to work on. In the terminal, start Claude Code from inside the repository:

```
cd path/to/your/project
claude
```

Claude Code reads your files on demand, so there’s nothing to upload or attach.

---

## Step 4: Understand the one safety rule (1 minute)

In manual mode, Claude asks before changing a file or running most commands. By default, new terminal and VS Code sessions start in auto mode instead: Claude works without routine prompts, and a separate model, the classifier, checks actions such as shell commands and network requests. To be asked, press Shift+Tab until the status bar shows "manual mode on," or choose "Manual" in Claude Desktop's mode selector. When it proposes a change, you will see a diff and three choices:

- **Yes** — apply this single change.

- **Yes, and don't ask again for edits** — auto-approve file edits for the remainder of the session.

- **No** — reject the change and explain why.

You can press **Shift+Tab** at any time to cycle between modes (Auto → Manual → Accept edits → Plan). If a change produces an unexpected result, your git history remains untouched until you commit, so `git checkout` will undo it.

---

## Step 5: Five things to try first

Copy and paste these into the prompt one at a time. Each example demonstrates a different core capability.

### 1. Get oriented

```
Give me a 5-bullet summary of what this codebase does and where the entry point is.
```

*Why this is useful:* It shows how Claude explores files on its own, without being pointed at specific paths.

### 2. Find something

```
Where is user authentication handled? Show me the file and the key function.
```

*Why this is useful:* It is often faster than `grep` when you do not know the exact symbol or filename.

### 3. Make a safe edit

```
Add a docstring to the function <name> in <file>. Keep it to 2 lines.
```

*Why this is useful:* It lets you practice reviewing and approving a diff on a low-risk change.

### 4. Fix something real

```
This test is failing: <paste the error>. Find the cause and fix it.
```

*Why this is useful:* This is the primary workflow—you describe the symptom, and Claude investigates and proposes a fix.

### 5. Let it handle git

```
Stage my changes and write a commit message that follows our existing style.
```

*Why this is useful:* Claude can run `git` on your behalf (with approval) and will match your repository's existing commit conventions.

---

## Step 6: Before you finish for the day

Run this once per project:

```
/init
```

This generates a `CLAUDE.md` file at your project root that captures your codebase's conventions. Claude reads it automatically at the start of every session, so future responses will already be tailored to your project. It is the single highest-value setup step you can take.

---

## Next steps

You have now opened Claude Code, signed in, made an edit, and set up project memory. When you are ready to go further, the official documentation covers **[memory and CLAUDE.md](/docs/en/memory)**, **[built-in commands](/docs/en/commands)**, and **[interactive-mode shortcuts](/docs/en/interactive-mode)** in depth.

If you ran into problems during install or login, see the **[troubleshooting guide](/docs/en/troubleshooting)**.


Source: https://support.claude.com/en/articles/14552983-models-usage-and-limits-in-claude-code

# Models, usage, and limits in Claude Code

This guide explains which model you are using, how usage is metered, and how to keep long sessions within their context and usage limits.

---

## How usage is metered

How you signed in determines how usage is metered. Everything else about Claude Code behaves the same way regardless.

| **You signed in with…**                                                                | **You get**                                                                      | **What "running out" looks like**                      |
| -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- | ------------------------------------------------------ |
| Claude Enterprise seat (signed in through Claude Desktop, or `/login` in the terminal) | A pool of usage included in your organization's plan, reset on a rolling window. | A "limit reached, resets at *time*" message.           |
| API key (Console, Bedrock, Vertex, or Microsoft Foundry)                               | Pay-as-you-go, billed per token to that cloud or Console account.                | No hard stop; the account is charged for what it uses. |

If you signed in with an Enterprise seat, you generally do not need to think about tokens until you reach a limit. If you are using an API key, the **`/cost`** command shows your running spend for the current session.

---

## Choosing a model

Run **`/model`** at any time to see which model you're using, check which models are available to your account, and switch between them. Your default model depends on how you signed in and on your organization's settings. As a rough guide:

- **Opus** is the recommended starting point for most coding, and offers deeper reasoning for harder problems such as large cross-cutting refactors, difficult debugging, or architectural decisions. It uses meaningfully more of your quota, so consider switching to Sonnet for routine work.

- **Sonnet** is a good choice for lighter, well-scoped tasks. It is fast, capable, and cost-efficient.

- **Haiku** is the fastest and cheapest option, well suited to quick lookups, simple edits, or high-volume scripted runs.

You can change models mid-session without losing your conversation. A common pattern is to plan with Opus and execute with Sonnet.

**Note:** Exact model names, versions, and availability change over time. The `/model` command is always the source of truth for your account.

---

## What actually consumes tokens

Every turn sends three things to the model:

1. **The conversation so far** — every previous message in this session.

2. **Project context** — your `CLAUDE.md` and any files Claude has read.

3. **Your new prompt.**

Of these, the first item grows the fastest. A long debugging session in which Claude has read twenty files and produced fifteen diffs is carrying all of that on every subsequent message. This is where both cost and context limits originate.

---

## Managing the context window

The **context window** is the maximum amount of text the model can consider at once. Claude Code shows a live indicator of how full it is. When it fills up, Claude can no longer see the oldest parts of the conversation clearly and quality drops.

Two commands keep it under control:

- **`/clear`** wipes the conversation and starts fresh. Your `CLAUDE.md` and project files remain available; only the chat history is removed. Use this whenever you switch tasks, as it is the single most effective lever for both quality and cost.

- **`/compact`** summarizes the conversation so far into a short recap, freeing up space while preserving the essential context. Use this when you are mid-task and need to keep going. Claude Code also auto-compacts when you get close to the limit, so you will rarely hit a hard wall.

**Rule of thumb:** use `/clear` when starting a new task, and `/compact` when continuing a long one.

---

## Five habits that stretch your usage furthest

Almost every "I burned through my limit by lunchtime" report traces back to one of these five.

### 1. Clear between tasks

Every previous message is resent on every turn, so a session that has wandered through three unrelated problems pays for all three on each new message.

**In practice:** you just finished debugging a login redirect and now want to write a database migration. Run `/clear` first. A simple test: if your next prompt would make perfect sense in a brand-new session, clear before sending it. Your `CLAUDE.md` and project files stay put; only the chat history goes.

**One warning:** `/clear` cannot be undone. If you might still need something from the history, copy it out first or run `/compact` instead, which preserves a summary rather than wiping everything.

### 2. Match the model to the job

Opus costs several times more per turn than Sonnet, and Sonnet more than Haiku. Spending Opus on routine work is the fastest way to drain a daily limit.

**Reasonable defaults:** Opus for most coding (features, debugging, refactors, architecture calls); Sonnet for lighter, well-scoped tasks; Haiku for quick mechanical work (renames, log lines, regex explanations, boilerplate).

### 3. Point at files instead of pasting them

Anything you paste sits in context, in full, for the rest of the session. Referencing a file by path lets Claude read selectively and focus on the part you care about.

**In practice:** instead of pasting `auth.ts`, write look at the `validateToken` function in `src/auth.ts` — mentioning the path lets Claude open and read selectively. (Note that the @ prefix injects the entire file plus its `CLAUDE.md` tree into context, so use a bare path when you are trying to *save* tokens.) For logs and stack traces, trim to the relevant 20 or 30 lines before pasting. For anything large (lockfiles, build logs, data dumps), put it on disk and reference the path.

### 4. Keep **CLAUDE.md** lean

This file is prepended to *every* turn. Prompt caching means turns after the first are billed at the much cheaper cache-read rate, so the dollar cost is lower than the raw line count suggests, but it still occupies context-window space on every message.

**The rule: two strikes, keep it tight.** Only add a note the second time you have to correct Claude on the same thing (first-time issues are usually one-offs). Keep the file under roughly 200 lines; if something new needs to go in and there's no room, something old has to come out.

**When to update it:** right after a session where you had to correct Claude twice on the same thing. That's when the fix is fresh and takes a minute to write down. Every few weeks, read the whole file and delete anything that is no longer true or whose purpose you can't remember. Stale notes are worse than missing notes because they actively misdirect Claude.

### 5. Ask for a plan before big changes

A plan costs a few hundred tokens. A wrong 400-line diff that you revert and regenerate costs thousands, twice, plus the turns spent explaining what went wrong. **In practice:** for anything touching more than two or three files, switch to Plan Mode or just ask: "Before changing anything, list the files you'll touch and what you'll do in each." Read the list, correct it in plain English ("skip `legacy/`, and don't touch the tests yet"), then let it execute.

**Pro tip: plan with Opus, execute with Sonnet.** The highest-value use of Opus is writing the plan itself, where deeper reasoning actually pays off. Once a good plan exists, execution is mostly mechanical and Sonnet handles it at a fraction of the cost. This pattern is built in as `/model opusplan`, which uses Opus while planning and Sonnet for execution. Switching models doesn't clear the conversation, so Sonnet still sees everything Opus produced.

---

## What to do when you reach a limit

- **Enterprise seat users:** the message tells you when your window resets. In the meantime you can switch to a lighter model with `/model`, or, if your organization allows it, temporarily fall back to an API key.

- **API key users:** there is no usage cap, but check `/cost` and your Console or cloud-provider dashboard if spend is a concern. Unexpectedly high numbers almost always trace back to very long sessions that were never cleared.

- **Context window full** (which is different from a usage limit): run `/compact` to keep going, or `/clear` if the older history is no longer needed.

---

## Quick reference

| **Command** | **What it does**                                          |
| ----------- | --------------------------------------------------------- |
| `/model`    | See and switch available models.                          |
| `/cost`     | Show this session's token and dollar usage (API billing). |
| `/clear`    | Start a fresh conversation (project memory stays).        |
| `/compact`  | Summarize history to free up context.                     |
| `/context`  | Inspect what is currently loaded into context.            |


Source: https://support.claude.com/en/articles/14552646-troubleshoot-claude-code-installation-and-authentication

# Troubleshoot Claude Code installation and authentication

These ten issues account for the large majority of installation and authentication support tickets related to Claude Code. Each entry includes the most reliable fix.

**Note:** If you’re using Claude Code in Claude Desktop, there’s nothing to install. Sign in to the app with your paid Claude plan and open the “Code” tab. If a terminal install is giving you trouble, Claude Desktop is also the quickest way to get unblocked.

## 1. claude: command not found right after installing.

The installer added `claude` to your PATH, but your current shell has not picked it up yet. Open a new terminal, or run `source ~/.zshrc` (or `~/.bashrc`). On Windows, close and reopen PowerShell.

## 2. npm install fails with EACCES / permission denied.

This usually means the install was run with `sudo`, or your global npm directory is root-owned. Do not use sudo. Instead, use the native installer (`curl -fsSL https://claude.ai/install.sh | bash`), or fix npm's prefix with `npm config set prefix ~/.npm-global` and add that `bin` directory to your PATH.

## 3. "Node version not supported" or silent crash on launch.

Claude Code requires **Node 18 or later**. Check your version with `node -v`. If it is older, install a current version via `nvm install --lts`, or use the native installer, which bundles its own runtime and avoids this issue entirely.

## 4. WSL: **claude** runs the Windows Node instead of Linux Node.

Windows PATH leaks into WSL and overrides nvm. Prepend your Linux node to PATH in `~/.bashrc`: `export PATH="$HOME/.nvm/versions/node/$(nvm current)/bin:$PATH"`

## 5. Installer hangs or fails behind a corporate network.

The download host (`downloads.claude.ai`) is likely blocked. Set your proxy first with `export HTTPS_PROXY=http://proxy.example.com:port`, then re-run the installer. If that is not possible, ask your IT team for the offline package.

## 6. **SELF_SIGNED_CERT_IN_CHAIN** or other TLS errors.

Your company injects its own certificate. Point Node at the corporate CA bundle: `export NODE_EXTRA_CA_CERTS=/path/to/company-ca.pem` Add it to your shell profile so it persists.

## 7. **/login** opens a browser but the terminal never finishes ("Waiting for authentication…").

This usually means the localhost callback is blocked, which is common over remote SSH, in devcontainers, or behind a strict firewall. Use the manual flow instead: copy the URL printed in the terminal, complete login in any browser, then paste the returned code back into the terminal.

## 8. "Not authenticated" even though you set ANTHROPIC_API_KEY.

There are three common causes: the key was exported in a different shell (run `echo` `$ANTHROPIC_API_KEY` to check), Claude Code has not yet been told to trust this key (it prompts once on first use; until you approve, `ANTHROPIC_API_KEY` takes precedence over any OAuth session only after that approval), or the key is a Console key but your organization requires SSO login instead.

## 9. Bedrock / Vertex: "Could not load credentials."

Claude Code uses the standard provider SDKs, so the fix is the same as for any AWS/GCP CLI tool. For Bedrock, confirm `aws sts get-caller-identity` works and `AWS_REGION` is set to a region where your model is enabled. For Vertex, confirm `gcloud auth application-default login` has been run and that `ANTHROPIC_VERTEX_PROJECT_ID` and `CLOUD_ML_REGION` are set.

## 10. It installed and authenticated, but every request errors with 403 / "model not available."

Your account exists but does not have access to the model Claude Code is requesting. For Enterprise seats, confirm that your seat is active in your organization's admin settings. On Bedrock or Vertex, confirm that the specific Claude model is enabled in that region or project. As a quick workaround, run `/model` and select a model you know you have access to.

## Still stuck?

Run `claude doctor` from your normal shell (not from inside a Claude session). It prints a diagnostic report you can attach to a support ticket. For the full list of known issues, see the **[troubleshooting guide](/docs/en/troubleshooting)**.


Source: https://support.claude.com/en/articles/14553240-give-claude-context-claude-md-and-better-prompts

# Give Claude context: CLAUDE.md and better prompts

Claude Code works well out of the box, but it becomes noticeably more effective once it knows your project's conventions and once you adopt a few prompting habits. This guide covers both.

---

## Part 1 — CLAUDE.md: your project's memory

### What it is

`CLAUDE.md` is a plain markdown file that Claude automatically reads at the start of **every** session in that directory. Think of it as the briefing you would give a capable new teammate on their first morning: how the team does things, what to avoid, and where the important pieces live.

You do not need to reference it in prompts or attach it manually. If the file exists, Claude has already read it.

### Where it lives

Claude looks in a few places and merges what it finds, from broad to specific:

| **Location**            | **Scope**                                                                                            | **Good for**                                                                         |
| ----------------------- | ---------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| `~/.claude/CLAUDE.md`   | Every project on your machine                                                                        | Personal preferences (for example, "I use pnpm, not npm" or "always suggest tests"). |
| `<repo-root>/CLAUDE.md` | This project                                                                                         | Architecture, conventions, and commands. **This is the main one.**                   |
| `<subdir>/CLAUDE.md`    | That subdirectory (loaded on demand when Claude reads files in that directory, not at session start) | Module-specific rules (for example, different conventions in `frontend/` vs `api/`). |

Most teams only need the project-root file. Commit it to git so the whole team benefits.

### How it's loaded (and what it costs)

The files at and above your working directory are read at session start and delivered to Claude as a user message immediately after the system prompt (not embedded inside the system prompt itself). Subdirectory `CLAUDE.md` files are loaded on demand later, when Claude reads files in that subdirectory. There is no summarization or truncation, and it is not re-read from disk on each turn. If you edit the file mid-session, the change is picked up the next time you run `/compact` or open it via `/memory`; otherwise it takes effect on your next session.

For Claude for Enterprise customers, the cost picture is better than "loaded on every request" might suggest. Claude Code applies Anthropic's prompt caching to `CLAUDE.md`. The first request in a session pays the full input-token price for the file; subsequent requests within roughly five minutes of each other hit the cache and are billed at the much lower cache-read rate. The cache is content-addressed, so any change to `CLAUDE.md` invalidates it and the next request pays full price again.

In practice this means a sizeable `CLAUDE.md` costs full tokens once per session, plus once after any idle gap long enough for the cache to expire, rather than once per message. It is still worth keeping the file lean for context-window space and signal-to-noise, but you do not need to ration lines purely to control per-message spend. In the Enterprise usage dashboard, the file's footprint will show up almost entirely as cache-read tokens rather than standard input tokens.

### Getting started: run `/init`

In any project, type `/init`. Claude will explore the codebase and draft a `CLAUDE.md` for you, covering build commands, test commands, a structure overview, and any conventions it detects. Review the draft, remove anything inaccurate, and commit it. This takes about five minutes and pays off permanently.

### What actually belongs in it

Aim for a file that is short and signal-dense — under roughly 200 lines. Every line is loaded into context on every request, so each one should be worth its cost.

**Worth including:**

- **Commands** — how to build, test, lint, and run locally. Claude will execute these, so accuracy matters.

- **Conventions** — naming, error handling, file layout, and "we use X, not Y" decisions.

- **Architecture in three sentences** — what the major pieces are and how they communicate.

- **Hard constraints** — for example, "never write to the production database from tests," "all API routes need auth middleware," or "do not edit `generated/`."

- **Known gotchas** — the issues every new engineer trips on.

**Not worth including:**

- Full API documentation (Claude can read the code directly).

- Changelogs or history.

- Anything that is already obvious from the file tree.

- Aspirational rules the team does not actually follow.

### How often to update it

Treat it like a living onboarding doc, not a spec.

- **After `/init`** — review once to clean up the generated draft.

- **When Claude gets something wrong twice** — that is the signal a rule is missing. Add one line to address it.

- **When conventions change** — for example, a new framework, test runner, or set of lint rules.

- **Quarterly skim** — delete anything stale, since outdated instructions are worse than none.

You can also add to it mid-session: open `/memory` to edit the file directly, or just ask Claude to "remember" a rule and it will append it to the right `CLAUDE.md` for you.

---

## Part 2 — Prompting habits that pay off in Claude Code

These are not generic prompt-engineering tips; they are the habits that matter most specifically when Claude is reading and editing a real codebase.

### 1. State the outcome, not the steps

Claude can explore the codebase itself. Tell it *what* you want and *why*, and let it figure out *where*.

❌ "Open `userService.ts`, find the `validate` function, add a null check on line 42."

✅ "Users with no email are crashing the validation step. Make it handle that gracefully and add a test."

### 2. Give it the error, verbatim

Paste the full stack trace rather than summarizing it. The exact filename, line number, and message are what allow Claude to find the right location quickly.

### 3. Scope big tasks with Plan Mode first

For anything touching more than a couple of files, press **Shift+Tab** twice to cycle into plan mode (the first press enters acceptEdits) and ask:

*"Plan how you'd add rate limiting to the public API. Don't change anything yet."*

Review the plan, adjust it in conversation, then switch modes and say "do step 1." This catches misunderstandings before they turn into a twelve-file diff.

### 4. Point at files when you already know them

Claude can search the codebase on its own, but if you already know the relevant file, say so — it is faster and uses fewer tokens. Use `@` to reference paths, for example `@src/auth/login.ts`.

### 5. Say what "done" looks like

Examples include "tests pass," "matches the style of the other handlers," or "no new dependencies." Stating acceptance criteria up front is more efficient than several rounds of revision.

### 6. One task per conversation; `/clear` between them

Long sessions accumulate noise. When you switch from "fix the login bug" to "refactor the billing module," run `/clear` and start fresh. Your `CLAUDE.md` carries the durable context forward, so the chat history does not need to.

### 7. Correct it like a colleague, not a search engine

If the first answer is off, you do not need to rephrase the whole request. Simply say what is wrong — for example, *"That changes the public API; keep the signature the same."* Claude will keep everything else and adjust only that point.

---

## Quick reference

| **Want to…**                          | **Do this**                                          |
| ------------------------------------- | ---------------------------------------------------- |
| Generate a starting `CLAUDE.md`       | `/init`                                              |
| See what memory Claude is using       | `/memory`                                            |
| Add a rule mid-session                | Open `/memory`, or ask Claude to "remember" the rule |
| Start fresh but keep project memory   | `/clear`                                             |
| Reference a specific file in a prompt | `@path/to/file`                                      |


Source: https://support.claude.com/en/articles/14553413-claude-code-cheatsheet

# Claude Code cheatsheet

This page collects the vocabulary, commands, and keyboard shortcuts that are worth committing to muscle memory. Keep it open in a browser tab (or printed beside your keyboard) during your first few weeks with Claude Code. Most of the friction new users hit comes from not knowing a command already exists for what they are trying to do, so a quick scan here before reaching for a workaround usually pays off.

---

## Glossary

| **Term**                         | **Definition**                                                                                                                                                                                                                                                                                                                                                                                                                     |
| -------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Session**                      | One run of `claude` in a directory, from launch to exit. Each session has its own conversation history, while project memory (`CLAUDE.md`) persists across sessions.                                                                                                                                                                                                                                                               |
| **Context window**               | The total amount of text — your prompts, Claude's replies, and any files it has read — that the model can hold in mind at once. When it fills up, older content is compacted or dropped. It is managed with `/clear` and `/compact`.                                                                                                                                                                                               |
| **Token**                        | The unit models use to measure text (roughly ¾ of a word). Usage limits and API billing are counted in tokens. You will mostly encounter this via `/cost` or the context indicator.                                                                                                                                                                                                                                                |
| **CLAUDE.md**                    | A markdown file (project root, home directory, or subfolder) that Claude reads automatically at the start of every session. It holds your project's conventions, commands, and constraints so you do not have to repeat them.                                                                                                                                                                                                      |
| **Plan mode**                    | A read-only mode in which Claude explores, explains, and proposes but will not edit files or run commands. Use it to review an approach before letting Claude execute. Toggle with **Shift+Tab** or enter directly with `/plan`.                                                                                                                                                                                                   |
| **Accept Edits mode**            | A mode that auto-approves file edits for the rest of the session, while other actions such as shell commands still prompt for approval. It is useful once you trust the direction of the work and no longer want to confirm every diff. Toggle with **Shift+Tab**.                                                                                                                                                                 |
| **Permissions**                  | The rules governing which actions Claude can take without asking. In manual mode, Claude asks before most actions that edit files, run commands, or reach the network. In auto mode, where new terminal and VS Code sessions start by default, it works without routine prompts, and a classifier checks actions such as shell commands and network requests. You can adjust these per project with `/permissions` or in settings. |
| **Tool**                         | A capability Claude can invoke, such as reading a file, editing, running bash, or searching the web. Each tool call appears in the transcript so you can see exactly what happened.                                                                                                                                                                                                                                                |
| **MCP (Model Context Protocol)** | An open standard for plugging external systems — such as GitHub, Jira, databases, or internal APIs — into Claude as tools. If your team has MCP servers configured, Claude can query and act on those systems directly.                                                                                                                                                                                                            |
| **Subagent**                     | A secondary Claude instance that the main session can spawn to handle a focused subtask, such as running tests, searching a large codebase, or reviewing code, in its own context window before reporting back. Subagents are configured via `/agents`.                                                                                                                                                                            |
| **Hook**                         | A shell command that runs automatically at a defined point in Claude's lifecycle, such as before a tool runs, after an edit, or on session start. Hooks are commonly used for auto-formatting, linting, or blocking unsafe commands.                                                                                                                                                                                               |
| **Skill**                        | A packaged set of instructions and helper files that teaches Claude a specific workflow, such as generating a PDF report, scaffolding a component, or following a deploy runbook. Skills are invoked with / like built-in commands and can also load automatically when relevant.                                                                                                                                                  |
| **Command**                      | Any input starting with /. Built-in commands control the session (see the table below); custom ones are skills your team defines in `.claude/skills/<name>/SKILL.md` (the legacy `.claude/commands/` path still works).                                                                                                                                                                                                            |

---

## Commands

Type `/` on an empty prompt to see every command available in your setup, including custom, plugin, and MCP-provided ones. The list below covers the built-in defaults (and the bundled skills that ship with every install) you will reach for most often while learning the tool. A few entries vary by platform and plan.

| **Command**          | **What it does**                                                                                               |
| -------------------- | -------------------------------------------------------------------------------------------------------------- |
| `/help`              | List all available commands.                                                                                   |
| `/init`              | Explore the codebase and generate a starter `CLAUDE.md`.                                                       |
| `/clear`             | Wipe conversation history and start fresh (project memory stays). Aliases: `/reset`, `/new`.                   |
| `/compact`           | Summarize the conversation so far to free up context. Accepts optional focus instructions.                     |
| `/btw`               | Ask a quick side question without adding it to the main conversation or consuming context.                     |
| `/rewind`            | Roll the conversation and/or your code back to an earlier checkpoint.                                          |
| `/model`             | View or switch the active model.                                                                               |
| `/cost`              | Show token usage and spend for this session.                                                                   |
| `/usage`             | Show your plan's usage limits and current rate-limit status.                                                   |
| `/context`           | Visualize what is currently loaded into the context window and where it is being spent.                        |
| `/memory`            | View or edit the `CLAUDE.md` files in scope.                                                                   |
| `/add-dir`           | Grant Claude file access to an additional directory for this session.                                          |
| `/permissions`       | View or change which tools require approval.                                                                   |
| `/config`            | Open configuration settings (theme, defaults, editor mode). Alias: `/settings`.                                |
| `/plan`              | Drop straight into Plan Mode, optionally with a task description.                                              |
| `/diff`              | Open an interactive viewer of uncommitted changes and per-turn diffs.                                          |
| `/copy`              | Copy the last response (or a selected code block) to your clipboard.                                           |
| `/export`            | Save the current conversation to a file or the clipboard.                                                      |
| `/mcp`               | Manage MCP server connections and authentication.                                                              |
| `/agents`            | List, create, or edit subagents.                                                                               |
| `/hooks`             | View hook configuration for tool events.                                                                       |
| `/skills`            | List the skills available in this session.                                                                     |
| `/simplify`          | Bundled skill: review your recently changed files for reuse, quality, and efficiency issues, then apply fixes. |
| `/status`            | Show account, model, working directory, and version.                                                           |
| `/doctor`            | Diagnose install and environment issues.                                                                       |
| `/feedback`          | Report an issue to Anthropic with session context attached. Alias: `/bug`.                                     |
| `/resume`            | Reopen a previous session and continue where you left off. Alias: `/continue`.                                 |
| `/login` / `/logout` | Authenticate, switch accounts, or sign out.                                                                    |
| `/exit`              | Quit the CLI. Alias: `/quit`.                                                                                  |

---

## Keyboard shortcuts

| **Key**         | **Action**                                                                                                                |
| --------------- | ------------------------------------------------------------------------------------------------------------------------- |
| **Shift + Tab** | Cycle permission mode: `auto → manual → acceptEdits → plan`. Also includes `bypassPermissions` when that mode is enabled. |
| **Esc**         | Interrupt Claude mid-response so you can type again.                                                                      |
| **Esc, Esc**    | Open the rewind/checkpoint menu to roll back to an earlier point in the session.                                          |
| **Ctrl + C**    | Cancel the current input, or exit on an empty prompt.                                                                     |
| **Ctrl + R**    | Reverse search through your prompt history.                                                                               |
| **Ctrl + O**    | Expand to the verbose, full transcript view.                                                                              |
| **↑ / ↓**       | Scroll through your prompt history.                                                                                       |
| **`@` + path**  | Reference a file or directory in your prompt.                                                                             |
| **`/`**         | Open the command menu.                                                                                                    |
| **`?`**         | Show shortcuts for your current terminal or IDE.                                                                          |

Shortcuts vary slightly by terminal and IDE. Press **`?`** inside a session for the exact list in your environment.


Source: https://support.claude.com/en/articles/14554922-claude-code-user-faq

# Claude Code user FAQ

Short answers to the questions that come up most at office hours, with a link to go deeper. Organized by where you are in your first few weeks.

## How to use this guide

Five sections follow the arc of a developer’s first weeks: getting started, day-to-day use, leveling up, common gotchas, privacy, and trust. Skim the section that matches where you are, or search for a specific question.

## 1. Getting started

| **Question**                                                    | **Answer**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| --------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **1.1 How do I install it?**                                    | **Easiest:** download Claude Desktop, sign in with your plan, and open the “Code” tab. Claude Code is built in, so there’s nothing else to install.<br>**Terminal:**<br>**macOS/Linux:** `curl -fsSL <https://claude.ai/install.sh> | bash`
​**Windows PowerShell:** `irm <https://claude.ai/install.ps1> | iex`
​**Homebrew:** `brew install --cask claude-code`
​**WinGet:** `winget install Anthropic.ClaudeCode`
Then run `claude` from any repo.<br>
Reference: **[Quickstart](/docs/en/quickstart)** |
| **1.2 Installed, but “claude: command not found”**              | The native installer puts the binary at `~/.local/bin/claude` (Windows: `%USERPROFILE%\.local\bin`). Add that directory to your PATH, e.g. `export PATH="$PATH:$HOME/.local/bin"` in `~/.zshrc` or `~/.bashrc`, then restart your terminal.<br>
Reference: **[Troubleshooting: PATH](/docs/en/troubleshooting)**                                                                                                                                                                                                   |
| **1.3 Login opens a browser on the wrong machine / I’m on SSH** | Press `c` at the login prompt to copy the auth URL. Open it in a local browser, then paste the code back into the terminal.<br>
Reference: **[Troubleshooting: auth](/docs/en/troubleshooting)**                                                                                                                                                                                                                                                                                                                   |
| **1.4 Auth errors right after login, but I have access**        | **400 “organization disabled”:** a stray `ANTHROPIC_API_KEY` env var is overriding your login. Unset it, remove from your shell profile, restart. Run `/status` to confirm which auth is active.
​**403 Forbidden:** your admin hasn’t enabled Claude Code for your workspace yet, or a corporate proxy is interfering.<br>
Reference: **[Troubleshooting: auth](/docs/en/troubleshooting)**                                                                                                                     |
| **1.5 Is Claude Code included in my plan?**                     | Yes. It’s included with paid Claude plans and with Console (API) access. Sign in with your work account; SSO is handled automatically. A 403 after login usually means your admin still needs to enable it for the workspace.<br>
Reference: **[Authentication](/docs/en/authentication)**                                                                                                                                                                                                                         |
| **1.6 Claude Code vs. chat in Claude?**                         | **Claude Code:** a coding agent that reads your repo, edits files, and runs commands. It’s the “Code” tab in Claude Desktop, and also runs in your terminal or IDE.
​**Chat in Claude** (web, Claude Desktop, or mobile): chat for conversations and one-off questions.
Same models underneath, different shape of tool.<br>
Reference: **[Overview](/docs/en/overview)**                                                                                                                                      |
| **1.7 Does it work in my IDE?**                                 | Yes. Extensions are available for VS Code and JetBrains IDEs (IntelliJ, PyCharm, etc.). Same features, embedded in the editor instead of a separate terminal.<br>
Reference: **[VS Code](/docs/en/vs-code)** · **[JetBrains](/docs/en/jetbrains)**                                                                                                                                                                                                                                          |
| **1.8 How is this different from Copilot/Cursor autocomplete?** | Autocomplete suggests the next few lines. Claude Code is an agent: give it a task (“fix the failing tests”) and it reads files, runs commands, and makes multi-file edits until done. Less “finish my sentence,” more “here’s a problem, go work it.”<br>
Reference: **[Overview](/docs/en/overview)**                                                                                                                                                                                                             |
| **1.9 What should I try first?**                                | Point it at a tedious-but-not-hard bug you’ve been putting off. Example: *“the test in [file] is flaky, figure out why.”* Let it read the code instead of you explaining the code.<br>
Reference: **[Common use cases](/docs/en/common-workflows)**                                                                                                                                                                                                                                                                |
| **1.10 How do I update it?**                                    | Native installs auto-update in the background. To force one now, run `claude update`.
Homebrew/WinGet don’t auto-update: run `brew upgrade claude-code` or `winget upgrade Anthropic.ClaudeCode` periodically.<br>
Reference: **[Setup: updates](/docs/en/setup)**                                                                                                                                                                                                                                               |

---

## 2. Day-to-day use

| **Question**                                             | **Answer**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| -------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **2.1 It keeps asking permission for the same commands** | Approvals last for the current session by default. To make them persist:
• Pick “always allow” at the prompt
• Add the pattern to `permissions.allow` in `.claude/settings.json`
• Or run `/permissions` to manage interactively<br>
Reference: **[Permissions](/docs/en/permissions)**                                                                                                                                                                           |
| **2.2 Permission modes and how to switch**               | Press **Shift+Tab** to cycle modes:<br>     **auto** · auto-approves with a background safety check. Available unless your organization has turned it off in managed settings, on supported models.<br>**manual** · asks before risky edits or commands<br>**acceptEdits** · file edits go through; still asks before running commands<br>**plan** · read-only; proposes a plan and waits for approval<br>
Reference: **[Permission modes](/docs/en/permission-modes)** |
| **2.3 What is /init and when do I run it?**              | Run it once, early, in any repo you’ll work in more than once. It scans the project and writes `CLAUDE.md` with build commands, architecture, and conventions. Every future session loads it automatically, so Claude starts with context.<br>
Reference: **[Memory and CLAUDE.md](/docs/en/memory)**                                                                                                                                                                   |
| **2.4 What goes in CLAUDE.md?**                          | Things tooling can’t enforce that a new teammate would get wrong on day one: “deploy from `release`, not `main`”, “all IDs are strings”, “never call the DB directly from a route handler.” Keep it under two screens; longer gets skimmed.<br>
Reference: **[Memory and CLAUDE.md](/docs/en/memory)**                                                                                                                                                                  |
| **2.5 Claude isn’t following my CLAUDE.md**              | • Too long or too vague: trim to the rules that actually matter
• Buried in prose: put hard rules near the top, use imperative language (“Never X. Always Y.”)<br>
Reference: **[Best practices](/docs/en/best-practices)**                                                                                                                                                                                                                                           |
| **2.6 Point it at a specific file without pasting it**   | Type `@` then the path (tab-completes). The mentioned file is read before Claude responds.<br>
Reference: **[Common workflows](/docs/en/common-workflows)**                                                                                                                                                                                                                                                                                                             |
| **2.7 Paste a screenshot into the prompt**               | Drag the image into the terminal, or press **Ctrl+V**. On Mac that’s Ctrl, not Cmd (Cmd+V pastes text). Works for error dialogs, UI mockups, whiteboard photos.<br>
Reference: **[Working with images](/docs/en/common-workflows)**                                                                                                                                                                                                                    |
| **2.8 Copy Claude’s response out of the terminal**       | `/copy` puts the last response on your clipboard. `/export` writes the whole conversation to a file.                                                                                                                                                                                                                                                                                                                                                                                             |
| **2.9 Get a previous session back**                      | `claude --continue` resumes the most recent one. `claude --resume` opens a list to pick from. Sessions are stored locally per project directory.<br>
Reference: **[Common workflows: resume](/docs/en/common-workflows)**                                                                                                                                                                                                                 |
| **2.10 Switch models**                                   | `/model` opens the picker. Set a default in `.claude/settings.json` if you want the same model every session.<br>
Reference: **[Model configuration](/docs/en/model-config)**                                                                                                                                                                                                                                                                                           |
| **2.11 Extended thinking**                               | On by default. The reasoning itself is hidden in the normal view; press **Ctrl+O** to switch to the verbose transcript if you want to read it. Use `/effort` to dial depth up or down. Worth the extra latency for tricky debugging or architecture calls.<br>
Reference: **[Extended thinking](/docs/en/common-workflows)**                                                                                                        |
| **2.12 Stop it mid-task**                                | Press **Ctrl+C** to cancel the current generation, then tell it what to do instead. No need to start the conversation over.                                                                                                                                                                                                                                                                                                                                                                      |

---

## 3. Leveling up

| **Question**                                 | **Answer**                                                                                                                                                                                                                                                                                                                                                                                   |
| -------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **3.1 What is MCP?**                         | MCP connects Claude Code to your external tools: GitHub, Linear, Slack, your database, your observability stack. One `.mcp.json` config and Claude can read your issues, query your data, and work the same tools you do. Common first connector: your issue tracker.<br>
Reference: **[MCP](/docs/en/mcp)**                                                        |
| **3.2 Wire up your first MCP server**        | • Add a `.mcp.json` at the project root, or use `claude mcp add`
• Each entry names a server package plus any env vars (usually an auth token)
• Restart Claude Code and run `/mcp` to confirm it’s connected<br>
Reference: **[MCP setup](/docs/en/mcp)**                                                                                                      |
| **3.3 What are hooks for?**                  | Shell scripts that fire on events (before a tool runs, after a file edit, when Claude is waiting on you). Common first hook: a **Notification** hook that pings your desktop when Claude needs input. Same mechanism can run your linter after every edit, post to Slack, or block edits to protected paths.<br>
Reference: **[Hooks guide](/docs/en/hooks-guide)** |
| **3.4 Make a reusable prompt / skill**       | Create `.claude/skills/ship/SKILL.md` and the folder name becomes the command: `/ship`. Plain English, no special syntax. Easiest path: ask Claude to write it for you. (The legacy `.claude/commands/ship.md` path still works.)<br>
Reference: **[Skills](/docs/en/skills)**                                                                                      |
| **3.5 Skills vs. legacy commands**           | Same mechanism; commands have been merged into skills. `.claude/commands/foo.md` and `.claude/skills/foo/SKILL.md` both create `/foo`. The skill form is preferred and gives you a folder for supporting files (reference docs, templates, helper scripts).<br>
Reference: **[Skills](/docs/en/skills)**                                                            |
| **3.6 What are subagents good for?**         | Parallel work: search different parts of the codebase, review a diff along separate dimensions, or generate competing implementations at the same time. The main session aggregates the results.<br>
Reference: **[Subagents](/docs/en/sub-agents)**                                                                                                                |
| **3.7 Run non-interactively (CI / scripts)** | `claude -p "your prompt"` runs once and prints the result. Good for CI hooks, pre-commit checks, or piping into other tools. Auth via your logged-in session or `ANTHROPIC_API_KEY`.<br>
Reference: **[Unix-style usage](/docs/en/common-workflows)**                                                                                                               |
| **3.8 Undo what it did**                     | `/rewind` rolls back to an earlier checkpoint. Checkpoints are taken automatically at every prompt you send. For anything already committed, use a normal `git revert`.<br>
Reference: **[Checkpointing](/docs/en/checkpointing)**                                                                                                                                  |
| **3.9 Share your setup with the team**       | Check `.claude/` into the repo (CLAUDE.md, commands, MCP config). Anyone who clones the repo gets the same setup automatically. Skills can also be packaged as a **plugin** that teams install via `/plugin`.<br>
Reference: **[Plugins](/docs/en/plugins)**                                                                                                        |

---

## 4. Common gotchas

| **Question**                                             | **Answer**                                                                                                                                                                                                                                                                                                                                                                            |
| -------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **4.1 Can’t find files / search returns nothing**        | Claude Code ships with a bundled copy of ripgrep, so you do not need to install it. The bundled binary can fail on Alpine/musl systems; in that case install a system copy (`apk add ripgrep`) and set `USE_BUILTIN_RIPGREP=0` so Claude uses it instead.<br>
Reference: **[Troubleshooting: search](/docs/en/troubleshooting)** |
| **4.2 Copy/paste and scroll broken over SSH or in tmux** | The terminal UI captures mouse events. Hold Shift while selecting to bypass it, or configure tmux to pass mouse events through. `/copy` and `/export` sidestep the issue entirely.                                                                                                                                                                                                    |
| **4.3 Slow on WSL**                                      | Reading Windows files through `/mnt/c/` is a known penalty. Move the repo into the WSL filesystem (`~/` instead of `/mnt/c/...`). The speed difference is dramatic.<br>
Reference: **[Troubleshooting: WSL](/docs/en/troubleshooting)**                                                                                                                      |
| **4.4 Image paste isn’t working on Mac**                 | Use **Ctrl+V**, not Cmd+V. Cmd+V pastes text; Ctrl+V is the image-from-clipboard path.                                                                                                                                                                                                                                                                                                |
| **4.5 Wildcard permission rule doesn’t match**           | Build rules incrementally: approve commands interactively first, check what got written to settings, then generalize.<br>
Reference: **[Permissions patterns](/docs/en/permissions)**                                                                                                                                                                        |
| **4.6 Non-interactive -p mode behaves differently**      | MCP servers that need OAuth can’t prompt in non-interactive mode<br>Interactive approvals don’t carry over<br>For non-interactive/CI runs, prefer API-key auth and MCP servers configured with env-var tokens.                                                                                                                                                                        |
| **4.7 Ran out of context mid-task**                      | `/compact` summarizes earlier conversation to free up space. `/clear` starts fresh while keeping `CLAUDE.md` and settings loaded. For long tasks, break into steps with a `/clear` between phases.<br>
Reference: **[Managing context](/docs/en/common-workflows)**                                                                                          |

---

## 5. Privacy and trust

| **Question**                                                          | **Answer**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| --------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **5.1 Does Anthropic train on my code?**                              | No. Under your organization’s Team/Enterprise terms, your code and conversations are not used to train models, unless your organization has chosen to provide its data for model improvement, such as through the Development Partner Program. If you send feedback with `/feedback`, we may use it to improve our products and services.<br>
Reference: **[Data usage](/docs/en/data-usage)**                                                                                                                                                                                                                                                                                               |
| **5.2 Where does my code actually go?**                               | Claude Code runs on your machine. Source files are read locally, and only the portions needed for the current task are sent to the API to generate a response. Nothing is indexed or uploaded as a whole repo. Your code isn't used for training unless your organization has chosen to provide its data for model improvement. If you send a report with `/feedback`, or choose to share your session transcript after a survey, that conversation, including any code in it, is sent to Anthropic.<br>
Reference: **[Data usage](/docs/en/data-usage)**                                                                                                                                    |
| **5.3 Can anyone else see my conversations?**                         | Teammates can't open your local sessions unless you share them. Local sessions are stored on your machine, per project directory. Use `/export` if you *want* to share a conversation. Your company may be able to review your sessions. Cloud sessions set to Team visibility, or started from Slack, can be visible to other members of your organization.<br>
Reference: **[Data usage](/docs/en/data-usage)**, **[Retrieve session transcripts](https://platform.claude.com/docs/en/manage-claude/compliance-sessions)**, **[Monitoring](/docs/en/monitoring-usage)**, **[Use Claude Code in the cloud](/docs/en/claude-code-on-the-web)** |
| **5.4 How do I keep secrets and .env files out of the conversation?** | Claude only reads files it needs for the task; it doesn’t scan your whole repo. To hard-block specific files, add a Read deny rule in `.claude/settings.json` (e.g. `"Read(.env*)"`). Denied files can’t be read even if you accidentally ask for them.<br>
Reference: **[Permissions](/docs/en/permissions)**                                                                                                                                                                                                                                                                                                                                                                               |
| **5.5 What can “acceptEdits” mode do without asking me?**             | File edits go through without a prompt. It still asks before running shell commands, making network calls, or touching anything outside your working directory. For tighter control, stay in default mode.<br>
Reference: **[Permissions](/docs/en/permissions)**                                                                                                                                                                                                                                                                                                                                                                                                                            |

---

## Appendix: Still stuck?

| **Resource**                                  | **What it’s for**                                         |
| --------------------------------------------- | --------------------------------------------------------- |
| `/help`                                       | Built-in command listing what’s available in your session |
| `/feedback`                                   | File an issue from the terminal (alias for `/bug`)        |
| **[Full docs](https://code.claude.com/docs)** | Everything here, in detail                                |
| Your team’s `#claude-code` channel            | Small wins and weird errors both belong there             |

---

## Appendix: Resource directory

| **Page**             | **Link**                                                                                       |
| -------------------- | ---------------------------------------------------------------------------------------------- |
| Quickstart           | **[code.claude.com/docs/en/quickstart](/docs/en/quickstart)**           |
| Troubleshooting      | **[code.claude.com/docs/en/troubleshooting](/docs/en/troubleshooting)** |
| Permissions          | **[code.claude.com/docs/en/permissions](/docs/en/permissions)**         |
| Memory and CLAUDE.md | **[code.claude.com/docs/en/memory](/docs/en/memory)**                   |
| MCP                  | **[code.claude.com/docs/en/mcp](/docs/en/mcp)**                         |
| Data usage           | **[code.claude.com/docs/en/data-usage](/docs/en/data-usage)**           |

Claude Code ships frequently. Verify version-specific details against **[code.claude.com/docs](https://code.claude.com/docs)** before distributing internally.


Source: https://support.claude.com/en/articles/14554000-claude-code-power-user-tips

# Claude Code power user tips

This article collects workflow tips from the Claude Code team at Anthropic. These practices cover parallel execution, planning, automation, verification, and customization—the patterns the team uses every day to ship code faster. Everyone’s setup is different, so experiment to see what works for you.

**Important:** The single most impactful tip in this guide is **verification**—giving Claude a way to check its own output. If you only adopt one practice, make it that one. See the **Verification** section below.

**Before you start: scope of this guide**

These are power-user patterns collected from individual engineers on the Claude Code team. As a result:

- Most commands shown here ship with Claude Code: /color and /btw are **built-in commands**, and /simplify and /loop are **bundled skills** that ship with the CLI. See the **[commands reference](/docs/en/commands)** and **[skills](/docs/en/skills)**. You can build your own skills by adding a SKILL.md file under .claude/skills/<name>/.

- The iMessage plugin ships in the official claude-plugins-official marketplace. Community plugins (for example the “ralph-wiggum” plugin) are not reviewed or sanctioned by Anthropic — check with your administrator before installing third-party plugins in a managed environment.

- Some capabilities—sandboxing, remote control, scheduled cloud jobs, voice—are **off by default** and may be disabled by your organization's policy. If a command or flag here returns "not available," your admin has likely not enabled it for your workspace.

Everything else in this guide works on a stock Claude Code install. When in doubt, run `/help` to see what is actually available in your session.

## Contents

| **Section**                     | **Covers**                                               |
| ------------------------------- | -------------------------------------------------------- |
| Working in Parallel             | Worktrees, subagent isolation, `/batch`                  |
| Planning Before Building        | Plan mode, model choice, effort levels                   |
| Prompting Effectively           | Pushback prompts, `/btw`                                 |
| Learning With Claude            | Explanatory output, diagrams, spaced repetition          |
| CLAUDE.md and Memory            | `/init`, @claude in PRs, auto-memory, auto-dream         |
| Verification                    | Chrome extension, Desktop app, `/simplify`               |
| Commands, Skills, and Subagents | Custom commands, agent definitions, code-review agents   |
| Hooks                           | Lifecycle events and patterns                            |
| Permissions and Safety          | Pre-approvals, auto mode, sandboxing, long-running tasks |
| Scheduled and Recurring Tasks   | `/loop`, `/schedule`                                     |
| Mobile and Remote Control       | Mobile app, teleport, remote control                     |
| Tool Integrations (MCP)         | Data analytics, bug fixing, plugins                      |
| Customizing Your Environment    | Terminal, status line, voice, output styles              |
| SDK and Multi-Repo Work         | `--bare`, `--add-dir`, forking, setup scripts            |

---

## Working in parallel

### Run multiple sessions at once

The biggest productivity unlock is running 3–5 Claude sessions in parallel, each in its own git worktree. Claude Code has native worktree support built in.

- From the CLI, run `claude --worktree` (or `claude --worktree my_worktree`) to start a session in an isolated worktree. Add `--tmux` to launch in its own Tmux session.

- From the Desktop app, open the Code tab and check the worktree checkbox.

- For non-git VCS (Mercurial, Perforce, SVN), define `WorktreeCreate` and `WorktreeRemove` hooks in your `settings.json` to get the same isolation.

To stay oriented across many sessions, name your worktrees, set up shell aliases (`za`, `zb`, `zc`) to jump between them, color-code your terminal tabs, and enable terminal notifications so you know when any Claude needs your attention. Many engineers keep a dedicated “analysis” worktree just for reading logs and running queries.

### Subagents with worktree isolation

Subagents can also run in isolated worktrees, which is especially powerful for large batched changes. Add `isolation: worktree` to your agent’s frontmatter:

```
# .claude/agents/worktree-worker.md
---
name: worktree-worker
model: haiku
isolation: worktree
---
```

Then prompt naturally: *“Migrate all sync IO to async. Batch the changes and launch 10 parallel agents with worktree isolation. Each agent should test its changes end to end, then put up a PR.”*

### /batch for large migrations

The `/batch` command interviews you about a migration, then fans the work out to as many worktree agents as needed — dozens, hundreds, or more. Each agent works in isolation, tests its own changes, and creates a PR independently.

```
> /batch migrate src/ from JavaScript to TypeScript
```

---

## Planning before building

### Start complex tasks in plan mode

Press **Shift+Tab** to cycle into plan mode. Pour your effort into the plan so Claude can one-shot the implementation. The typical flow is: enter plan mode → refine the plan → switch to auto-accept edits → Claude executes.

A few patterns from the team:

- Have one Claude write a plan, then spin up a second Claude to review it as a staff engineer.

- The moment something goes sideways, switch back to plan mode and re-plan rather than course-correcting mid-stream.

- After plan mode, Claude **automatically names your session** based on what you’re working on—you can also set a name upfront with `claude --name "auth-refactor"`.

### Use Opus with thinking for everything

Claude Code team’s reasoning: *“It’s the best coding model I’ve ever used, and even though it’s bigger & slower than Sonnet, since you have to steer it less and it’s better at tool use, it is almost always faster than using a smaller model in the end.”*

**The math:** less steering + better tool use = faster overall results, even with a larger model.

### Effort level

Run /effort to choose your effort level. The available levels are **low** (fewer tokens, faster), **medium**, **high** (more tokens, more intelligence), **xhigh**, **max**, and **auto** (Claude chooses per request). For complex coding and agentic work, switch to xhigh for deeper reasoning than high without the full token cost of max. Switch to max for hard debugging or architecture decisions where you want Claude to reason for as long as it needs. Max burns through usage limits faster, so activate it per session.

---

## Prompting effectively

Don’t accept the first solution—push Claude to do better. A few prompts that work well:

- **“Grill me on these changes and don’t make a PR until I pass your test.”** Forces Claude to validate your understanding before shipping.

- **“Prove to me this works.”** Have Claude diff behavior between `main` and your feature branch.

- **“Knowing everything you know now, scrap this and implement the elegant solution.”** Useful after a mediocre first attempt.

Write detailed specs to reduce ambiguity before handing work off. The more specific you are, the better the output.

### /btw for side questions

While Claude is actively working, use `/btw` to ask a quick question without interrupting it. It’s single-turn with no tool calls, but has full context of the conversation.

```
> /btw what does the retry logic do?
```

---

## Learning with Claude

Claude Code isn’t just for writing code—it’s a powerful learning tool when you configure it to explain and teach.

- **Enable “Explanatory” or “Learning” output style** in `/config` to have Claude explain the *why* behind changes.

- **Generate visual HTML presentations** explaining unfamiliar code.

- **Ask for ASCII diagrams** of new protocols and codebases.

- **Build a spaced-repetition skill:** explain your understanding, Claude asks follow-ups to fill gaps.

---

## CLAUDE.md and memory

### Invest in your CLAUDE.md

Share a single `CLAUDE.md` file at your repo root, checked into git, with the whole team contributing. The key practice: **anytime Claude does something incorrectly, add it to CLAUDE.md** so it knows not to repeat the mistake.

After every correction, end with: *“Update your CLAUDE.md so you don’t make that mistake again.”* Claude is very good at writing rules for itself.

### @claude in Code Reviews

Install the GitHub Action with `/install-github-app`, then tag `@claude` in PR comments to add learnings to `CLAUDE.md` as part of the review:

```
nit: use a string literal, not ts enum  @claude add to CLAUDE.md to never use enums, always prefer literal unions
```

This is “Compounding Engineering”—each correction makes every future session better.

### Auto-memory

Run `/memory` to configure Claude Code’s built-in memory system.

**Auto-memory** automatically saves preferences, corrections, and patterns between sessions. Memories are written to ~/.claude/projects/<project>/memory/ (one directory per git repo root). This is separate from your user-level ~/.claude/CLAUDE.md and project-level ./CLAUDE.md files, which you maintain by hand.

The naming maps to how REM sleep consolidates short-term memory into long-term storage.

### Advanced: Notes directory

One engineer on the team tells Claude to maintain a notes directory for every task and project, updated after every PR — then points `CLAUDE.md` at it.

---

## Verification — the #1 Tip

Giving Claude a way to verify its work will markedly improve the quality of the final result. If Claude can close the feedback loop on its own, it will iterate until the output is right.

Verification looks different per domain—bash commands, test suites, simulators, browser testing—but the principle is the same. Invest in domain-specific verification.

### The Chrome extension

For frontend work, install the Claude Code Chrome extension. Think of it like any other engineer: if you ask someone to build a website but don’t let them use a browser, will it look good? Probably not. With a browser, they’ll iterate until it does.

The team uses the Chrome extension every time they work on web code. Download it for Chrome or Edge at **[code.claude.com/docs/en/chrome](/docs/en/chrome)**.

### Desktop app for web servers

The Claude Desktop app bundles the ability to **automatically start and test web servers** in a built-in browser. You can set up something similar in CLI or VS Code using the Chrome extension, or just use the Desktop app directly.

### /simplify for Code Quality

Append `/simplify` to any prompt after making changes. It runs parallel agents that review changed code for reuse, quality, efficiency, and `CLAUDE.md` compliance—all in one pass.

```
> hey claude make this code change then run /simplify
```

---

## Commands, skills, and subagents

### Skills for repeated workflows

If you do something more than once a day, turn it into a skill. Skills are checked into `.claude/skills/<name>/SKILL.md` and shared with the team (the legacy `.claude/commands/` path still works, but skills are the recommended approach). A few ideas:

- A `/techdebt` command that runs at the end of every session to find duplicated code.

- A command that syncs 7 days of Slack, GDrive, Asana, and GitHub into one context dump.

- Analytics-engineer agents that write dbt models, review code, and test in dev.

Slash commands can include **inline Bash** to pre-compute info (like `git status`) without extra model calls.

### Subagents for PR workflows

Think of subagents as automations for your most common PR workflows. Drop `.md` files into `.claude/agents/`:

```
.claude/agents/   build-validator.md   code-architect.md   code-simplifier.md   verify-app.md
```

Each agent can have a custom name, color, tool set, allowed/disallowed tools, permission mode, and model. Set the **default agent for your main conversation** by adding `"agent"` to `settings.json` or using `claude --agent <name>`. Run `/agents` to get started.

### --agent for custom system prompts

Custom agents are a powerful primitive that often gets overlooked. Define a new agent in `.claude/agents`, then run `claude --agent=<name>`. Example of a read-only agent:

```
# .claude/agents/ReadOnly.md --- name: ReadOnly description: Read-only agent restricted to the Read tool only color: blue tools: Read ---  You are a read-only agent that cannot edit files or run bash.
```

### Leveraging subagents at runtime

- **Append “use subagents”** to any request where you want Claude to throw more compute at the problem.

- **Offload individual tasks to subagents** to keep your main agent’s context window clean and focused.

- **Route permission requests to Opus via a hook** — let it scan for attacks and auto-approve the safe ones.

### Code review agents

When a PR opens, Claude can dispatch a team of agents that each focus on a different concern — logic errors, security issues, performance regressions — and post inline comments. The Anthropic team built this for themselves first; code output per engineer increased significantly and reviews were the bottleneck.

---

## Hooks

Hooks let you deterministically run logic at points in the agent lifecycle. Ask Claude to add a hook to get started.

### Common hook patterns

| **Event**           | **Use case**                                                          |
| ------------------- | --------------------------------------------------------------------- |
| `SessionStart`      | Dynamically load context each time you start Claude                   |
| `PreToolUse`        | Log every bash command the model runs                                 |
| `PostToolUse`       | Auto-format code after Write/Edit to prevent CI failures              |
| `PermissionRequest` | Route permission prompts to Slack, WhatsApp, or Opus for review       |
| `Stop`              | Run deterministic checks on long tasks, or nudge Claude to keep going |
| `PostCompact`       | Re-inject critical instructions after context compression             |

Example `PostToolUse` hook for auto-formatting:

```
"PostToolUse": [
  {
    "matcher": "Write|Edit",
    "hooks": [{ "type": "command", "command": "bun run format || true" }]
  }
]
```

---

## Permissions and safety

### Pre-approve common commands

Run `/permissions` to pre-allow common safe commands and check them into your team’s `.claude/settings.json`. This is the **recommended alternative** to skipping permissions entirely — you get fewer prompts while keeping an auditable allowlist. **Full wildcard syntax is supported**—try `"Bash(bun run *)"` or `"Edit(/docs/**)"`.

Claude Code’s permission system layers prompt-injection detection, static analysis, sandboxing, and human oversight. A small set of safe commands is pre-approved out of the box; everything you add via `/permissions` is additive to that baseline.

### Auto mode

Auto mode lets Claude make permission decisions on your behalf. Classifiers evaluate each action before it runs — safe operations get auto-approved, risky ones still get flagged. You can switch permission modes at any time during a session using **Shift+Tab**.

### Sandboxing

Run `/sandbox` to opt into Claude Code’s open-source sandbox runtime. It runs on your machine and supports both **file and network isolation**, improving safety while reducing permission prompts. Three modes are available:

- Sandbox BashTool, with auto-allow

- Sandbox BashTool, with regular permissions

- No sandbox

### Long-running tasks

For very long-running tasks, ensure Claude can work uninterrupted. Recommended approaches:

- Prompt Claude to verify with a background agent when done.

- Use an agent `Stop` hook for deterministic checks (preferred for auditable workflows).

- Use the “ralph-wiggum” community plugin.

For sandboxed environments, use `--permission-mode=dontAsk` or `--dangerously-skip-permissions` to avoid blocks.

---

## Scheduled and recurring tasks

### /loop for local recurring tasks

`/loop` schedules a recurring task locally for up to 3 days at a time. A few examples the Claude Code team runs:

```
/loop 5m /babysit         # auto-address review, rebase, shepherd PRs /loop 30m /slack-feedback # auto put up PRs for Slack feedback /loop 1h /pr-pruner       # close out stale PRs
```

### /schedule for Cloud Jobs

Unlike `/loop`, scheduled jobs run in the **cloud** — they keep working even when your laptop is closed.

```
> /schedule a daily job that looks at all PRs shipped since   yesterday and updates our docs based on the changes. Use   the Slack MCP to message #docs-update with the changes
```

**Note:** Experiment with turning your most common workflows into a skill + a loop. It’s powerful.

---

## Mobile and remote control

### Work from your phone

Claude Code has a **mobile app**—download the Claude app for iOS/Android and tap the Code tab. An **iMessage plugin** is also available (`/plugin install imessage@claude-plugins-official`) to send tasks from any Apple device.

### Teleport sessions between devices

Move sessions back and forth between mobile, web, desktop, and terminal:

- `claude --teleport` (or `/teleport` from inside a session) continues a cloud session on your machine.

- `/remote-control` lets you control a local session from your phone or the web.

- `claude remote-control` lets you spawn a new local session from the mobile app. *Availability: Pro, Max, Ultra, Team, and Enterprise plans on CLI v2.1.51+.*

You can also enable **“Enable Remote Control for all sessions”** in `/config`.

---

## Tool integrations (MCP)

Connect Claude to your existing tools so it can search Slack, run BigQuery, grab Sentry logs, and more. Add MCP servers via claude mcp add or the "mcpServers" block in settings.json — see **[code.claude.com/docs/en/mcp](/docs/en/mcp)** for configuration.

### Data and analytics

Ask Claude to use the `bq` CLI to pull and analyze metrics on the fly—keep a BigQuery skill checked into your codebase. The Claude Code team's take: “Personally, I haven’t written a line of SQL in 6+ months.” This works for any database that has a CLI, MCP, or API.

### Bug fixing

Enable the Slack MCP, paste a bug thread into Claude, and just say **“fix”**—zero context switching. Or say **“go fix the failing CI tests”** without micromanaging how. Point Claude at **docker logs** to troubleshoot distributed systems—it’s surprisingly capable at this.

### Plugins

Plugins bundle LSPs (available for every major language), MCPs, skills, agents, and custom hooks. Install from the official Anthropic plugin marketplace, or stand up an internal marketplace for your organization—then check the marketplace reference into `settings.json` so it’s auto-added for every developer. Run `/plugin` to get started.

---

## Customizing your environment

### Terminal setup

Run `/config` to set light/dark mode and /terminal-setup to enable **Shift+Enter** for newlines in IDE terminals, Warp, or Alacritty (Apple Terminal is not supported by `/terminal-setup`). For Vim keybindings, open `/config` → Editor mode. The team recommends **Ghostty** for synchronized rendering and 24-bit color.

### Status line, color, and keybindings

- `/statusline` generates a custom status line based on your `.bashrc`/`.zshrc`—show model, directory, remaining context, cost, or anything else.

- `/color` changes the prompt input color—useful when you have 3–5 sessions open and need to tell them apart at a glance.

- `/keybindings` remaps any key. Settings live-reload and are stored in `~/.claude/keybindings.json`.

### Voice input

You can dictate your prompts instead of typing them. Most of the Claude Code team's coding is done by speaking—you speak roughly 3× faster than you type, and your prompts get more detailed as a result.

- **CLI:** run `/voice` then hold the space bar

- **Desktop:** press the voice button (microphone icon)

- **iOS:** enable dictation in your system settings

- **macOS native:** hit fn×2 for system dictation in any terminal

### Cloud sessions

Beyond the terminal, run additional sessions in the cloud from claude.ai/code. Use the `&` command to send a session to the cloud, or the `--teleport` flag to switch contexts between local and cloud sessions.

### Output styles

Run `/config` and set an output style. **Explanatory** has Claude explain frameworks and patterns as it works (great for new codebases). **Learning** has Claude coach you through changes. You can also create **custom** styles to adjust Claude’s voice.

### Spinner verbs

It’s the little things that make Claude Code feel personal. Ask Claude to customize your spinner verbs to add to or replace the default list. Check the `settings.json` into source control to share verbs with your team.

### Customize everything

Claude Code is built to work great out of the box, but when you do customize, **check `settings.json` into git** so your team benefits too. Configuration is supported per-codebase, per-subfolder, per-user, or via enterprise-wide policies.

**By the numbers:** dozens of settings and environment variables—see the **[settings reference](/docs/en/settings)**. Use the `"env"` field in `settings.json` to avoid wrapper scripts.

---

## SDK and multi-repo work

### --bare for Faster SDK Startup

By default, `claude -p` (and the TypeScript/Python SDKs) searches for local `CLAUDE.md` files, settings, and MCPs. For non-interactive usage, you usually want to specify these explicitly via `--system-prompt`, `--mcp-config`, `--settings`, etc. Add `--bare` for roughly 10× faster startup:

```
claude -p "summarize this codebase" \
    --output-format=stream-json \
    --verbose \
    --bare
```

**Note:** This was a design oversight when the SDK was first built. In a future version, the default will flip to `--bare`. For now, opt in with the flag.

### --add-dir for multi-repo work

When working across repositories, use `--add-dir` (or `/add-dir`) to give Claude access and permissions to additional folders. Or add `"additionalDirectories"` to your team’s `settings.json` to always include them.

### Forking a session

To branch off an existing session, run `/branch` from inside it, or `claude --resume <session-id> --fork-session` from the CLI.

### Setup scripts for cloud environments

In Claude Code cloud sessions and Claude Desktop, add a setup script that runs before each new cloud session—install dependencies, configure settings, set environment variables. The script is skipped on resume.

---

## Appendix: Quick reference

| **Area**         | **Key commands**                                             |
| ---------------- | ------------------------------------------------------------ |
| Parallel work    | `claude --worktree`, `/batch`, `isolation: worktree`         |
| Planning         | Shift+Tab, `/effort max`, `claude --name`                    |
| Memory           | `CLAUDE.md`, `/memory`, `/dream`, `@claude` in PRs           |
| Verification     | Chrome extension, `/simplify`, Desktop app                   |
| Automation       | `.claude/skills/`, `.claude/agents/`, `--agent`              |
| Hooks            | `PostToolUse`, `Stop`, `PostCompact`, `PermissionRequest`    |
| Permissions      | `/permissions`, auto mode, `/sandbox`                        |
| Scheduling       | `/loop`, `/schedule`                                         |
| Remote           | `--teleport`, `/remote-control`, mobile app, iMessage        |
| Customization    | `/statusline`, `/color`, `/voice`, `/keybindings`, `/config` |
| SDK & multi-repo | `--bare`, `--add-dir`, `/branch`                             |

---

## Appendix: Related articles

| **Resource**                | **Link**                                                                                       |
| --------------------------- | ---------------------------------------------------------------------------------------------- |
| Hooks reference             | **[code.claude.com/docs/en/hooks](/docs/en/hooks)**                     |
| Subagents and custom agents | **[code.claude.com/docs/en/sub-agents](/docs/en/sub-agents)**           |
| Scheduled tasks             | **[code.claude.com/docs/en/scheduled-tasks](/docs/en/scheduled-tasks)** |
| Chrome extension            | **[code.claude.com/docs/en/chrome](/docs/en/chrome)**                   |

Claude Code ships frequently. Verify version-specific details against **[code.claude.com/docs](https://code.claude.com/docs)** before distributing internally.


Source: https://support.claude.com/en/articles/14553517-claude-code-common-developer-use-cases

# Claude Code: Common developer use cases

Claude Code is a coding agent that reads your repository, edits files, runs commands, and asks for confirmation before performing potentially destructive actions. It’s built into Claude Desktop, and it also runs in your terminal and supported IDEs. It’s designed to assist at every stage of the software development lifecycle, from exploring an unfamiliar codebase to shipping and maintaining production code.

The table below summarizes where Claude Code fits across the development lifecycle. The remainder of this article walks through the ten tasks developers most frequently use it for, with a sample prompt and expected result for each.

| **1. Discover**              | **2. Design**       | **3. Build**            | **4. Deploy**          | **5. Support and scale**      |
| ---------------------------- | ------------------- | ----------------------- | ---------------------- | ----------------------------- |
| Explore codebase and history | Plan project        | Implement code          | Automate CI/CD         | Debug errors                  |
| Search documentation         | Develop tech specs  | Write and execute tests | Configure environments | Large-scale refactor          |
| Onboard and learn            | Define architecture | Create commits and PRs  | Manage deployments     | Monitor usage and performance |

## How to use this guide

Each use case below includes when to use it, an example prompt, and the expected result. No configuration is required for any of them except §9 (issue-tracker integration), which requires a one-time MCP connector setup.

Use cases are ordered roughly by how early most developers encounter them. Select the one that matches your current task.

---

## Use cases

### 1. Fix a failing test

**When to use this:** A test is failing and the cause is not immediately obvious. Use this to have Claude Code locate the root cause and propose a fix without you needing to identify the source file first.

**Example prompt:**

```
> the tests in tests/auth.test.ts are failing, can you figure out why and fix them
```

**Expected result:** Claude Code reads the test file, traces the code path through the modules under test, identifies the mismatch, and proposes an edit. After you approve the change, it re-runs the test suite to confirm the fix.

### 2. Understand unfamiliar code

**When to use this:** You need to understand how a module, function, or subsystem works before making changes—for example, when inheriting code or reviewing an unfamiliar area.

**Example prompt:**

```
> walk me through how the payment retry logic works
```

**Expected result:** Claude Code locates the relevant files, reads the implementation, and explains the control flow in plain language: entry points, decision branches, edge cases, and how the code connects to the rest of the system. Ask follow-up questions (e.g., “where does X get set”) to drill deeper.

## 3. Find where something happens

**When to use this:** You know a behavior exists in the codebase but cannot locate it via filename or simple text search.

**Example prompt:**

```
> where do we validate email addresses in this codebase? I want to add a new rule
```

**Expected result:** Claude Code searches the repository, opens candidate files, and returns file paths and line numbers with enough surrounding context to identify the correct match. If multiple locations exist, it indicates which one is the source of truth.

### 4. Triage an error or stack trace

**When to use this:** You have a runtime error, stack trace, or log output and need to map it back to the responsible code.

**Example prompt:**

```
<table class="prompt"> <colgroup> <col style="width: 100%" /> </colgroup>
<tbody> <tr class="odd"> <td>&gt; getting this in production:<br />
TypeError: Cannot read properties of undefined (reading 'sessionId')<br />
at validateSession (src/auth/session.ts:47)<br />     at middleware
(src/auth/middleware.ts:12)<br /> what's going on?</td> </tr> </tbody>
</table>
```

**Expected result:** Claude Code reads the files referenced in the trace, explains what is undefined and why, and proposes a fix. For errors without a clean stack trace, paste any available log output and Claude Code will reconstruct the failure from context.

### 5. Refactor with a plan

**When to use this:** A change spans multiple files and you want to review the full scope before any edits are made.

**Prerequisite:** Press **Shift+Tab** until the mode indicator shows “plan."

**Example prompt:**

```
> refactor the auth module to use the new session store instead of SessionCache
```

**Expected result:** Claude Code analyzes the code and produces a numbered plan listing every file it will modify and the change in each. You can approve the plan as-is or amend it (e.g., “don’t touch the logout route”). No files are edited until you approve.

**Reference:** **[Permissions](/docs/en/permissions)**

### 6. Write tests for existing code

**When to use this:** A source file lacks coverage, or you need additional edge-case tests that match your project’s existing test conventions.

**Example prompt:**

```
> add tests for @src/billing/invoice.ts — cover the edge cases around partial refunds. match the style of the existing tests in tests/billing/
```

**Expected result:** Claude Code reads both the source file and the reference test directory, generates a new test file in the existing style, and runs it to confirm the tests pass. If obvious coverage gaps remain, it flags them and asks whether to address them.

### 7. Review a pull request

**When to use this:** You need to review or summarize a PR, particularly in an area of the codebase you do not know well.

**Prerequisite:** GitHub CLI authenticated (run `gh auth login` once).

**Example prompt:**

```
> /pr https://github.com/example/api/pull/4471
> is the error handling solid?
```

**Expected result:** Claude Code fetches the diff, review comments, and CI status, then reads the changed files in their full repository context. It can produce a focused review, draft review comments, verify a specific concern, or summarize the PR.

### 8. Onboard to a new repository

**When to use this:** You are working in a repository for the first time and need a structured overview of its architecture, build commands, and conventions.

**Example prompt:**

```
<table class="prompt"> <colgroup> <col style="width: 100%" /> </colgroup>
<tbody> <tr class="odd"> <td>&gt; /init<br /> &gt; give me a tour of this
codebase — where's the entry point, how is it structured, what should I
read first</td> </tr> </tbody> </table>
```

**Expected result:** `/init` scans the project and writes a `CLAUDE.md` file summarizing build commands, architecture, and conventions. The follow-up tour prompt produces a guided walkthrough of the project structure. Project context remains loaded for the rest of the session.

**Reference:** **[Memory and CLAUDE.md](/docs/en/memory)**

### 9. Work an issue end to end

**When to use this:** You want to read a ticket, implement the fix, and validate it in a single conversation without switching tools.

**Prerequisite:** Issue tracker connected via MCP (one-time `.mcp.json` configuration).

**Example prompt:**

```
<table class="prompt"> <colgroup> <col style="width: 100%" /> </colgroup>
<tbody> <tr class="odd"> <td>&gt; what's the top-priority issue assigned
to me?<br /> &gt; go ahead and fix it</td> </tr> </tbody> </table>
```

**Expected result:** Claude Code queries the issue tracker, reads the ticket, locates the relevant code, proposes a fix, and runs the tests. The session ends with a reviewable diff and the context needed to close the ticket.

**Reference:** **[MCP](/docs/en/mcp)**

### 10. Turn a recurring task into a Skill

**When to use this:** You repeat the same multi-step prompt regularly (pre-commit checks, standup summaries, PR descriptions, release notes) and want to make it reusable for the whole team.

**Example prompt:**

```
> make me a /ship skill that runs the tests, runs the linter, looks at git diff, and drafts a conventional-commit message — then shows me the message without committing
```

**Expected result:** Claude Code writes a `SKILL.md` file to `.claude/skills/ship/`. The `/ship` command is available immediately, with no restart required, and is shared with anyone who clones the repository. (The legacy `.claude/commands/` path is still supported, but skills are the recommended form.)

**Reference:** **[Skills](/docs/en/skills)**

## Appendix: Quick reference

| **#** | **Use case**                 | **Sample prompt**                                               |
| ----- | ---------------------------- | --------------------------------------------------------------- |
| 1     | Fix a failing test           | `the tests in [file] are failing — figure out why and fix them` |
| 2     | Understand unfamiliar code   | `walk me through how [module] works`                            |
| 3     | Find where something happens | `where do we [action] in this codebase?`                        |
| 4     | Triage an error              | Paste the stack trace, then ask: `what’s going on?`             |
| 5     | Refactor with a plan         | Shift+Tab → plan mode → describe the refactor                   |
| 6     | Write tests                  | `add tests for @[file] — match the style in [dir]`              |
| 7     | Review a PR                  | `/pr [URL]` then ask your question                              |
| 8     | Onboard to a repo            | `/init` then “give me a tour”                                   |
| 9     | Work an issue end to end     | `what’s my top-priority issue?` → `go ahead and fix it`         |
| 10    | Create a skill               | `make me a /[name] skill that [steps]`                          |

## Appendix: Resource directory

| **Resource**           | **Link**                                                                                         |
| ---------------------- | ------------------------------------------------------------------------------------------------ |
| Quickstart             | **[code.claude.com/docs/en/quickstart](/docs/en/quickstart)**             |
| Common workflows       | **[code.claude.com/docs/en/common-workflows](/docs/en/common-workflows)** |
| Permissions            | **[code.claude.com/docs/en/permissions](/docs/en/permissions)**           |
| Memory and `CLAUDE.md` | **[code.claude.com/docs/en/memory](/docs/en/memory)**                     |
| MCP connectors         | **[code.claude.com/docs/en/mcp](/docs/en/mcp)**                           |
| Skills                 | **[code.claude.com/docs/en/skills](/docs/en/skills)**                     |
| Built-in commands      | **[code.claude.com/docs/en/commands](/docs/en/commands)**                 |

For details on `/init`, @-references, permission modes, skills, MCP, and hooks, see **[code.claude.com/docs](https://code.claude.com/docs)**. Claude Code ships frequently—verify version-specific details against **[code.claude.com/docs](https://code.claude.com/docs)** before distributing internally.
