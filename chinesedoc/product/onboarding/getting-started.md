---
icon: terminal
---

# 第一次 API 调用

1. 登录控制台，在模型工厂确认目标模型及其准确标识。
2. 在 API Keys 页面创建模型调用凭证，保存到服务端受保护的配置中。
3. 从[模型 API 文档](../../api-reference/zh/)取得请求地址、认证方式和最小请求示例。
4. 按对应协议发起请求，检查 HTTP 状态及响应正文。
5. 在[用量与日志](../../ai-guide/observability.md)中核对请求记录和消费。

模型调用使用 API Key，控制台 API 查询使用 API Token，两类凭证不可互换。请勿将完整凭证写入公开代码或日志。

## 使用 curl 发起请求

以下示例适用于支持 Chat Completions 协议的模型。在 macOS、Linux 或 Windows 的 Git Bash / WSL 终端中运行；Windows PowerShell 用户请使用 `curl.exe`，并按 PowerShell 语法设置环境变量及换行。

先将网关 API Key 和控制台实际可用的模型 ID 设置为环境变量（将占位值替换为你的配置）：

```bash
export NSCLOUD_API_KEY="你的网关 API Key"
export NSCLOUD_MODEL="你的模型 ID"
```

发送一条非流式对话请求：

```bash
curl --include --show-error --request POST \
  'https://aillm.nscloud.ai/v1/chat/completions' \
  --header "Authorization: Bearer ${NSCLOUD_API_KEY}" \
  --header 'Content-Type: application/json' \
  --data "{\"model\":\"${NSCLOUD_MODEL}\",\"messages\":[{\"role\":\"user\",\"content\":\"你好，请简单介绍自己。\"}],\"stream\":false}"
```

| 参数                               | 说明                                                             |
| -------------------------------- | -------------------------------------------------------------- |
| `--request POST`                 | 使用 POST 方法向网关的 `/v1/chat/completions` 接口发送请求；如使用专属网关，请替换为对应地址。 |
| `Authorization: Bearer ...`      | 使用 API Key 认证，`Bearer` 后保留一个空格。                                |
| `Content-Type: application/json` | 声明请求正文为 JSON。                                                  |
| `--data`                         | 传入请求正文：`model` 是准确的模型 ID，`messages` 是对话消息，`role: user` 表示用户输入。 |
| `stream: false`                  | 等待完整响应后一次性返回，便于检查首次调用结果。                                       |
| `--include`、`--show-error`       | 显示 HTTP 响应头（含状态码），并在 curl 传输失败时输出错误信息。                         |

成功时通常返回 HTTP `200`，可在 JSON 的 `choices[0].message.content` 中查看模型回复，并在 `usage` 中核对用量（以模型实际响应字段为准）。`401` 时检查密钥与认证头，`403` 时检查访问权限，`429` 时检查额度及限流；其他错误请结合响应正文排查。

此示例仅适用于 Chat Completions；使用 Responses、Messages 或其他协议时，请按对应[模型 API 文档](../../api-reference/zh/)调整请求路径、认证头和正文。实际模型调用会产生用量，请在控制台核对消费。

调用异常时参阅[故障排查](../../help-center/troubleshooting.md)。
