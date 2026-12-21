---
icon: lobster
---

# OpenClaw

OpenClaw (formerly Moltbot, with Clawdbot as an interim name) is an open-source agent platform bringing conversational AI to messaging channels such as DingTalk, Feishu, and WeChat. It supports multiple LLM providers and agents that interact across these platforms.

## Configure NSCloud AI Gateway

{% stepper %}
{% step %}
### Prerequisites

1. Register and sign in: [NSCloud AI Gateway](https://console.nsclouds.com/)
2. Open your [API Keys page](https://console.nsclouds.com/aillm/api-keys)
3. Create a new API Key
4. Copy your key
{% endstep %}

{% step %}
### Select a model and authenticate with your API Key

1. Add the NSCloud AI Gateway URL and selected model to \~/.openclaw/openclaw.json:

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

2. Configure the API Key as an environment variable

```bash
mkdir -p ~/.config/systemd/user/openclaw-gateway.service.d
cat > ~/.config/systemd/user/openclaw-gateway.service.d/nsclouds-env.conf << 'EOF'
[Service]
Environment=NS_API_KEY=sk-xxxxxxxxxx
EOF

```
{% endstep %}

{% step %}
### Restart OpenClaw

After updating the configuration, start or restart OpenClaw:<mark style="color:$primary;">`$openclaw gateway restart`</mark>
{% endstep %}
{% endstepper %}
