---
description: Understand the response envelope, monetary precision, timestamps, and paginated results.
---

# Response format

## Common response fields

Responses are JSON. Success requires both an HTTP 2xx status and `code=0`. An HTTP 200 response may contain a business error; always check `code`.

| Name | Type | Description |
| --- | --- | --- |
| `code` | integer | Business status code. 0 means success. |
| `msg` | string | Failure reason; usually an empty string on success. |
| `data` | object or null | Endpoint-specific result on success; null on failure. |
| `data.list` | array | List endpoints only. Records on this page; `[]` if none match. |
| `data.total` | int64 | List endpoints only. Record count for consumption queries, or group count at the selected granularity for usage summaries. |

Consumption `requestedAt` and `finishedAt` are Unix timestamps in milliseconds. Summary `date` uses the API time zone; see [usage response fields](usage.md#response-fields). Monetary amounts are strings with exactly 10 decimal places. Reconcile each currency separately. int64 values are normally JSON numbers; when their absolute value reaches 9,007,199,254,740,991, they are returned as decimal strings.

Keep account identity, granularity, filters, and time boundaries consistent across pages. Historical results may be updated later.

## Response examples

Successful query with no matching records:

```json
{
  "code": 0,
  "data": { "list": [], "total": 0 },
  "msg": ""
}
```

Failure caused by an invalid API Token (the message below illustrates the returned Chinese text):

```json
{ "code": 401, "data": null, "msg": "API Token 无效，请核对当前 Token" }
```
