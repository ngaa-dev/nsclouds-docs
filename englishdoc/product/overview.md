# Platform and use cases

## What the platform addresses

Applications using multiple models must handle discovery, protocol differences, credentials, and cost reconciliation. NSCloud connects these tasks into a workflow from evaluation through integration to usage and spending review.

| Layer | Purpose | Main users |
| --- | --- | --- |
| Console | Model discovery and testing, credentials, operational data, and account settings | Developers, administrators, finance |
| AI gateway model API | Send application requests using protocols supported by the target model | Backend services, tools, agents |
| Management API | Query consumption details, usage summaries, and account balance | Internal operations and finance systems |

## Application patterns

**Content and conversation**: Evaluate representative questions, then integrate customer-service assistance, writing, or internal assistants. Applications manage conversation storage, end-user permissions, and output validation.

**Multimodal workflows**: Combine image understanding, image generation and editing, or transcription according to supported capabilities. Check media formats and limits separately for each endpoint.

**Retrieval-augmented answers**: Use embeddings for similarity retrieval and provide retrieved context to a conversation model. Applications implement chunking, vector storage, knowledge permissions, and retrieval orchestration.

**Developer tools and agents**: Follow the [supported tool guides](../ai-guide/ai-guide-4/README.md) to configure endpoints, models, and credentials. Control tool permissions and task budgets in your application.

**Team operations**: Reconcile usage and spending, assign responsibilities through team settings and budgets, and connect internal reporting through management APIs.

## Capability boundaries

A unified entry point does not give every model identical protocols, parameters, context limits, or tool support. Tool integration does not imply every feature works with every model. Current console information and endpoint documentation define availability, subscriptions, prices, and limits.

This documentation makes no guarantees about automatic failover, unlimited concurrency, fixed latency, data residency, or specific compliance certifications. Confirm contractual requirements with the service provider before launch.
