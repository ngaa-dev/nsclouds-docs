---
icon: code
description: Review request counts, settlements, and spending by API Key, hour, or calendar day.
---

# Query usage summaries

Return request counts, settlement counts, and total spending grouped by the selected hour or calendar day and API Key. When `app_key_id` is omitted, each API Key is listed separately.

## Endpoint

GET or POST `/open-api/ai/v1/billing/usage`

## Request parameters

[Common pagination parameters](request.md#common-request-parameters) apply. The interval includes the start and excludes the end. See [time limits](request.md#time-zones-and-query-limits) for default ranges, alignment, and availability.

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `granularity` | string | No | `HOUR` or `DAY` (default). Values must be uppercase; other values return business code `400`. |
| `startTime` | string | No | Inclusive start in the API time zone, formatted as `yyyy-MM-dd HH:mm:ss`. |
| `endTime` | string | No | Exclusive end, using the same format and time zone as the start. |
| `subjectType` | string | No | `PERSONAL` queries your own account; `TEAM` queries the active team you administer. Leave blank to follow [account scope](../README.md#account-scope). |
| `app_key_id` | string | No | Public API Key identifier; 1–128 characters, case-sensitive exact match. Omit to query all API Keys in the current account. |

## Response fields

Fields below are in `data.list[]`.

| Name | Type | Description |
| --- | --- | --- |
| `date` | string | In the API time zone. `HOUR` returns the hour start, e.g. `2026-11-19 10:00:00` (`yyyy-MM-dd HH:mm:ss`). `DAY` returns the accounting date, e.g. `2026-11-19` (`yyyy-MM-dd`). |
| `apiKeyId` | string or null | API Key identifier; null when absent from historical data. |
| `currency` | string | Settlement currency for this group. |
| `requestCount` | int64 | Requests in this group during the hour or day. |
| `chargedRequestCount` | int64 | Posted settlements, including zero-amount settlements. |
| `notChargedRequestCount` | int64 | Requests still processing or with rejected settlement. |
| `isFinal` | boolean | True when the spending amount for this summary has been settled and posted; false otherwise. |
| `amount` | string | Total spending, with exactly 10 decimal places. |

`data.total` counts groups at the selected granularity. See [response format](request.md#response-format) for int64 encoding and pagination consistency.

## Request examples

Assume the query runs at 02:00 on November 20, 2026 in the API time zone. Retrieve the first page of daily usage for all API Keys on November 18 and 19. These requests are equivalent.

**Daily · GET**

```bash
curl --get 'https://api.example.com/open-api/ai/v1/billing/usage' \
  --header "Authorization: Bearer ${API_TOKEN}" \
  --data-urlencode 'granularity=DAY' \
  --data-urlencode 'startTime=2026-11-18 00:00:00' \
  --data-urlencode 'endTime=2026-11-20 00:00:00' \
  --data-urlencode 'pageNo=1' --data-urlencode 'pageSize=10'
```

**Daily · POST**

```bash
curl --request POST 'https://api.example.com/open-api/ai/v1/billing/usage' \
  --header "Authorization: Bearer ${API_TOKEN}" \
  --header 'Content-Type: application/json' \
  --data '{
    "granularity": "DAY",
    "startTime": "2026-11-18 00:00:00",
    "endTime": "2026-11-20 00:00:00",
    "pageNo": 1,
    "pageSize": 10
  }'
```

Both requests below retrieve two complete hours from November 18 at 23:00 to November 19 at 01:00.

**Hourly · GET**

```bash
curl --get 'https://api.example.com/open-api/ai/v1/billing/usage' \
  --header "Authorization: Bearer ${API_TOKEN}" \
  --data-urlencode 'granularity=HOUR' \
  --data-urlencode 'startTime=2026-11-18 23:00:00' \
  --data-urlencode 'endTime=2026-11-19 01:00:00'
```

**Hourly · POST**

```bash
curl --request POST 'https://api.example.com/open-api/ai/v1/billing/usage' \
  --header "Authorization: Bearer ${API_TOKEN}" \
  --header 'Content-Type: application/json' \
  --data '{
    "granularity": "HOUR",
    "startTime": "2026-11-18 23:00:00",
    "endTime": "2026-11-19 01:00:00"
  }'
```

## Response examples

**Daily summary**

Two API Keys each have one CNY summary per day: four records in total, all settled and posted.

```json
{
  "code": 0,
  "data": {
    "list": [
      {
        "date": "2026-11-19",
        "apiKeyId": "key_prod_001",
        "currency": "CNY",
        "requestCount": 1000,
        "chargedRequestCount": 1000,
        "notChargedRequestCount": 0,
        "isFinal": true,
        "amount": "123.4567890000"
      },
      {
        "date": "2026-11-19",
        "apiKeyId": "key_prod_002",
        "currency": "CNY",
        "requestCount": 280,
        "chargedRequestCount": 280,
        "notChargedRequestCount": 0,
        "isFinal": true,
        "amount": "31.1200000000"
      },
      {
        "date": "2026-11-18",
        "apiKeyId": "key_prod_001",
        "currency": "CNY",
        "requestCount": 920,
        "chargedRequestCount": 920,
        "notChargedRequestCount": 0,
        "isFinal": true,
        "amount": "110.2400000000"
      },
      {
        "date": "2026-11-18",
        "apiKeyId": "key_prod_002",
        "currency": "CNY",
        "requestCount": 310,
        "chargedRequestCount": 310,
        "notChargedRequestCount": 0,
        "isFinal": true,
        "amount": "35.4800000000"
      }
    ],
    "total": 4
  },
  "msg": ""
}
```

**Hourly summary**

In this example, one API Key incurred spending during the 23:00 hour on November 18, and another during the 00:00 hour on November 19.

```json
{
  "code": 0,
  "data": {
    "list": [
      {
        "date": "2026-11-19 00:00:00",
        "apiKeyId": "key_prod_001",
        "currency": "CNY",
        "requestCount": 42,
        "chargedRequestCount": 42,
        "notChargedRequestCount": 0,
        "isFinal": true,
        "amount": "5.1200000000"
      },
      {
        "date": "2026-11-18 23:00:00",
        "apiKeyId": "key_prod_002",
        "currency": "CNY",
        "requestCount": 18,
        "chargedRequestCount": 18,
        "notChargedRequestCount": 0,
        "isFinal": true,
        "amount": "2.1500000000"
      }
    ],
    "total": 2
  },
  "msg": ""
}
```
