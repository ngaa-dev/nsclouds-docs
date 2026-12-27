---
icon: route
---

# Intelligent routing tutorial

Validate candidate connections, routing decisions, then application invocation. Read the [overview](./) and prepare an authorized account, available candidate models, and test credentials.

## 1. Open the console

Sign in to the [routing page](https://aigateway.nsclouds.com/ui/models-and-endpoints/?tab=auto-routers) and select **Auto-Routers**. Confirm environment, team, and models. Ask an administrator to review access if the tab or creation action is unavailable.

For an existing router, obtain its exact invocation identifier, protocol, API address, and authorized credentials, then skip to step 5.

## 2. Create a test router

When authorized, choose **Add Auto Router** and enter a unique **Auto Router Name**. Use a separate test name. Select candidates using the configuration mode available in your deployment. For complexity tiers, assign authorized models and review the required default model. Start with minimal settings.

Check team scope, candidate protocol and modality support, context limits, tools, classification costs, default behavior, and failure handling. A default selection and model-request failure policy are separate concerns. Confirm the saved public invocation identifier rather than using an internal provider path.

### Example: start with complexity tiers

1. Use a separate name such as `docs-routing-test`; this is an example, not a provisioned model.
2. Assign authorized models to the tiers for simple and complex tasks. Complete other tiers and the default model required by the form.
3. Review preset changes to classifiers and candidates. Configure a classifier model if the selected method requires one.
4. Validate a simple question and analysis with multiple constraints before adjusting tiers. Record expected selection, actual selection, and output quality after each change.

For Semantic configuration, supply matching examples, an embedding model, and a default model as required by the UI. Test paraphrases and unmatched input. Use the deployed configuration's threshold rather than copying defaults from other environments.

## 3. Test connections

Run **Test Connection**. It can call configured tier, classification, default, or embedding models and may incur charges. Resolve permissions, availability, parameters, and quota errors for each target. A successful minimal connection test does not validate business quality or routing decisions.

## 4. Test decisions and save

Where available, run **Test Routing** with redacted inputs and review the displayed selection and reason. Otherwise, validate saved configuration with test requests and accessible logs.

| Test                                    | Review                                         |
| --------------------------------------- | ---------------------------------------------- |
| Simple question or summary              | Expected tier and acceptable output            |
| Analysis with multiple constraints      | Classification and completeness                |
| Input outside configured rules          | Default behavior                               |
| Multi-turn, long-input, or tool request | Test only supported capabilities and protocols |

Save, reopen details, and record candidates, configuration version or modification time, and acceptance results. Use a test router for initial experiments.

## 5. Call from an application

Obtain the real API endpoint, protocol, and router identifier from details or an administrator. The following request applies **only after Chat Completions support is confirmed**. Use the corresponding reference for other protocols.

Save as `request.json`, replacing `YOUR_ROUTER_MODEL_ID` with the authorized invocation identifier:

```json
{
  "model": "YOUR_ROUTER_MODEL_ID",
  "messages": [
    {"role": "user", "content": "Explain the purpose of this test in one sentence."}
  ],
  "stream": false
}
```

Set `CHAT_COMPLETIONS_URL` to the full endpoint and `API_KEY` to the model credential:

```bash
curl --fail-with-body "$CHAT_COMPLETIONS_URL" \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  --data-binary @request.json
```

Supply values from your environment. The console URL does not establish an API endpoint. Do not substitute a management Token or expose complete credentials in files or shared logs.

## 6. Verify and roll out

Inspect status and response structure, then correlate routing tests, logs, and usage. The response `model` field may remain an alias. Statistics visibility depends on role; ask an administrator where necessary.

Compare quality, latency, success, and total cost against a fixed-model baseline using the same test set. Expand gradually after acceptance. Inventory clients before changing or deleting a router; deleting an active alias affects requests. Restore verified configuration or a verified fixed model for rollback; see [migration](../migration.md).

## Troubleshooting

* Missing or unauthorized router: check environment, team, identifier, and credential access.
* Successful connection but failing application: check protocol, tools, modality, and context compatibility.
* Unexpected selection: keep redacted inputs, review rules, tiers, and defaults, and change one setting category at a time.
* Higher latency or cost: review classification, matching, retries, candidate pricing, and request sizes.

Use the [support template](../../../help-center/troubleshooting.md) with router identifier, time, request identifier, and a redacted minimal request. Never include complete keys.
