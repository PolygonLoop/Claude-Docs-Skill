# Configuration > Environments

The pages in docs/code-configuration-environments.md. Each line: lines | offset | chars | title: what it covers.

- 1,1045 | 0 | 76586 | Configure cloud environments: Configure cloud environments for Claude Code cloud sessions: network access levels, environment variables, setup scripts, and environment caching.
- 1048,1213 | 76588 | 21613 | Self-hosted environments: Run Claude Code cloud sessions on infrastructure you control: set up a self-hosted environment, deploy runners, and route sessions to your own...
- 1216,1378 | 98203 | 15629 | Self-hosted environments quickstart: Set up your first self-hosted environment: install Claude Code, create the environment, start a runner, and route a session to it.
- 1381,2630 | 113834 | 138085 | Deploy self-hosted environments to production: Run self-hosted runners in production: security hardening, network egress control, git credentials, Kubernetes and Compose recipes, and...
- 2633,3617 | 251921 | 104365 | Customize sessions in self-hosted environments: Customize self-hosted environment sessions with wrapper scripts for per-session credentials, lifecycle hooks, and on-demand runner spawning.
- 3620,3868 | 356288 | 15599 | Test self-hosted environments end to end: Verify a self-hosted runner image from CI: dispatch a session with the CLI, read Claude's replies through a Stop hook, and script the full loop.
- 3871,4365 | 371889 | 67298 | Self-hosted environments reference: Reference for the self-hosted runner and orchestrator: CLI flags, environment variables, and Prometheus metrics.
- 4368,4619 | 439189 | 18241 | Verify session identity in self-hosted environments: Verify the CLAUDE_CODE_SESSION_ACCESS_TOKEN JWT so services on your network can trust requests from sessions in your self-hosted environment.
- 4622,4722 | 457432 | 13665 | Self-hosted Agent Proxy: Understand the self-hosted Agent Proxy for self-hosted sessions: how requests flow through it, where credentials come from, and its main limits.
- 4725,5851 | 471099 | 72901 | Set up the self-hosted Agent Proxy: Set up a self-hosted Agent Proxy on a Linux VM, place its key, and point your self-hosted runners at it.
- 5854,6312 | 544002 | 33570 | Deploy the self-hosted Agent Proxy to production: Check how runners register through the self-hosted Agent Proxy, plan for open paths and GitHub limits, and run the proxy in a Kubernetes pod.
- 6315,6825 | 577574 | 41956 | Credentials for the self-hosted Agent Proxy: Keep credential values on the self-hosted Agent Proxy's side with secret references, and give the proxy its own AWS or Google Cloud identity.
- 6828,7005 | 619532 | 16633 | Request hooks and redaction for the self-hosted Agent Proxy: Write a request hook for the self-hosted Agent Proxy, redact header and query values in the proxy's checks, or strip headers from requests.
- 7008,7160 | 636167 | 19355 | What the self-hosted Agent Proxy sends to Anthropic: See what a self-hosted Agent Proxy sends to Anthropic: request checks, API calls, and relayed GitHub traffic, and how to keep values out.
- 7163,7512 | 655524 | 33043 | Update and troubleshoot the self-hosted Agent Proxy: Update or roll back the self-hosted Agent Proxy, respond to a leaked key or exposed machine, and look up the errors the proxy shows.
- 7515,7690 | 688569 | 20874 | Self-hosted Agent Proxy reference: Reference for the self-hosted Agent Proxy: settings, files, service setup, ports, and network.
