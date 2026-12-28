---
name: nature-paper2word
description: "Compile academic Markdown to Word with native equations, citations and journal or thesis formatting. 用于论文转 Word、学位论文排版、三线表、公式及模板适配，含格式诊断。"
license: MIT
---

# Manuscript to Word

Keep content, document style and optional institutional front matter separate. Use the supplied format or template. For a single formatting issue, diagnose the affected rule and preserve unrelated formatting. For a whole export use [the export guide](references/export.md) and the installed md-to-word manual. Work on a copy.

Check `md-to-word --version` and `md-to-word --contract --json` before using the engine from md-to-word-docx. Use its declared vocabulary for equations, tables, headings and cross-references. Prefer written requirements over inferred style. Inspect actual template definitions and direct formatting separately. Map supported rules into format.txt and identify gaps. Preserve BibTeX or CSL-JSON keys, citation order and the requested CSL. Use the [terminology ledger](../nature-shared/core/terminology-ledger.md) if terminology reconciliation is requested.

Run from the manuscript directory. For example:

```sh
md-to-word manuscript.md -f format.txt --validate-only
md-to-word manuscript.md -f format.txt -o manuscript.docx
```

Validate with the same format and template flags as export when applicable. Use `--base-template` only for retained front matter and verify the cut. Resolve blocking diagnostics without disabling checks. Inspect the actual DOCX for native equations, references and preserved content. For anonymous submissions also inspect visible text, covers and headers.

Use a real renderer to inspect pagination, fields, tables, captions and equation placement when available. Report the format source, citation style, unresolved warnings and which checks ran. Exit 3 means the optional proof was skipped. If the engine is unavailable, provide a usable normalized source or format draft and mark export pending.
