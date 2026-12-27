---
icon: terminal
layout:
  width: default
  title:
    visible: false
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: true
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
  anchors:
    visible: true
---

# WorkBuddy / CodeBuddy

## WorkBuddy / CodeBuddy

WorkBuddy and CodeBuddy provide agent capabilities and coding assistance. It supports custom models through local configuration and connects to NSCloud AI Gateway using the OpenAI-compatible Chat Completions API.

## 1. Install WorkBuddy / CodeBuddy

* Install WorkBuddy / CodeBuddy and sign in.
* Open a project directory at least once to create the local configuration directory.
* Create an API Key from NSCloud AI Gateway key management.

## 2. Configure custom models

{% stepper %}
{% step %}
Select Configure Custom Model.

<figure><img src="../../../../.gitbook/assets/workbuddy-custom-model.png" alt="Open custom model configuration in WorkBuddy"><figcaption><p>Open custom model configuration in WorkBuddy</p></figcaption></figure>
{% endstep %}

{% step %}
Add the gateway settings:

* **Provider**: Custom
* **Endpoint**: `https://aillm.nscloud.ai/v1/chat/completions`
* **API Key**: Enter your `sk-` key
* **Model name**: Enter an available gateway model ID, such as `deepseek-v4.1-flash`, as shown in the screenshot
* **Advanced settings**: Enable options according to model capabilities. Only Tool Calling is selected in the screenshot. Enable Image Input only for models supporting images. Do not select OpenAI Responses API when using the Chat Completions endpoint described here
{% endstep %}

{% step %}
Click Test Connection and save after a successful test.

<figure><img src="../../../../.gitbook/assets/workbuddy-connection.png" alt="Enter gateway settings and test the connection"><figcaption><p>Enter gateway settings and test the connection</p></figcaption></figure>
{% endstep %}

{% step %}
Select the newly added custom model in the conversation dropdown.

<figure><img src="../../../../.gitbook/assets/workbuddy-model-select.png" alt="Select the custom gateway model"><figcaption><p>Select the custom gateway model</p></figcaption></figure>
{% endstep %}
{% endstepper %}

## 3. Getting started

Submit a test prompt and verify that the selected custom model returns a response.

<figure><img src="../../../../.gitbook/assets/workbuddy-chat.png" alt="Chat using the custom gateway model"><figcaption><p>Chat using the custom gateway model</p></figcaption></figure>

{% hint style="info" %}
Screenshots use WorkBuddy. CodeBuddy labels and layouts may vary by version. Locate the custom model configuration in the installed client and apply the gateway parameters documented above.
{% endhint %}
