---
icon: claude
layout:
  width: default
  title:
    visible: false
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: true
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
  anchors:
    visible: true
---

# Claude Code

## Claude Code

If Claude Code is already installed, update the following environment variables. Create an API Key at [https://aillm.nscloud.ai](https://aillm.nscloud.ai). This example uses DeepSeek.

## 1. Linux / Mac users

Run in a terminal:

```bash
export ANTHROPIC_BASE_URL="https://aillm.nscloud.ai/v1"
export ANTHROPIC_AUTH_TOKEN="<YOUR_GATEWAY_API_KEY>"
export ANTHROPIC_MODEL="deepseek-flash[1m]"
export ANTHROPIC_DEFAULT_OPUS_MODEL="deepseek-flash[1m]"
export ANTHROPIC_DEFAULT_SONNET_MODEL="deepseek-flash[1m]"
export ANTHROPIC_DEFAULT_HAIKU_MODEL="deepseek-flash"
export CLAUDE_CODE_SUBAGENT_MODEL="deepseek-flash"
export CLAUDE_CODE_EFFORT_LEVEL="max"
export CLAUDE_CODE_AUTO_COMPACT_WINDOW="786432"
```

## 2. Windows users

Run in PowerShell:

```powershell
$env:ANTHROPIC_BASE_URL="https://aillm.nscloud.ai/v1"
$env:ANTHROPIC_AUTH_TOKEN="<YOUR_GATEWAY_API_KEY>"
$env:ANTHROPIC_MODEL="deepseek-flash[1m]"
$env:ANTHROPIC_DEFAULT_OPUS_MODEL="deepseek-flash[1m]"
$env:ANTHROPIC_DEFAULT_SONNET_MODEL="deepseek-flash[1m]"
$env:ANTHROPIC_DEFAULT_HAIKU_MODEL="deepseek-flash"
$env:CLAUDE_CODE_SUBAGENT_MODEL="deepseek-flash"
$env:CLAUDE_CODE_EFFORT_LEVEL="max"
$env:CLAUDE_CODE_AUTO_COMPACT_WINDOW="786432"
```

After configuration, run the following, replacing `/path/to/my-project` with your project path:

```bash
cd /path/to/my-project
claude
```

{% hint style="info" %}
These commands apply only to the current terminal session and programs started from it. For persistent configuration on Linux / macOS, add the exports to your shell startup file, such as `~/.bashrc` or `~/.zshrc`. On Windows, add the variables to user environment settings and reopen the terminal.
{% endhint %}

## 3. Install and configure Claude Code

{% stepper %}
{% step %}
**Install Claude Code**

Install Node.js 20+ from the official website or using winget:

```powershell
winget install OpenJS.NodeJS.LTS
```

<figure><img src="../../../../.gitbook/assets/claude-code-install-nodejs.png" alt="Install Node.js using winget"><figcaption><p>Install Node.js using winget</p></figcaption></figure>

Install claude-code:

```bash
npm install -g @anthropic-ai/claude-code
```

<figure><img src="../../../../.gitbook/assets/claude-code-install.png" alt="Install Claude Code"><figcaption><p>Install Claude Code</p></figcaption></figure>

Restart the terminal and check the version:

```bash
claude --version
```

<figure><img src="../../../../.gitbook/assets/claude-code-version.png" alt="Check the Claude Code version"><figcaption><p>Check the Claude Code version</p></figcaption></figure>
{% endstep %}

{% step %}
**Configure environment variables**

Run on Linux / Mac:

```bash
export ANTHROPIC_BASE_URL="https://aillm.nscloud.ai/v1"
export ANTHROPIC_AUTH_TOKEN="<YOUR_GATEWAY_API_KEY>"
export ANTHROPIC_MODEL="deepseek-flash[1m]"
export ANTHROPIC_DEFAULT_OPUS_MODEL="deepseek-flash[1m]"
export ANTHROPIC_DEFAULT_SONNET_MODEL="deepseek-flash[1m]"
export ANTHROPIC_DEFAULT_HAIKU_MODEL="deepseek-flash"
export CLAUDE_CODE_SUBAGENT_MODEL="deepseek-flash"
export CLAUDE_CODE_EFFORT_LEVEL="max"
export CLAUDE_CODE_AUTO_COMPACT_WINDOW="786432"
```

Run in Windows PowerShell:

```powershell
$env:ANTHROPIC_BASE_URL="https://aillm.nscloud.ai/v1"
$env:ANTHROPIC_AUTH_TOKEN="<YOUR_GATEWAY_API_KEY>"
$env:ANTHROPIC_MODEL="deepseek-flash[1m]"
$env:ANTHROPIC_DEFAULT_OPUS_MODEL="deepseek-flash[1m]"
$env:ANTHROPIC_DEFAULT_SONNET_MODEL="deepseek-flash[1m]"
$env:ANTHROPIC_DEFAULT_HAIKU_MODEL="deepseek-flash"
$env:CLAUDE_CODE_SUBAGENT_MODEL="deepseek-flash"
$env:CLAUDE_CODE_EFFORT_LEVEL="max"
$env:CLAUDE_CODE_AUTO_COMPACT_WINDOW="786432"
```
{% endstep %}

{% step %}
**Start using the tool**

Open your project directory and run `claude`:

```bash
cd /path/to/my-project
claude
```

<figure><img src="../../../../.gitbook/assets/claude-code-start.png" alt="Claude Code startup example"><figcaption><p>Claude Code startup example</p></figcaption></figure>

{% hint style="info" %}
Screenshots illustrate the interface. Versions, models, and account details depend on your configuration.
{% endhint %}

Describe a task, for example: `Create a static page showing an animated starry sky`.

<figure><img src="../../../../.gitbook/assets/claude-code-prompt.png" alt="Ask Claude Code to build a page"><figcaption><p>Ask Claude Code to build a page</p></figcaption></figure>

After generating `starry-sky.html`, Claude Code explains the result and file location.

<figure><img src="../../../../.gitbook/assets/claude-code-result.png" alt="Generated file and feature description"><figcaption><p>Generated file and feature description</p></figcaption></figure>

Open the generated HTML file in a browser to preview the starry sky.

<figure><img src="../../../../.gitbook/assets/claude-code-preview.png" alt="Browser preview of the starry sky"><figcaption><p>Browser preview of the starry sky</p></figcaption></figure>
{% endstep %}
{% endstepper %}
