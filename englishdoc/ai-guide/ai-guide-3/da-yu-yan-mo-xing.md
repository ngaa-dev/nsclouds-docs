---
icon: graduation-cap
---

# Large language models

A large language model (LLM) is a generative AI model trained on large text datasets. It produces responses based on learned patterns and the context supplied in a request.

## Core capabilities

* **Text generation**: Produce documents, correspondence, summaries, and other written content.
* **Language understanding and reasoning**: Analyze text and perform tasks involving inference, mathematics, and problem solving, subject to model limitations.
* **Translation**: Translate content between supported languages.
* **Text transformation**: Summarize, expand, or rewrite content according to instructions.
* **Conversation**: Generate responses using conversation history supplied within the available context.
* **Coding assistance**: Generate, explain, and assist with debugging code.

## Model categories

**Proprietary models** are distributed through provider-controlled services, typically without publicly available weights.

**Open-weight models** make model weights available under specified licenses. Deployment and fine-tuning options depend on license terms, model architecture, and available computing resources. Publicly available weights do not imply unrestricted use.

## Related technologies

* **Retrieval-augmented generation (RAG)**: Retrieve relevant material from application-managed sources and include it in the model context. Retrieval can improve grounding but does not eliminate incorrect responses.
* **Fine-tuning**: Further train a model on task-specific data where the model and service support this operation.
* **Multimodal models**: Extend supported inputs or outputs beyond text, such as images, audio, or video.

These concepts describe application architectures and model capabilities. Availability through NSCloud must be confirmed in the model catalog and relevant API reference.

## Application scenarios

Common scenarios include customer-service assistance, document analysis, knowledge retrieval, content generation, coding assistance, and agent workflows.

## Limitations

LLMs may generate incorrect or unsupported information. Validate outputs against task requirements, especially for numerical calculations, factual statements, executable code, and consequential business actions. Conversation continuity depends on the context supplied by the application and the model's context limits.
