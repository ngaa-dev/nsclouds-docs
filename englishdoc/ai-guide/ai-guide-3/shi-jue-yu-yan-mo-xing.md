---
icon: globe
---

# Vision-Language Models

A **vision-language model (VLM)** is a type of **multimodal generative AI**. It adds visual perception to a **large language model (LLM)**, accepting **images and text** together to understand images and answer questions, reason, and summarize in natural language.

## Core capabilities

1. **Visual question answering (VQA)**：Describe images and answer questions about them
2. **OCR and document understanding**：Read text in screenshots and photos, and interpret contracts, exam papers, tables, and flowcharts
3. **Chart analysis**：Read bar and line charts, extract data, and summarize trends
4. **Detailed spatial understanding**：Locate and count objects and compare multiple subjects
5. **Joint image-text reasoning**：Combine visual information and common sense for logical analysis, such as geometry and circuit diagrams
6. **Instruction following**：Rewrite image descriptions, extract key points, and generate plans as requested

## Key limitations

1. **Visual hallucinations (the most common issue)**\
   In addition to inventing text like an LLM, a VLM may **misidentify objects, count incorrectly, or invent elements not in the image**. For example, it may confidently report five people when only three are shown.
2. **Weaknesses in spatial reasoning**\
   Complex geometry, precise relative positions, and overlapping objects can cause errors.
3. **Resolution and token limits**\
   High-resolution images are compressed, and an image can occupy much of the context window, leaving less space for text.
4. **Limited handling of complex mathematical diagrams**\
   Simple charts are readable, but dense formulas, engineering drawings, and complex data-flow diagrams are prone to misinterpretation.
5. **No true visual perception**\
   The model uses **probabilistic feature matching** to recognize pixel patterns rather than seeing objects as humans do.

## Typical use cases

### Enterprise use cases

* Automatically parse receipts, contracts, and photos of paper documents
* Industrial quality inspection: identify defects in product images
* Knowledge bases: multimodal RAG for image-and-text document Q&A
* Operations: automatically analyze faults from screenshots

### Consumer and office use cases

* Solve photographed exam questions and interpret geometric diagrams
* Summarize slide screenshots and interpret flowcharts
* Translate photos and recognize menus
* Image-based conversations with AI assistants
