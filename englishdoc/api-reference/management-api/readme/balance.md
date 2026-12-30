---
icon: code
description: >-
  Retrieve a snapshot of account balance, total credit limit, and outstanding
  credit usage.
---

# Account Balance

Query the current account's balance, total credit limit, and outstanding credit usage. The response describes shared account funds; see [account scope](../#account-scope).

## Endpoint

GET or POST `/open-api/account/v1/balance`

## Request parameters

This endpoint does not accept business parameters. GET requests use the endpoint directly with no body. POST requests send an empty JSON object `{}`. Supplying `subjectType`, `app_key_id`, pagination, times, or any other parameters returns business code `400`.

## Response fields

Fields are directly under `data`. No `list` or `total` is returned.

| Name            | Type   | Description                                                                                                       |
| --------------- | ------ | ----------------------------------------------------------------------------------------------------------------- |
| `currency`      | string | Account currency, such as `CNY` or `USD`, matching the console.                                                   |
| `balance`       | string | Account balance; credit and vouchers are accounted for separately.                                                |
| `creditTotal`   | string | Total credit limit granted to the account.                                                                        |
| `arrearsAmount` | string | Credit spending used but not yet repaid, including unbilled amounts. This does not imply that payment is overdue. |
| `snapshotTime`  | int64  | Time the account snapshot was read, as a Unix timestamp in milliseconds.                                          |

Amounts are strings with exactly 10 decimal places; zero is `"0.0000000000"`. Top-ups first repay used credit, and the remainder becomes account balance.

This endpoint returns an account snapshot at query time. Historical query ranges and delay boundaries in [time limits](request.md#time-zones-and-query-limits) do not apply. The snapshot time does not mean all earlier consumption has already been reflected in the account. A missing or unavailable account returns business code `1030100007`. See [response format](request.md#response-format) for int64 encoding.

## Request examples

**GET**

```bash
curl 'https://api.example.com/open-api/account/v1/balance' \
  --header "Authorization: Bearer ${API_TOKEN}"
```

**POST**

```bash
curl --request POST 'https://api.example.com/open-api/account/v1/balance' \
  --header "Authorization: Bearer ${API_TOKEN}" \
  --header 'Content-Type: application/json' \
  --data '{}'
```

## Response example

```json
{
  "code": 0,
  "data": {
    "currency": "CNY",
    "balance": "0.0000000000",
    "creditTotal": "1000.0000000000",
    "arrearsAmount": "120.5000000000",
    "snapshotTime": 1795485600000
  },
  "msg": ""
}
```
