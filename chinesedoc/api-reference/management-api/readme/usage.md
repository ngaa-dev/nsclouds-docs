---
icon: code
description: 按小时或自然日汇总各 API Key 的请求数、结算笔数与消费金额。
---

# 用量汇总查询

## 请求地址

GET 或 POST `/open-api/ai/v1/billing/usage`

## 接口描述

按所选的小时或自然日、API Key 分组，返回各组的请求数、结算笔数和消费总额。省略 `app_key_id` 时，各 Key 分别列出。

## 请求参数

分页参数见[公共请求参数](request.md#公共请求参数)。时间区间包含起点，终点不包含在内。

| 名称            | 类型     | 必填 | 描述                                                    |
| ------------- | ------ | -- | ----------------------------------------------------- |
| `granularity` | string | 否  | 汇总粒度。`HOUR` 按小时，`DAY` 按天，默认 `DAY`。使用大写，其他值返回业务码 `400` |
| `startTime`   | string | 否  | 起点，包含。使用接口时区，格式为 `yyyy-MM-dd HH:mm:ss`                |
| `endTime`     | string | 否  | 终点，不包含。格式与时区同起点                                       |
| `subjectType` | string | 否 | `PERSONAL` 查询本人，`TEAM` 查询当前管理的有效团队。留空按[查询账户](../README.md#查询账户)规则选择账户 |
| `app_key_id`  | string | 否  | API Key 的公开标识。1–128 个字符，区分大小写，精确匹配。省略时查询当前账户下全部 Key   |

## 返回参数

以下字段位于 `data.list[]`。

| 名称                       | 类型            | 描述                                                                                                              |
| ------------------------ | ------------- | --------------------------------------------------------------------------------------------------------------- |
| `date`                   | string        | 使用接口时区。`HOUR` 返回该小时的起点，如 `2026-11-19 10:00:00`（`yyyy-MM-dd HH:mm:ss`）。`DAY` 返回账务日期，如 `2026-11-19`（`yyyy-MM-dd`） |
| `apiKeyId`               | string 或 null | API Key 标识。历史记录未包含标识时为 null                                                                                     |
| `currency`               | string        | 本组结算币种                                                                                                          |
| `requestCount`           | int64         | 本组在该小时或该日的请求数                                                                                                   |
| `chargedRequestCount`    | int64         | 已入账的笔数，含零金额结算                                                                                                   |
| `notChargedRequestCount` | int64         | 仍在处理或结算已拒绝的笔数                                                                                                   |
| `isFinal`                | boolean       | 本条汇总的消费金额已结算入账为 true，其它为 false                                                                                  |
| `amount`                 | string        | 消费金额合计                                                                                                          |

## 请求样例

假设按接口时区在 2026 年 11 月 20 日 02:00 查询，获取 11 月 18 日和 19 日全部 API Key 的日用量，取第一页。以下两种调用等效。

**按天查询 · GET**

```bash
curl --get 'https://api.example.com/open-api/ai/v1/billing/usage' \
  --header "Authorization: Bearer ${API_TOKEN}" \
  --data-urlencode 'granularity=DAY' \
  --data-urlencode 'startTime=2026-11-18 00:00:00' \
  --data-urlencode 'endTime=2026-11-20 00:00:00' \
  --data-urlencode 'pageNo=1' --data-urlencode 'pageSize=10'
```

**按天查询 · POST**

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

以下两种调用均查询 11 月 18 日 23:00 至 19 日 01:00 的两个完整小时。

**按小时查询 · GET**

```bash
curl --get 'https://api.example.com/open-api/ai/v1/billing/usage' \
  --header "Authorization: Bearer ${API_TOKEN}" \
  --data-urlencode 'granularity=HOUR' \
  --data-urlencode 'startTime=2026-11-18 23:00:00' \
  --data-urlencode 'endTime=2026-11-19 01:00:00'
```

**按小时查询 · POST**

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

## 返回样例

**按天汇总**

两个 API Key 每天各有一条人民币汇总记录，共四条，均已结算入账。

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

**按小时汇总**

本例中，11 月 18 日 23 时和 19 日 0 时各有一个 Key 产生消费。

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
