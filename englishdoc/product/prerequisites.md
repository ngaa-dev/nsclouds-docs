---
icon: book-open
---

# Environment and prerequisites

## Account and access

Prepare an account, required verification, team context, model permissions, and funds or subscription coverage. See the [Account and Billing Management Guide](../account-guide/README.md). Model requests and management queries use different credentials; see [API access and credentials](api-access.md).

| Item | Requirement | Validation |
| --- | --- | --- |
| Endpoint | Obtain the actual API address from its reference, not the console URL | DNS, HTTPS, proxy, and outbound access |
| Client | Choose a compatible HTTP client or SDK and pin its version | Serialization, response parsing, and timeout settings |
| Streaming | Runtime and proxies must support incremental event reads | Buffering, connection timeout, and interrupted streams |
| Credentials | Inject through environment variables or protected configuration | Runtime access without logging full values |
| Test inputs | Representative inputs and expected output formats | Minimal request before tools and business parameters |

No universal minimum SDK or runtime version is specified here. Follow the selected client's requirements and endpoint documentation.

After preparation, follow [Quick start](getting-started.md). Validate non-streaming first, then streaming, tool calls, and application integration. Use [troubleshooting](troubleshooting.md) for failures.
