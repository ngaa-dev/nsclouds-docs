---
icon: chart-line
---

# Usage analytics and access logs

## From totals to individual requests

Use [usage](https://console.nscloud.ai/aillm/usage) for scale and costs and [access logs](https://console.nscloud.ai/aillm/logs) for individual requests. Define the analysis scope, compare models or API Keys, and correlate anomalous records.

| Goal | Inspect | Considerations |
| --- | --- | --- |
| Cost changes | Spending, model mix, request volume | Check pricing and input/output lengths |
| Usage scale | Requests, tokens, trends | Tokens differ from characters; retries can add requests |
| Failures | Time, model, status, available errors | A status code alone does not prove root cause |
| Reconciliation | Requests, consumption details, bills | Align account, period, and settlement basis |

## Investigation workflow

1. Record incident time and time zone, model, application, and public key identifier.
2. Check usage for changes over the same period.
3. Locate the request in access logs and retain any request identifier supplied by the response or logs.
4. Compare application timeouts, retries, cancellations, and parsing. Keep full credentials and sensitive bodies out of logs.
5. For spending issues, compare consumption and billing records. Recharge records are not inference records.

Available log fields, retention, and query ranges depend on the current service. This page does not promise complete body retention or indefinite history.

## Console API integration

Console APIs provide consumption details, hourly or daily usage summaries, and account balance. Use them for internal reconciliation and funds monitoring. Read parameters, pagination, and business status codes under **API Center → Console API**.

Request-time identity determines the account: team administrators query the current team's financial account; users without a team, ordinary members, and read-only members query their personal financial account. Consumption and usage cover all keys in that account unless filtered by public `app_key_id`. Balance represents shared account funds.

Domestic APIs use Beijing time; overseas APIs use UTC. Consumption and summaries have distinct reporting boundaries. Missing immediate records do not establish that no request occurred. Respect documented delays, interval limits, history windows, and pagination. Console API query rules do not establish console log retention policy.
