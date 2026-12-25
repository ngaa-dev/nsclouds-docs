---
icon: desktop
---

# Console


## Console operation guides

Sign in to [NSCloud Console](https://console.nsclouds.com/) and select the intended personal or team billing account.

* [Account Management](account-guide/account-guide-2/)
* [Billing Management](account-guide/account-guide-3/)
* [Product Services](services/)
* [Support Tickets](tickets.md)
* [Message Center](messages.md)

## Navigate by task

After signing in to the [console](https://console.nscloud.ai/), confirm your account and team context. Visible menus and available actions can depend on role, permissions, and service activation.

| Module                                                     | Purpose                                                | Recommended action                                               |
| ---------------------------------------------------------- | ------------------------------------------------------ | ---------------------------------------------------------------- |
| [Model catalog](https://console.nscloud.ai/aillm/model)    | Browse models, capabilities, and prices                | Confirm identifiers and task support                             |
| [New chat](https://console.nscloud.ai/aillm/chat)          | Evaluate outputs online                                | Compare fixed examples, then validate through the API            |
| [API Keys](https://console.nscloud.ai/aillm/api-keys)      | Maintain model credentials                             | Track keys and application ownership                             |
| [Usage](https://console.nscloud.ai/aillm/usage)            | Review costs, requests, and tokens                     | Compare a fixed period by model or key                           |
| [Access logs](https://console.nscloud.ai/aillm/logs)       | Trace requests and failures                            | Locate records by time, model, and available request identifiers |
| [Subscriptions](https://console.nscloud.ai/aillm/packages) | Review available packages                              | Check models, allowances, validity, and limits                   |
| Account and security → API permissions                     | Maintain management API Token                          | Prepare credentials for reporting queries                        |
| Team management                                            | Manage teams, members, and roles                       | Assign administrator and member responsibilities                 |
| Finance center                                             | Review funds, bills, transactions, and recharge orders | Distinguish usage charges from recharge credits                  |
| Agent center                                               | Apply for agency status and view associated customers  | Check eligibility and data visibility                            |
| Support tickets                                            | Submit issues and suggestions                          | Include redacted evidence and reproduction steps                 |

## Common workflows

1. **First evaluation**: Prepare account → model catalog → new chat → API Keys → endpoint documentation → first request.
2. **Daily operations**: Usage → access logs → finance center → adjust application usage or team budgets as needed.
3. **System integration**: API permissions → management API guide → consumption, usage, or balance queries.

## Missing menus

Check login status, team selection, and role permissions. Deep links are provided only for model modules with documented addresses. Use current console menus for other modules rather than relying on older domains or inferred paths. See the [account guide](account-guide/) for existing procedures.

## Continue by task

| Task                                | Guide                                                                                         |
| ----------------------------------- | --------------------------------------------------------------------------------------------- |
| Prices, packages, and funding       | [Billing and commercial terms](../product/billing.md)                                         |
| Credentials                         | [API access and credentials](../product/api-access.md)                                        |
| Usage, logs, and failures           | [Usage analytics](../ai-guide/observability.md)                                               |
| Accounts, teams, and cost ownership | [Account and team management](governance.md)                                                  |
| Model evaluation and tools          | [AI Gateway guide](../ai-guide/)                                                              |
| Configure and call routers          | [Routing overview](../ai-guide/routing/), [tutorial](../ai-guide/routing/routing-tutorial.md) |
| Reliability, caching, and cost      | [Best practices](../ai-guide/production.md)                                                   |
| Change services or configuration    | [Migration and upgrades](../ai-guide/migration.md)                                            |

Console entry points may have different authentication and permissions. Confirm environment and team in the routing console; its address does not establish the model API endpoint.
