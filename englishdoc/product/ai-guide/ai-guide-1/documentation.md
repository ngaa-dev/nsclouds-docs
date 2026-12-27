---
description: >-
  Learn about NSCloud AI Gateway, its capabilities, use cases, and integration
  workflow.
icon: compass
---

# Product Introduction

## What is NSCloud AI Gateway?

NSCloud AI Gateway provides developers and organizations with a single entry point to AI models from multiple providers. Use the console to explore and evaluate models, integrate them into applications through APIs, and track usage and costs in one place.

The platform brings model access, credential management, usage analytics, and account administration into a shared workflow, reducing repeated integration work and helping teams monitor their AI applications.

## Core capabilities

| Capability                       | Description                                                                                                                                       | Related documentation                                                                                  |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| Model discovery and selection    | Browse model groups, capabilities, and pricing in the model catalog to find a model appropriate for the workload.                                 | [Model catalog](mo-xing-guang-chang.md)                                                                |
| Browser-based evaluation         | Chat with models or try image generation and audio transcription. Available features depend on the selected model.                                | [Playground](../ai-guide-2/zai-xian-ti-yan.md)                                                         |
| Model API access                 | Integrate conversation, image generation and editing, audio transcription, and embeddings using protocols supported by each model.                | Sidebar: API Center → AI Gateway Model API                                                             |
| API key management               | Create, inspect, reset, or delete credentials for model requests.                                                                                 | [Getting started](../ai-guide-2/xin-shou-zhi-yin.md)                                                   |
| Usage analytics and request logs | Review costs, request counts, and token usage by model or API key, and investigate failures using request logs.                                   | [Usage](https://console.nscloud.ai/aillm/usage), [Request logs](https://console.nscloud.ai/aillm/logs) |
| Cache controls                   | Configure cache reads and writes for supported endpoints, choosing whether to reuse responses based on your application's freshness requirements. | [Semantic caching](../ai-guide-3/yu-yi-huan-cun-shi-yong.md)                                           |
| Team and billing administration  | Manage team members and review balances, top-up orders, transactions, and bills.                                                                  | [Account user guide](../../../console/account-guide/)                                                  |
| Console API                      | Integrate consumption records, usage summaries, and balance queries into internal systems.                                                        | Sidebar: API Center → Console API                                                                      |

{% hint style="info" %}
A shared entry point does not mean every model supports the same features or parameters. Check the console and the relevant API reference for current availability, supported protocols, billing options, subscription entitlements, and usage limits.
{% endhint %}

## Use cases

* **Application integration**: Add conversational AI, content generation, or multimodal understanding to business applications, choosing models to suit each task.
* **Developer tools and agents**: Connect supported coding tools and agents to model services for development workflows and task execution.
* **Knowledge retrieval and question answering**: Build semantic retrieval with embeddings, then use a conversational model to generate answers. Your application supplies the knowledge base and retrieval pipeline.
* **Team usage management**: Track usage and costs by model or API key, and reconcile spending against consumption records.

## Integration workflow

1. **Prepare your account**: Sign in to the [console](https://console.nscloud.ai/) and complete any verification and account setup required by the service.
2. **Choose a model**: Review capabilities, pricing, and availability in the [model catalog](https://console.nscloud.ai/aillm/model), then evaluate results in the playground.
3. **Create credentials**: Generate a model API key on the [API Keys](https://console.nscloud.ai/aillm/api-keys) page.
4. **Connect your application**: Select an endpoint in API Center and configure the service URL, model ID, credentials, and parameters as documented.
5. **Monitor usage**: Review usage analytics, request logs, and billing records to track results and costs.

For detailed procedures, see [Getting started](../ai-guide-2/xin-shou-zhi-yin.md).

For terminology, see the [Glossary](../../../help-center/glossary.md).
