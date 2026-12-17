---
icon: graduation-cap
---

# Large Language Models

A large language model is an **AI model trained on large amounts of text using deep learning** and is a type of **generative AI**.

## Core capabilities

* **Text generation:**Write copy, code, fiction, emails, and speeches.
* **Understanding and reasoning:**Reading comprehension, logical reasoning, mathematics, and solution analysis.
* **Translation:**Translate between languages.
* **Summarizing / expanding / rewriting**：Summarize long texts, polish writing, and change styles.
* **Conversation:**Maintain multi-turn conversations and context.
* **Coding:**Write, debug, and explain code.
* **Generalization (emergent capabilities)**\
  Once model parameters and training data reach a threshold, capabilities not explicitly taught during training can emerge, such as simple logic, arithmetic, and common-sense judgments.

## Common categories

#### 1. Closed models (commercial, private weights)

Trained by vendors and available through APIs or web clients, such as GPT-4o, Claude 3, ERNIE Bot, and Tongyi Qianwen.

#### 2. Open models (public weights, local deployment)

Examples include Llama3, the open Qwen series, DeepSeek, and Mistral. They support private deployment and further fine-tuning without sending data externally, but require computing hardware.

## Related technologies

* **Retrieval-augmented generation (RAG)**Store private documents such as PDFs and knowledge bases in a vector database. Retrieve relevant information before asking the model to answer, reducing hallucinations. This is widely used in enterprises.
* **Fine-tuning**Train a base model further on industry-specific data for fields such as healthcare, law, industry, and customer service.
* **Multimodal models**Extend LLMs to process images, audio, and video as well as text, as in GPT-4o and Qwen-VL.

## Typical use cases

* Consumer: assistants, chatbots, writing support, and tutoring.
* Business: customer service, document analysis, knowledge-base Q&A, coding assistance, official writing, and data analysis.
* Development: agents, automated workflows, and software development assistance.

{% hint style="info" %}
LLMs learn human language patterns from large text datasets and generate text through probabilistic prediction. They perform many language tasks but do not truly think, and can hallucinate facts.
{% endhint %}
