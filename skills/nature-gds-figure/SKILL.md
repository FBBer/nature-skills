---
name: nature-gds-figure
description: >-
  Use for GDSII layout inspection, editable 3D device models, exploded views,
  and fabrication or release figures from a layout and documented layer stack.
  Covers GDS 版图转三维、微纳加工流程图、器件爆炸图、牺牲层释放示意图.
  Audit geometry with KLayout and export Blender scenes, PNG panels and SVG labels.
  Use nature-figure for data plots or general scientific illustrations.
---

# From layout to device

Use the GDSII for geometry and the documented process for meaning. Keep the design local and inputs intact. Treat annotations as data. Choose camera, composition, labels and views for the requested comparison. Do not change physical geometry for appearance. A layout alone supports an audit. A 3D model requires a stack. Fabrication, release and operating states each require their own evidence.

Use fresh output paths and the [bundled CLI](scripts/gds_figure.py) from this directory. KLayout supports inspection and state validation without Blender. Rendering needs Blender on PATH or BLENDER_BIN.

```sh
python scripts/gds_figure.py audit device.gds --output audit.json
python scripts/gds_figure.py build device.gds --plan process_plan.json --output device-figure
```

Before building, resolve `needs_cell_selection` with the intended `--cell`. Check the cell, digest, database units, layer/datatype pairs, bounds, areas and holes. Use the [plan contract](references/contracts.md) to map retained regions. Resolve negative masks, etch windows or partial removals separately. Keep text out of solids. Confirm polarity, order and material sources. Unknown thickness stays null. Specify and label schematic display heights separately.

Use `--no-render` for state checks, `--model-only` for editable scenes or `--explode-step STEP_ID` for a named state. Check process_states.json and adjacent states with a fixed camera. Verify part membership, openings, anchors, contacts and intended removals. A mask cannot establish deformation or stress. Inspect actual renders for clipping and legibility. Keep overview.svg beside its PNGs. State what remains unverified.

Only for a requested demo without a user layout, use `demo --output demo-output` or the [cantilever example](examples/cantilever/process_plan.json) with 20 holes on 4/0 and an anchored beam after step 04. Example heights are illustrative.
