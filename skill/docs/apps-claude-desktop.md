Source: https://support.claude.com/en/articles/10065433-install-claude-desktop

# Install Claude Desktop

The Claude desktop apps bring Claude's capabilities directly to your computer, allowing for seamless integration with your workflow.

## Availability

Claude Desktop is available on macOS, Windows, and Linux (beta). What you can do depends on your plan:

| **Feature**   | **Free** | **Pro** | **Max** | **Ultra** | **Team** | **Enterprise** |
| ------------- | -------- | ------- | ------- | --------- | -------- | -------------- |
| Chat          | ✅        | ✅       | ✅       | ✅         | ✅        | ✅              |
| Claude Code   |          | ✅       | ✅       | ✅         | ✅        | ✅              |
| Claude Cowork |          | ✅       | ✅       | ✅         | ✅        | ✅              |

## System Requirements

- macOS: macOS 13 (Ventura) or higher

- Windows: Windows 10 or higher

- Linux: Ubuntu 22.04 LTS+ or Debian 12 (bookworm)+, on x64 or arm64

## Installation steps for mac OS and Windows

1. Visit the **[Claude downloads page](https://claude.ai/download)**.

2. Select the appropriate version for your operating system:

  - For Mac users, find **macOS** and click "Download."

  - For Windows users, find **Windows** and click "Download."

Once the download is completed:

1. Open the file to complete installation.

2. Launch Claude from your Applications folder (Mac) or Start menu (Windows).

3. Sign in with your account to get started.

## Installation steps for Linux

### Install using apt

On Linux, you can install Claude Desktop from Anthropic’s apt repository rather than as a downloaded .deb file so that updates arrive through your system's normal package updates rather than in-app.

1. On Ubuntu or Debian, open a terminal and run:
​

```
sudo curl -fsSLo /usr/share/keyrings/claude-desktop-archive-keyring.asc https://downloads.claude.ai/claude-desktop/key.asc
echo "deb [signed-by=/usr/share/keyrings/claude-desktop-archive-keyring.asc] https://downloads.claude.ai/claude-desktop/apt/stable stable main" | sudo tee /etc/apt/sources.list.d/claude-desktop.list
sudo apt update && sudo apt install claude-desktop
```

2. Launch Claude from your applications menu, or run `claude-desktop` from a terminal, and sign in.

**Keeping Claude Desktop up to date on Linux**

The app doesn't update itself. Updates arrive with your system's regular package updates (`sudo apt update && sudo apt upgrade`).

### Install using file download

**Note:** Downloading the .deb will not opt you into regular package updates. We highly recommend that you install using apt, or set up the apt repo using the steps above.

If you can’t install Claude Desktop using apt, you can install it by downloading a .deb file instead:

1. Visit the **[Claude downloads page](https://claude.ai/download)**.

2. Find the .deb for your architecture (x64 or arm64) and click "Download."

3. From the folder you downloaded the .deb file, run: `sudo apt install ~/Downloads/claude-desktop_amd64.deb`

4. Launch Claude from your applications menu (or run `claude-desktop`), then sign in.

### Verify the download on Linux (optional)

Verify the signing key fingerprint before trusting it:

1. Run: `gpg --show-keys /usr/share/keyrings/claude-desktop-archive-keyring.asc`

2. Confirm the output matches: `31DD DE24 DDFA B679 F42D 7BD2 BAA9 29FF 1A7E CACE`

### Current limitations when you use Claude Desktop on Linux

- Computer use isn't available.

- Dictation in chats works, but the **Dictate a new chat message** shortcut isn't available. On Free, Pro, Max, and Ultra plans, you can use quick write (beta) to dictate in almost any app on X11. Learn more about **[using quick write in Claude Desktop](https://support.claude.com/en/articles/18981055)**.

- Quick Entry, the global hotkey, works on X11. On native Wayland, it relies on your desktop's GlobalShortcuts portal.

---

## Choose a release channel

Release channels are available on all plans, in Claude for Mac and Claude for Windows. It isn’t available on Linux, Microsoft Store installs, or on computers where your IT team has set a Claude policy.

A release channel sets which version of Claude Desktop you get when the app updates:

- **Stable:** The default. Gets new versions less often, after more testing, so it's more reliable. Fixes and new features can reach you a few days later than on Latest.

- **Latest:** Gets a new version about once a day, so fixes and new features reach you sooner. It can be less reliable than Stable.

### Change your release channel to Latest

To get new versions sooner, change your release channel to Latest:

1. Navigate to **Settings > Desktop app**.

2. Under **Release channel**, select "Latest."

The change applies to the computer you're using, the next time Claude Desktop checks for updates. To check right away, close Settings, then select **Claude > Check for Updates** on Mac or **Help > Check for Updates** on Windows. While you're on Latest, **About Claude** shows "latest" after the version number.

### Change your release channel to Stable

To change your release channel to Stable:

1. Navigate to **Settings > Desktop app**.

2. Next to **Release channel**, select "Stable."

**Important:** Going back to Stable doesn't replace the version you have. Claude Desktop only moves to newer versions, so you keep your Latest version until a newer Stable version comes out. Until then, you don't receive Stable updates, including urgent fixes, which can contain security fixes. If a Latest update has already downloaded, it still installs when you restart. Don't reinstall Claude Desktop to get back sooner, because reinstalling can put data stored on your computer at risk, especially on Windows.

## If you can't choose a release channel

- **Your computer is managed:** If your IT team has set any Claude policy on your computer, **Release channel** doesn't appear. Claude Desktop follows Stable, even if you chose Latest before.

- **You installed Claude for Windows with an older installer:** **Release channel** is grayed out. To change your release channel, reinstall Claude Desktop from the **[Claude downloads page](https://claude.ai/download)**. Reinstalling can put data stored on your computer at risk, so save anything you need first.

- **Your version is out of date:** Update to Claude Desktop 4.29.0 or later.

- **You use Claude Desktop on a cloud provider:** **Release channel** doesn't appear. Your IT team sets the channel. Learn more about **[the release channel setting](https://claude.com/docs/third-party/claude-desktop/configuration#releasechannel)**.

---

## Desktop extensions

Desktop extensions transform how you connect Claude to your desktop applications and data. Similar to browser extensions, these secure, installable packages let you:

- **Connect Claude to your desktop apps with one click**: Install extensions that integrate with your local files, calendars, emails, and messaging apps.

- **Access a curated directory of extensions**: Browse verified extensions directly within Claude Desktop, including options like filesystem access and iMessage.

- **Enjoy enterprise-ready security**: Extensions use code signing, encrypted storage for sensitive data like API keys, and enterprise policy controls.

To explore desktop extensions, navigate to **Settings > Desktop app** and select "Manage" next to **Extensions** (or **Settings > Extensions** in the older Settings layout) within the Claude Desktop app after installation.

**Note:** If you’re a developer who wants to list a desktop extension (a local MCP server for Claude Desktop) in the directory, submit it through the **[desktop extension submission form](https://clau.de/desktop-extention-submission)**. To submit a plugin or a remote connector instead, use the **[developer portal](https://claude.ai/directory/manage)**. See **[Submitting your plugin](https://claude.com/docs/plugins/submit)** for what each route accepts.

Read more about desktop extensions in our **[Getting Started with Local MCP Servers on Claude Desktop](https://support.claude.com/en/articles/10949351-getting-started-with-local-mcp-servers-on-claude-desktop)** article.

---

## Claude Cowork

Claude Cowork is available for all paid plans (Pro, Max, Ultra, Team, Enterprise) using the Claude Desktop app on macOS, Windows, and Linux (beta).

Users on paid Claude plans can access Cowork in Claude Desktop. Cowork brings Claude Code's agentic capabilities to a visual interface, allowing you to hand off complex, multi-step tasks without using a terminal.

**Note:** If your message box doesn’t show "Chat" and "Cowork" options, you have the new Claude experience. What Cowork does is available from any conversation, and tasks run in the cloud. Tasks that use files or apps on your computer need Claude Desktop open. Learn more in **[Claude Cowork and chat are one Claude](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude)**.

With Cowork, Claude can:

- Access your local files directly without manual uploads.

- Work on long-running tasks like research synthesis, file organization, and document generation.

- Coordinate parallel workstreams for complex projects.

- Deliver professional outputs like spreadsheets with working formulas and formatted presentations.

When Cowork runs code on your computer, it uses an isolated virtual machine. File reads and writes are limited to folders you connect, and network access follows your egress settings.

To learn more, see **[Get started with Cowork](https://support.claude.com/en/articles/13345190-get-started-with-cowork)**.

**Setup requirements for Claude Cowork and Unified Claude on Linux**

Cowork and Unified Claude on Linux has its own setup requirements. Before it can start, your machine needs:

- **About 25 GB of free disk space for the workspace image, and at least 8 GB of RAM.** The workspace uses 4 GB while it's running.

- **Virtualization (optional)**. With unified Claude, tasks run in the cloud, so virtualization isn't mandatory. It's only needed for Claude to run commands on your computer. To understand what runs on the local virtual machine, see this Trust Center article: **[Claude Cowork desktop security architecture overview](https://trust.anthropic.com/resources?s=2a7bbzo1lyymvdt551q7kl&name=claude-cowork-desktop-security-architecture-overview)**.

  - **Hardware virtualization (KVM).** Most computers support this, but it's sometimes turned off in firmware. If Cowork says virtualization isn't available, enable it in your BIOS or UEFI settings and restart.

  - **Permission to use virtualization.** Add yourself to the KVM group, then log out and back in: `sudo usermod -aG kvm $USER`

  - **QEMU and supporting packages.** Installing Claude with apt install pulls these in automatically.

    - If you installed the .deb file directly on x64, run `sudo apt install qemu-system-x86 ovmf virtiofsd`

    - On arm64, run `qemu-system-arm qemu-efi-aarch64 virtiofsd` instead


Source: https://support.claude.com/en/articles/12622703-deploy-claude-desktop-for-windows

# Deploy Claude Desktop for Windows

Administrators on Team or Enterprise plans can deploy Claude Desktop automatically across their organization to manage installations and updates centrally. We offer MSIX packages for Windows deployments via Microsoft Intune, SCCM, Group Policy, or PowerShell.

## Installation requirements

- For individual installations with full feature support including Claude Cowork, administrator privileges are required. Users will see a Windows UAC prompt during installation. Users without admin access can still install Claude, but Cowork on desktop will not be available. Access the user-friendly installer from **[our download page](https://claude.com/download)**.

- For silent deployment without user interaction, use the MSIX package directly with your enterprise management tool.

## Cowork desktop requirements

Claude Desktop for Windows requires the **[Virtual Machine Platform](https://support.microsoft.com/en-us/windows/enable-virtualization-on-windows-c5578302-6e43-4b4b-a449-8ced115f58e1)** to use Cowork. You can automate installation of this feature via most endpoint management solutions, but you may also run the following command to install it manually:

```
Enable-WindowsOptionalFeature -Online -FeatureName VirtualMachinePlatform -All -NoRestart
```

The feature takes effect after the machine restarts. The `-NoRestart` flag suppresses the automatic restart for silent deployment, so schedule one through your management tool.

**Note:** You can run your endpoint detection and response (EDR) sensor in Cowork in beta. Learn more about **[running your EDR sensor in Claude Cowork](https://support.claude.com/en/articles/17828685-run-your-endpoint-detection-and-response-edr-sensor-in-claude-cowork)**.

## Download

- **[Claude MSIX (x64)](https://claude.ai/api/desktop/win32/x64/msix/latest/redirect)**

- **[Claude MSIX (arm64)](https://claude.ai/api/desktop/win32/arm64/msix/latest/redirect)**

## Installation commands

The Claude MSIX is packaged as a per-user application. `Add-AppxPackage` registers it for the current user only, while `Add-AppxProvisionedPackage` stages it machine-wide so it's available to every user on the device, including standard users without admin rights.

### Install for single user

```
Add-AppxPackage -Path "Claude.msix"
```

For more details, see Microsoft's **[Add-AppxPackage](https://learn.microsoft.com/en-us/powershell/module/appx/add-appxpackage?view=windowsserver2022-ps)** documentation.

### Install for all users (provisions machine-wide)

```
Add-AppxProvisionedPackage -Online -PackagePath "Claude.msix" -SkipLicense -Regions "all"
```

For more details, see Microsoft's **[Add-AppxProvisionedPackage](https://learn.microsoft.com/en-us/powershell/module/dism/add-appxprovisionedpackage?view=windowsserver2022-ps)** documentation.

## Deploy via MDM

**Important:** Because the MSIX is packaged per-user, uploading it to Intune as a line-of-business (LOB) app installs it in user context rather than machine-wide. The install fails for standard users without admin rights. For machine-wide deployment, run `Add-AppxProvisionedPackage` against the package instead—either pre-stage it on target devices before users sign in, or deliver the command through a Win32 app or PowerShell script wrapper. Intune LOB can't run this command on your behalf.

Claude Desktop can be deployed through various enterprise software distribution services. Choose the method that aligns with your organization's existing infrastructure:

- **[Microsoft Intune](https://docs.microsoft.com/en-us/windows/msix/desktop/managing-your-msix-deployment-intune)**

- **[Microsoft Endpoint Configuration Manager (SCCM)](https://learn.microsoft.com/en-us/windows/msix/desktop/managing-your-msix-deployment-mem-adminconsole)**

- **[Group Policy Software Installation](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/use-group-policy-to-install-software)**

- **[Deployment Image Servicing and Management (DISM.exe)](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/preinstall-apps-using-dism?view=windows-10)**

- **[PowerShell Scripts](https://learn.microsoft.com/en-us/windows/msix/desktop/powershell-msix-cmdlets)**

### Manage auto-updates alongside your MDM

By default, Claude Desktop checks for updates approximately every four hours and applies them automatically—independent of the version your MDM has assigned. To keep the in-app updater and your MDM from conflicting, choose one of these approaches before you deploy:

**Option 1: Your MDM manages versions.** Set the `disableAutoUpdates` policy to `1` and push new MSIX builds through your MDM on your own schedule. See **[Enterprise configuration for Claude Desktop](https://support.claude.com/en/articles/12622667-enterprise-configuration-for-claude-desktop)** for the policy location.

**Option 2: Claude Desktop manages versions.** Leave `disableAutoUpdates` unset. Deploy the MSIX once via a Win32-wrapped `Add-AppxProvisionedPackage` install, then use a custom detection script that checks `Get-AppxPackage -Name Claude` for a version greater than or equal to the one you provisioned. This keeps your MDM reporting **Installed** after the app self-updates. If no Claude policy is set on the computer, users can also switch to the Latest release channel. Learn more about **[choosing a release channel](https://support.claude.com/en/articles/10065433-install-claude-desktop#h_ac219b3bde)**.

## Configuration

To configure Claude Desktop settings such as auto-updates, extensions, and MCP servers, see **[Enterprise configuration](https://support.claude.com/en/articles/12622667-enterprise-configuration)**.

---

## Troubleshooting

### MSIX package not working with AppLocker?

By default, packaged apps may be restricted by AppLocker policies. Ensure your AppLocker rules allow MSIX packages, or add Claude Desktop to your allowed applications list. Consult your organization's security policies before making changes.

### "The parameter is incorrect" after MDM deployment

This usually means the in-app updater and your MDM have both registered the package, leaving duplicate entries under the `Claude` package family. Pick a single update owner using the guidance in **Manage auto-updates alongside your MDM** above.

### Install fails: "Administrator access is required to install Claude with full features," or error 0x80073D28

Claude Desktop for Windows includes a background service that runs Cowork's virtual machine, and Windows registers that service only when Claude is installed with administrator privileges.

- **Claude Setup (ClaudeSetup.exe):** if the administrator prompt is declined or the elevated install fails, Claude Setup shows "Administrator access is required to install Claude with full features" and exits. Users who can't get administrator approval are offered the choice to install Claude without Cowork instead.

- **MSIX deployed per user (for example, an Intune line-of-business app assigned to users, or Add-AppxPackage run without administrator rights):** Windows refuses the install with error 0x80073D28.

The MSIX package never installs without its Cowork service: either it registers completely, or the install fails.

To fix it, run Claude Setup with administrator approval on that device, or provision Claude machine-wide in system context with `Add-AppxProvisionedPackage`, as described in **Deploy via MDM**.

### “Installation failed: AddPackage failed with HRESULT 0x80073CF6”

This error means a previous Claude install or update on the device didn’t finish cleanly and left the package partially registered, so Windows can’t register the new one.

**Warning:** On a device in this state, the installer’s automatic repair removes the previous package’s local app data, including app settings, the saved sign-in, and any files saved only inside Cowork. Chat history and files in the user’s own folders aren’t affected.

To resolve it:

1. Restart the device. A pending removal often completes on restart.

2. Run the current installer elevated.

3. If the install fails again with the same error, **[contact Support](https://support.claude.com/en/articles/9015913-how-to-get-support)** and include the `ClaudeSetup.log` file from the user’s Temp folder. IT needs to recover the device in system context, and Support will provide the steps.

### Cowork reports missing HCS services or virtualization errors

If Cowork fails to start with an error like "Missing HCS services: HNS, vmcompute, vfpext," the Virtual Machine Platform service stack isn't registered on the machine, even if Claude installed successfully.

**To diagnose and fix:**

Check whether the feature is enabled and its services exist:

```
Get-WindowsOptionalFeature -Online -FeatureName VirtualMachinePlatform Get-Service vmcompute, hns
```

If the feature shows as disabled or the services are missing, re-enable it:

```
Enable-WindowsOptionalFeature -Online -FeatureName VirtualMachinePlatform -All
```

Restart the machine using **Restart**, not shut down and power on. With Windows Fast Startup enabled, a shutdown cycle can leave the virtualization services uninitialized.

If VMware or VirtualBox is also installed on the machine, confirm the Windows hypervisor is set to launch at boot. Run `bcdedit` from an elevated prompt and check that `hypervisorlaunchtype` reads `Auto`. If it doesn't, run `bcdedit /set hypervisorlaunchtype auto` and restart.

**Note:** Virtual machines and VDI environments without nested virtualization aren't supported, so Cowork can't run on these hosts. To see exactly which check is failing, go to **Help > Troubleshooting > Show Logs** in Claude Desktop and review `supported-features-info.json`.


Source: https://support.claude.com/en/articles/12611117-deploy-claude-desktop-for-macos

# Deploy Claude Desktop for macOS

Administrators on Team or Enterprise plans can deploy Claude Desktop automatically to manage installations and updates centrally. Claude Desktop installs to `/Applications` and updates automatically when new versions are released, unless disabled via enterprise policies.

## Available installation formats

- **`.pkg`** - Standard macOS installer package (recommended for enterprise)

- **`.dmg`** - Drag-and-drop installation

## Cowork requirements

Cowork will be installed automatically when you download and install Claude Desktop for macOS.

## Download

**[Universal (x64 or arm64) Claude PKG](https://claude.ai/api/desktop/darwin/universal/pkg/latest/redirect)**

The Universal build is compatible with both Intel and Apple Silicon machines and supports all Mac hardware.

## Deploy via MDM

Upload the PKG to your MDM solution (Jamf, Kandji, Microsoft Intune) and deploy to target machines.

## Configuration

To configure Claude Desktop settings such as auto-updates, extensions, and MCP servers, see the **[Enterprise Configuration](https://support.claude.com/en/articles/12622667-enterprise-configuration)** article.

## Troubleshooting

### Users cannot update Claude Desktop

Claude Desktop can be installed to either the user's Applications folder or the system Applications folder, which affects update permissions.

- `~/Applications` (user folder): Users can update without administrator privileges

- `/Applications` (system folder): Users need administrator access and write permissions to `/Applications`, `Claude.app`, and all contained files

For shared machines, disable auto-updates via enterprise policies and manage updates centrally through your MDM solution.


Source: https://support.claude.com/en/articles/12622667-enterprise-configuration-for-claude-desktop

# Enterprise configuration for Claude Desktop

Administrators on Team or Enterprise plans can control Claude Desktop through system policies.

On the Enterprise plan, owners can set several of these controls in Organization settings (beta), with no MDM tool. See **Manage Claude Desktop from Organization settings**.

**Note:** Enterprise policy controls at the user-machine level will override the in-app **[allowlist](https://support.claude.com/en/articles/12592343-enabling-and-using-the-desktop-extension-allowlist)**. If you want to use the allowlist, ensure `isDesktopExtensionEnabled` and `isDesktopExtensionDirectoryEnabled` are not set to "false" so the allowlist can populate the available registry.

---

## macOS enterprise configuration

Deploy configuration settings through your MDM solution using configuration profiles. Claude Desktop reads preferences from the domain `com.anthropic.claudefordesktop`. Use your MDM tool (Jamf Pro, Kandji, Microsoft Intune) to deploy configuration profiles to target machines or user groups. Configuration profiles allow you to manage Claude Desktop settings centrally without user intervention.

In Claude Duet for Mac, only computer use and folders follow this profile's computer use, folder, and organization limits. To limit who can sign in to the Mac app, deploy a separate profile. Learn more about **[managing Claude Duet for Mac](https://support.claude.com/en/articles/18942477#h_94c4e5f2cd)**.

**Configuration profile tools:**

- Built-in MDM profile editors (Jamf Pro, Kandji, Intune)

- **[ProfileCreator](https://github.com/profileCreator/ProfileCreator/)** - Profile management

- **[iMazing Profile Editor](https://imazing.com/profile-editor)** - Configuration profiles

---

## Windows enterprise configuration

Deploy configuration settings through your enterprise management solution using **[Group Policy](https://learn.microsoft.com/en-us/previous-versions/windows/desktop/policy/group-policy-objects)** or Intune policies. Settings can be configured at machine-wide (HKLM) or per-user (HKCU) level. If any setting is configured at the machine level, Claude Desktop ignores all user-level settings, including ones that aren't set at the machine level.

```
# Set machine-wide settings (recommended)
if (-not (Test-Path "HKLM:\SOFTWARE\Policies\Claude")) { New-Item -Path "HKLM:\SOFTWARE\Policies\Claude" -Force }
Set-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Claude" -Name "disableAutoUpdates" -Value 0 -Type DWord
Set-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Claude" -Name "autoUpdaterEnforcementHours" -Value 72 -Type DWord
Set-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Claude" -Name "isDesktopExtensionEnabled" -Value 1 -Type DWord
Set-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Claude" -Name "isDesktopExtensionDirectoryEnabled" -Value 1 -Type DWord
Set-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Claude" -Name "isLocalDevMcpEnabled" -Value 1 -Type DWord
Set-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Claude" -Name "isClaudeCodeForDesktopEnabled" -Value 1 -Type DWord
```

---

## Enterprise policy options

| **Key**                              | **Type**        | **Default**  | **Description**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| ------------------------------------ | --------------- | ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `allowedWorkspaceFolders`            | string[] (JSON) | Unrestricted | Filepath or filepaths the user can mount to Cowork<br>Enterprise plan: also available in Organization settings.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `autoUpdaterEnforcementHours`        | Integer (1-72)  | 72           | Hours before forcefully restarting Claude to apply a prepared update<br>Enterprise plan: also available in Organization settings.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `disableAutoUpdates`                 | Boolean         | false        | Disable automatic updates. Set this when your MDM manages Claude Desktop versions; leave unset to let the app self-update after a one-time provisioned install. See **[Deploy Claude Desktop for Windows](https://support.claude.com/en/articles/12622703-deploy-claude-desktop-for-windows)**.<br>Enterprise plan: also available in Organization settings.                                                                                                                                                                                                                                                                                                                                   |
| `disableConnectorSignInInApp`        | Boolean         | false        | When true, a connector sign-in started in Claude Desktop finishes in the browser. When false, Claude Desktop can finish it in the app. This setting does not cover a sign-in that a local Code session or Cowork task runs for its own MCP server. A misspelled value counts as true. Quit and reopen Claude Desktop after a change. Requires Claude Desktop 2.26454.0 or later.                                                                                                                                                                                                                                                                                                               |
| `effortLevel`                        | string          | null         | Sets the default effort level (`low`, `medium`, `high`, `xhigh`, or `max`) for Claude Code sessions in Claude Desktop. The managed value applies fresh at the start of every session, even if someone changed the effort level from the picker in an earlier session. Requires Claude Desktop version 1.25927.0 or later. Doesn't apply to Cowork sessions in Claude Desktop.                                                                                                                                                                                                                                                                                                                  |
| `forceLoginOrgUUID`                  | string / array  | null         | Require login to belong to a specific organization. Accepts a single UUID string, which also pre-selects that organization during login, or an array of UUIDs where any listed organization is accepted without pre-selection. Login fails if the authenticated account does not belong to a listed organization. To list more than one organization, see **Set forceLoginOrgUUID for multiple organizations** below.                                                                                                                                                                                                                                                         |
| `isClaudeCodeForDesktopEnabled`      | Boolean         | true         | Enable Claude Code access in desktop                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `isDesktopExtensionEnabled`          | Boolean         | true         | Enable/disable extensions<br>Enterprise plan: also available in Organization settings.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `isDesktopExtensionDirectoryEnabled` | Boolean         | true         | Enable extension directory access<br>Enterprise plan: also available in Organization settings.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `isLocalDevMcpEnabled`               | Boolean         | true         | Enable local MCP servers<br>Enterprise plan: also available in Organization settings.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `secureVmFeaturesEnabled`            | Boolean         | true         | Enable **[Cowork](https://support.claude.com/en/articles/13345190-getting-started-with-cowork)** tasks that run on the user's computer. Tasks that run in the cloud aren't affected. To turn those off, owners use Organization settings, such as the Cowork in the cloud setting and the Chat and Cowork unified setting.                                                                                                                                                                                                                                                                                                                                                                     |
| `coworkEDRIntegration`               | string          | Not set      | Full path of your EDR vendor's signed sensor package on the user's computer (beta). If it isn't set, no package is installed. On Windows, set this under `HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Claude`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `coworkEDRIntegrationVendor`         | string          | Not set      | Your EDR vendor's ID, in lowercase. On Windows, set this under `HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Claude`. Learn more about **[running your EDR sensor in Claude Cowork](https://support.claude.com/en/articles/17828685-run-your-endpoint-detection-and-response-edr-sensor-in-claude-cowork)**.                                                                                                                                                                                                                                                                                                                                                                                           |
| `computerUseEnabled`                 | Boolean         | Not set      | Set to false to turn off computer use on this computer, for every account. This doesn't turn off folders in Claude Duet for Mac. True doesn't turn it on. Requires Claude Desktop version 5.1231.0 or later. On Windows, set it as a `DWORD` value of `0` under `HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Claude`. While `HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Claude` holds any value, Claude Desktop doesn't read `HKEY_CURRENT_USER\SOFTWARE\Policies\Claude`. Before you deploy it, see **Keep computer use off on a computer** in **[Set up computer use for Team and Enterprise plans](https://support.claude.com/en/articles/18483812-set-up-computer-use-for-team-and-enterprise-plans)**. |
| `quickWriteEnabled`                  | Boolean         | Not set      | Set to true to allow quick write on this computer, or false to turn it off. True doesn't turn it on for anyone. If the computer has any Claude Desktop device policy and this key isn't set, quick write is off. See **Control quick write** below. Requires Claude Desktop 19.28495.0 or later.                                                                                                                                                                                                                                                                                                                                                                              |

Setting any Claude Desktop policy key hides the **Release channel** setting, and that device follows Stable. A device already on Latest keeps its version until a newer Stable version comes out. Learn more about **[choosing a release channel](https://support.claude.com/en/articles/10065433-install-claude-desktop#h_ac219b3bde)**.

**Note:** If your policy template doesn't list `disableConnectorSignInInApp`, add the key by hand. If your MDM profile holds only app-behavior keys like this one, a user's or bootstrap server's value for another one (such as `disableAutoUpdates`) is ignored. Put all the keys you use in the profile.

---

## Control quick write (beta)

Quick write lets people on Free, Pro, Max, and Ultra plans hold a key to dictate in almost any app, or ask Claude to write for them. This policy covers people who use a personal Free, Pro, Max, or Ultra account on a managed computer.

On a computer with a Claude Desktop device policy, quick write is off unless that policy sets quickWriteEnabled to true. On other computers, it's available to people on the Free, Pro, Max, and Ultra plans. A value of false from any source turns it off. Setting true doesn't turn it on for anyone, and doesn't make it available on the Team or Enterprise plans.

- **macOS:** Add `quickWriteEnabled` as a Boolean in a configuration profile for `com.anthropic.claudefordesktop`.

- **Windows:** Set `quickWriteEnabled` as a `REG_DWORD` (`1` for true, `0` for false) under `HKLM\SOFTWARE\Policies\Claude`.

- **Linux:** Set `quickWriteEnabled` in `/etc/claude-desktop/managed-settings.json`.

The change takes effect the next time Claude Desktop starts. A policy that Claude Desktop can't read also leaves quick write off.

When quick write is off, its section in Settings is hidden, the keys stop working, and no requests are sent. Other voice features in Claude Desktop are unaffected. Nothing saved is deleted. If the policy later allows quick write, the person's **Dictate anywhere** setting and "Always" answers apply again without a new prompt.

---

## Manage Claude Desktop from Organization settings (beta)

On the Enterprise plan, owners can set these Claude Desktop controls in Organization settings (beta), with no MDM tool needed, unless you need what an MDM key adds.

- **Turn off “Auto-updates” in [Organization settings > Capabilities](https://claude.ai/admin-settings/capabilities):** Claude Desktop stops checking for and downloading updates. Users can still update from the app menu, and a downloaded update still installs.

- **Allow workspace folders in [Organization settings > Capabilities](https://claude.ai/admin-settings/capabilities):** Choose “Allow only the folders on the list,” or turn it off to allow none. Mark a folder “Read only” and Claude’s file tools can’t change files there.

  - **Limitations:** “Read only” covers Claude’s file tools only. In the Code tab, commands, MCP servers, and hooks can still change those folders and reach others, and it’s ignored on folders holding Claude Desktop’s own data, such as a home folder. It doesn’t apply over SSH to Windows. Each computer uses its own OS list, and SSH sessions use the list of the computer they start from. WSL and localhost SSH are blocked when folders are limited. Missing folders aren’t created.

- **Turn off “Allow local MCP servers” ([Organization settings > Plugins > Connectors](https://claude.ai/admin-settings/connectors)):** Local MCP servers that users add don’t start. Desktop extensions can still run local servers, so also choose “Block all desktop extensions” to stop those.

- **Choose “Block all desktop extensions” ([Organization settings > Plugins > Connectors](https://claude.ai/admin-settings/connectors)):** Installed extensions stop working and none can be installed.

If a policy on the computer sets the matching key, the policy wins on that computer, even if it’s less strict. For Auto-updates, `autoUpdaterEnforcementHours` counts too. Folder, local MCP server, and extension settings apply only while a member is working in your organization. The auto-update setting applies across every organization they belong to. None of these settings apply to a personal account. These settings need Claude Desktop 4.29.0 or later.

To limit Claude Desktop to accounts in your organization, set `forceLoginOrgUUID` through MDM or use tenant restrictions. Learn more about **[tenant restrictions](https://support.claude.com/en/articles/13198485-enforce-network-level-access-control-with-tenant-restrictions)**.

---

## Set `forceLoginOrgUUID` for multiple organizations

To accept more than one organization, set `forceLoginOrgUUID` to a JSON array of organization UUIDs, saved as a single string value.

**Windows**

Use a string value (REG_SZ) whose data is the JSON text. Don’t use a multi-string value (REG_MULTI_SZ).

```
if (-not (Test-Path "HKLM:\SOFTWARE\Policies\Claude")) { New-Item -Path "HKLM:\SOFTWARE\Policies\Claude" -Force }
New-ItemProperty -Path 'HKLM:\SOFTWARE\Policies\Claude' -Name forceLoginOrgUUID -PropertyType String -Value '["<uuid-1>","<uuid-2>"]' -Force
```

**macOS**

In your configuration profile for the `com.anthropic.claudefordesktop` domain, set the key as a string that contains the JSON text:

```
<key>forceLoginOrgUUID</key>
<string>["<uuid-1>","<uuid-2>"]</string>
```

Claude Desktop reads this setting when it launches. After you change it, quit and reopen Claude Desktop. To check the value the app read, go to **Help > Troubleshooting > Generate Diagnostic Report**.


Source: https://support.claude.com/en/articles/12626668-use-quick-entry-with-claude-desktop-on-mac

# Use quick entry with Claude Desktop on Mac

Quick entry is a redesigned experience for Claude Desktop on Mac that lets you access Claude instantly from anywhere on your computer. With quick entry, you can start chats, capture screenshots, share application windows, and use voice dictation to interact with Claude without navigating away from your current task.

Quick entry is available to all Claude users (Free, Pro, Max, Ultra, Team, and Enterprise plans) using Claude Desktop on macOS.

## Key features

Quick entry includes three main capabilities:

- **Instant access**: Double-tap the Option key to open Claude from any app.

- **Visual context**: Capture screenshots or click application windows to share what you're working on.

- **Voice input**: Press Caps Lock to dictate your message to Claude with real-time transcription.

## System requirements

To use quick entry, you need:

- macOS 12 or later for quick entry features

- macOS 14 or later for voice dictation

- Claude Desktop installed and running (can be in the background)

## Setting up quick entry

When you first open the updated version of Claude Desktop, you'll see a prompt to enable quick entry shortcuts.

### Enable the chat shortcut

1. Check the box for **Turn on shortcut** in the quick entry prompt.

2. Click "Continue."

3. Double-tap the Option key to test the shortcut.

4. Moving forward, manage this in **Settings > Desktop app** (or **Settings > System**, under **This computer**, in the older Settings layout).

Once enabled, double-tapping Option will open a text box where you can type your message and start a new chat. You can also click "New chat" to see your five most recent conversations.

### Enable the Dictate a new chat message shortcut (optional)

The voice dictation shortcut is disabled by default because it takes over your Caps Lock key.

To enable voice dictation:

1. Check the box for **Turn on shortcut** in the voice dictation prompt.

2. Click "Continue."

3. Press Caps Lock once to start dictating.

4. Press Caps Lock again when you're finished speaking.

5. Click the arrow to send your transcribed message to Claude.

6. Moving forward, manage this in Settings > Desktop app (or Settings > System, under This computer, in the older Settings layout).

## Using quick entry

### Start a quick conversation

1. Double-tap the Option key from any application.

2. Type your message in the text box that appears.

3. Click the arrow icon or press Enter to send your message to Claude.

### Capture a screenshot

1. Open quick entry by double-tapping the Option key.

2. A "Drag to take a screenshot" prompt will appear by your cursor.

3. Click and drag to select the area of your screen you want to screenshot.

4. The screenshot will be attached to your message to Claude.

### Share an application window

1. Open quick entry by double-tapping the Option key.

2. Click an application window to attach its contents to your message.

3. Add any additional context or questions.

4. Send your message to Claude.

### Use voice dictation

1. Press Caps Lock to start dictating (if enabled).

2. Speak your message—you'll see your words transcribed in real-time.

3. Press Caps Lock again to stop dictating.

4. Review your transcribed message.

5. Click the arrow to send it to Claude.

## Customizing shortcuts

You can customize quick entry shortcuts in your Claude Desktop settings.

1. Open Claude Desktop.

2. Go to **Settings > Desktop app** (or **Settings > System**, under **This computer**, in the older Settings layout).

3. Choose from the following next to **Quick access shortcut**:

  - Double-tap Option (default)

  - Option + Space

  - Custom keyboard shortcut

4. Click the dropdown next to **Dictate a new chat message** to:

  - Enable Caps Lock for voice input

  - Set a custom keyboard shortcut

  - Disable the shortcut entirely

## Permissions

Quick entry requires certain macOS permissions to function:

- **Screen recording**: Required to capture screenshots and share application windows.

- **Accessibility**: Required for quick entry functionality.

- **Speech recognition**: Required for voice dictation (macOS 14+ only).

You can review or change these permissions in System Settings > Privacy & Security.

## Common use cases

Quick entry is designed for moments when you need Claude's help without breaking your flow:

- **Code review**: Share error messages or application windows directly with Claude for debugging assistance.

- **Quick answers**: Get instant assistance from Claude without switching away from your current task.

- **Research and writing**: Capture screenshots while browsing and ask contextual questions.

- **Brainstorming**: Use voice dictation for hands-free ideation while thinking or moving around.

## FAQ

### Do I need to keep Claude Desktop open to use quick entry?

Yes. Claude Desktop needs to be running on your Mac, but it can run in the background. You don't need to have the Claude window visible.

### Can I use quick entry on Windows?

No. Quick entry is currently only available for macOS users. Windows users can still access Claude Desktop, but without the quick entry features. On Free, Pro, Max, and Ultra plans, you can use quick write (beta) to dictate or ask Claude to write in almost any app. Learn more about **[using quick write in Claude Desktop](https://support.claude.com/en/articles/18981055)**.

### Is my voice recorded when I use dictation?

Voice dictation transcribes your speech to text in real-time. The transcribed text is sent to Claude as part of your message, just like any other text input.

### Can I disable quick entry after enabling it?

Yes. You can disable quick entry shortcuts at any time in **Settings > Desktop app** (or **Settings > System**, under **This computer**, in the older Settings layout). You can turn off the quick access shortcut, the **Dictate a new chat message** shortcut, or both.

### What if the shortcuts conflict with other apps?

You can customize the quick access shortcut to use Option + Space or create a custom keyboard shortcut that doesn't conflict with your other applications. The **Dictate a new chat message** shortcut can use Caps Lock or a custom keyboard shortcut, or be disabled.


Source: https://support.claude.com/en/articles/14729294-open-claude-desktop-with-a-link

# Open Claude Desktop with a link

Claude for macOS, Windows, and Linux respond to the `claude://` URL scheme, much like a browser responds to the `https://` scheme. You can use these links from a website, a script, or another app to open Claude Desktop and jump straight to a chat, a Cowork session, or a Code session.

This article lists the link formats Claude Desktop supports and the parameters each one accepts.

## How deep links work

When your operating system opens a `claude://` URL, it hands the URL to Claude. If the app isn't running, macOS, Windows, and Linux will launch it first. Claude then reads the path and query parameters and navigates to the right place inside the app.

All parameter values must be URL-encoded. Prompt text passed in `q` is truncated to roughly 14,000 characters.

---

## Start a new chat

```
claude://claude.ai/new
claude://claude.ai/new?q=Summarize%20this%20week%27s%20release%20notes
```

Opens a new chat in Claude Desktop. If you include `q`, the prompt field is prefilled with that text so you can review and send it.

| **Parameter** | **Required** | **Description**                      |
| ------------- | ------------ | ------------------------------------ |
| `q`           | No           | Text to prefill in the prompt field. |

---

## Open an existing chat or project

```
claude://claude.ai/chat/{conversation-id}
claude://claude.ai/project/{project-id}
```

Opens a specific chat or project by its ID. The ID is the UUID you see at the end of the chat or project URL in Claude. If the ID is missing or invalid, Claude opens your recent chats or your projects list instead.

---

## Start a Claude Code session

```
claude://code/new
claude://code/new?q=Fix%20the%20failing%20test&folder=%2FUsers%2Fme%2Frepo
```

Opens Claude Code in Claude Desktop with the composer prefilled. Use this for "Open in Claude Code" buttons in your own tools.

| **Parameter** | **Required** | **Description**                                                                                                                                              |
| ------------- | ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `q`           | No           | Text to prefill in the composer. prompt is accepted as an alias.                                                                                             |
| `folder`      | No           | Absolute path to use as the working directory. Claude Desktop asks you to confirm the folder before it's used. Only the first folder value is applied today. |
| `file`        | No           | Absolute path to a file to attach. Accepted but not currently supported.                                                                                     |

**Note:** Any folder supplied through a link is treated as untrusted. Claude Desktop always shows a confirmation dialog before adopting it as the working directory, even if you've trusted that folder before.

---

## Start a Claude Cowork session

```
claude://cowork/new
claude://cowork/new?q=Draft%20the%20Q2%20update&folder=%2FUsers%2Fme%2Fdocs&file=%2FUsers%2Fme
%2Fdocs%2Fnotes.md
```

Opens a new Cowork session with the composer prefilled. Use this for "Open in Claude Cowork" buttons in your own tools.

| **Parameter** | **Required** | **Description**                                                                                                                                     |
| ------------- | ------------ | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| `q`           | No           | Text to prefill in the composer.                                                                                                                    |
| `folder`      | No           | Absolute path to a folder to attach. Repeat the parameter to attach more than one. Claude Desktop asks you to confirm each folder before it's used. |
| `file`        | No           | Absolute path to a file to attach. Repeat the parameter to attach more than one.                                                                    |

**Note:** Any folder supplied through a link is treated as untrusted. Claude Desktop always shows a confirmation dialog before adopting it as the working directory, even if you've trusted that folder before.

---

## Test a deep link

### On macOS

Open Terminal and run:

```
open "claude://claude.ai/new?q=Hello"
```

### On Windows

Open Command Prompt and run:

```
start "" "claude://claude.ai/new?q=Hello"
```

### On Linux

Open a terminal and run:

```
xdg-open "claude://claude.ai/new?q=Hello"
```


Source: https://support.claude.com/en/articles/18981055-use-quick-write-in-claude-desktop

# Use quick write in Claude Desktop

Quick write lets you hold a key, speak, and have your words typed at your cursor in almost any app. Two more keys ask Claude to write, edit, or answer right where you're working.

Quick write is in beta on the Free, Pro, Max, and Ultra plans. You need Claude Desktop 19.28495.0 or later on macOS 14 or later, Windows, or Linux with X11 (Wayland isn't supported).

## Set up quick write

To turn on quick write:

1. In Claude Desktop, go to **Settings > Desktop app** (or **Settings > System**, under **This computer**, in the older **Settings** layout).

2. Under **Quick write**, turn on **Dictate anywhere**.

3. Read the notice about what's sent, then click "Got it."

4. On macOS, allow **Accessibility** and **Microphone** access when asked.

While quick write is on, Claude checks which key you press, but doesn't keep what you type. To stop it, turn off **Dictate anywhere**.

## Use quick write

Click where you want text, hold a key, and let go when you're done.

- **Dictate:** Hold Right Command (macOS) or Right Ctrl (Windows and Linux) and speak. Your words are typed as you said them, or tidied up by Claude first if **Clean up dictation** is on. If there's nowhere to type, they're copied to your clipboard.

- **Write for me:** Tell Claude what you need, and it drafts or edits for you.

- **Speak:** Hold Right Command + Right Option (macOS) or Right Ctrl + Right Shift (Windows and Linux), then say what you want, such as "reply that Thursday works."

- **Type:** Hold Right Option (macOS) or Right Alt (Windows and Linux), then type your request.

To cancel, press Esc. If Claude is cleaning up your dictation, Esc types your words as you said them. Dictation stops by itself after two minutes.

Select text first to have Claude change it or answer a question about it. Replacements are plain text, so links, bold, and other formatting in the selection are lost.

Short new text is usually typed right away. Otherwise, you'll see a preview or an answer card.

Requests and cleaned-up dictations don't appear in chat history, but they count toward your usage limits. Claude can make mistakes, and text on your screen can steer it, so check the result. You're responsible for following the terms of the apps you use.

## Change your settings

Change or turn off keys in **Settings > Desktop app**, under **Quick write**. There you can also turn **Clean up dictation** on or off, add **Words to recognize**, pick a model, and list apps Claude should never type into.

## Your data

### What's sent

When you hold the key to dictate or speak to Claude, up to 30 of your Words to recognize are sent right away. Audio, including people speaking nearby, is sent after 0.7 seconds. With **Clean up dictation** on, your dictated words, your Words to recognize, and the kind of app are also sent to Claude.

A request to Claude includes:

- Your request

- Selected text, or the last text quick write inserted

- Anything you pasted into the typing field

- Window text you allowed

- Your Words to recognize

- Your account instructions

- The kind of app

- Your model choice

### What's kept

Audio isn't stored. Dictated text isn't either, unless Claude cleans it up or you then ask Claude to work on it. You can find and delete saved dictations in **Settings > Privacy**.

Your quick write list keeps each request or cleaned-up dictation, its source text, the response, date, kind of app, and kind of result until you delete it. It doesn't keep clipboard content, images, or window text.

We also keep a record of the full request or cleaned-up dictation, including anything you pasted and window text you allowed, for a limited time, even if you delete it from your list. Canceled requests may still be saved. Requests flagged by our safety systems can be kept longer, even if you delete them. Learn more about **[how long we store your data](https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data)**.

### Model training

Quick write requests and dictation aren't used to train our models, whatever your **Help improve our AI models** setting is, unless they're flagged for safety review. Content flagged for safety review is handled as described in the **[Privacy Center](https://privacy.claude.com/)**.

### Usage information

Claude Desktop records the outcome, key, kind of app, hold time, and character count, but never the app's name or what was said, selected, or written.

To see or delete requests in your list:

1. Navigate to **Settings > Privacy.**

2. Go to **Your data > Quick write > Manage**.

To get a copy of your quick write requests:

1. Navigate to **Settings > Privacy**.

2. Select "Export data."

Your export includes each request and cleaned-up dictation in your quick write list, with its source text, the response, date, kind of app, and kind of result. It doesn't include which model answered, clipboard content, window text, your Words to recognize, or your account instructions.

Your quick write settings, saved answers about reading windows, and Words to recognize are saved on your computer. They're shared by Claude accounts in the same computer user profile.

## Frequently asked questions

### Where doesn't quick write work?

It won't type into terminals, password managers, secure fields, apps on your never-type list, or anything that isn't a text field. In code editors, it offers a Copy button for text with more than one line.

In Claude Desktop, it doesn't work in previews or embedded pages, and only dictation works in artifacts and incognito chats.

In Google Docs, paste the text you want changed into the typing field.

### Can Claude see my screen?

Quick write doesn't take screenshots. With nothing selected, Claude may ask to read the window's text, and only does so if you say yes. "Always" covers every window of that app, or every page on that site. Window text can include other people's messages.

You can change your answers, or choose "Never," in settings.

Quick write is designed not to read password fields, clipboard entries a password manager marked hidden, or private windows in browsers it recognizes. On macOS and Windows, it never reads claude.ai or claude.com pages in your browser. Text you select there is still sent with your request.

### Why does nothing happen when I hold a key?

Hold a little longer without pressing other keys. Check that **Dictate anywhere** is on, the key isn't set to **Off**, Claude has microphone access, and you're online.

If you don't see Quick write in Settings, check your plan, update Claude Desktop, or ask whether your computer is managed. Learn more about **[controlling quick write on managed computers](https://support.claude.com/en/articles/12622667-enterprise-configuration-for-claude-desktop#h_4097e36d61)**.

### How is quick write different from quick entry?

Quick entry starts a chat with Claude from anywhere on your Mac. Quick write types at your cursor in the app you're using and doesn't start a chat. Learn more about **[using quick entry with Claude Desktop on Mac](https://support.claude.com/en/articles/12626668-use-quick-entry-with-claude-desktop-on-mac)**.


Source: https://support.claude.com/en/articles/12592343-enabling-and-using-the-desktop-extension-allowlist

# Enabling and using the desktop extension allowlist

The desktop extension allowlist is available for Owners and Primary Owners of Team and Enterprise plans.

This article introduces a desktop extension allowlist that Team and Enterprise plan Owners can use to manage their organization’s access to extensions.

## How to enable the allowlist

**Important:** If you’ve previously configured Enterprise policy controls at the user-machine level, these will override the in-app allowlist. Ensure both `isDesktopExtensionDirectoryEnabled` and `isDesktopExtensionEnabled` are not set to "false" so the allowlist can populate the available registry. Refer to our **[desktop enterprise configuration documentation](https://support.claude.com/en/articles/12622667-enterprise-configuration)** for more information.

The desktop extension allowlist is disabled by default, so an organization Owner will need to switch it on manually. Note that **users will be able to access all desktop extensions in the registry until you enable the allowlist.** To prevent this, ensure you activate the allowlist to block all desktop extensions by default, then add only the extensions your team needs access to.

**To turn on the allowlist:**

1. Open Claude Desktop.

2. Click your initials or name in the lower left corner.

3. Navigate to **Organization settings > Connectors**.

4. Switch to the "Desktop" tab.

5. Toggle **Allowlist** on.

On the Enterprise plan, you can also choose "Block all desktop extensions" under the allowlist switch, which turns off installed extensions, even those on your list, and stops new installs. Learn more in **[Enterprise configuration for Claude Desktop](https://support.claude.com/en/articles/12622667-enterprise-configuration-for-claude-desktop)**.

## What happens after enabling the allowlist?

Once the allowlist is enabled:

- The Claude desktop app turns off any installed desktop extensions that aren't on the allowlist. The extensions stay installed, and users see a message that lists the ones that were turned off.

- Users will no longer be able to install new desktop extensions that are not included within the allowlist.

- Users can only download extensions from the sanctioned in-app registry; they can no longer drag or click to install MCPBs.

Note that the allowlist does not guard against individuals tampering with local MCP file contents after installation.

Consider completing the allowlist setup during off-hours to minimize disruption to existing users. If a user's installed extension is turned off while the allowlist is being configured, it turns back on after you add it to the allowlist. This happens the next time the Claude desktop app checks the allowlist, and the user doesn't need to reinstall it.

Only extensions installed from the in-app registry turn back on this way. An extension that a user installed from a file stays turned off, even if you upload the same file as a custom extension. In that case, the user needs to install the allowlisted copy from the registry.

## Managing allowed extensions

After enabling the allowlist, you can choose which extensions to allow:

1. Navigate to Organization settings > Connectors and select the “Desktop” tab.

2. Click “Browse extensions” to view the list of available extensions.

3. Select the extension you want to add.

4. Click the “Add to your team” button.

5. The extension will appear in your allowlist.

If you want to remove an extension from the allowlist, click the “...” button and “Remove from allowlist.”

## Uploading custom extensions

You can also upload custom extensions to deploy across your organization via Organization settings > Connectors > Desktop.

**Note:** Ensure the name field in the manifest.json does not overlap with any existing MCPBs. All names for unique MCPBs / desktop extensions must be unique.

1. Click “Add custom extension”

2. This will open a filepicker; select the .mcpb file.

3. The extension will appear under **Custom team extensions**.

4. Click "...” then “Add to team” to add it to your allowlist and enable it for your team.

When you allowlist a custom extension, it's scoped to your specific organization and can't be used across other organizations. For more in-depth information about creating custom extensions with MCP Bundles (.mcpb), please refer to our **[desktop extension developer documentation](https://github.com/anthropics/mcpb)**.

## Updating custom extensions

We’ve also introduced the ability to update previously-installed custom extensions to new versions without having to remove and reinstall them.

You can update a new MCPB version by making changes to manifest.json, ensuring the version field for the update candidate is incremented from the current uploaded version, and that you leave the name value unchanged. Changing the name will create a new custom desktop extension rather than uploading a new version. Then navigate to the custom upload pane, select "Upload new version" via the kebab menu, and upload the new file.


Source: https://support.claude.com/en/articles/12702546-deploying-enterprise-grade-mcp-servers-with-desktop-extensions

# Deploying enterprise-grade MCP servers with desktop extensions

Desktop extensions are installable packages that run Model Context Protocol (MCP) servers locally on your machine. They provide Claude Desktop with secure access to your local resources, internal systems, and personal tools without the complexity of remote infrastructure.

With desktop extensions, you can deploy enterprise-grade MCP implementations with fine-grained admin controls. This article explains why desktop extensions are valuable for organizations and how to use them effectively.

## Why use desktop extensions?

### Seamless authentication

Desktop extensions operate within your corporate network boundaries, using the user’s existing authenticated context without requiring additional firewall rules or VPN configurations. They leverage existing SSO and browser sessions automatically with no token management required – credentials stay securely on user devices.

### Access internal resources

Desktop extensions connect to internal wikis, JIRA, Confluence, and other systems behind your firewall. They can query private databases and APIs without VPN configuration, connect to on-premises systems like SAP, Oracle, and custom applications, and access internal resources without exposing them on public infrastructure.

### Read and manipulate local resources

Desktop extensions provide access to local resources that remote connectors cannot reach. This includes direct filesystem access for code editing and Git operations, integration with locally installed tools like Docker, IDEs, and databases, control over desktop applications via local APIs, and hardware integration for specialized workflows.

### Instant deployment with minimal infrastructure overhead

One-click installation through Claude Desktop comes with no dependencies to manage. The built-in Node.js runtime is included, there’s no cloud infrastructure to provision, and updates are distributed directly through the extension marketplace.

### Enterprise-grade controls

Organization owners can upload custom extensions to their organization and control which desktop extensions their users have access to through the desktop extension allowlist. To learn more about managing desktop extensions in your organization, see Enabling and using the desktop extension allowlist.

## Enterprise use cases

**Multiple enterprises are building desktop extensions to serve a variety of use cases:**

- As secure proxies to internal MCP servers, giving them complete control over access, authentication, and audit logs while maintaining their zero-trust architecture.

- To give Claude access to internal documentation and knowledge bases.

- To connect to development tools and databases securely, and maintain complete control over authentication, authorization, and audit logging.

Desktop extensions eliminate the traditional tradeoff between security and usability—providing Claude with powerful capabilities while maintaining your enterprise security posture.


Source: https://support.claude.com/en/articles/10949351-getting-started-with-local-mcp-servers-on-claude-desktop

# Getting Started with Local MCP Servers on Claude Desktop

The Model Context Protocol (MCP) is an open protocol that enables seamless integration between LLM applications and external data sources and tools. With the introduction of desktop extensions, installing and managing local MCP servers has become significantly easier.

## Desktop Extensions

Desktop extensions provide a streamlined way to install and manage local MCP servers through single-click installable packages. Instead of manually configuring JSON files and managing dependencies, you can now install local MCP servers on your computer as easily as browser extensions.

**Note:** If you’re a developer who wants to list a desktop extension (a local MCP server for Claude Desktop) in the directory, submit it through the **[desktop extension submission form](https://clau.de/desktop-extention-submission)**. To submit a plugin or a remote connector instead, use the **[developer portal](https://claude.ai/directory/manage)**. See **[Submitting your plugin](https://claude.com/docs/plugins/submit)** for what each route accepts.

## Installing desktop extensions from the directory

1. Navigate to **Settings > Desktop app** and select "Manage" next to **Extensions** (or **Settings > Extensions** in the older Settings layout) on Claude Desktop.

2. Click “Browse extensions” to view our directory and click on any Anthropic-reviewed tools you want to use. Click "Install" on your desired extension.

3. Configure any required settings (like API keys) through the user-friendly interface.

4. The extension will automatically be available in your conversations.

## Installing custom desktop extensions

1. Navigate to **Settings > Desktop app** and select "Manage" next to **Extensions** (or **Settings > Extensions** in the older Settings layout) on Claude Desktop.

2. Click “Advanced settings” and find the **Extension Developer** section.

3. Click “Install Extension…”

4. Select the .mcpb file and follow the prompts to install.

## Admin Controls for Desktop Extensions

Owners and Primary Owners of Team and Enterprise plans can manage team access to desktop extensions using two controls:

1. Enable or disable public desktop extensions depending on your organization’s security standards.

2. Upload custom desktop extensions and make them available to your team for one-click install.

These controls allow organizations to fully customize their registries by adding only the extensions the team needs to access, and removing any others.

### Enabling/disabling specific extensions on Team and Enterprise plans

Owners and Primary Owners of Team and Enterprise organizations can manage which desktop extensions are enabled for your organization and accessible to other members via Claude Desktop. See [Enabling and using the desktop extension allowlist](https://support.claude.com/en/articles/12592343-enabling-and-using-the-desktop-extension-allowlist)

for specific instructions.

### Create and upload custom extensions for your organization

Custom desktop extensions uploads allow Team and Enterprise plans to leverage organization-specific workflows that aren’t available in the public directory. After creating a custom desktop extension, Owners and Primary Owners can navigate to **Settings > Desktop app**, select "Manage" next to **Extensions** (or **Settings > Extensions** in the older Settings layout), and click "Advanced settings" to access the **Extension Developer** section:

Click “Install Extension…” and select the .mcpb file. Follow the prompts to install and configure your custom desktop extension. For more in-depth information, please refer to our [desktop extension developer documentation](https://github.com/anthropics/mcpb).

## Enterprise Policy Controls

**Note:** Enterprise policy controls at the user-machine level will override any in-app controls (blocklist and allowlist). If you want to use an in-app control, ensure `isDesktopExtensionEnabled` and `isDesktopExtensionDirectoryEnabled` are not set to "false" so the allowlist can populate the available registry.

For controlling desktop extensions through system policies, please refer to our [desktop enterprise configuration documentation](https://support.claude.com/en/articles/12622667-enterprise-configuration).

## Troubleshooting desktop extension installation issues

### Extension won't install

- Ensure you're running the latest version of Claude Desktop.

- Check that the extension file isn't corrupted by re-downloading it.

- Verify you have sufficient disk space for the installation.

### Extension appears installed but tools aren't available

- Restart Claude Desktop to refresh the extension registry.

- Check the extension's configuration settings for missing required fields.

- Verify any API keys or authentication credentials are entered correctly.

### Extension configuration issues

- Navigate to **Settings > Desktop app** and select "Manage" next to **Extensions** (or **Settings > Extensions** in the older Settings layout), then click on the extension to review its settings.

- Ensure all required configuration fields are completed.

- Check that file paths (if applicable) point to existing directories you have access to.

### Permission or security errors

- On macOS, check System Preferences > Security & Privacy if you receive security warnings.

- On Windows and Linux, ensure Claude Desktop has necessary permissions to access required directories.

- For enterprise environments, verify that desktop extensions are enabled through your organization's policies.

## Developer FAQ

### How do I check if my MCP servers are properly connected in Claude Desktop?

Click the "+" button on bottom the chat box within Claude Desktop, then select "Connectors." This will show you connected MCP servers and their tools. Alternatively, go to the **Local MCP servers** section of the Extensions page (**Settings > Desktop app**, then "Manage" next to **Extensions**), or to **Settings > Developer**, under **This computer**, in the older Settings layout, to see connection status and look at the logs for any MCP servers.

Log files are in `~/Library/Logs/Claude` on macOS and `%LOCALAPPDATA%\Claude\logs` on Windows. `mcp.log` covers connections, and `mcp-server-NAME.log` holds each server’s errors.

### How do I convert my existing MCP server to a desktop extension?

1. Add a manifest.json file to your MCP server directory with the required metadata.

2. Package it using the `mcpb pack` command.

3. See the [MCPB documentation](https://github.com/anthropics/mcpb) for detailed instructions.

### What programming languages are supported for desktop extensions?

Desktop extensions support Node.js, Python, and binary MCP servers. Claude Desktop includes a built-in Node.js environment, so Node.js installation isn't required.

### How do I handle sensitive configuration like API keys?

Mark configuration fields as "sensitive": true in your manifest.json. Claude Desktop will automatically encrypt these values using the operating system's secure storage (Keychain on macOS, Credential Manager on Windows, and your distro’s keychain manager on Linux).

### Can I distribute my custom desktop extension privately?

Yes, you can share .mcpb files directly with specific users or teams. For broader distribution, you can submit extensions to the official directory.

### How do I debug issues with my desktop extension?

Enable debug logging in Claude Desktop settings, check the extension logs in the Extensions settings panel, and refer to the MCP debugging guide for protocol-specific troubleshooting.

### What happens when my extension needs updates?

Extensions from the official directory update automatically by default. For privately distributed extensions, users will need to install updated .mcpb files manually.

## Interested in learning more about MCP?

For more in-depth information on building your own MCP clients and servers, we recommend reviewing the following resources:

- [MCP Quickstart Guide](https://modelcontextprotocol.io/docs/getting-started/intro) - A step-by-step tutorial perfect for getting started with basic MCP integration.

- [Model Context Protocol Github](https://github.com/modelcontextprotocol) - Contains the complete technical documentation, code examples, and implementation guides.

- [Guide to debugging MCP integrations](https://modelcontextprotocol.io/docs/tools/debugging) - Troubleshooting tips and solutions for common implementation challenges.

If you need further guidance, visit our guide on [How to Get Support](https://support.claude.com/en/articles/9015913-how-to-get-support) for additional support options.
