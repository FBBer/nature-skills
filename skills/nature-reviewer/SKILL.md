---
name: nature-reviewer
description: "Provide evidence-grounded mock peer review of scientific manuscripts or excerpts, covering significance, validity, and major/minor concerns. Use for 模拟审稿、投稿前自审、审稿人视角评估; not author rebuttal drafting."
---

# Manuscript assessment

Answer a focused critique at the requested scale. Identify the claim, actual evidence, what could change the conclusion and the smallest check or revision that would settle it. State which materials were available. Do not invent experiments, manuscript locations, reviewer identities or an editor’s decision.

For a full simulation, consult [editorial criteria](<references/editorial criteria and processes.md>), [source limits](references/source-basis.md) and the [review workflow](references/reviewer-workflow.md). Assess originality, scientific importance, interdisciplinary readership, technical soundness and readability for nonspecialists. Choose [domain checks](references/domain-specific-review-gates.md) by the claims made. Judge importance by the effect on the central argument.

## Independent reviews

Default to three independent reports and a synthesis for a full panel unless the user specifies otherwise. Set emphases in advance. Each reviewer gets only the same immutable source packet, criteria and their brief in a genuinely separate context. Do not let one reviewer read another’s output. If isolation is unavailable, provide a clearly labelled single assessment or a packet for separate runs. Never claim independence from a shared context.

Freeze each individual report before comparing them. Then run the [forensic consistency audit](references/forensic-consistency-audit.md) separately. Distinguish a confirmed internal error from aggregation ambiguity or missing provenance. Check arithmetic, metric bounds, tables and reproducibility. Never feed audit findings back into reviewer contexts. Preserve dissent. Synthesis is not shown to reviewers.

## Report

Use [report structure](references/report-structure.md) for full reports and [QA](references/qa-checklist.md) before delivery. Give substantive concerns IDs, claim_pointer and evidence_pointer where available, consequences and proportionate remedies. Separate Major Concerns from Minor Comments. Mark Blocking Yes only if the central case fails without resolution. Minor Comments are never blocking. Do not impose a concern quota.

For the default reviewer prose, follow the [style rules](references/report-structure.md#style-rules). Avoid em dashes, en dashes, and colons in routine sentences. Do not use dash punctuation or colons as substitutes for clear transitions. Preserve exact quotations, identifiers and mathematical notation.
