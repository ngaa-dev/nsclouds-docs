---
description: >-
  Connect consumption records, usage analytics, and account funds in a unified
  view of model operations.
icon: code
---

# Console API

The NSCloud Console API provides consumption records, usage summaries, and account balance queries for integration with internal reporting and financial systems.

## From individual calls to account funds

The Console API connects request-level records, periodic usage, and shared account funds through a consistent query interface for day-to-day model operations.

| Scenario                           | Capability                                                                                               |
| ---------------------------------- | -------------------------------------------------------------------------------------------------------- |
| Reconciliation and investigation   | Locate a call by request identifier and verify its model, token usage, and posted amount.                |
| Usage analysis and cost management | Review request volumes, settlements, and spending trends by API Key, hour, or calendar day.              |
| Account funds monitoring           | Read the balance, credit limit, and outstanding credit usage to understand the current funding position. |

## Available endpoints

| Endpoint                               | Method      | Path                                   |
| -------------------------------------- | ----------- | -------------------------------------- |
| [Consumption records](consumptions.md) | GET or POST | `/open-api/ai/v1/billing/consumptions` |
| [Usage summary](usage.md)              | GET or POST | `/open-api/ai/v1/billing/usage`        |
| [Account balance](balance.md)          | GET or POST | `/open-api/account/v1/balance`         |

## Account scope

| Identity at the time of the request                           | Account queried when subject is omitted                      |
| ------------------------------------------------------------- | ------------------------------------ |
| Administrator of the current team                             | The current team's financial account |
| User without a team, regular team member, or read-only member | The user's own financial account     |

Consumption records and usage summaries accept the optional string `subjectType`. Use `PERSONAL` for the Token user’s own financial account or `TEAM` for the active team they currently administer. Explicit team queries without team administration permission return business code `403`. Each request queries one account; query personal and team consumption separately. Omitted, empty, whitespace-only, and JSON `null` values select the account using the table above. The balance endpoint always follows that table.

Historical queries also use your identity at the time of the API request. After a team or role change, subsequent requests use the new account scope. Consumption records and usage summaries cover all API Keys in that account. To filter by a specific Key, supply its public identifier as `app_key_id`. Balance queries return the account's shared funds.

## Getting started

Complete the following steps before integration:

1. Create and save an API Token under **Account & Security → API Permissions** in the console.
2. Read the [integration guide](request.md) to confirm authentication, API time zones, and query limits.
3. Select an endpoint for your scenario and handle results using the [response format](request.md#response-format).

All endpoints support GET and POST and return JSON. Replace the placeholder `https://api.example.com` in examples with your actual endpoint.

* [Consumption records](consumptions.md): inspect the model, token usage, and settled amount for individual calls.
* [Usage summary](usage.md): review spending and settlement by API Key, hour, or calendar day.
* [Account balance](balance.md): retrieve a snapshot of the balance, credit limit, and outstanding credit usage.

See [response format](request.md#response-format) and [status codes and error handling](request.md#status-codes-and-error-handling) for response handling and troubleshooting.
