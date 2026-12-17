---
icon: terminal
---

# OpenCode

<figure><img src="../../../.gitbook/assets/opencode-logo.png" alt="Official OpenCode icon" width="64"><figcaption></figcaption></figure>

OpenCode is an open-source AI coding assistant available through a terminal, web interface, and other clients.

## 1、Migrate an existing installation to NewStream AI Gateway

{% stepper %}
{% step %}
Upgrade OpenCode to the latest version (requires `>= v1.18.30`):

```bash
opencode upgrade
```
{% endstep %}

{% step %}
Start OpenCode:

```bash
opencode
```
{% endstep %}

{% step %}
Enter `/connect`, then `custom`, and select the custom provider.
{% endstep %}

{% step %}
Enter the gateway URL:`https://aillm.nscloud.ai/v1`。
{% endstep %}

{% step %}
Enter your gateway API Key (starting with `sk-`, available from gateway key management).

<figure><img src="../../../.gitbook/assets/opencode-api-key.png" alt="Enter the gateway API Key in OpenCode"><figcaption><p>Enter the gateway API Key in OpenCode</p></figcaption></figure>
{% endstep %}

{% step %}
Select a gateway model, such as `deepseek-flash` or `deepseek-v4-pro`.

<figure><img src="../../../.gitbook/assets/opencode-model.png" alt="Select a model in OpenCode"><figcaption><p>Select a model in OpenCode</p></figcaption></figure>
{% endstep %}
{% endstepper %}

## 2、Install OpenCode from scratch

{% stepper %}
{% step %}
**Install OpenCode**

Install or upgrade from the official download page:[https://opencode.ai/zh/download](https://opencode.ai/zh/download)

> To avoid compatibility issues, upgrade to the latest OpenCode release and ensure the version is `>= v1.18.30`.
{% endstep %}

{% step %}
**Run and configure**

```bash
opencode
```

* Enter `/connect`, then `custom`, and select the custom provider.
* Enter the gateway URL:`https://aillm.nscloud.ai/v1`。
* Enter your gateway API Key (starting with `sk-`, available from gateway key management).
* Select a gateway model, such as `deepseek-flash` or `deepseek-v4-pro`.
{% endstep %}
{% endstepper %}

{% hint style="info" %}
For first-time provider setup, API Key entry, and model selection, refer to the migration screenshots above. Actual versions and models may differ.
{% endhint %}
