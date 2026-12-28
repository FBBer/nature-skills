---
name: nature-paper-card
description: "Build a structured deep-reading Paper Card for one scientific paper, analysing methods, experiment-to-claim evidence, limitations, and research ideas. Use for 论文精读卡、方法拆解、证据链分析; not full-paper bilingual translation or formal peer review."
---

# Research card

Build the card around the paper’s argument. Show which observation supports each claim, its strongest alternative explanation and any missing comparison. Choose the [paper-type lens](manifest.yaml) from the evidence. Add a secondary lens for a genuine hybrid. For an update, preserve stable IDs and check affected claims and cross-links.

## Ground the source

For a PDF or reader source map, run the bundled [preparer](scripts/prepare_paper.py) from this skill directory with `INPUT --output WORKDIR/source_bundle.json`, optionally `--render-dir WORKDIR/rendered-pages`. Check validation, locator_summary and unlocated_blocks. Use the bundled tools unchanged. Do not substitute ad hoc extraction or audit scripts.

- `page-grounded` requires validated positive PDF page indices. Distinguish printed labels. Cite unlocated blocks structurally, never as page 1.
- `structure-grounded` uses reliable section, figure, equation or block IDs without page claims.
- `source-limited` uses only available excerpts or metadata. Mark the card partial. If preparation fails, report the gap and use the best supported mode.

## Deliver a card

Use the [principles](static/core/principles.md), [workflow](static/core/workflow.md) and [provenance rules](references/evidence-and-provenance.md). Inventory the central methods, assumptions, experiments, main figures, tables, equations and limitations. Separate author claims, observations, outside checks and new hypotheses. Cite external work only if verified.

For a complete card follow the [schema](references/card-schema.md) and [output contract](static/core/output-contract.md). Write paper-card.md in the user’s language with sections 01–16, including [idea checks](references/research-idea-gates.md). Localize headings and missing-data notes. Preserve canonical locator modes and evidence tags. A request about one field needs only its answer and grounding.

Run [audit_paper_card.py](scripts/audit_paper_card.py) with `--card WORKDIR/paper-card.md --locator-mode MODE --report WORKDIR/audit-report.json`, adding `--bundle WORKDIR/source_bundle.json` only in page-grounded mode. Resolve errors before final delivery. Review warnings and numbers against the source. Label an unaudited draft explicitly.
