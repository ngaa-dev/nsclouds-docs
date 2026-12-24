---
description: >-
  Account preparation, identity verification, funding, team permissions,
  budgets, and billing for NSCloud.
icon: user-gear
---

# Account and Billing Management Guide

This guide describes NSCloud account preparation and administration, including identity verification, account funding, team collaboration, budgets, agent accounts, and financial records. It helps individuals and organizations establish resource ownership, access responsibilities, and cost reconciliation procedures.

Account administration affects model access. Before creating credentials, collaborating within a team, or querying consumption, confirm the signed-in identity and team context to distinguish personal resources, team resources, and financial accounts.

## Intended audience

* **Individual users**: Register an account, complete verification, add funds, and review personal spending.
* **Team administrators**: Manage members, roles, and spending budgets, and confirm resource and financial account scope.
* **Finance and operations staff**: Reconcile balances, bills, transactions, and recharge orders, and monitor spending changes.
* **Agency personnel**: Review agent applications, customer associations, and related reporting workflows.

## Documentation structure

| Section                                  | Contents                                                                   | Recommended references                                                                                                                                                                                                                                                                                                 |
| ---------------------------------------- | -------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Account management](account-guide-2/)   | Verification, funding, team members and roles, budgets, and agent accounts | [Identity verification](account-guide-2/shi-ming-ren-zheng.md), [Account funding](account-guide-2/zhang-hu-chong-zhi-yu-guan-li.md), [Team management](account-guide-2/tuan-dui-guan-li.md), [Team budgets](account-guide-2/tuan-dui-yu-suan-guan-li.md), [Agent accounts](account-guide-2/dai-li-zhang-hu-guan-li.md) |
| [Billing management](account-guide-3/)   | Consumption, account fund movements, and recharge order status             | [Bills](account-guide-3/zhang-dan.md), [Transactions](account-guide-3/jiao-yi-ji-lu.md), [Top-up orders](account-guide-3/chong-zhi-ding-dan.md)                                                                                                                                                                        |
| [Terms and agreements](account-guide-4/) | Service terms and personal information processing rules                    | [Terms of service](account-guide-4/xin-liu-yun-fu-wu-tiao-kuan.md), [Privacy policy](account-guide-4/xin-liu-yun-yin-si-zheng-ce.md)                                                                                                                                                                                   |

## Recommended administration workflow

1. **Prepare the account**: Register and sign in. Select personal or enterprise verification according to the actual resource owner.
2. **Establish collaboration scope**: Confirm the personal account for individual use, or verify team membership, roles, and access scope for team use.
3. **Prepare funding**: Review the balance and applicable subscription entitlements, and add funds as required. Team administrators can configure monthly spending budgets according to business needs.
4. **Reconcile records**: Review bills, transactions, and recharge orders separately. Align account, currency, time zone, and reporting period before comparing amounts.
5. **Review changes**: After modifying membership or roles, recheck resource visibility, spending ownership, and the account scope used by management APIs.

## Financial records and permissions

| Item                          | Purpose                                                                                                  |
| ----------------------------- | -------------------------------------------------------------------------------------------------------- |
| Account balance               | Financial account funds, distinct from remaining subscription allowances                                 |
| Bills and consumption details | Reconciliation of model usage charges                                                                    |
| Transactions                  | Tracking changes to account funds                                                                        |
| Recharge orders               | Recharge processing and order status, rather than model consumption                                      |
| Member roles and budgets      | Access responsibilities and spending allowances, subject to current permissions and console instructions |

Team and member budgets do not replace application concurrency limits, task iteration controls, or spending incident procedures. Current console instructions define payment methods, funding limits, subscription conditions, and budget enforcement rules.

## Related documentation and support

See the [AI Gateway user guide](../../ai-guide/) for model evaluation and integration, and the [purchasing guide](../../product/billing.md) for subscriptions and cost estimates. To integrate consumption, usage, or balance queries into internal systems, review the integration guide and account scope rules under **API Center → Console API**.

For account, permission, or payment issues, start with the [help center](../../help-center/). Support requests should include necessary account or team identifiers, incident times, and relevant order identifiers, without passwords, full credentials, or sensitive payment information.
