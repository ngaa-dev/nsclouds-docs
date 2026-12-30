---
description: >-
  Authentication, request parameters, query limits, response processing, and
  error handling for the Console API.
icon: code
---

# Integration Guide

This guide defines authentication, request formatting, query boundaries, response parsing, and error handling for consumption, usage, and account balance queries. Model inference endpoints use separate API documentation and credentials.

## Prerequisites

Confirm the target endpoint, prepare an active API Token, and verify the account scope associated with the requesting user. Team or role changes can affect the financial account queried. Review [account scope](./#account-scope) before integrating reporting or reconciliation tasks.

## Guide contents

* [Authentication](request.md#authentication)
* [Common request parameters](request.md#common-request-parameters)
* [Time zones and query limits](request.md#time-zones-and-query-limits)
* [Response format](request.md#response-format)
* [Status codes and error handling](request.md#status-codes-and-error-handling)

## Endpoint and format

All endpoints use HTTPS. GET and POST share the same paths, parameter names, defaults, and response format. Replace `https://api.example.com` with your actual endpoint.

| Method | Parameter delivery                                                                                             | Use all defaults              |
| ------ | -------------------------------------------------------------------------------------------------------------- | ----------------------------- |
| GET    | URL query string; URL-encode values using UTF-8                                                                | Request the endpoint directly |
| POST   | Put all parameters in a UTF-8 JSON object. Use strings for times and identifiers, and integers for pagination. | Send `{}`                     |

## Authentication

Create an API Token under **Account & Security → API Permissions** in the console and copy it when creation succeeds. Each user can have one valid API Token at a time. The full value is shown only once after creation or refresh. Refreshing immediately invalidates the previous API Token and affects every caller using it. Update the credential in your applications.

| Header          | Required | Format                                                           |
| --------------- | -------- | ---------------------------------------------------------------- |
| `Authorization` | Yes      | `Bearer tk_xxxxxx`; replace the example with your full API Token |
| `Content-Type`  | For POST | `application/json`                                               |

The curl examples read the full credential from the `API_TOKEN` environment variable.

## Common request parameters

Pagination applies only to consumption records and usage summaries.

| Name       | Type    | Required | Description                                                                            |
| ---------- | ------- | -------- | -------------------------------------------------------------------------------------- |
| `pageNo`   | integer | No       | Page number, starting at 1. Default: 1.                                                |
| `pageSize` | integer | No       | 1–10000 records per page. Default: 10. Out-of-range values return business code `400`. |

Use only parameters documented for the selected endpoint. Omit optional parameters with no value. Each parameter may appear at most once, and all supplied filters apply together. Omitting all parameters for list endpoints returns the first page for the default time range. Unknown API Keys and API Keys outside the current account scope return an empty list. The balance endpoint accepts no business parameters.

## Time zones and query limits

The target API environment determines the applicable time zone.

| Environment    | API time zone                  | UTC offset |
| -------------- | ------------------------------ | ---------- |
| Mainland China | Beijing time (`Asia/Shanghai`) | UTC+08:00  |
| Overseas       | UTC (`UTC`)                    | UTC+00:00  |

`startTime`, `endTime`, the summary `date`, hour and calendar-day boundaries, and time examples use the API time zone. For example, `2026-11-19 08:00:00` in mainland China and `2026-11-19 00:00:00` overseas represent the same instant.

Consumption `requestedAt` and `finishedAt`, and balance `snapshotTime`, are Unix timestamps in milliseconds. The same instant has the same timestamp in both environments. The following limits apply only to consumption records and usage summaries.

| Rule                     | Consumption records without `requestId`      | Usage summary (`HOUR`)                               | Usage summary (`DAY`, default)                                             |
| ------------------------ | -------------------------------------------- | ---------------------------------------------------- | -------------------------------------------------------------------------- |
| Default interval         | Latest queryable 1 hour                    | Latest queryable 1 complete hour                   | Latest queryable 1 complete calendar day                                  |
| Maximum span per request | 3 hours                                 | 24 hours                                   | 7 calendar days                                                           |
| Latest end time          | Current time minus 10 minutes, to the second | Current time minus 2 hours, rounded down to the hour | Midnight of the date obtained by subtracting 2 hours from the current time |
| Time precision           | Seconds                                      | Both boundaries on the hour in the API time zone     | Both boundaries at midnight in the API time zone                           |

For these queries, the earliest start is the later of midnight 60 calendar days ago and the start of available data for that endpoint. If only one boundary is supplied, the default interval extends forward from the start or backward from the end, stopping at the queryable boundary. If explicit times are out of range, use the available boundaries in the error message to adjust them.

Consumption queries with `requestId` can search available history beyond 60 days. See [consumption request parameters](consumptions.md#request-parameters).

For example, a daily usage query at 01:30 on November 19 in the API time zone has a latest end time of November 18 at 00:00, so it covers data through November 17. From 02:00 on November 19, all of November 18 becomes queryable.

## Response format

### Common response fields

Responses are JSON. Success requires both an HTTP 2xx status and `code=0`. An HTTP 200 response may contain a business error; always check `code`.

| Name         | Type           | Description                                                                                                                |
| ------------ | -------------- | -------------------------------------------------------------------------------------------------------------------------- |
| `code`       | integer        | Business status code. 0 means success.                                                                                     |
| `msg`        | string         | Failure reason; usually an empty string on success.                                                                        |
| `data`       | object or null | Endpoint-specific result on success; null on failure.                                                                      |
| `data.list`  | array          | List endpoints only. Records on this page; `[]` if none match.                                                             |
| `data.total` | int64          | List endpoints only. Record count for consumption queries, or group count at the selected granularity for usage summaries. |

Consumption `requestedAt` and `finishedAt` are Unix timestamps in milliseconds. Summary `date` uses the API time zone; see [usage response fields](usage.md#response-fields). Monetary amounts are strings with exactly 10 decimal places. All three endpoints return the global display currency configured at query time. Changing this configuration does not perform exchange-rate conversion. int64 values are normally JSON numbers; when their absolute value reaches 9,007,199,254,740,991, they are returned as decimal strings.

Keep account identity, granularity, filters, and time boundaries consistent across pages. Historical results may be updated later.

### Response examples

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

### Client response processing

1. Check the HTTP status. A non-2xx response indicates an unsuccessful HTTP request. Record the status and relevant response information before handling the cause.
2. For HTTP 2xx responses, parse the JSON body and inspect `code`. Treat the operation as successful only when `code=0`; HTTP 200 alone is insufficient.
3. On success, parse `data` according to the endpoint. List endpoints return `data.list` and `data.total`; the balance endpoint returns financial fields directly within `data`.
4. For a nonzero `code`, use `msg` for diagnosis and classify the error using the table below. Application control flow should depend on status codes rather than exact message wording.
5. Treat invalid JSON, missing required fields, or an unexpected response structure as an invalid response, rather than as a successful empty result. Redact authentication headers and sensitive information from diagnostics.

### Numeric precision and null values

Monetary amounts are strings with exactly 10 decimal places. Use a fixed-point or arbitrary-precision decimal type for calculations to avoid binary floating-point reconciliation errors. Aggregate currencies separately.

An int64 field may contain either a JSON number or a decimal string. Clients must support both representations without precision loss. The service returns a decimal string when the absolute value reaches 9,007,199,254,740,991.

A `null` value represents an unknown quantity, unavailable information, or an endpoint-defined nonfinal state; it is distinct from zero. Known zero usage is `0`, and a zero amount is `"0.0000000000"`. Check `isFinal` and the applicable settlement status rather than inferring final settlement from a zero amount.

### Pagination and consistency

Keep account identity, time boundaries, filters, and aggregation granularity unchanged while advancing page numbers. For consumption queries, `data.total` counts records. For usage summaries, it counts groups rather than model requests.

A successful response with `data.list=[]` indicates no matching records for the current conditions. Review time boundaries, account scope, and key filters; an empty list does not indicate authentication failure. Historical records and settlement results may change, so pagination does not establish a fixed snapshot. Retain query conditions and recheck nonfinal settlements when required for reconciliation.

## Status codes and error handling

### HTTP status

For HTTP 2xx responses, also read the JSON `code`. For non-2xx responses, check the HTTP status, endpoint address, and request method first. Treat non-JSON responses as HTTP request failures.

### Business status codes

| Code            | Description                                                       | Action                                                                                                                                          |
| --------------- | ----------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| 0               | Success                                                           | Read `data`.                                                                                                                                    |
| 400             | Incorrect parameter name, location, format, or value              | Check the parameter table. POST requires a JSON object with all query conditions in the body.                                                   |
| 401             | API Token missing, invalid, or replaced                           | Check the header and current API Token.                                                                                                         |
| 403             | Account disabled or access denied                                 | Check account status and permissions.                                                                                                           |
| 404 / 405       | Incorrect address or method                                       | Check the path and use GET or POST.                                                                                                             |
| 423 / 429       | Conflicting requests or too many calls                            | Reduce concurrency and retry later.                                                                                                             |
| 1030100001      | Start is not earlier than end, span exceeded, or times misaligned | Check [time limits](request.md#time-zones-and-query-limits). Hourly queries require hour boundaries; daily queries require midnight boundaries. |
| 1030100002      | Time outside the queryable range                                  | Adjust using the boundaries in the error message.                                                                                               |
| 1030100007      | Current financial account unavailable                             | Contact support to check the account.                                                                                                           |
| 500 / 502 / 999 | Request processing error                                          | Record the call time and error code, and contact support.                                                                                       |

### Error classification and retry policy

* **Configuration or permission errors**: For `400`, `401`, `403`, `404`, and `405`, correct parameters, credentials, account access, or request method before retrying. After refreshing an API Token, update every application that uses it.
* **Time range errors**: For `1030100001`, verify boundary ordering, maximum span, and hour or midnight alignment. For `1030100002`, adjust times using the available boundaries in the error message. Repeating an unchanged invalid request cannot resolve these errors.
* **Conflicts or rate limits**: For `423` and `429`, reduce concurrency and use backoff with a maximum attempt count and elapsed-time limit. Incorporate any retry timing guidance provided by the response.
* **Processing errors**: For `500`, `502`, and `999`, retain the time, endpoint, HTTP status, and business code. Applications may apply bounded retries to query operations; contact support if failures persist.
* **Financial account errors**: For `1030100007`, verify the current identity and account status, then contact support. Do not interpret the error as a zero balance.

Classify network timeouts, disconnections, and non-JSON responses separately. Retain only necessary diagnostic data and exclude full API Tokens. Support reports should include the environment, time and time zone, redacted parameters, HTTP status, business code, and any available request identifier.
