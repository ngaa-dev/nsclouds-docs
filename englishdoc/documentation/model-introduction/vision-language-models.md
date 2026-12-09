---
icon: globe
---

# Vision-Language Models

Vision-language models (VLMs), commonly known as image-understanding large models, are a type of multimodal generative AI. They add visual perception capabilities on top of large language models (LLMs) and can receive image + text input simultaneously, understand image content, and combine it with natural language for Q\&A, reasoning, and summarization.

## Core Capabilities

1. Visual Question Answering (VQA): describe image content and answer image-related questions
2. OCR document understanding: recognize text in screenshots and photos, and interpret contracts, exam papers, tables, and flowcharts
3. Chart and data analysis: understand bar charts and line charts, extract data, and summarize trends
4. Fine-grained spatial understanding: locate objects, count items, and compare multiple targets in an image
5. Joint image-text reasoning: combine image information and common sense for logical analysis (mathematical geometry diagram recognition, circuit diagram analysis)
6. Instruction following: rewrite image descriptions, extract key points, and generate plans as requested

## Key Limitations

1. **Visual hallucinations (most common pain point)**\
   They can hallucinate text like LLMs, and are also prone to misidentifying objects, counting incorrectly, and inventing elements that do not exist in the image. Example: there are only 3 people in the image, but the model confidently answers "5 people".
2. **Weak spatial reasoning**\
   Complex geometry, precise relative positions, and overlapping object recognition are prone to errors.
3. **Resolution and Token Limits**\
   High-resolution images are compressed; each image consumes a large amount of context window capacity, reducing the available text length.
4. **Limited Capability for Complex Mathematical Charts**\
   Simple charts are readable; dense formulas, engineering drawings, and complex data-flow diagrams are easy to misinterpret.
5. **No True Visual Perception**\
   It is still feature-probability matching. Unlike humans, it does not truly "see" objects; it only recognizes pixel patterns.

## Typical Application Scenarios

### Enterprise Scenarios

* Automatic parsing of invoices, contracts, and photos of paper materials
* Industrial quality inspection: identify defects in product images
* Knowledge bases: multimodal RAG (image-text document Q\&A)
* Operations: automatic analysis of failure screenshots

### Consumer / Office Scenarios

* Solve exam questions from photos and analyze geometric figures
* Summarize PPT screenshots and interpret flowcharts
* Photo translation and menu recognition
* AI assistants for image-based conversations
