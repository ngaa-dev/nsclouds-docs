---
icon: cubes
---

# Billing

## Billing method

Model requests are **billed by token consumption**, with input and output tokens accounted for separately. Each request is recorded for usage and billing queries and auditing. Costs consist of:

* **Input tokens**: Tokens consumed by the prompt sent to the model
* **Output tokens**: Tokens consumed by the model response

Total cost = input tokens × input unit price + output tokens × output unit price

{% hint style="info" %}
Token prices vary by model. See [Model catalog](https://console.nsclouds.com/aillm/model) for current prices.
{% endhint %}

<figure><img src="../../../.gitbook/assets/英——日志.png" alt=""><figcaption></figcaption></figure>

**Basic Log Information** deepseek-v4.1-flash-large2 Token count: 319K (319K + 207K + 27K), cached token count = 256K Original input tokens = 319K, output tokens = 207K, cached tokens = 256K.

**Calculation Process** Input price: ¥0.001200 / 1M tokens Output price: ¥0.004000 / 1M tokens Cache read price: ¥0.002400 / 1M tokens

(319K input tokens / 1M tokens) × ¥0.001200 + (256K cached tokens / 1M tokens) × ¥0.002400

(207K output tokens / 1M tokens) × ¥0.004000 = ¥0.0009972

## Billing rules

* Requests that do not reach the model, including invalid parameters, authentication failures, or rate limiting, are not billed.
* Requests returning 500, 503, or 504 due to platform service failures are not billed.
* Requests reaching the model and entering inference, with status 200 or 499, are billed in full.

> <mark style="color:$success;">**Best practices**</mark>
>
> * <mark style="color:$success;">Set</mark> <mark style="color:$primary;">`max_tokens`</mark> <mark style="color:$success;">to control maximum generation length and avoid unnecessary token consumption</mark>
> * <mark style="color:$success;">To stop generation early, use</mark> <mark style="color:$primary;">`max_tokens`</mark> <mark style="color:$success;">to limit generation in advance rather than disconnecting</mark>
> * <mark style="color:$success;">Set an appropriate client timeout (at least 60 seconds is recommended) to avoid unexpected disconnections</mark>
