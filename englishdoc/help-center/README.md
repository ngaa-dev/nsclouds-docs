---
description: Frequently asked questions, diagnostic references, and support ticket requirements for NSCloud.
---

# Help Center

This section provides answers to common NSCloud questions and references for resolving account, model access, permission, and billing issues. It also explains how to prepare diagnostic information for support requests.

Start by verifying configuration and account status, then consult the relevant user guide or API reference. If the issue remains unresolved, submit a support ticket with redacted reproduction details.

## Intended audience

* **First-time users**: Resolve common questions about registration email, account preparation, and payment methods.
* **Application developers**: Investigate credentials, models, parameters, rate limits, timeouts, and response processing.
* **Administrators and finance staff**: Review team access, spending ownership, recharge orders, and consumption records.

## Documentation structure

| Section | Contents | When to use |
| --- | --- | --- |
| [Frequently asked questions](help-center.md) | Basic questions about registration and payment methods | Review existing answers and current console instructions |
| [Support ticket submission](wen-ti-gong-dan-ti-jiao.md) | Ticket access and submission procedures | Request assistance after initial diagnosis, or report a product issue |

## Find documentation by issue

| Issue category | Initial checks | Related documentation |
| --- | --- | --- |
| Registration, sign-in, or verification | Registration details, email delivery, session status, and verification identity | [Account setup](../account-guide/account-guide-1/changelog.md), [Identity verification](../account-guide/account-guide-2/shi-ming-ren-zheng.md) |
| Failed model requests | Credential type, model identifier, service URL, protocol, and parameters | [Getting started](../ai-guide/ai-guide-2/xin-shou-zhi-yin.md), [API access and credentials](../product/api-access.md) |
| Rate limits, timeouts, or unexpected output | Concurrency, input/output length, retries, and response parsing | [Troubleshooting](../product/troubleshooting.md), [Production best practices](../product/production.md) |
| Team resources or financial information unavailable | Current team, member role, and account scope | [Team management](../account-guide/account-guide-2/tuan-dui-guan-li.md), [Account and team management](../product/governance.md) |
| Unexpected recharge or spending results | Order status, currency, period, consumption records, and settlement status | [Account funding](../account-guide/account-guide-2/zhang-hu-chong-zhi-yu-guan-li.md), [Billing management](../account-guide/account-guide-3/README.md), [Usage analytics](../product/observability.md) |

## Recommended diagnostic workflow

1. **Identify the issue and scope**: Record the incident time and time zone, affected account or team, application, model, and whether the issue is persistent or intermittent.
2. **Verify configuration**: Check identity, permissions, account status, credentials, and endpoint. Management API Tokens and model API Keys are not interchangeable.
3. **Correlate operational records**: Compare console access logs, usage reports, and application logs. For financial issues, also review orders or consumption records.
4. **Prepare a minimal reproduction**: Use required parameters and nonsensitive input. Retain the HTTP status, business error code, and any available request identifier.
5. **Submit a support ticket**: Describe expected and actual results, reproduction steps, and completed checks to provide sufficient diagnostic context.

A successful HTTP status does not necessarily indicate business success; management API responses also require business status code validation. Reporting and settlement have distinct availability boundaries, so missing immediate records do not establish that a request did not occur.

## Support request preparation

Include an issue summary, incident time and time zone, necessary account or team identifiers, environment, endpoint and model, errors, request identifiers, redacted requests and responses, and impact. Payment issues may also require the order identifier and payment status.

A complete reporting template is available in [troubleshooting and support](../product/troubleshooting.md). Do not include passwords, full API Keys, API Tokens, or sensitive payment information in tickets, screenshots, or logs. For suspected credential exposure, revoke or rotate the credential before reviewing requests and spending.

Sign in to the [console](https://console.nscloud.ai/) and use the current support ticket entry. Refer to ticket updates for processing status and resolution.
