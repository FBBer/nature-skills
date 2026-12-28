# Export details for md-to-word

## Contents

- [Manuscript contract](#manuscript-contract)
- [Format file](#format-file)
- [Export, then the gates](#export-then-the-gates)
- [Verify before delivery](#verify-before-delivery)
- [Boundaries](#boundaries)


Consult the installed engine’s manual for the precise supported vocabulary.

## Manuscript contract

The manuscript contract is closed. Before writing or normalizing a manuscript, read its section in
the manual through `--contract`. The stable shape is:

- Headings use `#` through `######`. Paragraph style lines start with `%% `. One line is one
  paragraph.
- Inline emphasis, super/subscript, code and links stay in Markdown.
- Equations, cross-references, figures, tables, captions, lists, block quotes and block markers
  use the manual's exact syntax.
- Citations use `[@key]` or `@key` and require `bibliography:`. `csl:` selects a style; without it,
  the default follows the document language. CSL-JSON is recommended; BibTeX is supported.
  Built-in styles include GB/T 7714, APA, Nature, IEEE and *Sociological Studies* (`shxyj`).
  Simplified-Chinese author-date styles sort Chinese authors by pinyin. Hand-written reference
  lists are not supported.
- YAML carries position-independent configuration only. Title, author, abstract and keywords are
  body style lines.

The manual is authoritative for the full vocabulary, accepted forms and rejection rules. Do not
guess a spelling from `--help`.

## Format file

Each property has one canonical spelling in Chinese and one in English. The manual contains the
closed vocabulary and the hard rules. Use `--contract --json` when exact style names are needed.

Ways to obtain a format file:

0. `md-to-word init` writes a complete preset copy plus a one-page manuscript that exports as-is.
1. A built-in preset is selected by manuscript language when no format file is supplied. Built-in
   presets include `zh-academic`, `zh-thesis`, `en-nature` and `en-apa-student`; `--contract`
   prints all preset paths.
2. Copy and edit a preset, changing only what the user specified.
3. Extract a format draft from a target `.docx` with `md-to-word-template target.docx -o format.txt`,
   then compare the draft with the original. This reads style definitions. Hand-applied direct
   formatting is not a style and is not extracted; use written requirements instead. Use the
   reference as `--base-template` only when its cover or front matter must be preserved.
4. Written requirements supplied as PDF, Word, images, screenshots, scans or pasted text: read them
   with the host's available text and image tools, then translate supported rules into `format.txt`.
   Keep stated requirements separate from an example paper's appearance, list requirements the
   engine cannot apply separately, and compare the output with the original clauses before delivery.

Without `-f`, the only file picked up is one named exactly `format.txt` beside the manuscript.
`--lang` changes the message language only. It never changes the document language, default preset
or default CSL. The manual covers preset names, reverse-engineering limits and language defaults.

## Export, then the gates

```bash
md-to-word manuscript.md -o manuscript.docx
md-to-word manuscript.md -f format.txt -o manuscript.docx
md-to-word manuscript.md -f format.txt --base-template school.docx --keep-until "author signature" -o manuscript.docx
md-to-word manuscript.md --validate-only
md-to-word --contract --json
```

Run commands from the manuscript's directory: relative image and bibliography paths resolve against
it. Add `--pdf` on macOS with Word to expand fields and spot-check the result. Add `--json` when the
result must be read programmatically: stdout carries one JSON object, and `--contract --json` lists
its stable keys under `json_keys`. Branch on keys and diagnostic codes, never on prose.

`--validate-only` runs the same pre-flight and a full trial export in a temporary directory without
writing the target `.docx`. `--blind-review` strips identifying document metadata, not names in the
body, cover or headers. With `--base-template`, `--keep-until` keeps through the paragraph containing
the given text; `--cover-sections N` keeps whole leading sections instead. A cut after the contents
page is refused. The manual gives the full flag and output contract.

Two gate levels:

- **Blocking**: the mistake would be invisible afterwards, such as dropped content, literal syntax
  or unmapped formatting. Fix the reported line. Do not use `--no-check` to bypass gates.
- **Warning**: the result is visible but non-compliant. Report it and fix it when appropriate.

Exit codes: `0` every gate passed; `1` manuscript, gate or dependency problem; `2` a usage error
(bad flags or a missing argument); `3` the `.docx` was written but the optional `--pdf` proof was
skipped. Messages follow the manuscript's language.

## Verify before delivery

- Confirm the `.docx` exists and the command exited `0`. Report the format source, citation style
  and every warning.
- For written requirements, compare the output with the original clauses and report requirements
  the engine cannot apply separately from those it verified.
- With `--base-template`, the front matter is checked structurally, and page-by-page when Word is
  available. If a run refuses, it wrote nothing; relay the reason instead of retrying with different
  cut points.
- Say plainly that layout still needs a check in Word: row heights, column widths, and where
  equations and captions settle are only visible in a real renderer.
- With a TOC, style-title headers or per-section page numbers, run once with `--pdf` and check the
  first page, the widest table, an equation-heavy page and the references.

## Boundaries

- Custom graphical covers and declarations cannot be authored in `format.txt` alone. Use an
  existing `.docx` base or finish the cover in Word.
- Merged cells, diagonal headers, cell shading, multi-column layouts and floating figures are not
  supported in Markdown. Complete them in Word after export.
- Inline per-word colour is not supported. Style-level colour is supported in `format.txt`.
- Only equation cross-references are automatic. Figure and table numbers are typed into captions.
- A `.docx` records font names, not font files. Microsoft Word is the acceptance target. Check the
  delivered file in the software the recipient will use.
- A reference `.docx` is a template only when its formatting lives in styles. Hand-applied direct
  formatting is not a style and is not extracted; use written requirements or the manual's
  supported vocabulary instead.

The manual's capability-limits and wrong-output sections have the full statements.
