---
icon: book-open
---

# Messages

## 1. Overview

This endpoint provides Z.AI Messages protocol capabilities in the current environment.

{% hint style="success" %}
This endpoint provides an Anthropic Messages-compatible request path. Behavior depends on currently supported capabilities.
{% endhint %}

**Models:**

* `glm-5.1-large`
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

{% openapi-operation spec="zai-zh-cn" path="/v1/messages" method="post" %}
[OpenAPI zai-zh-cn](https://raw.githubusercontent.com/liujia-hbu/nsclouds-api-docs/main/docs/bundled/cn/zh/zai.bundled.yaml)
{% endopenapi-operation %}
