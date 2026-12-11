---
icon: terminal
---

# Claude Code

如果你已经安装了 Claude Code，只需修改以下环境变量即可。API Key 在 <https://aillm.nscloud.ai> 中获取（以 deepseek 为例）。

## 1、Linux / Mac 用户

终端中执行：

```bash
export ANTHROPIC_BASE_URL="https://aillm.nscloud.ai/v1"
export ANTHROPIC_AUTH_TOKEN="<你的 DeepSeek API Key>"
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
$env:ANTHROPIC_AUTH_TOKEN="<你的 DeepSeek API Key>"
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

## 3、从零安装 Claude Code

{% stepper %}
{% step %}
**安装 Claude Code**

先安装 Node.js 20+（官网或者 winget）：

```powershell
winget install OpenJS.NodeJS.LTS
```

安装 claude-code：

```bash
npm install -g @anthropic-ai/claude-code
```

重启终端后校验版本：

```bash
claude --version
```

{% endstep %}

{% step %}
**配置环境变量**

Linux / Mac 用户执行：

```bash
export ANTHROPIC_BASE_URL="https://aillm.nscloud.ai/v1"
export ANTHROPIC_AUTH_TOKEN="<你的 API Key>"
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
$env:ANTHROPIC_AUTH_TOKEN="<你的 DeepSeek API Key>"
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

> 使用示例：向 Claude Code 下达指令，例如：`帮我创建一个静态的页面，打开后，是星空的动态效果`。AI 会直接生成 `starry-sky.html`，包含闪烁星星、流星、渐变夜空背景、响应式布局等效果，浏览器打开即可预览。

{% endstep %}
{% endstepper %}
