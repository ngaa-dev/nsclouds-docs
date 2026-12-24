---
icon: book-open
---

# API access and credentials

## Two API and credential types

| Type | Purpose | Credential source | Authentication |
| --- | --- | --- | --- |
| Model API | Generate or process content using models | Console API Keys | Target endpoint documentation |
| Console API | Query consumption, usage, and balance | Account and security → API permissions | `Authorization: Bearer <API_TOKEN>` |

API Keys and API Tokens serve different purposes and are not interchangeable. A token can also mean a model's text measurement unit; that is distinct from a credential.

## Protocols and endpoints

Find the capability and provider in API Center. Confirm whether the model supports Chat Completions, Responses, Messages, or another required endpoint. Similar conversation capabilities do not imply identical bodies, stream events, tool fields, or responses.

The console domain serves the web interface. Use the actual model API endpoint documented for the target service. Console API examples containing `https://api.example.com` use a placeholder that must be replaced with the real endpoint for your environment.

For migrations, check base URL and path joining, authentication, identifiers, required parameters, response parsing, streaming, and errors. Avoid duplicating path segments such as `/v1`.

## Credential lifecycle

1. **Create**: Confirm account and team context; record application ownership and maintainer.
2. **Store**: Use a secret manager or protected server configuration. Keep full values out of repositories, screenshots, and tickets.
3. **Deploy**: Inject credentials through controlled configuration. End-user applications should route requests through a backend.
4. **Rotate**: Inventory dependencies, update configuration, and validate requests. Follow current console behavior for model keys.
5. **Retire**: Revoke, delete, or reset credentials when an application stops or exposure is suspected; review unexpected usage.

## Console API Token requirements

Each user can maintain one active API Token. The full value is displayed only after successful creation or refresh. Refreshing immediately invalidates the previous API Token. Coordinate credential updates across all reporting applications.

The queried account also depends on team identity at request time. See [usage and logs](observability.md).
