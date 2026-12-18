---
description: Configure API Token authentication, request formats, pagination, and query time ranges.
---

# Integration guide

## Endpoint and format

All endpoints use HTTPS. GET and POST share the same paths, parameter names, defaults, and response format. Replace `https://api.example.com` with your actual endpoint.

| Method | Parameter delivery | Use all defaults |
| --- | --- | --- |
| GET | URL query string; URL-encode values using UTF-8 | Request the endpoint directly |
| POST | Put all parameters in a UTF-8 JSON object. Use strings for times and identifiers, and integers for pagination. | Send `{}` |

## Authentication

Create an API Token under **Account & Security → API Permissions** in the console and copy it when creation succeeds. Each user can have one valid Token at a time. The full value is shown only once after creation or refresh. Refreshing immediately invalidates the previous Token and affects every caller using it. Update the credential in your applications.

| Header | Required | Format |
| --- | --- | --- |
| `Authorization` | Yes | `Bearer tk_xxxxxx`; replace the example with your full API Token |
| `Content-Type` | For POST | `application/json` |

The curl examples read the full credential from the `API_TOKEN` environment variable.

## Common request parameters

Pagination applies only to consumption records and usage summaries.

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `pageNo` | integer | No | Page number, starting at 1. Default: 1. |
| `pageSize` | integer | No | 1–10000 records per page. Default: 10. Out-of-range values return business code `400`. |

Use only the parameters listed for each endpoint. Omit optional parameters with no value. Each parameter may appear at most once, and all supplied filters apply together. Omitting all parameters for list endpoints returns the first page for the default time range. Unknown Keys and Keys outside the current account scope return an empty list. The balance endpoint accepts no business parameters.

## Time zones and query limits

The environment you call determines the API time zone.

| Environment | API time zone | UTC offset |
| --- | --- | --- |
| Mainland China | Beijing time (`Asia/Shanghai`) | UTC+08:00 |
| Overseas | UTC (`UTC`) | UTC+00:00 |

`startTime`, `endTime`, the summary `date`, hour and calendar-day boundaries, and time examples use the API time zone. For example, `2026-11-19 08:00:00` in mainland China and `2026-11-19 00:00:00` overseas represent the same instant.

Consumption `requestedAt` and `finishedAt`, and balance `snapshotTime`, are Unix timestamps in milliseconds. The same instant has the same timestamp in both environments. The following limits apply only to consumption records and usage summaries.

| Rule | Consumption records without `requestId` | Usage summary (`HOUR`) | Usage summary (`DAY`, default) |
| --- | --- | --- | --- |
| Default interval | Latest queryable 24 hours | Latest queryable 24 complete hours | Latest queryable 7 complete calendar days |
| Maximum span per request | 7 × 24 hours | 168 hours (7 days) | 31 calendar days |
| Latest end time | Current time minus 10 minutes, to the second | Current time minus 2 hours, rounded down to the hour | Midnight of the date obtained by subtracting 2 hours from the current time |
| Time precision | Seconds | Both boundaries on the hour in the API time zone | Both boundaries at midnight in the API time zone |

For these queries, the earliest start is the later of midnight 60 calendar days ago and the start of available data for that endpoint. If only one boundary is supplied, the default interval extends forward from the start or backward from the end, stopping at the queryable boundary. If explicit times are out of range, use the available boundaries in the error message to adjust them.

Consumption queries with `requestId` can search available history beyond 60 days. See [consumption request parameters](consumptions.md#request-parameters).

For example, a daily usage query at 01:30 on November 19 in the API time zone has a latest end time of November 18 at 00:00, so it covers data through November 17. From 02:00 on November 19, all of November 18 becomes queryable.
