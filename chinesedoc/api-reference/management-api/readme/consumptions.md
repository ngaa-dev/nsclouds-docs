---
icon: code
description: 按请求追踪模型调用、Token 用量与结算金额，支持精确对账。
---

# 消费明细查询

## 请求地址

GET 或 POST `/open-api/ai/v1/billing/consumptions`

## 接口描述

按请求开始时间查询每笔消费的模型、Token 用量及结算金额。

## 请求参数

| 名称 | 类型 | 必填 | 描述 |
| --- | --- | --- | --- |
| `startTime` | string | 否 | 起点，包含。使用接口时区，格式为 `yyyy-MM-dd HH:mm:ss` |
| `endTime` | string | 否 | 终点，不包含。格式与时区同起点 |
| `requestId` | string | 否 | 客户端请求唯一标识。1–128 个字符，区分大小写，精确匹配 |
| `subjectType` | string | 否 | `PERSONAL` 查询本人，`TEAM` 查询当前管理的有效团队。留空按[查询账户](../README.md#查询账户)规则选择账户 |
| `app_key_id` | string | 否 | API Key 的公开标识。1–128 个字符，区分大小写，精确匹配。省略时查询当前账户下全部 Key |

指定 `requestId` 时，可以省略两个时间参数，直接在当前账户已开放的全部历史明细中查询匹配该客户端请求 ID 的结算记录。省略 `startTime` 可查至数据开放起点，传入时按指定起点筛选，可跨越 3 小时及常规历史窗口。省略 `endTime` 时取当前时间减 10 分钟，显式终点也须在此边界以内。起点须早于终点。同时传入 `app_key_id` 时，两项都须匹配，无匹配返回空列表。

## 返回参数

下表字段均位于 `data.list[]`。金额与用量明细分别位于 `billing` 和 `usage` 对象。

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| `requestId` | string 或 null | 客户端请求 ID |
| `apiKeyId` | string 或 null | API Key 标识，对应请求参数 `app_key_id`。历史记录未包含标识时为 null |
| `apiKeyAlias` | string 或 null | 请求发生时的 Key 别名，未知为 null |
| `model` | string | 模型名称 |
| `requestedAt` | integer | 请求开始时间 |
| `finishedAt` | integer 或 null | 请求结束时间，未知为 null |
| `httpStatus` | integer 或 null | 本次模型调用的 HTTP 状态码，未知为 null |
| `billingStatus` | string | 计费状态。CHARGED 表示已入账且金额大于零 |
| `isFinal` | boolean | 已入账（含零金额）为 true，其它状态为 false |
| `billing.currency` | string | 本笔结算币种 |
| `billing.amount` | string 或 null | 已入账金额，含代金券覆盖部分。零消费为 "0.0000000000"，处理中或拒绝时为 null |

`usage` 对象的字段如下。未知数量为 null，已知为零时返回 0。

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| `promptTokens` | int64 或 null | 输入 Token 数 |
| `completionTokens` | int64 或 null | 输出 Token 数 |
| `totalTokens` | int64 或 null | 总 Token 数 |
| `promptTokensDetails.cachedTokens` | int64 或 null | 输入 Token 中命中缓存的数量 |
| `completionTokensDetails.reasoningTokens` | int64 或 null | 输出 Token 中的推理数量 |

## 请求样例

使用请求标识查询指定 API Key 的一笔历史消费，无需知道调用日期。以下两种调用等效。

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

## 返回样例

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
