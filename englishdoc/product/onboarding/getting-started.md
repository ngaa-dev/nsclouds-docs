---
icon: terminal
---

# First API Call

1. Sign in and confirm the target model and its exact identifier in the model catalog.
2. Create a model credential on the API Keys page and store it in protected server configuration.
3. Obtain the URL, authentication requirements and minimal request example from the [Model API reference](../../api-reference/zh/).
4. Send the request using the documented protocol and inspect the HTTP status and response body.
5. Verify the request and cost in [Usage and Logs](../../ai-guide/observability.md).

Model calls use an API Key; console queries use an API Token. These credentials are not interchangeable. Keep full credentials out of public code and logs.

## Send a request with curl

This example applies to models supporting Chat Completions. Run it in a macOS or Linux terminal, or Git Bash / WSL on Windows. In Windows PowerShell, use `curl.exe` and adapt environment variables and line continuation to PowerShell syntax.

Set your gateway API Key and a model ID available in the console, replacing the placeholders:

```bash
export NSCLOUD_API_KEY="your gateway API Key"
export NSCLOUD_MODEL="your model ID"
```

Send a non-streaming chat request:

```bash
curl --include --show-error --request POST \
  'https://aillm.nscloud.ai/v1/chat/completions' \
  --header "Authorization: Bearer ${NSCLOUD_API_KEY}" \
  --header 'Content-Type: application/json' \
  --data "{\"model\":\"${NSCLOUD_MODEL}\",\"messages\":[{\"role\":\"user\",\"content\":\"Hello, please introduce yourself briefly.\"}],\"stream\":false}"
```

| Option                           | Description                                                                                                                    |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| `--request POST`                 | Send a POST request to the gateway's `/v1/chat/completions` endpoint. Replace the address if you use a dedicated gateway.      |
| `Authorization: Bearer ...`      | Authenticate with an API Key, keeping a space after `Bearer`.                                                                  |
| `Content-Type: application/json` | Declare a JSON request body.                                                                                                   |
| `--data`                         | Provide the body: `model` is the exact model ID, `messages` contains the conversation, and `role: user` identifies user input. |
| `stream: false`                  | Return the complete response at once for easier inspection.                                                                    |
| `--include`, `--show-error`      | Display response headers, including the HTTP status, and report curl transport errors.                                         |

A successful request typically returns HTTP `200`. Read the reply from `choices[0].message.content` and usage from `usage`, depending on the model's response fields. For `401`, check the key and authentication header; for `403`, check permissions; for `429`, check quota and rate limits. Use the response body to investigate other errors.

This example is for Chat Completions. For Responses, Messages or other protocols, adjust the path, authentication headers and body according to the [Model API reference](../../api-reference/zh/). Model requests consume usage; check the cost in the console.

For errors, see [Troubleshooting](../../help-center/troubleshooting.md).
