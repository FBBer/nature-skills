---
name: nature-paper-xray
description: "Explain how a supplied paper’s methods, formulas and evidence fit together. Use for 讲透论文、公式推导、设计动机、方法与证据边界 or a focused paper question. Use nature-reader for translation and nature-paper-card for the structured card."
---

# Explain one paper

Start with the reader’s specific difficulty. For a question about one equation or figure, follow its dependencies back to the definitions, then explain it directly. For a whole paper, use the [deep reading protocol](references/deep-reading-protocol.md) and write a connected Markdown explanation in the user’s language. Choose the order that best explains why the result follows.

Trace the central claim to a concrete problem, the decisive design choice, and the observation that could distinguish it from alternatives. Inspect captions, controls, ablations and supplied appendices. Identify what the paper demonstrates, what you infer and what remains untested. Avoid attributing unstated motives or reconstructing an undocumented chronology as fact.

Explain what each important expression computes, including dimensions, units and assumptions. Where useful, carry a small example through the calculation or use a limiting case. Label illustrative numbers separately from reported results. Keep mathematical notation renderable.

Use [evidence checks](references/evidence-boundary.md) for disputed claims, unequal baselines, leakage, costs, scope and conflicting results. Adapt to the [kind of paper](../nature-shared/core/paper-type-taxonomy.md). Cite precise supplied locations and preserve uncertainty. State access limits when material is missing. A close reading does not require a publication verdict.
