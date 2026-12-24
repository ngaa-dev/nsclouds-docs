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

Codex is an AI coding assistant from OpenAI. It communicates with models through the Responses protocol, which NSCloud AI Gateway supports natively.

Codex CLI, the ChatGPT desktop client, and the Codex IDE extension for VS Code share the same configuration file. Configure it once as described here to use gateway models across these clients.

## 1. Configure NSCloud AI Gateway as a model provider

### Edit the configuration manually

{% stepper %}
{% step %}
**Step 1: Create the model catalog `~/.codex/models.json`** to declare gateway model metadata. The file includes `deepseek-flash` and `deepseek-v4-pro`. The `input_modalities` of `deepseek-flash` includes `image`, which tells Codex that the model accepts images:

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
**Step 2: Edit `~/.codex/config.toml`** (create it if necessary). Set `experimental_bearer_token` to your gateway API Key starting with `sk-`:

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
experimental_bearer_token = "<YOUR_GATEWAY_SK_KEY>"
supports_standalone_web_search = true

[desktop]
enabled-reasoning-efforts = ["low", "medium", "high", "xhigh", "ultra", "max"]
```

> **When updating an existing configuration:**
>
> * Remove the top-level `web_search` field to match the defaults above.
> * Place `suppress_unstable_features_warning` at the top level, before the first `[section]`.
> * Put each field in its corresponding `[features]`, `[model_providers.nscloud]`, or `[desktop]` section. Create any missing sections.
{% endstep %}
{% endstepper %}

## 2. `config.toml` fields

| Field                                                            | Purpose                                                                                                                    |
| ---------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| `model`                                                          | Default model                                                                                                              |
| `model_provider`                                                 | Model provider ID, matching `[model_providers.<id>]`                                                                       |
| `preferred_auth_method`, `forced_login_method`                   | Authenticate with an API Key and skip ChatGPT account sign-in                                                              |
| `model_reasoning_effort`                                         | Reasoning effort. Higher values use deeper reasoning, improve answer quality, and take longer                              |
| `show_raw_agent_reasoning`                                       | Show raw model reasoning in Codex CLI using `Ctrl + T`                                                                     |
| `suppress_unstable_features_warning`                             | Suppress warnings for unstable Codex features                                                                              |
| `model_catalog_json`                                             | Path to the custom model catalog (`models.json`) used to load model metadata                                               |
| In `[features]`: `standalone_web_search`                         | Enable standalone web search (**requires LLM routing and Responses protocol plus search support on the gateway instance**) |
| In `[model_providers.nscloud]`: `name`                           | Display name of the model provider                                                                                         |
| In `[model_providers.nscloud]`: `base_url`                       | NSCloud AI Gateway URL: [https://aillm.nscloud.ai/](https://aillm.nscloud.ai/)                                             |
| In `[model_providers.nscloud]`: `wire_api`                       | Model communication protocol; `"responses"` selects the Responses API                                                      |
| In `[model_providers.nscloud]`: `experimental_bearer_token`      | Your gateway API Key, written directly in the configuration file                                                           |
| In `[model_providers.nscloud]`: `supports_standalone_web_search` | Declare standalone web search support for the gateway provider                                                             |
| In `[desktop]`: `enabled-reasoning-efforts`                      | Reasoning effort options in the ChatGPT desktop client                                                                     |

## 3. Web search

With standalone search enabled, Codex uses separate Search and Fetch APIs to search, open web pages, and find text within them:

* Each query returning results counts as one **Search** request.
* Each successful page fetch when opening a page or finding text counts as one **Fetch** request.
* Standalone requests are billed by successful request count according to gateway billing rules.

**Disable search:** Add `web_search = "disabled"` at the top level of `~/.codex/config.toml`, before the first `[section]`, and restart Codex. This disables web search and stops Search and Fetch requests.

## 4. Getting started

Codex CLI, the ChatGPT desktop client, and the VS Code Codex extension read the same configuration file, so separate configuration is unnecessary.

* **Codex CLI**: Open your project directory and run `codex`. Confirm the startup information shows your chosen model (`deepseek-flash` or `deepseek-v4-pro`):

```bash
cd /path/to/my-project
codex
```

<figure><img src="../../../.gitbook/assets/codex-start.png" alt="Codex CLI startup and conversation example"><figcaption><p>Codex CLI startup and conversation example</p></figcaption></figure>

{% hint style="info" %}
The screenshot illustrates the interface. Refer to your actual startup information and configured model.
{% endhint %}

* **ChatGPT desktop client**: Depending on the client version, the model selector shows Custom or the selected model name. With Custom, Codex uses the configured `model`; when a model name is shown, you can switch models in the client.
* **Codex IDE extension for VS Code**: Shares the Codex CLI configuration and is ready to use after installation.
