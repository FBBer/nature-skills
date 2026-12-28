---
name: nature-paper2ppt
description: Create or improve a Chinese academic PPTX from a scientific paper or research reading notes, with source figures and speaker notes. Use for 论文做PPT、文献汇报、组会PPT and paper-based conference or defense presentations.
---

# Paper-based presentations

Build around what this audience should be able to explain after the talk. Let the question, time and evidence determine slide count and order. Use the requested language, Chinese by default. Preserve the author’s uncertainty. An outline or a question about a slide needs no deck build.

For a revision keep the existing narrative, theme, assets and notes outside the requested change. Check affected cross-references. For a new deck use the [paper-type map](manifest.yaml) to find a useful narrative example. Adapt the [principles](static/core/principles.md) and [workflow](static/core/workflow.md) to the material. Choose a supported [toolchain](static/core/toolchain.md) for editable output.

Connect each takeaway to the actual figure, method or comparison. Use the paper’s terms consistently in notes and slides. Mark redraws and preserve panel IDs, axes, scales, legends, denominators and source pointers when [using figures](references/figure-assets.md). Missing evidence stays visible as a gap. [Layout examples](references/design-and-layout.md) are options. A slide can show one decisive panel without filler.

For a deck, deliver a real PPTX, speaker notes and the required [quality record](static/core/output-and-quality.md). Follow [self-review](references/self-review.md). Inspect changed slides and render where available. Run [audit_pptx_quality.py](scripts/audit_pptx_quality.py) on the final file, check text, crops, connectors and alignment, fix blocking findings and rerun. Record actual checks in output/qa_report.md. If tools prevent export or inspection, distinguish usable interim materials from a verified deck.
