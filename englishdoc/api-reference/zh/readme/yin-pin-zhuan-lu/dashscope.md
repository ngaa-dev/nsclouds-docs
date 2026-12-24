---
icon: microphone
---

# DashScope

## 1. Overview

This endpoint provides DashScope audio transcription capabilities in the current environment.

{% hint style="success" %}
This endpoint provides an OpenAI Audio Transcriptions-compatible request path. Capabilities may vary by provider and model.
{% endhint %}

**Models:**

* `qwen3-asr-flash`

## 2. API details

{% openapi-operation spec="dashscope-zh-cn" path="/v1/audio/transcriptions" method="post" %}
[OpenAPI dashscope-zh-cn](https://raw.githubusercontent.com/liujia-hbu/nsclouds-api-docs/main/docs/bundled/cn/zh/dashscope.bundled.yaml)
{% endopenapi-operation %}
