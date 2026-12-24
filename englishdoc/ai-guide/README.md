---
description: >-
  Model capabilities, integration workflows, billing, and supported tool
  configuration for NSCloud AI Gateway.
icon: network-wired
---

# AI Gateway

NSCloud AI Gateway provides application access to models from multiple service providers. This guide covers model discovery, online evaluation, application integration, and operational optimization, including model capabilities, console workflows, billing, semantic caching, and configuration of development tools and agents.

For platform scope, overall functionality, and operational workflows, refer to the [product documentation](../product/). For endpoint parameters and response structures, use **API Center → AI Gateway Model API** in the sidebar.

## Intended audience

* **First-time users**: Prepare an account, evaluate models, and complete an initial API request.
* **Application developers**: Select models for business tasks, confirm protocols and parameters, and integrate model capabilities into applications.
* **Development tool and agent users**: Configure service endpoints, model identifiers, and API Keys for supported clients.
* **Technical leads and operations staff**: Review billing and caching behavior and assess costs using usage data.

## Documentation structure

| Section                           | Contents                                                                                 | Recommended references                                                                                                                                                                                                         |
| --------------------------------- | ---------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [Product overview](ai-guide-1/)   | Gateway purpose, core capabilities, and model discovery                                  | [Product introduction](ai-guide-1/documentation.md), [Model Factory](ai-guide-1/mo-xing-guang-chang.md)                                                                                                                        |
| [Quick start](ai-guide-2/)        | Account preparation, credentials, initial requests, and browser-based evaluation         | [Getting started](ai-guide-2/xin-shou-zhi-yin.md), [Model playground](ai-guide-2/zai-xian-ti-yan.md)                                                                                                                           |
| [Model introduction](ai-guide-3/) | Language and vision-language capabilities and limitations, billing, and semantic caching | [Large language models](ai-guide-3/da-yu-yan-mo-xing.md), [Vision-language models](ai-guide-3/shi-jue-yu-yan-mo-xing.md), [Billing](ai-guide-3/ji-fei-shuo-ming.md), [Semantic caching](ai-guide-3/yu-yi-huan-cun-shi-yong.md) |
| [Supported tools](ai-guide-4/)    | Model service configuration for development tools and agents                             | [Development tools](ai-guide-4/kai-fa-gong-ju/), [Agents](ai-guide-4/zhi-neng-ti/)                                                                                                                                             |

## Recommended workflow

1. **Review and select**: Read the product introduction and review model capabilities, prices, and availability in Model Factory.
2. **Evaluate and validate**: Follow the account preparation procedures, test representative inputs in the playground, and create a model API Key.
3. **Integrate**: Select an endpoint in API Center or configure a supported client. Verify the service URL, model identifier, authentication, and response handling.
4. **Assess and optimize**: Review billing and caching documentation. Use [usage analytics and access logs](observability.md) to reconcile requests and spending before adjusting application parameters.

## Integration requirements

Model APIs use an API Key. Console APIs use a separate API Token. The console URL provides browser access; configure the actual API service URL according to the relevant endpoint documentation.

A unified entry point does not imply identical protocols or capabilities across models. Before deployment, verify input formats, context limits, output requirements, tool support, and billing units. Current console information defines subscription entitlements and prices. Validate caching behavior for each endpoint; a cache hit does not establish that a request is free.

## Related documentation

The [account user guide](../console/account-guide/) covers verification, funding, teams, and billing. [Production best practices](production.md) provides recommendations for reliability, cost control, and data handling. Use the [help center](../help-center/) to investigate failures and prepare support requests.
