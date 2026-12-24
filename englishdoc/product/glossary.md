---
icon: book
---

# Glossary

## Common terms

| Term | Definition |
| --- | --- |
| Intelligent routing | An entry point selecting candidate models using configured rules or classification |
| Router identifier | The exact published name or alias used by clients, distinct from the serving model |
| AI gateway | Model service access layer with endpoint-specific protocols |
| Console | Web interface for model evaluation and resource/account management |
| Model ID | Exact request identifier, potentially different from a display name |
| API Key | Model inference credential |
| API Token | Management credential for consumption, usage, and balance queries |
| Token (unit) | Model content measurement, distinct from a word or character count |
| Context | Messages and related inputs provided in a request |
| Streaming | Incremental response delivery through events |
| Embeddings | Vector representations used for retrieval and similarity |
| Semantic caching | Response reuse based on semantic similarity |
| Request identifier | Correlation value for requests, logs, and consumption when supplied |
| Account balance | Financial account funds, distinct from remaining subscription allowances |


| Console API | API for consumption, usage and balance queries, authenticated with an API Token |
| Chat Completions | A conversation generation protocol that accepts a list of messages |
| Responses | A response generation protocol with endpoint-specific fields and events |
| Messages | A message-based protocol with its own fields and event formats |
| Large language model (LLM) | A model for understanding and generating language |
| Vision-language model (VLM) | A model that processes images together with text |
| Prompt Caching | An upstream provider's prompt cache, distinct from gateway semantic caching |
| Retry and fallback | Handling after a failed request, distinct from model selection by routing |
| Session stickiness | Keeping a session on a selected model or backend when configured |
| Recharge order | A record of a top-up amount, time and processing status |
| Transaction | A record of a financial account's fund movements |
| Bill and consumption details | Periodic spending summaries or per-request cost records |
| Plan allowance | Resources and limits included in a plan, distinct from account balance |

## Applicability

This documentation describes NSCloud AI Gateway, console operations, account management, and management APIs. Current model availability, prices, subscription entitlements, and permissions are defined by the console and the applicable API reference.

Endpoint-specific documentation defines request parameters, caching behavior, query boundaries, and credential requirements. Applicable service agreements define data processing and contractual obligations. Access account, team, and financial modules through the current NSCloud console.
