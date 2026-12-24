---
icon: arrows-rotate
---

# Migration and upgrades

Use this workflow when migrating providers, changing models or routers, or upgrading clients and protocols. Protocol compatibility does not guarantee identical parameters, capabilities, or errors.

1. Record the existing endpoint, protocol, model, client version, parameters, throughput, and quality baseline. Keep recoverable configuration.
2. Review target Base URL and path composition, authentication, model or router identifier, streaming, tools, and response format.
3. Use separate test credentials. Start with a minimal request, then regress the multi-turn, long-input, structured-output, tool, and error cases your application uses.
4. Compare prices, quotas, concurrency, timeouts, retries, and caching. For routing, verify that every candidate meets task and data requirements.
5. Shift a small amount of traffic and monitor success, quality, latency, and spending before expansion.
6. Restore verified configuration on regression. Keep redacted evidence and check repeated side effects after retries.

Retain [change notices](../product/releases.md) and validation records; confirm retirement deadlines. Avoid changing protocol, model, client, and routing strategy simultaneously. See [best practices](production.md) for production controls.
