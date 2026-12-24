---
icon: book-open
---

# DashScope

## 1. Overview

This endpoint provides DashScope image generation capabilities in the current environment.

{% hint style="success" %}
This endpoint provides an OpenAI Images-compatible request path. Capabilities may vary by provider and model.
{% endhint %}

**Models:**

* `qwen-image-2.0`
* `qwen-image-2.0-pro`

## 2. API details

{% openapi-operation spec="dashscope-zh-cn" path="/v1/images/generations" method="post" %}
[OpenAPI dashscope-zh-cn](https://raw.githubusercontent.com/liujia-hbu/nsclouds-api-docs/main/docs/bundled/cn/zh/dashscope.bundled.yaml)
{% endopenapi-operation %}
