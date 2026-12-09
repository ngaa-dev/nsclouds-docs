---
icon: graduation-cap
---

# Large Language Models

Large language models are AI models trained on massive text datasets using deep learning and are a type of generative AI.

## Core Capabilities

* **Text generation**: write copy, code, novels, emails, and speeches;
* **Understanding and reasoning**: reading comprehension, logical reasoning, mathematical calculation, and solution analysis;
* **Translation**: translation between multiple languages;
* **Summarization / Expansion / Rewriting**: long-text summaries, polishing, and style transformation;
* **Conversational interaction**: sustain multi-turn chats and remember context;
* **Coding capabilities:** write, debug, and explain code;
* **Generalization capabilities (emergent capabilities)** When model parameters and data scale reach a critical threshold, new capabilities that were not explicitly learned during training can appear, such as simple logical reasoning, simple arithmetic, and commonsense judgment. This is emergence.

## Common Categories

**1.Closed-source models (commercial, weights not public)**

Trained by vendors and available only through APIs or web clients, such as GPT-4o, Claude 3, ERNIE Bot, and Qwen.

**2.Open-source models (public weights, deployable locally)**

Llama3, the Qwen (Tongyi Qianwen) open-source series, DeepSeek, Mistral, and others. Advantages: private deployment, secondary fine-tuning, and no need to send data outside the organization; hardware compute resources are required.

## Mainstream Technology Extensions

RAG (Retrieval-Augmented Generation) stores private documents (PDFs and knowledge bases) in a vector database. When a question is asked, it retrieves relevant materials first and then sends them to the large model for an answer, greatly reducing hallucinations. It is the most common approach in enterprise scenarios.

&#x20;Fine-tuning uses your own industry-specific data to continue training a base large model and adapt it to vertical domains such as healthcare, law, industry, and customer service.

Multimodal large models extend LLMs so they can also process images, audio, and video (GPT-4o, Qwen-VL), instead of supporting only text.

## Typical Application Scenarios

**Consumer**: intelligent assistants, chatbots, writing assistants, and study tutoring

**Business:** intelligent customer service, document analysis, knowledge-base Q\&A, code assistants, official document writing, and data analysis

**Development:** AI Agents, automated workflows, and software development assistance

{% hint style="info" %}
A large language model is a giant AI system that learns human language patterns from massive text datasets and generates text through probabilistic prediction. It can complete many language tasks, but it does not truly "think"; users should watch for hallucinated facts.
{% endhint %}
