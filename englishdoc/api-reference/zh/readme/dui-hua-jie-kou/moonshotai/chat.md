---
icon: book-open
---

# Chat Completions

## 1. Overview

This endpoint provides Moonshot AI conversation generation capabilities in the current environment.

{% hint style="success" %}
This endpoint provides an OpenAI Chat Completions-compatible request path. Supported parameters may vary by provider and model.
{% endhint %}

**Models:**

* `kimi-k2.6`
* `kimi-k2.7-code`
* `kimi-k2.7-code-large`
* `kimi-k3`
* `kimi-k3-large2`
* `kimi-k3-large4`
* `kimi-k3-large5`
* `kimi-k3-large6`
* `kimi-k3.1-pro-large`

## 2. Session affinity

{% hint style="info" %}
The platform balances requests across multiple backend accounts to support concurrency. To improve cache hit rates in multi-turn conversations, send an X-Session-Id HTTP header containing a random string and keep it unchanged within the same session. The platform will preferentially route requests to the same backend account.
{% endhint %}

## 3. API details

{% openapi-operation spec="moonshotai-zh-cn" path="/v1/chat/completions" method="post" %}
[OpenAPI moonshotai-zh-cn](https://raw.githubusercontent.com/liujia-hbu/nsclouds-api-docs/main/docs/bundled/cn/zh/moonshotai.bundled.yaml)
{% endopenapi-operation %}
