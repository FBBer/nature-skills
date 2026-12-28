---
name: nature-figure
description: >-
  Create, revise, audit, and export manuscript scientific figures in Python or R.
  Use for 论文配图、科研绘图、多面板图 and submission-ready plots, or explicitly
  requested AI-generated graphical abstracts and mechanism schematics. Not for
  interactive dashboards, data cleaning, or statistics-only analysis.
---

# Nature Figure

Design around the comparison a reader needs to make. Choose the graphic, composition and emphasis. A single view can be enough. Add a panel when it answers a distinct question or lets the reader check a result. Respect the requested view, existing style and scope of a local edit.

Show units, reference, direction and magnitude at meaningful precision. Make the key difference visible and its value easy to find. Keep ordering, scales and visual cues consistent when meanings coincide. Distinguish measured values from schematic geometry. Keep observations, uncertainty, exclusions and transformations traceable. Check the claim against the data. Keep private work details out of published figures.

Use the requested or established Python/R environment. If unclear, check the [backend preference](scripts/nature_figure_backend.py) before asking. Skip backend selection for planning or auditing only. If execution is unavailable, offer reproducible code or a specification and identify pending checks. Never report a render or visual inspection you could not perform.

Default to Arial for Latin text, with bold titles and regular labels. Fall back to Helvetica, DejaVu Sans, then the system sans-serif. Check glyph coverage for other scripts. Follow explicit user, template or journal typography.

After every generated or revised Python/R scientific figure, run [collision checks](scripts/audit_figure_collisions.py) on the exported PDF. Check [panel alignment](scripts/audit_panel_alignment.py) where panels are comparable. Use the [print checks](references/print-checks.md) at final size, correct defects and verify the revision.

Use [panel roles](references/multipanel-evidence-architecture.md) or [Results structure](../nature-shared/core/nature-results-discussion.md) for complex evidence. For AI-assisted graphical abstracts start with the [policy and workflow](references/ai-graphical-abstract-workflow.md). For schematics, image plates or a full submission audit use the [specialized workflow](full-workflow.md), [contract](static/core/contract.md) and [stance](static/core/stance.md).

Apply [Nature](references/nature-article-requirements.md) or [Nature Machine Intelligence](../nature-shared/journal-formats/nature-machine-intelligence.md) only for the named journal. For NMI count the title and all panel descriptions as one legend. Aim for 150–250 words. The 2018 guide advised fewer than 300 words per complete legend. Follow updated journal instructions.
