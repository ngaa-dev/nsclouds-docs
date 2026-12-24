---
icon: openai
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

# Codex

## &#x20;Codex

Codex 是 OpenAI 推出的 AI 编程助手，通过网关 Responses 协议与模型交互，新流云 AI 网关原生支持该格式。

Codex 的各个客户端形态 —— Codex CLI、ChatGPT 桌面端、VS Code 的 Codex 插件（Codex IDE extension）—— 共用同一份配置文件。按本文配置一次，即可在所有形态使用网关内模型。

## 1、将新流云网关配置为模型提供方

### 手动编辑配置文件

{% stepper %}
{% step %}
**第 1 步：创建模型目录文件 `~/.codex/models.json`**，向 Codex 声明网关模型的元数据。文件内容包含 `deepseek-flash` 和 `deepseek-v4-pro` 两个模型。其中 `deepseek-flash` 的 `input_modalities` 包含 `image`，Codex 正是据此判断该模型可以接收图片：

```json
{
  "deepseek-flash": {
    "id": "deepseek-flash",
    "name": "deepseek-flash",
    "input_modalities": ["text", "image"],
    "output_modalities": ["text"],
    "context_window": 128000,
    "supports_reasoning_effort": true,
    "supports_tools": true,
    "supports_standalone_web_search": true
  },
  "deepseek-v4-pro": {
    "id": "deepseek-v4-pro",
    "name": "deepseek-v4-pro",
    "input_modalities": ["text"],
    "output_modalities": ["text"],
    "context_window": 128000,
    "supports_reasoning_effort": true,
    "supports_tools": true,
    "supports_standalone_web_search": true
  }
}
```
{% endstep %}

{% step %}
**第 2 步：编辑 Codex 配置文件 `~/.codex/config.toml`**（不存在则新建）。其中 `experimental_bearer_token` 填入你的网关 API Key（`sk-` 开头）：

```toml
model = "deepseek-flash"
model_provider = "nscloud"
preferred_auth_method = "apikey"
forced_login_method = "api"
model_reasoning_effort = "high"
show_raw_agent_reasoning = true
suppress_unstable_features_warning = true
model_catalog_json = "~/.codex/models.json"

[features]
standalone_web_search = true

[model_providers.nscloud]
name = "nscloud"
base_url = "https://aillm.nscloud.ai/v1"
wire_api = "responses"
experimental_bearer_token = "<你的网关 sk- 密钥>"
supports_standalone_web_search = true

[desktop]
enabled-reasoning-efforts = ["low", "medium", "high", "xhigh", "ultra", "max"]
```

> **更新已有配置注意事项：**
>
> * 删除顶层的 `web_search` 字段，使搜索配置与上面的默认设置一致。
> * `suppress_unstable_features_warning` 要写在顶层（第一个 `[section]` 之前）。
> * 将各字段分别写入对应的 `[features]`、`[model_providers.nscloud]` 和 `[desktop]` 配置段，缺少哪个段就新建哪个段。
{% endstep %}
{% endstepper %}

## 2、`config.toml` 字段说明

| 字段                                                              | 作用                                                                   |
| --------------------------------------------------------------- | -------------------------------------------------------------------- |
| `model`                                                         | 默认使用的模型                                                              |
| `model_provider`                                                | 使用的模型提供方，对应下方 `[model_providers.<id>]` 配置段的 id                       |
| `preferred_auth_method`、`forced_login_method`                   | 使用 API Key 认证，跳过 ChatGPT 账号登录                                        |
| `model_reasoning_effort`                                        | 推理强度。值越高，模型思考越深入，回答质量越高，耗时也越长                                        |
| `show_raw_agent_reasoning`                                      | 显示模型的原始思考过程。仅在 Codex CLI 中有效，按 `Ctrl + T` 后展示思考过程                    |
| `suppress_unstable_features_warning`                            | 关闭 Codex 在启用不稳定功能时显示的告警                                              |
| `model_catalog_json`                                            | 自定义模型目录文件（`models.json`）的路径，Codex 从中读取模型元数据                          |
| `[features]` 中的 `standalone_web_search`                         | 启用 Codex 的独立联网搜索功能（**前提：网关实例已开启 LLM 路由，并且网关支持 responses 协议 + 搜索能力**） |
| `[model_providers.nscloud]` 中的 `name`                           | 模型提供方的显示名称                                                           |
| `[model_providers.nscloud]` 中的 `base_url`                       | 新流云 AI 网关地址：[https://aillm.nscloud.ai/](https://aillm.nscloud.ai/)   |
| `[model_providers.nscloud]` 中的 `wire_api`                       | 与模型通信使用的协议，`"responses"` 代表使用 Responses 接口协议                         |
| `[model_providers.nscloud]` 中的 `experimental_bearer_token`      | 你的网关 API Key，直接写在配置文件里                                               |
| `[model_providers.nscloud]` 中的 `supports_standalone_web_search` | 告知 Codex，该网关提供方支持独立联网搜索                                              |
| `[desktop]` 中的 `enabled-reasoning-efforts`                      | ChatGPT 桌面端可选的推理强度档位                                                 |

## 3、联网搜索说明

启用独立搜索后，Codex 通过独立的 Search 与 Fetch API 搜索网页、打开网页，也可以在网页内查找文本：

* 每条返回结果的查询计为一次 **Search** 请求。
* 打开网页或在页内查找时，每次成功抓取网页计为一次 **Fetch** 请求。
* 独立请求按成功请求次数计费，计费规则以新流云网关后台为准。

**关闭搜索：** 在 `~/.codex/config.toml` 的顶层（第一个 `[section]` 之前）加入 `web_search = "disabled"`，然后重启 Codex。这样会关闭 Codex 的联网搜索，不再产生 Search 或 Fetch 请求。

## 4、开始使用

配置完成后，Codex CLI、ChatGPT 桌面端、VS Code 的 Codex 插件都会读取同一份配置文件，无需分别配置。

* **Codex CLI**：进入项目目录，执行 `codex` 命令，确认启动信息中显示的是你选择的模型（`deepseek-flash` 或 `deepseek-v4-pro`）：

```bash
cd /path/to/my-project
codex
```

<figure><img src="../../../.gitbook/assets/codex-start.png" alt="Codex CLI 启动与对话示例"><figcaption><p>Codex CLI 启动与对话示例</p></figcaption></figure>

{% hint style="info" %}
截图中的版本和模型信息仅作界面示例，请以实际启动信息及配置文件中的模型为准。
{% endhint %}

* **ChatGPT 桌面端**：模型选择器会显示「自定义」或你选择的模型名，具体取决于客户端版本。显示「自定义」时，Codex 使用配置文件中 `model` 指定的模型；显示模型名时，可直接在客户端里切换模型。
* **VS Code 的 Codex 插件（Codex IDE extension）**：与 Codex CLI 共用同一份配置，安装插件后即可直接使用。
