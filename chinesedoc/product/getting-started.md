# 第一次 API 调用

## 准备

1. 登录[控制台](https://console.nscloud.ai/)，确认账号、团队及可用余额或套餐权益。
2. 在模型工厂选择模型，记录准确的模型标识及支持协议。
3. 在 API Keys 页面创建模型调用凭证，并保存到服务端受保护的配置中。
4. 从[模型 API 文档](../api-reference/zh/README.md)取得完整请求地址、认证要求及参数说明。

## 发起请求

以下示例适用于支持 Chat Completions 且使用 Bearer 认证的接口。将 `CHAT_COMPLETIONS_URL`、`API_KEY` 设置为实际请求地址和模型凭证，并将 `YOUR_MODEL_ID` 替换为模型标识。

```bash
curl --fail-with-body "$CHAT_COMPLETIONS_URL" \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"YOUR_MODEL_ID","messages":[{"role":"user","content":"你好，请简要介绍你的能力。"}],"stream":false}'
```

其他协议请使用对应接口示例。模型 API Key 与控制台 API Token 不可互换。

## 核对结果

检查 HTTP 状态及响应正文，确认返回模型输出；随后在[用量与日志](observability.md)中核对请求记录与费用。统计可能存在延迟。

调用失败时，先核对地址、模型标识、凭证及账户状态，再按[故障排查](troubleshooting.md)定位。
