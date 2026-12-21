# From evaluation to integration

## Prerequisites

Prepare an account, an application environment you can administer, and representative test inputs. Confirm team membership before creating credentials and testing if costs will be managed by a team.

## Workflow

1. Sign in, complete required verification, and check account status in the finance center. Review funds or subscription benefits as appropriate.
2. Check capabilities, price, availability, and model identifier in the model catalog. Display names do not necessarily match API identifiers.
3. Try representative prompts in new chat. Confirm support for image or audio inputs where needed.
4. Create a model API Key and save its full value in protected server-side configuration.
5. Select the capability and provider in API Center. Check endpoint, protocol, authentication, parameters, and limits; send the smallest documented request.
6. Inspect HTTP status and response content. For streaming, verify event handling and interrupted-stream errors.
7. Correlate the request with usage and logs. Record time, model, and credential ownership. Reporting and settlement can be delayed; an immediate balance reading alone does not establish request failure.

See the [getting-started guide](../ai-guide/ai-guide-2/xin-shou-zhi-yin.md) for existing procedures and [supported tools](../ai-guide/ai-guide-4/README.md) for tool integration.

## Acceptance criteria

The application receives a protocol-compliant response, output meets the task, and errors are recorded and surfaced. Usage and consumption can be correlated within supported query windows. Online chat testing must be followed by validation of the application's credentials, network, and request format.

## Before launch

* Separate test and production credentials; assign ownership and rotation procedures.
* Configure timeouts, concurrency limits, bounded retries, and error reporting.
* Evaluate quality, latency, and cost on typical and edge-case inputs.
* Confirm funds, subscription scope, team budgets, and responsibility for spending anomalies.
* Review terms against business data requirements and redact inputs and logs as appropriate.
