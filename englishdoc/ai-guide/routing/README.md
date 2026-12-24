---
icon: route
---

# Intelligent routing

Intelligent routing gives applications a shared entry point that selects a candidate model according to configured rules or classification. Applications call a published router identifier while administrators maintain candidate selection. Use it when task quality, latency, and cost require different model choices.

[Routing console](https://aigateway.nsclouds.com/ui/models-and-endpoints/?tab=auto-routers) · [Tutorial](routing-tutorial.md)

## Use cases

| Scenario                  | Approach                                              | Validate                                   |
| ------------------------- | ----------------------------------------------------- | ------------------------------------------ |
| Different task difficulty | Assign suitable candidates to simple and complex work | Classification against actual task quality |
| Multiple workloads        | Select candidates under permitted business rules      | Protocol, data, and access requirements    |
| Model changes             | Evaluate candidate configuration in a test router     | Output differences, cost, and rollback     |

Routing centralizes selection logic. It does not guarantee a particular model, savings percentage, or latency. Candidate capabilities, context limits, permissions, quotas, and availability still apply.

## Types and access

The page frontend includes Complexity, Semantic, Adaptive, and Quality type presentation. Complexity supports difficulty tiers; Semantic concerns semantic matching. Consult deployment details for other selection rules and editable settings. A visible type does not establish that your team can create or use it.

Configuration access depends on role, team scope, and deployment. Calling applications use authorized model credentials and do not need configuration administration privileges.

## Related capabilities

Routing chooses a model. Retries and fallback handle failures and require separate policy review. Session affinity concerns keeping a session on a selected model or backend. [Semantic caching](../ai-guide-3/yu-yi-huan-cun-shi-yong.md) reuses matching responses. These capabilities have different settings and acceptance criteria.

Do not infer automatic failover or the actual serving model from a router alias. Use authorized routing tests, logs, and consumption records.

## Cost, data, and rollout

Review model execution, classification or matching calls, retries, and cache settlement. Deployment terms, packages, and bills determine charges. Connection tests can invoke models; check candidates and costs first.

Review candidate providers under [security guidance](../../product/security.md). Validate quality, success, latency, and spending with fixed inputs and keep a verified rollback configuration.

## Sources

[Deployment console](https://aigateway.nsclouds.com/ui/models-and-endpoints/?tab=auto-routers). For generic alias invocation, see [LiteLLM Auto Routing](https://docs.litellm.ai/docs/proxy/auto_routing); upstream defaults do not establish deployment commitments.

## Choosing a configuration

| Mode       | Configure                                              | Validate                                            |
| ---------- | ------------------------------------------------------ | --------------------------------------------------- |
| Complexity | Tiers, candidate models, classifier, and default model | Appropriate selection for simple and complex inputs |
| Semantic   | Matching examples, embedding model, and default model  | Paraphrases and unmatched input                     |

The public frontend provides editors for Complexity and Semantic, with type presentation for Adaptive and Quality. This does not establish creation or editing access for every type.

Complexity settings also include presets, classifiers, and semantic matching. Validate minimal settings first. Changing a preset can replace classifier and model choices; review changes before applying.

These details were checked against public frontend assets on 2026-12-22. Backend availability, saving, and model invocation have not been verified with an authenticated account.
