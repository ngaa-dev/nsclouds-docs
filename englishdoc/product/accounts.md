---
icon: book-open
---

# Account and access guide

Prepare registration, verification, teams, roles, budgets, and credentials. Establish who calls which resources in which team, and who owns the costs.

| Step | Action | Completion criterion |
| --- | --- | --- |
| Register and sign in | Follow the [console](https://console.nscloud.ai/) flow | Access the intended workspace |
| Verify identity | Follow [identity verification](../account-guide/account-guide-2/shi-ming-ren-zheng.md) where required | Confirm verification and available services |
| Set team and roles | Follow [team management](../account-guide/account-guide-2/tuan-dui-guan-li.md) | Confirm team, administrators, and resource visibility |
| Assign budget | Review [team budgets](../account-guide/account-guide-2/tuan-dui-yu-suan-guan-li.md) and [commercial terms](billing.md) | Establish cost ownership, limits, and escalation owner |
| Prepare credentials | Follow [credential management](api-access.md) | Separate model Keys from management Tokens |
| Validate | Complete [quick start](getting-started.md) and check [usage and logs](observability.md) | Successful request with correct team and cost attribution |

## Routing access

Configuring and invoking routers are separate tasks. Administrators confirm creation access and authorized candidates, then provide the exact invocation identifier, protocol, API endpoint, and credential. Applications verify access using the [routing tutorial](routing-tutorial.md).

Review roles, resources, and application credentials when a member leaves or changes responsibilities. Deploy and verify replacement credentials before disabling old ones. Effective permissions depend on the deployment; see [account management](../account-guide/README.md).
