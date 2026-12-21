---
description: Explore model capabilities and pricing to select a model for your workload.
icon: compass
---

# Model Factory

The model factory introduces the models available through the platform. In the console, this area is labeled **模型工厂** in Chinese. Open the [model factory](https://console.nscloud.ai/aillm/model)  to browse model groups, capabilities, and pricing, then consult the API reference for integration requirements.

## Choose a model for your task

| Task                                         | Evaluation criteria                                                                    |
| -------------------------------------------- | -------------------------------------------------------------------------------------- |
| Conversation, writing, and coding assistance | Text generation capabilities, context limits, output quality, and supported protocols. |
| Image understanding                          | Image input support, accepted formats, and size limits.                                |
| Image generation and editing                 | Support for the operation, output dimensions and count, and source image requirements. |
| Audio transcription                          | Accepted audio formats, file limits, and supported languages.                          |
| Semantic retrieval                           | Embeddings endpoint, output dimensions, and input limits.                              |

Models offering similar capabilities may use different parameters, limits, and billing units. Check the model details and the relevant endpoint in API Center.

## Evaluate before integrating

1. Shortlist models based on the task, capabilities, and pricing.
2. Test representative inputs in the [playground](../ai-guide-2/zai-xian-ti-yan.md).
3. Confirm the protocol, model ID, and required parameters, then validate with a small set of API requests.
4. Review actual usage and costs on the [Usage](https://console.nscloud.ai/aillm/usage) page before expanding adoption.

{% hint style="info" %}
Model availability, versions, and prices can change. Refer to the current console listings and API reference rather than relying on a fixed list in this guide.
{% endhint %}
