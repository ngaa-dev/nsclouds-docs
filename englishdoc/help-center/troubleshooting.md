---
icon: wrench
---

# Troubleshooting

## Diagnose by symptom

Use the following as investigation guidance. Response content and endpoint documentation define actual errors. For management APIs, inspect business status codes as well as HTTP status.

| Symptom                     | Check first                                       | Action                                                       |
| --------------------------- | ------------------------------------------------- | ------------------------------------------------------------ |
| Login or module unavailable | Session, team, role, service state                | Confirm identity and team                                    |
| Authentication failure      | Credential type, value, header, rotation          | Correct configuration and update deployed secrets            |
| Model unavailable           | Identifier, environment, permissions              | Use the current documented API identifier                    |
| Invalid parameters or media | Required fields, protocol, format, size           | Start with a minimal valid request                           |
| Rate or quota restriction   | Concurrency, volume, subscription, account        | Reduce concurrency; use bounded backoff for temporary errors |
| Slow responses or timeouts  | Network, lengths, queues, retries                 | Measure stages and check duplicate requests                  |
| Incomplete streams          | Event parsing, disconnects, server errors         | Retain status and received events; inspect stream errors     |
| Unexpected spending         | Period, account, retries, caching, settlement lag | Reconcile consumption records                                |
| Empty management results    | Identity, filters, query boundaries               | Broaden permitted filters and paginate                       |

## Minimal reproduction

Retain the model and essential input; remove orchestration, optional fields, and retries. Start with the endpoint's smallest request. Validate non-streaming first, then streaming separately; record differences. Redact text or use non-sensitive replacement media for support.

## Support template

```
Issue summary:
Incident time and timezone:
Account or team identifier (no passwords):
Application and environment:
Endpoint, protocol, and model identifier:
Request identifier, if available:
HTTP status and business error code, if available:
Expected and actual results:
Redacted minimal request and response:
Frequency, reproduction steps, and checks performed:
Impact:
```

Never include full API Keys, API Tokens, passwords, or sensitive payment information. For suspected exposure, revoke or rotate credentials and review requests and spending. See [support ticket submission](wen-ti-gong-dan-ti-jiao.md), or use the support entry in the current console.

## Reference and support

| Need                              | Entry                                                                                  |
| --------------------------------- | -------------------------------------------------------------------------------------- |
| Terms and credential distinctions | [Glossary](glossary.md)                                                                |
| Common questions                  | [FAQ](help-center.md)                                                                  |
| Routing decisions or invocation   | [Routing tutorial](../product/ai-guide/routing/routing-tutorial.md)                    |
| Ticket submission                 | [Support tickets](wen-ti-gong-dan-ti-jiao.md)                                          |
| Version and upgrade impact        | [Release notes](../product/releases.md), [migration](../product/ai-guide/migration.md) |

Use current console and ticket channels. Applicable contracts define response commitments and special support scope.
