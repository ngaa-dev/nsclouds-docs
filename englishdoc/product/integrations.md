---
icon: book-open
---

# Clients and integrations

| Method | Purpose | Reference |
| --- | --- | --- |
| HTTP | Protocol verification, minimal reproduction, custom clients | Examples in the [model API reference](../api-reference/zh/README.md) |
| Compatible protocol client | Reuse an existing SDK | Target endpoint and client documentation |
| Development tools and agents | Editors, coding assistants, and agents | [Supported tools](../ai-guide/ai-guide-4/README.md) |
| Management query program | Consumption, usage, and balance reports | [Console API integration](../api-reference/management-api/readme/request.md) |

## Configure and validate

1. Copy the actual API address and model identifier; confirm client protocol support.
2. Install a suitable client and pin a verified version. Inject credentials through environment variables or protected configuration.
3. Configure Base URL, authentication, model, and timeout without duplicate path segments.
4. Run a minimal non-streaming request before streaming, tools, and output-format validation.
5. Correlate [access logs](observability.md); use the [migration checklist](migration.md) for client changes.

Endpoint examples define the protocol. Compatibility does not imply support for every SDK extension or the existence of a separate official SDK. For routing, use its documented invocation method rather than treating a display name as a model identifier.
