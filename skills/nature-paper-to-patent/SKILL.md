---
name: nature-paper-to-patent
description: "Turn research papers or inventor materials into evidence-grounded Chinese invention patent drafts and technical disclosures. Use for 技术交底书、专利撰写、现有技术对比 and Chinese DOCX patent packages; not general manuscript writing."
---

# From evidence to a Chinese technical draft

Distinguish a feature question, a disclosure, an application and a paper–patent comparison. Select the relevant source, task and invention fragments in the [manifest](manifest.yaml). For a revision preserve prior wording, figures and identifiers outside the change. Clarify a genuine gap with a specific question instead of filling it from a typical implementation.

Tie each material feature to text (P), equation (E), figure (F) or code/supplement (C) IDs such as P001. Follow the [support rules](static/core/principles.md). Separate explicit from necessarily inherent features. Keep needs-confirmation and unsupported features out of formal claims. Place unresolved questions outside claims. Never infer inventorship, ownership, priority, prior art or patentability from an abstract.

- For [technical disclosures](static/fragments/task/technical-disclosure.md) or [iterations](static/fragments/task/disclosure-iteration.md), use the existing source map. Apply the [self-checks](references/disclosure/disclosure_self_check.md) and [render diagrams](scripts/disclosure/mermaid_render.py) for the matching timestamped Chinese Markdown and DOCX.
- For claims, disclosure analysis, formal applications or pair audits, follow the [ordered evidence checks](static/core/workflow.md). Save the required records. Establish a supported concept before claims, then align the specification, embodiments, drawings and abstract. Use the main claim’s steps and concrete output for the flowchart. Preserve supported formulas, symbols and functions as editable Office Math.

For a formal Chinese package, populate the [draft schema](references/draft-schema.md). Run [validation](scripts/validate_patent_draft.py) on draft.json before [building](scripts/build_patent_package.py) with `draft.json --output-dir outputs --prefix patent`. Resolve errors and check warnings. If evidence, rendering or [quality checks](static/core/output-contract.md) remain incomplete, deliver the available material as an incomplete draft for professional review.
