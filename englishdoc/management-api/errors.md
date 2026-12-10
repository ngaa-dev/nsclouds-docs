---
description: Diagnose failures and adjust requests using HTTP and business status codes.
---

# Status codes and error handling

## HTTP status

For HTTP 2xx responses, also read the JSON `code`. For non-2xx responses, check the HTTP status, endpoint address, and request method first. Treat non-JSON responses as HTTP request failures.

## Business status codes

| Code | Description | Action |
| --- | --- | --- |
| 0 | Success | Read `data`. |
| 400 | Incorrect parameter name, location, format, or value | Check the parameter table. POST requires a JSON object with all query conditions in the body. |
| 401 | API Token missing, invalid, or replaced | Check the header and current Token. |
| 403 | Account disabled or access denied | Check account status and permissions. |
| 404 / 405 | Incorrect address or method | Check the path and use GET or POST. |
| 423 / 429 | Conflicting requests or too many calls | Reduce concurrency and retry later. |
| 1030100001 | Start is not earlier than end, span exceeded, or times misaligned | Check [time limits](request.md#time-zones-and-query-limits). Hourly queries require hour boundaries; daily queries require midnight boundaries. |
| 1030100002 | Time outside the queryable range | Adjust using the boundaries in the error message. |
| 1030100007 | Current financial account unavailable | Contact support to check the account. |
| 500 / 502 / 999 | Request processing error | Record the call time and error code, and contact support. |
