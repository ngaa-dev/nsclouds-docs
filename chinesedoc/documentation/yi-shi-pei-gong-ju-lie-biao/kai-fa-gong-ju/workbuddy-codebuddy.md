---
icon: code
---

# WorkBuddy / CodeBuddy

WorkBuddy / CodeBuddy 是 AI Agent 与编程助手工具。它支持通过本地模型配置文件添加自定义模型，可以使用 OpenAI 兼容的 Chat Completions API 接入新流云 AI 网关模型。

## 1、安装 WorkBuddy / CodeBuddy

- 安装并登录 WorkBuddy / CodeBuddy。
- 至少打开一次项目目录，让应用创建本地配置目录。
- 前往新流云 AI 网关后台密钥管理页面获取 API Key。

## 2、配置自定义模型

{% stepper %}
{% step %}
选择「配置自定义模型」。
{% endstep %}

{% step %}
添加网关信息：

- **供应商**：自定义
- **接口地址**：`https://aillm.nscloud.ai/v1/chat/completions`
- **API Key**：填入你的 `sk-` 密钥
- **模型名称**：填写对应模型，例如 `deepseek-v4.1-flash`
- **高级配置**：勾选工具调用、图片输入等（按需勾选其他）
{% endstep %}

{% step %}
点击「测试连接」，提示连接成功后保存。
{% endstep %}

{% step %}
在对话下拉列表中选择刚刚添加的自定义模型，即可正常使用。
{% endstep %}
{% endstepper %}
