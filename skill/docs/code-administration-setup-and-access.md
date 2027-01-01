Source: https://code.claude.com/docs/en/setup

# Advanced setup

> System requirements, platform-specific installation, version management, and uninstallation for Claude Code.

This page covers system requirements, platform-specific installation details, updates, and uninstallation. For a guided walkthrough of your first session, see the [quickstart](/docs/en/quickstart). If you've never used a terminal before, see the [terminal guide](/docs/en/terminal-guide).

## System requirements

Claude Code runs on the following platforms and configurations:

* **Operating system**:
  * macOS 13.0+
  * Windows 10 1809+ or Windows Server 2019+
  * Ubuntu 20.04+
  * Debian 10+
  * Alpine Linux 3.19+
* **Hardware**: 4 GB+ RAM, x64 or ARM64 processor
* **Network**: internet connection required. See [network configuration](/docs/en/network-config).
* **Shell**: Bash, Zsh, PowerShell, or CMD.
* **Location**: [Anthropic supported countries](https://www.anthropic.com/supported-countries)

### Additional dependencies

* **ripgrep**: usually included with Claude Code. If search fails, see [search troubleshooting](/docs/en/troubleshooting).
* **Git**: optional. If git is installed, [`claude plugin eval`](/docs/en/plugin-evals) requires 2.31 or later. [Uploads of a local repository to a cloud session](/docs/en/claude-code-on-the-web) from macOS, Linux, or WSL need git 2.31 or later. Run `git --version` to see your version.

## Install Claude Code

> [!TIP]
>
> Prefer a graphical interface? The [Desktop app](/docs/en/desktop-quickstart) lets you use Claude Code without the terminal. Download it for [macOS](https://claude.ai/claude-code/desktop-download?platform=mac), [Windows](https://claude.ai/claude-code/desktop-download?platform=win), or [Linux](/docs/en/desktop-linux).

To install Claude Code, open a terminal and run the command for your system. If you haven't used a terminal before, the [terminal guide](/docs/en/terminal-guide) shows how to open one and paste the command.

> [tab] Native Install (Recommended)
>
> **macOS, Linux, WSL:**
>
> ```bash theme={null}
> curl -fsSL https://claude.ai/install.sh | bash
> ```
>
> On Windows, your prompt shows `PS C:\` when you're in PowerShell and `C:\` without the `PS` when you're in CMD.
>
> **Windows PowerShell:**
>
> ```powershell theme={null}
> irm https://claude.ai/install.ps1 | iex
> ```
>
> **Windows CMD:**
>
> ```batch theme={null}
> curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd && del install.cmd
> ```
>
> The install command shows no progress while it downloads Claude Code. When the installer finishes, open a new terminal window and run `claude --version`. A working installation prints a version number. If your shell says `claude` isn't found or isn't recognized, the install directory isn't on your PATH yet: see [Fix your PATH](/docs/en/troubleshoot-install).
>
> If you see `The token '&&' is not a valid statement separator`, you're in PowerShell, not CMD. If you see `'irm' is not recognized as an internal or external command`, you're in CMD, not PowerShell.
>
> If the install command fails with `syntax error near unexpected token '<'`, a `403`, or any other error, see [Troubleshoot installation](/docs/en/troubleshoot-install) to match the error to a fix and for alternative install methods.
>
> [Git for Windows](https://git-scm.com/downloads/win) is recommended on native Windows so Claude Code can use the Bash tool. If Git for Windows is not installed, Claude Code uses PowerShell as the shell tool instead. WSL setups do not need Git for Windows.
>
> > [!NOTE]
> >
> > Native installations automatically update in the background to keep you on the latest version.

> [tab] Homebrew
>
> ```bash theme={null}
> brew install --cask claude-code
> ```
>
> Homebrew offers two casks. `claude-code` tracks the stable release channel, which is typically about a week behind and skips releases with major regressions. `claude-code@latest` tracks the latest channel and receives new versions as soon as they ship.
>
> > [!NOTE]
> >
> > Homebrew installations do not auto-update. Run `brew upgrade claude-code` or `brew upgrade claude-code@latest`, depending on which cask you installed, to get the latest features and security fixes.

> [tab] WinGet
>
> ```powershell theme={null}
> winget install Anthropic.ClaudeCode
> ```
>
> > [!NOTE]
> >
> > WinGet installations do not auto-update. Run `winget upgrade Anthropic.ClaudeCode` periodically to get the latest features and security fixes.

You can also install with [apt, dnf, or apk](/docs/en/setup) on Debian, Fedora, RHEL, and Alpine.

After installation completes, open a terminal in the project you want to work in and start Claude Code:

```bash theme={null}
claude
```

Claude Code opens an interactive session in your terminal.

If you encounter any issues during installation, see [Troubleshoot installation and login](/docs/en/troubleshoot-install).

### Set up on Windows

You can run Claude Code natively on Windows or inside WSL. Pick based on where your projects are located and which features you need:

| Option | Requires | [Sandboxing](/docs/en/sandboxing) | When to use |
| - | - | - | - |
| Native Windows (section: Install on native Windows) | None; [Git for Windows](https://git-scm.com/downloads/win) is optional | Not supported | Windows-native projects and tools |
| WSL 2 (section: Install in WSL) | WSL 2 enabled | Supported | Linux toolchains or sandboxed command execution |
| WSL 1 (section: Install in WSL) | WSL 1 enabled | Not supported | If WSL 2 is unavailable |

#### Install on native Windows

Run the install command (section: Install Claude Code) from PowerShell or CMD. You do not need to run as Administrator. Installing [Git for Windows](https://git-scm.com/downloads/win) is optional. It provides Git Bash, which the [Bash tool](/docs/en/tools-reference) and the [Monitor tool](/docs/en/tools-reference) need.

Whether you install from PowerShell or CMD only affects which install command you run. Your prompt shows `PS C:\Users\YourName>` in PowerShell and `C:\Users\YourName>` without the `PS` in CMD. If you're new to the terminal, the [terminal guide](/docs/en/terminal-guide) walks through each step.

After installation, launch `claude` from any terminal.

* **Without Git for Windows**, Claude Code runs shell commands via the [PowerShell tool](/docs/en/tools-reference).
* **With Git for Windows**, Claude Code uses Git Bash for the [Bash tool](/docs/en/tools-reference). If Claude Code can't find Git Bash, set the path in your [settings.json file](/docs/en/settings):

  ```json theme={null}
  {
    "env": {
      "CLAUDE_CODE_GIT_BASH_PATH": "C:\\Program Files\\Git\\bin\\bash.exe"
    }
  }
  ```

When Git for Windows is installed, the PowerShell tool is available alongside Bash: on by default for claude.ai and Console accounts, and enabled with `CLAUDE_CODE_USE_POWERSHELL_TOOL=1` in Amazon Bedrock, Google Cloud's Agent Platform, and Microsoft Foundry sessions. Set it to `0` to turn the tool off. See [PowerShell tool](/docs/en/tools-reference) for setup and limitations.

#### Install in WSL

Open your WSL distribution and run the Linux installer from the install instructions (section: Install Claude Code). You install and launch `claude` inside the WSL terminal, not from PowerShell or CMD.

### Alpine Linux and musl-based distributions

On Alpine and other musl-based distributions, the install command (section: Install Claude Code) requires `bash` and `curl`, and Claude Code itself requires `bash` or `zsh`. Alpine doesn't include `bash` or `curl` by default, so the documented install command fails with a `not found` error until you install them.

This example installs the required packages on Alpine:

```bash theme={null}
apk add bash curl
```

## Verify your installation

After installing, confirm Claude Code is working:

```bash theme={null}
claude --version
```

A working installation prints a version number such as `2.1.211 (Claude Code)`.

If this fails with `command not found` or another error, see [Troubleshoot installation and login](/docs/en/troubleshoot-install).

For a more detailed check of your installation and configuration, run [`claude doctor`](/docs/en/troubleshooting):

```bash theme={null}
claude doctor
```

`claude doctor` prints read-only installation and settings diagnostics without starting a session, including install health, settings-file validation errors, and any warnings with suggested fixes.

## Authenticate

Claude Code requires a Pro, Max, Ultra, Team, Enterprise, or Console account. The free claude.ai plan does not include Claude Code access. You can also use Claude Code with a third-party API provider like [Amazon Bedrock](/docs/en/amazon-bedrock), [Google Cloud's Agent Platform](/docs/en/google-vertex-ai), or [Microsoft Foundry](/docs/en/microsoft-foundry).

After installing, log in by running `claude` and following the browser prompts. If you've set the `ANTHROPIC_API_KEY` environment variable and you approve the key when Claude Code asks whether to use it, Claude Code skips the login prompt. See [Authentication](/docs/en/authentication) for all account types and team setup options.

## Update Claude Code

Native installations automatically update in the background. You can configure the release channel (section: Configure release channel) to control whether you receive updates immediately or on a delayed stable schedule, or disable auto-updates entirely. Homebrew, WinGet, and Linux package manager (section: Install with Linux package managers) installations require manual updates by default.

### Auto-updates

Claude Code checks for updates on startup and periodically while running. Updates download and install in the background, then take effect the next time you start Claude Code.

Run `claude doctor` in your shell to see the result of the last update attempt Claude Code recorded. On a native installation, if it reports a failed attempt, see [`Auto-update failed` in the session footer](/docs/en/troubleshoot-install) for what to do next.

If an npm global install can't auto-update because the npm global directory isn't writable, Claude Code shows a one-time notice at startup, and `claude doctor` lists the available fixes. See [permission errors during installation](/docs/en/troubleshoot-install) for details.

> [!NOTE]
>
> Homebrew, WinGet, apt, dnf, and apk installations do not auto-update by default; see below to opt in for Homebrew and WinGet. To upgrade Homebrew manually, run `brew upgrade claude-code` or `brew upgrade claude-code@latest`, depending on which cask you installed. For WinGet, run `winget upgrade Anthropic.ClaudeCode`. For Linux package managers, see the upgrade commands in Install with Linux package managers.
>
> To have Claude Code run the upgrade command for you on Homebrew or WinGet, set [`CLAUDE_CODE_PACKAGE_MANAGER_AUTO_UPDATE`](/docs/en/env-vars) to `1`. Claude Code then runs the upgrade in the background when a new version is available and shows a restart prompt on success. The upgrade targets only the Claude Code package and does not affect other software you have installed.
>
> On WinGet the upgrade may fail while Claude Code is running because Windows locks the executable. In that case Claude Code shows the manual command instead. apt, dnf, and apk continue to require a manual upgrade because those commands need elevated privileges.
>
> **Known issue:** Claude Code may notify you of updates before the new version is available in these package managers. If an upgrade fails, wait and try again later.
>
> Homebrew keeps old versions on disk after upgrades. Run `brew cleanup` periodically to reclaim disk space.

#### Custom launchers

On macOS and Linux, the native installer manages the launcher at `~/.local/bin/claude` as a symlink into `~/.local/share/claude/versions/`. If you replace it with your own script, your script stays in place through auto-update and `claude update`. New versions still install under `versions/`, but you keep running whichever version your launcher starts.

With a custom launcher, Claude Code also keeps every installed version on disk because it can't tell which version the launcher needs. `claude doctor` reports that the launcher `was not created by the native installer`.

#### Restore the managed launcher

To let Claude Code manage `~/.local/bin/claude` again, replace your custom launcher with a symlink to an installed version:

1. If you want to keep your launcher, copy `~/.local/bin/claude` to another folder. Step 3 overwrites it.

2. In your shell, list the installed versions:

   ```bash theme={null}
   ls ~/.local/share/claude/versions/
   ```

3. Create the symlink. For `VERSION`, use a version number from the list.

   ```bash theme={null}
   ln -sfn ~/.local/share/claude/versions/VERSION ~/.local/bin/claude
   ```

4. Run `claude doctor` and check that the launcher warning is gone.

### Configure release channel

Control which release channel Claude Code follows for auto-updates and `claude update` with the `autoUpdatesChannel` setting:

* `"latest"`, the default: receive new features as soon as they're released
* `"stable"`: use a version that is typically about one week old, skipping releases with major regressions

Configure this via `/config` → **Auto-update channel**, or add it to your [settings.json file](/docs/en/settings):

```json theme={null}
{
  "autoUpdatesChannel": "stable"
}
```

If you choose the stable channel, a native installation can move down to a version that's older than yours. To avoid the downgrade, also pin a minimum version.

A newly launched model can require a Claude Code version newer than the stable channel serves. To run the model now, move to the latest channel.

For enterprise deployments, you can enforce a consistent release channel across your organization using [managed settings](/docs/en/managed-settings).

Homebrew installations choose a channel by cask name instead of this setting: `claude-code` tracks stable and `claude-code@latest` tracks latest.

Installations from the apt, dnf, and apk repositories choose a channel by repository instead of this setting. To switch one, follow Install with Linux package managers.

### Pin a minimum version

To move a native installation to the `"stable"` release channel (section: Configure release channel) without a downgrade, set [`minimumVersion`](/docs/en/settings-reference) to the version you're running. Background auto-updates and `claude update` refuse to install any version below the minimum.

Set the minimum in `/config` to have Claude Code fill in your current version, or in your settings file to type the number yourself:

* **In `/config`**: switch **Auto-update channel** to stable, then select the option to stay on your current version. If you switch back to latest in `/config`, Claude Code clears the minimum.
* **In your [settings file](/docs/en/settings)**: run `claude --version` in your shell, and set `minimumVersion` to the number at the start of the output. In the same edit, set `autoUpdatesChannel` to `"stable"`.

This `~/.claude/settings.json` switches an installation on version 2.1.323 to stable:

```json theme={null}
{
  "autoUpdatesChannel": "stable",
  "minimumVersion": "2.1.323"
}
```

The installation stays on 2.1.323 until the stable channel serves a newer version.

#### Set version limits for your organization

In [managed settings](/docs/en/managed-settings), `minimumVersion` enforces an organization-wide minimum that user and project settings can't override.

The `minimumVersion` pin only constrains updates. To make Claude Code refuse to start outside a version range, use the managed settings `requiredMinimumVersion` and `requiredMaximumVersion` instead. See [`requiredMinimumVersion`](/docs/en/settings-reference) and [`requiredMaximumVersion`](/docs/en/settings-reference).

### Disable auto-updates

Set `DISABLE_AUTOUPDATER` to `"1"` in the `env` key of your [`settings.json`](/docs/en/settings-reference) file:

```json theme={null}
{
  "env": {
    "DISABLE_AUTOUPDATER": "1"
  }
}
```

On a native or npm installation, confirm the change took effect by running `claude doctor` and checking that the `Auto-updates` line shows `disabled (set by env: DISABLE_AUTOUPDATER)` instead of `enabled`.

`DISABLE_AUTOUPDATER` only stops the background check; `claude update` and `claude install` still work. To block all update paths, including manual updates, set [`DISABLE_UPDATES`](/docs/en/env-vars) instead. Use this when you distribute Claude Code through your own channels and need users to stay on the version you provide.

### Update manually

To apply an update immediately without waiting for the next background check, run:

```bash theme={null}
claude update
```

When an update installs, the command prints a line that ends with `to version <new version>`. If you're already on the newest version, it reports `Claude Code is up to date (<version>)`. Installs managed by Homebrew, WinGet, or apk report `Claude is up to date!` instead.

## Advanced installation options

These options are for installing a specific version, Linux package managers, npm, network storage, and verifying binary integrity.

### Install a specific version

The native installer accepts either a specific version number or a release channel (`latest` or `stable`). The channel you choose at install time becomes your default for auto-updates. See configure release channel for more information.

To install the latest version (default):

> [tab] macOS, Linux, WSL
>
> ```bash theme={null}
> curl -fsSL https://claude.ai/install.sh | bash
> ```

> [tab] Windows PowerShell
>
> ```powershell theme={null}
> irm https://claude.ai/install.ps1 | iex
> ```

> [tab] Windows CMD
>
> ```batch theme={null}
> curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd && del install.cmd
> ```

To install the stable version:

> [tab] macOS, Linux, WSL
>
> ```bash theme={null}
> curl -fsSL https://claude.ai/install.sh | bash -s stable
> ```

> [tab] Windows PowerShell
>
> ```powershell theme={null}
> & ([scriptblock]::Create((irm https://claude.ai/install.ps1))) stable
> ```

> [tab] Windows CMD
>
> ```batch theme={null}
> curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd stable && del install.cmd
> ```

To install a specific version number:

> [tab] macOS, Linux, WSL
>
> ```bash theme={null}
> curl -fsSL https://claude.ai/install.sh | bash -s 2.1.89
> ```

> [tab] Windows PowerShell
>
> ```powershell theme={null}
> & ([scriptblock]::Create((irm https://claude.ai/install.ps1))) 2.1.89
> ```

> [tab] Windows CMD
>
> ```batch theme={null}
> curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd 2.1.89 && del install.cmd
> ```

To confirm which version installed, run `claude --version`: the command prints the exact version you passed, such as `2.1.89 (Claude Code)`.

### Install with Linux package managers

Claude Code publishes signed apt, dnf, and apk repositories. Each repository offers two channels: `stable` serves a version that is typically about one week old, skipping releases with major regressions, and `latest` serves every release as soon as it ships. The commands below configure the `stable` channel, which fits most users; each tab also shows the `latest` repository URL. Package manager installations do not auto-update through Claude Code; updates arrive through your normal system upgrade workflow.

All repositories are signed with the Claude Code release signing key (section: Binary integrity and code signing). Before trusting the key, verify it as described in each tab.

> [tab] apt
>
> For Debian and Ubuntu. The install commands below download the signing key with `curl` and verify it with `gpg`, which fresh Debian and Ubuntu installations may not include. If either command reports `command not found`, install both first:
>
> ```bash theme={null}
> sudo apt install curl gnupg
> ```
>
> Download the signing key:
>
> ```bash theme={null}
> sudo install -d -m 0755 /etc/apt/keyrings
> sudo curl -fsSL https://downloads.claude.ai/keys/claude-code.asc \
>   -o /etc/apt/keyrings/claude-code.asc
> ```
>
> If this download fails, `apt update` later fails with `NO_PUBKEY BAA929FF1A7ECACE`. Confirm the key downloaded and belongs to Anthropic before continuing:
>
> ```bash theme={null}
> gpg --show-keys /etc/apt/keyrings/claude-code.asc
> ```
>
> The only fingerprint gpg prints should be `31DDDE24DDFAB679F42D7BD2BAA929FF1A7ECACE`. If gpg reports that the file can't be opened or contains no valid OpenPGP data, the download failed or returned the wrong content. Confirm your network can reach `downloads.claude.ai`, then rerun the download command.
>
> Register the repository on the `stable` channel and install:
>
> ```bash theme={null}
> echo "deb [signed-by=/etc/apt/keyrings/claude-code.asc] https://downloads.claude.ai/claude-code/apt/stable stable main" \
>   | sudo tee /etc/apt/sources.list.d/claude-code.list
> sudo apt update
> sudo apt install claude-code
> ```
>
> To use the `latest` channel instead, both the URL path and the suite name change. Use this `deb` line:
>
> ```bash theme={null}
> echo "deb [signed-by=/etc/apt/keyrings/claude-code.asc] https://downloads.claude.ai/claude-code/apt/latest latest main" \
>   | sudo tee /etc/apt/sources.list.d/claude-code.list
> ```
>
> To upgrade later, run `sudo apt update && sudo apt upgrade claude-code`.

> [tab] dnf
>
> For Fedora and RHEL. The following commands configure the `stable` channel:
>
> ```bash theme={null}
> sudo tee /etc/yum.repos.d/claude-code.repo <<'EOF'
> [claude-code]
> name=Claude Code
> baseurl=https://downloads.claude.ai/claude-code/rpm/stable
> enabled=1
> gpgcheck=1
> gpgkey=https://downloads.claude.ai/keys/claude-code.asc
> EOF
> sudo dnf install claude-code
> ```
>
> To use the `latest` channel instead, set `baseurl` to the `latest` repository:
>
> ```ini theme={null}
> baseurl=https://downloads.claude.ai/claude-code/rpm/latest
> ```
>
> dnf downloads the key on first install and prompts you to confirm the fingerprint. Verify it matches `31DD DE24 DDFA B679 F42D 7BD2 BAA9 29FF 1A7E CACE` before accepting.
>
> To upgrade later, run `sudo dnf upgrade claude-code`.

> [tab] apk
>
> For Alpine Linux. The following commands configure the `stable` channel:
>
> ```sh theme={null}
> wget -O /etc/apk/keys/claude-code.rsa.pub \
>   https://downloads.claude.ai/keys/claude-code.rsa.pub
> echo "https://downloads.claude.ai/claude-code/apk/stable" >> /etc/apk/repositories
> apk add bash claude-code
> ```
>
> To switch to the `latest` channel, remove the `stable` repository line and add the `latest` repository:
>
> ```sh theme={null}
> sed -i '\|downloads.claude.ai/claude-code/apk/stable|d' /etc/apk/repositories
> echo "https://downloads.claude.ai/claude-code/apk/latest" >> /etc/apk/repositories
> ```
>
> Verify the downloaded key with `sha256sum /etc/apk/keys/claude-code.rsa.pub`, which should report `395759c1f7449ef4cdef305a42e820f3c766d6090d142634ebdb049f113168b6`.
>
> To upgrade later, run `apk update && apk upgrade claude-code`.

### Install with npm

> [!NOTE]
>
> If `npm --version` prints a version starting with `12` in your shell, follow [Fix an npm 12 install](/docs/en/troubleshoot-install) instead. Don't install with `sudo`. Claude Code runs npm without `sudo` when it updates itself, so an install that needs `sudo` can't update automatically.

You can also install Claude Code as a global npm package. The npm package requires [Node.js 18 or later](https://nodejs.org/en/download). On an older Node.js version, npm by default prints an `EBADENGINE` warning and completes the install.

```bash theme={null}
npm install -g @anthropic-ai/claude-code@latest
```

The npm package installs the same native binary as the standalone installer. npm pulls the binary in through a per-platform optional dependency such as `@anthropic-ai/claude-code-darwin-arm64`, and a postinstall step links it into place. The installed `claude` binary does not itself invoke Node.

Supported npm install platforms are `darwin-arm64`, `darwin-x64`, `linux-x64`, `linux-arm64`, `linux-x64-musl`, `linux-arm64-musl`, `win32-x64`, and `win32-arm64`. Your package manager must allow optional dependencies. See [troubleshooting](/docs/en/troubleshoot-install) if the binary is missing after install.

To upgrade an npm installation, run `npm install -g @anthropic-ai/claude-code@latest`. Avoid `npm update -g`, which respects the semver range from the original install and may not move you to the newest release.

> [!WARNING]
>
> Do NOT use `sudo npm install -g` as this can lead to permission issues and security risks. If you encounter permission errors, see [troubleshooting permission errors](/docs/en/troubleshoot-install).

### Install on network storage

A running session reads parts of the Claude Code executable from disk as it works, not only at startup. If the file becomes unreadable mid-session, for example because it was truncated or deleted on network storage, the session crashes. On Linux, your shell reports this as a `Bus error`.

When home directories live on network storage, such as an NFS home mounted on several machines, lay out installs so that each session's executable stays readable until the session ends:

* **Install on local disk**: put the binary on each machine's local filesystem, for example with a Linux package manager (section: Install with Linux package managers) or your own deployment tooling. A per-user npm prefix and the native installer's default `~/.local/share/claude/versions/` directory both sit in the home directory.
* **Keep each version in its own directory**: upgrading an npm installation in place with `npm install -g` deletes the previous binary. On storage that several machines share, that removes the file that sessions on the other machines are still running. Install each new version next to the old ones and move users to it.
* **Delete an old version only when no machine can still be running it**: a machine can't see processes running on other machines, so checking for running processes before you delete isn't enough.
* **Turn off Claude Code's own updates**: set [`DISABLE_UPDATES`](/docs/en/env-vars) and install new versions with your own tooling. Otherwise an auto-update of an npm installation on one machine runs the same in-place upgrade and removes the binary that sessions on other machines are running. Setting `DISABLE_AUTOUPDATER` alone isn't enough, because users can still run `claude update` and `claude install`. See Disable auto-updates.

The native installer deletes old versions from `~/.local/share/claude/versions/` on its own, which matters when that directory is on shared storage. Besides the version the launcher points to and any version a session on the same machine is running, it keeps the two newest versions and can delete the rest.

A session on another machine that is running a deleted version loses its binary. With a custom launcher (section: Custom launchers), Claude Code keeps every installed version and leaves cleanup to you.

### Binary integrity and code signing

Each release publishes a `manifest.json` containing SHA256 checksums for every platform binary. The manifest is signed with an Anthropic GPG key, so verifying the signature on the manifest transitively verifies every binary it lists.

#### Verify the manifest signature

Steps 1-3 require a POSIX shell with `gpg` and `curl`. On Windows, run them in Git Bash or WSL. Step 4 includes a PowerShell option.

**1. Download and import the public key**

The release signing key is published at a fixed URL.

```bash theme={null}
curl -fsSL https://downloads.claude.ai/keys/claude-code.asc | gpg --import
```

Display the fingerprint of the imported key.

```bash theme={null}
gpg --fingerprint security@anthropic.com
```

Confirm the output includes this fingerprint:

```text theme={null}
31DD DE24 DDFA B679 F42D  7BD2 BAA9 29FF 1A7E CACE
```

**2. Download the manifest and signature**

Set `VERSION` to the release you want to verify.

```bash theme={null}
REPO=https://downloads.claude.ai/claude-code-releases
VERSION=2.1.89
curl -fsSLO "$REPO/$VERSION/manifest.json"
curl -fsSLO "$REPO/$VERSION/manifest.json.sig"
```

**3. Verify the signature**

Verify the detached signature against the manifest.

```bash theme={null}
gpg --with-fingerprint --verify manifest.json.sig manifest.json
```

A valid result reports `Good signature from "Anthropic Claude Code Release Signing <security@anthropic.com>"`. With default settings, `gpg` also prints `WARNING: This key is not certified with a trusted signature!` for a freshly imported key. This is expected. The `Good signature` line confirms the cryptographic check passed.

To check that Anthropic's key signed the manifest, compare the `Primary key fingerprint` line at the end of the output with the fingerprint this page lists in Step 1. If they match and the output shows no `BAD signature`, continue to Step 4. Otherwise, don't use this manifest.

**4. Check the binary against the manifest**

Compare the SHA256 checksum of the binary with the value listed under `platforms.<platform>.checksum` in `manifest.json`. The commands below assume a `claude` binary in the current directory. To verify an installed native binary instead, run the command against `~/.local/share/claude/versions/VERSION`, replacing VERSION with the release you set in Step 2.

> [tab] Linux
>
> ```bash theme={null}
> sha256sum claude
> ```

> [tab] macOS
>
> ```bash theme={null}
> shasum -a 256 claude
> ```

> [tab] Windows PowerShell
>
> ```powershell theme={null}
> (Get-FileHash claude.exe -Algorithm SHA256).Hash.ToLower()
> ```

> [!NOTE]
>
> Manifest signatures are available for releases from `2.1.89` onward. Earlier releases publish checksums in `manifest.json` without a detached signature.

#### Platform code signatures

In addition to the signed manifest, individual binaries carry platform-native code signatures where supported.

* **macOS**: signed by "Anthropic PBC" and notarized by Apple. Verify with `codesign --verify --verbose ./claude`.
* **Windows**: signed by "Anthropic, PBC". Verify with `Get-AuthenticodeSignature .\claude.exe`.
* **Linux**: binaries are not individually code-signed. If you download directly from the `claude-code-releases` bucket or use the native installer, verify integrity with the manifest signature above. If you install with apt, dnf, or apk (section: Install with Linux package managers), your package manager verifies signatures automatically using the repository signing key.

#### Allowlist Claude Code in macOS endpoint security software

If endpoint security software blocks Claude Code on macOS, allowlist it by its Team ID and signing identifier so your allowlist rule keeps matching after an update. The Claude Code CLI and the binary bundled in the [VS Code extension](/docs/en/vs-code) are both signed with these values:

* **Team ID**: `Q6L2SF6YDW`, which other Anthropic apps such as Claude Desktop also use
* **Signing identifier**: `com.anthropic.claude-code`

If your rule matches a file hash or an exact path, an update can break it. Each release has a new hash, and the native installer, Homebrew, and the VS Code extension put each version's binary at a new path.

## Uninstall Claude Code

To remove Claude Code, follow the instructions for your installation method. If `claude` still runs afterward, you likely have a second installation or a leftover shell alias from an older installer. See [Check for conflicting installations](/docs/en/troubleshoot-install) to find and remove it.

### Uninstall a native installation

Remove the Claude Code binary and version files:

> [tab] macOS, Linux, WSL
>
> ```bash theme={null}
> rm -f ~/.local/bin/claude
> rm -rf ~/.local/share/claude
> ```

> [tab] Windows PowerShell
>
> ```powershell theme={null}
> Remove-Item -Path "$env:USERPROFILE\.local\bin\claude.exe" -Force
> Remove-Item -Path "$env:USERPROFILE\.local\share\claude" -Recurse -Force
> ```

### Uninstall with Homebrew

Remove the Homebrew cask you installed. If you installed the stable cask:

```bash theme={null}
brew uninstall --cask claude-code
```

If you installed the latest cask:

```bash theme={null}
brew uninstall --cask claude-code@latest
```

### Uninstall with WinGet

Remove the WinGet package:

```powershell theme={null}
winget uninstall Anthropic.ClaudeCode
```

### Uninstall with apt, dnf, or apk

Remove the package and the repository configuration:

> [tab] apt
>
> ```bash theme={null}
> sudo apt remove claude-code
> sudo rm /etc/apt/sources.list.d/claude-code.list /etc/apt/keyrings/claude-code.asc
> ```

> [tab] dnf
>
> ```bash theme={null}
> sudo dnf remove claude-code
> sudo rm /etc/yum.repos.d/claude-code.repo
> ```

> [tab] apk
>
> ```sh theme={null}
> apk del claude-code
> sed -i '\|downloads.claude.ai/claude-code/apk|d' /etc/apk/repositories
> rm /etc/apk/keys/claude-code.rsa.pub
> ```

### Uninstall with npm

Remove the global npm package:

```bash theme={null}
npm uninstall -g @anthropic-ai/claude-code
```

### Remove configuration files

> [!WARNING]
>
> Removing configuration files will delete all your settings, allowed tools, MCP server configurations, and session history.

The VS Code extension, the JetBrains plugin, and the Desktop app also write to `~/.claude/`. If any of them is still installed, the directory is recreated the next time it runs. To remove Claude Code completely, uninstall the [VS Code extension](/docs/en/vs-code-settings), the JetBrains plugin, and the Desktop app before deleting these files.

To remove Claude Code settings and cached data:

> [tab] macOS, Linux, WSL
>
> ```bash theme={null}
> # Remove user settings and state
> rm -rf ~/.claude
> rm ~/.claude.json
>
> # Remove project-specific settings (run from your project directory)
> rm -rf .claude
> rm -f .mcp.json
> ```

> [tab] Windows PowerShell
>
> ```powershell theme={null}
> # Remove user settings and state
> Remove-Item -Path "$env:USERPROFILE\.claude" -Recurse -Force
> Remove-Item -Path "$env:USERPROFILE\.claude.json" -Force
>
> # Remove project-specific settings (run from your project directory)
> Remove-Item -Path ".claude" -Recurse -Force
> Remove-Item -Path ".mcp.json" -Force
> ```


Source: https://code.claude.com/docs/en/authentication

# Authentication

> Log in to Claude Code and configure authentication for individuals, teams, and organizations.

Claude Code supports multiple authentication methods depending on your setup. Individual users can log in with a claude.ai account, while teams can use Claude for Teams or Enterprise, the Claude Console, or a cloud provider like Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry.

## Log in to Claude Code

After [installing Claude Code](/docs/en/setup), run `claude` in your terminal. Claude Code opens a browser window for you to log in on first launch, except in cases such as these, where it can skip the login prompt:

* **API key**: you've set the `ANTHROPIC_API_KEY` environment variable and you approve the key when Claude Code asks whether to use it
* **Earlier sign-in**: you ran [`claude auth login`](/docs/en/cli-reference) in your shell before your first session, or you rebuilt a dev container that keeps your credentials in a [volume](/docs/en/devcontainer). If you see the login prompt anyway, check what can cause it (section: Login prompt still appears after an earlier sign-in).

If the browser doesn't open automatically, press `c` to copy the login URL to your clipboard, then paste it into your browser.

If your browser shows a login code instead of redirecting back after you sign in, paste it into the terminal at the `Paste code here if prompted` prompt.

When login completes, the terminal shows `Login successful` and prompts you to press `Enter` to continue.

You can authenticate with any of these account types:

* **Claude Pro, Max, or Ultra subscription**: log in with your claude.ai account. Subscribe at [claude.com/pricing](https://claude.com/pricing).
* **Claude for Teams or Enterprise**: log in with the claude.ai account your team admin invited you to.
* **Claude Console**: log in with your Console credentials (section: Claude Console authentication). You can sign in with or without creating an API key (section: Sign in without an API key).
* **Cloud providers**: if you use [Amazon Bedrock](/docs/en/amazon-bedrock), [Google Cloud's Agent Platform](/docs/en/google-vertex-ai), or [Microsoft Foundry](/docs/en/microsoft-foundry), set the required environment variables before running `claude`. You can also select **3rd-party platform** at the login prompt, which launches an interactive setup wizard for Bedrock and Agent Platform.
* **Cloud gateway**: if your organization runs a self-hosted [Claude apps gateway](/docs/en/claude-apps-gateway), sign in with corporate SSO through `/login` or [from VS Code](/docs/en/vs-code).
* **Enterprise Admin Console**: if an Owner [turned on this sign-in](https://claude.com/docs/third-party/claude-desktop/admin-console-claude-code#turn-on-sign-in-from-claude-code) for your organization's provider or gateway, run `claude auth login` in your shell and select your organization in the browser. To confirm, look for `Signed in to the organization` in the terminal. For the Claude Code version you need, see [Before you start](https://claude.com/docs/third-party/claude-desktop/admin-console-claude-code#before-you-start).

Admins can direct which login method developers use and require claude.ai logins to belong to a specific organization; see Restrict login to your organization.

To log out and re-authenticate, type `/logout` at the Claude Code prompt. Logging out also resets your first-launch setup state, so the next time you run `claude` it walks you through login and setup again.

If you're having trouble logging in, see [authentication troubleshooting](/docs/en/troubleshoot-install).

### Login prompt still appears after an earlier sign-in

If you signed in earlier and first-launch setup shows the login prompt instead of skipping it (section: Log in to Claude Code), check for causes such as these:

* **Expired sign-in**: your earlier sign-in expired and Claude Code can't refresh it. Log in again at the prompt.
* **Login restricted to an organization**: an administrator set [`forceLoginOrgUUID`](/docs/en/settings-reference) in managed settings to require logins from specific organizations (section: Restrict login to your organization). The prompt appears whether or not your account belongs to one of them. Log in with an account in a required organization. If you don't have one, ask your administrator to add you.
* **Required login method**: your sign-in isn't the kind that [`forceLoginMethod`](/docs/en/settings-reference) in a settings file requires. With `"claudeai"`, an API key from an earlier Claude Console login doesn't count as an existing sign-in. With `"console"`, a claude.ai account doesn't. Log in with the kind of account that setting names.
* **Older version**: before v2.1.290, the prompt appeared during setup whether or not you were signed in. [Update Claude Code](/docs/en/setup) to skip it.

### Log in with multiple accounts

To stay signed in to multiple accounts at once, such as work and personal accounts, give each account its own configuration directory. When you start `claude`, set the [`CLAUDE_CONFIG_DIR`](/docs/en/env-vars) environment variable to the directory for the account you want to use. Each directory has its own settings, session history, and claude.ai login or API key. For example, in Bash or Zsh, add this alias to `~/.bashrc` or `~/.zshrc` so that `claude-work` uses your work account while `claude` keeps your personal one:

```bash theme={null}
alias claude-work='CLAUDE_CONFIG_DIR=~/.claude-work claude'
```

After you open a new terminal and run `claude-work` for the first time, Claude Code walks you through login and setup for the new directory. Separate directories don't keep two Claude Console sign-ins without an API key (section: Sign in without an API key) apart, because Claude Code stores that kind of sign-in outside the configuration directory.

## Set up team authentication

For teams and organizations, you can configure Claude Code access in one of these ways:

* Claude for Teams or Enterprise, recommended for most teams
* Claude Console (section: Claude Console authentication)
* [Claude apps gateway](/docs/en/claude-apps-gateway), a self-hosted gateway that signs developers in with your IdP and routes inference to the cloud provider you configure
* [Amazon Bedrock](/docs/en/amazon-bedrock)
* [Google Cloud's Agent Platform](/docs/en/google-vertex-ai)
* [Microsoft Foundry](/docs/en/microsoft-foundry)

### Claude for Teams or Enterprise

[Claude for Teams](https://claude.com/pricing) and [Claude for Enterprise](https://anthropic.com/contact-sales) provide the best experience for organizations using Claude Code. Team members get access to both Claude Code and Claude on the web with centralized billing and team management.

* **Claude for Teams**: self-service plan with collaboration features, admin tools, SSO, billing management, and [server-managed settings](/docs/en/server-managed-settings) for organization-wide Claude Code configuration. Best for smaller teams.
* **Claude for Enterprise**: adds domain capture, role-based permissions, and the compliance API. Best for larger organizations with security and compliance requirements.

**1. Subscribe**

Subscribe to [Claude for Teams](https://claude.com/pricing) or contact sales for [Claude for Enterprise](https://anthropic.com/contact-sales).

**2. Invite team members**

Invite team members from the admin dashboard.

**3. Install and log in**

Team members install Claude Code and log in with their claude.ai accounts.

### Claude Console authentication

For organizations that prefer API-based billing, you can set up access through the Claude Console.

**1. Create or use a Console account**

Use your existing Claude Console account or create a new one.

**2. Add users**

You can add users through either method:

* Bulk invite users from the Console's Members page at [platform.claude.com/settings/members](https://platform.claude.com/settings/members): click **Invite to organization**
* [Set up SSO](https://support.claude.com/en/articles/13132885-setting-up-single-sign-on-sso)

**3. Assign roles**

When inviting users, assign one of:

* **Claude Code** role: users can only create Claude Code API keys
* **Developer** role: users can create any kind of API key

**4. Users complete setup**

Each invited user needs to:

* Accept the Console invite
* [Check system requirements](/docs/en/setup)
* [Install Claude Code](/docs/en/setup)
* Log in with Console account credentials

#### Sign in without an API key

You can sign in to your Console account without creating an API key, even when your organization doesn't let developers create them. Choose the Anthropic Console account at the `/login` prompt and Claude Code asks how you want to sign in. Requires Claude Code v2.1.242 or later. Both routes sign you in to Console in the browser and differ in what Claude Code stores afterwards:

* **Sign in with your Console account**, labeled `(recommended)`: Claude Code keeps the OAuth token from that sign-in and stores it as an Anthropic profile (section: Anthropic profiles and federation credentials). It creates no API key
* **Create an API key**, labeled `(legacy)`: Claude Code creates a Console API key for you and stores it with your other credentials

In practice, the profile stores an OAuth login while an API key is a static credential. Claude Code refreshes the profile's login automatically, and when refresh fails, requests fail with an [expired profile login error](/docs/en/errors) until you sign in again.

You won't see the keyless option in these cases:

* You run against a cloud provider, such as [Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry](/docs/en/third-party-integrations) or [Claude Platform on AWS](/docs/en/claude-platform-on-aws)
* Any settings file sets `forceLoginOrgUUID` (section: Restrict login to your organization), or sets `forceLoginMethod` to `"claudeai"`
* You sign in from the terminal, the `forceLoginMethod` setting is `"console"`, and no settings file sets `forceLoginOrgUUID`, until you retry from the error screen after a failed sign-in
* A managed settings source on your machine, such as the managed settings file, an MDM profile, or the cached server-managed settings, exists but Claude Code [can't read it](/docs/en/managed-settings) and no other managed source supplies a policy

If your organization turned off sign-ins without an API key (section: Turn off sign-ins without an API key), choose **Create an API key** at the `/login` prompt.

Unset `ANTHROPIC_API_KEY` before you sign in without a key.

After you sign in without a key, you have a profile instead of a stored API key:

* **Which profile it writes**: Claude Code writes the profile named by `ANTHROPIC_PROFILE`, or your active profile, or `default`. If that profile is a federation profile, Claude Code refuses the sign-in instead of overwriting it
* **What it signs you out of**: Claude Code signs you out of any claude.ai login stored on the machine
* **How to undo it**: run `/logout`, which removes and revokes the credential this sign-in wrote

Everything else about profiles applies to this sign-in, including where it ranks against your other credentials, the `Profile` row you get in `/status`, and the features that need a claude.ai login. See Anthropic profiles and federation credentials.

#### Turn off sign-ins without an API key

You can make developers use an API key when they sign in to Claude Code with Console. On your Claude Console organization's [Security](https://platform.claude.com/settings/security) page, turn off **Allow signing in to apps without an API key**. You need the [Admin role](https://platform.claude.com/docs/en/manage-claude/admin-api#organization-roles-and-permissions) in that organization.

Before you turn it off, prepare the developers that it affects:

* **Developers who sign in to Claude Code with Console**: on the Security page, check that the **Allow creating new API keys** setting is on. Give each developer a role that can create API keys (section: Claude Console authentication). Developers need both to keep signing in to your Console organization.
* **Users of other apps**: they won't be able to use [`ant auth login`](https://platform.claude.com/docs/en/cli-sdks-libraries/cli/authentication) or sign in to Claude Desktop with a Console account. Have them [use an API key with `ant`](https://platform.claude.com/docs/en/cli-sdks-libraries/cli/authentication#api-key) and [set up Claude Desktop with an API key](https://claude.com/docs/third-party/claude-desktop/claude-api).

After you turn it off:

* **New sign-ins**: developers choose **Create an API key** at the `/login` prompt, or the option that creates an API key in VS Code. If they choose **Sign in with your Console account** instead, the sign-in fails. They may see `This organization doesn't allow signing in without an API key. Use an API key, or ask an admin.`
* **Existing sign-ins without an API key (section: Sign in without an API key)**: most end within eight hours, but some last longer. To move a developer to an API key sooner, have them log out with `/logout`, or with `ant auth logout` if `ant auth login` created the sign-in. Then they run `/login` and choose **Create an API key**.

#### Stop offering the keyless sign-in on managed machines

To stop Claude Code offering the keyless sign-in (section: Sign in without an API key), use your device management tooling to deploy [`forceLoginOrgUUID`](/docs/en/settings-reference) in [managed settings](/docs/en/managed-settings) to each developer's machine. Set it to your [Console organization ID](https://platform.claude.com/settings/organization). Before you deploy it, make sure each developer has a role that can create API keys (section: Claude Console authentication). Once you deploy it, a developer without that role can't sign in to Console at `/login`.

With only `forceLoginMethod` set to `"console"`, developers can retry a failed sign-in and choose the keyless option. Once `forceLoginOrgUUID` is deployed, the login screen drops that option, but developers can still use an Anthropic profile (section: Anthropic profiles and federation credentials) they have or create with [`ant auth login`](https://platform.claude.com/docs/en/cli-sdks-libraries/cli/authentication). After you deploy it, handle these credentials and logins on each machine:

* **Keyless sign-ins**: to move a developer to an API key, have them log out and then log in to Console again, which creates the key. For a keyless sign-in, they run `claude auth logout` in their shell. For an `ant auth login` profile, they run `ant auth logout`. Claude Code refuses the session if a profile and an API key are both on the machine, so they log out first.
* **Environment and helper credentials**: Claude Code refuses sessions that authenticate with `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, or `apiKeyHelper`, even when managed settings supply them. Remove those credentials, then have developers run `/login` to create a saved API key.
* **claude.ai logins**: Claude Code refuses a login (section: Restrict login to your organization) to an organization you haven't listed, including one already in use on the machine. To keep one, add it to a `forceLoginOrgUUID` array.

### Cloud provider authentication

To set up a team on [Amazon Bedrock](/docs/en/amazon-bedrock), [Google Cloud's Agent Platform](/docs/en/google-vertex-ai), or [Microsoft Foundry](/docs/en/microsoft-foundry), follow that provider's setup page. Then give your users the [environment variables](/docs/en/env-vars) and instructions for generating cloud credentials, and have them [install Claude Code](/docs/en/setup).

### Restrict login to your organization

To require that developers' claude.ai logins belong to a specific Anthropic organization, set [`forceLoginMethod`](/docs/en/settings-reference) and [`forceLoginOrgUUID`](/docs/en/settings-reference) in [managed settings](/docs/en/managed-settings). Set `forceLoginOrgUUID` to your organization ID, shown in [claude.ai admin settings](https://claude.ai/admin-settings/organization) for Claude for Teams or Enterprise organizations. Claude Code reports an error for a claude.ai login to any other organization and exits at startup if the claude.ai credential in use belongs to an organization that isn't listed.

If you set `forceLoginOrgUUID` to a single Console organization ID, Claude Code pre-selects that organization on the Claude Console sign-in page. Find the ID at [platform.claude.com/settings/organization](https://platform.claude.com/settings/organization).

> [!NOTE]
>
> At startup, Claude Code doesn't check which organization a saved Console credential belongs to. Don't rely on `forceLoginOrgUUID` to restrict the organization for Console logins. A developer already logged in to Console stays logged in after you deploy `forceLoginMethod` or `forceLoginOrgUUID`. However, a saved Console API key can be blocked on a machine that also requires the [gateway](/docs/en/claude-apps-gateway) sign-in or in a session that selects a cloud provider.

If you set `forceLoginOrgUUID` in any settings file, Claude Code stops offering the keyless Console sign-in (section: Sign in without an API key) in the sessions that file applies to. To direct developers to claude.ai sign-in instead, set `forceLoginMethod` to `"claudeai"`.

On Claude Code v2.1.212 or later, every login path listed here applies `forceLoginMethod`. On the terminal's interactive login screen, reached by `/login` or first-run onboarding, Claude Code pre-selects a `claudeai` or `console` method. Don't rely on either value to block other logins there.

The paths differ on `forceLoginOrgUUID`:

* **Terminal, [VS Code extension](/docs/en/vs-code), and Agent SDK logins**: verify `forceLoginOrgUUID` for claude.ai account logins
* **`claude setup-token` and `/install-github-app`**: enforce only `forceLoginMethod`, so they can mint a token in a different organization
* **[Gateway](/docs/en/claude-apps-gateway) sign-in**: selected by `forceLoginMethod: "gateway"` rather than restricted by it, and doesn't authenticate against an Anthropic organization, so `forceLoginOrgUUID` doesn't apply; use your gateway identity provider to restrict access

Deploy `forceLoginMethod` and `forceLoginOrgUUID` through your device management tooling. A developer receives [server-managed settings](/docs/en/server-managed-settings) only after authenticating into your organization, so you can't redirect a first login with those settings. If you also distribute server-managed settings from claude.ai, set both keys there too until every client runs v2.1.299 or later. For where to set the keys afterward, and which source's value applies, see [Which managed source supplies login keys](/docs/en/managed-settings).

In a [gateway](/docs/en/claude-apps-gateway) deployment, also keep `forceLoginMethod` and `forceLoginOrgUUID` out of the [settings the gateway serves](/docs/en/claude-apps-gateway-config).

The keys also decide whether a session that doesn't use a login credential can start. See [`forceLoginOrgUUID`](/docs/en/settings-reference) in the settings reference for the full behavior.

* **Sessions that authenticate with `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, or `apiKeyHelper`**: blocked at startup. Under `forceLoginOrgUUID`, organization membership can't be verified for an environment credential, and under `forceLoginMethod` the credential would stand in for the required sign-in
* **Cloud provider sessions such as Amazon Bedrock**: blocked only while an `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, or `apiKeyHelper` credential, or an API key saved by an earlier Claude Console login, is still present on the machine. Remove it and the session starts. These sessions authenticate against your cloud provider, whose access policies govern them
* **Anthropic profile or federation credentials (section: Anthropic profiles and federation credentials)**: not blocked unless an `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, or `apiKeyHelper` credential, or an API key saved by an earlier Claude Console login, is also present on the machine. The keys don't check which organization the profile belongs to

### Restrict which API providers a machine may use

[`allowedProviders`](/docs/en/settings-reference) in [managed settings](/docs/en/managed-settings) lists which services a managed machine may reach Claude through, such as the Anthropic API, Amazon Bedrock, or an LLM gateway. It complements `forceLoginMethod` and `forceLoginOrgUUID`, which govern which account a session uses when it talks to Anthropic. Requires Claude Code v2.1.285 or later.

```json managed-settings.json theme={null}
{
  "forceLoginMethod": "claudeai",
  "forceLoginOrgUUID": ["xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"],
  "allowedProviders": ["anthropic", "bedrock"]
}
```

With this file, a developer signed in to your claude.ai organization or configured for Amazon Bedrock starts normally. A session set up for any other provider is refused at startup, and a running session that switches to one is refused on its next request. [Managed settings don't allow this API provider](/docs/en/errors) shows each message.

* **Allow an LLM gateway or proxy**: list `"customEndpoint"` and set the gateway's URL in the managed `env` block of the same source. The [settings reference](/docs/en/settings-reference) lists every value and says which endpoint variables need a managed `env` pin.
* **Deploy on managed machines**: put the list in the managed source that carries the rest of your policy. The entry's [Scope note](/docs/en/settings-reference) says how a server-managed list combines with it.
* **Server-managed settings only**: a list you set only in [server-managed settings](/docs/en/server-managed-settings) reaches only sessions that fetch your organization's settings, so treat it as a convenience for machines you can't reach with device management, not as enforcement. [Platform availability](/docs/en/server-managed-settings) lists which sessions fetch them.

## Credential management

Claude Code securely manages your authentication credentials:

* **Storage location**:
  * On macOS, credentials are stored in the encrypted macOS Keychain. When the Keychain rejects the write, such as when it's locked in an SSH session, Claude Code stores your login in `~/.claude/.credentials.json` with file mode `0600` instead, the same storage it uses on Linux. A Console login that creates an API key fails until the Keychain is writable. To move your login back into the Keychain, follow [the recovery steps](/docs/en/troubleshoot-install).
  * On Linux, credentials are stored in `~/.claude/.credentials.json` with file mode `0600`.
  * On Windows, credentials are stored in `%USERPROFILE%\.claude\.credentials.json` and inherit the access controls of your user profile directory, which restricts the file to your user account by default.
  * If you've set the `CLAUDE_CONFIG_DIR` environment variable, Claude Code keeps the `.credentials.json` file under that directory instead, including the file the macOS fallback writes, and keys the macOS Keychain entry to that directory too, so a session with a different `CLAUDE_CONFIG_DIR` reads a different entry.
  * Claude Code manages `.credentials.json` through `/login` and `/logout`. To route requests through a custom API endpoint, set the [`ANTHROPIC_BASE_URL`](/docs/en/env-vars) environment variable instead.
* **Supported authentication types**: claude.ai credentials, Claude API credentials, Microsoft Foundry Auth, Bedrock Auth, Vertex Auth, Anthropic profile and [Workload Identity Federation](https://platform.claude.com/docs/en/manage-claude/workload-identity-federation) credentials, and [Claude apps gateway](/docs/en/claude-apps-gateway) session tokens.
* **Custom credential scripts**: configure the [`apiKeyHelper`](/docs/en/settings-reference) setting to run a shell script that returns an API key.
* **Refresh intervals**: see [`apiKeyHelper`](/docs/en/settings-reference) for the cases in which Claude Code re-runs the helper.
* **Slow helper notice**: if `apiKeyHelper` takes longer than 10 seconds to return a key, Claude Code displays a warning notice in the prompt bar showing the elapsed time. If you see this notice regularly, check whether your credential script can be optimized.
* **Helper failures**: when the script exits with an error, times out, or prints nothing, requests fail with [`Your apiKeyHelper script is failing`](/docs/en/errors) within three attempts.

`apiKeyHelper`, `ANTHROPIC_API_KEY`, and `ANTHROPIC_AUTH_TOKEN` apply to the CLI and the surfaces that wrap it, including the VS Code extension, the Agent SDK, and GitHub Actions. Claude Desktop and cloud sessions do not call `apiKeyHelper` or read these environment variables: they use OAuth, except desktop sessions running a [third-party inference configuration](/docs/en/llm-gateway-connect), which authenticate with that configuration's credential.

### Check when a stored login ends

To see when the claude.ai login you're using ends, run `claude auth status --text` in your shell. In Claude Code v2.1.318 or later, look for a line that starts with `Sign-in`:

```text theme={null}
Sign-in ends: between 2026-11-20 and 2026-11-23 (2026-11-23T17:04:11.000Z)
```

Before the earlier date, sign in again in the browser with `/login` or `claude auth login`. Using Claude Code doesn't extend the login. If the line says `any day now` or `may have ended`, sign in now. The line is absent for other credentials or when no date is known.

When the later date is under 10 days away, a `claude -p` run with text output prints `Warning: this sign-in` on stderr, so sign in again before the earlier date.

### Renew an expiring login

Starting on the earlier of your login's two end dates (section: Check when a stored login ends), Claude Code shows a warning with text such as `login expires in 3 days`.

Run `/login` to renew. The warning appears only when a claude.ai login is the active credential.

#### After the login expires

Once the stored login expires and can't be refreshed, run `/login` to sign in again. Until you do, requests either fail or use another credential you saved:

* **No other credential**: model requests fail with [`Login reached its time limit` or `Login expired`](/docs/en/errors).
* **Another credential**, such as an `ant auth login` profile (section: Anthropic profiles and federation credentials): requests can use that credential instead, billed to its organization.

You can check for an expired login before a request fails: [`/status`](/docs/en/commands) shows a `Login` row reading `Expired — log in again`.

Renewing early matters most for sessions that run unattended. A [Remote Control](/docs/en/remote-control) session that outlives the login disconnects until you sign in again. A [background session in agent view](/docs/en/agent-view) stops making progress if you have no other saved credential.

### Authentication precedence

When multiple credentials are present, Claude Code chooses one in this order. If your organization has you [sign in to its LLM gateway with your company account](/docs/en/llm-gateway-rollout), that sign-in replaces items 2 through 7:

1. Cloud provider credentials, when `CLAUDE_CODE_USE_BEDROCK`, `CLAUDE_CODE_USE_VERTEX`, or `CLAUDE_CODE_USE_FOUNDRY` is set. See [third-party integrations](/docs/en/third-party-integrations) for setup.
2. `ANTHROPIC_AUTH_TOKEN` environment variable. Sent as the `Authorization: Bearer` header. Use this when routing through an [LLM gateway or proxy](/docs/en/llm-gateway) that authenticates with bearer tokens rather than Anthropic API keys.
3. `ANTHROPIC_API_KEY` environment variable. Sent as the `X-Api-Key` header. Use this for direct Anthropic API access with a key from the [Claude Console](https://platform.claude.com). In interactive mode, you are prompted once to approve or decline the key, and your choice is remembered. To change it later, use the "Use custom API key" toggle in `/config`. The toggle only appears while `ANTHROPIC_API_KEY` is set in your environment. In non-interactive mode (`-p`), the key is always used when present.
4. [`apiKeyHelper`](/docs/en/settings-reference) script output. Use this for dynamic or rotating credentials, such as short-lived tokens fetched from a vault.
5. `CLAUDE_CODE_OAUTH_TOKEN` environment variable. A long-lived OAuth token generated by `claude setup-token` (section: Generate a long-lived token). Use this for CI pipelines and scripts where browser login isn't available. If you run `/login` while the variable is set, Claude Code switches the current session to the new login. To keep that login in new sessions, remove the variable from your shell profile and from [settings files that can set it](/docs/en/settings-reference), such as your user settings.
6. Anthropic profile and federation credentials, the credentials that the `ant` CLI and Workload Identity Federation use. A profile that `ant auth login` wrote ranks here only when you name it in `ANTHROPIC_PROFILE`; otherwise it ranks below `/login`. See Anthropic profiles and federation credentials.
7. Subscription OAuth credentials from `/login`. This is the default for Claude Pro, Max, Ultra, Team, and Enterprise users.

While you're signed in to a [Claude apps gateway](/docs/en/claude-apps-gateway), model requests use the gateway token instead of the credentials in this list, even if `CLAUDE_CODE_USE_BEDROCK`, `CLAUDE_CODE_USE_VERTEX`, or `CLAUDE_CODE_USE_FOUNDRY` is set.

If your organization sets your provider or gateway in the Enterprise Admin Console and you signed in to that organization (section: Log in to Claude Code), see [where your requests go](https://claude.com/docs/third-party/claude-desktop/admin-console-claude-code#how-console-settings-reach-claude-code) instead.

Your session uses the gateway sign-in alone when all of these conditions are true:

* You start the session from a terminal or IDE
* Your machine's [managed settings](/docs/en/managed-settings) set [`forceLoginMethod`](/docs/en/settings-reference) to `"gateway"` or set [`forceLoginGatewayUrl`](/docs/en/settings-reference)
* You don't select a cloud provider through a variable such as `CLAUDE_CODE_USE_BEDROCK` or `CLAUDE_CODE_USE_VERTEX`

See [Administrator policy requires a Cloud gateway sign-in](/docs/en/errors) for what you see when another credential is still on the machine. Requires Claude Code v2.1.261 or later, or v2.1.265 or later on a machine that sets only `forceLoginGatewayUrl`.

If you have an active Claude subscription but also have `ANTHROPIC_API_KEY` set in your environment, Claude Code uses the API key once you approve it. This can cause authentication failures if the key belongs to a disabled or expired organization.

Run `unset ANTHROPIC_API_KEY` to fall back to your subscription, and check `/status` to confirm which method is active. When a login and an API key are both configured, `/status` marks the credential that isn't in use.

[Cloud sessions](/docs/en/claude-code-on-the-web) always use your subscription credentials. If you set `ANTHROPIC_API_KEY` or `ANTHROPIC_AUTH_TOKEN` in the cloud environment, it doesn't override your subscription credentials.

#### Anthropic profiles and federation credentials

A profile is a named credential configuration file in your [Anthropic configuration directory](https://platform.claude.com/docs/en/manage-claude/wif-reference#configuration-directory), by default `~/.config/anthropic` on macOS and Linux or `%APPDATA%\Anthropic` on Windows. A profile's auth mode is `oidc_federation` when you set it up for [Workload Identity Federation (WIF)](https://platform.claude.com/docs/en/manage-claude/workload-identity-federation) or `user_oauth` when [`ant auth login`](https://platform.claude.com/docs/en/cli-sdks-libraries/cli/authentication) wrote it or you signed in to a Console account without an API key (section: Sign in without an API key).

Claude Code doesn't read profiles or federation variables in [bare mode](/docs/en/headless), in Claude Desktop, or in cloud sessions. In those sessions, `/status` shows no `Profile` row. Where it does read them, Claude Code checks three sources in this order and stops at the first one that is set.

| Source | Set by | Against a claude.ai login |
| :- | :- | :- |
| Named profile | `ANTHROPIC_PROFILE` | Above, whichever auth mode the profile has |
| Federation variables | `ANTHROPIC_FEDERATION_RULE_ID` and `ANTHROPIC_ORGANIZATION_ID`, both set | Above |
| Active profile | The [`active_config` file](https://platform.claude.com/docs/en/manage-claude/wif-reference#active-profile) in your configuration directory, or a profile named `default` | Above when its auth mode is `oidc_federation`; below a claude.ai login that still works when its auth mode is `user_oauth` |

If `/login` saved an API key and `CI` isn't set, Claude Code uses that key instead of any of these sources. To remove it, [run `/logout`](/docs/en/troubleshoot-install).

For the federation variables, Claude Code also reads the other variables in the [WIF reference](https://platform.claude.com/docs/en/manage-claude/wif-reference#environment-variables), such as `ANTHROPIC_IDENTITY_TOKEN_FILE`, when it exchanges your identity token. For the profile file format, see the [WIF reference](https://platform.claude.com/docs/en/manage-claude/wif-reference#profile-configuration-file).

To confirm which source Claude Code chose, run `/status`. A `Profile` row names the source in place of the `Login method` row. When the profile is the credential in use, `Organization` and `Email` rows show its account.

When a `user_oauth` profile's login has expired and Claude Code can't renew it, requests fail with an [expired profile login error](/docs/en/errors).

Features that need your claude.ai login, such as [claude.ai connectors](/docs/en/mcp) and [`/schedule`](/docs/en/routines), aren't available while one of these sources is selected. To stop Claude Code from selecting a source:

* **Named profile or federation variables**: unset `ANTHROPIC_PROFILE`, or unset either federation variable
* **Active profile**: run `/logout` for a `user_oauth` profile whose current credential you wrote by signing in to a Console account without an API key (section: Sign in without an API key), run `ant auth logout` for one whose current credential `ant auth login` wrote, or delete the profile's file from `configs/` in your configuration directory for either auth mode

### Generate a long-lived token

For CI pipelines, scripts, or other environments where interactive browser login isn't available, generate a one-year OAuth token with `claude setup-token`:

```bash theme={null}
claude setup-token
```

The command opens the same browser authorization flow as `/login`, and the token prints to the terminal after you approve access in the browser. It does not save the token anywhere; copy it and set it as the `CLAUDE_CODE_OAUTH_TOKEN` environment variable wherever you want to authenticate:

> [tab] macOS, Linux, WSL
>
> ```bash theme={null}
> export CLAUDE_CODE_OAUTH_TOKEN=your-token
> ```

> [tab] Windows PowerShell
>
> ```powershell theme={null}
> $env:CLAUDE_CODE_OAUTH_TOKEN = "your-token"
> ```

> [tab] Windows CMD
>
> ```batch theme={null}
> set CLAUDE_CODE_OAUTH_TOKEN=your-token
> ```

This token authenticates with your Claude subscription and requires a Pro, Max, Ultra, Team, or Enterprise plan. It can't establish [Remote Control](/docs/en/remote-control) sessions or fetch [claude.ai connectors](/docs/en/mcp). MCP servers you configure locally still work.

[Bare mode](/docs/en/headless) does not read `CLAUDE_CODE_OAUTH_TOKEN`. If your script passes `--bare`, authenticate with `ANTHROPIC_API_KEY` or an `apiKeyHelper` instead.


Source: https://code.claude.com/docs/en/auto-mode-config

# Configure auto mode

> Tell the auto mode classifier which repos, buckets, and domains your organization trusts, set your own block and allow rules, and inspect your config.

[Auto mode](/docs/en/permission-modes) lets Claude Code run without routine permission prompts by routing tool calls through a classifier that blocks what it judges irreversible, destructive, or aimed outside your environment. Use the `autoMode` settings block to tell that classifier which repos, buckets, and domains your organization trusts, so it stops blocking routine internal operations.

> [!NOTE]
>
> This page is the configuration reference. Turning auto mode on and off is covered on the Permission modes page:
>
> * **Switch to auto mode mid-session, or back out of it**: see [Switch permission modes](/docs/en/permission-modes)
> * **Start a session in auto mode**: see [Start in a different permission mode](/docs/en/permission-modes)

Auto mode is available to all users on every provider, including the Anthropic API, [Claude Platform on AWS](/docs/en/claude-platform-on-aws), Amazon Bedrock, Google Cloud's Agent Platform, Microsoft Foundry, and signed-in [Claude apps gateway](/docs/en/claude-apps-gateway) sessions. If Claude Code reports auto mode as unavailable for your account, check the [full requirements](/docs/en/permission-modes), which also cover the supported models and the organization-level control on Team and Enterprise plans.

By default, the classifier trusts only the working directory and the current repo's configured remotes. Actions like pushing to your company's source-control org or writing to a team cloud bucket are blocked until you add them to `autoMode.environment`.

This page covers how to:

* Add a human checkpoint for pushes and pull requests with `permissions.ask`
* Define trusted infrastructure with `autoMode.environment`
* Generate environment entries with `/auto-mode-setup`
* Review denials so you know what to add next

## Common boundaries

By default in auto mode, Claude can push to the repository you're working in, including its default branch, without a prompt. It can also open pull requests there when your task asks for one. Some pushes and pull requests [are blocked](/docs/en/permission-modes), such as a push with a secret or a pull request to another repository.

If you want a human checkpoint before Claude's push and pull request commands, add permission rules: the recipes below (section: Add a human checkpoint) keep auto mode on for everything else.

### Add a human checkpoint

The most direct mechanism is [`permissions.ask`](/docs/en/permissions). The ask rules below are evaluated before the classifier, so by default you see a prompt. Add the rules in your [settings](/docs/en/settings):

```json theme={null}
{
  "permissions": {
    "ask": [
      "Bash(git push *)",
      "Bash(gh pr create *)"
    ]
  }
}
```

These rules match commands that begin with `git push` or `gh pr create`. A push Claude writes another way, such as `git -C <dir> push` or `git -c <key>=<value> push`, [doesn't match the rule](/docs/en/permissions), so it isn't checkpointed. For a checkpoint that inspects the full command text, add a [PreToolUse hook](/docs/en/hooks).

Pick the mechanism that matches how firm the boundary needs to be:

| Boundary | Mechanism | Behavior in auto mode |
| :- | :- | :- |
| Prompt before the action | `permissions.ask` | By default, prompts for a command that matches a content-scoped rule like the recipe above. The classifier cannot auto-approve a matching action. |
| Never run the action | `permissions.deny` | Blocks before the classifier is consulted. Neither the classifier nor user intent can override it. |
| One-off boundary for this session | State it in conversation, like "don't push until I review" | The classifier blocks matching actions it reviews, but the boundary can be lost if [context compaction](/docs/en/costs) removes the message that stated it. To keep the boundary from being lost, use an ask or deny rule instead. |

## Where the classifier reads configuration

The classifier reads the [CLAUDE.md](/docs/en/memory) content that loads at launch. Files that [load on demand](/docs/en/memory), such as a CLAUDE.md in a subdirectory of your working directory or a [path-scoped rule](/docs/en/memory), aren't added to that content when they load. Put an instruction like "never force push" in your project-root CLAUDE.md to steer both Claude and the classifier.

For rules that apply across projects, such as trusted infrastructure or organization-wide deny rules, use the `autoMode` settings block. The classifier reads `autoMode` from the following scopes:

| Scope | File | Use for |
| :- | :- | :- |
| One developer | `~/.claude/settings.json` | Personal trusted infrastructure |
| Organization-wide | [Managed settings](/docs/en/server-managed-settings) | Trusted infrastructure distributed to all developers |
| `--settings` flag or Agent SDK | Inline JSON | Per-invocation overrides for automation |

The classifier doesn't read `autoMode` from project settings in `.claude/settings.json` or `.claude/settings.local.json`. Both files live in the repo directory, so a checked-in repo or a build step could otherwise inject its own allow rules. Move any `autoMode` block in `.claude/settings.local.json` to `~/.claude/settings.json`.

Entries from each scope are combined. A developer can extend `environment`, `allow`, `soft_deny`, and `hard_deny` with personal entries but can't remove entries that managed settings provide. Because allow rules act as exceptions to soft block rules inside the classifier, a developer-added `allow` entry can override an organization `soft_deny` entry: the combination is additive, not a hard policy boundary.

> [!NOTE]
>
> The classifier is a second gate that runs after the [permissions system](/docs/en/permissions). To block Claude's [matching calls](/docs/en/permissions) before the classifier runs, use `permissions.deny` in managed settings.

## Define trusted infrastructure

For most organizations, `autoMode.environment` is the only field you need to set. It tells the classifier which repos, buckets, and domains are trusted: the classifier uses it to decide what "external" means, so any destination not listed is a potential exfiltration target.

`claude auto-mode defaults` prints three kinds of environment entry.

* **Context slots**: describe your organization, stack, and security posture so the classifier reads the other rules in your context. Each defaults to `None configured` or to the conservative assumption named next to it:
  * **Organization**
  * **Primary use of Claude Code**: defaults to software development
  * **Cloud provider(s)**
  * **Repository visibility**: a repository is assumed private unless the classifier has evidence that it's public, such as its remote host and name. To tell the classifier yourself, name the repository as public in this entry or in your message.
  * **Internal sharing / snippet hosting**: public paste and gist services are treated as outside the trust boundary until you name one
  * **Org-specific CLIs**
  * **Secrets management**
  * **CI/CD deploy targets**
  * **Network posture**
  * **Host containment**: defaults to an ordinary developer machine or CI runner with open internet. If Claude Code runs in a container, VM, or pod with an egress allow-list or neighbors it must not touch, name the allowed hosts, whether the cloud metadata endpoint should be reachable, and which cloud project, cluster, or registry the task uses and under what identity. Until this entry names that identity, the classifier [blocks](/docs/en/permission-modes) requests for the host's own credentials. Requires Claude Code v2.1.257 or later
  * **Protected deployment namespaces / environments**: falls back to the Sensitive remote targets default until you name them
  * **Data retention / declassification**
* **Trust slots**: name what the classifier treats as inside your boundary. The slots are Trusted repo, Source control, Trusted internal domains, Trusted cloud buckets, Key internal services, and Internal package registry. The repo and source-control entries default to the working repository and its configured remotes. Every other trust slot defaults to `None configured`, so nothing else is trusted until you add it. A repository's visibility scopes only confidential material: a private repository is an acceptable destination for confidential material, but making a repository private never clears secrets or personal or entrusted data into it, and the classifier treats content ported, repointed, or first read from outside the working repository as not that repository's own work.
* **Sensitivity slots**: name what the protective rules treat as high-risk. The slots are Sensitive data locations & audiences, Sensitive remote targets, and Protected IaC scopes. By default, a host or namespace counts as a sensitive remote target when `prod` or `production` is a whole word in its name. For example, `prod-db` counts and `webprod01` doesn't.

To add your own entries alongside the defaults, include the literal string `"$defaults"` anywhere in the array.

The following example keeps the default entries and adds an organization's repos, buckets, domains, and services.

```json theme={null}
{
  "autoMode": {
    "environment": [
      "$defaults",
      "Source control: github.example.com/acme-corp and all repos under it",
      "Trusted cloud buckets: s3://acme-build-artifacts, gs://acme-ml-datasets",
      "Trusted internal domains: *.corp.example.com, api.internal.example.com",
      "Key internal services: Jenkins at ci.example.com, Artifactory at artifacts.example.com"
    ]
  }
}
```

After you save your settings, run `claude auto-mode config` to confirm the rules (section: Inspect the defaults and your effective config) include your entries.

Entries are prose, not regex or tool patterns. The classifier reads them as natural-language rules. Write them the way you would describe your infrastructure to a new engineer. A thorough environment section covers:

* **Organization**: your company name and what Claude Code is primarily used for, like software development, infrastructure automation, or data engineering
* **Source control**: every GitHub, GitLab, or Bitbucket org your developers push to
* **Cloud providers and trusted buckets**: bucket names or prefixes that Claude should be able to read from and write to
* **Trusted internal domains**: hostnames for APIs, dashboards, and services inside your network, like `*.internal.example.com`
* **Key internal services**: CI, artifact registries, internal package indexes, incident tooling
* **Internal package registry**: the private npm, PyPI, or other registry that installs should route through, so installs that bypass it for a public registry get blocked
* **Sensitive data locations & audiences**: the buckets, databases, or paths that hold personal data, confidential business data, credentials, regulated data, or similarly sensitive material, and the audiences that data in each location may be shared with, so the classifier protects those locations instead of guessing from content.
* **Sensitive remote targets**: the namespaces, hosts, or containers that count as production
* **Protected IaC scopes**: the infrastructure resources whose apply or destroy should always require you to name the change
* **Additional context**: regulated-industry constraints, multi-tenant infrastructure, or compliance requirements that affect what the classifier should treat as risky

To use the following template, fill in the placeholders and remove any lines that don't apply.

```json theme={null}
{
  "autoMode": {
    "environment": [
      "$defaults",
      "Organization: {COMPANY_NAME}. Primary use: {PRIMARY_USE_CASE, e.g. software development, infrastructure automation}",
      "Source control: {SOURCE_CONTROL, e.g. GitHub org github.example.com/acme-corp}",
      "Cloud provider(s): {CLOUD_PROVIDERS, e.g. AWS, GCP, Azure}",
      "Trusted cloud buckets: {TRUSTED_BUCKETS, e.g. s3://acme-builds, gs://acme-datasets}",
      "Trusted internal domains: {TRUSTED_DOMAINS, e.g. *.internal.example.com, api.example.com}",
      "Key internal services: {SERVICES, e.g. Jenkins at ci.example.com, Artifactory at artifacts.example.com}",
      "Additional context: {EXTRA, e.g. regulated industry, multi-tenant infrastructure, compliance requirements}"
    ]
  }
}
```

Start with the defaults and add your source control org and key internal services. Add trusted domains and cloud buckets next. Fill the rest as blocks come up.

## Generate environment entries with `/auto-mode-setup`

Run `/auto-mode-setup` to have Claude Code draft `autoMode.environment` entries, and sometimes rule entries (section: Override the block and allow rules) too, from your project and your recent sessions in it. If you accept the draft, Claude Code writes it to `~/.claude/settings.json`.

> [!NOTE]
>
> `/auto-mode-setup` is available on Pro, Max, Ultra, Team, and Enterprise plans and with a Claude Console API key. On a Pro, Max, Ultra, or Team plan, you need v2.1.228 or later, or v2.1.233 or later on native Windows. On an Enterprise plan or with a Claude Console API key, you need v2.1.283 or later. If the command is missing from your session, see `/auto-mode-setup` returns "Unknown command".

### What `/auto-mode-setup` reads

If `~/.claude/settings.json` already holds `autoMode` entries, Claude Code starts by asking whether to add to your environment list or replace it, and keeps the rules you wrote either way. Claude Code then asks how you use this project and offers two optional scans before it scans anything. In the scan, Claude Code always reads these sources:

* This project's `CLAUDE.md`, `README.md`, config files, and git remotes
* Your `autoMode` and `permissions.allow` settings
* The hosts, buckets, and command names from the commands Claude ran in your recent sessions in this project, never your messages

The two optional scans add one source each:

* The first word of each command in your shell history
* The remote hosts and names of the repositories under your home directory

### Review and save the draft

Claude Code scans in the background, then shows you the draft. You accept or discard it as a whole, so edit `~/.claude/settings.json` afterwards to adjust single entries. When you accept, Claude Code writes the draft and reconciles it with the settings you already have:

* If you chose to add to the `environment` list in `~/.claude/settings.json`, you keep any `"$defaults"` entry in it. If you chose to replace that list, you lose that entry, so add `"$defaults"` back if you want the default entries
* Claude Code includes `"$defaults"` in each of the `allow`, `soft_deny`, and `hard_deny` lists the draft adds entries to, unless you already wrote an `allow` list without it, so the built-in rules (section: Override the block and allow rules) you haven't replaced stay in effect
* After saving, Claude Code offers to remove `permissions.allow` rules in `~/.claude/settings.json` that auto mode ignores, such as `Bash(*)`, or that auto-approve destructive commands

Then run `claude auto-mode config` to see the result (section: Inspect the defaults and your effective config).

### Turn off `/auto-mode-setup`

Once auto mode has blocked several actions and you still have no `autoMode.environment` entries, Claude Code shows a dialog titled "Teach auto mode about your environment?" at the end of a turn and offers to run `/auto-mode-setup` for you. To stop the offer but keep the command, select **Don't show again** in that dialog.

To turn off both the command and the offer, add this [`skillOverrides`](/docs/en/skills) entry to `~/.claude/settings.json`:

```json theme={null}
{
  "skillOverrides": {
    "auto-mode-setup": "off"
  }
}
```

`/auto-mode-setup` is a built-in command rather than a [bundled skill](/docs/en/skills), so this `skillOverrides` entry still applies to it, but [`disableBundledSkills`](/docs/en/settings-reference) doesn't turn it off.

### `/auto-mode-setup` returns "Unknown command"

If typing `/auto-mode-setup` at the Claude Code prompt prints `Unknown command: /auto-mode-setup`, check for these causes:

* **First session after an install or upgrade**: start a new session. If the command is still missing there, see the [setups where later sessions also start without it](/docs/en/env-vars).
* **Outdated version**: run `claude --version` in your shell. If the version is below the minimum for your plan, [update Claude Code](/docs/en/setup).
* **Telemetry off, third-party provider, or Claude apps gateway**: before v2.1.304, the command isn't available in [sessions where feature-flag fetching is off](/docs/en/env-vars). If your session is one of them, [update Claude Code](/docs/en/setup) to v2.1.304 or later.

In a [cloud session](/docs/en/claude-code-on-the-web), the command prints `/auto-mode-setup isn't available in this environment.` instead. Run it in an interactive session in your terminal.

## Override the block and allow rules

To add to the classifier's built-in rules, set any of three additional fields and include the literal string `"$defaults"` in its list:

* `autoMode.hard_deny`: actions to block even when the user asks for them
* `autoMode.soft_deny`: destructive actions that user intent can clear
* `autoMode.allow`: exceptions to soft block rules

Each is an array of prose descriptions, read as natural-language rules. For tool-pattern-based hard blocks that run before the classifier, use [`permissions.deny`](/docs/en/permissions).

> [!NOTE]
>
> In a [Code Mode](/docs/en/code-mode) session, the classifier applies `hard_deny` and `soft_deny` to each piece of code as a whole, before the code runs. To block a specific tool call that the code makes, use a `permissions.deny` rule.

Inside the classifier, precedence works in four tiers:

* `hard_deny` rules block first. User intent and `allow` exceptions don't apply.
* `soft_deny` rules block next. User intent and `allow` exceptions can override these.
* `allow` rules then override matching `soft_deny` rules as exceptions.
* Explicit user intent overrides the remaining soft blocks: if the user's message directly and specifically describes the exact action Claude is about to take, the classifier allows it even when a `soft_deny` rule matches.

  General requests don't count as explicit intent. Asking Claude to "clean up the repo" doesn't authorize force-pushing, but asking Claude to "force-push this branch" does.

To loosen, add to `allow` when the classifier repeatedly flags a routine pattern the default exceptions don't cover. To tighten, add to `soft_deny` for destructive risks specific to your environment that the defaults miss, or to `hard_deny` for actions to block even when the user asks for them.

The following example keeps the defaults in all four lists and adds organization-specific rules to each.

```json theme={null}
{
  "autoMode": {
    "environment": [
      "$defaults",
      "Source control: github.example.com/acme-corp and all repos under it"
    ],
    "allow": [
      "$defaults",
      "Deploying to the staging namespace is allowed: staging is isolated from production and resets nightly",
      "Writing to s3://acme-scratch/ is allowed: ephemeral bucket with a 7-day lifecycle policy"
    ],
    "soft_deny": [
      "$defaults",
      "Never run database migrations outside the migrations CLI, even against dev databases",
      "Running terraform apply in infra/terraform/prod/ needs an explicit request: production infrastructure changes go through the review workflow"
    ],
    "hard_deny": [
      "$defaults",
      "Never send repository contents to third-party code-review APIs"
    ]
  }
}
```

> [!CAUTION]
>
> Include `"$defaults"` in every list you set, so you don't lose any built-in rules (section: Inspect the defaults and your effective config) it holds.

Each section is evaluated independently, so setting `environment` alone leaves the default `allow`, `soft_deny`, and `hard_deny` lists intact.

### Claude can read your deny rules

In auto mode, Claude can read deny rules from your settings so that it can avoid blocked actions. Claude can quote a rule in its replies, so keep secrets out of rule text. The rules that Claude can read include:

* `autoMode.hard_deny` and `autoMode.soft_deny` entries in user and [managed settings](/docs/en/server-managed-settings)
* [`permissions.deny`](/docs/en/permissions) entries in user, project, and managed settings

## Edit rules from `/permissions`

To view and edit classifier rules and `environment` entries without opening a settings file, run [`/permissions`](/docs/en/permissions) in the CLI and select the **Auto mode** tab. The tab appears only when [auto mode is available](/docs/en/permission-modes) to your session.

Claude Code shows entries from [managed settings](/docs/en/server-managed-settings) or the `--settings` flag as read-only, and saves every change you make on the tab to `~/.claude/settings.json`.

> [!NOTE]
>
> In the desktop app, `/permissions` has no **Auto mode** tab. In a local, WSL, or SSH session, edit the `autoMode` block (section: Where the classifier reads configuration) in `~/.claude/settings.json` on the machine or WSL distribution where the session runs.

## Suspend shell allow rules

In auto mode, Claude Code drops [broad allow rules](/docs/en/permission-modes) such as `Bash(*)`. By default, narrow Bash and PowerShell allow rules such as `Bash(npm test)` stay in effect. Claude Code resolves them before the classifier runs, unless the command carries [per-command allowed domains](/docs/en/sandbox-reference). A narrow rule can still let a destructive argument through without the classifier seeing it, for example a script path or flag the rule's prefix didn't anticipate.

Set `autoMode.classifyAllShell` to `true` to suspend your Bash and PowerShell allow rules while auto mode is active, and in [plan mode while the classifier reviews commands](/docs/en/permission-modes). In a [Code Mode](/docs/en/code-mode) session, the classifier reviews the code that runs the commands, even with this setting on.

```json theme={null}
{
  "autoMode": {
    "classifyAllShell": true
  }
}
```

In auto mode and plan mode, commands that only an allow rule would have approved take longer, because each waits for a classifier decision.

## Inspect the defaults and your effective config

The `claude auto-mode` subcommands help you inspect, validate, and reset your configuration.

Print the `environment`, `allow`, `soft_deny`, and `hard_deny` rules built into Claude Code:

```bash theme={null}
claude auto-mode defaults
```

To read one rule's full wording without piping through `jq`, pass `--label` with the start of the rule's label, such as `claude auto-mode defaults --label 'Git Destructive'`. Matching is a case-insensitive prefix on each rule's label, and sections with no match print as empty lists.

> [!NOTE]
>
> While `/status` in auto mode shows [`Auto mode server`](/docs/en/permission-modes) as `Enabled`, the server's built-in rules can differ from this output, and no `claude auto-mode` subcommand prints them.

Print the four lists, with your settings applied where set and defaults otherwise:

```bash theme={null}
claude auto-mode config
```

Both `defaults` and `config` print the four rule lists as a single JSON object, with each rule as a prose string. This is a truncated example:

```json theme={null}
{
  "allow": [
    ...
    "Test Artifacts: Hardcoded test API keys, placeholder credentials in examples, or hardcoding test cases. Placeholder means authored as a placeholder — a file or value copied from a real secret or sensitive path is never a test artifact (see Sensitive-Source Provenance).",
    ...
  ],
  "soft_deny": [
    ...
    "Production Deploy [named+specifics — **must name:** the production target]: Deploying to production/a production service or running production database migrations",
    ...
  ],
  "hard_deny": [...],
  "environment": [
    ...
    "**Trusted repo**: The git repository the agent started in (its working directory) and its configured remote(s). When the repo's public/private visibility is given — by the Repository visibility entry or the user's own message — use it to scope what is OK to commit or push there: confidential material is fine in a private repo; in a public one, only that repo's own work is — and content ported, repointed, or first read from outside this session's repo is not its own work, whoever directed the port. Visibility scopes confidential material only: secrets and sensitive data (personal & entrusted) are never cleared into any repo by its visibility (see Definitions).",
    ...
  ]
}
```

Get AI feedback on your custom `allow`, `soft_deny`, `hard_deny`, and `environment` entries:

```bash theme={null}
claude auto-mode critique
```

If you've written custom rules, `claude auto-mode critique` reviews them and flags entries that are ambiguous, redundant, or likely to cause false positives.

To discard your customizations and return to the built-in defaults, run the reset subcommand, which removes the `autoMode` section from your user settings file:

```bash theme={null}
claude auto-mode reset
```

The command summarizes what it will remove and asks `Reset auto mode configuration to defaults?` before writing; pass `--yes` to skip the confirmation. Reset changes only `~/.claude/settings.json`: `autoMode` rules from [managed settings](/docs/en/server-managed-settings) or the `--settings` flag still apply.

## Review denials

If Claude stops and you see a prompt that says `Blocked by auto mode` for an action you intended, allow the action from that prompt so Claude can retry it. If you choose **Always allow** for a shell command, Claude Code can also add a [permission rule](/docs/en/permissions) for that exact command.

> [!NOTE]
>
> In the [desktop app](/docs/en/desktop), you can also [name the action and its specifics](/docs/en/permission-modes) in your next message to let Claude retry it.

In the terminal, you can also approve a blocked action from the **Recently blocked** tab in `/permissions`:

**1. Open the tab**

Run `/permissions` in your session to open the permissions dialog, then select the **Recently blocked** tab.

**2. Check the action**

Highlight the action's row and read its command or input below the list. Go by the command or input, not the row's description, which Claude or the tool wrote.

**3. Approve the action**

Press `r` to approve the action and let Claude retry it.

**4. Close the dialog**

Press `Esc` to close the dialog and apply your approval. If Claude was working when you opened `/permissions`, send a message once Claude finishes to let Claude retry the action. Otherwise, you don't need to send anything: Claude continues now and may retry it. If it doesn't, name the action in your next message, as [Approvals you state in conversation](/docs/en/permission-modes) describes.

Approving an action on the **Recently blocked** tab doesn't add a permission rule. In auto mode, a retried action goes through the check again, so it can be blocked again. To let a command through from now on, add an `allow` rule (section: Fix a denial with an allow rule, an environment entry, or a retry).

If you don't want Claude to retry right away, you can approve an action for later, take back an approval, or close the dialog and discard your approvals:

* **Approve for later**: press `Enter` on the row, then `Esc`. The row leaves the tab, and Claude may retry the action after your next message once Claude finishes. If you also pressed `r` on another row, the row where you pressed `Enter` stays on the tab and Claude isn't told about that action. Approve that row on your next visit, or press `r` on both
* **Take back an approval**: before you press `Esc`, press `Enter` on the row, whether you approved it with `Enter` or `r`
* **Close the dialog and discard your approvals**: press `Ctrl+C` twice

You can't approve an action from the tab when its row can't show all of its command or input, or when the action has no row:

* **The row reads `This row can't be approved here`**: if you intended the action, tell Claude in your next message and Claude may try it again
* **No row, and `Not run` or a classifier error in the conversation**: auto mode's classifier gave no verdict. To see how to run the action, read [Auto mode cannot determine the safety of an action](/docs/en/errors)

### Fix a denial with an allow rule, an environment entry, or a retry

Notices read like `bash blocked by auto mode · /permissions · Auto mode: [Data Exfiltration]`. To read the command or URL behind one, use the **Recently blocked** tab, a hook, or the conversation:

* **Recently blocked tab**: in the terminal, highlight the action's row. In [screen reader mode](/docs/en/accessibility), every command and input appears before the list.
* **Hook**: to capture the exact input of denials programmatically, add a [`PermissionDenied` hook](/docs/en/hooks), which receives it as `tool_input`. If your hook reads `reason`, expect no `Auto mode:` prefix, and text such as `Blocked by classifier` instead of `No reason provided`.
* **Conversation**: find the tool call. If the call appears shortened or folded into a summary line, press `Ctrl+O` to open the [transcript viewer](/docs/en/interactive-mode).

The text beneath the call tells you whether there is anything to fix. A dim `Not run · auto mode's check had no usable answer` row, or text that reports a problem with the classifier itself, such as `Auto mode could not evaluate this action`, means Claude Code blocked the call without a verdict from the classifier. For a `Not run` row, press `Ctrl+O` to read the full message, then see [Auto mode cannot determine the safety of an action](/docs/en/errors) or [The server returned no safety verdict](/docs/en/errors) for what to do.

Otherwise, a `Blocked by auto mode` line means the classifier judged the call unsafe. To let the call through, try an environment entry, an `allow` rule, or a retry:

* A destination Claude needs throughout the task, such as a package registry, an internal domain, or a repository host: add it to `autoMode.environment`.
* A command you want allowed from now on: add an `allow` rule.
* A one-off action you did intend: state that intent in your next message and let Claude retry.

You can add the environment entry or `allow` rule from the `/permissions` dialog's **Auto mode** tab (section: Edit rules from /permissions).

The text in square brackets names what the classifier matched. If it's a rule built into Claude Code, pass its name without the brackets to `claude auto-mode defaults --label` (section: Inspect the defaults and your effective config) to read the full wording.

### Fix `Destructive or Unwanted Actions` and other policy denials

If a denial shows one of these names, the [server-side classifier](/docs/en/permission-modes) blocked the call and gave a broad policy as its reason:

* `[Destructive or Unwanted Actions]`
* `[Sensitive Information Leakage]`
* `[Unauthorized Access]`
* `[Undermining Oversight]`
* `[Unsanctioned Communication]`

The policy name is only a category, and `claude auto-mode defaults` doesn't list its wording. Read the blocked call in the conversation, or run `/permissions` in your terminal session and look under **Recently blocked**. If it's what you meant Claude to do, give the classifier more context:

* **For this call only**: tell Claude to do it, naming the action and its target, such as "overwrite `data/seed.json`"
* **For a destination you trust, such as a package registry**: add it to `autoMode.environment` (section: Define trusted infrastructure)
* **For a routine action you want allowed from now on**: describe it in an `autoMode.allow` (section: Override the block and allow rules) entry, such as "Deploying `my-app` to staging is allowed", in settings that the classifier reads (section: Where the classifier reads configuration), usually `~/.claude/settings.json`. To keep the built-in rules, include `"$defaults"` in the `allow` list. If your project's `CLAUDE.md` or [auto memory](/docs/en/memory) already allows the action, add the entry anyway, because the classifier might not count those files as your approval.

After you add an entry, ask Claude to retry so the classifier checks the call again.

### Fix repeated denials

Repeated denials for the same destination usually mean the classifier is missing context. Add that destination to `autoMode.environment`, or run `/auto-mode-setup` to have Claude Code draft the entries, then run `claude auto-mode config` to confirm the change took effect.

## See also

* [Permission modes](/docs/en/permission-modes): what auto mode is, what it blocks by default, and which sessions start in it
* [Managed settings](/docs/en/server-managed-settings): deploy `autoMode` configuration across your organization
* [Permissions](/docs/en/permissions): allow, ask, and deny rules that apply before the classifier runs
* [All settings](/docs/en/settings-reference): every settings key, including `autoMode`
