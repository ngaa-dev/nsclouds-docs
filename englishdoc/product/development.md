---
icon: book-open
---

# Development and API reference

Follow this chapter for authentication, references, clients, and integration. The [API Center](../api-reference/README.md) defines endpoint paths, methods, parameters, responses, examples, and error codes, without duplicating protocols in task guides.

| API | Purpose | Authentication and reference |
| --- | --- | --- |
| Model APIs | Supported conversation, image, audio, and embedding capabilities | Model API Key; [model reference](../api-reference/zh/README.md) |
| Console APIs | Consumption, usage, and balance queries | Separate API Token; [integration guide](../api-reference/management-api/readme/request.md) |

## Development workflow

1. Check [environment prerequisites](prerequisites.md).
2. Configure protocol, address, and credentials using [API access](api-access.md).
3. Start with the endpoint's minimal example, then add business parameters. Keep protocol examples separate.
4. Configure SDKs or tools with [clients and integrations](integrations.md).
5. Verify [usage and logs](observability.md), then manage changes with [migration guidance](migration.md).

## Errors, limits, and extensions

Use [troubleshooting](troubleshooting.md) for diagnosis. Handle HTTP status, business codes, and in-stream errors separately. Quotas and rate limits depend on model, account, and package; check endpoint and console information. See [best practices](production.md) for concurrency, bounded retries, and caching.

See [intelligent routing](routing.md) for routing configuration and invocation boundaries. Build custom workflows using documented fields and permissions; unpublished management endpoints and internal routing configuration are not customer APIs.
