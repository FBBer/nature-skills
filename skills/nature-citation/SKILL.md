---
name: nature-citation
description: "Find and verify Nature/CNS-family literature supporting manuscript claims, with claim-to-source mapping and reference-manager export. Use for Nature系列引用、CNS支撑文献、分段补引用 when this journal scope is requested; use broader literature search for unrestricted sources."
metadata:
  author: Yuan1z skill, refactored into static/dynamic layers
---

# Claim-level citations

Identify the precise claim and its population, comparison and strength. Separate independent claims where one paper cannot support them all. Use the requested language and preserve date limits. Apply the [journal boundary](references/journal-scope.md) before ranking. Distinguish Nature Portfolio, CNS families and explicitly flagship-only requests. Do not broaden a restricted search silently.

Choose search terms and available sources to test the claim, including contrary evidence. Check metadata against DOI or publisher records and support against an abstract or accessible full text. A title match is only a lead. Map each supported clause to its source, indicate partial support or conflict and leave genuine gaps visible. With supplied excerpts alone, assess only those excerpts.

A question about one citation can end with that assessment. For a complete search and export use the [principles](static/core/principles.md), [workflow](static/core/workflow.md) and [script options](references/script-usage.md) for [nature_citation.py](scripts/nature_citation.py). Batch long inputs without losing segment IDs. Use [format guidance](references/ris-endnote.md) for the requested import file. Check structured author names, identifiers, record counts and claim mappings. Resolve missing given names via PMID or publisher when possible. Never invent fields. Offer an HTML browser only if requested or useful and actually generated.
