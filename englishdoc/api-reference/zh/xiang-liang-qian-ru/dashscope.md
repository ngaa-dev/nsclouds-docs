---
icon: diagram-project
---

# DashScope

## 1. Overview

This endpoint provides DashScope embedding capabilities in the current environment.

{% hint style="success" %}
This endpoint provides an OpenAI Embeddings-compatible request path. Supported parameters may vary by provider and model.
{% endhint %}

**Models:**

* `Qwen3-Embedding-V4`

## 2. API details

{% openapi-operation spec="dashscope-zh-cn" path="/v1/embeddings" method="post" %}
[OpenAPI dashscope-zh-cn](https://raw.githubusercontent.com/liujia-hbu/nsclouds-api-docs/main/docs/bundled/cn/zh/dashscope.bundled.yaml)
{% endopenapi-operation %}
