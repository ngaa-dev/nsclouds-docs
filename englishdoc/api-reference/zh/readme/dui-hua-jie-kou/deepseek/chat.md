---
icon: book-open
---

# Chat Completions

## 1. Overview

This endpoint provides DeepSeek conversation generation capabilities in the current environment.

{% hint style="success" %}
This endpoint provides an OpenAI Chat Completions-compatible request path. Supported parameters may vary by provider and model.
{% endhint %}

**Models:**

* `deepseek-v4-flash`
* `deepseek-v4-flash-large`
* `deepseek-v4-pro`
* `deepseek-v4-pro-large`
* `deepseek-v4.1-flash-large`
* `deepseek-v4.1-flash-large2`

## 2. Session affinity

{% hint style="info" %}
The platform balances requests across multiple backend accounts to support concurrency. To improve cache hit rates in multi-turn conversations, send an X-Session-Id HTTP header containing a random string and keep it unchanged within the same session. The platform will preferentially route requests to the same backend account.
{% endhint %}

## 3. API details

{% openapi-operation spec="deepseek-zh-cn" path="/v1/chat/completions" method="post" %}
[OpenAPI deepseek-zh-cn](https://raw.githubusercontent.com/liujia-hbu/nsclouds-api-docs/main/docs/bundled/cn/zh/deepseek.bundled.yaml)
{% endopenapi-operation %}
