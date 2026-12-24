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

# OpenCode

## &#x20;OpenCode

OpenCode 是一个开源 AI 编程助手，提供终端、网页等运行形式。

## 1、从现有安装迁移到新流云 AI 网关

{% stepper %}
{% step %}
执行升级，将 OpenCode 升级至最新版本（要求 `>= v1.18.30`）：

```bash
opencode upgrade
```
{% endstep %}

{% step %}
启动 OpenCode：

```bash
opencode
```
{% endstep %}

{% step %}
在输入框输入 `/connect`，然后输入 `custom`（自定义供应商）并选择供应商。
{% endstep %}

{% step %}
填入网关地址：`https://aillm.nscloud.ai/v1`。
{% endstep %}

{% step %}
填入你的网关 API Key（`sk-` 开头，在新流云网关后台密钥管理页面获取）。

<figure><img src="../../../.gitbook/assets/opencode-api-key.png" alt="在 OpenCode 中输入网关 API Key"><figcaption><p>在 OpenCode 中输入网关 API Key</p></figcaption></figure>
{% endstep %}

{% step %}
选择网关内对应的模型（如 `deepseek-flash` / `deepseek-v4-pro`）。

<figure><img src="../../../.gitbook/assets/opencode-model.png" alt="在 OpenCode 中选择模型"><figcaption><p>在 OpenCode 中选择模型</p></figcaption></figure>
{% endstep %}
{% endstepper %}

## 2、从零安装 OpenCode

{% stepper %}
{% step %}
**安装 OpenCode**

前往官方下载页面安装或升级：[https://opencode.ai/zh/download](https://opencode.ai/zh/download)

> 为避免兼容性问题，强烈建议将 OpenCode 升级到最新版本，确保版本号 `>= v1.18.30`。
{% endstep %}

{% step %}
**运行与配置**

```bash
opencode
```

* 输入框中输入 `/connect`，然后输入 `custom` 并选择自定义供应商。
* 填入网关地址：`https://aillm.nscloud.ai/v1`。
* 填入你的网关 API Key（`sk-` 开头，在新流云网关后台密钥管理页面获取）。
* 选择网关内对应的模型（如 `deepseek-flash` / `deepseek-v4-pro`）。
{% endstep %}
{% endstepper %}

{% hint style="info" %}
首次安装后的供应商连接、API Key 填写和模型选择，可参照上方迁移步骤中的截图。截图中的版本及模型列表以实际界面为准。
{% endhint %}
