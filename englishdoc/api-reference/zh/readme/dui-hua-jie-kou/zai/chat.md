---
icon: book-open
---

# Chat Completions

## 1. Overview

This endpoint provides Z.AI conversation generation capabilities in the current environment.

{% hint style="success" %}
This endpoint provides an OpenAI Chat Completions-compatible request path. Supported parameters may vary by provider and model.
{% endhint %}

**Models:**

* `glm-4.6`
* `glm-4.6v`
* `glm-4.7`
* `glm-5`
* `glm-5.1`
* `glm-5.1-large`
* `glm-5.2`
* `glm-5.3`
* `glm-5.3-flash`
* `glm-5.3-flash-large`
* `glm-5.3-flashx-large`
* `glm-5.3-large`
* `glm-5.3-large2`

## 2. Session affinity

{% hint style="info" %}
The platform balances requests across multiple backend accounts to support concurrency. To improve cache hit rates in multi-turn conversations, send an X-Session-Id HTTP header containing a random string and keep it unchanged within the same session. The platform will preferentially route requests to the same backend account.
{% endhint %}

## 3. API details

{% openapi-operation spec="zai-zh-cn" path="/v1/chat/completions" method="post" %}
[OpenAPI zai-zh-cn](https://raw.githubusercontent.com/liujia-hbu/nsclouds-api-docs/main/docs/bundled/cn/zh/zai.bundled.yaml)
{% endopenapi-operation %}
