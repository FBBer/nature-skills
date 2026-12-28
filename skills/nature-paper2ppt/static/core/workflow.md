# Workflow

Use these nine steps to create a new deck. For an existing-deck edit, reuse its source material, narrative, and assets, apply the affected authoring steps, and verify the revised deck. Deep design, figure, and self-review material lives in the on-demand references named below.

## Step 1. Read and extract source material

Extract, when available: title, authors, journal/preprint server, year, DOI; field and subfield; paper type; central problem and knowledge gap; main claim or thesis; study design, workflow, model, dataset, or experimental system; key methods and controls; main results and quantitative findings; key figures, tables, and figure legends; validation, robustness, ablation, or sensitivity analyses; limitations and unresolved questions; broader scientific, clinical, technical, environmental, or translational meaning.

Do not invent missing numbers, mechanisms, datasets, or figure details. Use a two-pass reading strategy: first capture metadata, abstract, headings, figure legends, and table captions; then read only the result and methods pages needed to support the slides. Start the Terminology Ledger here.

## Step 2. Classify the paper and choose the presentation logic

For a new deck use the paper-type fragment as one possible narrative. A decisive result, a practical challenge or an unresolved question can each lead when the evidence supports it.

## Step 3. Build the Chinese presentation plan

Choose slide count and pacing to fit the requested duration, audience, evidence and template. Reserve space for hard-to-read plots and comparisons. An explicit slide count takes priority.

Choose a composition suited to each claim. Repeat a layout for a direct visual comparison when it helps. Consult the [design examples](../../references/design-and-layout.md) as needed.

## Step 4. Select figures as evidence, not decoration

Prioritize figures that carry the argument: design/workflow, main evidence, validation/robustness, mechanism/model/synthesis, then practical/conceptual implication. Prefer a few readable key panels over many unreadable full figures. For the full selection checklist, open `references/figure-assets.md`.

## Step 5. Extract and prepare figure assets

Extract or render only selected figures, crop dense panels, keep original data visuals unchanged, save under `output/assets/figures/`, and record traceability in `output/asset_manifest.md`. Prefer editable PPT-native tables/charts when values are explicit. Run the figure-crop self-check before insertion. A crop that removes panel letters, axes, legends, scale bars, method labels, table headers, or scientifically necessary annotations is a high-severity defect and must be re-extracted, expanded, or split into multiple slides before insertion. Full extraction, crop, and self-check rules are in `references/figure-assets.md`.

## Step 6. Write slide-by-slide content

Write a precise title and the content that readers need to interpret the evidence. Use the requested language, Chinese by default. A clear figure with direct labels may suffice. Use speaker notes for the oral explanation instead of repeating slide text.

Check the presentation at viewing size. Keep labels close to the data they explain. Give competing results space or separate them when necessary.

## Step 7. Build the actual PPTX deck

Create a real `.pptx` as the primary deliverable using the available authoring tools and the requested template or aspect ratio (default 16:9), source labels on figure slides, content-sized text boxes with conservative margins and no expected clipping, and consistent typography. Let slide geometry follow the figure rather than forcing the figure into a fixed 1:1 template. Align titles, figure edges, source labels, caption bands, and bottom notes to a small set of slide guides; avoid near-miss alignment where objects are off by only a few points. Treat automatic text shrinking as a last resort: prefer shorter text, larger boxes, or splitting the slide; never deliver a slide whose text is expected to overflow or be clipped. Full composition and text-fitting implementation rules are in `references/design-and-layout.md`.

## Step 8. Self-review and corrective revision loop

After the first draft, run at least one explicit self-review pass as a defect-finding step: inspect the PPTX and assets, write a severity-graded defect list (`high`/`medium`/`low`) with slide numbers, fix every high-severity issue and every reasonable medium one, regenerate, and update `output/qa_report.md`. When a `.pptx` exists, run `scripts/audit_pptx_quality.py output/final_presentation_cn.pptx --report output/pptx_audit.md` before and after revision, then copy the high/medium findings into the QA report. The full checklist, severity rules, programmatic PPTX checks, and rendered-preview policy are in `references/self-review.md`.

## Step 9. Final verification

Reopen the PPTX, check slide count, embedded media count, and speaker-notes presence when planned, check shape bounds if tooling supports it, create or inspect a contact sheet from cropped assets, and confirm `scripts/audit_pptx_quality.py` has no unresolved high-severity findings. Do not stop at "PPTX opens" if self-review found high-severity issues — fix them first, then verify again, and document any remaining limitation in `output/qa_report.md`. See `references/self-review.md`.
