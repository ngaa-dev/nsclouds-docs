---
icon: bolt
description: Set up an NSCloud account, select a model, and make your first API request.
---

# Getting started

Follow this guide to prepare your account and make your first model API request. You need an active account with access to the service you intend to use.

## 1. Create an account and sign in

Open the [NSCloud console](https://console.nscloud.ai/) and follow the registration steps. If you already have an account, sign in directly.

## 2. Prepare your account and billing

Complete any required [identity verification](../../account-guide/account-guide-2/shi-ming-ren-zheng.md) as prompted, then check your balance and payment status in the billing area. For top-up instructions, see [Account funding and management](../../account-guide/account-guide-2/zhang-hu-chong-zhi-yu-guan-li.md).

The console also provides [subscription plans](https://console.nscloud.ai/aillm/packages). Before using a plan, check its eligible models, validity period, allowances, and rate limits. Available purchase options and eligibility depend on the current console offering.

## 3. Choose and test a model

Review capabilities, pricing, and availability in the [model catalog](https://console.nscloud.ai/aillm/model), then open [New chat](https://console.nscloud.ai/aillm/chat) to evaluate the model. See the [Playground](zai-xian-ti-yan.md) guide for details.

## 4. Create an API key

Open [API Keys](https://console.nscloud.ai/aillm/api-keys), create a credential for model requests, and save it as instructed. Load the key from an environment variable or protected configuration. Do not include the credential in public repositories, browser code, or shared documents.

The Management API uses a separate API Token. Do not use that token as a model API key.

## 5. Make your first request

In the top navigation, open **API Center → AI Gateway Model API** and select the capability, provider, and endpoint:

1. Confirm the model ID and supported protocol.
2. Configure the service URL, authentication headers, and required parameters as documented.
3. Run the endpoint's request example and check the status code and response.

The console URL is for browser access. Use the model API service URL specified in the relevant endpoint documentation.

To connect a coding tool or agent, see [Supported integrations](../ai-guide-4/README.md).

## 6. Review usage and troubleshoot

After making requests, review costs and usage on the [Usage](https://console.nscloud.ai/aillm/usage) page and check request status in [Request logs](https://console.nscloud.ai/aillm/logs). If a request fails, verify the credentials, model ID, parameters, and account status. For further assistance, see the [FAQ](../../help-center/help-center.md) or [submit a support ticket](../../help-center/wen-ti-gong-dan-ti-jiao.md).
