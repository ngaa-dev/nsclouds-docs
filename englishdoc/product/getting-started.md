---
icon: terminal
---

# First API Call

1. Sign in and confirm the target model and its exact identifier in the model catalog.
2. Create a model credential on the API Keys page and store it in protected server configuration.
3. Obtain the URL, authentication requirements and minimal request example from the [Model API reference](../api-reference/zh/README.md).
4. Send the request using the documented protocol and inspect the HTTP status and response body.
5. Verify the request and cost in [Usage and Logs](observability.md).

Model calls use an API Key; console queries use an API Token. These credentials are not interchangeable. Keep full credentials out of public code and logs.

For errors, see [Troubleshooting](troubleshooting.md).
