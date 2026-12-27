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

如果你已经安装了 Claude Code，只需修改以下环境变量即可。API Key 在 [https://aillm.nscloud.ai](https://aillm.nscloud.ai) 中获取（以 deepseek 为例）。

## 1、Linux / Mac 用户

终端中执行：

```bash
export ANTHROPIC_BASE_URL="https://aillm.nscloud.ai/v1"
export ANTHROPIC_AUTH_TOKEN="<你的网关 API Key>"
export ANTHROPIC_MODEL="deepseek-flash[1m]"
export ANTHROPIC_DEFAULT_OPUS_MODEL="deepseek-flash[1m]"
export ANTHROPIC_DEFAULT_SONNET_MODEL="deepseek-flash[1m]"
export ANTHROPIC_DEFAULT_HAIKU_MODEL="deepseek-flash"
export CLAUDE_CODE_SUBAGENT_MODEL="deepseek-flash"
export CLAUDE_CODE_EFFORT_LEVEL="max"
export CLAUDE_CODE_AUTO_COMPACT_WINDOW="786432"
```

## 2、Windows 用户

PowerShell 中执行：

```powershell
$env:ANTHROPIC_BASE_URL="https://aillm.nscloud.ai/v1"
$env:ANTHROPIC_AUTH_TOKEN="<你的网关 API Key>"
$env:ANTHROPIC_MODEL="deepseek-flash[1m]"
$env:ANTHROPIC_DEFAULT_OPUS_MODEL="deepseek-flash[1m]"
$env:ANTHROPIC_DEFAULT_SONNET_MODEL="deepseek-flash[1m]"
$env:ANTHROPIC_DEFAULT_HAIKU_MODEL="deepseek-flash"
$env:CLAUDE_CODE_SUBAGENT_MODEL="deepseek-flash"
$env:CLAUDE_CODE_EFFORT_LEVEL="max"
$env:CLAUDE_CODE_AUTO_COMPACT_WINDOW="786432"
```

配置完成后执行（`/path/to/my-project` 替换为你的项目路径）：

```bash
cd /path/to/my-project
claude
```

{% hint style="info" %}
以上命令仅对当前终端会话及其启动的程序生效。需要长期使用时，Linux / macOS 可将 `export` 配置写入所用 Shell 的启动文件（如 `~/.bashrc` 或 `~/.zshrc`）；Windows 可在系统的用户环境变量中添加对应变量，然后重新打开终端。
{% endhint %}

## 3、从零安装 Claude Code

{% stepper %}
{% step %}
**安装 Claude Code**

先安装 Node.js 20+（官网或者 winget）：

```powershell
winget install OpenJS.NodeJS.LTS
```

<figure><img src="../../../../.gitbook/assets/claude-code-install-nodejs.png" alt="使用 winget 安装 Node.js"><figcaption><p>使用 winget 安装 Node.js</p></figcaption></figure>

安装 claude-code：

```bash
npm install -g @anthropic-ai/claude-code
```

<figure><img src="../../../../.gitbook/assets/claude-code-install.png" alt="安装 Claude Code"><figcaption><p>安装 Claude Code</p></figcaption></figure>

重启终端后校验版本：

```bash
claude --version
```

<figure><img src="../../../../.gitbook/assets/claude-code-version.png" alt="查看 Claude Code 版本"><figcaption><p>查看 Claude Code 版本</p></figcaption></figure>
{% endstep %}

{% step %}
**配置环境变量**

Linux / Mac 用户执行：

```bash
export ANTHROPIC_BASE_URL="https://aillm.nscloud.ai/v1"
export ANTHROPIC_AUTH_TOKEN="<你的网关 API Key>"
export ANTHROPIC_MODEL="deepseek-flash[1m]"
export ANTHROPIC_DEFAULT_OPUS_MODEL="deepseek-flash[1m]"
export ANTHROPIC_DEFAULT_SONNET_MODEL="deepseek-flash[1m]"
export ANTHROPIC_DEFAULT_HAIKU_MODEL="deepseek-flash"
export CLAUDE_CODE_SUBAGENT_MODEL="deepseek-flash"
export CLAUDE_CODE_EFFORT_LEVEL="max"
export CLAUDE_CODE_AUTO_COMPACT_WINDOW="786432"
```

Windows PowerShell 执行：

```powershell
$env:ANTHROPIC_BASE_URL="https://aillm.nscloud.ai/v1"
$env:ANTHROPIC_AUTH_TOKEN="<你的网关 API Key>"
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
**启动使用**

进入项目目录，执行 `claude` 命令即可开始使用：

```bash
cd /path/to/my-project
claude
```

<figure><img src="../../../../.gitbook/assets/claude-code-start.png" alt="Claude Code 启动界面示例"><figcaption><p>Claude Code 启动界面示例</p></figcaption></figure>

{% hint style="info" %}
截图用于展示操作界面，版本、模型和账号信息以实际配置为准。
{% endhint %}

提出需求，例如：`帮我创建一个静态的页面，打开后，是星空的动态效果`。

<figure><img src="../../../../.gitbook/assets/claude-code-prompt.png" alt="向 Claude Code 提出页面开发需求"><figcaption><p>向 Claude Code 提出页面开发需求</p></figcaption></figure>

Claude Code 生成 `starry-sky.html` 后，会说明生成结果及文件位置。

<figure><img src="../../../../.gitbook/assets/claude-code-result.png" alt="Claude Code 生成文件及功能说明"><figcaption><p>Claude Code 生成文件及功能说明</p></figcaption></figure>

使用浏览器打开生成的 HTML 文件，查看星空页面效果。

<figure><img src="../../../../.gitbook/assets/claude-code-preview.png" alt="浏览器预览星空页面效果"><figcaption><p>浏览器预览星空页面效果</p></figcaption></figure>
{% endstep %}
{% endstepper %}
