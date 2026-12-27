---
icon: cubes
---

# Vision-language models

Vision-language models (VLMs) process image and text inputs to generate natural-language responses. Supported input methods, image limits, and response capabilities depend on the selected model and endpoint.

## Core capabilities

| Capability | Example task |
| --- | --- |
| Visual question answering | Describe image content and answer related questions |
| Text and document interpretation | Extract or interpret visible text, tables, and document structure |
| Chart interpretation | Identify trends and summarize information in charts |
| Object analysis | Describe, locate, or count visible objects |
| Joint image-text reasoning | Analyze visual information together with textual instructions |
| Content transformation | Produce descriptions, summaries, or structured information from images |

## Limitations

* **Recognition errors**: Models may misidentify objects, omit details, or describe content that is absent.
* **Spatial reasoning**: Counting, precise positions, overlapping objects, and complex geometry may produce errors.
* **Resolution and context limits**: Image preprocessing and context constraints can reduce visible detail or available text capacity.
* **Complex documents**: Dense formulas, engineering drawings, small text, and detailed charts require independent verification.
* **Numerical accuracy**: Extracted values and calculations should be validated before use in business records or automated actions.

## Application scenarios

Typical applications include document interpretation, screenshot-based support, image descriptions, slide summaries, and multimodal retrieval. Industrial inspection and other consequential workflows require task-specific evaluation and appropriate human review.

## Integration requirements

Confirm image input formats, dimensions, file or URL requirements, and request limits in the relevant API documentation. Test representative images through the API before deploying the application.
