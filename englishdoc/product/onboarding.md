---
icon: book-open
---

# Getting started

This chapter helps individual developers and teams use NSCloud for the first time. Prepare your account and funding, choose online evaluation, application APIs, or tool integration, then verify results and usage.

## Before you begin

* Read the [product overview](overview.md) and [model selection guide](models.md) to identify the capabilities your task needs. Consult the [glossary](glossary.md) for unfamiliar terms.
* Prepare an account. For team use, confirm your team, permissions, and cost ownership before creating credentials.
* Prepare representative test inputs without sensitive information. Check available funds or applicable subscription benefits. The console and endpoint documentation define model availability, prices, and limits.

## Recommended workflow

| Step | Action and completion criteria | Details |
| --- | --- | --- |
| 1. Prepare your account | Register, sign in, complete required verification, and confirm personal or team context | [Account and Billing Management Guide](../account-guide/README.md), [identity verification](../account-guide/account-guide-2/shi-ming-ren-zheng.md) |
| 2. Prepare funding | Check balance or subscription coverage and the target model's billing units | [Purchasing and billing](billing.md), [account top-up](../account-guide/account-guide-2/zhang-hu-chong-zhi-yu-guan-li.md) |
| 3. Evaluate a model | Confirm capabilities, model identifier, and availability; test representative inputs | [Model selection](models.md), [model playground](../ai-guide/ai-guide-2/zai-xian-ti-yan.md) |
| 4. Connect | Complete an initial request or tool configuration and inspect the response | [Quick start](getting-started.md), [supported tools](../ai-guide/ai-guide-4/README.md) |
| 5. Verify results | Correlate requests, logs, and usage; confirm credential and cost ownership | [Usage analytics and access logs](observability.md) |

## Choose your workflow

| Usage | Recommended reading |
| --- | --- |
| Evaluate in a browser | Use the [model playground](../ai-guide/ai-guide-2/zai-xian-ti-yan.md) before choosing an integration method |
| Integrate into an application | [Quick start](getting-started.md) → [API access and credentials](api-access.md) → [model API reference](../api-reference/zh/README.md) |
| Configure a development tool or agent | Follow the relevant [supported tool guide](../ai-guide/ai-guide-4/README.md) for models, endpoints, and credentials |
| Connect internal usage or finance systems | [Account and team management](governance.md) → [management API integration](../api-reference/management-api/readme/request.md) |

Model requests use an API Key; management queries use a separate API Token. Follow the corresponding endpoint documentation for addresses, authentication, and parameters.

## Next steps

After your first successful request, use the [operations guide](console.md) for credentials, usage, and account tasks. Read [best practices](production.md) before launch. Consult the [AI Gateway User Guide](../ai-guide/README.md) for model capabilities and tool configuration, and the [Account and Billing Management Guide](../account-guide/README.md) for verification, teams, top-ups, and bills. Start with [troubleshooting and support](troubleshooting.md) when an issue occurs.

## Environment and integration checks

Before client configuration, review [prerequisites](prerequisites.md) for networking, access, runtime, and credential injection. See [development and API reference](development.md) for integration paths. For model selection through routing, read [intelligent routing](routing.md) and validate in a test environment first.

Use the [account and access guide](accounts.md) to prepare registration, verification, teams, budgets, and credentials.
