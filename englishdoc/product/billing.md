---
icon: book-open
---

# Billing and commercial terms

## Billing options

NSCloud provides model usage billing and a console entry for subscription packages. Before enabling an application, review the selected model's billing unit, prices, account funds, and any applicable subscription benefits.

| Option | Required verification |
| --- | --- |
| Usage-based billing | Model, billing unit, input/output prices where applicable, and settlement rules |
| Subscription package | Eligible models and endpoints, allowances, validity, rate limits, and overage handling |
| Account funding | Available payment methods, order status, credited funds, and currency |

## Estimate usage costs

For a text model priced separately for input and output tokens, estimate the request cost as follows, using prices converted to the same token unit:

`Estimated cost = input tokens × input unit price + output tokens × output unit price`

Image, audio, embedding, and other endpoints may use different units. Apply the selected model's documented pricing. Include context growth, automated iterations, retries, and cache settlement rules in forecasts. A cache hit does not establish that the request is free.

## Review and purchase a package

1. Open [Subscriptions](https://console.nscloud.ai/aillm/packages).
2. Confirm the supported models, protocols, allowance units, validity period, and rate limits against application requirements.
3. Review overage, renewal, and payment conditions displayed before purchase.
4. After purchase, verify entitlement status and test a supported request before increasing traffic.

Subscription allowances and account balance represent different resources. Confirm how requests consume each resource under the applicable package rules.

## Reconciliation

Use [usage analytics](observability.md) to review model consumption and [account and cost management](../console/account-guide/account-guide-3/) to distinguish bills, transactions, and recharge orders. Reconcile account, currency, time zone, and settlement status consistently. Consult [model billing](../ai-guide/ai-guide-3/ji-fei-shuo-ming.md) for existing text-model billing rules and the model catalog for current prices.

## Quotas and settlement

Review rate, concurrency, token, and monetary limits separately across model, account, team budget, and package. Balance and package allowances are distinct. Settlement delays, currency, time zone, and retries can affect reconciliation.

## Renewal, cancellation, and refunds

Review checkout conditions, package terms, and the [service agreement](../account-guide/account-guide-4/xin-liu-yun-fu-wu-tiao-kuan.md) before purchase. Top-ups, subscriptions, and enterprise contracts may have different conditions.

For unclear rules or a request, follow [ticket instructions](../help-center/wen-ti-gong-dan-ti-jiao.md) with order identifier, purchase time, account scope, and requested action, excluding payment secrets. No unconfirmed refund deadlines, percentages, or automatic processing are promised here.
