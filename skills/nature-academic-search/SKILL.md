---
name: nature-academic-search
description: "Search literature across sources, verify or manage citations, and build MeSH strategies or citation-impact audits. Use for 文献检索、引文核对、参考文献管理、严格他引 and evidence-backed citer profiles; not for translating a paper or drafting manuscript prose."
---

# Academic search

Let the question determine the sources, queries and stopping point. Respect language, dates, study designs and requested databases. For a supplied bibliography, separate formatting, record identity and evidence for a claim.

- Converting complete local records? Use the [file workflow](references/workflows/wf4-citation-file-mgmt.md) and [field mappings](references/ris-bibtex-format.md) offline. Preserve IDs and authors, flag missing fields, check counts and duplicates. No credentials or network preflight.
- For discovery use [multi-source search](references/workflows/wf1-multi-source-search.md), [MeSH strategy](references/workflows/wf3-mesh-strategy.md) or [related records and identifiers](references/workflows/wf5-reference-mgmt.md) as needed. Choose available indexes with relevant coverage. Check [tool capabilities](static/core/tools.md) or [source routing](static/core/routing-and-ops.md) for setup and failures. Without MCP, [OpenAlex search](scripts/academic_search.py) is an option.
- For [citation checks](references/workflows/wf2-citation-verification.md), reconcile identifiers with title, authors, venue and year. For [strict independent citations](references/workflows/wf6-strict-other-citation-impact-audit.md), resolve author overlap, cite the actual passage and verify any claimed distinction or role. Keep uncertain identities separate.

Distinguish candidates from checked records and full-text findings. If a source is unavailable, identify the coverage gap. A failed query cannot establish absence. For a reproducible search retain queries, dates, deduplication and exclusions. Match the deliverable to the request. [Resource index](manifest.yaml).
