---
name: nature-reader
description: "Create source-grounded Chinese-English paper readers with aligned text, figures, tables, and equations. Use for 全文翻译、中英文对照、论文精读 or source-linked questions about a paper; respect a requested excerpt or question without generating a full reader."
metadata:
  version: "2.1.1"
  author: Community contribution, refactored into static/dynamic layers
---

# Source-linked paper reading

Match the unit the reader asked about. For a question or excerpt, inspect the necessary text, equations or figures, reuse stable source IDs and cite the [specific evidence](references/grounding-rules.md). Answer the question or translate that passage directly. A standalone answer needs no full reader.

For a bilingual reader or full translation, use the [source-format map](manifest.yaml) for the material actually available. Resolve a bare DOI or arXiv link before choosing PDF, scan or HTML handling. Treat pasted text as text without page coordinates. Check OCR against visible symbols, units and figure labels. If only a caption is visible, identify it as the source of the description.

Follow the [principles](static/core/principles.md), [source-map workflow](static/core/workflow.md) and [delivery checks](static/core/output-contract.md) for a full artifact. Keep original and translated blocks aligned in paper.md. Preserve [equations](references/equation-handling.md), [visuals](references/figure-extraction.md), cross-references and the [term ledger](../nature-shared/core/terminology-ledger.md). Validate IDs, links and coverage against the [output schema](references/output-spec.md), including source_map.json and translation_notes.md.

Translate the argument faithfully in natural language. Do not silently compress a requested translation. Mark missing pages, unreadable expressions or unavailable assets in the draft, and distinguish supplied material from independently retrieved text. Provide the accessible portion if file tools are missing.
