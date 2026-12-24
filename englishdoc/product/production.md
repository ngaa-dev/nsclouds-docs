---
icon: book-open
---

# Production practices and caching

These are application implementation recommendations. Endpoint documentation defines actual gateway capabilities.

## Request reliability

Set connection, response, and task timeouts; bound concurrency and queue sizes. Use limited backoff retries for recoverable network or service errors. Correct authentication, permission, and parameter errors before retrying.

Retries can add costs. A client timeout or interrupted stream does not necessarily stop server processing. Prevent repeated execution for tools, orders, and other writes. Do not assume automatic idempotency or model failover.

## Cost control

Track application credentials and owners; review spending by model and key. Limit irrelevant context, maximum output, and agent iterations. Validate model changes with fixed examples. Compare input/output volumes and actual request counts as well as unit prices.

## Cache read and write controls

Semantic caching reuses responses based on request similarity. It can suit repeatable answers with flexible freshness requirements. Evaluate suitability carefully for personalized, time-sensitive, or variation-sensitive tasks.

Existing chat documentation uses a request-body `cache` field:

| Field | Meaning |
| --- | --- |
| `no-cache: true` | Do not read cached responses |
| `no-store: true` | Do not store responses |

Set both when reads and writes must be disabled, and verify support for the endpoint. Semantic caching differs from upstream prompt caching; parameters, hit conditions, and discounts cannot be inferred from one another.

```json
{
  "cache": {
    "no-cache": true,
    "no-store": true
  }
}
```

This fragment is not a complete request. Existing documentation describes caching as enabled by default for image generation and explicitly enabled for other supported types. Read the [cache guide](../ai-guide/ai-guide-3/yu-yi-huan-cun-shi-yong.md) and verify defaults per endpoint before launch. A cache hit does not itself establish a zero charge.

## Data and change management

Send only necessary data. Exclude unrelated personal information and internal credentials. Redact logs and support materials, with appropriate access and retention controls.

Record model identifiers, protocols, key parameters, and change dates. Regression-test formats, tools, and errors after upgrades; validate on limited traffic before expanding.
