---
icon: lobster
---

# OpenClaw

OpenClaw（原名 Moltbot，过渡名 Clawdbot）是一个开源的 AI 代理平台，它将对话式 AI 带入多个消息渠道，包括钉钉、飞书、微信等。它支持多个 LLM 提供商，并允许您运行可以在所有这些平台之间交互的 AI 代理。

## 配置NS.AI网关

{% stepper %}
{% step %}
### 前置条件

1. 注册登录到：[NS.AI网关](https://console.nsclouds.com/)
2. 导航到您的： [API 密钥页面](https://console.nsclouds.com/aillm/api-keys)
3. 创建新的 API 密钥
4. 复制您的密钥
{% endstep %}

{% step %}
### 选择模型和认证您的API密钥

1、将 NS.AI网关地址和选择的模型添加到您的 \~/.openclaw/openclaw.json：

```
{
  "models": {
    "mode": "merge",
    "providers": {
      "nsclouds": {
        "baseUrl": "https://aillm.nsclouds.com/v1",
        "api": "openai-completions",
        "models": [
          {
            "id": "zai/glm-4.7",
            "name": "GLM 4.7",
            "api": "openai-completions",
            "contextWindow": 200000,
            "maxTokens": 8192,
            "reasoning": false,
            "input": ["text"],
            "cost": {
              "input": 0.0002,
              "output": 0.0011,
              "cacheRead": 0.00003,
              "cacheWrite": 0
            }
          }
        ]
      }
    }
  },
  "agents": {
    "defaults": {
      "model": {
        "primary": "nsclouds/zai/glm-4.7"
      },
      "models": {
        "nsclouds/zai/glm-4.7": {
          "alias": "GLM"
        }
      }
    }
  }
}
```

2、设置API密钥到环境变量

```bash
mkdir -p ~/.config/systemd/user/openclaw-gateway.service.d
cat > ~/.config/systemd/user/openclaw-gateway.service.d/nsclouds-env.conf << 'EOF'
[Service]
Environment=NS_API_KEY=sk-xxxxxxxxxx
EOF

```
{% endstep %}

{% step %}
### 重启OpenClaw

更新配置后，启动或重新启动 OpenClaw：<mark style="color:$primary;">`$openclaw gateway restart`</mark>
{% endstep %}
{% endstepper %}
