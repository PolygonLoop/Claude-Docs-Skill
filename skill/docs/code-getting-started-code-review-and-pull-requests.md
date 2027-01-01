Source: https://code.claude.com/docs/en/claude-ship

# Claude Ship

> Meet the Claude Ship agents for GitHub pull requests: Code Review, PR Steward, and Claude Approvals

Claude Ship is a set of agents that help get your team's GitHub pull requests ready to merge:

* [Code Review](/docs/en/code-review): looks for issues such as logic errors, security vulnerabilities, and broken edge cases
* [PR Steward](/docs/en/pr-steward): works on review feedback and failing checks
* [Claude Approvals](/docs/en/approvals): checks pull requests against an approval policy that you write

Together, they can take a pull request through review, fixes, and an approval decision, so your team doesn't have to manage each step manually. Your settings and GitHub branch rules determine what merges. Claude Ship is available on Team and Enterprise plans (section: Who can use Claude Ship).

To turn on the agents, go to Set up Claude Ship.

> [!NOTE]
>
> To get a review and fixes locally, on one of your own pull requests, run [`/ship`](/docs/en/ship-command) in Claude Code.

## Claude Ship agents

This diagram shows each agent's part in a pull request, and the parts that stay with you and GitHub:

> [!NOTE]
>
> Claude Ship uses AI and may miss bugs, security vulnerabilities, or other issues.

### Code Review finds problems

[Code Review](/docs/en/code-review) reads a change alongside the surrounding code. It posts findings as inline comments on the affected lines, ranked by severity.

### PR Steward pushes fixes

[PR Steward](/docs/en/pr-steward) works on failing checks, merge conflicts, and review comments from human reviewers and from review bots such as Code Review. It pushes commits with its fixes.

Steward is designed not to approve or merge pull requests. Use branch protection to require the approvals you want before anything merges. See [Limits on approvals and merges](/docs/en/pr-steward-security).

### Claude Approvals applies your policy

[Claude Approvals](/docs/en/approvals) is a check that reports who still has to approve. You write its policy file, which can set how many people have to approve changes to a path, and where Claude can post an approving review. The check blocks a merge only where you [make it a required check in GitHub](/docs/en/approvals-setup), and normally not in observe mode.

> [!WARNING]
>
> If you use GitHub auto-merge or a merge queue with a policy that doesn't require a person's approval, a change can merge without anyone acting. See [Auto-merge and merge queues](/docs/en/approvals-github-rules).

## Set up Claude Ship

Go to [**Organization settings > Claude Ship**](https://claude.ai/admin-settings/claude-ship) for Claude Ship's settings. You need an [Owner role](/docs/en/server-managed-settings) or the Claude Ship Admin permission (section: Delegate Claude Ship administration).

Turn on one agent at a time in one repository, in this order:

1. [Set up Code Review](/docs/en/code-review-setup)
2. [Set up PR Steward](/docs/en/pr-steward-setup). At first, set the repository to [**Manual (@claude steward)**](/docs/en/pr-steward-setup). PR Steward has no spend limit of its own until you set one.
3. [Set up Claude Approvals](/docs/en/approvals-setup). A policy file in the repository starts it, so see [who can turn it on](/docs/en/approvals). Start in observe mode, where the **Claude Approvals** check reports what your policy would decide. Observe mode is billed. See [what Approvals costs](/docs/en/approvals-setup).

### If you already use Code Review

Code Review's settings moved to [**Organization settings > Claude Ship**](https://claude.ai/admin-settings/claude-ship).

Once `.claude/approvals.yml`, a Claude Approvals policy file, is on the default branch, automatic reviews normally stop on a pull request unless a matching rule names the `claude/code_review` [classifier](/docs/en/approvals-classifiers). That applies to enforced policies and in observe mode. To keep automatic reviews, [add the classifier to a rule](/docs/en/approvals-policy).

## Delegate Claude Ship administration

On the Enterprise plan, an Owner can let other members manage Claude Ship by giving them the **Claude Ship Admin** permission.

Claude Ship admins can set up and manage Code Review, PR Steward, and Claude Approvals for all repositories and view their analytics. They can't add usage credits (section: Plans and billing) or change organization spend limits with this permission.

To make a member a Claude Ship admin, follow these steps:

**1. Create a role**

In [**Organization settings > Roles**](https://claude.ai/admin-settings/roles), add a role. Under **Admin permissions**, set **Claude Ship Admin** to **Can manage**.

Under **Capabilities**, leave on only the features that the member uses in their own work, then save.

**2. Assign the role**

In [**Groups**](https://claude.ai/admin-settings/groups), add a group with that role and the member.

**3. Change the member's role to Custom**

In [**Members**](https://claude.ai/admin-settings/members), or your identity provider if it manages roles, set the member's role to **Custom**. They lose their built-in role, such as User or Admin.

## Plans and billing

Claude Ship is for organizations on Team and Enterprise plans.

### Who can use Claude Ship

Code Review is generally available. PR Steward and Claude Approvals are in public beta. The agents aren't available to organizations with [Zero Data Retention](/docs/en/zero-data-retention) enabled, the [HIPAA configuration](/docs/en/hipaa-setup) applied, or customer-managed encryption keys. Approvals has [more limits](/docs/en/approvals).

### How each Claude Ship agent is billed

Each agent is billed on token usage through your organization's [usage credits](https://support.claude.com/en/articles/12429409-extra-usage-for-paid-claude-plans), separately from your plan's included usage. Approvals bills for [classifier](/docs/en/approvals-classifiers) runs and the Code Reviews that a policy asks for.

> [!NOTE]
>
> Eligible Enterprise organizations can claim promotional Claude Ship credits. For who qualifies, the amount, and the dates, see the [credit terms](https://support.claude.com/en/articles/17603594-free-code-review-promotional-credits-for-claude-enterprise).

If you turn off usage credits in [**Organization settings > Usage**](https://claude.ai/admin-settings/usage), an agent that's on keeps running and billing your organization. To stop its charges, follow Turn off Claude Ship.

See each agent's costs:

* [Code Review](/docs/en/code-review-costs)
* [PR Steward](/docs/en/pr-steward-setup)
* [Claude Approvals](/docs/en/approvals-setup)

## Turn off Claude Ship

Turn off Approvals before Code Review, because a policy can start billed reviews where Code Review is off:

1. [Turn off Approvals](/docs/en/approvals-setup)
2. [Turn off PR Steward](/docs/en/pr-steward-setup)
3. [Turn off Code Review](/docs/en/code-review-setup)

After you turn off the agents, the `/ship` and `/steward` commands stay on. See [how to turn them off](/docs/en/ship-command).

## Related resources

* [GitHub Actions](/docs/en/github-actions) and [GitLab CI/CD](/docs/en/gitlab-ci-cd): run Claude Code in your own CI
* [Review code locally](/docs/en/code-review-local): get a review in your terminal before you push


Source: https://code.claude.com/docs/en/github-enterprise-server

# Claude Code with GitHub Enterprise Server

> Connect Claude Code to your self-hosted GitHub Enterprise Server instance for cloud sessions, code review, and plugin marketplaces.

> [!NOTE]
>
> GitHub Enterprise Server support is available for Team and Enterprise plans.

GitHub Enterprise Server (GHES) support lets your organization use Claude Code with repositories hosted on your self-managed GitHub instance instead of github.com. Once an Owner connects your GHES instance, developers can run cloud sessions and get automated code reviews without any per-repository configuration. Plugin marketplaces hosted on your instance are also supported; credential requirements vary by surface, as described in Plugin marketplaces on GHES.

For repositories on github.com, see [Use Claude Code in the cloud](/docs/en/claude-code-on-the-web) and [Code Review](/docs/en/code-review). To run Claude in your own CI infrastructure, see [GitHub Actions](/docs/en/github-actions). To run cloud sessions on GitHub Enterprise Cloud with data residency, have an Owner follow the admin setup and enter your enterprise's hostname, such as `acme.ghe.com`.

## What works with GitHub Enterprise Server

The table below shows which Claude Code features support GHES and any differences from github.com behavior.

| Feature | GHES support | Notes |
| :- | :- | :- |
| Cloud sessions | ✅ Supported | An Owner connects the GHES instance once; developers use `claude --cloud` or [claude.ai/code](https://claude.ai/code) |
| Code Review | ✅ Supported | Same automated PR reviews as github.com |
| Claude Security | ✅ Supported | Available in public beta for Enterprise plans at [claude.ai/security](https://claude.ai/security) |
| Teleport sessions | ✅ Supported | Move sessions between cloud and terminal with `--teleport` |
| Plugin marketplaces | ✅ Supported | Credential requirements differ by surface. See Plugin marketplaces on GHES |
| Contribution metrics | ❌ Not supported | Requires repositories hosted on github.com. The [analytics dashboard](/docs/en/analytics) still shows usage metrics for work in GHES repositories |
| GitHub Actions | ✅ Supported | Requires manual workflow setup; `/install-github-app` is github.com only |
| GitHub MCP server | ❌ Not supported | The GitHub MCP server does not work with GHES instances |

## Admin setup

An Owner connects your GHES instance to Claude Code once. You need the Owner or Primary Owner role in your Claude organization and permission to create GitHub Apps on your GHES instance.

The guided setup generates a GitHub App manifest and redirects you to your GHES instance to create the app in one click. If your environment blocks the redirect flow, an alternative manual setup is available.

**1. Open Git providers settings**

Go to [**Organization settings > Git providers**](https://claude.ai/admin-settings/source-control#github-enterprise) and find the GitHub Enterprise section.

**2. Start the guided setup**

Click **Connect**, or **Add instance** if an instance is already connected, then select **Set up automatically**. Enter a display name of up to 20 characters for the connection and your GHES hostname, for example `github.example.com`. If your GHES instance uses a self-signed or private certificate authority, paste the CA certificate in the optional field.

**3. Create the GitHub App**

Click **Continue to GitHub Enterprise**. Your browser redirects to your GHES instance with a pre-filled app manifest. Review the configuration and click **Create GitHub App**. GHES redirects you back to Claude with the app credentials stored automatically.

**4. Install the app on your repositories**

From the GitHub App page on your GHES instance, install the app on the repositories or organizations you want Claude to access. You can start with a subset and add more later.

**5. Enable Code Review**

Go to [**Organization settings > Claude Ship**](https://claude.ai/admin-settings/claude-ship#code-review) and enable [Code Review](/docs/en/code-review-setup) for your GHES repositories using the same configuration as github.com.

### GitHub App permissions

The manifest configures the GitHub App with the permissions and webhook events below, which together cover cloud sessions, Code Review, Claude Security, and plugin marketplaces:

| Permission | Access | Used for |
| :- | :- | :- |
| Contents | Read and write | Cloning repositories and pushing branches |
| Pull requests | Read and write | Creating PRs and posting review comments |
| Issues | Read and write | Responding to issue mentions |
| Checks | Read and write | Posting Code Review check runs |
| Actions | Read | Reading CI status for auto-fix |
| Commit statuses | Read | Reading CI status from providers that report commit statuses instead of check runs |
| Repository hooks | Read and write | Creating a webhook on a plugin marketplace repository when the **Sync automatically** setting is turned on for a marketplace on the [**Marketplaces** tab or page in claude.ai's **Organization settings**](https://claude.ai/admin-settings/skills?tab=marketplaces) |
| Merge queues | Read | Reading the commits in a merge queue and receiving `merge_group` events |
| Metadata | Read | Required by GitHub for all apps |
| Organization members | Read | Matching the Claude GitHub App on github.com, which uses it to check a connecting user's organization role when linking an installation |

An app that the guided setup creates subscribes to `pull_request`, `issue_comment`, `pull_request_review_comment`, `pull_request_review`, `pull_request_review_thread`, `push`, `check_run`, `check_suite`, `status`, `merge_group`, and `release` events. If your GHES instance doesn't offer the Merge queues permission or the `merge_group` event, create the app with the manual setup and omit both. Cloud sessions, Code Review, Claude Security, and plugin marketplaces work without them.

### Update an existing app

If your GitHub App is missing any of the permissions or events (section: GitHub App permissions), add them in the app's settings on your GHES instance. GitHub then asks an owner of each installation to approve the new permissions, and the installation keeps its old permissions until they do.

### Manual setup

If the guided redirect flow is blocked by your network configuration, click **Connect** or **Add instance**, then select **Add manually** instead of **Set up automatically**. Create a GitHub App on your GHES instance with the permissions and events above (section: GitHub App permissions), then enter the connection details in the form: a display name, your GHES hostname and optional port, and the app's ID, client ID, client secret, webhook secret, and private key. The form also accepts an optional custom CA certificate and read replica hostnames.

Claude generates the app's webhook URL when you save the connection. After you click **Add configuration**, open the connection's **More options** menu, select **Copy webhook URL**, and paste the URL into the app's webhook settings on your GHES instance. Use the same webhook secret you entered in the form.

### Network requirements

For Anthropic-hosted sessions, your GHES instance must be reachable from Anthropic infrastructure so Claude can clone repositories and post review comments. If your GHES instance is behind a firewall, allowlist Anthropic's [outbound IP addresses](https://platform.claude.com/docs/en/api/ip-addresses#outbound-ip-addresses).

By default, sessions in a [self-hosted environment](/docs/en/self-hosted-environments-deploy) clone from inside your network instead. Hosted pre-session flows, such as the repository picker, run on Anthropic's side before a session starts, so keep your GHES instance reachable from Anthropic infrastructure for self-hosted sessions too.

## Developer workflow

Claude Code detects your GHES hostname automatically from the git remote in your working directory.

Clone a repository from your GHES instance, replacing `github.example.com` and the repository path with your GHES hostname and repository:

```bash theme={null}
git clone git@github.example.com:platform/api-service.git
cd api-service
```

Then start a cloud session. Claude detects the GHES host from your git remote and routes the session through your organization's configured instance:

```bash theme={null}
claude --cloud "Add retry logic to the payment webhook handler"
```

The session clones your repository from GHES and pushes changes back to a branch. Monitor progress at [claude.ai/code](https://claude.ai/code). See [Use Claude Code in the cloud](/docs/en/claude-code-on-the-web) for the full cloud session workflow including diff review, auto-fix, and cloud scheduled tasks.

### Teleport sessions to your terminal

Pull a cloud session into your local terminal with `claude --teleport`. Teleport verifies you're in a checkout of the same GHES repository before loading the session history. See [teleport requirements](/docs/en/claude-code-on-the-web) for details.

## Plugin marketplaces on GHES

Host plugin marketplaces on your GHES instance to distribute internal tooling across your organization. The marketplace structure is identical to github.com-hosted marketplaces, but installation works differently depending on where you add the marketplace, and credentials differ across surfaces:

| Surface | How installation works | What each user needs |
| :- | :- | :- |
| Claude Code CLI and desktop | Claude Code clones the marketplace repository using the machine's existing git credentials | Git access to your GHES host from their machine |
| Managed settings (`extraKnownMarketplaces`) | Claude Code registers the entry and clones the repository using the machine's existing git credentials | Git access to your GHES host from their machine |
| claude.ai organization plugin settings | Anthropic's backend fetches and syncs the repository using the GitHub App from admin setup | Nothing per user once added |
| claude.ai user settings | Anthropic's backend fetches the repository using the submitting user's GitHub Enterprise connection | Their own GitHub Enterprise account connected to Claude |
| Cloud sessions | Cloud sessions clone marketplaces inside the session sandbox. The sandbox can reach your GHES instance only when the session's repository is on that same instance, and its git credentials are scoped to the session's repositories | Not reliable for GHES-hosted marketplaces: a different host than the session's repository is not reachable, and even same-instance installs can fail. Use the CLI, managed settings, or claude.ai instead |

To add a GHES marketplace in the claude.ai organization plugin settings, you need the following:

* The Owner role in your Claude organization, or a Claude Enterprise [custom role](https://support.claude.com/en/articles/13930452-manage-custom-roles-on-enterprise-plans) whose **Libraries** permission is **Can manage**
* Your own GitHub Enterprise account connected to Claude, with read access to the marketplace repository
* The GitHub App (section: Admin setup) installed on the marketplace repository

When you add the marketplace, select your GHES instance as the source.

### Add a GHES marketplace

The `owner/repo` shorthand always resolves to github.com. For GHES-hosted marketplaces, use the full git URL, replacing `github.example.com` and the repository path with your own. HTTPS URLs are recommended:

```bash theme={null}
/plugin marketplace add https://github.example.com/platform/claude-plugins.git
```

SSH URLs work if the machine already trusts your GHES host:

```bash theme={null}
/plugin marketplace add git@github.example.com:platform/claude-plugins.git
```

Claude Code runs git non-interactively and rejects SSH connections to hosts that are not in the machine's `known_hosts` file. An HTTPS URL with a git credential helper avoids the `known_hosts` requirement.

See [Create and distribute a plugin marketplace](/docs/en/plugins/create-marketplace) for the full guide to building marketplaces.

### Pre-register GHES marketplaces with managed settings

To give developers a GHES marketplace without manual setup, add it to the [`extraKnownMarketplaces` setting](/docs/en/settings-reference) in [managed settings](/docs/en/managed-settings). Use a full git URL, because the `owner/repo` shorthand resolves to github.com. Prefer HTTPS, because SSH clones fail on machines that don't already trust your GHES host key.

This example registers a marketplace named `internal-tools`:

```json theme={null}
{
  "extraKnownMarketplaces": {
    "internal-tools": {
      "source": {
        "source": "git",
        "url": "https://github.example.com/platform/claude-plugins.git"
      }
    }
  }
}
```

Claude Code clones the repository with each machine's existing git credentials. If a machine lacks credentials, the clone fails without prompting for them, and the `/plugin` **Errors** tab shows why.

### Allowlist GHES marketplaces in managed settings

If your organization uses [managed settings](/docs/en/settings) to restrict which marketplaces developers can add, use the `hostPattern` source type to allow all marketplaces from your GHES instance without enumerating each repository. See [Delivery mechanisms](/docs/en/managed-settings) for file locations on each platform. Add the JSON to your `managed-settings.json` file or equivalent MDM policy:

```json theme={null}
{
  "strictKnownMarketplaces": [
    {
      "source": "hostPattern",
      "hostPattern": "^github\\.example\\.com$"
    }
  ]
}
```

See the [strictKnownMarketplaces](/docs/en/settings-reference) and [extraKnownMarketplaces](/docs/en/settings-reference) settings reference for the complete schema.

## Limitations

A few features behave differently on GHES than on github.com. The feature table (section: What works with GitHub Enterprise Server) summarizes support; this section covers the workarounds.

* **`/install-github-app` command**: follow the admin setup flow on claude.ai instead. If you also want GitHub Actions workflows on GHES, adapt the [example workflow](https://github.com/anthropics/claude-code-action/blob/main/examples/claude.yml) manually.
* **GitHub MCP server**: in a session on your own machine, use the `gh` CLI configured for your GHES host instead. Run `gh auth login --hostname github.example.com` to authenticate, then Claude can use `gh` commands there.

## Troubleshooting

These fixes cover failed clones, marketplace adds, connections, and session starts on GHES.

### Cloud session fails to clone repository

If a cloud session stops with "Authentication failed while accessing the repository", you may not have connected your own GitHub Enterprise account. Connect it from the repository picker on [claude.ai/code](https://claude.ai/code), then start a new session.

If `claude --cloud` fails with a clone error, ask an Owner of your Claude organization to confirm the following:

* Admin setup is complete, and its GitHub App is installed on the repository you're working in
* The hostname in [**Organization settings > Git providers**](https://claude.ai/admin-settings/source-control#github-enterprise) matches the hostname in your git remote

### Marketplace add fails with a policy error

If `/plugin marketplace add` is blocked for your GHES URL, your organization has restricted marketplace sources. Ask your admin to add a `hostPattern` entry for your GHES hostname in managed settings (section: Allowlist GHES marketplaces in managed settings).

### Marketplace add on claude.ai fails with a GitHub access error

If adding a GHES marketplace from your user settings fails with a generic error like "Marketplace couldn't be added", check your GitHub Enterprise connection first. This is what appears when your own GitHub Enterprise account is not connected to Claude, even if your organization's GHES instance is configured and other users are connected. The dialog does not point to the GitHub Enterprise connect flow, and the "Connect to GitHub" option on the Browse tab signs in to github.com, which does not grant access to GHES repositories.

Connect your GitHub Enterprise account in one of these places, then add the marketplace again:

* **Repository picker**: on [claude.ai/code](https://claude.ai/code), open the repository picker and select the connect option for your GHES instance.
* **Git providers page**: if you're an Owner, go to the GitHub section of [**Organization settings > Git providers**](https://claude.ai/admin-settings/source-control) and click the **Connect** or **Add organization** button. Select the GHES hostname in the **GitHub instance** dropdown, then click the **Connect** button.

To use the marketplace without connecting your own account, ask an Owner to add it in the organization plugin settings (section: Plugin marketplaces on GHES).

On other claude.ai surfaces, a "Repository not found. If it's private, GitHub access is required" error on a GHES marketplace usually indicates the same missing connection. Connect your GitHub Enterprise account through one of the paths above, then try again.

### GHES instance not reachable

If reviews or Anthropic-hosted cloud sessions time out, confirm your firewall allows inbound connections to your GHES instance from Anthropic's [outbound IP addresses](https://platform.claude.com/docs/en/api/ip-addresses#outbound-ip-addresses).

If a session in a [self-hosted environment](/docs/en/self-hosted-environments) can't clone, check that its runner can reach your GHES instance. For the repository picker and other hosted pre-session flows, see Network requirements.

### Connection test passes but a second test fails

When you test your GHES connection, you may see one of these messages about a second test, which connects the way Anthropic-hosted cloud sessions do:

* **`Connection test passed, but a second test failed.`**: if your instance is behind a firewall, allow all of Anthropic's [outbound IP addresses](https://platform.claude.com/docs/en/api/ip-addresses#outbound-ip-addresses), because the second test can use different addresses than the first
* **`Connection test passed, but a second test could not run.`**: try again in a few minutes

To test again, open the connection's **More options** menu in [**Organization settings > Git providers**](https://claude.ai/admin-settings/source-control#github-enterprise) and select **Test connection**.

### Session start fails with `Unable to get organization UUID`

Claude Code couldn't read a claude.ai organization from your credentials. Sign in with `/login` using an account in your Team or Enterprise organization, since GitHub Enterprise Server support is limited to those plans. See [Unable to get organization UUID](/docs/en/claude-code-on-the-web) for the causes and the other messages this state produces.

## Related resources

These pages cover the features referenced throughout this guide in more depth:

* [Use Claude Code in the cloud](/docs/en/claude-code-on-the-web): run Claude Code sessions on cloud infrastructure
* [Code Review](/docs/en/code-review): automated PR reviews
* [Plugin marketplaces](/docs/en/plugins/host-marketplace): build and distribute plugin catalogs
* [Analytics](/docs/en/analytics): track Claude Code usage across your organization
* [Managed settings](/docs/en/managed-settings): organization-wide policy configuration
* [Network configuration](/docs/en/network-config): firewall and IP allowlist requirements


Source: https://code.claude.com/docs/en/code-review

# Code Review

> Catch bugs in GitHub pull requests with Code Review: Claude reviews each change, verifies its findings, and comments inline. For Team and Enterprise plans

With [Code Review](https://claude.com/product/code-review), Claude reviews the pull requests in your GitHub repositories. Several agents read each change alongside the surrounding code, looking for issues such as logic errors, security vulnerabilities, or broken edge cases. A verification step checks findings against the code before they're reported.

Findings appear as inline comments on the affected lines, ranked by [severity](/docs/en/code-review-pull-requests), with a check run on the pull request. By itself, a review doesn't approve or block the pull request. To set who has to approve based on the review's result, use a [Claude Approvals](/docs/en/approvals) policy file.

> [!NOTE]
>
> Code Review uses AI to review code and may miss bugs, security vulnerabilities, or other issues. A review with no findings doesn't mean your code is error-free or secure.

To turn on Code Review, an Owner or [Claude Ship admin](/docs/en/claude-ship) of your Claude organization follows [Set up Code Review](/docs/en/code-review-setup). To get a review another way, run [`/code-review`](/docs/en/code-review-local) in your Claude Code session on any plan, or compare all the options (section: Compare ways to get a review).

## Availability

Check these requirements before setting up Code Review:

* **Plans**: [Team and Enterprise](/docs/en/feature-availability)
* **Code hosts**: repositories hosted on GitHub, including [GitHub Enterprise Server](/docs/en/github-enterprise-server) and GitHub Enterprise Cloud with data residency. For data residency, have an Owner follow the [GitHub Enterprise Server admin setup](/docs/en/github-enterprise-server) and enter your enterprise's `ghe.com` hostname.
* **Data retention**: Code Review isn't available to organizations with [Zero Data Retention](/docs/en/zero-data-retention) enabled or with the [HIPAA configuration](/docs/en/hipaa-setup) applied, and isn't covered under Anthropic's Business Associate Agreement (BAA).
* **Encryption keys**: Code Review isn't yet available for organizations that use customer-managed encryption keys (CMEK).
* **Cloud providers**: you need a Claude organization on one of these plans even if your developers use Claude Code through Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry

## Set up and use Code Review

Pick the page for what you need to do:

> [card] [Set up Code Review](/docs/en/code-review-setup)
>
> Check the requirements, install the Claude GitHub App, and choose repositories, a review level, and when reviews run

> [card] [Customize Code Review](/docs/en/code-review-customize)
>
> Tune what gets flagged with `REVIEW.md` and `CLAUDE.md` files in your repository

> [card] [Read and request reviews on a pull request](/docs/en/code-review-pull-requests)
>
> Read the findings and their severities, and request another review with a comment

> [card] [Troubleshoot Code Review](/docs/en/code-review-troubleshooting)
>
> Fix a review that didn't start, failed, or was skipped for budget

> [card] [Code Review costs and usage](/docs/en/code-review-costs)
>
> See how reviews are billed, estimate spend, set the monthly spend limit, and track review activity

## How reviews work

By default, Code Review focuses on correctness: bugs that would break production. To change what it flags, [add guidance files](/docs/en/code-review-customize) to your repository.

A review runs on Anthropic infrastructure in four stages:

1. **Find**: several agents examine the diff and the surrounding code in parallel.
2. **Verify**: a verification step checks the candidate findings against the code and filters out false positives.
3. **Rank**: the findings that remain are deduplicated and ranked by severity.
4. **Post**: the review posts its results on the pull request.

Each review leaves these on the pull request:

* **Findings**: inline comments on the affected lines, with a summary in the review body
* **A check run**: named **Claude Code Review**, with the findings listed in its [details](/docs/en/code-review-pull-requests)
* **A note in place of findings**: posted when the check run's title reads **Code review found no issues**

Code Review chooses the Claude models that reviews run on, and its admin settings don't offer a model choice. To make reviews more or less thorough, change the review level (section: Review levels).

After turning on Code Review, an Owner can change each repository's setting for [when reviews run](/docs/en/code-review-setup). Whichever option is set, someone with write access to the repository can comment `@claude review` on a pull request to [start a review](/docs/en/code-review-pull-requests).

### Review levels

The review level sets how thorough each review is, and a more thorough review costs more:

* **Quick**: a lighter pass. The fastest level, at the lowest cost.
* **Standard**: balanced depth, speed, and cost. The default level.
* **Deep**: the most thorough pass. Takes the longest and costs the most.

An Owner or Claude Ship admin [chooses one level for the organization](/docs/en/code-review-setup). They can override it for individual repositories, for example with Quick for a routine codebase and Deep for a critical one. For what else drives the cost of each review, see [Code Review costs and usage](/docs/en/code-review-costs).

### What a review can access

A review reaches your repository through the Claude GitHub App that an Owner or Claude Ship admin [installs during setup](/docs/en/code-review-setup):

* **Where it runs**: on Anthropic infrastructure, in a managed environment. Reviews don't run in [self-hosted environments](/docs/en/self-hosted-environments).
* **What it reads and writes**: inside a review, access to your repository is read-only, and a review doesn't push commits. On the pull request, it posts comments and the [check run](/docs/en/code-review-pull-requests), resolves its own earlier comment threads, and can react to a comment command with 👀. The app itself holds a [broader permission set](/docs/en/github-actions) that other Claude features share.
* **How it examines your code**: a review works from reading the diff and the surrounding code, without building or running your code.

### Who controls a review

* **Who can start one**: where reviews run automatically, opening or pushing to a pull request can start a review, [except on drafts and forks](/docs/en/code-review-pull-requests). After some pushes, Code Review [keeps the earlier result](/docs/en/code-review-pull-requests) instead. Only a person with write access to the repository can start one with a [comment command](/docs/en/code-review-pull-requests).
* **Which instructions it follows**: `REVIEW.md` from the base or default branch and [never from the pull request's own changes](/docs/en/code-review-customize).

## Compare ways to get a review

The following table compares the ways to get a review by what starts one, where it runs, and who can use it:

| Option | What starts a review | Where it runs | Who can use it |
| :- | :- | :- | :- |
| Code Review (section: How reviews work) | Pull request activity, depending on the repository's setting, or an `@claude review` comment | Anthropic infrastructure | Organizations on a Team or Enterprise plan with GitHub repositories, once an Owner or Claude Ship admin turns it on |
| [`/code-review`](/docs/en/code-review-local) | You run the command on your branch | Your Claude Code session | Anyone, on any plan |
| [Ultrareview](/docs/en/ultrareview) | You start it from Claude Code | A cloud sandbox | Requires signing in with a claude.ai account. See [Ultrareview](/docs/en/ultrareview) for availability |
| Claude in your own CI, with [GitHub Actions](/docs/en/github-actions) or [GitLab CI/CD](/docs/en/gitlab-ci-cd) | Your pipeline's events, such as every pull request or merge request | Your own CI runners | Anyone with a Claude API key or cloud provider credentials, on GitHub or GitLab |
| Your own reviewer, as a [subagent](/docs/en/sub-agents) or [skill](/docs/en/skills) | You or Claude invoke it during a session | Wherever you run Claude Code | Anyone who writes one |

## Related resources

* [GitHub Enterprise Server](/docs/en/github-enterprise-server): use Code Review with a self-hosted GitHub instance
* [GitHub App permissions](/docs/en/github-actions): the full permission set the Claude GitHub App requests
* [How Anthropic secures its AI-native software development lifecycle](https://claude.com/blog/how-anthropic-secures-its-ai-native-software-development-lifecycle): how automated review fits as one layer of Anthropic's secure development process


Source: https://code.claude.com/docs/en/code-review-setup

# Set up Code Review

> Turn on Code Review for your Claude organization: connect GitHub, install the Claude GitHub App, choose repositories, and set when reviews run

An Owner or [Claude Ship admin](/docs/en/claude-ship) of your Claude organization turns on Code Review in [**Organization settings > Claude Ship**](https://claude.ai/admin-settings/claude-ship#code-review) on claude.ai. Reviews run on Anthropic infrastructure, so you don't add workflow files to your repositories.

After setup, an Owner or Claude Ship admin chooses how thorough reviews are and when they run in each repository. You spend more at a higher review level and when reviews run more often. See [Code Review costs](/docs/en/code-review-costs).

## What you need to turn on Code Review

First check that your organization [qualifies for Code Review](/docs/en/code-review). Then make sure you have this access, or someone who does:

| Access | Needed for |
| :- | :- |
| [Owner role](/docs/en/server-managed-settings) or the [Claude Ship Admin permission](/docs/en/claude-ship) in your Claude organization | Turning on Code Review and changing its settings |
| Owner of the GitHub organization | Installing the Claude GitHub App and [linking it to your Claude organization](/docs/en/admin-setup). If that's someone else, have them install and link the app before you start |
| Write access to each repository you add, from the GitHub account you connect to Claude | Adding the repository |

## Turn on Code Review

**1. Turn on the switch under Review**

Go to [**Organization settings > Claude Ship**](https://claude.ai/admin-settings/claude-ship#code-review) and turn on the switch under **Review**. In the **Turn on Code review** dialog, click **Turn on**.

If your organization already has the Claude GitHub App linked or repositories added, no other dialog follows and Code Review is on. Go to Add more repositories, then come back for the last step.

**2. Connect your GitHub account**

If a **Connect GitHub** dialog opens, click **Connect**. If your organization uses GitHub Enterprise Server, select your instance in the dialog first. GitHub asks you to authorize Claude, then returns you to the admin page with the **Add a repository** dialog open.

If **Add a repository** opened straight away, your account is already connected, so go on to the next step.

**3. Install the Claude GitHub App**

If the repositories you want are listed in the **Add a repository** dialog, or you find them by searching there, go on to the next step. Otherwise, install the Claude GitHub App, because the dialog lists only repositories the app can access:

* Click **Install GitHub App**. When no repositories are listed, it's a button in the dialog. Otherwise, it's at the bottom of the dialog's GitHub organization filter menu. GitHub's install page opens in a new tab.
* Pick the GitHub organization that owns the repositories.
* Choose which repositories the app can access.
* Approve the requested permissions. The set is broader than a review uses and is shared by other Claude features, such as [GitHub Actions](/docs/en/github-actions). See [what a review can access](/docs/en/code-review) and the [full permission list](/docs/en/github-actions).
* When the install completes, the tab returns to Claude. If it shows a **Finish connecting GitHub** button, click it to link the installation to your Claude organization.
* Go back to the admin page's tab, where the list in the dialog refreshes.

**4. Choose repositories**

Select the repositories you want reviewed, then click the button that adds them, which reads **Add 2 repositories** when you've selected two. You need write access to each repository from the GitHub account you connected. You can add more repositories later.

**5. Click Turn on**

In the **Choose what Claude does on these repositories** dialog, leave the **Code review** checkbox selected. If the **Steward** checkbox is selected and you can change it, clear it unless you also want [PR Steward](/docs/en/pr-steward) on these repositories. Then click **Turn on**.

If you close the dialog any other way, your repositories stay added. To turn Code Review on then, use the switch under **Review** again.

Each repository starts set to review after every push, which runs the most reviews. To run fewer, set when reviews run.

**6. Verify with a test pull request**

Open a test pull request that's ready for review in one of the repositories you added. A check run named **Claude Code Review** appears within a few minutes. If you already set the repository to **Manual (@claude review)**, comment `@claude review` on the pull request to start the first review.

If no check run appears, see [No check run appears on the test pull request](/docs/en/code-review-troubleshooting).

Once the review arrives, send your developers [Read and request reviews on a pull request](/docs/en/code-review-pull-requests), which covers the severity levels, the comment commands, and how to respond to findings.

## Set defaults for your organization

An Owner or Claude Ship admin decides how thorough reviews are and how often they run. Set both in [**Organization settings > Claude Ship**](https://claude.ai/admin-settings/claude-ship#code-review): the default review level for your Claude organization, and when reviews run for each repository or for a whole GitHub organization (section: Cover a whole GitHub organization).

### Set the default review level

The review level sets how thorough each review is, and a more thorough review costs more. You set one default for the organization and can override it for individual repositories.

| Level | What it trades |
| :- | :- |
| Quick | A lighter pass. The fastest level, at the lowest cost |
| Standard | Balanced depth, speed, and cost. The default level |
| Deep | The most thorough pass. Takes the longest and costs the most |

* **Organization default**: select a level under **Review level** and confirm with **Change level**. Every repository uses it unless you give that repository its own.
* **One repository**: click **Edit** on the repository's row, then select a **Review level** there. To follow the organization's level, select the first option, **Default**. The level saves as soon as you select it.

A new level applies to reviews that start after the change. For what else drives the cost of each review, see [Code Review costs and usage](/docs/en/code-review-costs).

### Set when reviews run

Use each repository's **Review runs** setting to choose when its pull requests get reviewed.

* **Once after PR creation**: a review runs when a pull request is opened, reopened, or marked ready for review
* **After every push**: a review runs on pushes to the pull request branch, catching new issues as the pull request evolves and auto-resolving threads when you fix flagged issues
* **Manual (@claude review)**: a review runs on request. Comment [`@claude review`](/docs/en/code-review-pull-requests) to request one, or `@claude review always` to also subscribe the pull request to reviews on subsequent pushes.

Manual is useful for high-traffic repositories where you want to opt specific pull requests into review, or to start reviewing pull requests only once they're ready. To compare what each option does to spend, see [How often reviews run](/docs/en/code-review-costs).

To change the setting on the [**Claude Ship**](https://claude.ai/admin-settings/claude-ship#code-review) page, click **Edit** on the repository's row in the **Repositories** table and select a **Review runs** option:

Your choice saves as soon as you select it. The **Repositories** table's **Code review** column shows it shortened to Once per PR, Every push, or Manual.

* **Drafts and pull requests from forks**: whichever option you choose, [automatic reviews skip both](/docs/en/code-review-pull-requests)
* **New repositories**: a repository you add from the **Add a repository** dialog starts at **After every push**. If its GitHub organization is covered as a whole (section: Cover a whole GitHub organization), it takes that organization row's setting instead.
* **A [Claude Approvals](/docs/en/approvals) policy file**: in a repository that has one, [reviews can start](/docs/en/approvals-setup) that this setting wouldn't start, and [automatic ones can stop](/docs/en/approvals-policy)

### Turn tip comments on or off

A tip comment is a short comment Claude posts on a pull request when no review starts, saying why and what to do next. **Show tips on pull requests** is on by default. With it on, Claude posts a tip in each of these cases, explaining:

* **The repository is set to Manual**: how to request a review with a comment
* **The pull request comes from a fork**: that a maintainer can request the review
* **A bot comments `@claude review`, or someone without write access comments it on someone else's pull request**: who can request a review
* **The GitHub organization isn't linked to your Claude organization**: that reviews are paused, and how to link it

Turn the setting off to stop these comments.

### What developers can change

Developers ask an Owner or [Claude Ship admin](/docs/en/claude-ship) to change the review level, the **Review runs** setting, or which repositories get reviews. From GitHub, developers can take these actions themselves:

* **Request a review**: comment [`@claude review`](/docs/en/code-review-pull-requests) on a pull request. This needs write access to the repository, and it works on [drafts and pull requests from forks](/docs/en/code-review-pull-requests), which automatic reviews skip.
* **Subscribe one pull request to a review on each push**: comment `@claude review always` on a pull request that isn't [a draft or from a fork](/docs/en/code-review-pull-requests), such as in a repository set to Manual
* **Change what reviews flag**: commit [`REVIEW.md` and `CLAUDE.md` files](/docs/en/code-review-customize) to the repository, for example to add a check

Reviews that developers request are [billed to your organization](/docs/en/code-review-costs). To limit what Code Review spends in a month, see [Limit your spend](/docs/en/code-review-costs).

## Manage repositories

You can add repositories (section: Add more repositories), cover a whole GitHub organization, or turn off Code Review or remove a repository.

### Add more repositories

To add repositories after setup, click **Add** above the **Repositories** table in [**Organization settings > Claude Ship**](https://claude.ai/admin-settings/claude-ship#code-review). The **Add a repository** dialog opens.

Select repositories and click the button that adds them, which reads **Add 2 repositories** when you've selected two.

* **A Connect GitHub dialog opens first**: follow the step Connect your GitHub account (section: Turn on Code Review), which ends with **Add a repository** open
* **A repository isn't listed**: see [A repository isn't listed in Add a repository](/docs/en/code-review-troubleshooting).
* **You want every repository in a GitHub organization**: cover the organization (section: Cover a whole GitHub organization)
* **These are your organization's first repositories**: the **Choose what Claude does on these repositories** dialog follows. Set its checkboxes as in the step Click Turn on (section: Turn on Code Review), then click its button, which reads **Turn on** or **Done**. Either way, Code Review is on afterward.

### Cover a whole GitHub organization

To turn on Code Review for every repository in a GitHub organization, set **Review runs** on the organization's row in the **Repositories** table. Code Review then covers the repositories there that the Claude GitHub App can access, including repositories added later. This can raise spend significantly. You need all of these:

* The GitHub account you connected to Claude is an owner of that GitHub organization.
* The organization is on github.com. Personal GitHub accounts aren't eligible.
* A [monthly spend limit](/docs/en/code-review-costs) is set, for your Claude organization or for Code Review.

To cover the organization, click **Edit** on its row, select a **Review runs** option, and confirm. The options are the three from Set when reviews run plus **Off**.

After you confirm, these changes take effect:

* **Selected repositories**: if the Claude GitHub App was installed on selected repositories rather than all of them, Claude reviews those repositories; change the app's repository access on GitHub to cover the rest.
* **Existing settings**: each time you set the row, every repository in that GitHub organization takes the option you select, including repositories you had set individually. Repositories you turned off on their own rows stay off.
* **Individual changes afterward**: a repository you later set differently from its organization is marked **Custom** in the table.

### Turn off Code Review or remove a repository

In [**Organization settings > Claude Ship**](https://claude.ai/admin-settings/claude-ship#code-review), you can turn off Code Review for one repository, a GitHub organization, or everything, or remove a repository:

* **One repository, keeping it in the list**: click **Edit** on its row and turn off **Code review**. The table shows the repository as Off.
* **One repository, removing it**: click **Edit** on its row, then **Remove repository** at the bottom of the dialog. Another Claude organization can then set that repository up. While the repository's GitHub organization is covered as a whole, you can't remove it; turn off its **Code review** switch instead.
* **A whole GitHub organization**: click **Edit** on the organization's row and select **Off**. This also turns off repositories in that organization that you added one at a time.
* **Everything**: turn off the switch under **Review**. Your repository list stays so you can turn the switch back on later.

With a repository's **Code review** switch off, or with the switch under **Review** off, a [Claude Approvals](/docs/en/approvals-setup) policy can start billed reviews. To stop those, change the policy or [turn off Approvals](/docs/en/approvals-setup). Code Review's spend limit applies to them.

## Related resources

* [Code Review costs and usage](/docs/en/code-review-costs): how the review level and when reviews run affect spend, how to set a spend limit, and where to see usage
* [Read and request reviews on a pull request](/docs/en/code-review-pull-requests): what developers see on a pull request and the comment commands
* [Customize Code Review](/docs/en/code-review-customize): tune what Claude flags with `REVIEW.md` and `CLAUDE.md`
* [GitHub Enterprise Server](/docs/en/github-enterprise-server): connect a self-hosted GitHub instance before setup


Source: https://code.claude.com/docs/en/code-review-customize

# Customize Code Review

> Tune what Code Review flags on your pull requests with REVIEW.md and CLAUDE.md: recalibrate severity, skip paths, add checks, and see which copy applies.

You can change what [Code Review](/docs/en/code-review) flags on your repository by committing instructions to it. This is how you cut nit volume, stop comments on generated files, or add a rule your team cares about. Put the instructions in one of these files:

* **`CLAUDE.md`**: [project instructions](/docs/en/memory) that Claude Code reads for every task, reviews included. Code Review also reads `AGENTS.md` files.
* **`REVIEW.md`**: instructions for reviews alone. Use it to say what your team wants flagged, at what severity, and what to skip.

Add `REVIEW.md` at your repository root and merge it. Then protect your default branch.

> [!NOTE]
>
> To change how thorough reviews are or when they run, ask an Owner to change the [review level](/docs/en/code-review-setup) or the [**Review runs** setting](/docs/en/code-review-setup).

## Use CLAUDE.md or AGENTS.md for project-wide rules

Put project-wide rules in your repository's `CLAUDE.md` or [`AGENTS.md`](/docs/en/memory) files. When a change clearly breaks one of their rules, Code Review can flag it at whichever [severity level](/docs/en/code-review-pull-requests) fits the issue.

A review reads the `CLAUDE.md` at your repository root and the `CLAUDE.md` files in the parent directories of each changed file. You can put an `AGENTS.md` in the same directories, with or without a `CLAUDE.md` there.

## Use REVIEW\.md for review-only rules

`REVIEW.md` is a file at your repository root that tailors Code Review to your repository. On a protected branch (section: What a review reads for each branch setup), you can also add a `REVIEW.md` in most subdirectories to add checks for changes under that subdirectory, on top of the root file.

The agents that find issues and the agents that verify them receive its contents as your repository's review instructions, alongside Code Review's default review guidance. The step that writes the final review consults it before settling severity and writing the summary.

This example layout has a root file and one subdirectory file:

```text theme={null}
your-repo/
├── REVIEW.md            # Root file
├── services/
│   └── billing/
│       └── REVIEW.md    # Adds checks for changes under services/billing/
└── src/
```

Before you rely on a subdirectory file, protect your default branch and check what a review reads for your branch setup (section: What a review reads for each branch setup).

> [!NOTE]
>
> The local [`/code-review` command](/docs/en/code-review-local) also follows your root `REVIEW.md`, in Claude Code v2.1.333 or later. For subdirectory files, see [What the review reads and edits](/docs/en/code-review-local).

### When a subdirectory REVIEW\.md doesn't apply

If a `REVIEW.md` is in or below a subdirectory named in this list, Code Review skips it. Each name matches a whole subdirectory name at any depth, ignoring case, so `Tests` matches and `integration-tests` doesn't:

* **Tests**: `test`, `tests`, `__tests__`, `testdata`, `fixtures`, `__fixtures__`, `golden`, `corpus`, `snapshots`, `__snapshots__`
* **Examples**: `example`, `examples`, `sample`, `samples`, `demo`, `demos`
* **Generated code**: `generated`
* **Third-party code**: `vendor`, `third_party`, `third-party`, `thirdparty`, `node_modules`, `bower_components`, `external`, `extern`, `deps`, `godeps`, `pods`, `carthage`, `site-packages`, `contrib`

Put checks for those subdirectories in the root `REVIEW.md`, or in a parent subdirectory's `REVIEW.md` that Code Review reads.

For the paths a pull request changes, keep the subdirectory `REVIEW.md` files within 150,000 bytes in total, apart from the root file. If the [check run](/docs/en/code-review-pull-requests) reports that some of them didn't fit, shorten the files.

### Example REVIEW\.md

This `REVIEW.md` recalibrates severity for a backend service, caps nits, skips generated files, and adds repo-specific checks.

```markdown theme={null}
# Review instructions

## What Important means here

Reserve Important for findings that would break behavior, leak data,
or block a rollback: incorrect logic, unscoped database queries, PII
in logs or error messages, and migrations that aren't backward
compatible. Style, naming, and refactoring suggestions are Nit at
most.

## Cap the nits

Report at most five Nits per review.

## Do not report

- Anything CI already enforces: lint, formatting, type errors
- Generated files under `src/gen/` and any `*.lock` file
- Test-only code that intentionally violates production rules

## Always check

- New API routes have an integration test
- Log lines don't include email addresses, user IDs, or request bodies
- Database queries are scoped to the caller's tenant
```

### Choose what to write in REVIEW\.md

Write `REVIEW.md` in freeform Markdown to change what a review finds and reports. It doesn't change the format of the review. Find the problem you're seeing, then add an instruction like the one shown. The example uses the first four.

* **The wrong things are marked Important**: redefine what 🔴 Important means for your repository. The default calibration targets production code, and a docs repository, a config repository, or a prototype might want a much narrower definition. State which classes of finding are Important and which are Nit at most. You can also escalate, for example treating any `CLAUDE.md` violation as Important.
* **Too many nits**: cap how many 🟡 Nit comments a single review posts. A cap like "report at most five nits" keeps reviews actionable.
* **Comments on generated files or on what CI already checks**: list paths and finding categories where Claude should skip findings. Common candidates are generated code, lockfiles, and vendored dependencies, along with anything your CI already enforces like linting or spellcheck. For paths that warrant some review but not full scrutiny, set a higher bar instead: "in `scripts/`, only report if near-certain and severe."
* **A team rule isn't being checked**: add rules you want flagged on every pull request, like "new API routes must have an integration test."
* **Findings that turn out to be wrong**: require evidence before a class of finding is posted. For example, write "behavior claims need a `file:line` citation in the source, not an inference from naming."

Some of these instructions need the root file on a protected default branch.

Keep `REVIEW.md` to instructions that change review behavior, and leave general project context in `CLAUDE.md`.

### Include other files in REVIEW\.md

You can split review instructions across several files and pull them into your root `REVIEW.md`. Use this when `REVIEW.md` grows long or when you already keep review rules in another file.

To include a file, add a line to the root `REVIEW.md` with only `@` and the file name on it. Code Review puts the file's contents in place of that line, so they apply as part of `REVIEW.md`. In this example, the root file gives one instruction of its own and then includes two rule files:

```markdown theme={null}
# Review instructions

Report at most five Nits per review.

@review-security.md
@review-api.md
```

Save the included files at the repository root, beside `REVIEW.md`:

```text theme={null}
your-repo/
├── REVIEW.md
├── review-security.md
└── review-api.md
```

Code Review includes the files when it reads `REVIEW.md` from a protected branch, so check which branch a review reads for your repository (section: What a review reads for each branch setup):

* **Protected branch**: Code Review puts the included file in place of its `@` line
* **Unprotected default branch**: the `@` line stays in `REVIEW.md` as plain text. If the pull request changes the file the line names, the line is left out.

When a review doesn't apply an included file, check each of these:

* **Location**: move the file to the repository root. Except for a skill file (section: Include a skill file), a path into a subdirectory such as `@docs/review-rules.md` isn't included.
* **Name**: match the file name exactly, including case, and use a name without spaces. A line whose name matches no file beside `REVIEW.md` stays in `REVIEW.md` as plain text, and the check run doesn't report it as a skipped include.
* **One level**: list every file in the root `REVIEW.md`. An `@` line in an included file or in a subdirectory `REVIEW.md` stays as plain text (skill files differ (section: Include a skill file)), and a Markdown link to another file isn't an include.
* **Limits**: include at most eight different files, and keep `REVIEW.md` and the files it includes under 150,000 bytes combined. A file that would reach the byte limit is skipped whole, not cut short. The check run reports how many include lines it skipped for either limit.
* **Links**: keep Markdown links at 64 or fewer across `REVIEW.md` and the files it includes. Links to `http`, `https`, or `mailto` addresses and to `#` anchors don't count, and neither do links in a skill file (section: Include a skill file). Past that limit, the review skips your whole root `REVIEW.md`, not only the included files. The check run then [says the instructions weren't applied](/docs/en/code-review-troubleshooting).
* **Merged copy**: merge the included file into the branch `REVIEW.md` is read from. The review reads both from the same commit, never from the pull request's own changes.

### Include a skill file

To have reviews follow guidance you keep in a [skill](/docs/en/skills), include the skill's `SKILL.md` in your root `REVIEW.md`.

Add `@` and the path to `SKILL.md`, in the form `.claude/skills/<folder>/SKILL.md`, on a line of its own:

```markdown theme={null}
# Review instructions

Report at most five Nits per review.

@.claude/skills/api-review/SKILL.md

Treat any change under `migrations/` as Important.
```

Protect the branch that `REVIEW.md` is read from, because Code Review includes a skill file only when it reads `REVIEW.md` from a protected branch. The skill file counts toward the limits of eight files and 150,000 bytes, and has its own limit of 30,000 bytes.

#### Write a skill line that Code Review includes

For Code Review to include the skill from an `@` line, follow these rules:

* **Path**: write the path as `.claude/skills/<folder>/SKILL.md` from the repository root, with the skill's folder directly under `skills/`. Unlike a file name at the root, a path of this form that matches no file is skipped and counted.
* **Source**: to use guidance from any other file under `.claude/`, or from a [bundled, personal, or plugin skill](/docs/en/skills), copy it into a file beside `REVIEW.md`
* **File**: commit `SKILL.md` as a regular text file. If the file or a folder in its path is a symbolic link, replace the link with a copy.
* **Size**: keep `SKILL.md` at 30,000 bytes or less, frontmatter included
* **Count**: write at most eight skill lines. If you repeat a line, it counts again toward the eight.
* **Folder name**: use a name without spaces. A line with a space in its path stays in `REVIEW.md` as plain text, and the check run doesn't report it as a skipped include.
* **Blocks in `REVIEW.md`**: keep the `@` line out of code fences. Close every HTML comment and every `<pre>`, `<script>`, `<style>`, or `<textarea>` block above it.

When Code Review skips a skill line for breaking the File, Size, Count, or Blocks rule, the check run's [message about skipped include lines](/docs/en/code-review-troubleshooting) counts it. The message appears only when the review applies `REVIEW.md` from a protected branch.

#### Check what a review gets from a skill

Check your skill against the list below, because a review gets only the body of `SKILL.md` from an included skill.

* **Frontmatter**: repeat in the body anything a review needs from the [frontmatter](/docs/en/skills), for example the conditions that `description` gives for using the skill
* **Injected commands**: write out what a [`!` command](/docs/en/skills) would supply. Code Review doesn't run the command, and replaces the whole line or block that holds it with a placeholder.
* **Substitutions**: replace `$ARGUMENTS` and other [substitutions](/docs/en/skills) with fixed text, because a review leaves them as written
* **Supporting files**: copy what a review needs from scripts, linked files, or `@file` references into `SKILL.md`
* **Exclusions and Nit caps**: write instructions that exclude findings or cap Nits in `REVIEW.md` or a file beside it, not in the skill. Code Review doesn't accept a skill's text as the reason for either.
* **Links to repository files**: state in words what a link or `@file` reference points to. The review sees the path as plain text or as a placeholder.

If you edit the skill's `!` commands, `$ARGUMENTS`, or links, you also change how it works in Claude Code. If your team relies on those, copy the guidance into a file beside `REVIEW.md` and include that file in place of the skill.

#### Characters that Code Review changes in skill text

Code Review changes some characters in the skill's text, so your code samples reach a review in the form below.

```text theme={null}
In SKILL.md:       Use `items[0]`, never `List<String>`.
The review reads:  Use ˋitems(0)ˋ, never ˋList< String>ˋ.

In SKILL.md:       Run `ps | grep api` and ask @alice.
The review reads:  Run ˋps ¦ grep apiˋ and ask @ alice.
```

Where a rule depends on one of those characters, state it in words too.

### Which branch REVIEW\.md is read from

Code Review reads `REVIEW.md` from the pull request's base branch or from the default branch, never from the pull request's own changes. To change review behavior, merge the `REVIEW.md` change first.

Keep `REVIEW.md` on your default branch and protect that branch. When a review reads the copy on a protected default branch, it honors these instructions from the root file:

* Lowering a finding's severity
* Excluding paths, files, or classes of issue
* Capping nit comments

Write exclusions and Nit caps in `REVIEW.md` or a file beside it, not in an included skill (section: Include a skill file).

#### What counts as branch protection

Code Review counts these settings as protection:

* **Default branch**: a classic branch protection rule or a ruleset
* **Any other branch**: a ruleset only

For a ruleset to count, turn on one of these rules:

* **Restrict updates**
* **Require a pull request before merging**, with at least one required approval. On branches other than the default, also dismiss approvals on a new push or require approval of the last push.

#### What a review reads for each branch setup

The following table shows which copy of `REVIEW.md` and which files a review reads for each branch protection setup.

| Branch protection | Copy read | Files read |
| :- | :- | :- |
| The default branch is protected, and the pull request targets it or targets a branch no ruleset protects | Default branch | Root file, the files it includes, and most subdirectory files |
| The pull request targets another branch that a ruleset protects | That base branch | Root file, the files it includes, and most subdirectory files |
| The default branch isn't protected, and the base branch has no protection rule of either kind | Default branch | Root file |
| Code Review can't confirm the protection settings. This includes an unprotected default branch with a base branch that has only a classic rule | None | None |

If the check run mentions `REVIEW.md`, see [The check run mentions REVIEW.md](/docs/en/code-review-troubleshooting).

## Related resources

* [Code Review](/docs/en/code-review): what the service is and how a review runs
* [Read and request reviews on a pull request](/docs/en/code-review-pull-requests): what each severity level means and how findings appear
* [Set up Code Review](/docs/en/code-review-setup): the review level and when reviews run, which an Owner sets
* [Review locally with `/code-review`](/docs/en/code-review-local): the `/code-review` command, its arguments, and effort levels
* [Measure reviews with `/eval-builder`](/docs/en/eval-builder): score the local `/code-review` command on your past bugs, and compare scores after a root `REVIEW.md` change
* [Memory](/docs/en/memory): how `CLAUDE.md` files work across Claude Code


Source: https://code.claude.com/docs/en/code-review-pull-requests

# Read and request reviews on a pull request

> Read Code Review findings on your GitHub pull request, respond to or dismiss them, and request a review with `@claude review`.

Code Review is a managed service that your Claude organization turns on for a set of GitHub repositories. Once it's on, Claude reviews pull requests in those repositories. It posts its findings as inline comments, a summary in the review body, and a check run named **Claude Code Review**. An Owner or [Claude Ship admin](/docs/en/claude-ship) controls [when reviews run](/docs/en/code-review-setup) and [how thorough they are](/docs/en/code-review-setup) for each repository.

By itself, a review doesn't approve or block your pull request. If a repository has a [Claude Approvals](/docs/en/approvals) policy file, the policy can use a review's result to decide who has to approve. It can also change which pull requests get an automatic review.

> [!NOTE]
>
> If your plan doesn't include Code Review, you can still have Claude review your branch from a Claude Code session: see [Review locally with `/code-review`](/docs/en/code-review-local).

## Severity levels

Claude marks each finding with one of three severity levels:

| Marker | Severity | Meaning |
| :- | :- | :- |
| 🔴 | Important | A bug that should be fixed before merging |
| 🟡 | Nit | A minor issue worth fixing |
| 🟣 | Pre-existing | A bug that was in the codebase before this PR |

When the review recorded its reasoning, a finding has a collapsed **Why this was flagged** section. Expand it to read why Claude flagged the issue and how it verified the problem.

To change what Claude flags in your repository or how it ranks severity, see [Customize Code Review](/docs/en/code-review-customize).

## Respond to findings

To clear a finding, resolve its thread or push a fix.

* **Dismiss it**: resolve the thread yourself on GitHub. If your pull request has a **Claude Approvals** check, that check [may not count your resolve](/docs/en/approvals-troubleshooting).
* **Fix the issue**: change the code and push. The next review of the pull request resolves its earlier thread when it judges the issue fixed, whether that review runs automatically on your push or you request it. Where [PR Steward](/docs/en/pr-steward) works on the pull request, it can push its own fix for an Important finding, so pull the branch before you start.
* **Explain or disagree**: reply to the comment. The thread stays open after you reply. The next review of the pull request reads the replies on its earlier findings, and can resolve the thread or post one follow-up reply. If the same kind of finding keeps coming back, ask a maintainer to add a rule to [`REVIEW.md`](/docs/en/code-review-customize).

To request a new review, comment `@claude review` as a top-level pull request comment (section: Comment commands).

You can merge with findings still open, unless your repository's own rules block the merge. If its branch protection [requires conversation resolution](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches#require-conversation-resolution-before-merging), resolve each finding's thread before you merge.

## Check run output

Open the pull request's **Checks** tab and select **Claude Code Review** to see the findings in one table sorted by severity, including any finding whose inline comment GitHub rejected:

| Severity | File:Line | Issue |
| - | - | - |
| 🔴 Important | `src/auth/session.ts:142` | Token refresh races with logout, leaving stale sessions active |
| 🟡 Nit | `src/auth/session.ts:88` | `parseExpiry` silently returns 0 on malformed input |

A finding that has a line but wasn't posted as an inline comment appears as an annotation in the **Files changed** tab, on the lines concerned. Important findings show in red, nits in yellow, and pre-existing bugs in gray.

The check run concludes as neutral, or as skipped after some pushes that keep the earlier result (section: When a push keeps the earlier result). GitHub counts both as passing for a required check. For missing findings or reviews, see [Troubleshoot Code Review](/docs/en/code-review-troubleshooting).

### When a push keeps the earlier result

If the check run has one of these titles after you push, Code Review kept the result of an earlier review instead of starting a new one:

* **Code review skipped — no new changes**: no Important (section: Severity levels) finding from the earlier review is still open, so you don't need a new review
* **Code review not repeated — earlier findings still open**: to start a new review, push a fix for an open Important finding, or resolve its thread (section: Respond to findings) and push again. If Claude Approvals reopens the thread, the title stays after your next push. Push a fix, or ask someone [whose resolve counts](/docs/en/approvals-policy) to resolve it, then push again.

On github.com, Code Review can keep a result when both of these hold:

* The pull request still adds and removes the same lines, as after an empty commit, a clean merge of the base branch, or a clean rebase
* Nobody has resolved an Important finding's thread since that review

To get a new review anyway, comment `@claude review` (section: Comment commands) or click **Re-run** on the check run.

### Read the result from a script

To gate a merge or post a summary from your own CI, parse the last line of the Details text with `gh` and jq. That line is an HTML comment that holds the severity counts as JSON:

```text theme={null}
<!-- bughunter-severity: {"nit":1,"normal":2,"pre_existing":0} -->
```

The lines above it can include file names from the pull request. If you parse the text your own way, take the counts from the last line only, as the command in these steps does.

**1. Find the check run ID**

From your shell, list the commit's check runs and take the `id` of the `Claude Code Review` run. Replace `OWNER` and `REPO` with your repository owner and name, and `<commit-sha>` with the pull request's head commit:

```bash theme={null}
gh api repos/OWNER/REPO/commits/<commit-sha>/check-runs --jq '.check_runs[] | {id, name}'
```

If the commit has had more than one `Claude Code Review` run, such as after a **Re-run**, GitHub lists only the newest.

**2. Read the severity counts**

Read the counts from the check run's `output.text` field, which holds the Details text. Replace `CHECK_RUN_ID` with the ID:

```bash theme={null}
gh api repos/OWNER/REPO/check-runs/CHECK_RUN_ID --jq '
  (.output.text | split("\n") | last
    | scan("^<!-- bughunter-severity: (.*) -->$")[0] | fromjson)?
  // error("no severity line")'
```

This prints a JSON object with a count per severity and its keys in alphabetical order, for example `{"nit": 1, "normal": 2, "pre_existing": 0}`. Except on a check run that kept an earlier result (section: When a push keeps the earlier result), the counts include findings from earlier reviews of the pull request whose threads are still open.

Under the title `Code review skipped — no new changes`, the counts leave out nits and pre-existing findings from earlier reviews that are still open. No Important finding from the earlier review is still open then.

**3. Act on the result**

Have your script handle these cases in order:

* **The title starts with `Code review not repeated`**: Code Review kept an earlier result (section: When a push keeps the earlier result) whose Important findings are still open, and the check run omits the severity line. Read the title before the counts, with `gh api repos/OWNER/REPO/check-runs/CHECK_RUN_ID --jq .output.title`. Fail the job if you want to gate the merge.
* **The title ends with `no new changes`**: let the job pass without reading the counts
* **`normal` is above zero**: fail the job if you want to gate the merge. The `normal` key holds the count of Important findings, so Claude found at least one bug worth fixing before merge. To print only that count, add `| .normal` before the closing single quote.
* **The line is missing**: the command prints an error that contains `no severity line` instead of counts, and exits with a non-zero status. Treat that as no verdict rather than as zero findings.

Under the title `Code review skipped: PR Steward's own push`, the counts are copied from the last review. They can include findings that PR Steward has since fixed, and they omit any problems in the [commits that Code Review skipped](/docs/en/pr-steward-setup). To update the counts, comment `@claude review`. To require a review of those commits before the merge, fail the job on this title.

## Request a review

If your pull request is a draft or comes from a fork, automatic reviews skip it, so request the review with a comment command (section: Review drafts and pull requests from forks). To get a review on your pull request, do one of these:

* **Open it or mark it ready**: in a repository set to **Once after PR creation** or **After every push**, a review starts when you open or reopen the pull request, or mark a draft ready for review.
* **Comment a command**: post `@claude review` (section: Comment commands) on the pull request.
* **Push a commit**: in a repository set to **After every push**, or on a pull request you subscribed with `@claude review always`, a review starts when you push. If your pull request still adds and removes the same lines after the push, Code Review can keep the earlier result (section: When a push keeps the earlier result) instead.
* **Click Re-run**: after a review fails or times out, [run the review again](/docs/en/code-review-troubleshooting) from the check run. You can also click **Re-run** after a push that kept the earlier result (section: When a push keeps the earlier result). **Re-run** works only on pull requests from a branch in the same repository.
* **Wait for the automatic retry**: a review whose session was interrupted is retried once automatically. The [check run's summary](/docs/en/code-review-troubleshooting) says when that's happening.

### Comment commands

Post one of these commands as a comment on the pull request:

| Command | What it does | When to use it |
| :- | :- | :- |
| `@claude review` | Starts a single review | You want one review now, such as on a pull request in a repository set to **Manual**, or another review right away in the other modes |
| `@claude review always` | Starts a review and subscribes the PR to push-triggered reviews going forward | You want subsequent pushes to start reviews, such as on a high-priority PR in a repository set to **Manual** |
| `@claude review once` | Same as `@claude review`: starts a single review without subscribing | The same cases as `@claude review` |
| `@claude review stop` | Ends the PR's subscription to push-triggered reviews, without starting a review or canceling one that's already running. Claude replies with a comment instead of a check run. | You subscribed a PR with `@claude review always` in a repository set to **Manual** or **Once after PR creation**, and no longer want each push to start a review |
| `@claude review off` or `@claude review pause` | Same as `@claude review stop` | The same cases as `@claude review stop` |

For any comment command to take effect, meet all of these conditions:

* Post it as a new top-level pull request comment, not an inline comment on a diff line and not the body of a review. Editing an earlier comment doesn't count.
* Put the whole command on one line at the start of the comment. Other text can follow it. If `always` or `stop` is misspelled or on a later line, Claude reads the comment as a plain `@claude review` and starts a single review. Capitalization doesn't matter.
* You need write, maintain, or admin permission on the repository. Claude checks this with GitHub for each person who comments, and comments from bots don't start reviews.
* The pull request must be open.

To confirm that Code Review accepted your review request, look for a **Claude Code Review** check run on the pull request with the title **Code review queued...**. The title changes to **Code review in progress...** when the review starts. If a review is already running on the pull request's latest commit, wait for that review to finish before you request another.

In a repository set to **After every push**, you keep getting reviews on pushes after you comment `@claude review stop`. To stop those reviews on one pull request, convert it to a draft (section: Review drafts and pull requests from forks). When you mark it ready for review again, a review starts.

> [!NOTE]
>
> Before a July 2026 update, `@claude review` subscribed the PR to push-triggered reviews. If you relied on that behavior, comment `@claude review always` instead.

### What a later review covers

A later review that starts on its own, such as after a push, focuses on what changed since the last review and posts fewer nits and pre-existing findings (section: Severity levels). To see whether it left findings out as a result, look in the review body for a sentence that counts them:

* **Findings on code that hasn't changed since the last review**: the sentence ends "outside the scope of this re-review and not posted"
* **Nits and pre-existing findings**: the sentence ends "found and not posted"

To get a review that reports these kinds of findings, comment `@claude review` (section: Comment commands). It covers the whole pull request again.

### Review drafts and pull requests from forks

Automatic reviews skip both of these, so request the review with a comment command:

* **Draft pull requests**: a comment command runs on a draft, so you can request a review before you mark the pull request ready. If you comment `@claude review always` on a draft, the subscription takes effect once you mark the pull request ready.
* **Pull requests from forks**: the conditions for comment commands still apply, and you need write access to the base repository

On a pull request from a fork, comment `@claude review` for each review, even after `@claude review always`.

### Use Code Review alongside the Claude Code GitHub Action

If the repository also runs the [Claude Code GitHub Action](/docs/en/github-actions) in interactive mode with its default `@claude` trigger phrase, you start the Action as well when you comment `@claude review`. To keep the two apart, set the Action's `trigger_phrase` input to a different phrase.

Also replace each `@claude` in your workflow's `if` condition with the new phrase, so that the Action starts on that phrase instead.

## Related resources

* [Troubleshoot Code Review](/docs/en/code-review-troubleshooting): a review that didn't start, failed, or was skipped for budget
* [Code Review](/docs/en/code-review): what the service is and how a review runs
* [Set up Code Review](/docs/en/code-review-setup): for Owners and Claude Ship admins, turn on Code Review and choose when reviews run and at what level
* [Customize Code Review](/docs/en/code-review-customize): change what Claude flags with `REVIEW.md` and `CLAUDE.md`
* [Code Review costs and usage](/docs/en/code-review-costs): how reviews are billed and where the spend limit is set
* [Review locally with `/code-review`](/docs/en/code-review-local): run a review of your branch from a Claude Code session


Source: https://code.claude.com/docs/en/code-review-costs

# Code Review costs and usage

> Estimate and cap what your organization spends on Claude Code Review: how reviews are billed through usage credits, what drives cost, and where to track usage.

[Code Review](/docs/en/code-review) has no flat per-review price. What you spend depends on the cost of each review and on how many reviews run:

* **Cost of each review**: scales with the [review level](/docs/en/code-review-setup), the size of the change, the complexity of the surrounding code, and how many candidate issues need verification
* **Number of reviews**: set by how often reviews run in each repository

## Pricing

Code Review is billed on token usage through [usage credits](https://support.claude.com/en/articles/12429409-extra-usage-for-paid-claude-plans), separately from your plan's included usage. Reviews are billed to your organization, not to the developer who opened the PR or requested the review. Costs appear on your Anthropic bill regardless of whether your organization uses Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry for other Claude Code features.

### How often reviews run

A repository you add from the admin page starts at **After every push**, which runs the most reviews. Each repository's [**Review runs** setting](/docs/en/code-review-setup) decides how many reviews a pull request gets:

* **Once after PR creation**: a review runs when the pull request is opened, reopened, or marked ready for review
* **After every push**: runs on each push, multiplying cost by the number of pushes
* **Manual (@claude review)**: no reviews on open or push

Comment commands, drafts, and pull requests from forks adjust those counts:

* **`@claude review always` in Once after PR creation or Manual mode**: [opts the PR into push-triggered reviews](/docs/en/code-review-pull-requests), so additional cost accrues per push after that comment
* **`@claude review always` in After every push mode**: pushes already trigger reviews, so the subscription doesn't change per-push cost
* **`@claude review`**: runs a single review without subscribing to future pushes
* **Drafts and pull requests from forks**: [automatic reviews skip both](/docs/en/code-review-pull-requests), so pushes to them don't add reviews

In a repository with a [Claude Approvals](/docs/en/approvals-setup) policy file, reviews can start that the **Review runs** setting wouldn't start, and [automatic ones can stop](/docs/en/approvals-policy).

To pay for fewer reviews where [PR Steward](/docs/en/pr-steward) pushes fixes, you can [skip Code Review on its pushes](/docs/en/pr-steward-setup).

## Estimate your spend

Before a wide rollout, run a small pilot to estimate monthly spend from your own pull requests.

1. Set a monthly spend limit (section: Limit your spend) for the pilot.
2. Turn on Code Review for a few representative repositories with **Review runs** set to **Once after PR creation** or **Manual (@claude review)**.
3. After several reviews have run, go to [claude.ai/analytics/code-review](https://claude.ai/analytics/code-review) and select the week or month when most of the pilot's reviews ran. In the **Repository breakdown** (section: View usage) table, read each repository's **Avg \$/run** value, the estimated average cost, before credits, of the reviews that Claude posted.
4. Multiply that average by the number of pull requests the repository opens in a month. For **After every push**, multiply again by the typical number of pushes per pull request.

A repository's average moves with the size of its pull requests and with the review level you choose.

## Limit your spend

Code Review has no monthly spend limit of its own, including on a trial of your plan, until one is set. To set a monthly spend limit for Code Review, go to [claude.ai/admin-settings/usage](https://claude.ai/admin-settings/usage) and configure the limit for the Claude Code Review service. The limit applies to the whole organization.

Code Review skips reviews when any of these runs out:

* **Code Review spend limit**: the monthly limit you set for the Claude Code Review service. It resets at the start of the next billing period, and reviews resume sooner if you raise it.
* **Organization spend limit**: your organization's overall monthly spend limit for usage credits. Raise it on the same page.
* **Usage credits balance**: your organization's balance of usage credits. Add credits on the same page.

Code Review also skips reviews once what's left is less than the expected cost of one review. In these cases, developers see a [comment on the PR](/docs/en/code-review-troubleshooting).

To monitor spend, use the analytics dashboard (section: View usage).

### Set a monthly spend limit for a repository

An Owner can set a monthly spend limit for a repository. Code Review and [PR Steward](/docs/en/pr-steward) have separate limits, and you can set either or both. Your organization's other limits still apply. Amounts are in US dollars at list price, before discounts, and spend resets on the first of each month (UTC).

Set a repository's limit in its **Edit** dialog:

1. In [**Organization settings > Claude Ship**](https://claude.ai/admin-settings/claude-ship#code-review), click **Edit** beside the repository.
2. In the **Monthly spend limit** row, click **Add limit** or **Change**.
3. Enter an amount in the **Code review** or **Steward** field.
4. Click **Save**.

To set one default limit for all your repositories, use the **Monthly spend limit per repository** row under the **Repositories** table. Each repository gets the full amount. If you also set a limit on a specific repository, that limit overrides the default.

To remove a repository's limit, clear its field and click **Save**. The default limit then applies, if you set one.

Code Review and PR Steward handle their limits differently:

* **Code Review**: [skips paid reviews](/docs/en/code-review-troubleshooting) once too little is left for one
* **PR Steward**: [pauses or stops, and can spend past the limit first](/docs/en/pr-steward-setup)

## View usage

Go to [claude.ai/analytics/code-review](https://claude.ai/analytics/code-review) to see Code Review activity across your organization.

| Section | What it shows |
| :- | :- |
| PRs reviewed by Code Review | Daily count of pull requests reviewed over the selected time range |
| Code Review cost | Code Review spend so far this month |
| Code Review feedback | Count of review comments that were auto-resolved because a developer addressed the issue |
| Code Review findings | Daily count of [findings by severity level](/docs/en/code-review-pull-requests), from reviews Claude posted over the selected time range |
| Repository breakdown | Per-repo counts of PRs reviewed, comments resolved, and review runs, with estimated cost and a per-PR view |

The Code Review cost card shows an amount only when the current month is selected. Cost figures in analytics can differ from your invoice. Repository breakdown costs are estimated at list price, before any discounts or credits, and cover only reviews that Claude posted on a pull request. For invoice-accurate spend, refer to your Anthropic bill.

## Related resources

* [Set up Code Review](/docs/en/code-review-setup): where to choose the review level and when reviews run in each repository
* [Read and request reviews on a pull request](/docs/en/code-review-pull-requests): the comment commands, pull requests from forks, and the budget message developers see when a review is skipped
* [Code Review](/docs/en/code-review): what a review checks and what it posts
* [Manage costs effectively](/docs/en/costs): spend controls and usage tracking for the rest of Claude Code


Source: https://code.claude.com/docs/en/code-review-troubleshooting

# Troubleshoot Code Review

> Fix a Code Review that didn't start, failed, or was skipped for budget, find missing findings, and resolve setup and `REVIEW.md` problems.

To troubleshoot [Code Review](/docs/en/code-review) on a pull request, start with the **Claude Code Review** check run. Its title says how far the review got.

## Check how far the review got

The following table shows what common titles of the **Claude Code Review** check run on your pull request mean, and what to do:

| Check run title | What it means | What to do |
| :- | :- | :- |
| **Code review queued...** or **Code review in progress...** | The review is waiting to start or running | Wait for the title to change |
| **Code review found no issues** | The review finished and posted no findings | If the pull request had an earlier review, look in the review body for a count of [findings the review omitted](/docs/en/code-review-pull-requests) |
| A title that says issues were found | The review finished with findings | If you don't see them on the diff, see Find issues that aren't showing as inline comments |
| **Code review skipped — no new changes** | Code Review kept the result of an earlier review after your latest push | To get a review anyway, comment `@claude review` |
| **Code review skipped: PR Steward's own push** | The push wasn't reviewed, because your organization chose to [skip Code Review on PR Steward's pushes](/docs/en/pr-steward-setup) | To get a review anyway, comment `@claude review` |
| **Code review not repeated — earlier findings still open** | Code Review kept the result of an earlier review after your latest push, and Important findings from that review are still open | Push a fix, or to get a review anyway, comment `@claude review`. See [When a push keeps the earlier result](/docs/en/code-review-pull-requests) |
| **Code review failed** or **Code review timed out** | The review didn't finish | To run it again, see Retrigger a failed or timed-out review |
| **Code review not run: no policy rule uses it** | An automatic review didn't run, because of the repository's Claude Approvals policy | See Code review not run: no policy rule uses it |
| **Code review declined** | The review didn't run | Read the check run's summary. If it names a budget or a spend limit, see Review didn't run and the PR shows a budget message |
| No check run | No review started | Comment `@claude review`. If no check run appears after that, see A comment command didn't start a review |

## A review didn't start

Use these cases when no **Claude Code Review** check run appears, or when Claude posts a comment saying the review was skipped. One case covers a check run whose title says that no review ran.

### A comment command didn't start a review

After you comment `@claude review`, look for a **Claude Code Review** check run titled **Code review queued...** or **Code review in progress...** on the pull request. An 👀 reaction on your comment doesn't confirm a review is coming. If no check run appears, look for each of these causes:

* **Code Review isn't on for this repository**: ask an Owner or [Claude Ship admin](/docs/en/claude-ship) to [add the repository](/docs/en/code-review-setup). If a [Claude Approvals](/docs/en/approvals) policy reads Claude's review, a new comment with only `@claude review` can still start one.
* **The comment doesn't meet a condition**: if you put the command in an inline comment, a review body, or an edit, post it again at the start of a new top-level comment. For the other requirements, see the [conditions for comment commands](/docs/en/code-review-pull-requests).
* **You don't have write access**: you need write, maintain, or admin permission on the repository. On a pull request from a fork, the permission that counts is on the base repository. Unless the pull request is yours, Claude can reply with a [tip](/docs/en/code-review-setup): "No review was started: manual reviews can only be requested by someone with write access to this repository." Ask someone with write access to comment instead.
* **The budget ran out**: Claude posts a comment that begins with "⚠️ Code review skipped". See Review didn't run and the PR shows a budget message.

### Code review not run: no policy rule uses it

This title on the **Claude Code Review** check means that the repository has a [Claude Approvals](/docs/en/approvals) policy file, and the policy asks for no review on this pull request. To get a review anyway, comment `@claude review` on the pull request. To bring automatic reviews back, [name Code Review in a rule that has a `verdict` and matches the changed files](/docs/en/approvals-policy).

### Review didn't run and the PR shows a budget message

When your organization's budget can't cover a review, Code Review skips the review and Claude posts a comment on the pull request that begins with "⚠️ Code review skipped". In some of these cases a check run titled **Code review declined** also appears.

The comment's wording tells you why the review was skipped:

* **"has reached its monthly code review spending cap"**: the [monthly spend limit for Code Review](/docs/en/code-review-costs) was reached. Reviews resume at the start of the next billing period. To get them sooner, ask an Owner to raise the limit.
* **"monthly spend limit for this repository is used up"**: the [repository's monthly spend limit](/docs/en/code-review-costs) has too little left for another review. Ask an Owner to raise it, or wait for spend to reset on the first of the month (UTC).
* **"has no extra usage available to pay for this review"**: your organization's [usage credits](https://support.claude.com/en/articles/12429409-extra-usage-for-paid-claude-plans) balance is empty, or its overall monthly spend limit was reached. Ask an Owner to [add usage credits or raise that limit](/docs/en/code-review-costs).
* **"is too low to start another review"**: what's left of the budget or balance is less than the expected cost of one review. Ask an Owner to [raise the limit or add usage credits](/docs/en/code-review-costs).

After the budget is restored, comment `@claude review` on the pull request to get the review that was skipped. The [conditions for comment commands](/docs/en/code-review-pull-requests) apply, so the commenter needs write access.

## Retrigger a failed or timed-out review

If the check run's summary says "The review session was interrupted before it could finish. A new review of this commit has been queued automatically.", wait for the new review.

Otherwise, when the check run's title is **Code review failed** or **Code review timed out**, run the review again with a comment or a re-run:

* **Comment `@claude review`**: post it as a top-level comment on the pull request.
* **Click Re-run**: if the pull request isn't [from a fork](/docs/en/code-review-pull-requests), click **Re-run** on the **Claude Code Review** check in GitHub's **Checks** tab.

## Find issues that aren't showing as inline comments

If the check run title says issues were found but you don't see inline review comments on the diff, look in these other locations where findings are surfaced:

* **Check run table**: open the **Checks** tab and select **Claude Code Review**. The severity table lists findings with their file, line, and summary, including findings whose inline comment GitHub rejected.
* **Files changed annotations**: open the **Files changed** tab on the PR. A finding that has a line but wasn't posted as an inline comment appears there as an annotation on the lines concerned.
* **Whole-file comments**: open the **Conversation** tab on the PR and look for a comment from Claude on a whole file
* **Review body**: in the **Conversation** tab, look for an **Additional findings** heading in Claude's review

## The check run mentions REVIEW\.md

These are four of the messages a check run can carry about `REVIEW.md`:

* **"This review applied the repository's review instructions (REVIEW\.md) from its default branch, which is not protected against direct pushes."**: the review read the root file only. See [Which branch REVIEW.md is read from](/docs/en/code-review-customize) for what protecting the branch changes.
* **"were not applied to this review: branch protection could not be confirmed"**: the review skipped every `REVIEW.md`.
* **"they link to a file this pull request modifies, or carry more links than the review checks"**: the review skipped the root `REVIEW.md`, or the number of subdirectory `REVIEW.md` files the message gives. Check the skipped file for each cause. For the root `REVIEW.md`, check the [files it includes](/docs/en/code-review-customize) too:
  * **Too many links**: it carries more than 64 Markdown links. Cut links to [64 or fewer](/docs/en/code-review-customize).
  * **A link the review can't parse**: it has a malformed Markdown link. Fix or remove the link.
  * **A link to a changed file**: it links to a file or folder this pull request changes, and the review couldn't leave out only the lines with that link. Write the rule in `REVIEW.md` itself.
* **"include line(s) in the root REVIEW\.md were skipped on this review"**: your root `REVIEW.md` applied, but the files those lines name didn't. Check the lists under [Include other files in REVIEW.md](/docs/en/code-review-customize) and, for a skill, under [Include a skill file](/docs/en/code-review-customize).

## Setup problems

These cases come up for an Owner or Claude Ship admin while [setting up Code Review](/docs/en/code-review-setup).

### A repository isn't listed in Add a repository

Search for the repository by name first, because the dialog loads only part of a long list. The dialog lists a repository only if the Claude GitHub App can access it. Click **Install GitHub App** and give the app access to the repository. When no repositories are listed, **Install GitHub App** is a button in the dialog. Otherwise, it's at the bottom of the dialog's GitHub organization filter menu.

### No check run appears on the test pull request

In [**Organization settings > Claude Ship**](https://claude.ai/admin-settings/claude-ship#code-review), confirm that the switch under **Review** is on and that the repository is listed under **Repositories**. Also confirm that the Claude GitHub App has access to it. In a repository with automatic reviews, mark a draft pull request ready for review. In a repository set to **Manual (@claude review)**, comment `@claude review` to start the first review.

## Related resources

* [Read and request reviews on a pull request](/docs/en/code-review-pull-requests): what the findings and the check run mean, and the comment commands
* [Set up Code Review](/docs/en/code-review-setup): for Owners and Claude Ship admins, turn on Code Review and manage repositories
* [Code Review costs and usage](/docs/en/code-review-costs): the spend limits behind a budget message
* [Customize Code Review](/docs/en/code-review-customize): which copy of `REVIEW.md` a review reads


Source: https://code.claude.com/docs/en/pr-steward

# PR Steward

> Let PR Steward push fixes to your GitHub pull requests for failing checks, merge conflicts, and review feedback

PR Steward is an agent that works on your team's open GitHub pull requests. It pushes commits to address review feedback, and attempts to fix failing checks and resolve merge conflicts. With it on, you can open a pull request and start your next change while PR Steward works on the failing checks, conflicts, and review comments that follow. It's in public beta on Team and Enterprise plans.

> [!TIP]
>
> To turn on PR Steward, follow [Set up PR Steward](/docs/en/pr-steward-setup), which requires an Owner role or the [Claude Ship Admin permission](/docs/en/claude-ship) in your Claude organization.

PR Steward picks up a problem on GitHub, works on it in a cloud session, and reports back on the pull request:

To stop PR Steward on a pull request, remove the `claude-pr-steward-watching` label or [comment `@claude stop`](/docs/en/pr-steward-pull-requests).

Steward is designed not to approve or merge pull requests. Use branch protection to require the approvals you want before anything merges. See [Limits on approvals and merges](/docs/en/pr-steward-security).

## What PR Steward does on a pull request

While PR Steward watches a pull request, it pushes commits and replies to comments without asking first, and the pull request has the `claude-pr-steward-watching` label. See [what PR Steward adds to a pull request](/docs/en/pr-steward-pull-requests).

### When PR Steward starts

In a repository where PR Steward is set to **On**, it starts when you open a pull request, reopen one, or mark a draft as ready for review. It also starts at the next push to an open pull request that it hasn't started on before. On a bot's pull request, it starts automatically only [after a check fails](/docs/en/pr-steward-setup).

PR Steward skips drafts, pull requests from forks, and pull requests opened by someone without write access to the repository. It skips a bot's pull requests unless the repository is on github.com, is set to **On**, and [lists the bot](/docs/en/pr-steward-setup). An Owner or Claude Ship admin can [change the repository's setting](/docs/en/pr-steward-setup) so that PR Steward includes drafts, or normally starts only when someone asks it to.

### What PR Steward fixes

PR Steward works on failing checks, merge conflicts, review feedback, and the Claude Approvals check:

* **A failing check**: attempts a fix when the cause is in code that the pull request touches
* **A merge conflict**: attempts to merge the base branch in and resolve the conflicts
* **A person's review comment**: attempts small, specific changes and replies to the comment. Can reply without pushing when the request is large or about the design
* **A review bot's finding**: works on the findings that [Code Review](/docs/en/code-review) marks **Important**. For other bots, works on lint findings and bugs
* **The [Claude Approvals](/docs/en/approvals) check**: where the check waits for something that a commit can fix, such as open Code Review findings, works on that. Where the check waits for people's approvals, leaves it. After PR Steward pushes, the check can [ask for approvals again](/docs/en/approvals-policy)

### Stop or limit PR Steward

To stop PR Steward on one pull request, remove the `claude-pr-steward-watching` label or [comment `@claude stop`](/docs/en/pr-steward-pull-requests). To turn off or limit PR Steward on the pull requests that you open later, go to [**PR Steward**](https://claude.ai/settings/claude-code#pr-steward) in **Settings > Code** on claude.ai.

## Decide whether PR Steward fits your team

PR Steward is one of the [Claude Ship](/docs/en/claude-ship) agents, alongside Code Review and Claude Approvals. Before you turn it on, compare it with auto-fix and `/steward`, check that your organization qualifies, and see how it's billed.

### How PR Steward differs from auto-fix and /steward

[Auto-fix](/docs/en/claude-code-on-the-web) and the [`/steward` command](/docs/en/ship-command) also work on failing checks and review comments. They run in your own sessions, and they act as you and count against your own usage. PR Steward acts as the [Claude GitHub App](https://github.com/apps/claude) and bills your organization.

If you ask to auto-fix a pull request that PR Steward is watching, the request fails. See [Auto-fix is unavailable](/docs/en/pr-steward-troubleshooting).

### Availability

PR Steward works with repositories on github.com or a connected [GitHub Enterprise Server](/docs/en/github-enterprise-server) instance on port 443. You need a Claude organization on a [Team or Enterprise plan](/docs/en/feature-availability).

PR Steward isn't available to organizations with [Zero Data Retention](/docs/en/zero-data-retention) enabled, the [HIPAA configuration](/docs/en/hipaa-setup) applied, or customer-managed encryption keys.

### What PR Steward costs

PR Steward's usage is billed by tokens to your organization's [usage credits](https://support.claude.com/en/articles/12429409-extra-usage-for-paid-claude-plans). It has no spend limit of its own until you [set one](/docs/en/pr-steward-setup), which takes an Owner role.

## Next steps

* [Set up PR Steward](/docs/en/pr-steward-setup)
* [Work with PR Steward](/docs/en/pr-steward-pull-requests) on your pull requests
* [What PR Steward can access](/docs/en/pr-steward-security)
* [Troubleshoot PR Steward](/docs/en/pr-steward-troubleshooting)


Source: https://code.claude.com/docs/en/pr-steward-setup

# Set up PR Steward

> Turn on PR Steward for your Claude organization: require reviews, add a repository, set spend limits, and choose when it starts and for which authors

To set up [PR Steward](/docs/en/pr-steward), turn it on for your Claude organization and then for each repository. You need an [Owner role](/docs/en/server-managed-settings) or the [Claude Ship Admin permission](/docs/en/claude-ship).

Once it's on in a repository, PR Steward pushes commits to pull requests there to address review feedback, and attempts to fix failing checks and resolve merge conflicts. It starts by itself or when someone asks for it, as you choose for each repository (section: Choose when PR Steward starts in each repository).

## Prerequisites

Check that your organization [qualifies for PR Steward](/docs/en/pr-steward).

In your Claude organization, which you manage at [claude.ai](https://claude.ai/admin-settings), you need:

* An [Owner role](/docs/en/server-managed-settings) or the [Claude Ship Admin permission](/docs/en/claude-ship)
* [Usage credits](https://support.claude.com/en/articles/12429409-extra-usage-for-paid-claude-plans), which pay for PR Steward's work
* The GitHub connector, turned on at [**Organization settings > Connectors**](https://claude.ai/admin-settings/connectors). With it on, people in your organization can [connect their GitHub accounts](/docs/en/web-quickstart) to Claude

If you have only the Claude Ship Admin permission, ask an Owner to add usage credits and turn on the GitHub connector before you start. During setup, ask that Owner to set the monthly spend limit and to choose a build environment if PR Steward needs one.

On GitHub, you need this access, or someone who has it:

* Owner of the GitHub organization, to install the [Claude GitHub App](https://github.com/apps/claude) and [link it to your Claude organization](/docs/en/admin-setup)
* Admin of the repository, to add branch rules. A private repository also needs a [paid GitHub plan](https://docs.github.com/en/get-started/learning-about-github/githubs-plans)
* Push access to each repository that you add, from the GitHub account that you connect to Claude

## Require reviews with branch rules

Add these rules in GitHub before you turn on PR Steward.

**1. Require an approval**

Add a ruleset rule on the default branch that requires a pull request with at least one approval.

**2. Require a new approval after a push**

In that rule, dismiss stale approvals when new commits are pushed, or require approval of the most recent push.

**3. Check the ruleset's bypass list**

Keep the Claude GitHub App off the ruleset's bypass list. On GitHub Enterprise Server, that's [the app that your organization created](/docs/en/github-enterprise-server). If PR Steward runs in a self-hosted environment (section: Run PR Steward in a self-hosted environment), keep the runner's git identity off it.

**4. Protect other branches**

Add rules to any other branch that you want to protect from PR Steward's pushes. Block force pushes on the branches whose history you want to keep.

> [!NOTE]
>
> Where a [Claude Approvals policy lets Claude approve](/docs/en/approvals-github-rules), Claude's review can count as the approval in step 1. An approval from a session in a self-hosted environment (section: Run PR Steward in a self-hosted environment) can count as well.

## Turn on PR Steward and add repositories

Start on [**Organization settings > Claude Ship**](https://claude.ai/admin-settings/claude-ship).

The **Repositories** table on that page lists each repository with its **Steward** setting:

> [!WARNING]
>
> Adding a repository can start [Code Review](/docs/en/code-review-setup) there, which is billed.
>
> * **No repository is listed yet**: a dialog asks what Claude does on the repositories that you add, and **Code review** is selected by default. If you select **Steward** in the dialog, PR Steward turns on for the organization and those repositories before you've set a spend limit.
> * **Others are already listed**: no dialog opens, and the new one is set up for review at every push by default.
>
> To change that, [set when reviews run](/docs/en/code-review-setup) or [turn off Code Review](/docs/en/code-review-setup) for the repository.

**1. Add a repository**

If the repository is already listed under **Repositories**, skip this step. Otherwise, click **Add**, connect your GitHub account if asked, and select the repository. If a dialog then asks what Claude does on it, click **Not now**, which keeps the repository listed.

**2. Set which authors PR Steward works for**

Under the **Steward** switch, use **Runs for** to set whose pull requests PR Steward works on. Select **All eligible authors**, or select **Listed users only** to pilot with a few people, and enter their GitHub usernames.

If your repositories are on a GitHub Enterprise Server instance, enter the username that each person has on that instance. If a person also opens pull requests in your github.com repositories, enter both of their usernames.

**3. Turn on PR Steward for the organization**

Click the **Steward** switch, then click **Turn on**.

**4. Set PR Steward's monthly limit**

If you have only the Claude Ship Admin permission, ask an Owner to complete this step before you continue.

Go to [**Organization settings > Usage**](https://claude.ai/admin-settings/usage). Under **Services**, set the limit in the **PR Steward** row. PR Steward has no spend limit of its own until you set one.

**5. Turn on PR Steward for the repository**

On the **Claude Ship** page, click **Edit** beside the repository. Set **Steward** to **Manual (@claude steward)** (section: Choose when PR Steward starts in each repository). Click **Change** beside **Steward spend cap** and enter the cap, in US dollars. See how the cap works.

**6. Test PR Steward**

Open a pull request from an account that has write access and that **Runs for** covers. Comment `@claude steward`. The `claude-pr-steward-watching` label appears. Unless you [muted PR Steward](/docs/en/pr-steward-pull-requests), a comment headed **Claude PR Steward** appears too.

If the label doesn't appear, see [Troubleshoot PR Steward](/docs/en/pr-steward-troubleshooting).

## Roll out PR Steward to more pull requests

When PR Steward's fixes match what your reviewers would do, set the repository to **On**. For each repository that you add later, require reviews (section: Require reviews with branch rules) there first. Then repeat these steps from Turn on PR Steward and add repositories: add the repository, turn on PR Steward for it, and test PR Steward. You can turn on PR Steward in up to 256 repositories.

### Choose when PR Steward starts in each repository

On the **Claude Ship** page, click **Edit** beside a repository and open the **Steward** menu:

Select when you want PR Steward to start:

| Option | When PR Steward starts |
| :- | :- |
| **Manual (@claude steward)** | When a person with write access comments `@claude steward` or adds the `claude-pr-steward-watching` label |
| **On** | When an [eligible pull request](/docs/en/pr-steward) is opened, reopened, or marked ready for review. Also at the next push to an open one that it hasn't started on before. On a listed bot's pull request, only after a check fails (section: When PR Steward starts on pull requests from bots) or when someone asks |
| **On (including drafts)** | The same as **On**, and on draft pull requests |
| **Off** | PR Steward doesn't start in the repository |

In a **Manual** repository, a comment or the label can start PR Steward on [a draft](/docs/en/pr-steward-pull-requests). It doesn't start PR Steward on the other pull requests that [PR Steward skips](/docs/en/pr-steward).

If a developer selects [**Act on its own**](/docs/en/pr-steward-pull-requests), PR Steward also starts on their pull requests in a **Manual** repository.

### Limit which authors PR Steward works for

To skip an author, add their GitHub username to **Excluded users**, under the **Steward** switch.

## Run PR Steward on pull requests from bots

PR Steward can work on pull requests that another service's bot opens, such as dependency updates from `renovate[bot]` or `dependabot[bot]`. When a check fails on one of those pull requests, PR Steward can start by itself and attempt a fix. The repository has to be on github.com and list the bot in its `.claude/skills/steward/SKILL.md` file.

Before you list a bot, add branch rules (section: Require reviews with branch rules), then turn on PR Steward and add the repository (section: Turn on PR Steward and add repositories).

### Decide which bots to trust and limit what PR Steward can reach

List a bot only if you trust its pull requests as much as those of a teammate with write access. For example, omit a bot whose pull requests carry outside contributors' commits, such as a mirror or import bot.

To reproduce a failing check, PR Steward checks out the pull request's branch and can run the repository's installs, builds, and tests. The updated dependency's code then runs [where PR Steward runs](/docs/en/pr-steward-security). A failed check from a dependency scanner or another tool that blocks packages can start PR Steward too, so PR Steward might install a version that your CI refused.

Before you list a bot, check when a fix can merge before a person reads it (section: Pull requests from bots with auto-merge on), and what a [PR Steward session](/docs/en/pr-steward-security) can reach:

* **Branches**: a session can push to [any branch in the repository that GitHub lets the Claude GitHub App push to](/docs/en/pr-steward-security). Add branch rules (section: Require reviews with branch rules) to the default branch and your release branches. Keep the app off their bypass lists, along with the git identity of any self-hosted environment's runner (section: Run PR Steward in a self-hosted environment)
* **Workflow files**: check whether your installation of the app [grants write on workflows](/docs/en/pr-steward-security), which lets PR Steward push changes to them. With that permission, a session can push a workflow file to a new branch, and GitHub Actions can run it there with your Actions secrets. Branch rules on the default branch and release branches don't apply to that branch
* **Environment and credentials**: limit PR Steward's environment (section: Choose the environment PR Steward runs in) and credentials (section: Give PR Steward credentials from a Claude Tag bundle) to what it needs to build and test your code. An environment's [setup script](/docs/en/cloud-environments) can run on the pull request's branch before Claude Code launches. If it installs the repository's dependencies, the updated dependency's code can run before PR Steward starts work

### Check the GitHub Actions workflows that PR Steward triggers

PR Steward's pushes and the [labels](/docs/en/pr-steward-pull-requests) that it adds and removes can trigger your GitHub Actions workflows. Those workflows can then run the updated dependency.

Before you list Dependabot, check your Actions secrets and `GITHUB_TOKEN` permissions, because a workflow gets different access when PR Steward triggers it than when Dependabot does:

* **Dependabot triggers the run, or someone re-runs that run**: for most events, GitHub gives it a `GITHUB_TOKEN` that's read-only by default, and [Dependabot secrets in place of Actions secrets](https://docs.github.com/en/code-security/reference/supply-chain-security/troubleshoot-dependabot/dependabot-on-actions)
* **PR Steward's push or one of its labels triggers the run**: the run gets the same `GITHUB_TOKEN` permissions and Actions secrets as a run that a teammate triggers

If you skip a job for any listed bot with a condition on `github.actor`, such as `github.actor != 'dependabot[bot]'`, that job can run when PR Steward triggers the workflow. Check what that job can reach.

### Turn on PR Steward for a bot

A repository can list up to 20 bots, which are other services' accounts whose logins end in `[bot]`. Omit `claude[bot]`, because PR Steward rejects the whole list if it includes that account. Steps 2 and 3 require the [Owner](/docs/en/server-managed-settings) role or the [Claude Ship Admin permission](/docs/en/claude-ship).

To turn on PR Steward for a bot, list the bot, check your organization's settings, and test the result:

**1. List the bot in .claude/skills/steward/SKILL.md**

On the default branch, create `.claude/skills/steward/SKILL.md` if the repository has none, and add a `steward:` block to its front matter.

This example lists `renovate[bot]` and sets a spending limit (section: Spending limit for pull requests from bots):

```markdown theme={null}
---
name: steward
description: House rules for PR Steward in this repository
user-invocable: false
disable-model-invocation: true
steward:
  bot_authors: ["bot:renovate"]
  max_usd_per_pr: 10
---
```

The front matter has to start on the file's first line. Write each bot as `bot:` and its login without `[bot]`. If the file [already has front matter](/docs/en/pr-steward-pull-requests), add only the `steward:` block.

**2. Set Steward to On for the repository**

Go to [**Organization settings > Claude Ship**](https://claude.ai/admin-settings/claude-ship) and click **Edit** beside the repository. To let PR Steward start on the bot's pull requests, by itself or when someone asks, set **Steward** to **On** or **On (including drafts)**. With either option, PR Steward also starts by itself on people's [eligible pull requests](/docs/en/pr-steward).

**3. Check which authors PR Steward works for**

Close the **Edit** dialog. On the **Claude Ship** page, under the **Steward** switch, look at the **Runs for** setting. If it's **Listed users only**, add the bot's login, such as `renovate[bot]`, to the listed users.

**4. Test PR Steward on one of the bot's pull requests**

If the repository had no `steward:` block until now, wait up to an hour after it reaches the default branch. Then, from an account with write access, comment `@claude steward` on an open pull request from the bot that isn't a draft and has auto-merge off. The `claude-pr-steward-watching` label and a comment headed **Claude PR Steward** appear.

If the `claude-pr-steward-watching` label doesn't appear, see [PR Steward didn't start on a pull request from a bot](/docs/en/pr-steward-troubleshooting).

### When PR Steward starts on pull requests from bots

On a listed bot's pull request, PR Steward starts by itself once a check fails or times out on the latest commit. The check has to fail or time out within 24 hours after the pull request is opened, reopened, marked ready for review, or pushed to.

PR Steward doesn't start by itself on some pull requests from a listed bot, for example:

* **A pull request that was already open when you turned on PR Steward for the bot**: PR Steward can start after the bot's next push. To start it sooner, comment `@claude steward`
* **A draft**: unless **Steward** is set to **On (including drafts)**, mark it ready for review. If its checks have already failed, also comment `@claude steward`
* **A pull request from `github-actions[bot]`**: comment `@claude steward`
* **A pull request with auto-merge on**: see Pull requests from bots with auto-merge on

For other causes, see [PR Steward didn't start on a pull request from a bot](/docs/en/pr-steward-troubleshooting).

### Spending limit for pull requests from bots

Each pull request from a listed bot has its own spending limit, which covers all of PR Steward's sessions on it. The limit is \$10 unless you set the `max_usd_per_pr` key, which takes a number from 5 to 50. A change to the key can take up to five minutes to apply, and reaches a pull request the next time PR Steward starts on it.

At the limit, PR Steward stops on that pull request and says so in a comment. Spend can pass the limit before it stops. A person with write access can start it again, with the full limit.

These costs and limits apply as well:

* **The repository's spend cap and your organization's limits**: see Set PR Steward's spend limits. Each session starts with the spend cap or what's left of the pull request's limit, whichever is lower
* **Code Review**: where [reviews run after every push](/docs/en/code-review-setup), a push from PR Steward can start a review, which has [its own cost](/docs/en/code-review-costs)

### Pull requests from bots with auto-merge on

PR Steward doesn't start by itself on a listed bot's pull request that has GitHub's auto-merge on, because GitHub could merge the fix before anyone reads it. A person with write access can start it there with `@claude steward`.

To let PR Steward start by itself when auto-merge is on, add `allow_auto_merge: true` under `steward:` in `.claude/skills/steward/SKILL.md` on the default branch. If PR Steward skipped a pull request before you added the key, have the bot push to it again.

> [!WARNING]
>
> A fix from PR Steward can merge before any person reads it, for example:
>
> * You set `allow_auto_merge: true`
> * A person starts PR Steward on a pull request that has auto-merge on
> * Auto-merge is turned on after PR Steward starts
> * The bot merges its own pull requests
>
> Your branch rules (section: Require reviews with branch rules) decide whether the fix needs a review first.

### Stop PR Steward on pull requests from bots

To stop PR Steward from starting on a bot's pull requests, remove the bot from the `bot_authors` list in `.claude/skills/steward/SKILL.md` on the default branch. The change can take up to five minutes to apply.

PR Steward keeps working on pull requests that already have the `claude-pr-steward-watching` label. To stop it on one of those pull requests, remove the label or [comment `@claude stop`](/docs/en/pr-steward-pull-requests).

## Control what PR Steward spends

Billing [continues while usage credits are turned off](/docs/en/claude-ship).

### See what PR Steward spent

To see a repository's estimated spend on PR Steward, open its **Edit** dialog. For your organization's estimated total over the last 30 days, go to [claude.ai/analytics/pr-steward](https://claude.ai/analytics/pr-steward).

### Set PR Steward's spend limits

Change the monthly limit in [**Organization settings > Usage**](https://claude.ai/admin-settings/usage), under **Services**, in the **PR Steward** row. The row appears after you first turn on PR Steward. Change a repository's spend cap or its [monthly spend limit](/docs/en/code-review-costs) in the repository's **Edit** dialog. When PR Steward reaches a limit, look for its comment on the pull request:

* **Its monthly limit, or your organization's usage-credit limit**: PR Steward pauses. It picks up again at the next push or comment once usage credits can pay again
* **A repository's monthly spend limit**: PR Steward pauses on each pull request after a quiet period there. Until then it keeps working, including on new pushes and comments. In a self-hosted environment (section: Run PR Steward in a self-hosted environment), PR Steward stops instead, and a person with write access has to start it again. In both cases, spend can pass the limit first
* **The spend cap**: PR Steward stops on that pull request. Spend can pass the cap before it stops. A person with write access can start it again, with the full cap. When PR Steward works on a pull request for more than about a week, it can start a new [cloud session](/docs/en/claude-code-on-the-web), and the full cap then applies again
* **The limit for a bot's pull request**: see Spending limit for pull requests from bots

At a repository's monthly spend limit, PR Steward doesn't start on more pull requests there. After you raise the limit or the month's spend resets, a paused PR Steward picks up again at the next push or comment. Work that [promotional credits](/docs/en/claude-ship) cover continues past that limit.

With no usage credits left to spend, PR Steward doesn't start, and the **Claude Ship** page shows **Steward cannot start on pull requests**. Add usage credits or raise the limit on the **Usage** page.

## Skip Code Review on PR Steward's pushes

To pay for fewer reviews, you can have [Code Review](/docs/en/code-review) skip PR Steward's pushes with the **Skip reviews of Steward's own pushes** switch. By default, each of those pushes can start a [billed review](/docs/en/code-review-costs).

> [!WARNING]
>
> If you skip these reviews, PR Steward's commits can merge unreviewed, because a required **Claude Code Review** check still passes. Before you skip them, require an approval after each push with branch rules (section: Require reviews with branch rules). If you use [Claude Approvals](/docs/en/approvals), also check [whether your policy allows merges without human review](/docs/en/approvals-github-rules).

With Code Review and PR Steward both on, go to [**Organization settings > Claude Ship**](https://claude.ai/admin-settings/claude-ship) and turn on the **Skip reviews of Steward's own pushes** switch in either place:

* **For the organization**: find it under the **Steward** switch.
* **For one repository**: click **Edit** beside the repository. Your choice for the repository overrides the organization's setting.

When Code Review skips one of PR Steward's pushes, the check run's title is **Code review skipped: PR Steward's own push**. To review the skipped commits, comment [`@claude review`](/docs/en/code-review-pull-requests).

### Reviews that can still run after PR Steward pushes

With the **Skip reviews of Steward's own pushes** switch on, a push from PR Steward can still start a billed review, for example:

* **A review is in progress**: PR Steward pushes while a review of the pull request is queued or running
* **Someone else's commit is unreviewed**: PR Steward pushes on top of a commit that someone else pushed and that Code Review hasn't finished reviewing

### Claude Approvals after Code Review skips PR Steward's push

If a condition in your Claude Approvals policy uses Code Review's result, Approvals can respond to a skipped review in several ways, for example:

* Count an earlier review's result, such as one that your policy's [`reuse`](/docs/en/approvals-policy) key keeps. The **Claude Approvals** check can then pass on commits that Code Review skipped.
* Start a billed review itself.
* Fail the **Claude Approvals** check. To give the policy a new result, comment `@claude review`.

## Set up PR Steward's build environment

Choose an environment for PR Steward when it needs more to build and test your code.

### Choose the environment PR Steward runs in

To add a setup script, environment variables, or different network access, use an [organization-shared environment](/docs/en/cloud-environments). On the **Claude Ship** page, select a **Default environment** under **Where it runs**. To override it for one repository, click **Change** beside **Environment** in the **Edit** dialog.

With neither set, PR Steward can use your organization's [default environment](/docs/en/cloud-environments). If that default is self-hosted (section: Run PR Steward in a self-hosted environment), select it or another environment for PR Steward under **Where it runs**. Until you do, pull requests can get a [comment that PR Steward hasn't started](/docs/en/pr-steward-troubleshooting). If your organization has no default, PR Steward runs in an Anthropic-hosted environment with no setup script and no environment variables.

### Run PR Steward in a self-hosted environment

For the environment that PR Steward runs in, you can select a [self-hosted environment](/docs/en/self-hosted-environments). Its runners need Claude Code v2.1.317 or later.

> [!NOTE]
>
> From [February 16, 2027](/docs/en/auto-mode-classifier-billing), your runners need Claude Code v2.1.345 or later to run PR Steward. Before that date, follow the steps in [Update runners for auto mode](/docs/en/self-hosted-environments-deploy). To stay at or above PR Steward's minimum version, [upgrade your runners](/docs/en/self-hosted-environments-deploy) as new Claude Code releases come out.
>
> If your runners set [`CLAUDE_CODE_AUTO_MODE_SERVER`](/docs/en/env-vars) to `0`, make sure that any proxy or gateway [passes auto mode's server review through](/docs/en/auto-mode-classifier-billing), then remove the variable. It's a temporary setting.

The [limits on approvals and merges](/docs/en/pr-steward-security) are described for Anthropic-hosted sessions only. On a runner without [Anthropic-managed git](/docs/en/self-hosted-environments-deploy), PR Steward pushes with the runner's own git credentials.

> [!WARNING]
>
> In a self-hosted environment, Claude can reach GitHub directly with [any GitHub credential that a session can read](/docs/en/self-hosted-environments-deploy). Anthropic's service can't refuse an approval that's made that way. GitHub can count it toward the approvals that you require.

In a self-hosted environment, PR Steward doesn't load a `CLAUDE.md` or rules file from the runner or from the runner's checkout of the pull request. It doesn't load a [managed `CLAUDE.md`](/docs/en/memory). Put what PR Steward should follow [on the repository's default branch](/docs/en/pr-steward-pull-requests).

### Give PR Steward credentials from a Claude Tag bundle

To give PR Steward a credential, such as a login for a private package registry, keep it in a [Claude Tag bundle](https://claude.com/docs/claude-tag/concepts/glossary#bundle) and turn on the bundle for PR Steward. In a self-hosted environment (section: Run PR Steward in a self-hosted environment), PR Steward can use a bundle only through a [self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy). For PR Steward's pushes behind the Agent Proxy, see [Git and GitHub limits behind a self-hosted Agent Proxy](/docs/en/self-hosted-agent-proxy-deploy).

To put a credential in a bundle, [set up Claude Tag](https://claude.com/docs/claude-tag/admins/setup-overview) and [create a bundle](https://claude.com/docs/claude-tag/admins/add-connections#create-a-bundle).

> [!WARNING]
>
> PR Steward works unattended and [reads pull request text that other people write](/docs/en/pr-steward-security), which could steer how it uses a credential. [Limit each credential](https://claude.com/docs/claude-tag/admins/add-connections#limit-access-to-specific-resources) to the hosts and permissions that building and testing your code needs.

When you turn on a bundle for PR Steward, the switch covers every credential in it, for every pull request that PR Steward works on in your organization.

To turn on the bundle for PR Steward:

**1. Open the bundle**

Go to [**Organization settings > Claude Tag**](https://claude.ai/admin-settings/claude-tag), select the **Bundles** tab, and open the bundle.

**2. Turn on PR Steward for the bundle**

Under **Where it applies**, turn on the switch in the **PR Steward** row and click **Save changes**.

An install or a test in a PR Steward session can fail with a 403 that starts with this text:

```text wrap theme={null}
denied by policy: this host's bundle of logins and rules isn't turned on for PR Steward
```

If PR Steward needs that host to build or test your code, turn on the **PR Steward** switch for the bundle that holds the host's credential. That can be a bundle with **Everywhere** turned on, because the two switches are separate. If the bundle holds more than PR Steward needs, [create a bundle](https://claude.com/docs/claude-tag/admins/add-connections#create-a-bundle) with that credential alone, and turn on PR Steward for that one.

## Turn off PR Steward

You can turn off PR Steward to stop it from starting on more pull requests. After you do, it keeps working for a time on pull requests that already have the `claude-pr-steward-watching` label. If you turn it off for one author, that time can be about a week.

To stop PR Steward there as well, first remove the label from the pull requests that the change covers.

Then turn off PR Steward on the **Claude Ship** page:

| To turn off PR Steward for | Then |
| :- | :- |
| The organization | Click the **Steward** switch |
| One repository | Click **Edit** beside the repository and set **Steward** to **Off** |
| One author | Add their GitHub username to **Excluded users** |

If you turned it off first, remove the labels afterward to stop PR Steward, unless your GitHub organization is linked to more than one Claude organization.

## Next steps

* [Work with PR Steward](/docs/en/pr-steward-pull-requests)
* [What PR Steward can access](/docs/en/pr-steward-security)


Source: https://code.claude.com/docs/en/pr-steward-pull-requests

# Work with PR Steward on a pull request

> See what PR Steward adds to your GitHub pull request, give it instructions, start or stop it with a comment or a label, and limit what it does for you

[PR Steward](/docs/en/pr-steward) is an agent that works on the GitHub pull requests that you open, in repositories where it's on. It pushes commits to address review feedback, and attempts to fix failing checks and resolve merge conflicts.

You can tell it what to work on (section: Change what PR Steward does) or turn it off for yourself (section: Turn off or limit PR Steward on all your pull requests). To stop it on one pull request, remove the `claude-pr-steward-watching` label, or comment `@claude stop`.

## What PR Steward adds to a pull request

On github.com, PR Steward posts its comments as `claude[bot]`, the account of the [Claude GitHub App](https://github.com/apps/claude).

PR Steward adds these labels, comments, and commits to a pull request:

PR Steward adds each one at these times:

| What PR Steward adds | When |
| :- | :- |
| The `claude-pr-steward-watching` label | While it watches the pull request |
| The `claude-pr-steward-is-working` label | While it works |
| A comment headed **Claude PR Steward** | When it first starts on the pull request |
| A progress comment | Before and after a piece of work |
| Commits whose author and committer are `Claude <noreply@anthropic.com>` | When it pushes a fix |

To undo a push (section: Undo a fix that PR Steward pushed), find the commits to revert in the progress comment after that push. If you muted PR Steward's comments, look for the fix in the pull request's commit list.

### Example of a fix for a failing check

In this example, you open a pull request in a repository where PR Steward starts by itself, and a test of the code that you changed fails. Claude writes the progress comments, so their wording varies.

1. **PR Steward starts**: it adds the `claude-pr-steward-watching` label and posts a first comment. The emoji and the opening words change from one pull request to the next, and the rest reads like this:

   ```text wrap theme={null}
   🛠️ Claude PR Steward — On it. I'll chase down CI failures, work through review comments, and push fixes until it's green. Ask me anything in a comment and I'll answer or take action. I'll check for a steward skill at .claude/skills/steward/SKILL.md for any repo-specific behavior I should follow.

   Remove the claude-pr-steward-watching label any time to take over.

   React with 👍 or 👎 to provide feedback · Settings
   ```

2. **The test fails**: PR Steward adds the `claude-pr-steward-is-working` label and says what it plans to do:

   ```text wrap theme={null}
   The unit-tests check failed on test_parse_date. I'll find the cause and push a fix.

   – Claude PR steward · Settings
   ```

3. **PR Steward pushes a fix**: PR Steward can wait before it pushes, for example while other checks are still running, and says so in a comment. Then a commit by `Claude <noreply@anthropic.com>` appears on your branch. A second progress comment says what changed and how to undo it:

   ```text wrap theme={null}
   Pushed a1b2c3d: parse_date now accepts a date with no time zone, which is the case that test_parse_date covers. To undo it, revert a1b2c3d, or remove the claude-pr-steward-watching label to stop me entirely.

   – Claude PR steward · Settings
   ```

4. **The work ends**: PR Steward removes the `claude-pr-steward-is-working` label and continues to watch the pull request

## Change what PR Steward does

PR Steward starts from default instructions (section: Default instructions for PR Steward) on how to handle failing checks, review comments, and the base branch. You can change what it does for one pull request, for every pull request that you open, or for a whole repository:

* **For one pull request that you opened**: start a comment with `@claude` (section: Give PR Steward instructions in a comment) on that pull request
* **For every pull request that you open**: in your settings on claude.ai, turn it off or limit it (section: Turn off or limit PR Steward on all your pull requests), choose what it works on (section: Choose what PR Steward works on), or enter instructions (section: Save PR Steward instructions for every pull request you open)
* **For everyone's pull requests in a repository**: save a file at `.claude/skills/steward/SKILL.md` (section: Save PR Steward instructions for everyone in a repository) in that repository

### Default instructions for PR Steward

PR Steward's default instructions are instructions to Claude, so they describe what PR Steward aims to do.

With no instructions from you, PR Steward follows defaults such as these:

| Work | By default |
| :- | :- |
| Failing checks | Fixes and pushes when the failure is in code that the pull request touches |
| Flaky checks | Re-runs a failed job once, when the job failed before any test ran or passed earlier on the same commit |
| Base branch | Merges the base branch into yours when there's a conflict. Can also merge it when your branch is behind |
| Lockfiles and generated files | Regenerates them |
| Small review requests, such as a rename or an added test | Pushes the change and resolves the thread |
| Large or design-level review requests | Replies, and doesn't push or resolve the thread, unless the reviewer says which change to make |
| Code Review's optional findings | Replies and resolves the thread. Doesn't push for these alone |
| Choice of approach | Picks one itself, and doesn't ask you which to take |

To change most of these defaults for everyone's pull requests in a repository, save instructions at `.claude/skills/steward/SKILL.md` (section: Save PR Steward instructions for everyone in a repository) in that repository.

### Give PR Steward instructions in a comment

On a pull request that you opened, start a comment with `@claude` and say what you want.

This comment asks PR Steward to fix one kind of failure:

```text theme={null}
@claude only fix the lint failures. I'm still working on the tests.
```

### Turn off or limit PR Steward on all your pull requests

Go to [**PR Steward**](https://claude.ai/settings/claude-code#pr-steward) in **Settings > Code** on claude.ai and select how much PR Steward does on the pull requests that you open. To change the setting, you need a [connected GitHub account](/docs/en/web-quickstart).

| Option | What PR Steward does on your pull requests |
| :- | :- |
| **Off** | Starts only when you add the `claude-pr-steward-watching` label or comment `@claude steward` yourself |
| **Only when tagged** | Starts only when you or a teammate with write access adds the `claude-pr-steward-watching` label or comments `@claude steward` |
| **Act on its own** | Starts on each [eligible pull request](/docs/en/pr-steward), including in repositories that an Owner or [Claude Ship admin](/docs/en/claude-ship) [set to **Manual**](/docs/en/pr-steward-setup) |
| **Customize** | Follows each repository's own setting for when to start. You choose what it works on (section: Choose what PR Steward works on) |

Before you choose an option, the settings page shows **Act on its own** as selected. Until you choose one, PR Steward follows each repository's own setting.

PR Steward reads your settings when it starts on a pull request, so a change applies to later starts.

### Choose what PR Steward works on

Use the toggles in your settings to choose what PR Steward works on. A repository's `.claude/skills/steward/SKILL.md` can say something else, so see which instructions take priority (section: Which PR Steward instructions take priority).

1. Go to [**PR Steward**](https://claude.ai/settings/claude-code#pr-steward) in **Settings > Code** on claude.ai
2. For **How much should Steward do on its own?**, select **Customize** (section: Turn off or limit PR Steward on all your pull requests)
3. Turn off the toggle for each thing that you don't want PR Steward to do. Each toggle is on until you turn it off:
   * **Failing CI and merge conflicts**
   * **Findings from Code Review and other review bots**
   * **Reviewer comments**
     * **Reply and resolve threads**, which needs **Reviewer comments** on
   * **Include your draft PRs**

With **Customize** selected, the settings look like this:

> [!NOTE]
>
> **Customize** also changes when PR Steward starts: it follows each repository's own setting. If you had **Off** or **Only when tagged** selected before, it can then start by itself.

To have PR Steward work on your drafts in repositories that an Owner set to include drafts, leave the **Include your draft PRs** toggle on. PR Steward also works on your drafts in a repository that an Owner set to **Manual**, when someone asks for it on the draft. To keep PR Steward from starting on your drafts in both cases, turn the toggle off.

While the **Failing CI and merge conflicts** toggle is on, you can also say when PR Steward merges the base branch into yours. Set **Update your branch from the base** to **When it falls behind**, **Only on conflicts**, or **Never**.

### Mute PR Steward's comments

To get fewer comments from PR Steward while it keeps working, mute it. PR Steward then skips most comments that only report progress, such as its first comment and its comment after the pull request merges.

A muted PR Steward still replies in review threads, answers questions, and comments when something needs your attention.

You can mute PR Steward on one pull request or on every pull request that you open:

* **One pull request**: post `@claude steward mute` as the only text of a top-level comment. You need write access to the repository. PR Steward adds the `claude-pr-steward-muted` label, which you can also add yourself. To unmute, comment `@claude steward unmute` or remove the label.
* **Every pull request that you open**: go to [**PR Steward**](https://claude.ai/settings/claude-code#pr-steward) in **Settings > Code** on claude.ai and turn on the **Mute Steward's progress comments** switch. If you selected the **Off** option, select another one (section: Turn off or limit PR Steward on all your pull requests) to show the switch. PR Steward is muted from the next time it starts on a pull request, and stays muted after you comment `@claude steward unmute`.

### Save PR Steward instructions for every pull request you open

To give PR Steward the same instructions on every pull request that you open, go to [**PR Steward**](https://claude.ai/settings/claude-code#pr-steward) in **Settings > Code** on claude.ai.

If you selected the **Off** option, select another one (section: Turn off or limit PR Steward on all your pull requests) to show the **Edit** button. Click **Edit** next to the **Instructions for Steward** setting, enter up to 1,000 characters, and click **Save changes**.

These instructions ask PR Steward to keep commits small and let you answer reviewers:

```text theme={null}
Keep commits small.
Don't reply to reviewers for me.
```

### Save PR Steward instructions for everyone in a repository

To set how PR Steward behaves for everyone in a repository, save a file at `.claude/skills/steward/SKILL.md` and merge it to the default branch.

This example tells PR Steward which work to take on, and how to handle one file and one flaky check:

```markdown theme={null}
---
name: steward
description: House rules for PR Steward in this repository
user-invocable: false
disable-model-invocation: true
---

- Work on failing checks, merge conflicts, and Important findings from Code Review.
- Leave comments from human reviewers to the author.
- Regenerate `package-lock.json` with `npm install`. Don't edit it directly.
- The `e2e-nightly` check is flaky. Re-run it once before you look for a cause.
```

To check that PR Steward follows the file:

1. Open a test pull request after the file reaches the default branch.
2. If the `claude-pr-steward-watching` label doesn't appear by itself, comment `@claude steward`.
3. Once the label is on, have a teammate leave a review comment.

The example leaves comments from human reviewers to the author, so PR Steward should push no fix for that review comment.

PR Steward also reads instructions from files such as `CLAUDE.md`, `.claude/CLAUDE.md`, `.claude/rules/`, and `AGENTS.md` at the repository's root. It reads them from the default branch.

> [!NOTE]
>
> The `/ship` and `/steward` commands in Claude Code read the same file. During a watch, Claude [follows the copy in your checkout](/docs/en/ship-command).

### Which PR Steward instructions take priority

Your settings, the repository's file, and your comments can disagree. PR Steward settles that this way:

* **Whether PR Steward starts**: the option that you select (section: Turn off or limit PR Steward on all your pull requests) and **Include your draft PRs** (section: Choose what PR Steward works on) are checked before PR Steward reads any instructions
* **What PR Steward does after it starts**: where your own settings and the repository's `.claude/skills/steward/SKILL.md` (section: Save PR Steward instructions for everyone in a repository) disagree, that file applies. Your comments on the pull request override your own settings there, and a comment that asks PR Steward to stop or hold off also overrides that file
* **Whether PR Steward is muted**: if your **Mute Steward's progress comments** switch is on when PR Steward starts, it stays muted after you comment `@claude steward unmute`

## Start or stop PR Steward

Use a comment or a label to start or stop PR Steward on one pull request. To turn it off or limit it on every pull request that you open, change your settings (section: Turn off or limit PR Steward on all your pull requests).

### Start or stop PR Steward on one pull request

To stop PR Steward on a pull request, remove the `claude-pr-steward-watching` label, or comment `@claude stop`.

To start or stop PR Steward with a comment, put one of these commands at the start of a top-level comment on an open pull request:

| Comment | What it does |
| :- | :- |
| `@claude stop` | Stops PR Steward. Make the command the whole comment |
| `@claude steward stop` or `@claude unwatch` | Stops PR Steward |
| `@claude steward` | Starts PR Steward |
| `@claude babysit`, `@claude watch`, `@claude babysit stop`, `@claude watch stop` | Other spellings of the start and stop commands |

After you post a stop command, PR Steward removes its labels and confirms in a comment.

PR Steward stays stopped when you push or comment later. To restart it, comment `@claude steward` or add the label again. If it doesn't start, see [PR Steward didn't start on a pull request](/docs/en/pr-steward-troubleshooting).

### Undo a fix that PR Steward pushed

After you revert a fix, PR Steward can make the same fix again, so take these steps in order:

1. **Hold PR Steward back**: stop it (section: Start or stop PR Steward on one pull request).
2. **Revert the commits**: revert the commits by `Claude <noreply@anthropic.com>` that you want to undo.

### Keep PR Steward off a pull request from the start

Include this marker in the description when you open the pull request:

```html theme={null}
<!-- claude-pr-steward-disable -->
```

To start PR Steward on that pull request later, remove the marker first.

### Who can start and stop PR Steward

To start or stop PR Steward, you need this access to the repository:

| Action | Who can do it |
| :- | :- |
| Start or stop PR Steward with a comment | A person with write access to the repository |
| Start PR Steward by adding the `claude-pr-steward-watching` label | A person with write access |
| Stop PR Steward by removing the label | Any person GitHub allows to remove labels |

## Related resources

* [PR Steward](/docs/en/pr-steward)
* [Troubleshoot PR Steward](/docs/en/pr-steward-troubleshooting)
* [What PR Steward can access](/docs/en/pr-steward-security)
* [Set up PR Steward](/docs/en/pr-steward-setup)


Source: https://code.claude.com/docs/en/pr-steward-security

# What PR Steward can access

> Check which GitHub identity, permissions, and repositories PR Steward uses, where its sessions run, and what limits approvals and merges

[PR Steward](/docs/en/pr-steward) is an agent that works on your team's open GitHub pull requests. It acts on GitHub as the [Claude GitHub App](https://github.com/apps/claude) and works on each pull request in a [cloud session](/docs/en/claude-code-on-the-web). On GitHub Enterprise Server, it acts as [the app that your organization created](/docs/en/github-enterprise-server).

The access and limits here are those of a session in an Anthropic-hosted environment. For a self-hosted one, see [Run PR Steward in a self-hosted environment](/docs/en/pr-steward-setup). For how session data is handled, see [Data usage](/docs/en/data-usage).

## PR Steward's identity and permissions

Check what a PR Steward session can reach on GitHub, then how the session itself is set up.

### PR Steward's GitHub access

As its GitHub App, a PR Steward session acts on GitHub with these repositories, permissions, and token:

| Topic | What PR Steward uses |
| :- | :- |
| Repositories | A session starts with the pull request's own repository, which it reads and writes. GitHub search on github.com can return results from other github.com repositories that your organization has added for PR Steward. A session can fetch public repositories on github.com |
| Permissions | Read and write on contents, pull requests, and issues. Where your installation of the app grants them, it also has read on checks and statuses and write on Actions. On github.com, the installation can also grant write on workflows, which lets PR Steward push changes to workflow files. See the app's [permission list](/docs/en/github-actions) |
| Token | The app's token is kept outside the session's sandbox. By default, the session's `gh` and `git` requests go through Anthropic's service, which adds the token |

### PR Steward's session environment

The following table shows where a PR Steward session runs, how it handles permission prompts, and which comments and instruction files it reads:

| Topic | How a session works |
| :- | :- |
| Where the code runs | In a [cloud session](/docs/en/claude-code-on-the-web). See [the environment that PR Steward runs in](/docs/en/pr-steward-setup) |
| Permission prompts | The session is started in [auto mode](/docs/en/permission-modes), and a request for permission is denied |
| Comments | Anthropic's service sends a session the comments and reviews of the pull request's author, people with write access to the repository, and bots. When a session reads the pull request directly, it can also see what anyone else wrote there |
| Instruction files | PR Steward [reads them from the default branch](/docs/en/pr-steward-pull-requests) |

## Limits on approvals and merges

Steward is designed not to approve or merge pull requests. Use branch protection to require the approvals you want before anything merges.

In an Anthropic-hosted environment, Anthropic's service refuses some requests that a PR Steward session makes as its GitHub App, and leaves others to GitHub's branch rules.

### Requests that Anthropic's service refuses

Anthropic's service refuses these requests from a PR Steward session that acts as its GitHub App:

* Approving a pull request
* Changing branch protection, rulesets, or statuses, or writing check runs
* Deleting a branch
* Pushing tags

### Requests left to GitHub's branch rules

Anthropic's service allows requests such as these. You control them with GitHub's branch rules, on the branches that have rules:

* **Merging, turning on auto-merge, and force-pushing**: before GitHub's branch rules apply, two checks run on the commands that Claude runs
* **Pushing to a branch other than the pull request's**: a session can push to any branch in that repository that GitHub lets the Claude GitHub App push to
* **Dismissing a review**: to limit who can do it, use GitHub's branch rules, for example **Restrict who can dismiss pull request reviews** in a classic branch protection rule

Two checks run on a command that merges, turns on auto-merge, or force-pushes. Permission rules deny the usual commands for these actions. [Auto mode's check](/docs/en/permission-modes) judges commands that no rule matches. The rules match a command's text and the check is a model's judgment, so a command that's written another way can pass both.

To have GitHub enforce reviews on what PR Steward pushes, [require reviews with branch rules](/docs/en/pr-steward-setup) and keep the Claude GitHub App off each ruleset's bypass list. In a classic branch protection rule, keep it off the **Allow specified actors to bypass required pull requests** list.

## Related resources

* [Set up PR Steward](/docs/en/pr-steward-setup)
* [PR Steward](/docs/en/pr-steward)
* [Data usage](/docs/en/data-usage)


Source: https://code.claude.com/docs/en/pr-steward-troubleshooting

# Troubleshoot PR Steward

> Fix a PR Steward that didn't start, stopped, or paused on a GitHub pull request, and resolve the messages that you see while setting it up

When [PR Steward](/docs/en/pr-steward) doesn't do what you expect on a pull request, look for a comment from it first. If PR Steward posted one, match the comment (section: PR Steward posted a comment that says why). If it left nothing on the pull request, check why it didn't start.

## PR Steward didn't start on a pull request

Some causes leave nothing on the pull request, so check each of these sections.

### PR Steward didn't respond to your comment

If you commented `@claude steward` on github.com and PR Steward didn't start, look at your comment:

| What you see | What to check |
| :- | :- |
| No 👀 reaction | That it's a new comment and not an edit, and that you have write access |
| A 👀 reaction, and no `claude-pr-steward-watching` label after it | That the command is at the start of a top-level comment. Then check the other sections under PR Steward didn't start on a pull request |

### Pull requests that PR Steward doesn't start on

Check whether your pull request is one that PR Steward skips:

| Cause | What to do |
| :- | :- |
| The pull request is a draft | Mark it ready for review. For work on drafts, see [**Include your draft PRs**](/docs/en/pr-steward-pull-requests) |
| A bot opened the pull request | See PR Steward didn't start on a pull request from a bot |
| The pull request comes from a fork, or its author lacks write access to the repository | Fix failing checks and answer review comments yourself |
| The description contains `<!-- claude-pr-steward-disable -->` | Remove the marker from the description, then comment `@claude steward` |
| Another Claude session in your Claude organization is already watching the pull request, for example a cloud session with [auto-fix](/docs/en/claude-code-on-the-web) on | Turn off auto-fix in that session, then comment `@claude steward` again |

### A setting keeps PR Steward off

A setting can keep PR Steward from starting:

| Cause | What to do |
| :- | :- |
| The repository is [set to **Manual**](/docs/en/pr-steward-setup), or [your own option](/docs/en/pr-steward-pull-requests) is **Off** or **Only when tagged** | On a person's pull request, comment `@claude steward` |
| The pull request is a teammate's, and their own option is **Off** | Ask them to comment `@claude steward` |
| PR Steward is off for the repository or for the author's GitHub account | Ask an [Owner](/docs/en/server-managed-settings) or [Claude Ship admin](/docs/en/claude-ship) of your Claude organization to [add the repository](/docs/en/pr-steward-setup) or to change [which authors PR Steward works for](/docs/en/pr-steward-setup) |

To confirm the last cause, have the author open their [PR Steward settings page](https://claude.ai/settings/claude-code#pr-steward). It shows a banner when your organization has turned off PR Steward. It also shows one when the GitHub account that they connected there is excluded.

### PR Steward didn't start on a pull request from a bot

On github.com, PR Steward works on pull requests from another service's bot only if the `steward:` block in the repository's `.claude/skills/steward/SKILL.md` file [lists the bot](/docs/en/pr-steward-setup). On GitHub Enterprise Server, or if `claude[bot]` opened the pull request, fix failing checks yourself. If PR Steward left a comment, look up that comment (section: Comments PR Steward posts on a pull request from a bot).

If the bot is listed, check PR Steward's settings for these causes:

| Cause | What to do |
| :- | :- |
| The repository's **Steward** setting is **Manual** | Ask an [Owner](/docs/en/server-managed-settings) to [set it to **On**](/docs/en/pr-steward-setup), which also starts PR Steward on people's eligible pull requests. Then comment `@claude steward` from an account with write access |
| The **Runs for** setting is **Listed users only**, and the listed users don't include the bot's login | Ask an Owner to [add the login](/docs/en/pr-steward-setup), then comment `@claude steward` |
| The **Excluded users** list includes the bot's login | Ask an Owner to remove the bot's login from [**Excluded users**](/docs/en/pr-steward-setup), then comment `@claude steward` |
| The `steward:` block was added less than an hour ago to a repository that had none | Wait up to an hour, then comment `@claude steward` |
| PR Steward can't read the `steward:` block | Fix the block (section: Comments PR Steward posts on a pull request from a bot). PR Steward's comment about it may be on another pull request from a bot |

If PR Steward didn't start by itself, also look at the pull request and its checks for these causes:

| Cause | What to do |
| :- | :- |
| The pull request was already open when you listed the bot or set the repository to **On**, and hasn't been pushed to, reopened, or marked ready for review since | Comment `@claude steward`, or have the bot push again so that the checks run again |
| No check failed in the [24 hours](/docs/en/pr-steward-setup) after the pull request was last opened, reopened, marked ready for review, or pushed to | Comment `@claude steward` |
| In a public repository, someone without write access may have started the failed check's run, or PR Steward couldn't read where the run came from. For example, the workflow runs on the `pull_request_target` or `workflow_run` event, or `github-actions[bot]` started the run | Comment `@claude steward` |
| The pull request has auto-merge on | See [Pull requests from bots with auto-merge on](/docs/en/pr-steward-setup) |

### Many pull requests opened in a short time

If PR Steward started on many pull requests in your organization in a short time, comment `@claude steward`. If the `claude-pr-steward-watching` label still doesn't appear, comment again later.

## PR Steward posted a comment that says why

The following tables list comments PR Steward posts when it can't start, stops, or pauses, and what to do about each.

### Comments when PR Steward can't start

This table gives the next step for comments PR Steward posts when it doesn't start:

| Comment says | What to do |
| :- | :- |
| `PR Steward didn't start: only someone with write access` | Have a person with write access add the `claude-pr-steward-watching` label or comment `@claude steward` |
| `PR Steward hasn't started: your organization has no extra usage available` | Ask an Owner to add usage credits or raise the spend limit in [**Organization settings > Usage**](https://claude.ai/admin-settings/usage). If you asked PR Steward to start, it then starts when you ask again. Otherwise, it starts at the next push. On a bot's pull request, comment `@claude steward` instead |
| `PR Steward hasn't started: this repository has reached its monthly spend limit` | Ask an Owner to raise the [repository's monthly spend limit](/docs/en/code-review-costs), or wait for the first of the month (UTC). Then comment `@claude steward` |
| `PR Steward hasn't started: billing for PR Steward isn't set up` | Ask an Owner or Claude Ship admin to pick a repository where PR Steward is on and [change its **Steward** setting](/docs/en/pr-steward-setup) to another option than **Off**. They can change it back straight away |
| `PR Steward hasn't started: your Claude organization hasn't picked where it runs yet` | Ask an Owner to [select an environment for PR Steward](/docs/en/pr-steward-setup), then comment `@claude steward` |
| `PR Steward hasn't started: it can't use the environment that your Claude organization picked for it` | Ask an Owner to [select another environment for PR Steward](/docs/en/pr-steward-setup), then comment `@claude steward` |
| `PR Steward hasn't started: the self-hosted runners it would run on need Claude Code 2.1.317 or newer` | Ask whoever runs your [self-hosted environment](/docs/en/pr-steward-setup) to [update its runners](/docs/en/self-hosted-environments-deploy), then comment `@claude steward` |
| `Claude PR Steward couldn't start, so it isn't watching this pull request` | Add the label or comment `@claude steward` to try again |
| `Claude PR Steward couldn't start on this pull request because the setup script` | Ask someone who can edit the [environment that PR Steward runs in](/docs/en/pr-steward-setup) to fix its setup script, then start PR Steward again |
| `this repository has PR Steward enabled in more than one Claude workspace` | Ask the Owners or Claude Ship admins to keep the repository in one Claude organization and remove it from the others |

### Comments PR Steward posts on a pull request from a bot

PR Steward posts these comments on pull requests that another service's bot opened:

| Comment says | What to do |
| :- | :- |
| `PR Steward didn't start: a bot opened this pull request` | [List the bot](/docs/en/pr-steward-setup) on the default branch, and ask an [Owner](/docs/en/server-managed-settings) to check that the repository's **Steward** setting is **On** or **On (including drafts)**. If the repository had no `steward:` block until now, wait up to an hour. Then comment `@claude steward` from an account with write access |
| `PR Steward can't read this repository's settings for bots` | Fix the `steward:` block in `.claude/skills/steward/SKILL.md` as the comment says. Also check that each bot is written in the form `bot:renovate`, that the `bot_authors` list has at most 20 bots and omits `bot:claude`, and that the block has no key other than `bot_authors`, `max_usd_per_pr`, and `allow_auto_merge` |
| `PR Steward didn't start: it pushes commits to a pull request's branch` | PR Steward can't tell from GitHub that the bot created the pull request's branch or pushed to it last. This comment can appear after a person pushes to the branch. If you want PR Steward to push to that branch as well, comment `@claude steward` |
| `PR Steward didn't start: this pull request has auto-merge on` | See [Pull requests from bots with auto-merge on](/docs/en/pr-steward-setup) |
| `PR Steward didn't start: it doesn't start by itself on a pull request from github-actions[bot]` | To start PR Steward on that pull request, comment `@claude steward` |
| `Claude PR Steward: I've used up this repository's limit for a bot's pull request, so I've stopped.` | Finish the work yourself, or comment `@claude steward` to start again with the full [limit](/docs/en/pr-steward-setup) |

### Comments when PR Steward stops or pauses

Comments PR Steward posts when it stops or pauses are listed here by their opening words, with what they mean and what to do:

| Comment says | What it means | What to do |
| :- | :- | :- |
| `PR Steward is paused on this pull request: this repository has reached its monthly spend limit` | PR Steward's spend reached the [repository's monthly spend limit](/docs/en/code-review-costs) | Ask an Owner to raise the limit, or wait for the first of the month (UTC). Then push to the pull request or comment on it |
| `Claude PR Steward: I've stopped watching this pull request because this repository has reached its monthly spend limit` | PR Steward runs in a self-hosted environment, and its spend reached the [repository's monthly spend limit](/docs/en/code-review-costs) | Ask an Owner to raise the limit, or wait for the first of the month (UTC). Then start PR Steward again as the comment says |
| `PR Steward is paused on this pull request` | Usage credits ran out while PR Steward was working, or billing setup is unfinished, as the comment says | Ask an Owner to add usage credits or raise the spend limit, or to finish billing setup as the comment describes. PR Steward picks up again at the next push or comment |
| `Claude PR Steward stopped watching this pull request: this session's spend reached the repository's PR Steward budget` | This session reached the [spend cap](/docs/en/pr-steward-setup) that's set for the repository | Finish the remaining work yourself, or add the `claude-pr-steward-watching` label again to start a new session |
| `Claude PR Steward stopped watching this pull request because several of its requests to the model were declined` | PR Steward stopped so that it wouldn't keep sending requests that were being declined | Finish the remaining work yourself, or start PR Steward again if the comment says how. A new session is [billed as usual](/docs/en/pr-steward), and it can also stop if its requests keep being declined |
| `Claude PR Steward stopped watching this pull request because your organization's PR Steward settings no longer cover it` | An Owner or Claude Ship admin turned off PR Steward, or removed the repository or the author | Ask an Owner or Claude Ship admin to change the settings back. After they do, add the label or comment `@claude steward` |
| `Claude PR Steward stopped watching this pull request because for <N> days no person has commented or reviewed here` | No person has commented or reviewed, and nobody but PR Steward has pushed, for the number of days that the comment gives | Add the label or comment `@claude steward` |

## Auto-fix is unavailable

In a repository where PR Steward works on your pull requests, the **Auto-fix** toggle on a cloud session is unavailable. If you ask to auto-fix a pull request that PR Steward is watching, the request fails. At claude.ai/code, the message is `PR Steward is already watching this PR.` To use [auto-fix](/docs/en/claude-code-on-the-web) in that repository, turn PR Steward off for yourself:

* **Later pull requests**: set [your own PR Steward option](/docs/en/pr-steward-pull-requests) to **Off**, which covers your pull requests in every repository
* **A pull request that PR Steward is already watching**: also [stop PR Steward there](/docs/en/pr-steward-pull-requests)

## Messages while you set up PR Steward

While you [set up PR Steward](/docs/en/pr-steward-setup), you can see these messages on the [**Claude Ship**](https://claude.ai/admin-settings/claude-ship) page:

| What you see | What to do |
| :- | :- |
| **The GitHub connector is not enabled for your organization.** | Turn on the connector at [**Organization settings > Connectors**](https://claude.ai/admin-settings/connectors) |
| A repository is missing from the list of repositories when you click **Add** | Go to [**Organization settings > Git providers**](https://claude.ai/admin-settings/source-control), install the [Claude GitHub App](https://github.com/apps/claude) on your GitHub organization, and include the repository |
| A message that says your GitHub account "cannot push to that repository", or that adding it "needs write access" | Connect an account that can push, or ask an Owner or Claude Ship admin who can push to do it |
| `PR Steward can't be enabled right now: billing setup is temporarily unavailable` | Try again in a few minutes |
| **PR Steward isn’t available for your organization.** | Check the [requirements](/docs/en/pr-steward). If [**Runs for**](/docs/en/pr-steward-setup) is **Listed users only**, add a username |
| **PR Steward is on but not watching any repositories yet.** | [Turn on PR Steward for a repository](/docs/en/pr-steward-setup) |

## Related resources

* [Work with PR Steward on a pull request](/docs/en/pr-steward-pull-requests)
* [Set up PR Steward](/docs/en/pr-steward-setup)
* [PR Steward](/docs/en/pr-steward)


Source: https://code.claude.com/docs/en/approvals

# Claude Approvals

> Set how many people a path in your GitHub repository needs, and where Claude may approve, with a policy file and a pull request check

Claude Approvals is a check on GitHub pull requests that reports who still has to approve. It follows a [policy](/docs/en/approvals-policy), a file in your repository that can set how many people have to approve a change to a path and where Claude may approve.

> [!TIP]
>
> To turn on Claude Approvals in a repository, follow [Set up Claude Approvals](/docs/en/approvals-setup).

To evaluate a pull request, Approvals reads the policy, finds the rules that apply, and counts approvals:

Use Approvals to set how many people have to approve a change, with more on risky changes and fewer on routine ones. For example, you can require two people for billing code, and one person for test fixtures once [Code Review](/docs/en/code-review) passes.

> [!NOTE]
>
> For permission prompts in a Claude Code session, see [Configure permissions](/docs/en/permissions).

## Find Claude Approvals on a pull request

Approvals adds a check named **Claude Approvals** to the pull requests that it evaluates. The check's title says what's still needed, such as **Waiting on human review from any person (1/2)**. A title that starts with **(observe mode)** means that the policy wasn't enforced when the check ran. In observe mode (section: Set up Claude Approvals), the check shows what your policy would decide.

Claude also posts a comment with the reasons. Where the policy allows it, Claude can post an approving review:

* **In github.com repositories where the Claude GitHub App reports the check**: that review comes from `claude[bot]`
* **On a pull request that `claude[bot]` opened**: that review comes from `claude-approvals[bot]`, once you add the [Claude Approvals GitHub App](/docs/en/approvals-pull-requests)

For the common titles and what to do about each, see [Find your approval status and what to do next](/docs/en/approvals-pull-requests). If a pull request has no check, see [No Claude Approvals check appeared](/docs/en/approvals-troubleshooting).

## Example policy

You write a policy as a list of rules in `.claude/approvals.yml`.

This policy has one rule, which asks for two people on every change:

```yaml theme={null}
# .claude/approvals.yml
version: 1
mode: observe
rules:
  - purpose: "A change takes two people, and Claude doesn't approve."
    paths: ["**"]
    verdict: { claude: comments, seats: 2 }
    advisory: [claude/code_review]
```

Each part of the policy sets one thing:

* **`mode: observe`**: starts the policy in observe mode (section: Set up Claude Approvals)
* **`purpose`**: says why the rule exists
* **`paths`**: names the files that the rule matches, which here is every file
* **`seats: 2`**: asks for two people, one of whom [can be the author](/docs/en/approvals-policy)
* **`claude: comments`**: means that Claude doesn't approve
* **`advisory`**: keeps automatic Code Reviews (section: Keep automatic Code Reviews)

You can also give a rule a condition, which can read facts about the pull request and classifiers' answers:

* **[Facts](/docs/en/approvals-policy) about the pull request**: such as how many lines changed, who opened it, and which branch it targets
* **A [classifier's](/docs/en/approvals-classifiers) answer**: a model's judgment on a question such as how risky the change is

A condition can't read CI results, so keep CI as its own required check in GitHub.

## Before you turn on Approvals

Before you add a policy file to a repository, check that your organization qualifies and who can turn Approvals on or off. Then see what Approvals changes for merges, Code Review, and billing.

### Availability

Approvals is in public beta for Claude organizations on [Team and Enterprise](/docs/en/feature-availability) plans, as part of [Claude Ship](/docs/en/claude-ship). It works on github.com, including GitHub Enterprise Cloud. Compliance settings limit who can use it:

* **Not available**: with [Zero Data Retention](/docs/en/zero-data-retention) enabled, the [HIPAA configuration](/docs/en/hipaa-setup) applied, or customer-managed encryption keys (CMEK)
* **Can't start Approvals**: with FERPA or Access Transparency settings

### Who can turn Approvals on or off

Once the [prerequisites](/docs/en/approvals-setup) are met, anyone who can merge a policy file into the default branch can turn Approvals on. An Owner or [Claude Ship admin](/docs/en/claude-ship) of the Claude organization can [turn Approvals off](/docs/en/approvals-setup) for the whole organization, and it then stays off when a policy file merges.

### Merges without human review

A pull request can merge without human review when your policy or your GitHub rules allow it, for example:

* **You leave the check optional**: for the **Claude Approvals** check to block a merge, make it a required check in GitHub and enforce the policy
* **You set the [`seats`](/docs/en/approvals-policy) field to `1` or `0`**: with `seats: 1`, the author can meet it alone. With `seats: 0`, a pull request can merge without any human review, whether a person or a bot wrote it. To require approval from a person other than the authors, [add a policy rule that excludes authors](/docs/en/approvals-github-rules)
* **GitHub counts Claude's approval**: if you require one approval in a GitHub branch rule, Claude's approving review can be that approval. To prevent that, add an unconditional `claude: comments` rule to an enforced root policy file. Write it for every path and set `nested: inherit` on it, as in [the rule that excludes authors](/docs/en/approvals-github-rules). A parent policy file can bypass that rule with [`nested: bypass`](/docs/en/approvals-policy)
* **You set `claude: approves` on a rule**: Claude can approve an unreviewed change. To get a review first, [let Claude approve only when Code Review passes](/docs/en/approvals-setup)

For the other cases, see [Merges without human review](/docs/en/approvals-github-rules).

### Keep automatic Code Reviews

[Code Review](/docs/en/code-review), another Claude Ship agent, can review each pull request automatically. Automatic reviews normally stop on a pull request whose changed files are each under a directory with a policy file, unless a rule for those files names the `claude/code_review` classifier. This applies to enforced policies and in observe mode (section: Set up Claude Approvals).

To keep automatic reviews, [list `claude/code_review` in a rule](/docs/en/approvals-policy), as the example policy does under `advisory`.

### Billing for Approvals

Approvals bills your organization's [usage credits](https://support.claude.com/en/articles/12429409-extra-usage-for-paid-claude-plans), by tokens, for the Code Reviews and classifier runs that a policy starts. See [what starts a charge](/docs/en/approvals-setup).

## Set up Claude Approvals

To set up Approvals, start your policy in observe mode, where the **Claude Approvals** check shows what your policy would decide. Reviews and classifier runs are billed in observe mode. For starter policies and the steps, see [Set up Claude Approvals](/docs/en/approvals-setup).

## Related resources

* [Work with Claude Approvals on a pull request](/docs/en/approvals-pull-requests): check titles and comment commands
* [Approvals and your GitHub rules](/docs/en/approvals-github-rules): required reviews, CODEOWNERS, and merge queues
* [Policy file reference](/docs/en/approvals-policy): keys and an example policy
* [Troubleshoot Claude Approvals](/docs/en/approvals-troubleshooting): when no check appears or a policy file is refused
* [Configure permissions](/docs/en/permissions): permission prompts in Claude Code


Source: https://code.claude.com/docs/en/approvals-setup

# Set up Claude Approvals

> Turn on Claude Approvals in a GitHub repository: start in observe mode, enforce the policy, require the check, limit what it spends, and turn it off

[Claude Approvals](/docs/en/approvals) is a check on GitHub pull requests that reports who still has to approve. To turn it on in a repository, commit a [policy file](/docs/en/approvals-policy) at `.claude/approvals.yml` in the repository's root, on its default branch. Once the file is on the default branch, Approvals can start billing (section: What Approvals costs).

## Prerequisites

To set up and enforce Approvals, you need:

* A Claude organization that [qualifies](/docs/en/approvals), with [usage credits](https://support.claude.com/en/articles/12429409-extra-usage-for-paid-claude-plans) to pay for the model runs that a policy starts
* The [Claude GitHub App](https://github.com/apps/claude), installed on the repository and [linked to your Claude organization](/docs/en/admin-setup)
* Permission to merge into the default branch
* Admin access to the repository on GitHub, to require the **Claude Approvals** check. A private repository also needs a [paid GitHub plan](https://docs.github.com/en/get-started/learning-about-github/githubs-plans)
* Two people with write access, before you enforce either policy on this page. Both policies require two people on a change under `.claude/`, which includes the policy file

## Plan your first policy

In a [policy file](/docs/en/approvals-policy), you set who has to approve a pull request. For your first one, decide whether Claude can approve, then copy the starter policy that matches:

* **Let Claude approve when Code Review passes**: a pull request that passes Claude's review usually needs only its author
* **Keep two people on each change**: a pull request usually needs one person besides the author, and Claude only comments

Both policies start in observe mode, where the **Claude Approvals** check shows what the policy would decide and [normally counts as passing](/docs/en/approvals-pull-requests).

Both also name `claude/code_review`. Keep it in a rule that matches the files you want reviewed, so that [automatic Code Reviews continue](/docs/en/approvals) in observe mode and once you enforce.

> [!TIP]
>
> To have Claude write or change a policy file for you, type [`/claude-approvals`](/docs/en/commands) at the Claude Code prompt in your repository, followed by what you want. Requires Claude Code v2.1.331 or later and [feature-flag fetching](/docs/en/env-vars).

### Let Claude approve when Code Review passes

Once you enforce this starter policy, a pull request that passes Claude's review usually needs only its author, except for changes under `.claude/`. Other pull requests usually need one person [besides the author](/docs/en/approvals-policy).

In this policy, the first rule asks for two people on a change. Its `override` lowers that to one and lets Claude approve when `claude/code_review` reads `pass`. The second rule asks for two people on a change under `.claude/`:

```yaml theme={null}
# .claude/approvals.yml
version: 1
mode: observe
rules:
  - purpose: "A change takes two people. When Claude's review passes, one is enough and Claude approves."
    paths: ["**"]
    verdict: { claude: comments, seats: 2 }
    override:
      - { if: "claude/code_review = pass", verdict: { claude: approves, seats: 1 } }
  - purpose: "A change in a .claude folder takes two people."
    paths: ["**/.claude/**"]
    nested: inherit
    verdict: { claude: comments, seats: 2 }
```

This policy can start a billed Code Review at each push, and observe mode is billed. If your [Code Review settings](/docs/en/code-review-setup) ask for fewer reviews, the policy adds to them.

### Keep two people on each change

Use this starter policy to ask for two people on each change. Once you enforce it, a pull request usually needs one person besides the author, and Claude only comments.

In this policy, the first rule lists `claude/code_review` under [`advisory`](/docs/en/approvals-policy), so pull requests can get a billed Code Review (section: What Approvals costs):

```yaml theme={null}
# .claude/approvals.yml
version: 1
mode: observe
rules:
  - purpose: "A change takes two people."
    paths: ["**"]
    verdict: { claude: comments, seats: 2 }
    advisory: [claude/code_review]
  - purpose: "A change in a .claude folder takes two people."
    paths: ["**/.claude/**"]
    nested: inherit
    verdict: { claude: comments, seats: 2 }
```

## Turn on Approvals in observe mode

Add your policy file in a pull request of its own, then open a second pull request to see the **Claude Approvals** check:

**1. Add the policy file**

In a pull request of its own, from a branch in the repository, add the policy at `.claude/approvals.yml` in the repository's root.

**2. Merge the pull request**

Merge when Claude comments that it "found the policy file in this change valid". If the file is invalid, a failed check titled **This change breaks a policy file** appears. [Fix it](/docs/en/approvals-troubleshooting) in this pull request.

**3. Open another pull request**

Open a non-draft pull request into the default branch. A **Claude Approvals** check appears with a title that starts **(observe mode)**.

If nothing appears, see [No Claude Approvals check appeared](/docs/en/approvals-troubleshooting).

## Enforce your policy and require Claude Approvals

Enforce the policy once the **Claude Approvals** check titles that you see in observe mode match what your reviewers decide. From then on, the check can block a merge, and [Claude can approve](/docs/en/approvals-github-rules) where the policy allows it.

### Decide which files and branches to protect

Before you switch your policy from observe mode to enforcement (section: Switch from observe mode to enforcement), decide which files need a person, which branches the check gates, and when to change GitHub's required approvals:

* **Files**: decide which ones need a person's approval whatever Claude finds, then copy [this rule](/docs/en/approvals-github-rules) and narrow its `paths` list
* **Branches**: an enforced policy also covers pull requests into branches other than the default branch, so list each branch whose merges the **Claude Approvals** check should gate. On those branches, a pull request with no covered file gets no check, so a required check waits
* **GitHub's required approvals**: [change the number of approvals that GitHub requires](/docs/en/approvals-github-rules) only after the last step of the switch

### Switch from observe mode to enforcement

A policy file's [`mode`](/docs/en/approvals-policy) key is one of these:

* **`observe`**: the **Claude Approvals** check shows what the policy would decide, Claude doesn't approve, and the check [normally counts as passing](/docs/en/approvals-pull-requests)
* **`enforce`**: the check can block a merge, and Claude can approve where the policy allows it. This is the default, so a policy file with no `mode` line is enforced

To enforce your policy, follow these steps. After the first step, an open pull request can keep a check that GitHub counts as passing until you rerun Approvals on it. Keep open pull requests out of the merge queue until you have rerun Approvals on them in step 2.

**1. Delete the mode: observe line**

Delete `mode: observe` and merge that change.

**2. Rerun Approvals on open pull requests**

Five minutes after the merge, comment `@claude approvals rerun` on each one whose check title starts with **(observe mode)** or **Observe mode ended**. On a pull request from a fork, [read the change first and add the latest commit's full SHA](/docs/en/approvals-pull-requests).

**3. Require Claude Approvals in GitHub**

Require the check only in a repository whose default branch has a [root policy file](/docs/en/approvals-policy), or that a rule in your [organization policy](/docs/en/approvals-policy) matches. In other repositories, a required check can block merges.

For the default branch and each branch you listed, [require status checks to pass](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches#require-status-checks-before-merging) and add **Claude Approvals**. As its source, select the Claude app that reported it.

**4. Confirm that Approvals blocks a merge**

Open a pull request that changes a file under `.claude/`. When the check finishes, the title reads **Waiting on human review from any person (1/2)**, and GitHub's merge box lists the check as required.

Approvals later evaluates some of the pull requests that you didn't rerun, which can start billed runs (section: What Approvals costs).

### Set the source that GitHub accepts for Claude Approvals

Set the required check's source to the Claude app. If you allow **any source**, GitHub accepts a check named **Claude Approvals** from elsewhere. To set the source through GitHub's API, put the Claude app's ID, `1236702`, in `integration_id` in a ruleset or `app_id` in a branch protection rule.

## Control what Approvals spends

Approvals bills your organization's usage credits for the model runs that a policy starts, and observe mode is billed. Billing can start, and [continues, while usage credits are turned off](/docs/en/claude-ship). To keep any policy file from starting billing, an Owner or [Claude Ship admin](/docs/en/claude-ship) can turn off Approvals for the whole organization.

You can stop the billed runs that a policy starts in the following ways:

* **Remove the classifiers**: take `claude/code_review` and any other [classifiers](/docs/en/approvals-classifiers) out of your policy files. That can change who has to approve, and normally also [stops automatic Code Reviews](/docs/en/approvals).
* **Delete the policy files or turn off Approvals**: follow the order in Turn off Approvals, for a repository or your organization. Code Review then runs by [its own settings](/docs/en/code-review-setup), and those reviews are billed.

### What Approvals costs

If you name `claude/code_review` in an `if` condition or under [`advisory`](/docs/en/approvals-policy), you can be [billed for a Code Review](/docs/en/code-review-costs) when a pull request opens and at each push.

A rule can also read other [classifiers](/docs/en/approvals-classifiers). For `claude/diff` and custom classifiers, each [run that calls a model](/docs/en/approvals-classifiers) is billed. To limit each run of a custom classifier, set its [`budget`](/docs/en/approvals-classifiers) key.

### Limit what a policy costs

To cap what your organization pays for the Code Reviews and classifier runs that a policy starts, set a spend limit. Set any of these limits at [**Organization settings > Usage**](https://claude.ai/admin-settings/usage), which takes an Owner role:

* **Your organization's spend limit for usage credits**: covers Approvals
* **Code Review's spend limit**: covers a policy's reviews together with Code Review's other reviews. Under **Services**, open the **Claude Code Review** row's menu and select **Edit spend limit**
* **Classifier runs' spend limit**: under **Services**, open the Approvals row's menu and select **Edit spend limit**. The row has no limit when it appears

On that page, the **Claude Code Review** row under **Services** can start without a limit:

* **The row shows a dash where the limit goes**: a monthly limit is set for you when a policy's first billed review starts. Change it once the amount shows
* **Code Review was turned on before your policy**: the row has no limit until you set one

If a reseller bills your organization, ask your reseller for a limit.

When Code Review reaches its limit [for your organization](/docs/en/code-review-costs) or [for a repository](/docs/en/code-review-costs), a check that needs Claude's review can stop passing. Raise the limit or wait for it to reset.

## Turn off Approvals

You can turn off Approvals for one repository, for a GitHub organization, or for your whole Claude organization.

> [!WARNING]
>
> Suspend or uninstall the Claude GitHub App, or unlink your GitHub organization, only after you turn off Approvals. If you take any of those steps first, a required **Claude Approvals** check can block merges. GitHub can also continue to count Claude's approving reviews that are left on open pull requests.

Follow this order:

1. **Check how GitHub treats stale approvals**: where GitHub requires approvals, turn on [**Dismiss stale pull request approvals when new commits are pushed**](/docs/en/approvals-github-rules). Otherwise, GitHub can continue to count Claude's approving review after a new push, until you dismiss the review in the last step.
2. **Stop requiring the check**: in GitHub, remove **Claude Approvals** from the required checks of each branch protection rule and ruleset.
3. **Turn Approvals off**: choose how (section: Ways to turn off Approvals), by the scope that you want.
4. **Dismiss Claude's reviews**: on open pull requests that Claude approved, dismiss that review in GitHub.

To keep Approvals on and stop the check from blocking, first stop requiring it on branches other than the default branch. Then put `mode: observe` in every policy file in the repository. If you have an [organization policy](/docs/en/approvals-policy), exclude the repository from it: in the policy's config repository, add `"!org:<repository>/**"` to the `paths` of every organization rule. The check then [normally stops blocking](/docs/en/approvals-pull-requests), and classifiers still run and bill.

### Ways to turn off Approvals

The following table shows how to turn off Approvals for a repository or an organization:

| Scope | How to turn off Approvals |
| :- | :- |
| One repository, without an Owner or Claude Ship admin | Delete every policy file from the default branch. If you have an [organization policy](/docs/en/approvals-policy), also add `"!org:<repository>/**"` to the `paths` of each of its rules, in its config repository |
| A GitHub organization, or a repository whose **Edit** dialog shows **Claude Approvals** | With an [Owner role](/docs/en/server-managed-settings) or the [Claude Ship Admin permission](/docs/en/claude-ship), go to [**Organization settings > Claude Ship**](https://claude.ai/admin-settings/claude-ship), click **Edit** on its row, and turn off **Claude Approvals** |
| The whole Claude organization | With an Owner role or the Claude Ship Admin permission, go to [**Organization settings > Claude Ship**](https://claude.ai/admin-settings/claude-ship) and click **Block globally** in the **Approve** row. To turn it back on, click **Allow policy files** in the same row |

After you turn off Approvals for the whole Claude organization, it stays off when a policy file merges later. If you're turning off Code Review too, turn off Approvals first, because a policy can start billed reviews where Code Review is off.

## Related resources

* [Claude Approvals policy file reference](/docs/en/approvals-policy): keys and an example policy
* [Approvals and your GitHub rules](/docs/en/approvals-github-rules): what can merge without a person, and who can change the policy
* [Troubleshoot Claude Approvals](/docs/en/approvals-troubleshooting): when no check appears, or the check refuses a policy file


Source: https://code.claude.com/docs/en/approvals-pull-requests

# Work with Claude Approvals on a pull request

> Find what a Claude Approvals check title means and what to do next, use the comment commands, and handle pull requests from Claude and from forks

Where [Claude Approvals](/docs/en/approvals) is on, it adds a check named **Claude Approvals** to the pull requests that it evaluates. The check reports who still has to approve the pull request, following a [policy file](/docs/en/approvals-policy) in the repository. Where your repository requires the check, GitHub can block the merge until it passes. If your pull request has no check, for example because it's a draft, see [No Claude Approvals check appeared](/docs/en/approvals-troubleshooting).

## Get your pull request through Claude Approvals

Approvals evaluates your pull request after events such as a push or an approval. It reports the result in two places on the pull request:

* **The Claude Approvals check**: in the list of checks at the bottom of the **Conversation** tab. The text beside its name, called its title, gives the approval status, such as **Waiting on human review from any person (1/2)**
* **Claude's comment**: in the conversation, with the reasons for the result. Approvals edits the same comment as the result changes, so it stays where it first appeared

To get to a passing check:

1. **Read the approval status**: the check's title says where your pull request stands, for example who still has to approve
2. **Do what the status calls for**: find the title (section: Find your approval status and what to do next) to see what that is. For example, ask someone with write access to approve, fix the findings that Code Review posted, or wait for a review to finish
3. **Read the status again**: the title can change at the next evaluation, such as when someone approves or you push. After a push that changes the diff, [earlier approvals can stop counting](/docs/en/approvals-policy)
4. **Merge**: once the check passes, merge as your repository's GitHub rules allow. Where the policy allows it, Claude can also post an approving review

## Find your approval status and what to do next

The **Claude Approvals** check gives your pull request's approval status in its title, the text beside its name in the list of checks. Find your check's title in these tables to see what it means and what to do next.

For any other title, open the **Claude Approvals** check's summary, which gives the cause and the next step. To find who maintains the policy file, `.claude/approvals.yml`, see who last changed it on the default branch.

### Approvals waits for people

With these titles, Approvals is waiting for a person. Outside observe mode, GitHub lists the **Claude Approvals** check among its pending checks, marked **Action required**.

| Title | What to do |
| :- | :- |
| **Waiting on human review from any person (1/2)** | Ask someone with write access to approve. The numbers are the approvals counted so far and the approvals that the policy asks for, and the author usually [counts as one](/docs/en/approvals-policy) already. The title can omit "from any person", or name the people or the team that a rule asks for. If the title names people or a team without "any person", the numbers count only their approvals |
| **Claude's approval still stands; dismiss it** | [Dismiss Claude's review](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/dismissing-a-pull-request-review), or ask someone who may dismiss reviews on the branch. GitHub didn't let Approvals dismiss it |

To see **Claude's approval still stands; dismiss it** less often, ask a repository admin to turn on [**Dismiss stale pull request approvals when new commits are pushed**](/docs/en/approvals-github-rules). GitHub then dismisses everyone's earlier approvals on most pushes, so reviewers may have to [approve again](/docs/en/approvals-policy).

### Approvals waits for Code Review or a classifier

With these titles, Approvals needs an answer from [Code Review](/docs/en/code-review-pull-requests) or a [classifier](/docs/en/approvals-classifiers):

| Title | What to do |
| :- | :- |
| **Waiting for Code Review**, **Waiting for repo/change\_risk**, **Waiting for classifiers** | Wait for the result |
| **A classifier had no result**, **A classifier has not run**, or a name in place of "A classifier", as in **repo/change\_risk has not run** | Rerun the Claude Approvals check (section: Comment commands for Approvals). See [what a rule sees without an answer](/docs/en/approvals-classifiers) |

### A rule or a policy file keeps Approvals from passing

With these titles, a rule holds the pull request or the policy needs a fix:

| Title | What to do |
| :- | :- |
| **Held by Code Review's findings** | Fix the findings that Code Review posted on the pull request, then push. If the policy's [`findings`](/docs/en/approvals-policy) list names you, you can resolve the findings' threads. If the **Claude Approvals** check is still held after you resolve them, push a fix |
| **Held by** and a rule's purpose in quotes, **Held by a policy rule** | Ask whoever maintains the policy file what the rule in the check's summary needs, then push a fix |
| **No rule applies to** and a file's name in quotes, **No rule applies to a changed file** | Ask whoever maintains the policy file for a rule with no `if` that covers the file. Rerun the check once that rule merges |
| **This change breaks a policy file**, **Default branch policy file cannot be used** | [Fix the policy file](/docs/en/approvals-troubleshooting) |

A failed Code Review from an earlier commit can still hold the check after you push a fix. If no new review starts, post a new comment with only [`@claude review`](/docs/en/code-review-pull-requests), which takes write access.

### Approvals passed or nothing ran

With these titles, Approvals passed or didn't evaluate the pull request:

| Title | What to do |
| :- | :- |
| **Passed; no approval from Claude** | If GitHub requires an approval, ask a person |
| **Nothing ran, not blocking: no file is covered** | If someone should review the files that the pull request changes, ask whoever maintains the [policy file](/docs/en/approvals-policy) to cover them |
| **Observe mode ended: not evaluated yet** | Push a commit or rerun the Claude Approvals check (section: Comment commands for Approvals). If it passes, a pull request with auto-merge on can merge at once |

If you see **Passed; no approval from Claude**, check for causes such as these:

* A rule says `claude: comments`
* A changed file has no rule, or is a [symlink, submodule pointer, or `.gitattributes` file](/docs/en/approvals-policy)
* `claude[bot]` opened the pull request, unless the Claude Approvals GitHub App (section: Pull requests that Claude opens) is installed and linked

## Approvals in observe mode

In observe mode, the **Claude Approvals** check ends neutral, which GitHub counts as passing, with a title that starts **(observe mode)**.

The check can wait, fail, be withheld, or be missing in cases such as these:

| Case | What the check does |
| :- | :- |
| The pull request changes a policy or classifier file | It can wait for one person, who can be the author. It fails if the change breaks one of those files |
| The default branch's policy file can't be used | It fails until you [fix the policy file](/docs/en/approvals-troubleshooting) |
| The title says Withheld | Approvals holds back a passing check, for example because another open pull request has the same latest commit. Read the check's summary for what clears it |
| The pull request targets another branch than the default | No check appears, unless the pull request changes a policy or classifier file |

## Comment commands for Approvals

To use a command, post it as a new comment on the pull request. You need write access to the repository. A 😕 reaction on your comment means that the command wasn't carried out in full.

| Command | What it does |
| :- | :- |
| `@claude approvals rerun` | Evaluates the latest commit again. Classifiers can run again, and are billed. Put it alone on the comment's first line. On a fork's pull request, read the change first, then add the latest commit's full SHA and make that the comment's only text (section: Pull requests from forks and outside contributors) |
| `@claude approvals rerun <classifier>` | Can rerun one classifier. Each run is billed |
| `@claude approve` | Can count as your approval of the latest commit, for the **Claude Approvals** check. To name a commit, add its full SHA, which a pull request from a fork requires. Make it the comment's only text |
| `@claude approvals resolve <ids>` | Can close the findings with those IDs, if the policy's [`findings`](/docs/en/approvals-policy) list names you. Put it alone on the first line, with one to eight finding IDs such as `f-1a2b3c4d` |

Approvals can also act on `@claude approvals rerun` from a GitHub App's bot account. That comment starts an evaluation, where classifiers can run and are billed, and doesn't vouch for a fork's commit (section: Pull requests from forks and outside contributors).

Comment `@claude approve` on your own pull request when the check's summary says that you [don't count as an approval](/docs/en/approvals-policy). To withdraw that approval, edit or delete each of your `@claude approve` comments. Approvals doesn't count an edited comment as an approval, so to approve again, post a new comment.

### Rerun one classifier

You can rerun [Code Review](/docs/en/code-review) or a [custom classifier](/docs/en/approvals-classifiers) that your policy uses. Comment `@claude approvals rerun <classifier>` on a non-draft pull request outside observe mode (section: Approvals in observe mode). On a fork's pull request, vouch for the latest commit first (section: Pull requests from forks and outside contributors). Put the command alone on the comment's first line, as in these examples:

* **Code Review**: `@claude approvals rerun claude/code_review`
* **A custom classifier**: `@claude approvals rerun repo/change_risk`

One comment can start more than one run, such as when `.claude/classifiers/` folders in several subdirectories each define the classifier that you name. Each run is billed. The classifier's earlier answer can count until the new one arrives, so a pull request with a passing **Claude Approvals** check can merge before the rerun finishes.

After [three answers on the same diff](/docs/en/approvals-classifiers), a custom classifier normally repeats its last answer when you rerun it. To let it run again, push a commit that changes the diff.

## Pull requests from Claude, forks, and outside contributors

Before Claude can approve a pull request that `claude[bot]` opened, you need a second GitHub App. A pull request from a fork, or from a person without write access, can need a maintainer.

### Pull requests that Claude opens

Until you add a second GitHub App, the **Claude Approvals** check on a pull request that `claude[bot]` opened can pass with the title **Passed; no approval from Claude**.

To get Claude's approval on those pull requests, add a second app:

1. **Install it**: ask an owner of your GitHub organization to install the [Claude Approvals GitHub App](https://github.com/apps/claude-approvals/installations/new) on the repository.
2. **Link it**: ask an Owner or [Claude Ship admin](/docs/en/claude-ship) who also owns the GitHub organization to [link the app to your Claude organization](https://claude.ai/settings/claude-approvals/github/finish). If they can't link it, contact [Anthropic support](https://support.claude.com).

Then rerun the check (section: Comment commands for Approvals) on an open pull request that `claude[bot]` opened. Leave the required check's source as it is, because the [Claude GitHub App](https://github.com/apps/claude) still reports the check.

### Pull requests from forks and outside contributors

On a fork's pull request, Approvals can wait for a maintainer, meaning someone with write access:

* **Until a maintainer vouches for a commit**: no classifier's answer counts, Code Review's included. Where a rule depends on one, the **Claude Approvals** check's title can read **No classifier result counts on this commit**.
* **To vouch for a commit**: outside observe mode, if you have write access, read the change. Then comment `@claude approvals rerun` followed by the latest commit's full SHA, as the comment's only text. Classifiers can then run for that commit. If you omit the SHA, the command can cover the commit that was latest when you commented.
* **A pass waits for a maintainer**: this applies outside observe mode, if a rule covers a changed file. On a fork's pull request, or one opened by a person without write access, the check can pass only after a maintainer other than the opener approves, separately from vouching
* **A rule with `"!pr/authors"`**: a maintainer who isn't a [known author](/docs/en/approvals-policy) can approve to fill a seat that excludes authors. If the check's title reads **Cannot tell who wrote this change**, follow the steps in the check's summary

## Related resources

* [Claude Approvals](/docs/en/approvals): what a policy is and what it affects
* [Troubleshoot Claude Approvals](/docs/en/approvals-troubleshooting): when no check appears, or the check doesn't pass
* [Claude Approvals policy file reference](/docs/en/approvals-policy): the keys that a check's summary names


Source: https://code.claude.com/docs/en/approvals-github-rules

# Claude Approvals and your GitHub rules

> See how the Claude Approvals check works with required reviews, CODEOWNERS, and merge queues, what can merge without human review, and who can change a policy

[Claude Approvals](/docs/en/approvals) adds a check to the GitHub pull requests that it evaluates. The check reports who has to approve a pull request, following a [policy](/docs/en/approvals-policy), a file in your repository. The check blocks a merge only where you make it a required check in GitHub, and your branch rules decide what merges.

If you administer a repository or review its security, check how your policy and your GitHub settings work together before you [enforce the policy](/docs/en/approvals-setup):

* **Merges without human review**: the settings that allow them, and how to require approval from a person other than the authors
* **Required reviews and CODEOWNERS**: how GitHub's own review rules count Claude's approving review, and what to set
* **Auto-merge and merge queues**: what can merge without anyone acting
* **Who can change or loosen a policy**: who can edit the policy file, stop requiring the check, or steer a classifier's answer

## Merges without human review

A pull request can merge without human review if the **Claude Approvals** check is optional in GitHub or the policy is in [observe mode](/docs/en/approvals-pull-requests). After you require the check and enforce the policy, a pull request can still merge without human review. Causes include the following:

* `seats: 0`
* `seats: 1`, which the author can fill
* A [`from` list](/docs/en/approvals-policy) that admits bots
* A machine user, a user account that a script or an agent drives, which [can count as a person](/docs/en/approvals-policy)
* A [`reuse`](/docs/en/approvals-policy) that keeps seats after a push
* Files that no rule covers, where GitHub counts the neutral result as passing
* An open pull request that still has its neutral check from observe mode, which GitHub counts as passing. [Rerun the check](/docs/en/approvals-setup) on it before it merges or enters a merge queue (section: Auto-merge and merge queues)
* A [classifier's](/docs/en/approvals-classifiers) answer that you use in the `if` condition of a rule or an override, or in a `reuse` condition, because a pull request's text can steer (section: Classifier answers that a pull request can steer) it. To limit what a steered answer can change, add a rule that excludes authors

A push directly to the default branch gets no check. Require pull requests there in GitHub.

Claude's [approving review](/docs/en/approvals) can meet a GitHub branch rule that requires one approval.

### Ask for a person who isn't an author

To make the **Claude Approvals** check require approval on every path from one person other than the authors, add this file's rule to a root [policy file](/docs/en/approvals-policy) that you [enforce](/docs/en/approvals-setup):

```yaml theme={null}
# .claude/approvals.yml
version: 1
rules:
  - purpose: "A change takes one person who isn't an author."
    paths: ["**"]
    nested: inherit
    verdict:
      claude: comments
      seats: [{ count: 1, from: [humans, "!pr/authors"] }]
    advisory: [claude/code_review]
```

Each part of that rule does a job:

| Part of the rule | What it does |
| :- | :- |
| No `if` or `override` | No classifier's answer changes the rule |
| `claude: comments` | Approvals doesn't post Claude's approval |
| `nested: inherit` | The rule also applies under [policy files in subdirectories](/docs/en/approvals-policy). A parent policy file can bypass it with [`nested: bypass`](/docs/en/approvals-policy) |
| `humans` | A [machine user](/docs/en/approvals-policy), a user account that a script or an agent drives, can fill this seat. To keep one out, add its login, as in `[humans, "!pr/authors", "!acme-ci"]` |
| `"!pr/authors"` | Excludes the pull request's [known authors](/docs/en/approvals-policy). On a fork's pull request, Approvals can miss who pushed |
| `advisory` | [Keeps automatic Code Reviews](/docs/en/approvals) |

For paths that need more people, copy the rule, narrow `paths`, and raise `count`.

## Required reviews and CODEOWNERS

The following table shows how GitHub's review settings work with your Approvals policy, and what to set:

| GitHub setting | How it works with Approvals | What to do |
| :- | :- | :- |
| Required approvals | GitHub can count Claude's approving review as one approval. GitHub doesn't count an author who fills a seat, or an [`@claude approve`](/docs/en/approvals-pull-requests) comment | Where you require the **Claude Approvals** check, require no more than one approval in GitHub, and ask for more people in `seats`. Otherwise a pull request can stay blocked after the **Claude Approvals** check passes |
| CODEOWNERS | A branch rule can require a Code Owner's review | To name owners in your policy, use a [people list](/docs/en/approvals-policy) in `seats` on their paths |
| Stale approvals | Claude posts its approving review on one commit, and GitHub can continue to count that review until it's dismissed. Approvals normally asks GitHub to dismiss the review when Approvals evaluates the next push, and GitHub can [refuse](/docs/en/approvals-pull-requests) | Where GitHub requires approvals, turn on **Dismiss stale pull request approvals when new commits are pushed** or **Require approval of the most recent reviewable push** |

## Auto-merge and merge queues

If you use GitHub auto-merge or a merge queue with a policy that doesn't require a person's approval, a change can merge without anyone acting. To have the check ask for a person who isn't an author on every path, add this rule, and require the **Claude Approvals** check.

Approvals doesn't evaluate the commits that a merge queue creates:

* **The queue's commits**: Approvals normally marks them as passed, with the title **Stamped for merge queue**. If the pull request was last evaluated in [observe mode](/docs/en/approvals-pull-requests), the commit's check normally ends neutral, which GitHub counts as passing, and the title starts **(observe mode)**
* **Entry to the queue**: GitHub's own rule decides it, normally after the pull request's required checks pass. A pull request can also enter while the check is still running. If the check doesn't pass after that, remove the pull request from the queue
* **Pull requests that were only observed**: after you start enforcing the policy, [rerun the check](/docs/en/approvals-setup) on each open pull request before you queue it. If you queue a pull request before you rerun the check, it can merge without meeting the policy
* **The app's permission**: ask an owner of your GitHub organization to accept the Claude GitHub App's [**Merge queues** permission](/docs/en/github-actions). Without it, the queue's commits get no check, so where GitHub requires the check, entries wait

## Who can change or loosen a policy

A policy is a file in your repository, so your GitHub permissions decide who can change it.

| Who | What they can do |
| :- | :- |
| Anyone who can merge into the default branch | Change a policy file. A policy file is a [protected file](/docs/en/approvals-policy): a pull request that changes it can need a person with write access, who can be the pull request's author. A [machine user](/docs/en/approvals-policy) counts as a person |
| Anyone who can create a `claude-config` repository in your GitHub organization, or push to the default branch of your [config repository](/docs/en/approvals-policy) | Set the organization's rules, or bypass your repository's rules with `nested: bypass` |
| An Owner role in the Claude organization | Pick another config repository, or turn off the organization policy |
| A GitHub repository admin | Stop requiring the **Claude Approvals** check in the repository's own branch rules |
| A [Claude Ship admin](/docs/en/claude-ship) | Turn off the organization policy, or [turn off Approvals](/docs/en/approvals-setup) |
| Anyone who can bypass every rule that requires the check | Merge past the check |
| An [Owner role](/docs/en/server-managed-settings) in the Claude organization | [Turn off Approvals](/docs/en/approvals-setup) for a GitHub organization, a repository whose **Edit** dialog shows **Claude Approvals**, or the whole Claude organization |

### Classifier answers that a pull request can steer

Approvals applies the policy files and your classifier definitions from the default branch. A pull request's [author's text](/docs/en/approvals-classifiers) can steer a classifier's answer.

Where a rule's `if`, an override's `if`, or a `reuse` condition reads an answer, a steered answer can lower what the pull request needs. To ask for one person who isn't an author on every path, add this rule.

## Related resources

* [Set up Claude Approvals](/docs/en/approvals-setup): enforce a policy and require the **Claude Approvals** check
* [Claude Approvals policy file reference](/docs/en/approvals-policy): seats, people lists, and protected files
* [Claude Approvals classifiers](/docs/en/approvals-classifiers): what a classifier's run can read and change


Source: https://code.claude.com/docs/en/approvals-policy

# Claude Approvals policy file reference

> Reference for the Claude Approvals policy file, `.claude/approvals.yml`: its keys, how rules combine, how approvals count, and an example policy.

A policy file, `.claude/approvals.yml`, tells [Claude Approvals](/docs/en/approvals) who has to approve a pull request and when Claude may approve it.

> [!NOTE]
>
> To find out what the title of the **Claude Approvals** check on your pull request means, see [Work with Claude Approvals on a pull request](/docs/en/approvals-pull-requests).

## How a policy file works

A policy file is a list of rules. Each rule names the files that it's about, in `paths`, and says what a pull request that changes them needs:

* **`seats`**: how many people have to approve
* **`claude`**: whether Claude `approves`, `comments`, or `blocks`
* **`override`**: another verdict, which replaces the rule's own while its `if` is true

This policy file is the one that [Set up Claude Approvals](/docs/en/approvals-setup) starts from. It asks for two people to approve a change, or one person when Claude's review passes. In both cases, the pull request's author can count as one person:

```yaml theme={null}
# .claude/approvals.yml
version: 1
mode: observe
rules:
  - purpose: "A change takes two people. When Claude's review passes, one is enough and Claude approves."
    paths: ["**"]
    verdict: { claude: comments, seats: 2 }
    override:
      - { if: "claude/code_review = pass", verdict: { claude: approves, seats: 1 } }
  - purpose: "A change in a .claude folder takes two people."
    paths: ["**/.claude/**"]
    nested: inherit
    verdict: { claude: comments, seats: 2 }
```

Each line of that file does one job:

| Line | What it does |
| :- | :- |
| `mode: observe` (section: Top-level keys) | The **Claude Approvals** check shows what the rules would decide. Delete the line to enforce them |
| `purpose` | Says why the rule exists |
| `paths: ["**"]` | The first rule matches every file |
| `verdict` | Two people have to approve, and the author can count as one. Claude comments and doesn't approve |
| `override` | While [`claude/code_review`](/docs/en/approvals-classifiers) reads `pass`, one person, who can be the author, is enough and Claude can approve |
| `paths: ["**/.claude/**"]` | The second rule matches the files under any `.claude/` directory, which include the policy file |
| `nested: inherit` (section: Policy files in subdirectories) | Once you enforce the policy, keeps the second rule in force in subdirectories that have their own policy file |

A file under `.claude/` matches both rules. Approvals takes the strictest of the verdicts that apply (section: How rules combine into one verdict), so once you enforce the policy, a change to that file needs two people, because the second rule has no `override`.

## Where to put a policy file

Save the policy file as `.claude/approvals.yml` in your repository's root, and merge it into the default branch. Approvals reads policy files from the default branch, so the file's rules apply once it's merged.

You can also name the file `.claude/approvals.yaml`, which Approvals reads where the `.yml` file is absent.

### When a change to a policy file takes effect

While a change to a policy file is in an open pull request, Approvals can check the changed file for errors, and applies none of its rules. The rules on the default branch decide for that pull request.

Once the change merges, new pull requests get the new rules, and open ones get them from their next evaluation. Approvals can read the earlier copy for a few minutes more. To evaluate an open pull request now, comment [`@claude approvals rerun`](/docs/en/approvals-pull-requests).

### Policy files in subdirectories

To give a directory its own rules beside the root policy file, add a `.claude/approvals.yml` inside it, such as `services/billing/.claude/approvals.yml`.

For each changed file, Approvals walks up from that file's directory. The deciding policy file is the first enforcing one that covers the changed file and contains a rule with a `verdict` key that applies (section: How rules combine into one verdict) to that file.

* **The nearest policy file decides**: it can ask for less than the root policy file. Above it, rules marked `nested: inherit` still count. A parent policy file can bypass it (section: How rules combine into one verdict) with `nested: bypass`.
* **`paths` start at the directory**: in `services/billing/.claude/approvals.yml`, write `api/**` to match the files under `services/billing/api/`
* **`locals` reach down**: in a policy file, you can use the locals of the policy files above it
* **Each policy file has its own `mode`**: while the root policy file observes, none of its rules count under a directory's enforcing policy file, the `nested: inherit` rules included
* **Some custom classifiers go only under `advisory`**: that's a classifier whose [`tools`](/docs/en/approvals-classifiers) list `reviewers` or `labels`, or that has an [input](/docs/en/approvals-classifiers) with no `merge`. List it in an enforced rule with no `if`. If a rule reads its result, the check on pull requests under a directory's policy file can read **Cannot evaluate: classifier outside advisory**

## Policy file syntax

Follow this syntax in every part of a policy file:

* **Keys and fixed values**: write keys, and fixed values such as `observe` and `approves`, in lower case. Approvals refuses a file that has an unknown key
* **Purposes, patterns, and conditions**: put double quotes around every purpose, `paths` pattern, and condition
* **`!` items**: put double quotes around each `"!"` item outside a condition, and single quotes around one inside a condition. Approvals refuses a file that has an unquoted `!` item
* **YAML**: keep the file to one YAML document, or Approvals refuses the file. Anchors, aliases, and `!!` tags get at least a warning

## Top-level keys

Write these keys at the top level of the file:

| Key | Required | Values | Default | Description |
| :- | :- | :- | :- | :- |
| `version` | Yes | `1` | | The schema version, as a bare number |
| `rules` | Yes | List of rules (section: Rule keys) | | Rule order doesn't matter |
| `mode` | No | `enforce`, `observe` | `enforce` | `observe` shows what the rules would decide and holds for every rule in the file. For the checks that still aren't neutral, and for pull requests into other branches, see [Approvals in observe mode](/docs/en/approvals-pull-requests) |
| `nested` | No | `overwrite`, `inherit`, `bypass` (section: Organization rules and repository rules) | `overwrite` | The default for this file's rules. See Policy files in subdirectories |
| `run` | No | `sequential`, `parallel` | `sequential` | The default for this file's rules. See [When a classifier runs](/docs/en/approvals-classifiers) |
| `locals` | No | Map of names to values | | Values to reuse. See `locals` and `use` |

## Rule keys

To add a rule to your policy file, give the rule the `purpose` and `paths` keys, and at least one of the `verdict`, `advisory`, and `findings` keys.

You can write these keys on a rule:

| Key | Type | Default | Description |
| :- | :- | :- | :- |
| `purpose` | One line of text | Required | Why the rule exists |
| `paths` | List of patterns | Required | The changed files that the rule matches |
| `verdict` | Map | | What Claude does and who has to approve |
| `if` | Condition | `true` | The rule applies only while the condition is true |
| `override` | List | | Other verdicts, each under a condition |
| `advisory` | List of classifiers | | Classifiers that run and decide nothing |
| `reuse` | Condition or map | | Which earlier approvals (section: Earlier approvals after a new push) and [classifier answers](/docs/en/approvals-classifiers) still count after a push that changes the diff |
| `findings` | Map | No list | Who may close a classifier's finding |
| `use` (section: locals and use) | List of `"@name"` | | Locals whose keys are copied into the rule |
| `mode` | `enforce`, `observe` | The file's | Only an enforced rule applies to or covers (section: How rules combine into one verdict) a file |
| `nested` | `overwrite`, `inherit`, `bypass` | The file's | `inherit` keeps the rule in force under the policy files below. On a rule with a `verdict`, `bypass` (section: Organization rules and repository rules) applies the rule in place of their rules and this file's `overwrite` rules |
| `run` | `sequential`, `parallel` | The file's | Whether the rule's own classifiers start in turn or together |

### `paths`

Write each pattern as a path from the directory that holds the `.claude` folder. A moved file counts at its old path and its new one.

| Pattern | Matches |
| :- | :- |
| `*` | Any characters within one folder |
| `**` | Any number of folders, dot folders too. It has to be a whole segment, as in `**/*.go` |
| `{a,b}`, `[ab]`, `?` | Alternatives, one character of a set, and any one character |
| `infra/**` | Every file in the folder. A bare `infra` matches no file in it, and `infra/` is refused |
| `*.md` | Markdown files beside the policy file's `.claude` folder. For any depth, write `**/*.md` |
| `"!docs/**"` | Takes the files out of this rule only. A rule needs at least one pattern with no `!` |

### `if`

Write a condition as `true`, `false`, or one double-quoted string with a fact's or a classifier's name on the left, such as `"pr/files_changed > 50"`.

* **Operators**: `=`, `!=`, `<`, `<=`, `>`, `>=`
* **Joining**: `AND` and `OR` in capitals. Use parentheses to mix the two.
* **Lists**: write `ANY` or `ALL` before `pr/authors` and `pr/approved_by`. Where the condition leads to a lighter verdict, use `ALL`: with `ANY`, one listed author relaxes the rule for everyone else's commits. Where it leads to a stricter one, use `ANY`: with `ALL`, one unlisted author switches it off. To test for an empty list, write neither, as in `"pr/approved_by = empty"`.
* **Quotes**: single quotes around a login, a branch pattern, or a whole `!` item in a list of people (section: People lists), as in `"ANY pr/authors = [humans, '!acme/interns']"`. No quotes around a team, a `bot:` name, or a fact without a `!`, as in `"ALL pr/authors = ['ana-acme', acme/payments]"`
* **Classifiers**: `claude/code_review = pass`, `repo/change_risk <= medium`, and the other forms under [Read a classifier's answer from a rule](/docs/en/approvals-classifiers)

A fact comes from the pull request or its repository:

| Fact | Example | Holds |
| :- | :- | :- |
| `pr/files_changed`, `pr/files_added`, `pr/files_removed` | `"pr/files_changed > 50"` | Counts over the whole pull request |
| `pr/diff_lines` | `"pr/diff_lines <= 20"` | Changed lines in the whole pull request. One binary file, such as an image, can put the count above any number that you set |
| `rule/files_changed`, `rule/files_added`, `rule/files_removed` | `"rule/files_changed = pr/files_changed"` | Counts among the files that this rule's `paths` match |
| `pr/authors` | `"ALL pr/authors = bot:dependabot"` | The known authors: accounts that wrote or pushed a commit, and the account that opened the pull request. For commits from cloud sessions, see People lists |
| `pr/opened_by` | `"pr/opened_by = acme/release"` | The account that opened the pull request. After someone else pushes to a bot's pull request, an override on `pr/opened_by = bot:dependabot` stops lowering what the rule asks for |
| `pr/approved_by` | `"ANY pr/approved_by = acme/security"` | Accounts with write access that approved the current diff, except authors and Claude. A bot counts only if the people list (section: People lists) on the right of the condition includes it. Also takes `= empty` and `!= empty`, with no `ANY` or `ALL` |
| `pr/base` | `"pr/base = 'release/**'"` | The branch that the pull request targets |
| `settings/repo_visibility` | `"settings/repo_visibility = public"` | The repository's visibility: `public`, `internal`, or `private`. |

If you give a rule an `if` key, add a second rule for the same files, with a `verdict` key and no `if` key. The second rule still applies (section: How rules combine into one verdict) when the condition is false.

In this example, a pull request that changes more than 50 files takes two people, and a smaller one takes one:

```yaml theme={null}
# in .claude/approvals.yml, under rules
  - purpose: "A large change takes two people."
    paths: ["src/**"]
    if: "pr/files_changed > 50"
    verdict: { claude: comments, seats: 2 }
  - purpose: "Every change takes one person."
    paths: ["src/**"]
    verdict: { claude: comments, seats: 1 }
```

### `verdict`

A `verdict` says what Claude does and who has to approve. In a rule's `verdict`, write `claude`, and write `seats` unless `claude` is `blocks`.

| Field | Values | Description |
| :- | :- | :- |
| `claude` | `approves`, `comments`, `blocks` | `approves`: Claude can post an approving review once the **Claude Approvals** check passes, if every rule that applies says so and every changed file is covered (section: How rules combine into one verdict). `comments`: Claude withholds its approval. `blocks`: the check fails |
| `seats` | `0` to `16`, or a list of up to eight sets | How many accounts the rule requires. The author can be one of them. A number `N` is short for `[{ count: N, from: humans }]`. Refused with `claude: blocks` |
| `max_age` | A whole number and `s`, `m`, `h`, or `d`, from `1m` to `83d` | How long an evaluation's results count. After that, the check fails with the title **Results are older than the policy allows** |

Give each set in `seats` a `count`, from `1` to `16`, and a `from`, which is a people list (section: People lists). Every set has to be filled, and one person can fill a seat in several sets.

### People lists

A people list names accounts. Write one as a set's `from` under `seats` (section: verdict), or under `findings`, as one item or as a list in brackets. Only accounts with write access to the repository count.

| Item | Means |
| :- | :- |
| `humans` | Every person, authors included. A machine user, which is a user account that a script or an agent drives, counts as a person. The `claude` user account, which Claude's cloud sessions commit as, doesn't |
| `bots` | Every bot and GitHub App, Claude's apps and `github-actions` included |
| `everyone` | `humans` and `bots` together. Write it alone, with no brackets |
| `nobody` | Nobody. Write it alone, under `findings` only |
| `ana-acme` | One login. In a condition, put it in single quotes |
| `acme/payments` | A team of the repository's GitHub organization |
| `bot:dependabot` | One bot, with no `[bot]` suffix. `bot:claude` means Claude's apps |
| `pr/authors`, `pr/opened_by` | The accounts that the fact holds |
| `"!pr/authors"` | Takes accounts away. Quote it, with single quotes in a condition, and put it beside an item with no `!` |

If a set's `from` list includes Claude, for example through `bots`, `everyone`, or `bot:claude`, and every applicable verdict says `approves`, Approvals can count Claude toward that set. The **Claude Approvals** check can then pass without human review.

In a condition (section: if) on `pr/authors`, `bot:claude` can match Claude's apps. On github.com, it can also match commits that a [cloud session](/docs/en/claude-code-on-the-web) made and signed. With `ALL`, the list also has to include every other account in `pr/authors`, such as the person who opened the pull request. The condition then matches pull requests that those accounts wrote without Claude too.

> [!WARNING]
>
> Anyone with write access can have a cloud session commit code of their choice, and that commit can match `bot:claude`. Approvals can't tell whose cloud session made a commit.

### `override`

An override changes its rule's verdict while the override's own `if` is true. Approvals reads the `override` list from the top, and the first true override applies.

| Key | Required | Description |
| :- | :- | :- |
| `if` | Yes | A condition (section: if) |
| `verdict` | At least one of these three | Each field that it writes replaces the rule's. `seats` is replaced as a whole |
| `reuse`, `findings` | At least one of these three | Replaces the rule's whole value |
| `purpose`, `use` | No | As on a rule. Here `use` can copy `verdict` and `findings` |

When an override's `if` reads a classifier, the **Claude Approvals** check normally waits for the classifier's run:

* **The run is still going**: the check stays in progress. It can finish early when the approvals already meet every verdict that the rule could still pick, unless the classifier's `tools` list [`reviewers`](/docs/en/approvals-classifiers). With a policy file in a subdirectory, list such a classifier only under `advisory` (section: Policy files in subdirectories)
* **You [reran one classifier](/docs/en/approvals-pull-requests)**: its earlier answer can count until the new one arrives
* **The run ended with no answer**: reading stops at that override, and the rule's own `verdict` applies. Put the strict verdict on the rule for this reason.
* **You want to catch a missing answer**: put an override on `= error` or `= incomplete` above the ones that read the answer

> [!WARNING]
>
> A pull request's author can force a classifier's result to `error` or `incomplete`, even after an answer such as `fail`.

In a rule's own `if`, a comparison with no answer fails the check, whoever approves, unless another part of the condition settles it.

### `advisory`

To run classifiers without making a rule depend on their answers, list their names or calls under `advisory`, such as `[claude/code_review, repo/change_risk]`.

To keep Code Review's automatic reviews, list `claude/code_review` under `advisory`, or read it in an `if`, in a rule that matches the files you want reviewed. If a rule that names a classifier has an `if` or is in observe mode, give the rule a `verdict`.

You can be billed for the classifiers that you list under `advisory`:

* **A `repo/` classifier**: each [run](/docs/en/approvals-classifiers) is billed
* **`claude/code_review`**: you can be [billed for a review at each push](/docs/en/approvals-setup), even where Code Review is off or [set to review less often](/docs/en/code-review-setup)

To let Approvals reuse a classifier's earlier review or answer after a push, write a condition for that classifier under `reuse` in an enforced rule. Some pushes can still get a new, billed review.

### `reuse`

`reuse` says which earlier approvals and classifier answers continue to count after a push that changes the diff, under a condition that usually reads [`claude/diff`](/docs/en/approvals-classifiers).

When `claude/diff`'s answer is at most `same_intent` and Claude's review of the new commit passes, this example can keep people's approvals:

```yaml theme={null}
# in .claude/approvals.yml, on a rule
    reuse:
      seats: "claude/diff <= same_intent AND claude/code_review = pass"
```

Write `reuse` in one of these forms:

| Form | Can keep |
| :- | :- |
| `seats: <condition>` | People's approvals |
| `<classifier>: <condition>` | That classifier's earlier answer |
| `reuse: <condition>` | People's approvals, and earlier answers from the classifiers that the rule reads or lists under `advisory` |
| `false` | Nothing, once a push changes one of the rule's files, except what can still count after a push |

To remove the rule's `reuse` value in an override, write `reuse: unset`.

Before you rely on `reuse`, check these cases:

* **Every rule that matches the files**: write `reuse` on each of them
* **When `claude/diff` gives no answer**: a condition that reads it keeps nothing
* **After a dismissal or a force-push**: if the rules on the changed files use the example, an approval stops counting when GitHub dismisses it at a push. It also stops counting after a force-push that changes the diff and replaces the approved commit, as a rebase, amend, or squash does. You can keep those approvals with a `seats` condition whose only classifier is `claude/diff`, such as `"claude/diff <= same_intent"`.
* **Protected files**: if your `reuse` key keeps approvals, a pull request's author can get an approval, then edit a protected file (section: Protected files) and merge that edit without human review. To stop the earlier approval from counting, add a rule for that file (section: Stop reusing approvals after a protected file changes).
* **Earlier authors count too**: if your `reuse` key keeps approvals, authors who counted without approving at an earlier commit can continue to count. Two such authors can meet `seats: 2` without anyone approving. To prevent that, exclude authors in the rule's verdict and overrides, as in `seats: [{ count: 2, from: [humans, "!pr/authors"] }]`.
* **Pushes to other files**: once a policy file has a `reuse` key, a person's approval can still count after a push that changes only files where it couldn't count. Files whose rules name only other approvers are one example.

#### What can still count after a push

Even if your policy file omits the `reuse` key or sets it to `false`, some approvals and answers can still count after a push, including:

* Earlier approvals and answers, if the push changes only files that no rule matches (section: How rules combine into one verdict)
* An approval (section: Earlier approvals after a new push), a Code Review pass, or a `repo/` or `org/` classifier's answer, if the diff returns to the version that it was given on

### `findings`

A classifier can report findings as review threads, and a condition can read their severity as `.severity`. Use `findings` to say who may close a finding, by resolving its thread or with [`@claude approvals resolve`](/docs/en/approvals-pull-requests).

Until a rule's `findings` lists who may close findings, a person's resolve alone doesn't lower `.severity`. A classifier needs no list to close its own finding, as Code Review can when a later review finds it fixed.

This example lets the `acme/leads` team close Code Review's findings, excluding the pull request's authors:

```yaml theme={null}
# in .claude/approvals.yml, on a rule with no if, beside verdict
    findings:
      resolution:
        claude/code_review: [acme/leads, "!pr/authors"]
```

Under `findings`, write `resolution` with one of these values:

| Value | Meaning |
| :- | :- |
| A people list (section: People lists) | One list for every classifier's findings. `resolution: humans` lets people with write access close them, the author included |
| A map of classifier names to lists | A list for each classifier |
| A list of sets, each `{ if, from }` | Each set's `if` condition can read `finding/severity`, as in `{ if: "finding/severity >= high", from: acme/leads }`. When your conditions read only `finding/severity`, the first set whose condition is true decides. End with a set that omits the `if` key |
| `nobody` | A person's resolve alone leaves the finding open. A classifier can close its own findings |

To let people close findings, put a list on a rule that has no `if` and covers the finding's file. Put that rule in the policy file that decides (section: Policy files in subdirectories) for the file. For a resolve alone to count, every list that applies to that file has to admit the person who resolves.

A failed `claude/code_review` is one answer for the whole pull request. Check every changed file under a rule that compares that answer, as in `claude/code_review = pass`:

* **Every file's lists admit the person who resolves**: once every Important finding of the review is closed, it can read `pass`, with no new review
* **One file's lists don't admit the person who resolves, or that file has `nobody` or no list**: that person's resolve leaves the review `fail`. Write a list for that file that admits the person.

Closing a finding changes no code, so people can lower `.severity` and pass a failed review with nothing fixed. Keep the lists short.

### `locals` and `use`

To reuse a value, name it under `locals` at the top of the policy file. Then write `"@name"` where the value belongs, or copy a whole map into a rule with `use`.

In this example, `payments_owner` names one set of people, and `strict` names a whole verdict that the first rule copies with `use`:

```yaml theme={null}
# .claude/approvals.yml
version: 1
locals:
  payments_owner: { count: 1, from: [acme/payments, "!pr/authors"] }
  strict:
    verdict: { claude: comments, seats: [{ count: 2, from: humans }, "@payments_owner"] }
rules:
  - purpose: "The payments API takes two people, one of them a payments owner."
    paths: ["services/payments/api/**"]
    use: ["@strict"]
  - purpose: "Everything else takes two people."
    paths: ["**"]
    verdict: { claude: comments, seats: 2 }
```

Check what a local can hold and where you can use it:

* **What a local holds**: text, a number, `true` or `false`, a list, or one map
* **As a whole value**: write `"@name"` as the value of `paths`, a people list, `seats`, `verdict`, or `override`
* **As a list item**: write `"@name"` as one item of `paths`, a people list, or `seats`
* **Inside a condition**: write the name unquoted, as in `"pr/files_changed > @many"`

The `use` key follows these rules:

* **Keys it copies**: `verdict`, `override`, `if`, `paths`, `reuse`, `advisory`, and `findings`
* **Values you set on the rule**: replace the copied ones key by key inside `verdict`, `findings`, and a `reuse` map, and as a whole for any other key

## How rules combine into one verdict

Approvals takes the strictest of the verdicts that apply: `blocks` outranks `comments`, which outranks `approves`, and every rule's seats have to be filled. Which verdicts apply turns on whether a rule matches, applies to, or covers a changed file:

* **Matches**: a rule matches a changed file when its `paths` include the file and no `"!"` item takes it out
* **Applies**: a rule applies to a changed file when it matches, its `mode` (section: Rule keys) is `enforce`, and its `if` is true or absent
* **Covers**: a rule covers a changed file when it matches, its `mode` is `enforce`, and it has a `verdict`, whatever its `if` says, unless the `if` excludes the repository's visibility

Approvals picks a policy file, then rules, then verdicts:

1. **The policy file**: for each changed file, the nearest enforcing one (section: Policy files in subdirectories) that covers it and contains a rule with a `verdict` key that applies.
2. **The rules**: the ones that apply to each changed file, in that policy file or marked `nested: inherit` in a policy file higher up. If a `nested: bypass` (section: Rule keys) rule with a `verdict` applies, it bypasses the `overwrite` rules in that rule's policy file and all rules in the policy files below it.
3. **Each rule's verdict**: its own, or its first true `override`.
4. **One verdict for the pull request**: the strictest across all changed files. One person can fill a seat in several rules, and the shortest `max_age` applies.

Under an enforced policy, these cases end another way:

| Case | What happens |
| :- | :- |
| No rule covers a changed file | Approvals sets requirements for the covered files only, but can still require one person for a protected file (section: Protected files) |
| No rule covers any changed file | Normally no check appears. If GitHub requires the check on the default branch, it normally ends neutral, with the title **Nothing ran, not blocking: no file is covered**. GitHub counts that as passing |
| The `if` condition is false in every rule that covers a changed file, and the file isn't protected (section: Who has to approve a change to a protected file) | The check fails, with a title such as **No rule applies to "src/app.go"** |
| A file moves between a path that rules cover and one that they don't | Claude comments that Approvals did not run. If GitHub requires the check, you need permission to bypass that requirement to merge |

To avoid these, cover every path with root rules that have no `if`, as the first rule of the starter policy (section: How a policy file works) does.

## How people's approvals are counted

An approval can count when an account with write access gives it in a GitHub review or an [`@claude approve`](/docs/en/approvals-pull-requests) comment. It has to be on the latest commit, or on an earlier one that still counts (section: Earlier approvals after a new push).

### Whether a pull request's author counts

On a pull request that a person with write access opened, the author can fill one seat without approving, in a set that admits them. Except on [a fork's or an outside contributor's pull request](/docs/en/approvals-pull-requests), the author alone can meet `seats: 1`. `seats: 2` can be the author and one more person.

* **Who holds the author's seat**: at the commit that the pull request was opened with, the person who opened it. After a later push, normally the person who both wrote and pushed the latest commit.
* **Later pushes from cloud sessions**: on a pull request that you opened, you can keep the author's seat unless the pull request changes a protected file (section: Protected files). The [cloud session](/docs/en/claude-code-on-the-web) has to make and sign the latest commit, and push it with your github.com account.
* **When nobody holds the seat**: for example, after a push of a commit that one person wrote and another pushed. The **Claude Approvals** check's summary gives the reason, and if you opened the pull request, you can then comment [`@claude approve`](/docs/en/approvals-pull-requests).
* **To exclude authors**: write `seats: [{ count: 1, from: [humans, "!pr/authors"] }]`. In a set of named people, name at least one more than `count`, or an author's own pull request can wait.
* **What `"!pr/authors"` goes by**: the known authors, meaning the accounts that GitHub names as having written or pushed a commit or opened the pull request. It doesn't read `Co-authored-by` lines, and an agent's commits under another account don't make a person an author. On a [fork's pull request](/docs/en/approvals-pull-requests), Approvals can miss who pushed.
* **Bots**: a bot fills the seat only in a set that admits it, on a pull request that it opened and whose latest commit it pushed
* **Machine users**: an agent that works under a user account other than `claude` holds the seat as a person does, and can be the one person that a protected file (section: Protected files) needs. To keep it out, take its login out of the rule's set with `"!"`, as in `[humans, "!acme-ci"]`. For protected files, put that set in a rule whose `paths` name them, marked `nested: inherit`.

### Earlier approvals after a new push

After a push, an earlier approval counts or stops counting by what the push changed:

* **The diff's text matches the approved version**: an earlier approval that GitHub hasn't dismissed can count
* **The diff's text changes**: earlier approvals normally stop counting. Where the policy writes `reuse`, some can continue to count

Approvals normally [asks GitHub to dismiss](/docs/en/approvals-github-rules) Claude's own approval when it evaluates the push, and Claude approves the new commit only if the **Claude Approvals** check passes again.

## Protected files

A protected file is Approvals' term for a file that controls how pull requests are reviewed, such as the policy file itself. An edit to one can weaken the review of later pull requests.

Where a rule covers a changed file, Approvals normally asks for a person (section: Who has to approve a change to a protected file) on a change to a protected file. The list of protected files is built in:

* **Policy and classifier files**: every policy file, and everything under `.claude/classifiers/`
* **Review instructions**: `REVIEW.md` at the repository's root
* **Git files**: `.gitmodules`, `.gitattributes`, symlinks, and submodule pointers
* **Code owners**: any file named `CODEOWNERS`

Don't rely on other files being protected. Write a rule for the ones that matter to you, such as the `.github` folder, `CLAUDE.md`, `AGENTS.md`, `.mcp.json`, and the rest of the `.claude` folder.

### Who has to approve a change to a protected file

The person that Approvals asks for can be the pull request's author:

| Pull request | Who has to approve |
| :- | :- |
| A rule covers a changed file | Normally at least one person with write access. That person can be the pull request's author, and isn't a bot |
| No rule covers any changed file | Can need one person, who can be the author, or nobody |
| It changes a policy or classifier file in [observe mode](/docs/en/approvals-pull-requests) | Can need one person, who can be the author |

### Stop reusing approvals after a protected file changes

If your policy reuses approvals, an approval can still count after a push adds a change to a protected file. To stop that approval from counting, add a rule for the protected file to your root policy file. Omit the `reuse` key from that rule only.

In this example, `nested: inherit` keeps the rule in force under policy files in subdirectories:

```yaml theme={null}
# in .claude/approvals.yml, under rules
  - purpose: "Earlier approvals stop counting when a push adds a change to these files."
    paths: ["**/.claude/**", "REVIEW.md", "**/CODEOWNERS", "**/.gitmodules", "**/.gitattributes"]
    nested: inherit
    verdict: { claude: comments, seats: 1 }
```

Because you set `claude: comments`, Claude also withholds its approval (section: When Claude approves a change to a protected file) from every pull request that changes one of those files. The author alone can meet `seats: 1` unless you exclude authors in this rule.

> [!WARNING]
>
> If you have an organization policy, add the rule to that policy instead, with `nested: inherit` and `org:` patterns such as `"org:*/REVIEW.md"`. If you add the rule to a repository's policy file, it can replace a stricter organization rule (section: Organization rules and repository rules).

The rule works once you [enforce the policy](/docs/en/approvals-setup) that contains it.

### When Claude approves a change to a protected file

Claude approves a pull request that changes a protected file only if a rule applies to that file and every rule that applies says `approves`. A rule on `"**"` can count. Claude doesn't approve a pull request that changes a `.gitattributes` file, a symlink, or a submodule pointer, whatever the rules say.

## Organization policy

To apply the same rules across your GitHub organization, put them in an organization policy, a policy file that you keep in one config repository:

1. Create a repository named `claude-config`, and install the [Claude GitHub App](/docs/en/approvals-setup) on all of your organization's repositories. The rules apply only in repositories that have the App installed.

2. Protect the default branch of `claude-config`. Anyone who can push there can change the rules for your other repositories.

3. In `claude-config`, write your rules in `.claude/approvals.yml`. Start each `paths` pattern with `org:` and a repository name or wildcard, as in `"org:*/src/**"`, or `"!org:*/docs/**"` to exclude files.

   If an organization rule uses Code Review or a custom classifier, [you can be billed for runs](/docs/en/approvals-setup) in every repository that the rule matches, even in observe mode.

4. If the rules use a custom classifier, save it in `claude-config` (section: Share locals and classifiers across repositories). The organization policy can reference it as `repo/<name>`. Your other repositories reference it as `org/<name>`.

5. Merge `.claude/approvals.yml` into the default branch of `claude-config`. Organization policies are on by default, so if the file is invalid, the **Claude Approvals** check fails in your other repositories too, even in observe mode.

These patterns show how to match repositories and their files:

| Pattern | Matches |
| :- | :- |
| `"org:**"` | Every file of every repository |
| `"org:web-*/src/**"` | The top-level `src` folder of repositories whose names start with `web-` |
| `"org:**/.claude/**"` | A `.claude` folder at any depth, in every repository |
| `"!org:sandbox/**"` | Excludes the `sandbox` repository from this rule |
| `"src/**"` | The `src` folder of the config repository alone |

This example asks for two people by default, and for someone from `acme/security` on a change to `REVIEW.md` or under `.claude/`:

```yaml theme={null}
# .claude/approvals.yml, in claude-config
version: 1
mode: observe  # Remove this line to begin enforcement
rules:
  - purpose: "By default, a change takes two people."
    paths: ["org:**", "!org:sandbox/**"]
    verdict: { claude: comments, seats: 2 }
  - purpose: "A change to the review rules takes someone from security."
    paths: ["org:**/.claude/**", "org:**/REVIEW.md", "!org:sandbox/**"]
    nested: inherit
    verdict: { claude: comments, seats: [{ count: 1, from: [acme/security, "!pr/authors"] }] }
```

After you merge `.claude/approvals.yml`, test the rules and then enforce them:

1. In a repository with no policy file, open a pull request that changes a file the rules match, and look for the **Claude Approvals** check.
2. In `claude-config`, delete the `mode: observe` line if the file has one.
3. [Require the check](/docs/en/approvals-setup) in each repository that the rules match.

### Organization rules and repository rules

The organization policy is the parent of each repository's root policy file, so `nested` works as it does in any parent policy file (section: Policy files in subdirectories).

To choose which rules win, set `nested` on the organization's rule:

| `nested` | Result |
| :- | :- |
| `overwrite`, the default | If a repository's own rule with a `verdict` applies to a file, Approvals uses that rule, stricter or looser, in place of the organization's rule |
| `inherit` | A pull request has to meet both the organization's rule and the repository's rules |
| `bypass` | If the organization's rule has a `verdict` and applies to a file, it bypasses the repository's rules for that file, including stricter ones and ones marked `inherit`. It also bypasses the organization's `overwrite` rules |

### Share locals and classifiers across repositories

To use a local or a classifier in several repositories' policy files, merge it into the config repository first:

* **Locals (section: locals and use)**: define the local in the organization's policy file, then write `"@name"` in a repository's policy file
* **[Custom classifiers](/docs/en/approvals-classifiers)**: save the classifier in the config repository's `.claude/classifiers/<name>/` folder, then write `org/<name>` in another repository's policy file

Before you delete a shared local or classifier, remove references to it, or Approvals refuses those policy files.

### Change or turn off an organization policy

To use another config repository or stop applying the organization's rules, follow these steps:

1. In your repositories' policy files, remove each `"@name"` and `org/<name>` reference to the current config repository, unless you're moving to one that defines the same name.
2. In each repository that will be left with no rules, [check how GitHub treats stale approvals and stop requiring the **Claude Approvals** check](/docs/en/approvals-setup).
3. With an [Owner role](/docs/en/server-managed-settings) or the [Claude Ship Admin permission](/docs/en/claude-ship), go to [**Organization settings > Claude Ship**](https://claude.ai/admin-settings/claude-ship) and click **Edit** on the GitHub organization's row. Turn off **Organization policy**, or have an Owner pick another **Config repository**.
4. In each repository left with no rules, dismiss Claude's approving reviews on open pull requests.

While the **Organization policy** switch is off, a **Claude Approvals** check that's required on the default branch normally ends neutral in a repository that has no policy file. GitHub counts that as passing.

The organization's rules also stop applying if you delete its policy file or remove the Claude GitHub App from the config repository. Complete steps 1 and 2 before you do either, and step 4 afterward.

### Name people on more than one GitHub host

To name people in a policy file shared across GitHub hosts, list each login and team once per host. Prefix the name with `github:` for github.com, or with the hostname for another host, as in `[github:acme/security, acme.ghe.com:corp/security]`. For bots other than `bot:claude` and `bot:github-actions`, put the host first, as in `github:bot:renovate`. On a single host, write names with no prefix.

## Policy file size and count limits

Keep each file within these limits, or Approvals refuses it:

| What | Limit |
| :- | :- |
| One policy file | 448 KiB |
| Rules in a file | 512 |
| Locals in a file | 512 |
| Patterns in a rule, not counting `"!"` items | 256 |
| Overrides | 16 in a rule, 128 in a file |
| Entries in any list | 1,024 |
| `purpose` | 1,000 characters |
| A condition | 4,096 characters, eight levels of parentheses |
| `seats` as a number, or a set's `count` | 16 |
| Sets in one `seats` | 8 |
| Sets under `resolution` | 16 |
| Teams in one list, or in all the sets of one `seats` | 10 |
| Names under one `use` | 8 |
| Custom classifiers that a file names | 16 |
| Different classifier runs that a file asks for | 32 |

## Pull request size limits

Approvals can evaluate a pull request with thousands of changed files, but a [classifier's](/docs/en/approvals-classifiers) result can then be [`incomplete`](/docs/en/approvals-classifiers). To get an answer from the classifier, split the pull request.

Under an enforced policy, GitHub lists the **Claude Approvals** check as **Action required** on a pull request with too many changed files or commits:

* **Changed files**: too many for Approvals to list. The check's title reads **Change too large to evaluate**. Split the pull request.
* **Commits**: more than 250, where a set excludes authors with `"!pr/authors"`. The title reads **Too many commits to tell who wrote it**. Have an author squash it to 250 commits or fewer and force-push.

Limit each pull request to 64 policy files totaling at most 1 MiB, counting those in its changed files' directories and all parent directories, except the root policy file.

Past either limit, the check can show **Action required** with **Too many policy files apply; split the change** or **Policy files too large; split the change**. Split the pull request by directory, or reduce the number or size of those policy files.

## Related resources

* [Set up Claude Approvals](/docs/en/approvals-setup): turn on observe mode, enforce the policy, and require the **Claude Approvals** check
* [Troubleshoot Claude Approvals](/docs/en/approvals-troubleshooting): fix a policy file that the check refuses
* [Claude Approvals classifiers](/docs/en/approvals-classifiers): the classifiers that a condition can read, and how to define your own


Source: https://code.claude.com/docs/en/approvals-classifiers

# Claude Approvals classifiers

> Let a Claude Approvals rule depend on Code Review's answer or on a question you define. Add a classifier, read its answer, and limit what a run costs.

In [Claude Approvals](/docs/en/approvals), you decide who has to approve a pull request by writing rules in your [policy file](/docs/en/approvals-policy). A classifier answers a question about the change, such as whether Code Review passed or how risky the change is, and you can make a rule depend on its answer. For example, you can require two people, or only one when a classifier rates the change as low risk.

A rule can decide from paths, facts, and classifiers:

* **Paths**: which files the pull request changes
* **[Facts](/docs/en/approvals-policy)**: details of the pull request itself, such as how many lines changed or who opened it
* **Classifiers**: the answer to a question about the change. Use one for what paths and facts can't express

Claude Approvals is in [public beta](/docs/en/approvals) for organizations on Team and Enterprise plans.

## How a classifier works

A classifier has a name, a question, and the answers that it can give. Its answer reaches a rule in these steps:

1. **Choose or define a classifier**: `claude/code_review` and `claude/diff` come with Claude Approvals (section: Classifiers Anthropic provides). A custom classifier is a folder in your repository, `.claude/classifiers/<name>/`, on the default branch
2. **Name it in a rule**: write the classifier's name in a rule's condition in your policy file, `.claude/approvals.yml`. For a custom classifier in the folder `change_risk`, the name is `repo/change_risk`, as in `"repo/change_risk = low"`
3. **Approvals runs it on a pull request**: for example, when a pull request opens ready for review and changes a file that the rule matches. See When a classifier runs. Each run that calls a model is billed (section: What a classifier run costs) to your organization's usage credits
4. **The rule uses the answer**: the answer helps decide who has to approve. It shows under **Classifier results** in Claude's comment on the pull request, unless a [`reuse`](/docs/en/approvals-policy) condition reads it

## Example classifier definition

You define a custom classifier in a file named `def.yml`. The file holds the question for the model, in `prompt`, and the answers that the model can pick, in `outputs`.

This example defines a classifier named `change_risk`. Its `prompt` asks the model to rate how risky a change is, and its `outputs` lets the model answer `low`, `medium`, or `high`:

```yaml theme={null}
# .claude/classifiers/change_risk/def.yml
version: 1
description: "How risky is this change to ship?"
model: opus
prompt: |
  Rate how risky this change is to ship.
  high: it touches sign-in, billing or a data migration.
  medium: it changes behavior a user can see.
  low: anything else.
  When two ratings fit, pick the higher.
outputs:
  risk: { type: ordinal, values: [low, medium, high] }
```

Each key in the example does one job:

| Key | In this example |
| :- | :- |
| `version` | The format's version, `1` |
| `description` | One line that says what the classifier asks |
| `model` | The Claude model that answers, here an Opus model |
| `prompt` | The question. It says what each rating means, and which one to pick when two fit |
| `outputs` | The answers that the model picks from. This classifier has one output, `risk`, and its `values` run from least to most |

A definition can also set `inputs`, `tools`, and `budget`. See Classifier definition file keys.

### Use the example's rating in a rule

A classifier takes its name from its folder. The example is saved at `.claude/classifiers/change_risk/def.yml`, so you write `repo/change_risk` in your policy file's rules.

To use the rating, compare it with a value in a rule's condition. For example, `if: "repo/change_risk = low"` is true when the model answered `low`. To require fewer people under that condition, see Read a classifier's answer from a rule.

## Classifiers Anthropic provides

Claude Approvals comes with prebuilt classifiers, `claude/code_review` and `claude/diff`. To use one, write its name in a condition in one of your rules.

### `claude/code_review`

`claude/code_review` tells a rule whether [Code Review](/docs/en/code-review) passed. For example, `if: "claude/code_review = pass"` is true while its answer is `pass`.

`claude/code_review` gives one of these answers:

| Answer | When |
| :- | :- |
| `pass` | A review finished with no [Important finding](/docs/en/code-review-pull-requests) open |
| `fail` | A review finished with an Important finding open |

You can read it in any condition, or list it under [`advisory`](/docs/en/approvals-policy).

You can also work with the review's findings:

* **To read the severity of its open findings**: write `claude/code_review.severity`, which is `none`, `minimal`, or `high`
* **To choose who can turn `fail` into `pass` by closing the Important findings**: name them in your policy's [`findings`](/docs/en/approvals-policy) lists

### `claude/diff`

`claude/diff` tells a rule how much a pull request changed since an approval or an earlier answer. It answers `trivial`, `same_intent`, or `different`.

Read it in a condition under [`reuse`](/docs/en/approvals-policy), which says what continues to count after a push.

## Add a custom classifier

With a custom classifier, you write a question about a pull request, and a Claude model answers it. To check its answers before you merge it, [test it on past pull requests](/docs/en/eval-builder).

You define the classifier in a file in your repository, then name it in a rule:

1. **Define the classifier**: create a folder under `.claude/classifiers/`, named in lower-case letters, digits, and `_`. In it, save a `def.yml` (section: Classifier definition file keys) that holds the question and the answers to pick from. In a rule, you write the folder `change_risk` as `repo/change_risk`.
2. **Name it under `advisory`**: in the root `.claude/approvals.yml`, pick a rule that has a `verdict` and whose `paths` match the files that you want judged, and list the classifier under that rule's [`advisory`](/docs/en/approvals-policy). Under `advisory`, the classifier runs and is billed (section: What a classifier run costs), and decides nothing.
3. **Merge both files**: open one pull request with both, and Claude comments on the pull request. If the rule that you edited is enforced, expect a warning that says "rules still hold on these files", which doesn't block the merge. Merge the pull request once the **Policy files in this change** section of that comment reports no refusal.
4. **Read its answers**: open a pull request that changes those files, and look for the answer in Claude's comment.
5. **Let a rule depend on it**: once you trust the answers, read them from a rule.

### When a classifier's answer appears

After you merge a classifier's definition and the rule that names it, wait five minutes. Then open a non-draft pull request that changes a file matching the rule's `paths` patterns. Look for the classifier's line in one of these places:

* **Claude's comment**: under **Classifier results**
* **The Claude Approvals check's summary**: under **Advisory classifiers (not counted toward this verdict)**

At first, the line reads "no result recorded yet". A run can take up to 10 minutes, or longer where the classifier's `def.yml` sets a longer time limit (section: budget). Under an enforced rule, the line stays as it is when the run ends.

The answer shows the next time Approvals evaluates the pull request, for example when someone approves it or requests changes. The line then reads, for example, "`repo/change_risk`: reported `low` (advisory)".

* **The line still shows no result**: wait until the run's time limit is up, then have someone approve the pull request or request changes
* **Your classifier has no line**: check that the rule that names the classifier has a `verdict`, and that its `paths` match the file you changed

## Read a classifier's answer from a rule

To make a rule depend on a classifier's answer, write the classifier's name in a condition: the rule's own `if`, or the `if` of an [`override`](/docs/en/approvals-policy). Once `repo/change_risk` answers well under `advisory`, move its name into an override's `if`.

Keep the strict verdict on the rule itself, because the rule's verdict applies when a run gives no answer (section: What a rule sees when a classifier run gives no answer).

To require two people, or one when the `repo/change_risk` classifier answers `low`, write a rule like this one:

```yaml theme={null}
# .claude/approvals.yml
version: 1
rules:
  - purpose: "Two people. One is enough when the risk is low."
    paths: ["**"]
    verdict: { claude: comments, seats: 2 }
    override:
      - { if: "repo/change_risk = low", verdict: { claude: comments, seats: 1 } }
```

### Ways to read a classifier in a condition

A condition can read a classifier in these forms:

| Form | Example | Reads |
| :- | :- | :- |
| Name alone | `"repo/change_risk <= medium"` | The only output |
| `.output` | `"repo/api_review.breaking = yes"` | One output by name. Required when the classifier's definition has several |
| `.severity` | `"repo/api_review.severity >= high"` | The worst open finding, from `none`, `minimal`, `low`, `medium`, `high`, or `critical`. Needs `findings` in `tools` |
| `(input=value)` | `"claude/code_review(level=deep) = pass"` | A run with that input. Code Review's `level` is `quick`, `standard`, or `deep` |
| `= error`, `= incomplete` | `"repo/change_risk = error"` | How a run ended with no answer |

## Classifier definition file keys

Write a classifier's definition in `def.yml`, which can be up to 64 KiB. For a whole file, see Example classifier definition.

You can write these keys in `def.yml`:

| Key | Required | Values |
| :- | :- | :- |
| `version` | Yes | `1`, as a bare number |
| `description` | Yes | One line, up to 1,000 characters |
| `model` | Yes | A model family in lower case, such as `opus` or `sonnet`, or the exact Claude API ID of a generally available model from the [models overview](https://platform.claude.com/docs/en/about-claude/models/overview). The model has to [support auto mode](/docs/en/permission-modes) |
| `prompt` | This or `prompt.md` | The question. For a long one, save `prompt.md` beside `def.yml`, up to 512 KiB |
| `outputs` | No | A map of output names to their types and values |
| `inputs` | No | A map of input names that a rule can set |
| `tools` | No | A list |
| `budget` | No | `{ time, cost }` |

If you name a model family, the classifier's model, cost, and answers can change with no pull request. If you name an exact ID, the classifier stops loading when that model is retired. Your organization's list of allowed models applies to these runs.

### `outputs`

Give each output a `type`, and write names and values in lower-case letters, digits, and `_`. Don't name an output `severity`, and don't use `true`, `false`, `error`, `incomplete`, or `complete` as a value. Put quotes around `"yes"` and `"no"`.

| `type` | Also needs | [Operators](/docs/en/approvals-policy) in a condition |
| :- | :- | :- |
| `criteria` | `values`, a list of words | `=`, `!=` |
| `ordinal` | `values`, least first | All six |
| `numeric` | `min` and `max`, whole numbers | All six |

### `inputs`

An input is a value that a rule can set for a run. Define each input under `inputs` in `def.yml`, then set it from a rule in parentheses after the classifier's name, as in `repo/change_risk(rigor=thorough)`. Give each input a `default`, and either `values` or `min` and `max`, as in `rigor: { values: [quick, thorough], merge: right, default: quick }`. Say in your prompt what each value changes.

An input's `merge` says what happens when rules ask for different values on one pull request:

| `merge` | What runs |
| :- | :- |
| `left`, `right` | One run, with the word that stands earlier or later in `values` |
| `min`, `max` | One run, with the smaller or larger number |
| `list` | One run, with every word asked for |
| Omitted | A separate billed run for each value |

### `tools`

List an entry under `tools` to let a run do more:

| Entry | Lets a run | Limit |
| :- | :- | :- |
| `findings` | Read parts of the pull request's review threads, report findings as new ones, and resolve or reopen its own | 16 open threads |
| `comment` | Post one comment | 5,000 characters |
| `code` | Read files beyond the diff | Read-only |
| `labels` | Add labels that the repository already has, and remove the ones it added | 8 labels. None whose name starts with `approvals:` or `claude-` |
| `reviewers` | Add reviewers, and remove the ones it added | 8 reviewers |

The tools that you list also work on [pull requests from forks and outside contributors](/docs/en/approvals-pull-requests). A pull request's author can write text that steers how a run uses those tools.

In observe mode, a run keeps only `findings` and `code` from its `tools`. Approvals can list new findings in the comment that explains its verdict, in place of new review threads. That applies while your policy file, or every rule that names the classifier and matches a changed file, says [`mode: observe`](/docs/en/approvals-policy).

#### `labels`

Don't grant `labels` where a label gates a merge, a deploy, or a workflow. A label that a run adds is a real label on the pull request, and anything that reads labels can act on it.

For example, once a maintainer [vouches for a fork's commit](/docs/en/approvals-pull-requests), the pull request's text could steer a run into adding a `safe-to-test` label that starts a workflow with your secrets.

#### `reviewers`

Say in your prompt whom to add, by login. Where a rule that [applies](/docs/en/approvals-policy) reads the classifier's answer, the **Claude Approvals** check can wait for their approval, on top of [`seats`](/docs/en/approvals-policy). Name people who have write access. With a policy file in a subdirectory, [list the classifier only under `advisory`](/docs/en/approvals-policy).

To remove a reviewer who can't approve, first merge a change to the classifier's prompt so that it stops adding that person, and allow five minutes. Then comment [`@claude approvals rerun`](/docs/en/approvals-pull-requests) on the pull request.

### `budget`

Set `time`, `cost`, or both under `budget`, as in `budget: { time: 300, cost: 5 }`. A run that reaches either limit stops, and a condition then reads `incomplete`. If you ask for more than the maximum, the run gets the maximum and Approvals warns you.

| Key | Unit | Default | Maximum |
| :- | :- | :- | :- |
| `time` | Whole seconds | `600` | `3600` |
| `cost` | Whole US dollars | `10` | `10` |

Approvals stops a run when its estimated spend reaches `cost`, and the bill can be higher. Under \$5, a run on a large pull request can stop before it answers.

## How a classifier run behaves

Your rule's result can depend on when its classifier runs, what the run can read, and whether it answers.

### When a classifier runs

A `repo/` classifier runs on a pull request only if you name it in a matching rule: in an `if`, an override's `if`, a `reuse` condition, or `advisory`. On a [pull request from a fork](/docs/en/approvals-pull-requests), `repo/` classifiers don't start before a maintainer vouches for the commit. For `claude/code_review`, see [when Approvals starts a review](/docs/en/approvals-setup).

* **What can start a run**: a pull request opens ready for review, is marked ready, or is reopened. A run can also start when a push changes the diff, the pull request is retargeted, or someone [reruns the Claude Approvals check](/docs/en/approvals-pull-requests). After you merge a policy file change, such as one that [ends observe mode](/docs/en/approvals-setup), Approvals automatically evaluates some open pull requests, which can start a run on each.
* **Which definition runs**: the default branch's copy of the definition and prompt. A pull request's own copy doesn't run. The folder's files are [protected files](/docs/en/approvals-policy).
* **A changed definition ends earlier answers**: an edit to `def.yml` or `prompt.md` counts once it's on the default branch. An open pull request keeps its check until its next evaluation, such as a push or a rerun. That evaluation drops the earlier answer, and the classifier can run again.
* **After a push that changes the diff**: an earlier answer can count in the cases listed under the [`reuse` key](/docs/en/approvals-policy), or where the push changes only [covered](/docs/en/approvals-policy) files whose rules don't name the classifier
* **After a run that read the commit messages**: any push can start another run
* **After three answers on the same diff**: a `repo/` classifier normally repeats its last answer. To let the classifier run again, push a commit that changes the diff, or merge a change to its definition or prompt
* **Order**: with `run: sequential`, the default, an override's classifiers normally wait for the overrides above it. With `run: parallel`, they can all start at once, which can bill runs that no verdict needed.

### What a classifier run can read and change

A `repo/` classifier's run is a Claude Code cloud session on Anthropic's infrastructure. If your organization requires self-hosted compute, a condition reads `error` in place of that run's answer.

Check what the session can read and what it can change:

* **What it can read**: the pull request's title, description, labels, author, commit messages, changed files, diff, approvals, and required reviewers, the classifier's earlier runs, your policy files, and the files under `.claude/classifiers/`. With `findings` in `tools`, it reads parts of the review threads
* **What `code` adds**: read-only copies of files at the pull request's head and on the default branch, without some files, such as `CLAUDE.md`, `AGENTS.md`, `.claude/`, `.mcp.json`, and files whose names end in `.pdf`
* **What it can change**: the session's GitHub access is read-only. Where `tools` lists an entry that writes, the run records what it asks for, and Approvals can carry it out after the run.

A run reads text that the pull request's author wrote, and that text can try to steer the classifier's answer. On paths that matter, [ask for a person](/docs/en/approvals-github-rules) in a rule that reads no classifier.

### What a rule sees when a classifier run gives no answer

When a run ends with no answer, a condition normally reads one of these values:

| A condition reads | When |
| :- | :- |
| `incomplete` | The run ended by itself without a usable answer, such as at its time or cost limit (section: budget) |
| `error` | The run failed to start, was broken off, or ran longer than the check waits |

In both cases, an override that needs the answer leaves the rule's own `verdict` in place. A rule's own `if` that needs the answer fails the **Claude Approvals** check, with the title **A classifier had no result**.

To choose another verdict, put [an override](/docs/en/approvals-policy) on `= error` or `= incomplete` above the overrides that read the answer. An override can't choose another verdict for a missing answer in a rule's own `if`. Move the comparison that reads the classifier from the rule's `if` into an override.

## What a classifier run costs

A run that calls a model is billed to your organization's usage credits, by tokens:

| Classifier | What's billed |
| :- | :- |
| A custom classifier, `repo/<name>` | Each run. That includes runs in observe mode, runs under `advisory`, and runs that end with no answer. After an error, Approvals can start the run again by itself, more than once, and each of those runs is billed |
| `claude/diff` | Each answer that calls a model |
| `claude/code_review` | Billed as [Code Review](/docs/en/code-review-costs) |

### Limit what a custom classifier costs

You can cap one run, cap the month, pick a lower-cost model, or start fewer runs:

* **Cap one run**: in the classifier's `def.yml`, add `budget: { cost: 5 }`. Approvals stops a run when its estimated spend reaches that many US dollars, and the bill can be higher. With no `budget`, the cap is \$10
* **Cap the month**: set a [spend limit for classifier runs](/docs/en/approvals-setup) at [**Organization settings > Usage**](https://claude.ai/admin-settings/usage), which takes an Owner role
* **Pick a lower-cost model**: in `def.yml`, change `model`, for example from `opus` to `sonnet`
* **Start fewer runs**: make your edits to `def.yml` and `prompt.md` in one pull request. After each merged edit, the classifier runs again at each open pull request's next evaluation

## Related resources

* [Claude Approvals policy file reference](/docs/en/approvals-policy): conditions, overrides, `reuse`, and `findings`
* [Set up Claude Approvals](/docs/en/approvals-setup): observe mode, enforcement, and spend limits
* [Troubleshoot Claude Approvals](/docs/en/approvals-troubleshooting): when a classifier gives no answer
* [Data usage](/docs/en/data-usage): how Anthropic handles data from Claude Code


Source: https://code.claude.com/docs/en/approvals-troubleshooting

# Troubleshoot Claude Approvals

> Fix a Claude Approvals check that didn't appear or doesn't pass, a policy file that Approvals refuses, and a classifier that gives no answer

[Claude Approvals](/docs/en/approvals) is a check on GitHub pull requests that reports who still has to approve. Start here when the check didn't appear or doesn't pass, when Approvals refuses a policy file, or when a classifier gives no answer.

If the **Claude Approvals** check on your pull request has a title that isn't covered here, see [Find your approval status and what to do next](/docs/en/approvals-pull-requests).

## No Claude Approvals check appeared

When [Claude Approvals](/docs/en/approvals) can't run, it can post nothing at all.

### Check your pull request and policy file

Start with the causes that you can check yourself:

| Cause | What to do |
| :- | :- |
| The pull request is a draft | Mark it ready for review |
| The [policy file](/docs/en/approvals-policy) isn't where Approvals looks | Put it at `.claude/approvals.yml` in the repository's root, on the default branch, with `version: 1` |
| Nothing has happened since the file merged | Push a commit to the pull request |
| The policy is in observe mode, and the pull request targets a branch other than the default branch | Expect no check, unless the pull request changes a policy or classifier file |
| The policy is enforced, and no rule covers any file that the pull request changes | See [what happens when no rule covers a file](/docs/en/approvals-policy) |

### Claude left a comment and no Approvals check

The following table gives the next step for comments Claude posts on your pull request when the **Claude Approvals** check is missing:

| Comment says | What to do |
| :- | :- |
| Approvals "did not run on this change" | Do what the comment says. One cause is a pull request that moves a file into or out of the paths that the policy's rules cover. Make that move in two pull requests, one that adds the file under its new name and one that removes the old one |
| "More than one Claude organization is connected to this GitHub account" | Ask an Owner or [Claude Ship admin](/docs/en/claude-ship) of the Claude organization that should run Approvals to click **Connect** next to the repository's GitHub organization on [**Organization settings > Claude Ship**](https://claude.ai/admin-settings/claude-ship). Then push a commit |

### Ask an Owner or Claude Ship admin to check your Claude organization

Ask an Owner or Claude Ship admin to check each of these for your Claude organization:

| What to check | Where |
| :- | :- |
| Whether the organization qualifies | [Availability](/docs/en/approvals) |
| Whether the [Claude GitHub App](https://github.com/apps/claude) can access the repository and is linked | [**Organization settings > Git providers**](https://claude.ai/admin-settings/source-control) |
| Whether Approvals is turned off here | The **Approvals** column and the **Approve** row on [**Organization settings > Claude Ship**](https://claude.ai/admin-settings/claude-ship) |

### Check for a GitHub IP allow list

GitHub refuses Approvals' requests from an address that isn't on an organization's IP allow list, which can leave no check or comment.

Ask an owner of the repository's GitHub organization or enterprise whether it restricts access by IP address. If it does, ask the owner to allow all of Anthropic's outbound addresses, as [GitHub allow lists and firewalls](/docs/en/network-config) describes. Once the addresses are allowed, push a commit to your pull request.

## Approvals doesn't pass after you resolve a review thread

If the **Claude Approvals** check doesn't pass after you resolve a review thread, check whether your policy's [`findings`](/docs/en/approvals-policy) list names you. To close the finding, push a fix, or ask someone on the list to resolve the thread.

To add or change the list, edit the [`findings` key](/docs/en/approvals-policy) and merge the change. Five minutes after the merge, reopen the thread if it's still resolved, and have someone on the list resolve it. If the check still doesn't pass, push a fix.

## Approvals passed and GitHub still blocks merging

Read the rule that GitHub's merge box names. If it asks for a review, GitHub's branch rules require one that the policy doesn't, so have someone other than the author approve in a GitHub review. For what GitHub counts, see [Required reviews and CODEOWNERS](/docs/en/approvals-github-rules).

## Fix a policy file that Approvals refuses

If the **Claude Approvals** check's summary names your organization's policy file, fix that file in the [config repository](/docs/en/approvals-policy).

This table lists **Claude Approvals** check titles for a refused policy file, and which copy to fix:

| Title | Copy at fault | Messages | What to do |
| :- | :- | :- | :- |
| **This change breaks a policy file** | The pull request's own | **Policy files in this change**, in the check's summary | Fix it in this pull request |
| **Default branch policy file cannot be used**, **Default branch policy file must be version 1**, **Default branch policy file is too large** | The root policy file on the default branch | The check's summary | Fix it in a new pull request from a branch of this repository. Its **Policy files in this change** shows whether the new copy loads. That pull request's check fails, as every pull request's check does, in observe mode or enforced. Where the branch requires the check, ask someone who can bypass the branch rules to merge it |
| **A policy file cannot be used** | A directory's policy file on the default branch | The check's summary | Fix it as you would the root policy file |

After the fix merges, allow five minutes, then comment [`@claude approvals rerun`](/docs/en/approvals-pull-requests) on each open pull request whose check hasn't updated. On one from a fork, [read the change first and add the latest commit's full SHA](/docs/en/approvals-pull-requests).

### Policy file refusal messages

If you see a refusal, fix it, because one refusal makes the whole policy file unusable.

Some messages have a fix listed here, by their opening words:

| Message | Fix |
| :- | :- |
| "no key of this name is read at this place" | Check the key's spelling and its level against [Top-level keys](/docs/en/approvals-policy) and [Rule keys](/docs/en/approvals-policy) |
| "this names no fact and no usable classifier" | Check the name against the [facts](/docs/en/approvals-policy). For `repo/<name>`, check that `.claude/classifiers/<name>/def.yml` loads, beside the policy file or in a directory above it |
| "a condition has no NOT" | Write the opposite operator |
| "a login goes in single quotes inside a condition" | If the word is a login, put it in single quotes, as in `"pr/opened_by = 'ana-acme'"`. For a bot, write `bot:` and its name with no quotes, as in `"pr/opened_by = bot:dependabot"` |
| "no local has this name" | Define the local in this file or a policy file above it. Write a login or a team with no `@` |
| "this is not YAML" | Look near the line that the message names for a quote or bracket that doesn't close, or a tab. Indent with spaces |

## A classifier gave no answer or its definition is refused

To see each [classifier](/docs/en/approvals-classifiers) run's state and the reason for a missing answer, open **Classifier results** in Claude's comment on the pull request:

* **A run reached its budget**: split the pull request, or raise a `time` or `cost` that is under its [maximum](/docs/en/approvals-classifiers)
* **A run had more to read than one run can handle**, for example a large diff: try a smaller pull request

Then read the title of the **Claude Approvals** check.

These next steps apply to titles about a classifier:

| Title | What to do |
| :- | :- |
| **A classifier definition is not valid**, or **This change breaks a policy file** where a policy file names the classifier | Fix the definition in this pull request. The refusal messages are under **Policy files in this change** |
| **A classifier's definition cannot be used** | Fix the definition on the default branch. A pull request that changes it shows why it's refused |
| **Cannot evaluate: classifier outside advisory** | With a policy file in a subdirectory, some custom classifiers [belong only under `advisory`](/docs/en/approvals-policy). Move the classifier there |
| **repo/change\_risk reached its run limit**, with your classifier's name, or **A classifier reached its run limit** | Push a change to the diff, or comment `@claude approvals rerun` to try again. A rerun can discard every classifier's result, passing ones too |

## Related resources

* [Work with Claude Approvals on a pull request](/docs/en/approvals-pull-requests): check titles and comment commands
* [Set up Claude Approvals](/docs/en/approvals-setup): requirements, the starter policy, and the required check
* [Claude Approvals policy file reference](/docs/en/approvals-policy): the policy file's keys


Source: https://code.claude.com/docs/en/ship-command

# Get a pull request ready with /ship and /steward

> Run `/ship` to open a pull request, get a review, and have Claude work on feedback and failing checks, or `/steward` to skip the review on an open one.

`/ship` is a Claude Code command that opens a pull request for your change if your branch doesn't have one. Claude reviews your change and works on feedback and failing checks to help get it ready to merge.

`/ship` works on GitHub, GitLab, Bitbucket, and Azure DevOps. GitLab calls a pull request a merge request. To start, set up `/ship`, on a public host or your company's own server (section: Connect a self-hosted server).

After you type `/ship`, your change goes through these steps:

1. **Pull request**: `/ship` can commit your work, push your branch, and open the pull request as you
2. **Review**: Claude reviews your change with [`/code-review`](/docs/en/code-review-local)
3. **Watch**: Claude keeps checking the pull request from your Claude Code session. It works on failing checks, merge conflicts, reviewers' comments, and the findings from its review, and pushes fixes. This ongoing work is called a watch
4. **Merge**: once the pull request is ready, merge it yourself

## When to use /ship and /steward

Use `/ship` when your change is finished, and `/steward` to skip the review on an open pull request. Both run in your session, so their work counts toward your plan's usage or API billing.

Claude Code has other features for reviews and fixes:

| You want | Use |
| :- | :- |
| A review alone | [`/code-review`](/docs/en/code-review-local) |
| Fixes as feedback arrives, from a cloud session | [Auto-fix](/docs/en/claude-code-on-the-web) or `/autofix-pr` |
| Agents for whole repositories, billed to an organization | [Claude Ship](/docs/en/claude-ship) |

## Set up /ship and /steward

You run both commands in your local clone. Check these requirements first:

* **Claude Code**: use v2.1.333 or later for GitHub, and v2.1.348 or later for the other hosts. If `/ship` is missing, see [/ship isn't available in your session](/docs/en/ship-command-troubleshooting)
* **git**: 2.38 or later. On native Windows, a watch (section: What Claude does during a watch) needs [Git for Windows](/docs/en/setup) and Claude Code v2.1.339 or later
* **Permission mode**: choose [auto mode](/docs/en/permission-modes) if you want Claude to work unattended. In [Manual mode and `acceptEdits` mode](/docs/en/permission-modes), Claude waits at each prompt. No watch starts in plan mode, in `bypassPermissions` mode, or in a [background session](/docs/en/agent-view)

> [!WARNING]
>
> Run a watch only where you trust everyone who can merge to the base branch or push to your branch. Any of them can run programs on your computer with your credentials.

### Get your change ready

`/ship` can commit all your uncommitted changes, new files included, and push your unpushed commits. Before you type it, take these steps:

1. In your shell, run `git status`, then `git stash push -u -- <file>` for each file that you don't want in the pull request. After the watch ends, `git stash pop` brings each one back. Move commits that aren't ready to another branch.
2. Look inside your files for secrets, because `/ship` checks only file names, such as `.env`. A deny rule such as `Read(./notes.txt)` doesn't keep a file out of the commit.
3. In a public repository, commit your change yourself on a branch other than the default branch, because `/ship` doesn't commit there.
4. In a GitLab, Bitbucket, or Azure DevOps clone with more than one remote, push a new branch yourself (section: Open a pull request yourself).

### Sign in to your code host

To let `/ship` open pull requests, sign in to your host once:

> [tab] GitHub
>
> Install the [GitHub CLI](https://cli.github.com) 2.63 or later and run `gh auth login` in your shell. For GitHub Enterprise, add `--hostname <host>`.

> [tab] gitlab.com, bitbucket.org, or Azure DevOps
>
> With a Claude API key, a cloud provider such as Amazon Bedrock, a Claude apps gateway, or a HIPAA-ready organization, `/ship` [doesn't push for you](/docs/en/ship-command-troubleshooting).
>
> Otherwise, both HTTPS and SSH remotes need a saved sign-in, usually a token:
>
> 1. Type `/ship`. If git already has a sign-in that your host accepts, `/ship` can commit, push, and open the pull request now.
> 2. If `/ship` prints steps to create and save a token, follow them in another terminal. On GitLab, create a personal access token with the `api` scope. Let Claude's review finish, then type the same command again.
>
> If you see a dialog such as **Sign in to Bitbucket** or **Sign in to gitlab.com** instead, create the token that it describes and paste it there.
>
> On bitbucket.org and Azure DevOps, Claude can skip teammates' comments. In a private repository, you can allow them (section: Add a reviewer or a review bot).

### Connect a self-hosted server

You can connect your company's own GitLab or Bitbucket Data Center server. That doesn't work with [a Claude API key, a cloud provider, a Claude apps gateway, or a HIPAA-ready organization](/docs/en/ship-command-troubleshooting). For GitHub Enterprise, sign in with `gh` (section: Sign in to your code host).

> [!WARNING]
>
> Connect only a server that you trust. Claude Code sends the server's web API the password or token that git has saved for it, or a token that you paste into a sign-in dialog. To stop that, change `yes` to `no` under `codeHostReads` in `~/.claude.json`.

To connect your server, follow these steps in the Claude Code CLI:

1. Get your change ready, because `/ship` continues to the commit and push.
2. Type `/ship` with the address of the repository's page, as in `/ship https://git.example.com/team/app`.
3. When Claude Code asks about your server, now or after the next step, select **Yes**. The preselected answer skips `/ship`'s own commit and push.
4. If a dialog asks for a token, create one and paste it there. If `/ship` prints steps to create and save a token, follow them in another terminal, then retype the same `/ship` command after Claude's review finishes.

On Azure DevOps Server, Gitea, or GitLab under a subpath, open the pull request yourself (section: Open a pull request yourself). A watch there can resolve conflicts and push, but can't see checks or comments.

### What differs by code host

This table shows where hosts differ:

| Topic | GitHub | GitLab, Bitbucket, and Azure DevOps |
| :- | :- | :- |
| Who gets the commit, push, and replies | Everyone who has `/ship` | Not available with a Claude API key or in a [HIPAA-ready organization](/docs/en/hipaa-setup). Not yet available through a [Claude apps gateway](/docs/en/claude-apps-gateway) or a [cloud provider](/docs/en/third-party-integrations) such as Amazon Bedrock. Those sessions can get a review and a [limited watch](/docs/en/ship-command-troubleshooting) |
| Whose comments Claude works on, besides yours | People with write access, and Claude's bot on github.com | GitLab: people with the Developer role or higher. Bitbucket: default reviewers, and on Data Center, people who can push. Azure DevOps: people that a branch policy names individually as required reviewers |
| Failed checks | Claude reads GitHub Actions logs and re-runs failed jobs | Claude reads logs only from GitLab CI/CD, Bitbucket Pipelines, and Azure Pipelines. It can re-run some GitLab jobs and Azure builds |
| A pull request from a fork | Add [a remote for the parent repository](/docs/en/ship-command-troubleshooting). If you can't push there, a watch runs only until another person comments or reviews | Claude can't see its checks or comments. Name the base, as in `/ship upstream/main` |
| Another base branch | Open the pull request yourself | Name it each time, as in `/ship origin/develop` |
| An ask rule on `git push`, or a managed hook on shell commands | In a terminal, `/ship` still commits and pushes | In a terminal, `/ship` leaves the commit and push to you |
| With the [sandbox](/docs/en/sandboxing) on | In a terminal, use an HTTPS remote | In a terminal, use auto mode and an HTTPS remote. An admin's [locked domain list](/docs/en/settings-reference) can stop the push |

## Run /ship or /steward

In a terminal, open Claude Code in your clone, then type `/ship` or `/steward` at the prompt.

### Run /ship on a finished change

If you made the change with Claude, use that same session, because Claude writes the commit message from the session's conversation. Anyone who can see the pull request can read that message.

> [!NOTE]
>
> After you press Enter, `/ship` can commit your work, push your branch, and open the pull request as you. Before the commit, and again before the push, a line that ends `(esc to cancel)` says what's about to happen. To cancel, press `Esc` within a few seconds, before `/ship` continues automatically.

If you cancel before the push, a commit that `/ship` made stays. To undo it and keep your files, run `git reset HEAD~1` in your shell.

### What /ship commits and pushes

Before the review, `/ship` can commit your changes, push the branch, and open the pull request. On the default branch, it makes a new branch and switches your checkout to that branch.

`/ship` does something else in these cases:

* **Someone else's pull request is open for the branch**: `/ship` itself doesn't commit or push your work
* **An uncommitted file's name suggests a secret, such as `.env`**: in a repository that isn't public, `/ship` doesn't commit or push anything itself
* **Your own pull request is already open for the branch**: `/ship` can commit and push onto it. [In some cases](/docs/en/ship-command-troubleshooting), it doesn't commit your changes. On bitbucket.org, turn off auto-merge first, because that push could merge before the review
* **The repository is public**: `/ship` doesn't commit your changes. In a terminal, it pushes the commits on a branch other than the default branch and opens a pull request, if none is open

If a watch follows, your unpushed commits can go up with Claude's next push (section: Keep working while a watch runs). For other cases, see [/ship committed or pushed nothing](/docs/en/ship-command-troubleshooting).

### Open a pull request yourself

For a draft, a fork, or your repository's pull request template, or where `/ship` doesn't push for you, follow these steps:

1. Commit your work on a branch other than the default branch, and run `git push -u origin <branch>` in your shell.
2. Open the pull request on your host.
3. Type `/ship` at the Claude Code prompt, or `/steward` if Claude has already reviewed the change.

### Start a watch with /steward

To skip the review and start a watch, check out the branch of your own open pull request and type `/steward` at the Claude Code prompt. Before you leave a watch alone, see Decide where to run a watch.

`/steward` is separate from [PR Steward](/docs/en/pr-steward), the agent that an organization sets up. If your pull request has a PR Steward label, [take over from PR Steward](/docs/en/ship-command-troubleshooting) before you start a watch.

### Run /ship in VS Code or the Desktop app

In the [VS Code extension](/docs/en/vs-code) and the Desktop app's [Code tab](/docs/en/desktop), `/ship` can show a card that waits for your answer before the commit and the push:

* **Allow**: `/ship` commits, pushes, and opens the pull request, then Claude reviews your change
* **Deny**: `/ship` ends with no review. A watch that's already running continues
* **Allow, and don't ask again**: VS Code can show this option. `/ship` continues as with **Allow**, and saves a `Ship` allow rule for the repository in your [user settings](/docs/en/settings). Requires Claude Code v2.1.347 or later

To be asked again, remove the `Ship` rule in [`/permissions`](/docs/en/permissions).

In VS Code and the Desktop app, `/ship` skips the card and its own commit and push [in some cases](/docs/en/ship-command-troubleshooting), such as a public repository or sandboxing turned on.

## What Claude does during a watch

A watch is Claude's ongoing work on your pull request, which starts after `/ship`'s review or when you type `/steward`. Claude uses your sign-ins, so its work appears under your name.

In auto mode, Claude can take these actions without asking:

* Work on the review findings that it judges to be problems
* Post one comment that sums up its review
* Push commits to your branch
* Merge the base branch into yours, for example to resolve conflicts
* Work on failing checks, and on most hosts (section: What differs by code host) re-run failed ones
* Answer review comments, resolve threads, and on GitHub re-request reviews

When checks pass and comments are answered, Claude can say so in the session. Merge the pull request yourself. What can merge depends on your permissions and your repository's branch rules.

### Add a reviewer or a review bot

Claude works on comments from you and from some reviewers by default (section: What differs by code host). You can add others that you trust (section: Whose comments to trust):

* **A review bot**: type `/steward +` and the bot's [name](/docs/en/ship-command-troubleshooting), as in `/steward +my-lint-bot`
* **A reviewer in a private bitbucket.org or Azure DevOps repository**: Claude can skip their comments until you allow them. Add them as a reviewer. After they comment, type `/steward` and answer yes to `Let Claude act on this reviewer's comments`. You can change your answer under `codeHostReviewers` in `~/.claude.json`

### Keep working while a watch runs

While a watch runs, keep the session open, the computer awake, and your pull request's branch checked out. Claude edits files in the same checkout as you.

* **To start your next change**: work in another folder, such as a second clone of the repository, and open another Claude Code session there
* **To push your own commits**: name the remote and branch, as in `git push origin <branch>`. If you change git's settings, for example with `git push -u` or `git branch -u`, the watch ends
* **Commits that you haven't pushed**: they can go up with Claude's next push
* **Your uncommitted work**: Claude can edit a file that you're working on, and can commit it. When Claude acts without a message from you, Claude Code refuses these commands from Claude: `git stash`, `git reset`, `git checkout`, `git add -A`, and `git commit -a`

### Ask Claude to check with you first

To see `/ship`'s review findings or a reviewer's comment before Claude acts on them, send a message like this one while the review is running:

```text theme={null}
From now on, don't push code changes or reply to reviewers without asking me first. Show me the review findings and wait.
```

That message is a request to Claude, and Claude Code doesn't enforce it.

### Save instructions for watches in a repository

To tell Claude which checks matter and how to run the tests, save instructions at `.claude/skills/steward/SKILL.md` in the repository's top folder. [PR Steward reads the same file](/docs/en/pr-steward-pull-requests), and that section has an example.

Claude can skip a line that installs or downloads something, and what Claude Code blocks during a watch stays the same. If you add or edit the file yourself while a watch runs, the watch ends.

## Check, stop, or restart a watch

A watch (section: What Claude does during a watch) runs in your session, so you check it and stop it at the Claude Code prompt.

### Check whether a watch is running

In a terminal, type `/tasks` at the Claude Code prompt. Once the review is done and while Claude is idle, a running watch appears in the list as a scheduled task whose name starts with `/steward --tend`.

### What ends a watch

After a watch ends, look for a line that starts `Stopped watching`. [A watch stopped](/docs/en/ship-command-troubleshooting) lists reasons that it gives.

The watch ends in cases such as these:

| Where | What ends the watch |
| :- | :- |
| On the pull request | It's merged or closed, [PR Steward](/docs/en/pr-steward) labels it, or seven days pass. A watch that can't see checks or comments can continue after you close it |
| At the keyboard | In a terminal, you press `Esc` or `Ctrl+C` at the prompt or while Claude is working. One press can end the watch, with no confirmation. Stopping Claude in the Desktop app can end it too |
| In your checkout | You check out another branch, or change git's settings |
| In the session | The session ends, you start another watch or a `/loop` with a task, you run `/clear`, `/resume`, or `/branch`, or the session is in plan mode when Claude next checks the pull request |
| After a failure | An error, a declined prompt, or a usage limit can end it early |

### Stop or restart a watch

To end a watch, type `/ship stop` at the Claude Code prompt in the session that runs it. If Claude is working when you type it, the watch ends when the current turn does, so what Claude pushes or posts in that turn still reaches the pull request. To stop the turn as well, press `Esc`.

To start a watch again, type `/steward`, with any base branch or bot that you named.

## Decide where to run a watch

During a watch (section: What Claude does during a watch), Claude works with your sign-ins.

### What Claude Code blocks during a watch

When Claude acts without a message from you, Claude Code blocks Claude's direct `gh` and `git` commands that merge the pull request, approve it, turn on auto-merge, or force-push.

At those times, Claude Code also limits Claude's `gh` and `git` commands to a short list, and refuses tools that the watch doesn't need, such as connectors, `WebFetch`, and `WebSearch`. To see these limits, type `/ship terms` while the watch runs.

> [!WARNING]
>
> The watch uses your `gh` and `git` sign-ins, so it could still merge a pull request that your repository's branch rules let you merge without another person's approval. See When a watch can lead to a merge. A setting in your session, such as a permission rule or a hook, can [let commands past the limits](/docs/en/ship-command-troubleshooting).

### Code that a watch runs on your computer

Code from each of these sources can run on your computer during a watch, with your credentials:

| Source | What happens |
| :- | :- |
| The base branch | Claude can merge the base branch into yours, including scripts that run by themselves |
| Other people's pushes to your branch | Claude is instructed to merge them in |
| Programs from your branch, such as your tests | Claude runs them. They can merge or force-push with your credentials. Claude Code checks only the command that starts them, under the session's permission mode |
| Your Claude Code hooks | They run without asking, and may run a file that Claude has edited |
| [`.claude/skills/steward/SKILL.md`](/docs/en/pr-steward-pull-requests) | Claude follows it if your checkout has one. Anyone who can merge to the repository can write that file |

If Claude Code sees that a merge of the base branch or of other people's pushes would change its settings, `.mcp.json`, or git's config files, Claude leaves that merge to you.

### Whose comments to trust

Comments can lead Claude to run commands and push, so only add reviewers and bots you trust. Filtering by author isn't a security boundary. On Bitbucket and Azure DevOps, Claude can act on comments from default and required reviewers even without push access.

### When a watch can lead to a merge

Cases such as these can lead to a merge:

| Case | What happens |
| :- | :- |
| Auto-merge, or auto-complete, is on for the pull request | The host merges once the checks and reviews allow. What Claude does during the watch, such as resolving a thread, can bring that about. To prevent that, turn off auto-merge or auto-complete |
| In a terminal session, you type a message while Claude is idle | Claude Code's limits (section: What Claude Code blocks during a watch) are off while Claude answers your message. They're also off while Claude handles a background task's result that arrives during that time. In auto mode, Claude may then be allowed to merge |

### Permission rules and hooks that apply to /ship and /steward

Claude Code runs `/ship`'s own commit, push, and pull request commands itself, [outside the sandbox](/docs/en/sandbox-reference). During a watch, when Claude acts without a message from you, it writes its git fetches, merges, commits, and pushes in the form `git -c core.hooksPath=/dev/null push`. On native Windows, the form is `git -c core.hooksPath=//./NUL push`.

This table shows how rules and hooks apply:

| Setting | For `/ship`'s own commit and push | During a watch |
| :- | :- | :- |
| A [deny rule](/docs/en/permissions) such as `Bash(git push *)` | `/ship` leaves those steps to you | No watch starts |
| A rule that asks on `Bash(git push *)` or `Bash(git *)` | `/ship` can still commit and push (section: What differs by code host) without that prompt | The rule applies, including in auto mode. When the rule prompts you, the watch waits for your answer |
| Auto mode's check, and tool hooks such as `PreToolUse` | They don't run. In VS Code and the Desktop app, `/ship` can skip the commit and push if your organization or the repository has a `PreToolUse` or `PermissionRequest` hook on shell commands | They don't apply to the `gh` and `git` commands that Claude Code runs itself, outside the sandbox, for example to read the pull request |
| Git hooks in the repository's hooks folder | They run | They don't run for Claude's fetches, merges, commits, and pushes on those turns |

### Where your GitLab, Bitbucket, or Azure DevOps token goes

On GitLab, Bitbucket, and Azure DevOps, Claude Code reads and writes through the host's web API. It can send that API the token or password that git keeps for the repository's HTTPS address. An SSH remote doesn't prevent that, except in a [limited watch](/docs/en/ship-command-troubleshooting).

Claude Code handles that sign-in this way:

* **Where it's sent**: gitlab.com, api.bitbucket.org, dev.azure.com, or your self-hosted server. You're asked first only for a self-hosted server
* **Where git's sign-in is kept**: in your git [credential helper](https://git-scm.com/docs/gitcredentials). The `store` helper keeps it unencrypted on disk
* **Where a pasted token is kept**: a token that you paste into a sign-in dialog is kept in the macOS Keychain or [with your Claude login](/docs/en/authentication)
* **To stop the web API calls**: add the host's name, with no port, to [`sandbox.network.deniedDomains`](/docs/en/settings-reference). That also stops `/ship`'s commit and push. A notice that Claude Code is `about to read` the API can still appear, but the call isn't made. Git commands that Claude Code runs itself still contact the host

## Turn off /ship and /steward for your organization

To turn off both commands, set these keys under [`skillOverrides`](/docs/en/skills) in [managed settings](/docs/en/managed-settings). `ship-local` is the skill behind `/ship`.

This example turns off both:

```json theme={null}
{
  "skillOverrides": {
    "ship-local": "off",
    "steward": "off"
  }
}
```

You can also set [`CLAUDE_CODE_DISABLE_SHIP`](/docs/en/env-vars) to `1`, for example under `env` in managed settings.

To stop `/ship`'s own pushes, put a [deny rule](/docs/en/permissions) such as `Bash(git push *)` in managed settings. With that rule, no watch starts.

## Arguments for /ship and /steward

To combine arguments, put the effort level first, as in `/ship low +my-lint-bot`.

| You type | Commands | What it does |
| :- | :- | :- |
| `low`, `medium`, `high`, `xhigh`, or `max` | `/ship` | Asks for a review at that effort level. The default is `high` |
| `41`, or a pull request's URL | `/ship`, `/steward` | On GitHub, works on that pull request. For a watch, it has to be your own, with its branch checked out |
| `+botname` | `/ship`, `/steward` | Also reads that bot's comments (section: Add a reviewer or a review bot) |
| `origin/develop`, or another remote and branch | `/ship`, `/steward` | On GitLab, Bitbucket, and Azure DevOps, names the base branch. Type it from a branch other than the default branch |
| Your repository's web address | `/ship`, `/steward` | Connects a self-hosted GitLab or Bitbucket server (section: Connect a self-hosted server) |
| `stop` | `/ship`, `/steward` | Ends the watch |
| `terms` | `/ship`, `/steward` | Shows what Claude may do during a watch and what limits it. Type it while the watch runs to see your host's terms |

## Related resources

* [Troubleshoot `/ship` and `/steward`](/docs/en/ship-command-troubleshooting): messages that the commands print, and what to do


Source: https://code.claude.com/docs/en/ship-command-troubleshooting

# Troubleshoot /ship and /steward

> Look up a message or a symptom from `/ship` or `/steward`: a missing command, nothing committed or pushed, a watch that didn't start, or one that stopped.

[`/ship`](/docs/en/ship-command) is a Claude Code command that opens a pull request or merge request on GitHub, GitLab, Bitbucket, or Azure DevOps. Claude reviews your change, then keeps working on the pull request from your session. This ongoing work is called a watch. `/steward` starts a watch on a pull request that's already open.

To find a message that Claude Code printed, search this page for its words.

The following table lists problems with `/ship` and `/steward` and the section that covers each:

| What happened | Go to |
| :- | :- |
| `/ship` isn't in the `/` menu, or Claude Code doesn't recognize it | /ship isn't available in your session |
| You typed the command and it printed a message without starting | /ship or /steward printed a message and didn't start |
| It ran, and nothing was committed or pushed | /ship committed or pushed nothing |
| On your company's own GitLab or Bitbucket server, `/ship` opened nothing, or Claude can't see checks or comments | Claude Code can't use a self-hosted server's web API |
| Your repository is on GitLab, Bitbucket, or Azure DevOps | /ship on GitLab, Bitbucket, or Azure DevOps |
| The pull request is open, and Claude isn't following up on it | No watch started |
| Claude was following up, and stopped | A watch stopped |
| A message appeared while Claude was following up | Messages during a watch |
| The pull request isn't what you expected | Pull request results that you didn't expect |
| A custom `/ship` or `/steward` command stopped working | A custom /ship or /steward command stopped loading |

## /ship or /steward is missing or doesn't start

Start here when the command is missing, or when it prints a message.

### /ship isn't available in your session

`/ship` is missing from the `/` menu, typing it starts `/code-review`, or you see `Unknown command: /ship`. If you're in a cloud session, run `/ship` from the Claude Code CLI in your local clone instead.

On your own machine, take these steps:

1. Run `claude update` in your shell, then quit and start `claude` again. In VS Code or the Desktop app, update the extension or [the app](/docs/en/desktop) instead, then start a new session.
2. If `/ship` is still missing, quit and start `claude` once more, because a new feature [can take a second start](/docs/en/env-vars) to show.
3. Outside the Desktop app, run `/status` at the Claude Code prompt. Its `Setting sources` line lists the settings that loaded. In each of your own [settings files](/docs/en/settings), remove [`disableBundledSkills`](/docs/en/settings-reference) and any `ship-local` entry under [`skillOverrides`](/docs/en/skills). To change managed settings, ask your administrator.
4. Check whether your session [skips feature-flag fetching](/docs/en/env-vars). On a third-party provider or in a Claude apps gateway session, `/ship` requires Claude Code v2.1.331 or later. In any other session, unset any variable that turns fetching off, such as `DISABLE_TELEMETRY`. In the Desktop app with a third-party provider, `/ship` and `/steward` can be off, so run them from the CLI.
5. Check whether [`CLAUDE_CODE_DISABLE_SHIP`](/docs/en/env-vars) is set, in your shell or under `env` in a settings file. Unset it, then quit and start `claude` again. The variable requires Claude Code v2.1.331 or later.

### A skillOverrides entry turns off /ship or /steward

If you see `Skill "ship-local" is disabled via skillOverrides`, or the same message for `steward`, remove the command's [`skillOverrides`](/docs/en/skills) entry from your settings. To change an entry in managed settings, ask your administrator.

### /ship or /steward printed a message and didn't start

This table lists messages that `/ship` or `/steward` prints without starting, by their opening words, and what to do:

| Message | What to do |
| :- | :- |
| `This session was started by another session` | Run it in a session that you started yourself |
| `Usage: /ship` or `Usage: /steward` | Check what you typed against [the arguments](/docs/en/ship-command) |
| `Nothing started. /ship starts only from a line that you type`, or the same for `/steward` | Type the command yourself at the Claude Code prompt. It doesn't start from `claude -p` or from a program |
| `Nothing started. This line` | Type the command yourself at the Claude Code prompt |
| `Nothing started. Claude Code's built-in /ship is turned off while`, or the same for `/steward` | Unset the variable that the message names, such as `CLAUDE_CODE_DISABLE_SHIP`, then start Claude Code again |
| `Nothing started. Claude Code's built-in /ship doesn't start in this kind of session`, or the same for `/steward` | You typed it somewhere such as `claude -p`. Run `claude` in a terminal and type the command there |
| `Nothing started. /ship is a command built into Claude Code`, or the same for `/steward` | Another command, such as a plugin's, has the same name. To run the built-in command, type the same line again. To run the other one, follow the message, which gives its name or says where to find it |
| `Bundled skills are disabled by your organization's policy` | Ask an Owner to turn on [**Plugins and skills**](https://claude.ai/admin-settings/skills?tab=policy) |
| `/ship didn't start:` or `/steward didn't start:` | The rest of the message says what to check. In plan mode, for example, [leave plan mode](/docs/en/permission-modes), then run the command again |
| `/ship is turned off right now`, or the same for `/steward` | If the message says to run `/login`, do that at the Claude Code prompt, then run the command again. Otherwise, one cause is that `CLAUDE_CODE_DISABLE_SHIP` was set after the session started, for example under `env` in a settings file. Unset it, quit and start `claude` again, then run the command |
| `/ship can't start from a queued message` or `/steward can't start from a queued message` | Wait until Claude has finished, then run it again |

### The GitHub CLI isn't ready

`/ship` and `/steward` reach GitHub through the GitHub CLI, `gh`:

| Message | What to do |
| :- | :- |
| `GitHub CLI (gh) isn't installed` or `GitHub CLI (gh) isn't signed in` | Install it, run `gh auth login` in your shell, then run the command again |
| `Claude Code can't find GitHub CLI (gh)`, on [native Windows](/docs/en/setup) | Install the GitHub CLI if you haven't. Quit Claude Code and the terminal, editor, or app that it runs in. Run `gh auth login` in a new terminal, then start Claude Code and run the command again |
| `gh couldn't tell me about a pull request here` | The words in parentheses say what failed. To see `gh`'s own error, run `gh pr view` in your shell. One cause is that none of your checkout's remotes is on a GitHub host that `gh` is signed in to. For GitHub Enterprise, run `gh auth login --hostname HOST` in your shell |
| `I can't watch the branch with git alone` or `I can't watch this branch:` | None of your checkout's remotes is on a GitHub host that `gh` is signed in to. For GitHub Enterprise, run `gh auth login --hostname HOST` in your shell, then run the command again. On another host, the message or the lines above it say what to fix, such as pushing the branch first. See [Open a pull request yourself](/docs/en/ship-command) or a self-hosted server's web API |

## /ship committed or pushed nothing

In some cases, `/ship` leaves the commit or the push to you and says why. Its message can start with `Nothing committed or pushed`, `Nothing pushed`, `I didn't push anything`, `There is no pull request to watch`, or `This branch has no open pull request`. See also /ship on GitLab, Bitbucket, or Azure DevOps.

In VS Code and the Desktop app, the message can say `didn't commit or push anything`. Causes there also include [sandboxing](/docs/en/sandboxing) turned on and [some hooks](/docs/en/ship-command). In those cases, commit on a branch other than the default branch and open the pull request yourself. Otherwise, find your case and take the step in its row. Either way, run `/ship` again with the same arguments.

### Public repositories and files that /ship doesn't commit

`/ship` looks at the repository and at each changed file's name before it commits:

| Case | What to do |
| :- | :- |
| `For a public repository /ship doesn't commit anything for you` or `from this window /ship doesn't push to a public one` | Commit your work yourself, on a branch other than the default branch. If you're in VS Code or the Desktop app, switch to a terminal session |
| `By its name, this file may hold secrets` or `By their names, these files may hold secrets`, for a changed file such as `.env` or `password.txt` | If it holds no secret, commit your work yourself, on a branch other than the default branch. Otherwise, set it aside, for example with `git stash push -u -- <file>` in your shell |
| The message names empty files that you didn't create, such as `.bashrc` or `.gitconfig` | On Linux and WSL2, the [sandbox](/docs/en/sandboxing) keeps empty files in your checkout while a sandboxed command runs. The sandbox needs them until the command ends, so don't stash, commit, or delete them before then. Stop the command, for example from [`/tasks`](/docs/en/commands), or wait for it to end, and the sandbox removes them. If they stay after every sandboxed command has ended, [remove the leftover files](/docs/en/errors) |
| `Your work changes files that can run code or set rules elsewhere`, for a file that configures git, CI, or a coding agent, such as `.gitignore` | Commit your work yourself, on a branch other than the default branch |

### Branches that /ship can't commit to or push

`/ship` needs a branch that it can commit to and push:

| Case | What to do |
| :- | :- |
| `there is nothing here to open one for`: you have no uncommitted changes, and every commit on the branch is already on the default branch, or merging them would change nothing there | Make a change, or check out the branch that holds your work |
| `you're on the default branch, which /ship never pushes` | Move your commits to a new branch, for example with `git switch -c <branch>` in your shell |
| You're in detached HEAD state, or in the middle of a rebase | Check out a branch, or finish the rebase |

### Deny rules that forbid a commit or push

A [deny rule](/docs/en/permissions), such as `Bash(git push *)`, can forbid the commit, the push, or opening the pull request. If whoever set the rule agrees, take those steps yourself.

A watch needs `git commit` and `git push` as well. If the rule forbids one of them, have it removed (section: A tool, rule, or hook blocks a watch) before you run `/ship` again.

### Your pull request is already open

Messages such as these mean that `/ship` left newer work off your open pull request:

| Message | What it means | What to do |
| :- | :- | :- |
| `/ship didn't commit your uncommitted work` | Causes include a public repository, auto-merge turned on, and a merge or cherry-pick in progress. If no watch can start (section: No watch started), the review covers your uncommitted work. Otherwise, a review doesn't cover it, and your unpushed commits [can go up with Claude's next push](/docs/en/ship-command) | If the message gives a `git push` line, commit the work yourself, then run that line. Otherwise, run `/ship` again when the message says to |
| `Nothing pushed` or `Nothing committed or pushed`, with a sentence about your unpushed commits, in a terminal | `/ship` didn't push those commits, for example because a file in them has a name such as `password.txt`. No watch starts, and a running watch on that pull request in this session ends | If the commits should go up, run the `git push` line in the message. If not, take the file out of every unpushed commit. Then run `/ship` again |

### GitHub Enterprise and forks

The following table shows what to do when `/ship` doesn't open the pull request:

| Message | What to do |
| :- | :- |
| `doesn't show a sign-in there` | For GitHub Enterprise, run `gh auth login --hostname HOST` in your shell |
| `can't tell that the remote` | Push the branch and open the pull request yourself |

From a fork, push the branch and open the pull request yourself, then run `/ship`. To start a watch, make sure your checkout also has a remote for the repository that the pull request goes to.

## /ship on GitLab, Bitbucket, or Azure DevOps

On [GitLab, Bitbucket, or Azure DevOps](/docs/en/ship-command), if you see a message about signing in, follow any steps that it lists. The message can start `Sign in to GitLab so` or `git gave Claude Code no sign-in for`.

If a message mentions `gh` or GitHub, run `git remote -v` in your shell. If the output lists a remote on github.com, `/ship` and `/steward` treat the checkout as a GitHub one. If you don't need that remote, remove it, as in `git remote remove upstream`.

### Claude Code can't use a self-hosted server's web API

These signs can mean that Claude Code can't use your GitLab or Bitbucket server's web API yet:

| Message | What to do |
| :- | :- |
| `gh can't read a pull request from this checkout` or `Claude can't see checks or comments on` | [Set up your server](/docs/en/ship-command) from a terminal |
| `because it doesn't trust the server's certificate` | For example, your company's own certificate authority (CA) signed the server's certificate. Set [`NODE_EXTRA_CA_CERTS`](/docs/en/network-config) to its CA file, then restart Claude Code |

### /ship didn't commit or push by itself

If a message starts `/ship didn't commit or push by itself` or `Nothing pushed:`, the words after that give the cause. In VS Code and the Desktop app, the message starts `/ship didn't commit or push anything`. When you next type `/ship` or `/steward`, include any base branch that you named, as in `/ship origin/develop`.

| Message | What it means | What to do |
| :- | :- | :- |
| `A permission rule or a hook in this session applies` | A [permission rule](/docs/en/permissions) asks about a command such as `git push`, or a [hook](/docs/en/hooks) on shell commands comes from a source such as managed settings, an agent, or a skill | If Claude offers to push after the review, accept, open the merge request or pull request, and type `/steward`. Otherwise, [push your branch yourself](/docs/en/ship-command). Some hooks also block a watch (section: A tool, rule, or hook blocks a watch) |
| `Claude Code's network settings, your organization's policy` | A setting or a policy stops the web API call, for example [the host in `sandbox.network.deniedDomains`](/docs/en/ship-command), or a [managed domain allowlist](/docs/en/settings-reference) without `api.bitbucket.org` | For a network setting, change it if whoever set it agrees. Otherwise, [push your branch yourself](/docs/en/ship-command) |
| `Nothing pushed: the sandbox is on` or `Claude Code's sandbox is on, and` | The [sandbox](/docs/en/sandboxing) blocks your code host or the watch | Take the step that the message gives, or [push your branch yourself](/docs/en/ship-command) |
| `Claude Code's sandbox would stop the watch`, before v2.1.352 | For example, the [sandbox](/docs/en/sandboxing) is on and the session isn't in auto mode | If you aren't in auto mode, [switch to auto mode](/docs/en/permission-modes), then run `/ship` again. Otherwise, [push your branch yourself](/docs/en/ship-command) and follow its checks and comments on your host |
| `may land merge request` or `may land pull request` | Your merge request or pull request is already open, and the host may merge it by itself, as with auto-merge on | To keep it from merging without your newer work, turn off auto-merge on GitLab or cancel auto-complete on Azure DevOps. On bitbucket.org, remove the pull request from the merge queue. Then commit that work and run `git push <remote> <branch>` in your shell |
| `Couldn't reach`, or `didn't answer, or it has no branches yet` | For example, the host redirects your remote's address | Run `git ls-remote <remote>` in your shell. If it prints `warning: redirecting to` and an address, run `git remote set-url <remote>` with that address, then run `/ship` again. Otherwise, follow any steps in the message, or [push the branch yourself](/docs/en/ship-command) |

If `/ship` goes to the review with no `/ship didn't commit or push` message and commits nothing, [push your branch](/docs/en/ship-command). Causes include:

* A Claude Code version before v2.1.348
* A self-hosted server whose web API Claude Code can't use, or for which you answered **No** or **Not now** to [the question about your server](/docs/en/ship-command)
* A gitlab.com, bitbucket.org, or Azure DevOps remote whose address uses an SSH host alias. First switch the remote to its `https` address, ending in `.git` on GitLab.
* A new branch, if the clone has more than one remote or your [network settings](/docs/en/ship-command) block the host
* In VS Code or the Desktop app, a project hook on shell commands (section: A tool, rule, or hook blocks a watch), if your branch is already on the remote. The hook also blocks `/steward` until you change it.
* A session with a limited watch (section: Your session has a limited watch), such as one that uses a Claude API key or Amazon Bedrock

### A watch misses checks or comments

These messages mean that Claude can't see a check or a comment, when `/ship` starts or during a [watch](/docs/en/ship-command). When you type `/steward` again, include any [arguments](/docs/en/ship-command) that you used.

| Message | What to do |
| :- | :- |
| `rejected your token`, `rejected your sign-in`, `refused access to this repository`, `refused git's saved`, or `refused your saved sign-in` | Follow the steps under that message to replace your [saved token](/docs/en/ship-command), or type `/steward` to get them. Then retype the `/ship` or `/steward` command that first printed the message |
| `Watch its comments yourself` | Type `/steward` again in a terminal. On bitbucket.org, one cause is a token that lacks a scope, so [paste a new token](/docs/en/ship-command) if you're asked for one |
| `Claude can't see checks or comments on` | Claude Code couldn't use the host's web API when the watch started. Type `/ship terms`. If it gives a cause, fix it, then type `/steward` again. For a self-hosted server, see Claude Code can't use a self-hosted server's web API. On [a host of another kind](/docs/en/ship-command), such as Gitea, watch checks and comments yourself |
| `Claude Code found no open` | Your branch needs exactly one open merge request or pull request, opened by the account of your [saved token](/docs/en/ship-command) and not from a fork. If yours goes into another branch, type `/ship stop`, then `/steward origin/<branch>`. Otherwise, open one into the branch that the message names, or close the extra ones |

If Claude skips a reviewer's comments in a private repository on bitbucket.org or Azure DevOps, [allow that reviewer](/docs/en/ship-command).

### Claude skips a review bot's comments

To add a bot, type `/steward +` and its name. The name depends on your host:

* **GitHub**: its username, without `[bot]`
* **GitLab**: the username of a project member or GitLab Duo
* **bitbucket.org**: its display name, with spaces and punctuation removed. In a public repository, the bot has to be a default reviewer
* **Bitbucket Data Center**: the name at the end of its profile's web address
* **Azure DevOps**: its sign-in email address or account ID

### Your session has a limited watch

If your session [doesn't get `/ship`'s commit and push](/docs/en/ship-command), [open the pull request yourself](/docs/en/ship-command), then type `/ship`. The watch that follows resolves conflicts and pushes fixes. It doesn't support replies, resolving threads, re-runs, CI logs, optional Azure DevOps checks, or adding a reviewer or a bot.

On gitlab.com, bitbucket.org, and dev.azure.com, a limited watch can also read checks and new comments, unless the [HIPAA configuration](/docs/en/hipaa-setup) is applied or `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` is set. For that, create a token on your host and save it in git. The watch also needs a terminal session, an HTTPS remote, and an open pull request at its start.

## No watch started

A watch is Claude's ongoing work on your pull request, which starts after `/ship`'s review or when you type `/steward`. In some cases, no watch starts and Claude says why. Its message can contain `/steward didn't start.`, `I can't watch`, or `is running on pull request`.

Fix the cause, then type one of these commands, with any base branch that you named:

* **`/ship`**: if the message says to run `/ship` again, or your branch on GitHub has no pull request
* **`/steward`**: in other cases, to start the watch with no second review. If your branch has no pull request, [open one](/docs/en/ship-command) first

### Your pull request or branch isn't ready for a watch

Check the pull request and your checkout first:

| Cause | What to do |
| :- | :- |
| On GitHub, the branch has no pull request, and `/steward` doesn't open one | See /ship committed or pushed nothing |
| The pull request's branch isn't checked out in this session | Check it out |
| The pull request has a [PR Steward](/docs/en/pr-steward) label, such as `claude-pr-steward-watching` | To take over the pull request, [stop PR Steward](/docs/en/pr-steward-pull-requests) and pull the branch |

### A session setting blocks a watch

Some settings of the session keep a watch from starting:

| Cause | What to do |
| :- | :- |
| The session is in `bypassPermissions` mode | [Switch to a permission mode](/docs/en/permission-modes) other than plan mode |
| `this session runs in the background` | Open a new terminal in the checkout that holds the branch, run `claude`, and type `/steward` there |
| A message about an entry `on your PATH`, such as `entry 2 of 9 on your PATH is empty (a stray colon)` | Take the entry out of `PATH`, or write it as a full path. Edit `PATH` in your shell's profile or Windows environment variables, and in any `env` block of your Claude Code settings that sets `PATH`. On native Windows, also remove the line that adds the entry, such as `./node_modules/.bin`, from any [hook](/docs/en/hooks), `~/.bashrc`, or `~/.bash_profile`. Quit Claude Code, start it again from a new terminal, then type `/steward` |
| Your `PATH` holds a folder inside the checkout. This happens, for example, when you activate a Python virtual environment that's in the checkout, or start `claude` through `npx` or a package script | To start a session without that folder, run `deactivate` in your shell if you use a virtual environment, then start `claude` directly |

### A tool, rule, or hook blocks a watch

A watch on a GitHub pull request needs `gh`, `git commit`, and `git push`, and it doesn't start where a project's hook could approve commands:

| Cause | What to do |
| :- | :- |
| `gh` isn't installed or signed in | See The GitHub CLI isn't ready |
| `this gh is too old for a watch` | Update the GitHub CLI to 2.63 or later, then type `/steward` |
| A deny rule forbids a command that the watch needs, such as `git push` | Claude's message names the command and the settings that hold the rule. If whoever set it agrees, remove it there. To change a rule in managed settings, ask your administrator |
| The project sets a hook that could approve commands, for example a `PreToolUse` or `PermissionRequest` [hook](/docs/en/hooks) on shell commands in the checkout's `.claude/settings.json` | Follow the message, which names the file and says what to change |

### Cases where no watch can start

In these cases, `/ship` can still review your change:

* On native Windows, [Git for Windows](/docs/en/setup) is missing or Claude Code is [older than v2.1.339](/docs/en/setup)
* On GitHub, someone else opened the pull request
* On GitHub, you can't push to the repository that the pull request goes to, and another person has commented or reviewed. If this happens while a watch is running, the watch ends

## A watch stopped

A watch is Claude's ongoing work on your pull request, which starts after `/ship`'s review or when you type `/steward`. After one ends, look for a line that starts `Stopped watching`, which gives the reason.

To start the watch again, type the command that the line gives, if it gives one. To check whether a watch is still running, type [`/tasks`](/docs/en/ship-command) in a terminal session while Claude is idle.

Each reason in this table can follow "because" in the `Stopped watching` line:

| Reason | What happened |
| :- | :- |
| `the watch was cancelled`, or `its check-in was cancelled` | You pressed `Esc` or `Ctrl+C` at the prompt or while Claude was working, or stopped the task in `/tasks`. Claude's messages call its work on the pull request a check-in. An `Esc` that closes the `/tasks` list leaves a watch running |
| `the watch couldn't go on` | Type the command that the line gives. If the watch doesn't start, Claude says why |
| `a watch doesn't carry over when a session is resumed` | The process that ran the watch has ended, for example because you closed the terminal. Running `claude --continue` in your shell brings back the conversation without the watch |
| `you moved to another session` | `/clear`, `/resume`, or `/branch` can do that |
| `another loop took its place`, or `its check-ins were replaced` | You started a `/loop` |
| `your new command took over this session` | You ran `/ship` or `/steward` again |
| `a deny rule now blocks a command that the watch runs`, or `a deny rule now forbids a command that the watch runs` | To see the rule, type `/permissions` in a terminal session or look in your [settings files](/docs/en/settings). See A tool, rule, or hook blocks a watch |
| `the watch reached its time limit` | About seven days passed |
| `Claude's last turn` or `the watch had no next check-in set` | Claude didn't set a next check-in during its last turn. For example, the turn ended in an error, or you declined a permission prompt. If the line says `Fix that first`, fix the error above it. To start the watch again, type the command that the line gives. Before v2.1.339, the line says `the watch stalled`, and before v2.1.331, `no next check-in was set` |
| `this session is in plan mode` | [Leave plan mode](/docs/en/permission-modes), then type the command that the line gives |
| `this session runs in the background` | Open a new terminal in the checkout that holds the branch, run `claude`, and type the command that the line gives |
| `you asked` | You typed `/ship stop` or `/steward stop` |
| `a file that gh, git, or /steward relies on changed` | See A file that the watch relies on changed |
| `a file that git or /steward relies on changed` | See A file that the watch relies on changed |

Where a row gives two wordings, the second is the one from before v2.1.331, unless the row names other versions.

`Nothing to stop. This session isn't watching a pull request`, or `No pull request is being watched in this session`, means that you typed `/ship stop` or `/steward stop` and no watch was running. Scroll up for a `Stopped watching` line.

### A file that the watch relies on changed

When something changes a file that `gh`, `git`, or `/steward` relies on, your watch ends. Check files such as these for changes:

* **Git's settings**: `git push -u`, `git branch -u`, and `git remote add` change them. An editor such as VS Code can also add a setting to `.git/config` when it opens the repository or you switch back to it
* **`.claude/settings.local.json`**: Claude Code writes it when you answer a permission prompt with "Yes, and don't ask again"

Review the change, then type the command that the `Stopped watching` line gives to start the watch again.

## Messages during a watch

These messages appear in your session during a watch:

| Message, or what you see | What to do |
| :- | :- |
| `Claude Code did not run this`, or `Not run · permission denied` | Claude tried a step, and a [limit on the watch](/docs/en/ship-command) or one of your rules or hooks refused it. The message also appears when the watch had already ended. Claude's messages call those limits "the fence" |
| `In this session there's a way around`, followed by `the watch's limits`, `these limits`, or `my limits` | A setting in your session, such as a rule, a hook, a plugin, or the sandbox, lets some commands past the [limits on the watch](/docs/en/ship-command). The text after the message names it. To see your rules, type `/permissions` in a terminal session or look in your [settings files](/docs/en/settings). To end the watch while you decide, type `/steward stop` |
| A line such as `1 comment not read (no write access, or a bot that you haven't named)` | Claude [skipped a comment](/docs/en/ship-command). Open the link in the message to read it. For a bot that you want Claude to read, type `/steward +` and its name. For a person's comment that you agree with, tell Claude what to change, or in a private repository on bitbucket.org or Azure DevOps, [allow that reviewer](/docs/en/ship-command) |
| `gh couldn't say where the pull request's head and base stand` | Claude Code refused one of Claude's pushes. To see `gh`'s own error, run `gh pr view` in your shell. Before v2.1.331, one cause is a GitHub CLI older than 2.63. Run `gh --version` in your shell to check. Update it, then type `/steward` to start the watch again |
| `A watch is on`, `The watch's limits still hold`, or `/ship is still starting` or the same for `/steward`, after you press `←` or type `/background` | Claude Code doesn't move a session to the background while a watch is on. To move it, first take the step that the message names, such as typing `/steward stop`, which ends the watch |
| `Claude resuming /loop wakeup` or `/steward --tend` in the session | Claude Code enters them when Claude checks the pull request during a watch. You can keep working as you are |
| `has stalled` | Claude has stopped checking. If the session stays idle, the watch ends within an hour. If you see `Fix that first` in the message, fix the error above it. To restart the watch, type the command in the message, such as `/steward 41` |
| `is waiting. Claude's last turn` or `is still waiting on an error` | If the message says that a sign-in or access failed, [look up the error above it](/docs/en/errors) and fix that first. To retry now, send Claude a message, which [can lift the watch's limits for that turn](/docs/en/ship-command). You can also type `/steward` to [restart the watch](/docs/en/ship-command). If you type `/steward` before the error is fixed, the `has stalled` message can appear |
| `terminal prompts disabled` or `Cannot prompt because user interactivity has been disabled` | Git needed a sign-in for the remote and couldn't ask you for one. To fix it, save a git sign-in for a watch |

### Save a git sign-in for a watch

If git can't ask you for a sign-in during a watch, save one that git can use without asking. Open a second terminal in your checkout, then run the shell commands for your message and host:

* **`terminal prompts disabled` on GitHub**: run `gh auth setup-git`, which sets up git to use your `gh` sign-in for all your repositories on GitHub
* **`terminal prompts disabled` on another host**: run `git config credential.helper` to check for a credential helper. If it prints nothing or `cache`, run `git help credentials` to pick a helper that keeps your sign-in, then run `git config --global credential.helper <helper>`. Git's `store` helper saves it unencrypted on disk. Then, even if a helper was already set, run `git push --dry-run --no-verify origin HEAD` and sign in when git asks
* **`Cannot prompt because user interactivity has been disabled`**: git already has a credential helper, so run `git push --dry-run --no-verify origin HEAD` and sign in when git asks

When you set up a helper, the watch ends (section: A file that the watch relies on changed). If you ran `gh auth setup-git` or set a helper, or the watch has already stopped, type `/steward` at the Claude Code prompt to start the watch again. Repeat any `+botname` or base branch that you named.

## Pull request results that you didn't expect

Start here when `/ship` ran, and something on your code host or in your repository surprised you:

| What you see | Why, and what to do |
| :- | :- |
| The pull request's title, or the commit message, is a line such as `Update greet.py and 1 more` | `/ship` falls back to that line when Claude can't write one from the session's conversation, for example in a session where you didn't discuss the change. Edit the title and description on your code host. Next time, run `/ship` in the session where you made the change, or commit your work yourself first, on a branch other than the default branch |
| Claude pushed commits or answered a reviewer before you saw them | In auto mode, or where your rules or the sandbox allow a command, a watch works that way. See [Ask Claude to check with you first](/docs/en/ship-command) |
| New uncommitted changes didn't reach the open pull request | See Your pull request is already open |
| `Not in the commit:`, followed by a file such as `CLAUDE.md` or a GitHub Actions workflow | To add the file to the pull request, commit it on the pull request's branch once the pull request is open. Then [run `git push origin <branch>`](/docs/en/ship-command) in your shell |
| `git pull` or `git push` asks for an upstream branch | `/ship` sets no upstream. Name the remote and branch, as in `git push origin <branch>`. Setting an upstream changes git's settings, which [ends a running watch](/docs/en/ship-command) |

## A custom /ship or /steward command stopped loading

These messages are about a custom skill or command. Its name is one that the built-in commands reserve, such as `ship`, `ship-local`, or `steward`:

| Message | What to do |
| :- | :- |
| `Not loaded: your /ship`, `Not loaded: a custom /ship`, or `Not loaded: custom /ship, /steward` | Rename the custom skill or command, then restart Claude Code |
| `Nothing started. A custom /ship isn't loaded`, or the same for `/steward` | To run the built-in command, type the same line again. To run the custom one, rename it, then restart Claude Code |

Leave a repository's `.claude/skills/steward/SKILL.md` as it is, because PR Steward and the watch read it as instructions. Neither message counts that file, so one that names `/steward` is about another skill or command.

### Keep a custom /ship or /steward without renaming

If you've already created your own skill or command called `/ship` or `/steward` and don't want the built-in versions to override it, you can turn them off. To do that, use the `CLAUDE_CODE_DISABLE_SHIP` environment variable, which turns off both together and requires Claude Code v2.1.331 or later. Before you set it, remove any `"off"` entry for your command under `skillOverrides`.

Add this [`env`](/docs/en/settings-reference) entry to your [user settings file](/docs/en/settings), or to a project's `.claude/settings.json` for everyone who starts sessions in its top folder, then restart Claude Code:

```json theme={null}
{
  "env": {
    "CLAUDE_CODE_DISABLE_SHIP": "1"
  }
}
```

To turn off only the built-in `/ship` and keep `/steward`, set `"ship-local": "off"` under `skillOverrides` in a settings file instead, then restart Claude Code. Requires Claude Code v2.1.333 or later.

To check that your command loaded, type `/` at the Claude Code prompt and look for its description or first line.

If your command is named `steward` and the repository has a `.claude/skills/steward/SKILL.md` file, check [which one runs](/docs/en/skills).

## Related resources

* [`/ship` and `/steward`](/docs/en/ship-command): what the commands do, how to run them, and what limits Claude during a watch
* [Permission modes](/docs/en/permission-modes): auto mode and the other permission modes
* [Hooks](/docs/en/hooks): the `PreToolUse` and `PermissionRequest` hooks


Source: https://code.claude.com/docs/en/code-review-local

# Review locally with /code-review

> Run `/code-review` in a Claude Code session to find bugs in your branch's changes, point the review at a pull request or path, and have Claude apply the fixes.

`/code-review` is a command you type at the Claude Code prompt, in the session where you're working. Claude reviews the changes on your branch, looks for correctness bugs, and reports what it found in your conversation.

The command works on any plan. The review runs in your own session, so it counts toward your plan's usage or API billing the same way the rest of the session does.

> [!NOTE]
>
> To have every pull request in a repository reviewed automatically on GitHub, see [Code Review](/docs/en/code-review), a managed service that an Owner or [Claude Ship admin](/docs/en/claude-ship) turns on.

`/review` is an alias of `/code-review`.

**1. Run /code-review**

Run the command:

```text theme={null}
/code-review
```

With no target, the review covers the changes on your current branch. To point the review at a pull request, another branch, a path, or a range of commits instead, see Choose what to review.

You can also add flags:

* `--fix`: also asks Claude to apply the findings to your working tree after the review. Its edits go through your [permission mode](/docs/en/permission-modes).
* `--comment`: posts the findings on a GitHub pull request as inline comments, or on a GitLab merge request (section: Post findings to a GitLab merge request) as a single note

**2. Keep working**

In a terminal session, the review runs as a background [subagent](/docs/en/sub-agents) with its own context window, so it doesn't fill your conversation. The findings arrive in your conversation when the review completes.

**3. Act on the findings**

Ask Claude to fix what the review found. With `--fix` or `--comment`, Claude applies or posts the findings as part of the review, and you may be asked to approve its edits.

## Choose what to review

To review something other than your current branch, type a target after the effort level and any flags. Claude receives that text as the review target. A target can be a pull request number, a branch name, a file path, or a Git revision range.

The following table shows what to type for common targets:

| To point the review at | Type |
| :- | :- |
| Your current branch and uncommitted changes | `/code-review` |
| Your last 15 commits | `/code-review HEAD~15..HEAD` |
| One branch against another | `/code-review main...my-feature` |
| A single commit, where `abc1234` is the commit's hash | `/code-review abc1234^..abc1234` |
| A pull request by number | `/code-review 1234` |
| A file or directory path | `/code-review src/auth` |

With no target, `/code-review` reviews your branch's commits ahead of your `origin` remote's default branch, plus your uncommitted changes to tracked files. These cases change which commits it reviews:

* **Branch stacked with Graphite or git-town**: Claude Code v2.1.347 or later compares against the parent branch when it detects the stack.
* **Any other case, on Claude Opus 5 at `medium` or `high` effort (section: Tune effort and arguments)**: the review compares against your branch's upstream, so it skips commits you already pushed there. To review the whole branch, pass a target such as `main...my-feature`.

With `ultra`, Claude Code reads the target differently, as Text after the effort level and flags describes.

## What the review reads and edits

Check these before you run a review, especially with `--fix`:

* **Edits**: without `--fix`, the review's instructions ask Claude for a report only. With `--fix`, they also ask it to apply the findings to your working tree. Either way, any edit goes through your permission mode.
* **Rewinding**: a background review applies its `--fix` edits outside your session's [checkpoints](/docs/en/checkpointing). After one, `/rewind` restores only the files Claude had already edited in your conversation. The review's edits to other files stay, so use git to revert them. When the review runs in the foreground (section: Run in the foreground), it edits your working tree during your own turn, so `/rewind` restores its edits as usual.
* **`CLAUDE.md`**: the review follows your `CLAUDE.md`, including in a non-interactive `-p` run.
* **Root `REVIEW.md`**: the review follows the root [`REVIEW.md`](/docs/en/code-review-customize) from your `origin` remote's default branch, as of your last fetch. Requires Claude Code v2.1.333 or later.
* **Subdirectory `REVIEW.md` files**: when you pass a commit range or omit the target (section: Choose what to review), the review also follows the default branch's `REVIEW.md` files in [most subdirectories](/docs/en/code-review-customize) with committed changes. Requires Claude Code v2.1.334 or later.

## How findings are reported

Claude reports the findings as text in the reply in both of these runs:

* In a terminal session, where `/code-review` runs the review as a [forked subagent](/docs/en/skills)
* In a `-p` run with text or JSON output

In a host application that requests the findings list, such as the [desktop app](/docs/en/desktop), Claude reports the review's findings through the [`ReportFindings` tool](/docs/en/tools-reference) instead. A host request applies at every effort level. When Claude fixes reported findings later in the session, it reports them again. Claude Code then marks each finding in the updated findings list as fixed, skipped, or no change needed.

A finding can have one of these severities, from most to least severe:

| Severity | Meaning |
| :- | :- |
| Important | A bug that should be fixed before merging, because the reviewed change adds it or makes it worse |
| Pre-existing | A bug already in the codebase that the change leaves as it was |
| Nit | A minor issue worth fixing: code that breaks a `CLAUDE.md` rule, or a bug that harms nobody, such as a misleading log message |

### Show nits and pre-existing bugs

Below `max` effort (section: Tune effort and arguments) on [Fable models](/docs/en/model-config) and Claude Opus 5.5 or later, `/code-review` hides pre-existing bugs and minor issues called nits by default. To include those findings, run `/code-review --include-nits --include-pre-existing`. This default applies in the terminal, and from Claude Code v2.1.347 with [`claude -p`](/docs/en/headless) and the [Agent SDK](/docs/en/agent-sdk/overview). From v2.1.348, it also applies in the [VS Code extension](/docs/en/vs-code), the [desktop app](/docs/en/desktop), and [cloud sessions](/docs/en/claude-code-on-the-web).

A nit or pre-existing bug still appears if Claude marks it as a security problem or a [`REVIEW.md`](/docs/en/code-review-customize) violation. In a `claude -p` run with text or JSON output, Claude marks these findings in the reply text with a `category` of `security` or `review-md`.

## Tune effort and arguments

Beyond `--fix` and `--comment`, the command takes these flags:

* `--post`: on an `ultra` cloud review of a `github.com` pull request, preselects posting the finished findings to the PR in the launch dialog. See [Post findings to the pull request](/docs/en/ultrareview). Requires Claude Code v2.1.227 or later.
* `--max-findings <n>`, `--max-findings all`, or `--max-findings default`: reports up to `n` findings in place of the review's usual limit, or lifts the limit with `all`. If the review reports through the `ReportFindings` tool, it reports at most 32. Later reviews reuse the value you typed until you pass `--max-findings default`, but a value passed in a non-interactive `-p` run isn't remembered. Requires Claude Code v2.1.288 or later.
* `--include-nits` and `--include-pre-existing`: show the nits and pre-existing bugs (section: Show nits and pre-existing bugs) that a review hides by default. Pass one or both. Requires Claude Code v2.1.339 or later.

Pass an [effort level](/docs/en/model-config) to trade coverage for confidence. At `low`, the review reports the findings it's most confident in, so you see fewer false positives. From `medium` through `max`, the review broadens coverage.

When you don't type a level, the review reuses the last level from `low` through `max` you typed, even in an earlier session. Claude Code shows a notice such as `Reusing high effort, the level you typed last time`. These rules decide which level a run uses:

* **Typing a level**: a level you type, like `/code-review high`, changes what later runs reuse
* **Non-interactive runs**: a level you pass in a non-interactive `-p` run doesn't update the remembered level
* **`ultra`**: the review neither uses nor updates the remembered level
* **No level ever typed**: the review uses the session's current effort

### Post findings to a GitLab merge request

When you pass `--comment` for a GitLab merge request, Claude Code posts the findings through GitLab's `glab` CLI. Requires Claude Code v2.1.257 or later. When `glab` isn't installed, Claude prints the findings in the terminal instead.

Pass the merge request as its URL or a `!123` reference. Claude Code treats a bare number or branch name as a merge request only when the checkout's origin is on `gitlab.com`. On a self-managed GitLab instance, pass the URL or `!123` form.

### Text after the effort level and flags

After the effort level and flags, Claude Code reads the rest of the line as the review target. The `ultra` argument changes that reading:

* **With `ultra`**: Claude Code reads a single word as a base branch or PR number. Longer text that doesn't name a branch or PR becomes [a note attached to the review](/docs/en/ultrareview). `/code-review ultra check my auth changes` reviews your current branch, and Claude relates the findings to your note.
* **Without `ultra`**: everything left is the review target, even when it starts with another command name. `/code-review /fix-issue 123` reviews with `/fix-issue 123` as target text instead of loading `/fix-issue` as a second [stacked skill](/docs/en/skills).

## Run in the foreground

To make the review run in the foreground, do one of these:

* Run it in non-interactive mode, with the `-p` flag or the Agent SDK. Claude Code waits for a local review and includes the findings in the response. For a cloud review, see [Run ultrareview non-interactively](/docs/en/ultrareview).
* Set [`CLAUDE_CODE_DISABLE_BACKGROUND_TASKS`](/docs/en/env-vars) to `1`, which also turns off other background task features
* Run `/code-review` again while an earlier review is still in progress

## Let Claude start the review

Claude can start `/code-review` on its own, without you typing the command:

* **When you ask in plain language**: ask Claude to review your changes and it can run the skill
* **From a scheduled task**: a [session-scoped scheduled task](/docs/en/scheduled-tasks) with `/code-review` as its prompt runs the review

A session-scoped scheduled task never launches the cloud review (section: Escalate to ultrareview), so schedule `/code-review` without the `ultra` argument.

To stop both Claude and scheduled tasks from starting the review while keeping `/code-review` available for you to type, add a [`skillOverrides`](/docs/en/skills) entry to a [settings file](/docs/en/settings) such as `~/.claude/settings.json`:

```json theme={null}
{
  "skillOverrides": {
    "code-review": "user-invocable-only"
  }
}
```

## Escalate to ultrareview

`/code-review ultra --fix` runs the deeper [ultrareview](/docs/en/ultrareview) in the cloud, then asks Claude to apply its findings to your working tree when they arrive back in your session.

Ultrareview uses its own scope:

* **What it compares**: your current branch against the repository's default branch, plus uncommitted and staged changes in the working tree
* **Sensitive files**: for uncommitted changes to files named like credentials or keys, such as `.env` and `*.tfvars` files, Claude Code follows the rules for [uploading a local repository to a cloud session](/docs/en/claude-code-on-the-web)
* **A different base**: pass a branch name, such as `/code-review ultra develop`, to compare against a different base

When the target is a `github.com` pull request, you can have Claude [post the finished findings to the PR](/docs/en/ultrareview) as a comment from your GitHub account. Requires Claude Code v2.1.227 or later.

> [!NOTE]
>
> Ultrareview requires authentication with a claude.ai account, among [other requirements](/docs/en/ultrareview). You can't run it if your organization has enabled Zero Data Retention, has the [HIPAA configuration](/docs/en/hipaa-setup) applied to Claude Code and Cowork, or uses [customer-managed encryption keys](https://platform.claude.com/docs/en/manage-claude/cmek) (CMEK). To review your changes locally, run `/code-review`.
>
> Ultrareview isn't available on Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry. If you run `/code-review ultra` on those providers, Claude Code runs a local review in your session instead.

To run a cloud review from a script or CI job, use the [`claude ultrareview` subcommand](/docs/en/ultrareview), which waits for the findings and prints them to stdout.

## Measure reviews with `/eval-builder`

To find out which of your repository's past bugs `/code-review` catches, or to test a `REVIEW.md` change before you merge it, run [`/eval-builder`](/docs/en/eval-builder).

## Change or build on the review

`/code-review` is a [bundled skill](/docs/en/skills): its instructions are built into Claude Code, so there is no `SKILL.md` file on disk to open or edit. To give reviews project rules to follow, add them to a `REVIEW.md` file (section: What the review reads and edits). To go further, start from one of these pages:

* **Replace the command**: write a project or personal skill named `code-review` to replace `/code-review`. See [Resolve skills that share a name](/docs/en/skills).
* **Build your own reviewer**: write a reviewer [subagent](/docs/en/sub-agents) or a review [skill](/docs/en/skills)
* **Use a neighboring command**: [`/simplify`](/docs/en/commands) reviews for cleanup only and applies its fixes, and [`/verify`](/docs/en/skills) runs your app to confirm a change works

## Related resources

* [Code Review](/docs/en/code-review): the managed service that reviews every pull request on GitHub for your organization
* [Ultrareview](/docs/en/ultrareview): setup, limits, and cost of the deeper cloud review
* [Commands](/docs/en/commands): the one-line reference for `/code-review`, `/review`, `/simplify`, and `/verify`
* [Skills](/docs/en/skills): how bundled skills work and how to write your own


Source: https://code.claude.com/docs/en/eval-builder

# Test and tune code review with /eval-builder

> Find out which of your past bugs `/code-review` catches, tune `REVIEW.md` from the results, and test Claude Approvals classifiers.

The `/eval-builder` command shows you which of your repository's past bugs [`/code-review`](/docs/en/code-review-local) misses, and helps you write [`REVIEW.md`](/docs/en/code-review-customize) rules so that it catches more of them.

It builds an eval that runs `/code-review` on old pull requests from your Git history, to see if the review would have caught their bugs.

The first time you run `/eval-builder`, Claude takes you through these steps:

1. **Find past bugs**: Claude finds pull requests that introduced a bug you later fixed, and saves them as a test set.
2. **Test the review**: `/code-review` reviews each pull request in the set as it was when you merged it, and you see which bugs it catches.
3. **Fix the gaps**: you add a rule to `REVIEW.md` for the bugs it missed, then run the test again to see if the rule helped.

`/eval-builder` can also test a custom classifier for [Claude Approvals](/docs/en/approvals).

## When to use `/eval-builder`

Use `/eval-builder` when:

* **You want to evaluate `/code-review` on your own code**: see which past bugs it catches, and where it has gaps
* **A bug got through review**: find out why `/code-review` missed it, and close the gap with a `REVIEW.md` rule
* **You're changing your root `REVIEW.md`**: check that the change helps before you merge it

## Requirements for `/eval-builder`

`/eval-builder` is in public beta. To use it, you need:

* A [Claude subscription](/docs/en/feature-availability). API keys aren't supported, so if you've set the [`ANTHROPIC_API_KEY` environment variable](/docs/en/authentication) in your shell or settings, remove it before you start Claude Code.
* Claude Code v2.1.346 or later
* Telemetry left on. `DISABLE_TELEMETRY`, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`, and [a few other settings](/docs/en/env-vars) turn `/eval-builder` off.
* A full clone of a Git repository whose history includes bug fixes or reverts
* For code review evals, a session [model](/docs/en/model-config) other than Claude Opus 5, such as Claude Opus 5.5, to run and score the reviews
* For code review evals on native Windows, [Git Bash](/docs/en/setup)

On a Claude subscription, `/eval-builder` isn't available to organizations that have [HIPAA enabled](/docs/en/hipaa-setup).

## Use `/eval-builder` to test `/code-review`

To start an eval, open Claude Code in your terminal at your repository root and run `/eval-builder` at the prompt:

```text theme={null}
/eval-builder
```

Claude then takes you through building a test set, running an eval, growing the set, and tuning `REVIEW.md`. When you run the command again, Claude reuses your saved set.

### Build a test set

A test set is a list of past pull requests to run `/code-review` on. Some introduced a bug that you later fixed, and the others are healthy, with no known bug.

Claude finds the pull requests for you, and you check them:

1. Tell Claude where you record incidents, or have it use Git history alone. It finds up to three pull requests that introduced a bug, plus similar healthy ones.
2. Check that each pull request introduced its bug and that the description is right. Then tell Claude to save the set to the `.claude/code-review/eval/` folder.

To share the test set with your team, commit that folder.

### Run an eval

An eval runs `/code-review` on each pull request in your test set, and checks whether it reports the bugs you already know about. To start one, approve the run when Claude offers it. By default, `/code-review` reviews each pull request three times at `high` effort.

> [!NOTE]
>
> Building the test set and running the eval both count toward your usage. Before each run, Claude shows the number of reviews and the run's cost limit, and your total can be higher than that limit.

### Read eval scores

When an eval finishes, Claude shows how many of the known bugs `/code-review` caught, and how many comments it made on healthy pull requests.

This shortened example is from a first run on a public repository:

```text theme={null}
Recall      3 of 4 findings caught
Noise       4.1 comments per review of a healthy PR, 0.3 of them important
```

These lines show how well `/code-review` did:

* **Recall**: how many of the known bugs `/code-review` caught. Each bug is one finding, and a pull request can have more than one. A bug counts as caught when more than half of its pull request's reviews give it a severity of important.
* **Noise**: how many comments `/code-review` makes, on average, when it reviews a healthy pull request. The count includes [nits and pre-existing bugs that a review can hide](/docs/en/code-review-local). Comments that you label as real bugs don't count.

> [!NOTE]
>
> These scores are for the `/code-review` command. The [Code Review](/docs/en/code-review) service, which comments on your pull requests on GitHub, runs its own review, so its results can differ.

Each score combines the results from many pull requests. To see which bugs `/code-review` missed and why, ask Claude. The results are saved next to your test set, so you can ask about earlier runs too.

To label important comments on healthy pull requests as real bugs, ask Claude to list them. If noise drops after a `REVIEW.md` change, ask Claude which comments disappeared. Some may have been real bugs.

### Grow a test set

Before you test a `REVIEW.md` rule, have Claude add more pull requests to your test set. Aim for at least 20 that introduced a bug, and as many healthy ones, so that your scores are steady enough to compare.

After you fix another bug, run `/eval-builder` again and have Claude add the pull request that introduced it.

### Tune `REVIEW.md`

Once your test set has 20 pull requests that introduced a bug, the eval keeps about a third of it as a final check. You see only total scores for that third, so you can tell whether a rule also works on bugs you didn't write it for.

Test each `REVIEW.md` rule before you merge it:

1. To keep your runs comparable, [disable auto-updates](/docs/en/setup), and keep the same model and test set.
2. To see how much scores vary between identical runs, run the eval twice before you change `REVIEW.md`.
3. Add a rule to the `REVIEW.md` at your repository root, or ask Claude to suggest one. Create the file if you don't have one.
4. Run the eval again. Claude shows whether the scores changed by `more than chance`, and recommends whether to keep the rule.
5. To make [`/code-review` follow the rule](/docs/en/code-review-local), merge `REVIEW.md` into your default branch. The managed Code Review service [reads the same file](/docs/en/code-review-customize), so its reviews can change too.

## Use `/eval-builder` to test an Approvals classifier

To check a [custom classifier's](/docs/en/approvals-classifiers) answers before you merge it, run `/eval-builder classifier` followed by the classifier's name at the Claude Code prompt in your terminal. Along with the requirements for `/eval-builder`, the classifier's [`outputs`](/docs/en/approvals-classifiers) key has to use `criteria` or `ordinal` types.

This example tests a classifier named `change_risk`:

```text theme={null}
/eval-builder classifier change_risk
```

Claude helps you pick past pull requests, and you say which answer the classifier should give for each one.

The eval then runs the classifier on them and shows how many answers were right, as in this shortened summary:

```text theme={null}
Right       5 of 6 answers (83%), each by more than half of its case's 3 reviews
Wrong       pr-2092 (high, expected risk = low)
```

To fix a wrong answer, change the classifier's files in your working tree and run the eval again. Classifier evals also count toward your usage (section: Run an eval).

## Related resources

* [Review locally with `/code-review`](/docs/en/code-review-local): run the review that `/eval-builder` tests
* [Customize Code Review](/docs/en/code-review-customize): write the `REVIEW.md` rules you test
* [Approvals classifiers](/docs/en/approvals-classifiers): write the custom classifier you test


Source: https://code.claude.com/docs/en/ultrareview

# Find bugs with ultrareview

> Run a deep, multi-agent code review in the cloud with /code-review ultra to find and verify bugs before you merge.

> [!NOTE]
>
> Ultrareview is a research preview feature. The feature, pricing, and availability may change based on feedback. The command is `/code-review ultra`. When ultrareview is available to your account, `/ultrareview` is an alias.

Ultrareview is a deep code review that runs as a [cloud session](/docs/en/claude-code-on-the-web) on Anthropic's infrastructure. When you run `/code-review ultra`, Claude Code launches a fleet of reviewer agents in a cloud sandbox to find bugs in your branch or pull request.

Compared to a local `/code-review`, ultrareview offers:

* **Higher signal**: every reported finding is independently reproduced and verified, so the results focus on real bugs rather than style suggestions
* **Broader coverage**: a larger fleet of reviewer agents explores the change in parallel, which surfaces issues that a local review can miss
* **No local resource use**: the review runs entirely in a cloud sandbox, so your terminal stays free for other work while it runs

## Requirements

Ultrareview requires authentication with a claude.ai account because it runs as a cloud session on Anthropic's infrastructure. To switch from an API key, unset `ANTHROPIC_API_KEY` or any other [credential that takes priority over a `/login` sign-in](/docs/en/authentication), restart Claude Code, then run `/login` with your claude.ai account.

Your plan, provider, and organization also affect whether you can run ultrareview:

* **Team and Enterprise plans**: you need Claude Code v2.1.321 or later, access to [cloud sessions](/docs/en/claude-code-on-the-web), and usage credits turned on (section: Pricing and free runs) for your organization. On an earlier version, `/code-review ultra` runs a local review in your session instead.
* **Amazon Bedrock, Google Cloud's Agent Platform, and Microsoft Foundry**: ultrareview isn't available, and `/code-review ultra` runs a local review in your session instead
* **Compliance settings**: you can't run ultrareview if your organization has enabled Zero Data Retention, has the [HIPAA configuration](/docs/en/hipaa-setup) applied to Claude Code and Cowork, or uses [customer-managed encryption keys](https://platform.claude.com/docs/en/manage-claude/cmek) (CMEK)
* **Self-hosted environments**: Claude Code refuses to start ultrareview while your organization has the [**Allow self-hosted environments** setting](/docs/en/self-hosted-environments) turned on

You also need [feature-flag fetching](/docs/en/env-vars). Claude Code skips that fetch when you set an environment variable such as `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`.

If you can't run ultrareview, run `/code-review` to review your changes locally.

## Run ultrareview from the CLI

To review the diff between your current branch and the default branch, including uncommitted and staged changes, run this command in any git repository:

```text theme={null}
/code-review ultra
```

For a branch review, Claude Code bundles the repository state and uploads it to a cloud sandbox under the rules for [uploading a local repository to a cloud session](/docs/en/claude-code-on-the-web), which cover the size limits, the checkout requirements, and what happens to uncommitted changes in files named like credentials or keys, such as `.env` and `*.tfvars` files. When you review a pull request, Claude Code uploads nothing from your machine.

In an interactive terminal session, Claude Code shows a confirmation dialog before launching, with the review scope and your remaining free runs or the estimated cost. For a branch review, the scope includes the file and line count. After you confirm, the review continues in the background while you keep using your session.

### Review against a different base

To compare against a base other than the default branch, pass the branch name. This example reviews your current branch against `develop` instead:

```text theme={null}
/code-review ultra develop
```

The base branch doesn't need to exist in your local clone; Claude Code fetches it from `origin`. If the name has a typo, Claude Code suggests the closest branch name in the error.

A commit id or tag also works as the base, and the review then covers the changes on your branch since that commit.

### Review a pull request

To review a pull request on `github.com` instead of a local branch, pass the PR number:

```text theme={null}
/code-review ultra 1234
```

The command also accepts `#1234`, `PR 1234`, and pasted PR URLs; a pasted URL must point to the repository in your current directory.

PR mode needs a repository on `github.com`. For a repository on a [GitHub Enterprise Server](/docs/en/github-enterprise-server) instance, run `/code-review ultra` without a PR number to review your local branch instead.

In PR mode, the cloud sandbox clones the pull request from `github.com` instead of uploading your working tree. It uses the GitHub account connected to your Claude account, so that account needs read access to the repository.

Run [`/web-setup`](/docs/en/web-quickstart) to connect your GitHub CLI login to your Claude account.

### Post findings to the pull request

On Claude Code v2.1.227 or later, when you review a pull request on `github.com`, you can have Claude post the finished findings to the PR as a single plain comment from your own GitHub account. The comment isn't a review or an approval, and it ends with a "Generated by Claude Code" note. When you review a branch, Claude Code shows the findings in your session only.

Claude Code never posts unless you choose to on that run, and `--no-post` is the default. Posting is a choice you make for each run:

* **Interactive**: in the launch dialog, select **Run and post the findings to the PR as me**. If you add `--post` to the command, as in `/code-review ultra 1234 --post`, Claude Code preselects that choice and still asks before launching.
* **Non-interactive**: run the `claude ultrareview` subcommand (section: Run ultrareview non-interactively) with `--post`. You consent to the post by running the subcommand with the flag, so Claude Code posts without asking. In a `claude -p '/code-review ultra'` run, Claude Code exits before the findings arrive, so it posts nothing; use the subcommand instead.

Claude Code doesn't post from your machine. It sends the review's session ID to the Anthropic API, which posts the review's stored findings as the comment through the GitHub account you've connected to Claude. Posting requires the same claude.ai sign-in as the review itself, and it isn't available on third-party providers or when you set [`CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`](/docs/en/env-vars).

In an interactive session, Claude Code starts the post when the findings arrive, so keep the session open until the review finishes. Claude Code keeps the posting choice only in that session. If the session ends before the review finishes, Claude Code posts nothing, even if you resume the conversation later.

When the post finishes, Claude tells you the outcome:

* **Posted**: Claude gives you a link to the comment.
* **Already posted**: an earlier post of the same review already put the comment on the PR, so Claude links you to the pull request instead of posting again.
* **Failed**: Claude tells you why, and the findings stay in your terminal so you can post them by hand.

### Pass a request in plain words

You can also describe what you're working on in plain words:

```text theme={null}
/code-review ultra check my auth changes
```

The review still covers your current branch, the same scope as running with no argument. Claude keeps your text as a note, shown in the launch dialog, and relates the findings to it when they arrive.

Claude Code treats your text as a note only when it has more than one word and isn't a branch name or PR reference. It reads a single word as a branch name or PR reference, so a mistyped branch name gets the closest-branch error from Review against a different base instead of launching with a note. If your text combines a PR reference with other words, such as `check PR 123 again`, Claude Code doesn't launch either; it asks you to rerun with the PR number alone to review that PR, or without the reference to review your current branch.

> [!TIP]
>
> If your repository is too large to bundle, Claude Code prompts you to use PR mode instead. For a repository on `github.com`, push your branch and open a draft PR, then run `/code-review ultra <PR-number>`.

### Diff limits and fallbacks

Ultrareview checks the diff before any review work runs and tells you when it can't review it as-is:

* **Diff too large**: a branch review can include up to 500 changed files and 8,000 changed lines by default. The exact values can change, and the [refusal](/docs/en/errors) names the ones in effect, the size of your diff, and the files with the most changed lines. Claude Code refuses a too-large pull request the same way, naming its file and line counts but not the per-file breakdown
* **Nothing to review**: when the diff against the base is empty, ultrareview refuses and names the branch or commit it compared against and the case you're in, such as being on the base branch itself with nothing uncommitted, or a branch whose commits are all part of the base already. It also suggests the way out for that case, such as switching to the branch with your work, staging or committing local edits, or passing a different base
* **First commit**: a repository's first commit has nothing earlier to compare with, so ultrareview reviews every file in it after you confirm in the launch dialog. If you have untracked files, it refuses instead and tells you to `git add` the ones you want reviewed. The same size limits apply.

  A first commit is reviewed whole only after that confirmation, so the `claude ultrareview` subcommand and `claude -p` refuse it and point you to an interactive session instead. Requires Claude Code v2.1.277 or later
* **No merge base**: when your branch shares no history with the base branch, or the repository has no base branch to compare with, ultrareview reviews every tracked file in the repository instead. The fallback requires a full clone and applies the same size limits. It launches only when you confirm in the launch dialog or run the `claude ultrareview` subcommand yourself. In `claude -p` and anywhere else neither happens, ultrareview refuses, says the review would cover every file, and points you to an interactive session.

  On a checkout with no branches or other refs, such as a detached HEAD created by checking out `FETCH_HEAD` after fetching a URL, Claude Code [refuses the review](/docs/en/errors) and suggests creating a branch first

## Pricing and free runs

Ultrareview is a premium feature that bills against usage credits rather than your plan's included usage.

| Plan | Included free runs | After free runs |
| - | - | - |
| Pro | 3 free runs | billed as [usage credits](https://support.claude.com/en/articles/12429409-extra-usage-for-paid-claude-plans) |
| Max | 3 free runs | billed as [usage credits](https://support.claude.com/en/articles/12429409-extra-usage-for-paid-claude-plans) |
| Ultra | 3 free runs | billed as [usage credits](https://support.claude.com/en/articles/12429409-extra-usage-for-paid-claude-plans) |
| Team and Enterprise | none | billed to your organization |

* **Free runs**: the three Pro, Max, and Ultra runs are a one-time allotment per account and don't refresh.
* **Cost per review**: after any free runs, typically \$5 to \$25 depending on the size of the change, matching the estimate the launch dialog shows.
* **When a run counts**: once the cloud session starts. A review you stop early or that fails to complete still uses a free run; a paid review bills only for the portion that ran.

Because ultrareview always bills as usage credits outside the free runs, your account or organization must have usage credits turned on before you can launch a paid review. If usage credits aren't turned on, Claude Code blocks the launch. If you can manage billing for your account, Claude Code links you to the billing settings where you can turn on usage credits.

You can also run `/usage-credits` to check or change your usage-credits setting.

Claude Code asks you to confirm usage-credits billing once per conversation: when you start a new conversation, for example with `/clear`, Claude Code shows the confirmation again for the next paid review.

## Track a running review

A review typically takes 5 to 15 minutes. The review runs as a background task, so you can keep working in your session or start other commands. If you chose to post the findings to the pull request (section: Post findings to the pull request), keep the session open until the review finishes; if the session ends first, Claude Code posts nothing.

Use `/tasks` to see running and completed reviews, open the detail view for a review, or stop a review that is in progress. If you stop a review, Claude Code archives the cloud session and doesn't return partial findings.

Claude can also tell you that a review was stopped or that its session wasn't found:

* If the review's cloud session is stopped or [archived](/docs/en/claude-code-on-the-web) on claude.ai before the review finishes, Claude tells you it was stopped.
* If the review's cloud session was deleted, or you've signed in to a different Claude account or organization since launching it, Claude tells you the session wasn't found.
* If you switched accounts, the review may still finish under the account that started it. If the review is still running, sign back in as that account and resume the conversation with `claude --resume` to re-attach it.

When the review finishes, Claude Code shows the verified findings as a notification in your session. Each finding includes the file location and an explanation of the issue so you can ask Claude to fix it directly.

## Run ultrareview non-interactively

Use the `claude ultrareview` subcommand to start an ultrareview from CI or a script without an interactive session. The subcommand launches the same review as `/code-review ultra`, blocks until the remote review finishes, and prints the findings to stdout. If the run exits with `Error: Workspace not trusted`, see Trust the folder before the review runs.

```bash theme={null}
claude ultrareview
claude ultrareview 1234
claude ultrareview origin/main
```

Without arguments, the subcommand reviews the diff between your current branch and the default branch, with the same whole-repository fallback (section: Diff limits and fallbacks) as `/code-review ultra` when no merge base exists. Pass a PR number to review a pull request on `github.com`, or a base branch to review against it; base-branch handling (section: Review against a different base) matches the interactive command.

You consent to the whole-repository fallback and to the billing and terms prompt when you run the subcommand, so the run doesn't stop to confirm them. Running it yourself is what counts as consent. When Claude runs the subcommand for you instead, for example through the Bash tool, Claude Code refuses the whole-repository review.

> [!NOTE]
>
> Where ultrareview is available (section: Requirements), `claude -p '/code-review ultra'` doesn't get you the findings, so use `claude ultrareview` in scripts. With `claude -p`, Claude Code launches the cloud review and exits without waiting for it. When the review would bill usage credits, the `-p` run can stop without launching it.

| Flag | Description |
| - | - |
| `--json` | Print the raw `bugs.json` payload instead of the formatted findings |
| `--timeout <minutes>` | Maximum minutes to wait for the review to finish. Defaults to 45 |
| `--post` | Post the finished findings (section: Post findings to the pull request) to the pull request as one plain comment from your GitHub account. Works on `github.com` pull request targets; on other targets, Claude Code ignores the flag and says so. Requires Claude Code v2.1.227 or later |
| `--no-post` | Don't post the findings. This is the default, and if you pass both flags, Claude Code doesn't post. Requires Claude Code v2.1.227 or later |
| `--trust-workspace` | Trust the current folder (section: Trust the folder before the review runs) for this run only, without asking, so a script or CI job can review a checkout you haven't trusted. Takes no value: put a PR number or base branch before it. Requires Claude Code v2.1.309 or later |

`claude ultrareview` writes its progress messages to stderr so stdout stays parseable.

Running `claude ultrareview` requires the same authentication and usage-credits configuration as `/code-review ultra`.

The subcommand exits with one of three codes:

* **0**: the review completed, with or without findings
* **1**: the review failed to launch or was stopped before it finished, the cloud session errored, or the timeout elapsed. The code is also 1 when the folder isn't trusted (section: Trust the folder before the review runs), including when you answer `n`, press Enter, or press Ctrl-C at the trust question.
* **130**: you pressed Ctrl-C while the subcommand was launching the review, waiting for the findings, or sending the `--post` comment, rather than at the trust question

If the subcommand exits before the findings arrive, they never reach your terminal. The review may still be running in the cloud. Running the subcommand again starts a new review rather than resuming that one, and the new review uses a free run or bills as usage credits (section: Pricing and free runs).

With `--post`, the subcommand starts the post right after printing the findings, and prints the link to stderr.

* If the run fails, is stopped, or times out, the subcommand posts nothing.
* If the review completes but the comment isn't posted, Claude Code prints the reason to stderr, and the findings stay on stdout so you can post them by hand.

For automatic reviews on GitHub pull requests, [Code Review](/docs/en/code-review) integrates with your repository directly and posts findings as inline PR comments without a CLI step.

### Trust the folder before the review runs

When `claude ultrareview` asks `Trust <folder>? [y/N]`, answer `y` to [trust the folder](/docs/en/permissions). Trust it only if you trust its code, because git and Claude Code can then run programs named in its git configuration and project settings.

When it can't ask you, such as in a CI job or with output sent to a file, it exits with [`Error: Workspace not trusted`](/docs/en/errors). Append `--trust-workspace` to trust the folder for that run:

```bash theme={null}
claude ultrareview 1234 --trust-workspace
```

To review an untrusted pull request, run `claude ultrareview <PR number> --trust-workspace` from a branch you trust. The PR is cloned in the cloud (section: Review a pull request), so you don't need its branch locally.

## How ultrareview compares to /code-review

Both reviews examine code, but you use them at different stages of your workflow.

| | `/code-review` | `/code-review ultra` |
| - | - | - |
| Target | your working diff, a pull request, a branch, or a path | your working diff or a pull request |
| Runs | locally in your session | in a cloud sandbox |
| Depth | scales with the effort argument | multi-agent fleet with independent verification |
| Duration | seconds to a few minutes | roughly 5 to 15 minutes |
| Cost | counts toward normal usage | roughly \$5 to \$25 per review after any free runs |
| Best for | quick feedback while iterating | pre-merge confidence on substantial changes |

Use `/code-review` for fast feedback as you work, or pass a PR number to review a teammate's pull request before approving it. Use `/code-review ultra` before merging a substantial change when you want a deeper pass that catches issues a local review might miss.

## Related resources

* [Use Claude Code in the cloud](/docs/en/claude-code-on-the-web): learn how cloud sessions and cloud sandboxes work
* [Manage costs effectively](/docs/en/costs): track usage and set spending limits


Source: https://code.claude.com/docs/en/security-guidance

# Catch security issues as Claude writes code

> Install the security-guidance plugin to have Claude review its own code changes for vulnerabilities and fix them in the same session.

The security guidance plugin makes Claude review its own code changes for common vulnerabilities while it works and fix what it finds in the same session. The plugin catches issues such as injection, unsafe deserialization, and unsafe DOM APIs before the code reaches a pull request, reducing how much security review falls to human reviewers downstream.

Once installed, the plugin runs automatically.

The plugin is the in-session companion to [Code Review](/docs/en/code-review), which runs on pull requests. This plugin reduces what reaches the PR. Code Review catches what does. For how the plugin layers with on-demand review and CI scanning, or to scan code you already have rather than changes Claude is writing, see How this fits with other security tools.

## Prerequisites

* Python 3.7 or later on your `PATH`. The agentic commit review needs Python 3.10 or later, as do all model-backed reviews when Claude Code uses a third-party provider such as Amazon Bedrock or Google Cloud's Agent Platform. The plugin prefers the versioned interpreters `python3.13` through `python3.10`, then falls back to `python3`, `python`, and `py -3`
* A git repository for the directory you work in. The end-of-turn and commit reviews diff against git state and skip silently outside a repository. The per-edit pattern check works anywhere

On first run the plugin creates a virtual environment under `~/.claude/security/` and installs the Claude Agent SDK into it, which requires `pip` and network access. If that install fails, or the available Python is older than 3.10, the commit review on first-party authentication falls back to a single-shot review instead of the agentic one; on a third-party provider such as Amazon Bedrock or Google Cloud's Agent Platform the model-backed reviews need the SDK themselves, so they skip. The plugin shows a one-time notice when an older Python is the cause.

## Install the plugin

To install the plugin from the [official Anthropic marketplace](/docs/en/plugins/anthropic-marketplaces), run `claude` in your terminal, then paste this command at the Claude Code prompt:

```text theme={null}
/plugin install security-guidance@claude-plugins-official
```

In the panel that opens, select **Install for you (user scope)** so the plugin loads in every new local session you start on this machine. The install is done when you see `Plugin is now active.` To fix an install error, search for its message in [Troubleshoot plugins](/docs/en/plugins/troubleshooting).

Installing works differently in the desktop app, the VS Code extension, and cloud sessions:

* **Claude desktop app, local session**: use the **Desktop app** tab under [Install a plugin](/docs/en/plugins/install)
* **Claude desktop app, SSH session**: [install the plugin on the remote machine](/docs/en/desktop-ssh-troubleshooting), where the prerequisites apply. A copy on your computer isn't always enough: the plugin's reviews are hooks, and Desktop [doesn't always send a plugin's hooks](/docs/en/desktop-ssh-troubleshooting) to the remote machine. After the install, start a new session. To check that the plugin's reviews run there, see Troubleshooting: the log that it names is on the remote machine.
* **VS Code extension**: install from the [**Manage plugins** dialog](/docs/en/vs-code-guide)
* **Cloud sessions**: a cloud session doesn't load plugins from your user settings, as [What carries over from your setup](/docs/en/cloud-environments) explains. For plugins your organization distributes through managed settings, see [Manage plugins for your organization](/docs/en/plugins/org)

### Enable for your team in local sessions

To turn the plugin on in the local sessions your teammates start in the repository, declare it in the project's checked-in settings:

```json .claude/settings.json theme={null}
{
  "enabledPlugins": {
    "security-guidance@claude-plugins-official": true
  }
}
```

Each teammate also [runs `claude plugin install security-guidance@claude-plugins-official --scope project`](/docs/en/plugins/loading) once per clone.

Administrators can enable the plugin organization-wide by setting [`enabledPlugins`](/docs/en/settings-reference) in [managed settings](/docs/en/admin-setup).

## What the plugin checks

The plugin reviews Claude's work at three points, each at a different depth:

* On each file edit: a fast pattern match for risky calls, with no model call
* At the end of each turn: a background model review of everything that turn changed
* On each commit or push Claude makes: a deeper agentic review that reads surrounding code

You can extend each layer by adding your own rules (section: Add your own rules). Built-in checks cannot be removed individually, but you can disable each layer (section: Disable or uninstall) independently.

### Checks on each file edit

When Claude writes to a file, the plugin scans the new content for known risky patterns. This is a pattern match with no model call, so it adds no usage cost.

Example pattern categories:

* Dynamic code execution: `eval(`, `new Function`, `os.system`, `child_process.exec`
* Unsafe deserialization: `pickle`
* DOM injection: `dangerouslySetInnerHTML`, `.innerHTML =`, `document.write`
* Workflow files: edits under `.github/workflows/`, which can grant repository-level permissions

The check runs after the edit lands and appends the warning to Claude's context for the next step. Each warning fires once per pattern per file per session, so repeat matches in the same file do not flood the conversation.

You can add your own patterns (section: Add custom per-edit patterns) to this layer with a `security-patterns.yaml` file.

### Checks at the end of each turn

A turn is one round of Claude responding: you send a message, Claude works and replies, and the turn ends. After each turn, the plugin computes a git diff of everything that changed in the working tree during the turn, including changes from Claude's edit tools, Bash commands, and subagents, and sends it to a separate Claude review focused on security. The review runs in the background, so Claude's reply is not delayed. If the review finds issues, Claude is re-prompted with the findings and addresses them as a follow-up.

This catches issues a string match cannot, such as:

* Authorization bypass
* Insecure direct object references
* Injection
* Server-side request forgery
* Weak cryptography

You see both the finding and Claude's resolution directly in your session. The review covers up to 30 changed files per turn and fires at most three times in a row before yielding back to you.

### Checks on each commit or push Claude makes

When Claude runs `git commit` or `git push` through its Bash tool, the plugin runs a deeper agentic review of the change in the background. This review reads surrounding code, including callers, sanitizers, and related files, to decide whether a finding is real before reporting it. The extra context keeps false positives low on patterns that look dangerous in isolation but are safe in your codebase.

This layer fires only on commits and pushes Claude makes through its Bash tool. Commits you run from your own shell, including the `!` shell escape inside a session, are not reviewed. Commit and push reviews are capped at 20 per rolling hour. If the commit review's findings duplicate what the end-of-turn review already reported, Claude is not re-prompted, so a clean commit produces no visible output from this layer.

### Review independence and limits

The plugin does not ask the same Claude instance that wrote the code to grade itself. The per-edit check is a deterministic string match with no model involved. The end-of-turn and commit reviews run as a separate Claude call with a fresh context and a security-focused prompt: the reviewer starts from the diff, has no investment in the original approach, and is instructed only to find problems.

None of the layers block writes or commits. Findings reach the writing Claude as instructions, Claude addresses them in the conversation, and the review model can miss issues. Treat the plugin as one layer of defense in depth, not a complete security solution. See How this fits with other security tools.

## Add your own rules

The plugin has two extension points: a Markdown guidance file for the model-backed reviews, and a YAML or JSON patterns file for the per-edit string match. Both are additive. You can add checks but cannot disable built-in ones from these files.

### Add guidance for the model-backed reviews

Create `.claude/claude-security-guidance.md` in your project and describe your threat model and review checklist in plain language. The model-backed reviews load it as additional context alongside the built-in vulnerability checklist.

The following example is for a web service with role-gated admin routes and a customer-data logging policy:

```markdown .claude/claude-security-guidance.md theme={null}
# Security guidance for this repo

- Do not log `customer_id` or `account_number` at INFO level or above.
- All routes under `/admin` must call `require_role("admin")` before any database read.
- Use `crypto.timingSafeEqual` for token comparison instead of `===`.
```

These rules are guidance for the reviewer, not deterministic guardrails. The plugin surfaces violations as findings for Claude to fix, but it does not block writes or guarantee every violation is caught. The guidance is additive only: a rule that says to ignore a vulnerability class does not suppress those findings. For hard enforcement, pair the plugin with a [hook that blocks the edit](/docs/en/hooks-guide) or a CI check.

### Add custom per-edit patterns

Create `.claude/security-patterns.yaml` to add regex or substring rules to the per-edit pattern check. These run as deterministic string matches alongside the built-in patterns:

```yaml .claude/security-patterns.yaml theme={null}
patterns:
  - rule_name: internal_api_key
    substrings: ["sk_live_", "AKIA"]
    reminder: "Hardcoded API key prefix. Load credentials from the secret manager."
  - rule_name: tenant_unfiltered_query
    regex: "\\.objects\\.all\\(\\)"
    paths: ["**/src/tenants/**"]
    reminder: "Multi-tenant code must filter by org_id."
```

| Field | Type | Description |
| :- | :- | :- |
| `rule_name` | string | Identifier shown in the warning |
| `reminder` | string | Warning text appended to Claude's context, capped at 1 KB |
| `regex` | string | Python regex matched against the edited content |
| `substrings` | list | Literal substrings; provide this or `regex` |
| `paths` | list | Optional glob patterns; the rule applies only to matching files. Globs match against the full file path, so prefix project-relative patterns with `**/` |
| `exclude_paths` | list | Optional glob patterns to skip; same matching as `paths` |

The plugin also reads `.claude/security-patterns.yml` and `.claude/security-patterns.json` with the same schema. JSON works on any Python install. The YAML forms require PyYAML to be importable, which the plugin does not install for you. The plugin loads up to 50 custom rules and skips regexes that look prone to catastrophic backtracking.

### Rule file lookup locations

The plugin looks for `claude-security-guidance.md` and `security-patterns.yaml` in the same locations, independently of how the plugin was enabled:

| Scope | Path | Notes |
| :- | :- | :- |
| User | `~/.claude/claude-security-guidance.md` | Applies to every project on your machine |
| Project | `.claude/claude-security-guidance.md` | Checked in with the repository |
| Project local | `.claude/claude-security-guidance.local.md` | For personal overrides; add it to your `.gitignore` |

The plugin loads all locations that exist and concatenates them, with a combined cap of 8 KB for the guidance file. Administrators can distribute organization-wide rules by pushing the user-scope file to `~/.claude/` through device management. The same paths apply to `security-patterns.yaml`.

## Usage cost

The per-edit pattern check makes no model call and adds no cost. The end-of-turn and commit reviews each spend additional model usage that counts toward your [usage](/docs/en/costs) like any other Claude request. The commit review is agentic and may take several model turns per commit. Expect roughly one review call per turn that changes files and one deeper review per commit, both subject to the caps above.

By default, both reviews run on a Claude Opus model. Set `SECURITY_REVIEW_MODEL` to choose a different model for the end-of-turn review and `SG_AGENTIC_MODEL` for the commit review.

The plugin is available on all plans.

## Disable or uninstall

To turn off individual layers while keeping the rest, set the matching environment variable:

| Variable | Effect |
| :- | :- |
| `ENABLE_PATTERN_RULES=0` | Disable the per-edit pattern check |
| `ENABLE_STOP_REVIEW=0` | Disable the end-of-turn diff review |
| `ENABLE_COMMIT_REVIEW=0` | Disable the commit and push review |
| `ENABLE_CODE_SECURITY_REVIEW=0` | Disable all model-backed reviews at once |
| `SECURITY_GUIDANCE_DISABLE=1` | Disable the plugin entirely without uninstalling |

To pause the plugin in your user scope:

```text theme={null}
/plugin disable security-guidance@claude-plugins-official
```

To remove it from your user scope:

```text theme={null}
/plugin uninstall security-guidance@claude-plugins-official
```

If the plugin was enabled through a project's `.claude/settings.json`, uninstalling it from `/plugin` writes an override to your `.claude/settings.local.json` rather than editing the checked-in file. The plugin stays off for you while teammates are unaffected. The same dialog also offers to uninstall the plugin for everyone by removing it from the shared `.claude/settings.json`. If it was enabled through [managed settings](/docs/en/admin-setup), `/plugin` refuses **Disable plugin** and **Uninstall**.

## How the plugin integrates with Claude Code

The plugin is built entirely on [hooks](/docs/en/hooks), the mechanism for running your own code at specific points in Claude's loop. It registers:

| Hook event | Purpose |
| :- | :- |
| `SessionStart` | Bootstrap the plugin's Python environment |
| `UserPromptSubmit` | Capture the working-tree baseline that the end-of-turn review diffs against |
| `PostToolUse` on `Edit`, `Write`, and `NotebookEdit` | Per-edit pattern match |
| `Stop` | End-of-turn diff review, run in the background |
| `PostToolUse` on `Bash`, filtered to `git commit` and `git push` | Commit and push review, run in the background |

If you build your own hooks, the [plugin's source](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/security-guidance) is a working example of running a separate model call from a hook and feeding the result back to the session.

## How this fits with other security tools

The plugin is one layer in a defense-in-depth approach. It catches issues earliest, while code is still in the editor, but it is not a guarantee and does not replace later checks. A typical stack:

| Stage | Tool | What it covers |
| :- | :- | :- |
| In session | Security guidance plugin | Common vulnerabilities in code Claude writes, fixed in the same session |
| On demand, single pass | [`/security-review`](/docs/en/commands) | One-time security pass on the current branch, run when you ask |
| On demand, deep scan | [Claude Security plugin](/docs/en/claude-security) | Multi-agent vulnerability scan of a repository or diff, with independently reviewed findings and patches |
| On pull request | [Code Review](/docs/en/code-review), Team and Enterprise plans | Multi-agent correctness and security review with full codebase context |
| In CI | Your existing static analysis and dependency scanners | Language-specific rules, supply-chain checks, and policy enforcement the plugin does not attempt |

To find security issues in code you already have, rather than in changes Claude is writing, ask Claude in a session to review a specific file or directory for vulnerabilities, or use the [Claude Security plugin](/docs/en/claude-security) for a deeper multi-agent scan of the whole repository; [`/security-review`](/docs/en/commands) covers only the changes on your current branch. Either way, the review reads the source code in your checkout, not a running site or deployed service.

## Troubleshooting

The plugin writes runtime diagnostics to `~/.claude/security/log.txt`. Check there first if reviews are not appearing.

Common reasons a review layer skips:

* The directory is not a git repository: the end-of-turn and commit reviews require git state and skip outside a repository
* The session has no Anthropic authentication and no third-party provider configured: the model-backed reviews skip and only the per-edit pattern check runs
* A `security-patterns.yaml` file is present but PyYAML is not importable: the file is ignored. Use `security-patterns.json` instead

## Related resources

To go deeper on the pieces this page touches:

* [Code Review](/docs/en/code-review): set up the PR-time multi-agent review
* [Automate actions with hooks](/docs/en/hooks-guide): build your own checks at the same lifecycle points
* [Find plugins in the official marketplace](/docs/en/plugins/anthropic-marketplaces): where to browse the other official plugins


Source: https://code.claude.com/docs/en/claude-security

# Scan your codebase for vulnerabilities

> Install the Claude Security plugin to scan your codebase for vulnerabilities in a Claude Code session and turn findings into patches you review and apply.

The Claude Security plugin runs a multi-agent vulnerability scan of your codebase inside a Claude Code session. By default (section: Choose a scan effort), when you scan a whole repository, Claude agents map your architecture, hunt for vulnerabilities, and independently review every finding before writing the report.

Use the plugin to scan a whole repository or only a set of changes (section: Scan only your changes), such as a branch's diff, a pull request's diff, or a single commit. Then turn the findings you choose into patches that you review and apply yourself. Scan only code that you own or have permission to test.

Run a scan in your session, your shell, or GitHub Actions:

* **In your session**: scan and fix your codebase with whichever models you have access to in Claude Code (section: Models and providers)
* **From your shell**: use the `claude-security` command (section: Scan from your shell)
* **In GitHub Actions**: add the plugin's job to scan pull requests (section: Scan pull requests in GitHub Actions)

A scan in your session or shell counts toward your [usage](/docs/en/costs), and a scan in GitHub Actions counts toward the account that owns the job's model credential.

> [!NOTE]
>
> If you want a managed service that monitors your repositories, or want to run scans on [Claude Mythos](https://platform.claude.com/docs/en/about-claude/models/introducing-claude-fable-5-and-claude-mythos-5), see the [Claude Security](https://claude.com/product/claude-security) product, available on the Enterprise plan.

The plugin is also distinct from review tools already in Claude Code: the [security guidance plugin](/docs/en/security-guidance) reviews code as Claude writes it, and [Code Review](/docs/en/code-review) reviews pull requests. For how the layers stack, see How the plugin fits with other security tools.

## Prerequisites

To run the plugin, you need:

* A paid plan, Anthropic API access, or a third-party provider (section: Models and providers), for the [dynamic workflows](/docs/en/workflows) the scan uses to orchestrate its agents. On Pro, turn them on from the Dynamic workflows row in `/config`.
* Python 3.9 or later available on your `PATH` as `python3`. Check with `python3 --version`. The plugin's tooling uses only the Python standard library.
* Linux, macOS, or Windows.
* Git, for change scans and for turning findings into patches; those jobs don't support other version control systems. A full scan works in any directory, with or without version control.

## Models and providers

The plugin makes no model calls of its own, so a scan in your session needs no separate API key or provider setting.

* **Model**: the agents that hunt for vulnerabilities, verify findings, and write and review patches run on [your session's model](/docs/en/sub-agents). To change it, run [`/model`](/docs/en/model-config) in your session before you start a scan. A few supporting steps use the [`sonnet` alias](/docs/en/model-config) instead.
* **Provider**: scans run on a paid plan, with Anthropic API access, or on a [third-party provider](/docs/en/third-party-integrations) such as [Amazon Bedrock](/docs/en/amazon-bedrock), [Google Cloud's Agent Platform](/docs/en/google-vertex-ai), or [Microsoft Foundry](/docs/en/microsoft-foundry).

On a third-party provider, the `sonnet` alias can resolve to a different version than it does on the Anthropic API. If your account can't use that version, [pin your model versions](/docs/en/model-config), including `ANTHROPIC_DEFAULT_SONNET_MODEL`.

[Automatic model fallback](/docs/en/model-config) re-runs a request that a model's safeguards flag. On Amazon Bedrock, Google Cloud's Agent Platform, and Microsoft Foundry, the request can end with a refusal message instead, depending on [how your deployment is set up](/docs/en/model-config).

## Install the plugin

In the VS Code extension or the desktop app, install it by following [Install a plugin](/docs/en/plugins/install).

To install the plugin in a terminal from the [official Anthropic marketplace](/docs/en/plugins/anthropic-marketplaces), run `claude`, then paste this command at the Claude Code prompt:

```text theme={null}
/plugin install claude-security@claude-plugins-official
```

In the panel that opens, select **Install for you (user scope)** to have the plugin in all your projects. When you see `Plugin is now active.`, you're ready to scan and fix your codebase.

To fix an install error, search for its message in [Troubleshoot plugins](/docs/en/plugins/troubleshooting).

### Update the plugin

If a command or option doesn't work, [check](/docs/en/plugins/install) that you have version 0.13.1 or later of the plugin.

To update the plugin yourself, see [Update plugins now](/docs/en/plugins/install). Claude Code also [updates the plugin automatically](/docs/en/plugins/install) unless auto-update is turned off.

### Uninstall the plugin

To remove the plugin, uninstall it from the `/plugin` menu, or run `claude plugin uninstall claude-security` in your terminal.

## Scan and fix your codebase

At the Claude Code prompt, `/claude-security` opens a menu of jobs, such as scanning the codebase, scanning a set of changes, and suggesting patches. The happy path runs a full scan, then turns its findings into patches:

**1. Start from a clean working tree**

If you want patches later, commit all your changes and untracked files, or stash them with `git stash -u` from your shell until the scan ends.

**2. Open the Claude Security menu**

Start Claude Code in your repository, run `/claude-security`, and pick **Scan codebase**.

**3. Choose what to scan**

The plugin reads your repository first, then offers the whole repository or a focused area. Pick the whole repository, or answer "I don't know" and the plugin picks a sensible default for your repository's size.

**4. Confirm the run**

A scan may take a while, may use a significant number of tokens, and needs Claude Code left open while it completes. Nothing runs until you confirm.

**5. Read the report**

When the scan starts in a terminal session, the plugin's live view (section: Watch a running scan), on by default, opens with a live map of the code. You can also follow each stage with [`/workflows`](/docs/en/workflows) in the terminal. Results are written to a timestamped directory in the folder where you started Claude Code, described in Read the scan results.

**6. Turn findings into patches**

Run `/claude-security` again and pick **Suggest patches**, then choose which findings to address. Reviewed patches are written to the report's `patches/` folder; Fix findings covers how each patch is built and reviewed, and what to check afterward.

**7. Apply the patches you accept**

Read each patch's note (section: Patches are never applied automatically), then apply the patch from your shell at the root of your repository with `git apply`, in its own pull request. Patches aren't applied automatically.

You can also ask for a job directly, as arguments to the command, such as `/claude-security scan my branch`. Or ask in plain language, such as "scan the whole repo with the Claude Security plugin". The plugin works best in [auto mode](/docs/en/permission-modes), which lets the scan proceed without a permission prompt at each step.

### Watch a running scan

When you start a scan in a terminal session, the plugin's [mod](/docs/en/plugins/mods/overview) opens a live view of the scan in a pane or a band above the prompt. You need Claude Code v2.1.292 or later.

* **Close it**: press `Ctrl+X X` to shrink the pane to a band, and again to hide the band
* **Reopen it**: enter `/claude-security-view` while the scan runs
* **Turn it off**: enter `/plugin configure claude-security` and change **Live scan view**

### Continue a stopped scan

If a scan in your session stops before it writes its report, you can continue it, unless the session says that safeguards stopped one of the scan's agents. In that case, start a new scan instead.

To continue, leave your checkout and the scan's `CLAUDE-SECURITY-<timestamp>/` directory unchanged, and enter `/claude-security continue the scan` in the session that ran it. If you closed that session, [resume it](/docs/en/sessions) first.

### Scan only your changes

When your branch has commits its base doesn't, the `/claude-security` menu offers to scan only that diff, so you can check a branch before merging. Before a change scan, commit the edits you want scanned and stash the rest with `git stash -u`, or run a full scan (section: Scan and fix your codebase), which reads the working tree.

To scan one of your open pull requests or a single commit, check it out from your shell first, then ask at the Claude Code prompt:

* **Pull request**: run `git checkout feature-auth`, naming the pull request's branch, then `/claude-security scan my branch`
* **Single commit**: run `git checkout abc1234`, then `/claude-security scan commit abc1234`

### Scope large repositories

On a large repository, scan one area at a time instead of the whole tree. Pick one of the focused scopes the plugin offers, such as your API layer or your authentication code, and the run sizes itself to what you pick. The report's coverage section states what was and wasn't examined. Run another scan on a different area anytime.

### Choose a scan effort

Scan effort sets how deep a scan goes. Your findings go through the same independent verification at `low`, `medium`, and `high`.

* **`low`**: a quick first look. It skips the architecture map when you scan your codebase.
* **`medium`**: the default.
* **`high`**: what `medium` does, plus more hunting for vulnerabilities in the same code.

Name the scan effort in your request at the Claude Code prompt, such as for a part of your codebase or for your changes:

* **Part of your codebase**: `/claude-security scan my public API code at high`
* **Your changes**: `/claude-security scan my branch at high`

If a scan of a large repository finds less than you expect, choose `high` scan effort, scan a second time, or do both. Each can report findings that one `medium` scan doesn't.

A codebase scan can cost a lot of tokens, and the cost grows with the size of the repository, the scan effort, and the model. To spend less, scan a smaller area (section: Scope large repositories), choose `low`, or change the model (section: Models and providers) before you start.

### Run a more thorough change scan

Replace the scan effort (section: Choose a scan effort) with `--change-scan-effort high`, such as `/claude-security scan my branch --change-scan-effort high`. More agents read the change than at `high` scan effort, so the scan takes longer and costs several times as much. Its report also lists vulnerabilities older than the change.

### Tell a scan about your system

To give a scan facts about your system, name up to 10 files in the folder that you scan or type your own notes.

Give them in your request, or when the scan asks:

```text theme={null}
/claude-security scan this repository, and read docs/arch.md first
```

Give only notes and files that are up to date and that you trust, because a wrong statement can hide a vulnerability. Keep your README and `SECURITY.md` up to date too, because the scan weighs what they say about trusted users and intended behavior.

To get patches (section: Scan and fix your codebase) from this scan, commit the files that you name instead of stashing them.

### Read the scan results

After a scan in your session, find its results in a timestamped `CLAUDE-SECURITY-<timestamp>/` directory in the folder where you started Claude Code:

* **`CLAUDE-SECURITY-RESULTS.md`**: the report, with each finding's ID, such as `F1`, plus its impact, exploit scenario, severity, confidence, and recommendation
* **`CLAUDE-SECURITY-RESULTS.jsonl`**: the same findings in machine-readable form, one JSON object per line
* **`CLAUDE-SECURITY-RESULTS.sarif`**: the same findings as a [SARIF 2.1.0](https://docs.oasis-open.org/sarif/sarif/v2.1.0/sarif-v2.1.0.html) log for GitHub code scanning and any other tool that reads the standard. The scan classifies findings under their [CWE](https://cwe.mitre.org/) weakness categories
* **`CLAUDE-SECURITY-REVISION-<commit>.json`**: the revision stamp, recording which commit was scanned, at what scan effort (section: Choose a scan effort), whether uncommitted changes were part of the scanned tree, and how thoroughly the run was verified. A scan outside version control stamps `UNVERSIONED` in place of the commit

That directory is the only change a scan makes to your checkout, and it carries its own `.gitignore`, so a stray `git add` doesn't sweep a report into a commit. Some packaging and deploy tools don't read that file, so move report directories out while you package or deploy. To keep a report in history for an audit trail, delete that one `.gitignore` file and commit the directory.

Findings only appear in the report after independent verifier agents analyze them, which keeps reports short and worth reading. Scans are nondeterministic: two scans of the same code can surface different findings. Run scans regularly.

## Fix findings

Start the fix flow by picking **Suggest patches** from the `/claude-security` menu, or ask in plain language, such as "fix finding F3", then pick which findings from the report to address. Each patch is drafted in a scratch copy of your repository. An agent can still edit your own files by mistake, so run `git status` when the job ends.

Before delivery, an agent independent of the one that wrote the patch reviews it. It runs your project's tests when it can, and reads the diff on its own terms for anything new it might introduce.

That review has to vouch that the patch:

* Addresses its one finding
* Introduces no new vulnerability
* Leaves behavior otherwise unchanged

When the review can't vouch for all three, the plugin writes a short note explaining why instead of a patch.

### Patch from an older report

You can still use a scan's report after new commits, but only if the scanned commit is in your current history. If it isn't, take the fresh scan that the plugin offers.

### Patches are never applied automatically

Applying a patch is your decision. Patches are written to the report's `patches/` folder, one `F<n>.patch` per patched finding with a note beside it explaining the change. Ask Claude to apply one and open a pull request, or apply it from your shell at the root of your repository.

Read the patch's note, `F<n>.md`, first, because it has the exact command, such as:

```bash theme={null}
git -C "$(git rev-parse --show-toplevel)" apply CLAUDE-SECURITY-<timestamp>/patches/F1.patch
```

Apply each patch in its own pull request so it can be reviewed and tested on its own. If `git apply` refuses a patch, read its note.

## Triage findings you already have

Vulnerability Triage checks whether the findings in a list hold up against your code. The list can be a SARIF 2.1.0 file from another scanner, or the `CLAUDE-SECURITY-<timestamp>/` directory of an earlier scan. Triage only a list from a source that you trust.

If you want patches later, leave nothing uncommitted or untracked but the list itself. Start Claude Code in the directory that the findings' file paths are relative to, usually your repository's root.

Then enter the command with the list's path:

```text theme={null}
/claude-security triage results.sarif
```

The report is `FINDINGS-TRIAGE.md`, in a new `CLAUDE-SECURITY-<timestamp>/` directory. Findings that the triage rejects are under **Not validated**. Check that section yourself, because the triage is more likely to reject a real finding that your list describes in only a few words. `FINDINGS-TRIAGE.sarif` beside the report is your list with the verdicts added.

To turn the report's valid findings into patches, accept the offer at the end of the triage. If you commit, pull, or switch branches first, start a new triage. See Fix findings for what to check after a patch job.

## Create a threat model

The `/claude-security:threat-model` command drafts a threat model, a file that you can give to later scans.

Start Claude Code at the root of your repository and enter:

```text theme={null}
/claude-security:threat-model
```

Claude reads your code and any scan report, then asks about your system and what else it may read: folders, your [connectors](/docs/en/mcp), or text that you paste.

> [!WARNING]
>
> If you let Claude read your connectors, its search terms leave your machine, and they can include words from that report. Claude can be misled by what it reads there, or by text that you paste.

When Claude shows a draft:

1. Check it before you choose **Yes** to save it as `.claude-security/threat-model.md`, because a wrong statement can hide a vulnerability from a later scan.
2. If there's a scan report, choose whether Claude writes `CLAUDE-SECURITY-PRECONDITIONS.md` in the report's folder. That file says whether each finding's preconditions are `met`, `not met`, or `not shown` in the sources that Claude read.
3. When Claude finishes, enter [`/clear`](/docs/en/commands) before you run another command of the plugin.

To be sure that a scan reads the threat model, name it in your request (section: Tell a scan about your system).

## Analyze your attack surface

An attack surface analysis examines the parts of your project that an attacker can reach, and proposes changes to shrink that attack surface.

Start Claude Code at the root of your repository, in [auto mode](/docs/en/permission-modes) where it's [available](/docs/en/permission-modes), and enter:

```text theme={null}
/claude-security:attack-surface-analysis
```

An analysis may take a long time and use a significant number of tokens. Until it ends, leave Claude Code open, and don't commit, switch branches, or edit files.

An analysis doesn't replace a scan (section: Scan and fix your codebase), which looks for vulnerabilities. The analysis looks for:

* Code that the default configuration reaches but no default feature uses
* Sensitive code reachable before login or without any user action
* Combinations of options that silently turn off a security feature

The report is `CLAUDE-SECURITY-<timestamp>/CLAUDE-SECURITY-RESULTS.md`, in the folder where you started Claude Code. If the analysis wrote patches, `attack-surface-patches/PATCHES.md` beside it describes them. Treat findings and patches as untested until you check them yourself.

## Scan from your shell

The `claude-security` command scans the folder that you run it in, and writes the scan report (section: Read the scan results) there. The scan runs inside the [plugin's sandbox](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/claude-security/README.md#running-in-a-sandbox).

The sandbox runs only on Linux:

* **Linux**: you need kernel 5.19 or later on x86-64 or arm64, Python 3.10 or later, and a user other than root. On Ubuntu 24.04 or later, add `--sudo`, which sets up the sandbox with `sudo`. If your system doesn't meet these requirements, scan in a session (section: Scan and fix your codebase).
* **Windows**: add `--no-sandbox`, or the command stops
* **macOS and WSL 2**: the command isn't supported, so scan in a session (section: Scan and fix your codebase)

> [!WARNING]
>
> The command doesn't load your repository's `.claude/` settings or hooks, so the deny rules there don't apply. In the sandbox, your organization's [server-managed settings](/docs/en/server-managed-settings) don't apply either. If you add `--no-sandbox`, the scan runs in [auto mode](/docs/en/permission-modes) with your user's access. See the plugin's [trust model](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/claude-security/SECURITY.md#trust-model).

Check that the sandbox supports the way you sign in:

* **Works in the sandbox**: your Claude Code login, your active `gcloud` account, or your provider's access key, API key, or token from environment variables
* **On Linux, scan in a session (section: Scan and fix your codebase) instead**: other cloud provider sign-ins, such as an AWS profile, AWS SSO, `az login`, or Application Default Credentials

The plugin includes the command. To add it to your `PATH`, enter `/claude-security:install-cli` in Claude Code and follow what it prints.

For a scan in the sandbox, add `--provider` with the value for the provider that receives your code:

* `anthropic`: paid plan or Anthropic API
* `bedrock`: [Amazon Bedrock](/docs/en/amazon-bedrock)
* `vertex`: [Google Cloud's Agent Platform](/docs/en/google-vertex-ai), formerly Vertex AI
* `foundry`: [Microsoft Foundry](/docs/en/microsoft-foundry)

To find your value, run `claude` in your terminal, enter [`/status`](/docs/en/commands), and look for an `API provider` row and a base URL row:

* **`API provider` row**: use the matching value for `Amazon Bedrock`, `Google Vertex AI`, or `Microsoft Foundry`. For any other provider, such as `Amazon Bedrock (Mantle)`, scan in a session (section: Scan and fix your codebase).
* **Base URL row**: pass the URL too. For example, for `Anthropic base URL`, use `--provider anthropic --model-base-url https://models.example.com`. If the command refuses the URL, scan in a session.
* **Both rows absent**: if you use Claude Code through your organization, ask your administrator which value to use. Otherwise, use `anthropic`.

If you pass a base URL, your credential can go to that host. For `Anthropic base URL`, export a credential that the host issued: `ANTHROPIC_AUTH_TOKEN` for a bearer token or `ANTHROPIC_API_KEY` for an API key.

Run one of these commands in your repository, with your value in place of `<provider>` and with `--model-base-url` or `--sudo` if you need them:

* **Scan the codebase**: `claude-security --provider <provider>`
* **Scan this branch's changes**: `claude-security --provider <provider> --changes`
* **Scan with a full-screen view**: `claude-security --provider <provider> --tui`, which needs Node.js 18 or later
* **Scan on Windows**: replace `--provider` and `--model-base-url` with `--no-sandbox`, such as `claude-security --no-sandbox --changes`
* **List the other options**: `claude-security --help`

The command runs in [auto mode](/docs/en/permission-modes), and stops if auto mode isn't available. If your Claude Code model doesn't support it, add `--model` with one that does. For any other cause, scan in a session (section: Scan and fix your codebase).

## Scan pull requests in GitHub Actions

On a pull request, the plugin's GitHub Actions job scans the change, posts a review and suggested fixes, and can block the merge. It can also scan the whole repository on a schedule.

> [!WARNING]
>
> Use the job only in a repository where you trust everyone who can push. Anyone who adds text or code to a pull request's branch can steer the scan, have it run that code, and make it send model requests on the job's credential. By default, the job fails for a pull request from a fork.
>
> In a public repository, the review, the job summary, or the job's report artifact can disclose a live vulnerability. To keep findings private, scan in your session (section: Scan only your changes) instead.

The job can't sign in with a paid plan. To run it, you need:

* A GitHub-hosted Linux runner on GitHub.com
* [Anthropic API access](https://platform.claude.com/docs/en/get-api-key) or a [third-party provider](/docs/en/third-party-integrations)

To add the workflow and create a credential for this job alone, follow the plugin's [GitHub Actions guide](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/claude-security/CI.md).

To run version 0.13.1, set this value on each `claude-security` step in your workflows:

```yaml theme={null}
uses: anthropics/claude-plugins-official/plugins/claude-security@0fbfda5a91f4adc311daca25acc99132f40f0b6e
```

With the guide's sample workflow, a draft pull request from a branch of your repository passes with no scan until you mark it ready for review. A pull request from Dependabot passes with no scan too, so review its changes yourself.

## How the plugin fits with other security tools

The Claude Security plugin is the deep-scan layer in a defense-in-depth stack, alongside the [security guidance plugin](/docs/en/security-guidance), [Code Review](/docs/en/code-review), the managed [Claude Security](https://claude.com/product/claude-security) product, and your existing scanners:

| Stage | Tool | What it covers |
| :- | :- | :- |
| In session | [Security guidance plugin](/docs/en/security-guidance) | Common vulnerabilities in code Claude writes, fixed in the same session |
| On demand, deep scan | Claude Security plugin | Multi-agent scan of a repository or diff, with independently reviewed findings and patches |
| On pull request | [Code Review](/docs/en/code-review), Team and Enterprise plans | Multi-agent correctness and security review with full codebase context |
| On pull request, deep scan | Claude Security plugin in GitHub Actions (section: Scan pull requests in GitHub Actions) | Multi-agent scan of the pull request's changes |
| Managed | [Claude Security](https://claude.com/product/claude-security), Enterprise plan | Hosted scanning that monitors connected repositories |
| In CI | Your existing static analysis and dependency scanners | Language-specific rules, supply-chain checks, and policy enforcement |

The plugin doesn't replace your existing source-code security tools. Run it alongside static analysis, dependency scanning, and code review: it reasons about your code the way a human security researcher would, which complements the deterministic checks those tools provide.

If your organization uses the managed Claude Security product, `/claude-security:hosted` shows its findings in your session. Before you use it, read the [requirements](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/claude-security/README.md#findings-from-hosted-claude-security) and the [risks](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/claude-security/SECURITY.md#findings-from-hosted-claude-security).

## Troubleshooting

**The `/claude-security` menu opens with a Python warning.** The plugin needs `python3` 3.9 or later on your `PATH`. When it can't find `python3` at all, the menu warns that Claude Security won't work until one is installed; when the first `python3` on your `PATH` is older, the warning names the version it found. Install Python 3, or put a newer `python3` first on your `PATH`, then start a new session.

**You may see a "safeguards flagged this message" notice when scanning on a Fable model.** The message names the model you're running. Fable's cybersecurity safety classifiers flag certain requests, and Claude Code re-runs a flagged request on an Opus model through [automatic model fallback](/docs/en/model-config). This is expected. When the request re-runs, the scan should still complete successfully. If the scan stops, see Continue a stopped scan.

## Related resources

To go deeper on the pieces this page touches:

* [Security guidance plugin](/docs/en/security-guidance): catch issues in code as Claude writes it, in the same session
* [Code Review](/docs/en/code-review): set up the PR-time multi-agent review
* [Claude Security](https://claude.com/product/claude-security): the managed service that monitors connected repositories
* [Claude Code security](/docs/en/security): how Claude Code approaches trust, permissions, and safeguards
* [Install and manage plugins](/docs/en/plugins/install): find and install other plugins from the official marketplace


Source: https://code.claude.com/docs/en/github-actions

# Claude Code GitHub Actions

> Run Claude Code in GitHub Actions workflows to respond to @claude mentions, automate tasks, and turn issues into pull requests

[Claude Code GitHub Actions](https://github.com/anthropics/claude-code-action) is a GitHub Action that runs Claude Code inside your repository's workflows. Mention `@claude` in a pull request or issue comment to have Claude analyze code, implement changes, and push commits. You can also give the Claude Code GitHub Action a prompt to run automatically on any GitHub event. Use it to turn issues into pull requests, fix bugs from a comment, or automate recurring tasks.

Several products share the Claude Code name. This page covers the `claude-code-action` workflow integration, which you configure with workflow files in your repository. For the related products, see:

* [Code Review](/docs/en/code-review): automatic review on every pull request, without writing a workflow
* [Claude Code in the cloud](/docs/en/claude-code-on-the-web): Claude Code sessions that run on cloud infrastructure instead of your machine
* [Claude Agent SDK](/docs/en/agent-sdk/overview): custom automation outside GitHub Actions. The Claude Code GitHub Action is built on the SDK
* [GitHub Enterprise Server](/docs/en/github-enterprise-server): Claude Code with self-hosted GitHub

## Setup

You can set up the Claude Code GitHub Action in one of two ways:

* **Quick setup**: run `/install-github-app` from Claude Code, which sets up the authentication secret and workflow files for you
* **Manual setup**: install the app, add the secret, and copy the workflow file into your repository yourself. Use this path when you don't run Claude Code locally, when the command fails, or when you want full control of the workflow files

For either path, you need admin access to the repository.

### Quick setup

`/install-github-app` works only with github.com repositories. If your repository's git remote is on gitlab.com or bitbucket.org, the command prints a notice and exits instead of starting setup. To run Claude Code from GitLab pipelines, see [Claude Code GitLab CI/CD](/docs/en/gitlab-ci-cd).

During quick setup, you install the Claude GitHub App in your browser, then create and merge a pull request.

**1. Sign in to the GitHub CLI**

Install the [GitHub CLI](https://cli.github.com). If you aren't signed in yet, run `gh auth login` in your shell.

**2. Start setup from Claude Code**

In your shell, run `claude` in the repository you want to connect. At the Claude Code prompt, run `/install-github-app`.

If setup reports missing GitHub CLI permissions, run the command it prints and start again.

**3. Install the Claude GitHub App**

When the [Claude GitHub App](https://github.com/apps/claude) page opens in your browser, install the app and give it access to your repository. Then return to Claude Code and press Enter.

**4. Select the workflows**

Select **Set up GitHub Actions workflows**. To stop with only the app installed, decline the workflow setup and run `/install-github-app` again later.

In the workflow list, deselect the `@claude` mentions workflow or the pull request review workflow if you don't want both.

If the repository already has a `claude.yml` workflow file, an update prompt replaces the workflow list. To keep your file, select **Skip workflow update (configure secrets only)**, then skip the pull request step.

**5. Choose a credential for the workflows**

When asked, choose between creating a long-lived token with your Claude subscription and pasting in an API key. If Claude Code already has an API key, you skip this question and use that key.

By default, Claude Code saves the credential as a repository secret, named `ANTHROPIC_API_KEY` for an API key or `CLAUDE_CODE_OAUTH_TOKEN` for a subscription token.

**6. Confirm the changes**

When Claude Code lists the planned changes to your repository, select **Yes, make these changes**.

**7. Create and merge the pull request**

Claude Code pushes a branch with the workflow files, already set to use your secret, and opens GitHub with a pull request ready for you to create. Create and merge that pull request to turn on the workflows. To test mentions, tag `@claude` in an issue comment.

To stop setup partway through, press Esc in Claude Code. Claude Code finishes any change it's already writing to the repository and doesn't start new ones. The closing message lists what already happened in the repository, such as a pushed branch or a saved secret.

If you select the review workflow, Claude posts each review on the pull request. Claude skips some pull requests (section: Run a skill), such as drafts.

To update a review workflow file made before v2.1.229, add:

* `--comment` to the `prompt` line, as in the review example (section: Run a skill)
* The example's `claude_args` line

> [!NOTE]
>
> * When you install the GitHub App, you grant it several permissions. See GitHub App permissions for the full set
> * Quick setup works with the Claude API and Claude subscriptions. If you use Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry, see [Use Claude Code GitHub Actions with cloud providers](/docs/en/github-actions-cloud-providers)

### Manual setup

To configure the Claude Code GitHub Action without running `/install-github-app`, install the app, add a secret, and copy a workflow file yourself:

**1. Install the Claude GitHub App**

Install the [Claude GitHub App](https://github.com/apps/claude) to your repository. The Claude Code GitHub Action relies on three of the app's permissions:

* **Contents**: read and write, so Claude can modify repository files
* **Issues**: read and write, so Claude can respond to issues
* **Pull requests**: read and write, so Claude can create PRs and push changes

During installation, you also grant permissions that other Claude features use. See GitHub App permissions for the full set.

**2. Add an authentication secret**

Add one of the following secrets to your repository, depending on how you authenticate. See GitHub's guide to [using secrets in GitHub Actions](https://docs.github.com/en/actions/security-guides/using-secrets-in-github-actions).

* `ANTHROPIC_API_KEY`: a Claude API key from the [Claude Console](https://platform.claude.com)
* `CLAUDE_CODE_OAUTH_TOKEN`: an OAuth token that authenticates with your Claude subscription, available on Pro, Max, Ultra, Team, and Enterprise plans. Generate one by running `claude setup-token` locally. See [Generate a long-lived token](/docs/en/authentication)

In workflow files, pass the secret to the matching input: `anthropic_api_key` for an API key, or `claude_code_oauth_token` for an OAuth token.

**3. Copy the workflow file**

Copy [examples/claude.yml](https://github.com/anthropics/claude-code-action/blob/main/examples/claude.yml) into your repository's `.github/workflows/` directory. The file is a working workflow, not just an example. As committed, Claude responds whenever someone mentions `@claude` in an issue or pull request, authenticating with the `ANTHROPIC_API_KEY` secret. If you added `CLAUDE_CODE_OAUTH_TOKEN` instead, change the workflow's `anthropic_api_key` line to `claude_code_oauth_token: ${{ secrets.CLAUDE_CODE_OAUTH_TOKEN }}`.

> [!TIP]
>
> After setup, test the Claude Code GitHub Action by tagging `@claude` in an issue or PR comment.

### Set up for an organization

With quick setup or manual setup, you configure one repository at a time. To roll the Claude Code GitHub Action out across an organization, do the following:

* Install the [Claude GitHub App](https://github.com/apps/claude) once at the organization level, choosing all repositories or a selected list
* Store the authentication secret as an organization-level Actions secret so each repository doesn't need its own copy
* Add the workflow file to each repository that should run the Claude Code GitHub Action, or define the job once as a [reusable workflow](https://docs.github.com/en/actions/using-workflows/reusing-workflows) that each repository calls

For a secret shared across repositories, use a Claude Console API key that keeps working after its creator leaves, such as a [service account key](https://platform.claude.com/docs/en/manage-claude/api-keys#key-types) scoped to one [Console workspace](https://platform.claude.com/docs/en/manage-claude/workspaces). Avoid an OAuth token, which is tied to the subscription of the person who ran `claude setup-token`.

To avoid storing a long-lived secret entirely, authenticate through workload identity federation, where the Claude Code GitHub Action exchanges the workflow's GitHub OpenID Connect (OIDC) token for Claude API access through a Claude Console service account. Set these inputs:

* `anthropic_federation_rule_id`: the federation rule ID, `fdrl_...`
* `anthropic_organization_id`: your Anthropic organization ID
* `anthropic_service_account_id`: the service account ID, `svac_...`. Optional, since the federation rule you create in the Console already targets a service account
* `anthropic_workspace_id`: the workspace ID, `wrkspc_...`. Optional when the federation rule targets a single workspace

Grant the workflow the `id-token: write` permission, which the Claude Code GitHub Action needs for the federation exchange even when you pass your own `github_token`. See the [Claude Code GitHub Action's setup guide](https://github.com/anthropics/claude-code-action/blob/main/docs/setup.md) for the Console-side configuration.

For data handling and retention questions in a security review, see [data usage](/docs/en/data-usage) and [security](/docs/en/security).

### Uninstall

To remove the Claude Code GitHub Action, undo each piece of the setup that applies to your installation:

* **Workflow files**: delete the workflows that use `anthropics/claude-code-action` from `.github/workflows/`. If you used quick setup, look for `claude.yml` and, if you selected the review workflow, `claude-code-review.yml`. With the workflows deleted, the Claude Code GitHub Action no longer runs
* **Secrets**: delete the `ANTHROPIC_API_KEY` or `CLAUDE_CODE_OAUTH_TOKEN` secret from the repository, and from organization-level Actions secrets if you shared it across repositories (section: Set up for an organization). If you delete a secret, the credential it held stays valid. To retire an API key entirely, also delete the key in the [Claude Console](https://platform.claude.com)
* **GitHub App**: uninstall the Claude GitHub App in your repository or organization settings under GitHub Apps, but only if you don't use it for another Claude feature, such as Code Review or web auto-fix

If you configured a [cloud provider](/docs/en/github-actions-cloud-providers), also delete the provider secrets, such as `AWS_ROLE_TO_ASSUME`, the `GCP_*` secrets, or the `AZURE_*` secrets, and uninstall the custom GitHub App along with its `APP_ID` and `APP_PRIVATE_KEY` secrets.

### GitHub App permissions

The [Claude GitHub App](https://github.com/apps/claude) is shared by every Claude feature that integrates with GitHub, including the Claude Code GitHub Action, [Code Review](/docs/en/code-review), and [auto-fix for pull requests](/docs/en/claude-code-on-the-web) in cloud sessions. A GitHub App has a single permission set covering all of its features, so the set includes some permissions that the Claude Code GitHub Action doesn't use.

When you install the app, you grant the following permissions:

| Permission | Access |
| - | - |
| Actions | Read and write |
| Administration | Read |
| Checks | Read and write |
| Contents | Read and write |
| Dependabot alerts | Read |
| Discussions | Read and write |
| Issues | Read and write |
| Members | Read |
| Merge queues | Read |
| Metadata | Read |
| Pull requests | Read and write |
| Repository creation | Read and write |
| Repository hooks | Read and write |
| Statuses | Read |
| Workflows | Read and write |

The permission set can also change ahead of the features that use it. When the app requests a permission it didn't have before, GitHub prompts the account owner to approve it, an organization owner for an organization install, and the installation keeps its old permissions until they do. For example, when Actions access changes from read to write, the app can re-run workflows rather than only view runs and logs, so GitHub asks the owner to approve the change.

When you install the app, you accept its full permission set. GitHub doesn't let you accept a subset. If your organization requires only the permissions the Claude Code GitHub Action uses, create a custom GitHub App with Contents, Issues, and Pull requests instead, following the [Claude Code GitHub Action's setup guide](https://github.com/anthropics/claude-code-action/blob/main/docs/setup.md). A custom app covers only the Claude Code GitHub Action. Code Review and web auto-fix still require the official app.

For details on how the Claude Code GitHub Action limits what Claude can do with these permissions, see the [security documentation](https://github.com/anthropics/claude-code-action/blob/main/docs/security.md).

## Interactive and automation modes

The Claude Code GitHub Action detects how to run from your workflow configuration:

* **Interactive mode**: when the workflow provides no `prompt` input, Claude waits for the trigger phrase, `@claude` by default, in an issue or pull request comment, in a pull request review, or in the body or title of a newly opened issue, then responds to that request. Progress and results appear as a comment on the triggering issue or PR.
* **Automation mode**: when the workflow provides a `prompt` input, Claude runs without waiting for a mention, subject to the checks on who can trigger runs. Claude can post to the issue or pull request when the prompt directs it to and it has a tool that can post, as in the code-review example (section: Run a skill).

### Who can trigger runs

In both modes, the Claude Code GitHub Action runs two checks on the triggering actor before Claude starts, and the run fails when either check rejects it:

* **Write access**: on issue and pull request events, the triggering user must have write access to the repository. To allow specific users without write access, set `allowed_non_write_users` and pass your own `github_token` input. Events that no user authors, such as a `schedule` trigger, skip this check.
* **Human actor**: on every event, the Claude Code GitHub Action rejects a bot actor unless you list it in `allowed_bots`, which keeps bots from triggering Claude in a loop. This check also applies to scheduled runs, which GitHub attributes to a repository user, usually the one who last changed the workflow's `cron` schedule. If that user is a bot, list it in `allowed_bots`.

## Example use cases

The [examples directory](https://github.com/anthropics/claude-code-action/tree/main/examples) contains ready-to-use workflows for different scenarios.

The examples on this page show API key authentication. If you authenticate with a Claude subscription, replace the `anthropic_api_key` line in any example with `claude_code_oauth_token: ${{ secrets.CLAUDE_CODE_OAUTH_TOKEN }}`.

### Respond to @claude mentions

This workflow runs the Claude Code GitHub Action in interactive mode, so Claude responds whenever someone mentions `@claude` in an issue or PR comment.

```yaml theme={null}
name: Claude Code
on:
  issue_comment:
    types: [created]
  pull_request_review_comment:
    types: [created]
jobs:
  claude:
    if: contains(github.event.comment.body, '@claude')
    runs-on: ubuntu-latest
    permissions:
      contents: write
      pull-requests: write
      issues: write
      id-token: write
      actions: read
    steps:
      - uses: actions/checkout@v6
        with:
          fetch-depth: 1
      - uses: anthropics/claude-code-action@v1
        with:
          anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
```

The parts of this workflow that aren't boilerplate:

* `id-token: write`: required for the Claude Code GitHub Action's default GitHub App authentication
* `actions: read`: lets Claude read CI results on PRs
* `actions/checkout`: gives Claude a local copy of the repository to work in
* `if`: keeps runners from starting on comments that don't mention `@claude`. The Claude Code GitHub Action also checks the trigger phrase itself before responding

Once the workflow is in place, mention `@claude` in any issue or PR comment with a request:

```text wrap theme={null}
@claude implement this feature based on the issue description
@claude how should I implement user authentication for this endpoint?
@claude fix the TypeError in the user dashboard component
```

Claude replies in a comment on the same issue or PR and updates it as it works.

### Run a skill

The `prompt` input accepts a [skill](/docs/en/skills) invocation as well as plain text:

* For a skill in your repository's `.claude/skills/` directory, run `actions/checkout` before the `anthropics/claude-code-action` step so the skill files are available on the runner, then pass `/skill-name` as the `prompt`.
* For a skill packaged in a [plugin](/docs/en/plugins/overview), install the plugin with the `plugin_marketplaces` and `plugins` inputs, then pass the namespaced `/plugin-name:skill-name` as the `prompt`. The `plugins` input takes `plugin-name@marketplace-name`, where the marketplace name comes from the marketplace's own manifest rather than its repository URL.

The following workflow installs the `code-review` plugin and runs its skill when a pull request is opened, updated, reopened, or marked ready for review. It runs the same plugin as the review workflow from quick setup. Use a workflow like this when you want to control the prompt, model, and triggers yourself. For automatic reviews without maintaining a workflow file, see [Code Review](/docs/en/code-review). On public repositories, GitHub withholds secrets from runs triggered by fork pull requests, so the review runs only on pull requests from branches in the same repository.

```yaml theme={null}
name: Code Review
on:
  pull_request:
    types: [opened, synchronize, ready_for_review, reopened]
jobs:
  review:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      pull-requests: read
      issues: read
      id-token: write
    steps:
      - uses: actions/checkout@v6
        with:
          fetch-depth: 1
      - uses: anthropics/claude-code-action@v1
        with:
          anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
          plugin_marketplaces: "https://github.com/anthropics/claude-plugins-official.git"
          plugins: "code-review@claude-plugins-official"
          prompt: "/code-review:code-review --comment ${{ github.repository }}/pull/${{ github.event.pull_request.number }}"
          claude_args: '--allowedTools "mcp__github_inline_comment__create_inline_comment"'
```

Two lines in this workflow control where the review goes:

* **`--comment`**: keep this flag to get the review on the pull request, as an inline comment on each issue that Claude finds or one summary comment when it finds none.
* **`claude_args`**: keep this line even though the skill's own `allowed-tools` frontmatter names the same tool, because the Claude Code GitHub Action starts the MCP server that posts inline comments only when `--allowedTools` in `claude_args` names it.

Claude skips draft and closed pull requests, pull requests it judges not to need a review, such as automated or trivial ones, and pull requests that already have a comment from Claude.

### Run on a schedule

To run the Claude Code GitHub Action on a cron schedule, add a `schedule` trigger and a `prompt` input. GitHub runs scheduled workflows only from the default branch and disables the schedule in public repositories after 60 days without repository activity.

This workflow generates a report at 09:00 UTC each day. If you trust everyone who writes the commits and issues that Claude reads, add `display_report: "true"` under `with:` to see the report in the run's summary. Anyone who can view the run can read it.

```yaml theme={null}
name: Daily Report
on:
  schedule:
    - cron: "0 9 * * *"
jobs:
  report:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      issues: read
      id-token: write
    steps:
      - uses: anthropics/claude-code-action@v1
        with:
          anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
          prompt: "Generate a summary of yesterday's commits and open issues"
          claude_args: |
            --model claude-opus-5-5
            --allowedTools "mcp__github__list_commits,mcp__github__list_issues"
```

The workflow's `claude_args` line passes CLI arguments (section: Pass CLI arguments) that select the model and allow two GitHub MCP tools. Claude reads commits and issues through the GitHub API with those tools, so you can omit the checkout step.

## Best practices

### Define project standards in CLAUDE.md

Create a `CLAUDE.md` file in your repository root to define code style guidelines, review criteria, project-specific rules, and preferred patterns. Claude follows these guidelines when creating PRs and responding to requests. See the [memory documentation](/docs/en/memory) for details.

### Protect your credentials

> [!WARNING]
>
> Never commit API keys or OAuth tokens directly to your repository. Always store them as GitHub Secrets and reference them in workflows, for example `anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}`.

Grant the workflow only the permissions it needs, and review Claude's changes before merging.

For security guidance including permissions and authentication, see the [Claude Code Action security documentation](https://github.com/anthropics/claude-code-action/blob/main/docs/security.md).

### Manage costs

Each run consumes two kinds of resources:

* **GitHub Actions minutes**: the Claude Code GitHub Action runs on GitHub-hosted runners, which consume your GitHub Actions minutes. See [GitHub's billing documentation](https://docs.github.com/en/billing/managing-billing-for-your-products/managing-billing-for-github-actions/about-billing-for-github-actions) for pricing and minute limits.
* **API tokens**: each interaction consumes tokens based on the length of prompts and responses, task complexity, and codebase size. See [Claude's pricing page](https://claude.com/platform/api) for current token rates. If you authenticate with an OAuth token, runs use your Claude subscription instead of API billing.

You can lower both kinds of cost by giving Claude clearer context and by capping how much work each run can do:

* Write specific `@claude` requests so Claude needs fewer turns to finish
* Use issue templates to provide context up front
* Keep your `CLAUDE.md` concise, since Claude reads it on every run
* Set `--max-turns` in `claude_args` to limit iterations
* Set workflow-level timeouts to avoid runaway jobs
* Use GitHub's concurrency controls to limit parallel runs

For usage tracking across your organization, see the [analytics dashboard](/docs/en/analytics) and [monitoring](/docs/en/monitoring-usage). For how usage is measured and billed, see [costs](/docs/en/costs).

## Use a cloud provider

By default, the Claude Code GitHub Action calls the Claude API directly with your API key or OAuth token. To route inference through your own cloud account instead, set the input for your provider and follow [Use Claude Code GitHub Actions with cloud providers](/docs/en/github-actions-cloud-providers):

* **Amazon Bedrock**: `use_bedrock: "true"`
* **Google Cloud's Agent Platform**: `use_vertex: "true"`
* **Microsoft Foundry**: `use_foundry: "true"`

With all three providers, you authenticate through OIDC identity federation instead of a Claude API key, so you store no static cloud credentials in your repository.

## Troubleshooting

### Claude not responding to @claude commands

* Verify the GitHub App is installed on the repository
* Check that workflows are enabled for the repository
* Ensure your API key or OAuth token is set in repository secrets
* Confirm the comment contains `@claude` as a complete word, not `/claude` or `@claude-bot`
* Confirm the commenting user has write access to the repository. See Who can trigger runs for the exceptions

### CI not running on Claude's commits

* GitHub doesn't trigger workflows on commits made with the default `GITHUB_TOKEN`. If you pass `github_token: ${{ secrets.GITHUB_TOKEN }}` to the Claude Code GitHub Action, remove it so it authenticates as the Claude GitHub App, or pass a custom app token instead
* Check that your CI workflow's triggers include the events Claude's pushes produce, such as `push` or `pull_request`

### Authentication errors

* Confirm the API key or OAuth token is valid by testing it locally with `claude` before debugging the workflow
* For Bedrock, Agent Platform, and Foundry, see the cloud provider page's [troubleshooting section](/docs/en/github-actions-cloud-providers)

For more solutions, see the Claude Code GitHub Action's [FAQ](https://github.com/anthropics/claude-code-action/blob/main/docs/faq.md).

## Advanced configuration

### Action parameters

These are the most commonly used inputs. Each maps to a `with:` key in the `anthropics/claude-code-action` step.

| Parameter | Description | Required |
| - | - | - |
| `prompt` | Instructions for Claude, as plain text or a [skill](/docs/en/skills) invocation. When omitted, Claude responds to the trigger phrase (section: Interactive and automation modes) instead | No |
| `claude_args` | CLI arguments passed to Claude Code | No |
| `anthropic_api_key` | Claude API key | For the Claude API, unless you use `claude_code_oauth_token` or workload identity federation (section: Set up for an organization). Not needed for Bedrock, Agent Platform, or Foundry. For an [LLM gateway](/docs/en/llm-gateway-connect), set the credential in the step's `env` block |
| `claude_code_oauth_token` | OAuth token for authenticating with a Claude subscription, generated with `claude setup-token` | No |
| `github_token` | Token for GitHub operations. When omitted, the Claude Code GitHub Action authenticates as the Claude GitHub App | No |
| `plugin_marketplaces` | Newline-separated list of plugin marketplace Git URLs | No |
| `plugins` | Newline-separated list of plugin names to install before execution | No |
| `settings` | Claude Code settings, as a JSON string or a path to a settings JSON file | No |
| `trigger_phrase` | Trigger phrase Claude responds to. Default: `@claude` | No |
| `use_bedrock` | Use Amazon Bedrock instead of the Claude API | No |
| `use_vertex` | Use Google Cloud's Agent Platform instead of the Claude API | No |
| `use_foundry` | Use Microsoft Foundry instead of the Claude API | No |

For the full input list, see the Claude Code GitHub Action's [configuration reference](https://github.com/anthropics/claude-code-action/blob/main/docs/usage.md#inputs).

### Pass CLI arguments

The `claude_args` parameter accepts any [Claude Code CLI argument](/docs/en/cli-reference):

```yaml theme={null}
claude_args: "--max-turns 5 --model claude-sonnet-5 --mcp-config /path/to/config.json"
```

Common arguments:

* `--max-turns`: limit the number of conversation turns
* `--model`: model to use, for example `claude-sonnet-5`. Without this argument, Claude Code uses the [default model](/docs/en/model-config) for your account type and for the version that the action installs. That version can be older than the latest release
* `--mcp-config`: path to [MCP configuration](/docs/en/mcp)
* `--allowedTools`: comma-separated list of tools to pre-approve. The `--allowed-tools` alias also works
* `--debug`: enable debug output

To pre-approve built-in tools through settings, add a [`permissions.allow` rule](/docs/en/permissions) to the `settings` input.

## Upgrade from beta

If your workflows still reference `anthropics/claude-code-action@beta`, update them to v1:

1. Change `@beta` to `@v1` in the `uses` line
2. Remove the `mode` input, since the Claude Code GitHub Action now detects the mode automatically (section: Interactive and automation modes)
3. Replace `direct_prompt` with `prompt`
4. Move CLI options such as `max_turns` and `model` into `claude_args`. `custom_instructions` has no same-name flag and becomes `--append-system-prompt`

For the full input mapping and before-and-after examples, see the [migration guide](https://github.com/anthropics/claude-code-action/blob/main/docs/migration-guide.md).

## What's next

* [Use Claude Code GitHub Actions with cloud providers](/docs/en/github-actions-cloud-providers): route inference through Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry
* [Configuration reference](https://github.com/anthropics/claude-code-action/blob/main/docs/usage.md#inputs): the full list of action inputs
* [Examples directory](https://github.com/anthropics/claude-code-action/tree/main/examples): ready-to-use workflows for more scenarios
* [Code Review](/docs/en/code-review): automatic pull request review without maintaining a workflow file


Source: https://code.claude.com/docs/en/github-actions-cloud-providers

# Use Claude Code GitHub Actions with cloud providers

> Run Claude Code GitHub Actions through Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry instead of the Claude API

[Claude Code GitHub Actions](/docs/en/github-actions) calls the Claude API by default. To route inference through your own cloud account instead, set the Claude Code GitHub Action's provider input and configure your cloud to trust the workflow's OpenID Connect (OIDC) token. The workflow authenticates with that token, so you store no long-lived cloud credential in your repository.

> [!NOTE]
>
> This page builds on the [GitHub Actions setup](/docs/en/github-actions). It assumes you already know the workflow file and the `anthropics/claude-code-action` step, and covers only what a cloud provider changes.

## Choose your provider

The Claude Code GitHub Action supports three providers, and the setup steps below differ only in the cloud-side configuration. Use the one where your organization already has Claude model access. You tell the Claude Code GitHub Action which provider to use with one input in the `anthropics/claude-code-action` step's `with:` block:

* **Amazon Bedrock**: `use_bedrock: "true"`
* **Google Cloud's Agent Platform**: `use_vertex: "true"`
* **Microsoft Foundry**: `use_foundry: "true"`

The complete workflow examples under Set up the integration already include the input for each provider.

## Prerequisites

Before you start, you need:

* Admin access to the repository where the Claude Code GitHub Action runs, to install a GitHub App and add secrets
* Permission to create identity resources in your cloud account: IAM roles and OIDC identity providers on AWS, Workload Identity Federation resources and service accounts on Google Cloud, or Microsoft Entra applications on Azure
* Claude model access on your provider:
  * **Amazon Bedrock**: access granted to Claude models. Cross-region inference profiles, such as the `us.` model IDs in this page's examples, need access granted in every region of their region group. See [Claude Code on Amazon Bedrock](/docs/en/amazon-bedrock)
  * **Google Cloud's Agent Platform**: a project with the Agent Platform API enabled and access to Claude models. See [Claude Code on Google Cloud's Agent Platform](/docs/en/google-vertex-ai)
  * **Microsoft Foundry**: a Foundry resource with a Claude model deployment. See [Claude Code on Microsoft Foundry](/docs/en/microsoft-foundry)

## Set up the integration

Beyond the prerequisites, you create a GitHub identity for the Claude Code GitHub Action, the cloud-side trust configuration, the repository secrets, and the workflow file. The steps below walk through each.

**1. Choose a GitHub identity**

The Claude Code GitHub Action pushes commits and posts comments through a GitHub identity. With a cloud provider, you choose the identity:

* **Official [Claude GitHub App](https://github.com/apps/claude)**: install it on the repository, or skip to the next step if it's already installed
* **Custom GitHub App**: create your own app when you want only the three permissions the Claude Code GitHub Action uses rather than the [official app's full set](/docs/en/github-actions)
* **GitHub's automatic `GITHUB_TOKEN`**: no app to create or install, but GitHub doesn't trigger your CI workflows on commits made with it

The workflow examples in the fourth step authenticate with a custom app. That step also says what to change for the other two options.

To create a custom app, [register a new GitHub App](https://docs.github.com/en/apps/creating-github-apps/registering-a-github-app/registering-a-github-app) with webhooks disabled, since this integration doesn't use them. Grant it three repository permissions:

* **Contents**: read and write
* **Issues**: read and write
* **Pull requests**: read and write

After registering the app, generate a private key and keep the downloaded `.pem` file, note the App ID from the app's settings page, and [install the app](https://docs.github.com/en/apps/using-github-apps/installing-your-own-github-app) on the repository where the Claude Code GitHub Action runs. You add the key and the ID as secrets in the third step.

**2. Configure cloud authentication**

Configure your cloud to trust the OIDC token that GitHub issues to the workflow, so each workflow run gets short-lived cloud credentials. The bullets in each tab summarize what to create, and each tab links the cloud vendor's own guide for the console-level steps.

> [tab] Amazon Bedrock
>
> Create the trust configuration in your AWS account, following the [AWS guide to creating OIDC identity providers](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_oidc.html):
>
> * Add a GitHub OIDC identity provider with provider URL `https://token.actions.githubusercontent.com` and audience `sts.amazonaws.com`
> * Create an IAM role trusted by that provider as a web identity, and attach the scoped invocation policy from [IAM configuration](/docs/en/amazon-bedrock), which grants `bedrock:InvokeModel`, `bedrock:InvokeModelWithResponseStream`, `bedrock:ListInferenceProfiles`, and `bedrock:GetInferenceProfile`, along with two `aws-marketplace` subscription actions
> * Limit the role's trust policy to your repository with a subject condition such as `repo:your-org/your-repo:*`. See [GitHub's OIDC hardening guide](https://docs.github.com/en/actions/deployment/security-hardening-your-deployments/about-security-hardening-with-openid-connect) for the claim format
>
> Note the role's ARN. You add it as a secret in the next step.

> [tab] Google Cloud's Agent Platform
>
> Set up the trust configuration in a Google Cloud project dedicated to Claude Code, following the [Workload Identity Federation documentation](https://cloud.google.com/iam/docs/workload-identity-federation):
>
> * Enable the IAM, Resource Manager, Service Account Credentials, Security Token Service, and [Agent Platform](/docs/en/google-vertex-ai) APIs. Then [request model access](/docs/en/google-vertex-ai) in that project.
> * Create a Workload Identity Pool with a GitHub OIDC provider whose issuer is `https://token.actions.githubusercontent.com`, and add an attribute condition that limits the pool to your repository
> * Create a dedicated service account with a [custom role](/docs/en/google-vertex-ai) that has only the `aiplatform.endpoints.predict` permission, and allow the pool to impersonate it
>
> Note the provider's full resource name and the service account's email address. You add them as secrets in the next step.

> [tab] Microsoft Foundry
>
> Create a Microsoft Entra application with a federated credential for your repository, following [Microsoft's guide to authenticating from GitHub Actions](https://learn.microsoft.com/en-us/azure/developer/github/connect-from-azure-openid-connect):
>
> * Register a Microsoft Entra application and add a federated identity credential that trusts tokens GitHub issues to your repository. A user-assigned managed identity works in place of an application. Both have the client ID you note below
> * Assign the application the `Foundry User` role on your Foundry resource. See [Azure RBAC configuration](/docs/en/microsoft-foundry) for the other built-in role and custom roles
>
> Note the application's client ID, your tenant ID, and your subscription ID. You add them as secrets in the next step.

**3. Add repository secrets**

In the repository where the Claude Code GitHub Action runs, add the secrets for your provider, plus the two app secrets if you created a custom GitHub App in the first step. See GitHub's guide to [using secrets in GitHub Actions](https://docs.github.com/en/actions/security-guides/using-secrets-in-github-actions).

| Secret | Needed for | Value |
| - | - | - |
| `AWS_ROLE_TO_ASSUME` | Amazon Bedrock | The ARN of the IAM role |
| `GCP_WORKLOAD_IDENTITY_PROVIDER` | Google Cloud's Agent Platform | The provider's full resource name |
| `GCP_SERVICE_ACCOUNT` | Google Cloud's Agent Platform | The service account's email address |
| `AZURE_CLIENT_ID` | Microsoft Foundry | The Entra application's client ID |
| `AZURE_TENANT_ID` | Microsoft Foundry | Your Microsoft Entra tenant ID |
| `AZURE_SUBSCRIPTION_ID` | Microsoft Foundry | Your Azure subscription ID |
| `APP_ID` | Custom GitHub App | The GitHub App's ID |
| `APP_PRIVATE_KEY` | Custom GitHub App | The contents of the `.pem` private key file |

**4. Create the workflow file**

Create a workflow file for your provider, such as `.github/workflows/claude.yml`. Each example responds to `@claude` mentions, authenticates to GitHub with a custom app, and includes the `id-token: write` permission, which GitHub requires to issue the OIDC token that your cloud provider exchanges for credentials.

If you chose a different GitHub identity in the first step, adjust the example:

* **Official Claude GitHub App**: delete the Generate GitHub App token step and the `github_token` line
* **GitHub's automatic token**: delete the token-generation step and change the `github_token` line to `github_token: ${{ secrets.GITHUB_TOKEN }}`

> [!WARNING]
>
> On public repositories, a comment containing the trigger phrase from any user starts this workflow. The credential steps run before the Claude Code GitHub Action checks the commenter's write access, so the action rejects unauthorized users only after the workflow has generated an App token and signed in to your cloud provider, which leaves audit-log entries and consumes Actions minutes. To avoid those runs, add a step that verifies the commenter's write access before the credential steps.

> [tab] Amazon Bedrock
>
> Replace the `aws-region` value with your own. The credentials step exports it as `AWS_REGION` for the rest of the job.
>
> ```yaml theme={null}
> name: Claude PR Action
>
> permissions:
>   contents: write
>   pull-requests: write
>   issues: write
>   id-token: write
>
> on:
>   issue_comment:
>     types: [created]
>   pull_request_review_comment:
>     types: [created]
>   issues:
>     types: [opened]
>
> jobs:
>   claude-pr:
>     if: |
>       (github.event_name == 'issue_comment' && contains(github.event.comment.body, '@claude')) ||
>       (github.event_name == 'pull_request_review_comment' && contains(github.event.comment.body, '@claude')) ||
>       (github.event_name == 'issues' && (contains(github.event.issue.body, '@claude') || contains(github.event.issue.title, '@claude')))
>     runs-on: ubuntu-latest
>     steps:
>       - name: Checkout repository
>         uses: actions/checkout@v6
>
>       - name: Generate GitHub App token
>         id: app-token
>         uses: actions/create-github-app-token@v2
>         with:
>           app-id: ${{ secrets.APP_ID }}
>           private-key: ${{ secrets.APP_PRIVATE_KEY }}
>
>       - name: Configure AWS Credentials (OIDC)
>         uses: aws-actions/configure-aws-credentials@v4
>         with:
>           role-to-assume: ${{ secrets.AWS_ROLE_TO_ASSUME }}
>           aws-region: us-west-2
>
>       - uses: anthropics/claude-code-action@v1
>         with:
>           github_token: ${{ steps.app-token.outputs.token }}
>           use_bedrock: "true"
>           claude_args: '--model us.anthropic.claude-sonnet-4-6'
> ```
>
> > [!TIP]
> >
> > Bedrock model IDs include a cross-region inference profile prefix such as `us.`. Use the prefix for the region group where you granted model access.

> [tab] Google Cloud's Agent Platform
>
> Replace the `CLOUD_ML_REGION` value with your own. You don't need to hardcode the project ID, because the workflow reads it from the `auth` step's output.
>
> ```yaml theme={null}
> name: Claude PR Action
>
> permissions:
>   contents: write
>   pull-requests: write
>   issues: write
>   id-token: write
>
> on:
>   issue_comment:
>     types: [created]
>   pull_request_review_comment:
>     types: [created]
>   issues:
>     types: [opened]
>
> jobs:
>   claude-pr:
>     if: |
>       (github.event_name == 'issue_comment' && contains(github.event.comment.body, '@claude')) ||
>       (github.event_name == 'pull_request_review_comment' && contains(github.event.comment.body, '@claude')) ||
>       (github.event_name == 'issues' && (contains(github.event.issue.body, '@claude') || contains(github.event.issue.title, '@claude')))
>     runs-on: ubuntu-latest
>     steps:
>       - name: Checkout repository
>         uses: actions/checkout@v6
>
>       - name: Generate GitHub App token
>         id: app-token
>         uses: actions/create-github-app-token@v2
>         with:
>           app-id: ${{ secrets.APP_ID }}
>           private-key: ${{ secrets.APP_PRIVATE_KEY }}
>
>       - name: Authenticate to Google Cloud
>         id: auth
>         uses: google-github-actions/auth@v2
>         with:
>           workload_identity_provider: ${{ secrets.GCP_WORKLOAD_IDENTITY_PROVIDER }}
>           service_account: ${{ secrets.GCP_SERVICE_ACCOUNT }}
>
>       - uses: anthropics/claude-code-action@v1
>         with:
>           github_token: ${{ steps.app-token.outputs.token }}
>           use_vertex: "true"
>           claude_args: '--model claude-sonnet-5'
>         env:
>           ANTHROPIC_VERTEX_PROJECT_ID: ${{ steps.auth.outputs.project_id }}
>           CLOUD_ML_REGION: us-east5
> ```

> [tab] Microsoft Foundry
>
> Replace `your-resource-name` with your Foundry resource name. Claude Code builds the endpoint URL from it. The `azure/login` step signs in with the workflow's OIDC token, and Claude Code picks up the credentials through the Azure [default credential chain](https://learn.microsoft.com/en-us/azure/developer/javascript/sdk/authentication/credential-chains#defaultazurecredential-overview).
>
> ```yaml theme={null}
> name: Claude PR Action
>
> permissions:
>   contents: write
>   pull-requests: write
>   issues: write
>   id-token: write
>
> on:
>   issue_comment:
>     types: [created]
>   pull_request_review_comment:
>     types: [created]
>   issues:
>     types: [opened]
>
> jobs:
>   claude-pr:
>     if: |
>       (github.event_name == 'issue_comment' && contains(github.event.comment.body, '@claude')) ||
>       (github.event_name == 'pull_request_review_comment' && contains(github.event.comment.body, '@claude')) ||
>       (github.event_name == 'issues' && (contains(github.event.issue.body, '@claude') || contains(github.event.issue.title, '@claude')))
>     runs-on: ubuntu-latest
>     steps:
>       - name: Checkout repository
>         uses: actions/checkout@v6
>
>       - name: Generate GitHub App token
>         id: app-token
>         uses: actions/create-github-app-token@v2
>         with:
>           app-id: ${{ secrets.APP_ID }}
>           private-key: ${{ secrets.APP_PRIVATE_KEY }}
>
>       - name: Authenticate to Azure
>         uses: azure/login@v2
>         with:
>           client-id: ${{ secrets.AZURE_CLIENT_ID }}
>           tenant-id: ${{ secrets.AZURE_TENANT_ID }}
>           subscription-id: ${{ secrets.AZURE_SUBSCRIPTION_ID }}
>
>       - uses: anthropics/claude-code-action@v1
>         with:
>           github_token: ${{ steps.app-token.outputs.token }}
>           use_foundry: "true"
>           claude_args: '--model claude-sonnet-5'
>         env:
>           ANTHROPIC_FOUNDRY_RESOURCE: your-resource-name
> ```
>
> > [!TIP]
> >
> > Use a model ID that matches a Claude deployment in your Foundry resource. See [Claude Code on Microsoft Foundry](/docs/en/microsoft-foundry) for model configuration and version pinning.

With any provider, you can bound run length and cost by adding `--max-turns` to `claude_args`. See [Manage costs](/docs/en/github-actions).

**5. Test the setup**

Mention `@claude` in an issue or PR comment, then watch the run in the repository's Actions tab. Claude replies in a comment on the same issue or PR.

## Troubleshooting

A failing run usually breaks in one of two places:

* **Authentication errors**: usually an OIDC misconfiguration. Check that the workflow includes the `id-token: write` permission, that the trust configuration's repository condition matches your repository exactly, and that the secret names in your workflow match the ones you added
* **Trigger and CI problems**: these behave the same as when the Claude Code GitHub Action calls the Claude API. See the main page's [troubleshooting section](/docs/en/github-actions) and the Claude Code GitHub Action's [FAQ](https://github.com/anthropics/claude-code-action/blob/main/docs/faq.md)

## What's next

* [Claude Code GitHub Actions](/docs/en/github-actions) for examples, parameters, and best practices
* [Claude Code on Amazon Bedrock](/docs/en/amazon-bedrock) for Bedrock model IDs and regions
* [Claude Code on Google Cloud's Agent Platform](/docs/en/google-vertex-ai) for Agent Platform model IDs and regions
* [Claude Code on Microsoft Foundry](/docs/en/microsoft-foundry) for Foundry model and endpoint configuration


Source: https://code.claude.com/docs/en/gitlab-ci-cd

# Claude Code GitLab CI/CD

> Learn about integrating Claude Code into your development workflow with GitLab CI/CD

> [!NOTE]
>
> Claude Code for GitLab CI/CD is currently in beta. Features and functionality may evolve as we refine the experience.
>
> This integration is maintained by GitLab. For support, see the following [GitLab issue](https://gitlab.com/gitlab-org/gitlab/-/issues/573776).

> [!NOTE]
>
> This integration is built on top of the [Claude Code CLI and Agent SDK](/docs/en/agent-sdk/overview), enabling programmatic use of Claude in your CI/CD jobs and custom automation workflows.

## Why use Claude Code with GitLab?

* **Instant MR creation**: Describe what you need, and Claude proposes a complete MR with changes and explanation
* **Automated implementation**: Turn issues into working code with a single command or mention
* **Project-aware**: Claude follows your `CLAUDE.md` guidelines and existing code patterns
* **Simple setup**: Add one job to `.gitlab-ci.yml` and a masked CI/CD variable
* **Enterprise-ready**: Choose Claude API, Amazon Bedrock, or Google Cloud's Agent Platform to meet data residency and procurement needs
* **Secure by default**: Runs in your GitLab runners with your branch protection and approvals

## How it works

Claude Code uses GitLab CI/CD to run AI tasks in isolated jobs and commit results back via MRs:

1. **Event-driven orchestration**: GitLab listens for your chosen triggers (for example, a comment that mentions `@claude` in an issue, MR, or review thread). The job collects context from the thread and repository, builds prompts from that input, and runs Claude Code.

2. **Provider abstraction**: Use the provider that fits your environment:
   * Claude API (SaaS)
   * Amazon Bedrock (IAM-based access, cross-region options)
   * Google Cloud's Agent Platform (GCP-native, Workload Identity Federation)

Pick regional endpoints to reduce latency and meet data-sovereignty requirements while using existing cloud agreements.

## What can Claude do?

In a GitLab pipeline, Claude Code can:

* Create and update MRs from issue descriptions or comments
* Analyze performance regressions and propose optimizations
* Implement features directly in a branch, then open an MR
* Fix bugs and regressions identified by tests or comments
* Respond to follow-up comments to iterate on requested changes

## Setup

### Quick setup

The fastest way to get started is to add a minimal job to your `.gitlab-ci.yml` and set your API key as a masked variable.

1. **Add a masked CI/CD variable**
   * Go to **Settings** → **CI/CD** → **Variables**
   * Add `ANTHROPIC_API_KEY` (masked, protected as needed)

2. **Add a Claude job to `.gitlab-ci.yml`**

```yaml theme={null}
stages:
  - ai

claude:
  stage: ai
  image: node:24-alpine3.21
  # Adjust rules to fit how you want to trigger the job:
  # - manual runs
  # - merge request events
  # - web/API triggers when a comment contains '@claude'
  rules:
    - if: '$CI_PIPELINE_SOURCE == "web"'
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'
  variables:
    GIT_STRATEGY: fetch
  before_script:
    - apk update
    - apk add --no-cache git curl bash
    - curl -fsSL https://claude.ai/install.sh | bash
    # The installer places claude in ~/.local/bin, which isn't on PATH in this image
    - export PATH="$HOME/.local/bin:$PATH"
  script:
    # Optional: start a GitLab MCP server if your setup provides one
    - /bin/gitlab-mcp-server || true
    # Use AI_FLOW_* variables when invoking via web/API triggers with context payloads
    - echo "$AI_FLOW_INPUT for $AI_FLOW_CONTEXT on $AI_FLOW_EVENT"
    - >
      claude
      -p "Task: ${AI_FLOW_INPUT:-'Review this MR and implement the requested changes'}"
      --permission-mode acceptEdits
      --allowedTools "Bash Read Edit Write mcp__gitlab"
      --debug
```

After adding the job and your `ANTHROPIC_API_KEY` variable, test by running the job manually from **CI/CD** → **Pipelines**, or trigger it from an MR to let Claude propose updates in a branch and open an MR if needed.

> [!NOTE]
>
> To run on Amazon Bedrock or Google Cloud's Agent Platform instead of the Claude API, see the Using with Amazon Bedrock and Google Cloud section below for authentication and environment setup.

### Manual setup (recommended for production)

If you prefer a more controlled setup or need enterprise providers:

1. **Configure provider access**:
   * **Claude API**: Create and store `ANTHROPIC_API_KEY` as a masked CI/CD variable
   * **Amazon Bedrock**: **Configure GitLab** → **AWS OIDC** and create an IAM role for Amazon Bedrock
   * **Google Cloud's Agent Platform**: **Configure Workload Identity Federation for GitLab** → **GCP**

2. **Add project credentials for GitLab API operations**:
   * Use `CI_JOB_TOKEN` by default, or create a Project Access Token with `api` scope
   * Store as `GITLAB_ACCESS_TOKEN` (masked) if using a PAT

3. **Add the Claude job to `.gitlab-ci.yml`**: use the Quick setup job for the Claude API, or a provider job from Configuration examples

4. **(Optional) Enable mention-driven triggers**:
   * Add a project webhook for "Comments (notes)" to your event listener (if you use one)
   * Have the listener call the pipeline trigger API with variables like `AI_FLOW_INPUT` and `AI_FLOW_CONTEXT` when a comment contains `@claude`

## Example use cases

### Turn issues into MRs

In an issue comment:

```text wrap theme={null}
@claude implement this feature based on the issue description
```

Claude analyzes the issue and codebase, writes changes in a branch, and opens an MR for review.

### Get implementation help

In an MR discussion:

```text wrap theme={null}
@claude suggest a concrete approach to cache the results of this API call
```

Claude proposes changes, adds code with appropriate caching, and updates the MR.

### Fix bugs quickly

In an issue or MR comment:

```text wrap theme={null}
@claude fix the TypeError in the user dashboard component
```

Claude locates the bug, implements a fix, and updates the branch or opens a new MR.

## Using with Amazon Bedrock and Google Cloud

For enterprise environments, you can run Claude Code entirely on your cloud infrastructure with the same developer experience.

> [tab] Amazon Bedrock
>
> ### Prerequisites
>
> Before setting up Claude Code with Amazon Bedrock, you need:
>
> 1. An AWS account with Amazon Bedrock access to the desired Claude models
> 2. GitLab configured as an OIDC identity provider in AWS IAM
> 3. An IAM role with Amazon Bedrock permissions and a trust policy restricted to your GitLab project/refs
> 4. GitLab CI/CD variables for role assumption:
>    * `AWS_ROLE_TO_ASSUME` (role ARN)
>    * `AWS_REGION` (Amazon Bedrock region)
>
> ### Setup instructions
>
> Configure AWS to allow GitLab CI jobs to assume an IAM role via OIDC (no static keys).
>
> **Required setup:**
>
> 1. Enable Amazon Bedrock and request access to your target Claude models
> 2. Create an IAM OIDC provider for GitLab if not already present
> 3. Create an IAM role trusted by the GitLab OIDC provider, restricted to your project and protected refs
> 4. Attach least-privilege permissions for Amazon Bedrock invoke APIs
>
> Use the Amazon Bedrock job example (section: Configuration examples) to exchange the job's OIDC token for temporary AWS credentials at runtime.

> [tab] Google Cloud's Agent Platform
>
> ### Prerequisites
>
> Before setting up Claude Code with Google Cloud's Agent Platform, you need:
>
> 1. A Google Cloud project with:
>    * Google Cloud's Agent Platform API enabled
>    * Workload Identity Federation configured to trust GitLab OIDC
> 2. A dedicated service account with only the required Google Cloud's Agent Platform roles
> 3. GitLab CI/CD variables:
>    * `GCP_WORKLOAD_IDENTITY_PROVIDER` (provider resource name without the `//iam.googleapis.com/` prefix, such as `projects/123456789/locations/global/workloadIdentityPools/my-pool/providers/my-provider`)
>    * `GCP_SERVICE_ACCOUNT` (service account email)
>    * `GCP_PROJECT_ID` (Google Cloud project ID)
>
> ### Setup instructions
>
> Configure Google Cloud to allow GitLab CI jobs to impersonate a service account via Workload Identity Federation.
>
> **Required setup:**
>
> 1. Enable IAM Credentials API, STS API, and Google Cloud's Agent Platform API
> 2. Create a Workload Identity Pool and provider for GitLab OIDC
> 3. Create a dedicated service account with Google Cloud's Agent Platform roles
> 4. Grant the WIF principal permission to impersonate the service account
>
> Use the Agent Platform job example (section: Configuration examples) to authenticate without storing keys.

## Configuration examples

Below are ready-to-use snippets you can adapt to your pipeline.

### Amazon Bedrock job example (OIDC)

**Prerequisites:**

* Amazon Bedrock enabled with access to your chosen Claude model(s)
* GitLab OIDC configured in AWS with a role that trusts your GitLab project and refs
* IAM role with Amazon Bedrock permissions (least privilege recommended)

**Required CI/CD variables:**

* `AWS_ROLE_TO_ASSUME`: ARN of the IAM role for Amazon Bedrock access
* `AWS_REGION`: Amazon Bedrock region (for example, `us-west-2`)

GitLab mints the job's OIDC token from the `id_tokens:` block and exposes it as `GITLAB_OIDC_TOKEN`. Set `aud` to the audience value you configured on the IAM OIDC identity provider in AWS, for example your GitLab instance URL.

```yaml theme={null}
stages:
  - ai

claude-bedrock:
  stage: ai
  image: node:24-alpine3.21
  rules:
    - if: '$CI_PIPELINE_SOURCE == "web"'
  id_tokens:
    GITLAB_OIDC_TOKEN:
      aud: https://gitlab.example.com
  before_script:
    - apk add --no-cache bash curl jq git aws-cli
    - curl -fsSL https://claude.ai/install.sh | bash
    # The installer places claude in ~/.local/bin, which isn't on PATH in this image
    - export PATH="$HOME/.local/bin:$PATH"
    # Exchange the job's OIDC token for AWS credentials
    - export AWS_WEB_IDENTITY_TOKEN_FILE="/tmp/oidc_token"
    - printf "%s" "$GITLAB_OIDC_TOKEN" > "$AWS_WEB_IDENTITY_TOKEN_FILE"
    - >
      aws sts assume-role-with-web-identity
      --role-arn "$AWS_ROLE_TO_ASSUME"
      --role-session-name "gitlab-claude-$(date +%s)"
      --web-identity-token "file://$AWS_WEB_IDENTITY_TOKEN_FILE"
      --duration-seconds 3600 > /tmp/aws_creds.json
    - export AWS_ACCESS_KEY_ID="$(jq -r .Credentials.AccessKeyId /tmp/aws_creds.json)"
    - export AWS_SECRET_ACCESS_KEY="$(jq -r .Credentials.SecretAccessKey /tmp/aws_creds.json)"
    - export AWS_SESSION_TOKEN="$(jq -r .Credentials.SessionToken /tmp/aws_creds.json)"
  script:
    - /bin/gitlab-mcp-server || true
    - >
      claude
      -p "Task: ${AI_FLOW_INPUT:-'Implement the requested changes and open an MR'}"
      --permission-mode acceptEdits
      --allowedTools "Bash Read Edit Write mcp__gitlab"
      --debug
  variables:
    AWS_REGION: "us-west-2"
    CLAUDE_CODE_USE_BEDROCK: "1"
```

> [!NOTE]
>
> Model IDs for Amazon Bedrock include region-specific prefixes (for example, `us.anthropic.claude-sonnet-4-6`). Pass the desired model via your job configuration or prompt if your workflow supports it.

### Agent Platform job example (Workload Identity Federation)

**Prerequisites:**

* Google Cloud's Agent Platform API enabled in your GCP project
* Workload Identity Federation configured to trust GitLab OIDC
* A service account with Google Cloud's Agent Platform permissions

**Required CI/CD variables:**

* `GCP_WORKLOAD_IDENTITY_PROVIDER`: provider resource name without the `//iam.googleapis.com/` prefix, such as `projects/123456789/locations/global/workloadIdentityPools/my-pool/providers/my-provider`
* `GCP_SERVICE_ACCOUNT`: service account email
* `GCP_PROJECT_ID`: Google Cloud project ID
* `CLOUD_ML_REGION`: Google Cloud's Agent Platform region (for example, `us-east5`)

GitLab mints the job's OIDC token from the `id_tokens:` block and exposes it as `GITLAB_OIDC_TOKEN`. Set `aud` to the audience value you configured on the Workload Identity Pool provider, for example your GitLab instance URL. The job writes the token to a file, and the credential configuration's `credential_source` entry tells Google's auth libraries to read it from there. Setting `GOOGLE_APPLICATION_CREDENTIALS` to the credential configuration file makes it available to Claude Code through [Application Default Credentials](/docs/en/google-vertex-ai).

```yaml theme={null}
stages:
  - ai

claude-vertex:
  stage: ai
  image: gcr.io/google.com/cloudsdktool/google-cloud-cli:slim
  rules:
    - if: '$CI_PIPELINE_SOURCE == "web"'
  id_tokens:
    GITLAB_OIDC_TOKEN:
      aud: https://gitlab.example.com
  before_script:
    - apt-get update && apt-get install -y git && apt-get clean
    - curl -fsSL https://claude.ai/install.sh | bash
    # The installer places claude in ~/.local/bin, which isn't on PATH in this image
    - export PATH="$HOME/.local/bin:$PATH"
    # Write the job's OIDC token where credential_source expects it
    - printf "%s" "$GITLAB_OIDC_TOKEN" > /tmp/oidc_token
    # Write the WIF credential configuration to a file (no downloaded keys)
    - |
      cat > /tmp/cred.json <<EOF
      {
        "type": "external_account",
        "audience": "//iam.googleapis.com/${GCP_WORKLOAD_IDENTITY_PROVIDER}",
        "subject_token_type": "urn:ietf:params:oauth:token-type:jwt",
        "token_url": "https://sts.googleapis.com/v1/token",
        "credential_source": {
          "file": "/tmp/oidc_token"
        },
        "service_account_impersonation_url": "https://iamcredentials.googleapis.com/v1/projects/-/serviceAccounts/${GCP_SERVICE_ACCOUNT}:generateAccessToken"
      }
      EOF
    # Expose the credentials to Claude Code via Application Default Credentials
    - export GOOGLE_APPLICATION_CREDENTIALS=/tmp/cred.json
    # Authenticate the gcloud CLI with the same credential configuration
    - gcloud auth login --cred-file=/tmp/cred.json
    - gcloud config set project "$GCP_PROJECT_ID"
  script:
    - /bin/gitlab-mcp-server || true
    - >
      CLOUD_ML_REGION="${CLOUD_ML_REGION:-us-east5}"
      claude
      -p "Task: ${AI_FLOW_INPUT:-'Review and update code as requested'}"
      --permission-mode acceptEdits
      --allowedTools "Bash Read Edit Write mcp__gitlab"
      --debug
  variables:
    CLOUD_ML_REGION: "us-east5"
    CLAUDE_CODE_USE_VERTEX: "1"
    ANTHROPIC_VERTEX_PROJECT_ID: "$GCP_PROJECT_ID"
```

> [!NOTE]
>
> With Workload Identity Federation, you do not need to store service account keys. Use repository-specific trust conditions and least-privilege service accounts.

## Best practices

### CLAUDE.md configuration

Create a `CLAUDE.md` file at the repository root to define coding standards, review criteria, and project-specific rules. Claude reads this file during runs and follows your conventions when proposing changes.

### Security considerations

**Never commit API keys or cloud credentials to your repository**. Always use GitLab CI/CD variables:

* Add `ANTHROPIC_API_KEY` as a masked variable (and protect it if needed)
* Use provider-specific OIDC where possible (no long-lived keys)
* Limit job permissions and network egress
* Review Claude's MRs like any other contributor

### Optimizing performance

* Keep `CLAUDE.md` focused and concise
* Provide clear issue/MR descriptions to reduce iterations
* Cache npm and package installs in runners where possible

### CI costs

When using Claude Code with GitLab CI/CD, be aware of associated costs:

* **GitLab Runner time**:
  * Claude runs on your GitLab runners and consumes compute minutes
  * See your GitLab plan's runner billing for details

* **API costs**:
  * Each Claude interaction consumes tokens based on prompt and response size
  * Token usage varies by task complexity and codebase size
  * See [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing) for details

* **Cost optimization tips**:
  * Use specific `@claude` commands to reduce unnecessary turns
  * Set appropriate `--max-turns` and job `timeout` values
  * Limit concurrency to control parallel runs

## Troubleshooting

### Claude not responding to @claude commands

* Verify your pipeline is being triggered (manually, MR event, or via a note event listener/webhook)
* Ensure your `ANTHROPIC_API_KEY` or cloud provider variables are present
* Check that the comment contains `@claude` (not `/claude`) and that your mention trigger is configured

### Job can't write comments or open MRs

* Ensure `CI_JOB_TOKEN` has sufficient permissions for the project, or use a Project Access Token with `api` scope
* Check the `mcp__gitlab` tool is enabled in `--allowedTools`
* Confirm the job runs in the context of the MR or has enough context via `AI_FLOW_*` variables

### Authentication errors

* **For Claude API**: Confirm `ANTHROPIC_API_KEY` is valid and unexpired
* **For Amazon Bedrock or Google Cloud's Agent Platform**: Verify OIDC/WIF configuration, role impersonation, and secret names; confirm region and model availability

## Advanced configuration

### Common parameters and variables

Control Claude Code runs in your jobs with these CLI flags, GitLab keywords, and variables:

* `-p`: provide instructions inline, for example `claude -p "Review this MR"`
* `--max-turns`: limit the number of back-and-forth iterations
* `timeout`: limit total job execution time with GitLab's job-level `timeout` keyword, for example `timeout: 30m`
* `ANTHROPIC_API_KEY`: required for the Claude API (not used for Amazon Bedrock or Google Cloud's Agent Platform)
* Provider-specific environment: `AWS_REGION`, project/region vars for Google Cloud's Agent Platform

> [!NOTE]
>
> Exact flags and parameters may vary by version of `@anthropic-ai/claude-code`. Run `claude --help` in your job to see supported options.

### Customizing Claude's behavior

You can guide Claude in two primary ways:

1. **CLAUDE.md**: Define coding standards, security requirements, and project conventions. Claude reads this during runs and follows your rules.
2. **Custom prompts**: Pass task-specific instructions via `-p` in the job. Use different prompts for different jobs (for example, review, implement, refactor).
