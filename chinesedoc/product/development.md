---
icon: book-open
---

# 开发与 API 参考

本章节按开发任务串联鉴权、接口参考、客户端与集成说明。具体路径、方法、入参、出参、示例及错误码由[API中心](../api-reference/README.md)维护，避免在操作指南中重复定义协议。

## API 总览

| 类型 | 用途 | 认证与参考 |
| --- | --- | --- |
| AI 网关模型 API | 对话、图像、音频、向量等目标模型能力 | 使用模型 API Key，详见[模型 API](../api-reference/zh/README.md)及对应接口 |
| 控制台 API | 消费、用量及余额查询 | 使用独立 API Token，详见[接入指南](../api-reference/management-api/readme/request.md) |

## 开发顺序

1. 按[环境准备](prerequisites.md)核对网络、运行时与权限。
2. 按[API 接入与凭证管理](api-access.md)选择协议、地址及凭证。
3. 从目标接口复制最小请求，再逐步加入业务参数；不要将不同协议的示例混用。
4. 按[客户端与集成教程](integrations.md)配置 SDK 或工具。
5. 在[用量与日志](observability.md)核对结果，按[迁移指南](migration.md)管理后续变更。

## 错误、限流与扩展

通用排查见[故障排查与支持](troubleshooting.md)。HTTP 状态、业务错误码和流中错误需分别处理；配额及速率限制取决于模型、账户和套餐，以接口及控制台为准。并发控制、有界重试和缓存建议见[最佳实践](production.md)。

智能路由的配置与调用边界见[智能路由](routing.md)。自定义集成先确认目标接口支持的字段和权限，再扩展业务编排；未公开的管理接口和内部路由配置不作为客户 API 使用。
