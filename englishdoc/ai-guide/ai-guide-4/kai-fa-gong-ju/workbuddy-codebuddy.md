---
icon: code
---

# WorkBuddy / CodeBuddy

<figure><img src="../../../.gitbook/assets/codebuddy-logo.svg" alt="Official WorkBuddy / CodeBuddy icon" width="64"><figcaption></figcaption></figure>

WorkBuddy / CodeBuddy provides agents and coding assistance. It supports custom models through local configuration and connects to NewStream AI Gateway using the OpenAI-compatible Chat Completions API.

## 1、Install WorkBuddy / CodeBuddy

* Install WorkBuddy / CodeBuddy and sign in.
* Open a project directory at least once to create the local configuration directory.
* Get an API Key from NewStream AI Gateway key management.

## 2、Configure custom models

{% stepper %}
{% step %}
Select Configure Custom Model.

<figure><img src="../../../.gitbook/assets/workbuddy-custom-model.png" alt="Open custom model configuration in WorkBuddy"><figcaption><p>Open custom model configuration in WorkBuddy</p></figcaption></figure>
{% endstep %}

{% step %}
Add the gateway settings:

* **Provider**：Custom
* **Endpoint**：`https://aillm.nscloud.ai/v1/chat/completions`
* **API Key**：Enter your `sk-` key
* **Model name**：Enter an available gateway model ID, such as `deepseek-v4.1-flash`, as shown in the screenshot
* **Advanced settings**：Enable options according to model capabilities. Only Tool Calling is selected in the screenshot. Enable Image Input only for models supporting images. Do not select OpenAI Responses API when using the Chat Completions endpoint described here
{% endstep %}

{% step %}
Click Test Connection and save after a successful test.

<figure><img src="../../../.gitbook/assets/workbuddy-connection.png" alt="Enter gateway settings and test the connection"><figcaption><p>Enter gateway settings and test the connection</p></figcaption></figure>
{% endstep %}

{% step %}
Select the newly added custom model in the conversation dropdown.

<figure><img src="../../../.gitbook/assets/workbuddy-model-select.png" alt="Select the custom gateway model"><figcaption><p>Select the custom gateway model</p></figcaption></figure>
{% endstep %}
{% endstepper %}

## 3、Get started

Send a message, such as `hello`, to confirm the selected custom model responds.

<figure><img src="../../../.gitbook/assets/workbuddy-chat.png" alt="Chat using the custom gateway model"><figcaption><p>Chat using the custom gateway model</p></figcaption></figure>

{% hint style="info" %}
Screenshots use WorkBuddy. CodeBuddy labels and layouts may vary by version. Find the custom model settings in your client and enter the same gateway parameters.
{% endhint %}
