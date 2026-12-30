---
icon: code
description: Trace models, token usage, and settled amounts for individual requests.
---

# Query consumption records

Query each consumption record by the start time of the model request, including its model, token usage, and settled amount.

## Endpoint

GET or POST `/open-api/ai/v1/billing/consumptions`

## Request parameters

[Common pagination parameters](request.md#common-request-parameters) also apply.

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `startTime` | string | No | Inclusive start in the API time zone, formatted as `yyyy-MM-dd HH:mm:ss`. |
| `endTime` | string | No | Exclusive end, using the same format and time zone as the start. |
| `requestId` | string | No | Unique client request identifier; 1–128 characters, case-sensitive exact match. |
| `subjectType` | string | No | `PERSONAL` queries your own account; `TEAM` queries the active team you administer. Leave blank to follow [account scope](../README.md#account-scope). |
| `app_key_id` | string | No | Public API Key identifier; 1–128 characters, case-sensitive exact match. Omit to query all API Keys in the current account. |

With `requestId`, you can omit both times to find settlement records matching that client request ID across all available consumption history in the current account. Omitting `startTime` searches back to the start of available data; an explicit start filters from that point, and queries may exceed both the 3-hour span and the regular history window. Omitting `endTime` uses the current time minus 10 minutes; an explicit end must also be within that boundary. The start must precede the end. If `app_key_id` is also provided, both identifiers must match. No match returns an empty list.

Without `requestId`, the default range, 60-day boundary, and maximum span in [time limits](request.md#time-zones-and-query-limits) apply.

## Response fields

Fields below are in `data.list[]`. Billing and usage details are nested in `billing` and `usage`.

| Name | Type | Description |
| --- | --- | --- |
| `requestId` | string or null | Client request ID. |
| `apiKeyId` | string or null | API Key identifier corresponding to `app_key_id`; null when absent from historical data. |
| `apiKeyAlias` | string or null | Key alias at the time of the call; null if unknown. |
| `model` | string | Model name. |
| `requestedAt` | integer | Request start time, Unix milliseconds. |
| `finishedAt` | integer or null | Request end time, Unix milliseconds; null if unknown. |
| `httpStatus` | integer or null | Model call HTTP status; null if unknown. |
| `billingStatus` | string | Billing status. `CHARGED` means posted with a positive amount. |
| `isFinal` | boolean | True when posted, including zero-amount settlements; false otherwise. |
| `billing.currency` | string | Settlement currency. |
| `billing.amount` | string or null | Posted amount, including any voucher-covered portion. Zero consumption is `"0.0000000000"`; null while processing or if rejected. |

Fields within `usage` follow. Unknown quantities are null; known zero quantities are 0.

| Name | Type | Description |
| --- | --- | --- |
| `promptTokens` | int64 or null | Input tokens. |
| `completionTokens` | int64 or null | Output tokens. |
| `totalTokens` | int64 or null | Total tokens. |
| `promptTokensDetails.cachedTokens` | int64 or null | Cached input tokens. |
| `completionTokensDetails.reasoningTokens` | int64 or null | Reasoning tokens within the output. |

See [response format](request.md#response-format) for amount precision and int64 encoding.

## Request examples

Locate a historical consumption record for a specific API Key without knowing the call date. These requests are equivalent.

**GET**

```bash
curl --get 'https://api.example.com/open-api/ai/v1/billing/consumptions' \
  --header "Authorization: Bearer ${API_TOKEN}" \
  --data-urlencode 'app_key_id=key_prod_001' \
  --data-urlencode 'requestId=req_example_001'
```

**POST**

```bash
curl --request POST 'https://api.example.com/open-api/ai/v1/billing/consumptions' \
  --header "Authorization: Bearer ${API_TOKEN}" \
  --header 'Content-Type: application/json' \
  --data '{
    "app_key_id": "key_prod_001",
    "requestId": "req_example_001"
  }'
```

## Response example

```json
{
  "code": 0,
  "data": {
    "list": [{
      "requestId": "req_example_001",
      "apiKeyId": "key_prod_001",
      "apiKeyAlias": "zmn-prod",
      "model": "vendor/model-v1",
      "requestedAt": 1794189600000,
      "finishedAt": 1794189602000,
      "httpStatus": 200,
      "billingStatus": "CHARGED",
      "isFinal": true,
      "usage": {
        "promptTokens": 1000,
        "completionTokens": 100,
        "totalTokens": 1100,
        "promptTokensDetails": { "cachedTokens": 200 },
        "completionTokensDetails": { "reasoningTokens": 40 }
      },
      "billing": { "currency": "CNY", "amount": "0.0044000000" }
    }],
    "total": 1
  },
  "msg": ""
}
```
