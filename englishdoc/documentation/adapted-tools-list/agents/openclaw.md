---
icon: lobster
---

# OpenClaw

OpenClaw (formerly Moltbot, transitional name Clawdbot) is an open-source AI agent platform that brings conversational AI into multiple messaging channels, including DingTalk, Feishu, WeChat, and more. It supports multiple LLM providers and allows you to run AI agents that can interact across all these platforms.

## Configure NSCloud AI Gateway

{% stepper %}
{% step %}
### Prerequisites

1. Register and sign in to: [NSCloud AI Gateway](https://console.nscloud.ai/)
2. Navigate to your: [API Keys page](https://console.nscloud.ai/aillm/api-keys)
3. Create a new API key
4. Copy your key
{% endstep %}

{% step %}
### Select a model and authenticate your API key

1. Add the NSCloud AI Gateway address and the selected model to your \~/.openclaw/openclaw.json:

```json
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

2. Set the API key as an environment variable

```shellscript
mkdir -p ~/.config/systemd/user/openclaw-gateway.service.d
cat > ~/.config/systemd/user/openclaw-gateway.service.d/nsclouds-env.conf << 'EOF'
[Service]
Environment=NS_API_KEY=sk-xxxxxxxxxx
EOF
```
{% endstep %}

{% step %}
### Restart OpenClaw

After updating the configuration, start or restart OpenClaw: $openclaw gateway restart
{% endstep %}
{% endstepper %}
