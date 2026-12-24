---
icon: book-open
---

# Messages

## 1. Overview

This endpoint provides DashScope Messages protocol capabilities in the current environment.

{% hint style="success" %}
This endpoint provides an Anthropic Messages-compatible request path. Behavior depends on currently supported capabilities.
{% endhint %}

**Models:**

* `qwen3.5-flash`
* `qwen3.5-plus`
* `qwen3.6-flash`
* `qwen3.6-max-preview`
* `qwen3.6-plus`
* `qwen3.6-plus-large2`
* `qwen3.7-max`
* `qwen3.7-plus`
* `qwen3.7-plus-large2`
* `qwen3.8-flash`
* `qwen3.8-flash-large`
* `qwen3.8-max-large2`
* `qwen3.8-max-large3`
* `qwen4-max-large`

## 2. Session affinity

{% hint style="info" %}
The platform balances requests across multiple backend accounts to support concurrency. To improve cache hit rates in multi-turn conversations, send an X-Session-Id HTTP header containing a random string and keep it unchanged within the same session. The platform will preferentially route requests to the same backend account.
{% endhint %}

## 3. API details

{% openapi-operation spec="dashscope-zh-cn" path="/v1/messages" method="post" %}
[OpenAPI dashscope-zh-cn](https://raw.githubusercontent.com/liujia-hbu/nsclouds-api-docs/main/docs/bundled/cn/zh/dashscope.bundled.yaml)
{% endopenapi-operation %}
