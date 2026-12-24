---
icon: book-open
---

# Model capabilities and selection

## Capability map

| Capability | Typical use | Verify before integration |
| --- | --- | --- |
| Text conversation and generation | Answers, summaries, writing, coding assistance | Context, output limits, streaming, structured output |
| Vision understanding | Image questions and interpretation | Input method, format, dimensions, count |
| Image generation | Illustrations and creative assets | Size, count, response format, pricing unit |
| Image editing | Modify an image using instructions | Source image, mask, required parameters |
| Audio transcription | Speech to text | Format, size, duration, language |
| Embeddings | Semantic retrieval and similarity | Input limits, dimensions, storage compatibility |

These are documented capability categories, not capabilities of every model. Consult the model catalog and API Center for the actual model scope.

## Selection method

Define the task and acceptance criteria before comparing models. Prepare a fixed dataset covering common inputs, long context, missing information, formatting requirements, and invalid media. Use comparable prompts and parameters; record correctness, format consistency, latency, tokens, and actual spending.

Validate structured output and tool support independently for the chosen protocol. Model names alone do not establish compatibility. Recheck downstream logic after changing models or embedding dimensions; vector indexes may need rebuilding.

## Online testing and API validation

Use online testing for a quick output comparison and API validation for real application protocols, context construction, and parameter handling. Reuse the same examples and record identifiers, test dates, and key parameters.

Versions, prices, and availability change. This page does not maintain a fixed model or price list. See the [model guide](../ai-guide/ai-guide-1/mo-xing-guang-chang.md).
