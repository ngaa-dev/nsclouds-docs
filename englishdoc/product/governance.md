# Accounts, teams, and costs

## Identity and teams

Complete [identity verification](../account-guide/account-guide-2/shi-ming-ren-zheng.md) when required. Teams support member collaboration and role-based access. The existing [team guide](../account-guide/account-guide-2/tuan-dui-guan-li.md) distinguishes administrator, ordinary, and read-only members. Do not assume every role can view team finance or manage members.

After changing team or role, recheck resource visibility and spending ownership, particularly the account queried by management APIs. Applications still implement their own end-user identities and business permissions.

## Budgets and spending control

Existing documentation covers team and member monthly spending limits; see [team budgets](../account-guide/account-guide-2/tuan-dui-yu-suan-guan-li.md). Verify cycle, current spending, and page instructions. Enforcement timing and request behavior at a limit follow current service rules. Budgets do not replace application concurrency controls or circuit breakers.

Assign budget owners, incident contacts, and regular reconciliation. Limit output size, concurrency, and automated task iterations in applications.

## Usage billing and subscriptions

Before purchase, check supported models, allowance units, validity, rate limits, overage handling, and billing rules. Subscription allowances are distinct from balance, and benefits need not cover every model or endpoint. Current console information defines prices and purchasing options.

## Financial records

| Record | Question answered |
| --- | --- |
| Account balance | What funds are currently available? |
| Recharge orders | What is the recharge order status? |
| Transactions | What account fund movements occurred? |
| Bills and consumption details | What spending occurred in a period or request? |

Align account, currency, timezone, and period before reconciling status and settlement. If payment has completed without a credit, retain the order identifier and contact support rather than repeatedly paying to resolve a display delay. Current checkout information defines methods and amount limits.

## Agency and terms

See [agent account management](../account-guide/account-guide-2/dai-li-zhang-hu-guan-li.md) for applications, customer associations, and billing visibility. Actual eligibility and review outcomes follow the application process.

Read the [terms](../account-guide/account-guide-4/xin-liu-yun-fu-wu-tiao-kuan.md) and [privacy policy](../account-guide/account-guide-4/xin-liu-yun-yin-si-zheng-ce.md). Confirm special requirements for retention, upstream processing, or contractual assurances with the provider.
