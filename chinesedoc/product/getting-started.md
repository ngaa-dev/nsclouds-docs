---
icon: terminal
---

# 第一次 API 调用

1. 登录控制台，在模型工厂确认目标模型及其准确标识。
2. 在 API Keys 页面创建模型调用凭证，保存到服务端受保护的配置中。
3. 从[模型 API 文档](../api-reference/zh/README.md)取得请求地址、认证方式和最小请求示例。
4. 按对应协议发起请求，检查 HTTP 状态及响应正文。
5. 在[用量与日志](observability.md)中核对请求记录和消费。

模型调用使用 API Key，控制台 API 查询使用 API Token，两类凭证不可互换。请勿将完整凭证写入公开代码或日志。

调用异常时参阅[故障排查](troubleshooting.md)。
