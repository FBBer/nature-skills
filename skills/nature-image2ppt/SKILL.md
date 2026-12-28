---
name: nature-image2ppt
description: "Reconstruct slide images, screenshots, scanned PDFs, or image-only PPTX files as object-level editable PowerPoint. Use for 图片转可编辑PPT、截图还原PPT and diagram reconstruction; not authoring a new deck from research notes."
---

# Nature Image2PPT

Rebuild the supplied pages as editable PowerPoint. A feasibility question or a failed-page diagnosis needs only the relevant source, status and contract. For a reconstruction, use this package’s [workflow](references/workflow.md) and [run commands](references/run-commands.md). Resume the existing run when possible. Preserve accepted pages, order, appearance and notes.

## Preflight and OCR choice

Use the local Python 3.10+ environment and `python cli/image2ppt/cli.py doctor --json`. Resolve [reported dependencies](references/runtime-dependencies.md) before building. Respect offline requests and data permissions. Use [OCR hints](references/ocr-text-hints-contract.md) when authorized and configured with PADDLE_OCR_TOKEN. The local `builtin-ink` fallback measures geometry only. Verify characters visually or leave the uncertainty explicit.

## Image backend selection

Choose by actual image capability and authorized settings, independently of the language model. Prefer `builtin-imagegen` when available. Respect a pinned provider. For supported fallback use the [CLI contract](references/cli-helper.md). Use Codex OAuth only with compatible GPT Image IDs, never with third parties. Record actual provider and fallback reason in imagegen-jobs.json. Preserve [asset provenance](references/assets-provenance-contract.md). A missing optional argument alone does not justify switching providers.

## Reconstruction and release

- Use `page_jobs.json` as the only page-state source, `pages/page_NNN/manifest.json` as the only page-content source and deck_manifest.json for assembly. Use the bundled lifecycle CLI and unchanged two-layer worker prompt. Keep page and run files inside their owning directories. Only explicit image import can copy external results in. Never bypass path checks or reset live work.
- Choose representations using the [decision tree](references/page-decision-tree.md) and [manifest schema](references/manifest-schema.md). Keep simple shapes and [arrows](references/manifest-arrow-extension.md) native. For measured compound diagrams use [regions](references/region-decomposition.md) and [object routing](references/object-routing.md). Record node and endpoint measurements. Limit raster assets to complex local details.
- Apply the [QA contract](references/qa-contract.md). Require a real formula render or a recorded user-approved exception for that formula. Inspect source and renders, recording observations tied to their current hashes. If vision is unavailable, keep review pending. Run page QA before recording each page and [run_final_image2ppt_qa.py](scripts/run_final_image2ppt_qa.py) after finalization. Deliver only after both levels pass, with the PPTX, validation, final/image2ppt_qa.json and remaining bitmap limitations.
