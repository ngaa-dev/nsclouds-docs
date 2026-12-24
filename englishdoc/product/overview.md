---
icon: book-open
---

# Product overview

## Product purpose

Applications using multiple models must handle discovery, protocol differences, credentials, and cost reconciliation. NSCloud connects these tasks into a workflow from evaluation through integration to usage and spending review.

| Layer | Purpose | Main users |
| --- | --- | --- |
| Console | Model discovery and testing, credentials, operational data, and account settings | Developers, administrators, finance |
| AI gateway model API | Send application requests using protocols supported by the target model | Backend services, tools, agents |
| Console API | Query consumption details, usage summaries, and account balance | Internal operations and finance systems |

## Value and evaluation criteria

A shared workflow connects model evaluation, application calls, credential management, and cost reconciliation. Developers can centralize integration configuration while administrators manage team and account responsibilities. Evaluate fit using output quality, protocols, limits, total cost, and data requirements.

Use [intelligent routing](routing.md) to organize candidate models and selection rules where task-based selection is needed; validate results with your own tests. Continue with [Getting started](onboarding.md), [commercial terms](billing.md), and [security guidance](security.md).

## Application patterns

**Content and conversation**: Evaluate representative questions, then integrate customer-service assistance, writing, or internal assistants. Applications manage conversation storage, end-user permissions, and output validation.

**Multimodal workflows**: Combine image understanding, image generation and editing, or transcription according to supported capabilities. Check media formats and limits separately for each endpoint.

**Retrieval-augmented answers**: Use embeddings for similarity retrieval and provide retrieved context to a conversation model. Applications implement chunking, vector storage, knowledge permissions, and retrieval orchestration.

**Developer tools and agents**: Follow the [supported tool guides](../ai-guide/ai-guide-4/README.md) to configure endpoints, models, and credentials. Control tool permissions and task budgets in your application.

**Team operations**: Reconcile usage and spending, assign responsibilities through team settings and budgets, and connect internal reporting through management APIs.

## Capability boundaries

A unified entry point does not give every model identical protocols, parameters, context limits, or tool support. Tool integration does not imply every feature works with every model. Current console information and endpoint documentation define availability, subscriptions, prices, and limits.

This documentation makes no guarantees about automatic failover, unlimited concurrency, fixed latency, data residency, or specific compliance certifications. Confirm contractual requirements with the service provider before launch.
