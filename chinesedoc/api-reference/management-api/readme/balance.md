---
icon: code
description: 获取账户余额、信用总额度及尚未偿还的信用消费快照。
---

# 账户余额查询

## 请求地址

GET 或 POST `/open-api/account/v1/balance`

## 接口描述

查询当前账户的余额、信用总额度及尚未偿还的信用消费金额。账户选择规则见[账户范围](../#查询账户)。返回账户共享的资金信息。

## 请求参数

无业务请求参数。GET 直接请求接口地址且不携带请求体；POST 发送空 JSON 对象 `{}`。传入 `subjectType`、`app_key_id`、分页、时间或其他参数时返回业务码 `400`。

## 返回参数

以下字段直接位于 `data`，不返回 `list` 或 `total`。

| 名称              | 类型     | 描述                                 |
| --------------- | ------ | ---------------------------------- |
| `currency`      | string | 账户金额的币种，如 `CNY`、`USD`，与控制台账户展示币种一致 |
| `balance`       | string | 账户余额，信用额度和代金券单独计算                  |
| `creditTotal`   | string | 授予账户的信用总额度                         |
| `arrearsAmount` | string | 已使用且尚未偿还的信用消费金额，含尚未出账部分，不表示已经逾期    |
| `snapshotTime`  | int64  | 本次读取账户快照的时间，Unix 毫秒时间戳             |

金额均为固定 10 位小数的字符串，零金额返回 `"0.0000000000"`。充值优先偿还已用信用，剩余部分进入账户余额。

本接口返回查询时的账户快照，不适用[时间时区与可查询范围](request.md#时间时区与可查询范围)的历史时间范围及延迟边界。快照时间不代表该时刻之前发生的全部消费均已计入账户。账户不存在或不可用时返回业务码 `1030100007`。

## 请求样例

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

## 返回样例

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
