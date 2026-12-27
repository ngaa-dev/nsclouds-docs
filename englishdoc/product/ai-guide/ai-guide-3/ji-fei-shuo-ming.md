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

**Basic Log Information** deepseek-v4.1-flash-large2 Token count: 31.1K (3.9K + 207 + 27K) Original input tokens = 3.9K, output tokens = 207, cached tokens = 27K.

**Calculation Process** Input price: ¥0.20 / 1M tokens Output price: ¥1.00 / 1M tokens Cache read price: ¥0.0365 / 1M tokens

(3.9K input tokens / 1M tokens) × ¥0.20 + (207 output tokens / 1M tokens) × ¥1.00 + (27K cached tokens / 1M tokens) × ¥0.0365 = ¥0.001972

## Billing rules

* Requests that do not reach the model, including invalid parameters, authentication failures, or rate limiting, are not billed.
* Requests returning 500, 503, or 504 due to platform service failures are not billed.
* Requests reaching the model and entering inference, with status 200 or 499, are billed in full.

> <mark style="color:$success;">**Best practices**</mark>
>
> * <mark style="color:$success;">Set</mark> <mark style="color:$primary;">`max_tokens`</mark> <mark style="color:$success;">to control maximum generation length and avoid unnecessary token consumption</mark>
> * <mark style="color:$success;">To stop generation early, use</mark> <mark style="color:$primary;">`max_tokens`</mark> <mark style="color:$success;">to limit generation in advance rather than disconnecting</mark>
> * <mark style="color:$success;">Set an appropriate client timeout (at least 60 seconds is recommended) to avoid unexpected disconnections</mark>
