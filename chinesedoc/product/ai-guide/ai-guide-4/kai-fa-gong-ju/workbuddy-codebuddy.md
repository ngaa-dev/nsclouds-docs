---
icon: terminal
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

# WorkBuddy / CodeBuddy

## WorkBuddy / CodeBuddy

WorkBuddy / CodeBuddy 是 AI Agent 与编程助手工具。它支持通过本地模型配置文件添加自定义模型，可以使用 OpenAI 兼容的 Chat Completions API 接入新流云 AI 网关模型。

## 1、安装 WorkBuddy / CodeBuddy

* 安装并登录 WorkBuddy / CodeBuddy。
* 至少打开一次项目目录，让应用创建本地配置目录。
* 前往新流云 AI 网关后台密钥管理页面获取 API Key。

## 2、配置自定义模型

{% stepper %}
{% step %}
选择「配置自定义模型」。

<figure><img src="../../../../.gitbook/assets/workbuddy-custom-model.png" alt="打开 WorkBuddy 的配置自定义模型入口"><figcaption><p>打开 WorkBuddy 的配置自定义模型入口</p></figcaption></figure>
{% endstep %}

{% step %}
添加网关信息：

* **供应商**：自定义
* **接口地址**：`https://aillm.nscloud.ai/v1/chat/completions`
* **API Key**：填入你的 `sk-` 密钥
* **模型名称**：填写网关后台实际可用的模型 ID，例如 `deepseek-v4.1-flash`（与截图一致）
* **高级配置**：按模型实际能力勾选；截图中仅勾选「工具调用」。仅在模型支持图片时启用「图片输入」，使用本文 Chat Completions 接口时不要勾选「OpenAI Responses API」
{% endstep %}

{% step %}
点击「测试连接」，提示连接成功后保存。

<figure><img src="../../../../.gitbook/assets/workbuddy-connection.png" alt="填写网关信息并测试连接"><figcaption><p>填写网关信息并测试连接</p></figcaption></figure>
{% endstep %}

{% step %}
在对话下拉列表中选择刚刚添加的自定义模型。

<figure><img src="../../../../.gitbook/assets/workbuddy-model-select.png" alt="选择通过网关添加的自定义模型"><figcaption><p>选择通过网关添加的自定义模型</p></figcaption></figure>
{% endstep %}
{% endstepper %}

## 3、开始使用

发送一条消息（例如 `hello`），确认所选自定义模型能够正常返回结果。

<figure><img src="../../../../.gitbook/assets/workbuddy-chat.png" alt="使用网关自定义模型完成对话"><figcaption><p>使用网关自定义模型完成对话</p></figcaption></figure>

{% hint style="info" %}
以上截图以 WorkBuddy 为例。CodeBuddy 的入口名称和布局可能随版本不同，请在对应客户端中找到自定义模型设置，并填写相同的网关参数。
{% endhint %}
