---
name: nature-literature-pipeline
description: "Monitor a topic, rank new papers, prepare literature digests or archive research notes. Use for 文献追踪、定期推送、专题综述与归档. One-off searches can use nature-academic-search."
license: MIT
metadata:
  author: Jiahao8595
  hermes:
    tags: [research, literature, pipeline, cron, automation, discovery]
    related_skills: [nature-academic-search, nature-citation, arxiv, zotero]
---

# Literature monitoring

Start from the research question, sources, time window and audience. A one-off digest can use the supplied records directly. Use the [profile](templates/literature-push-template.md) for a reusable feed. Choose the search breadth, cutoff and digest length to fit the request and evidence.

Track source, date and coverage. Deduplicate across runs by DOI, arXiv and OpenAlex IDs, checking title and version before merging. Connect a preprint with its published article without losing meaningful changes. If an index fails, try an available alternative and note the gap. Distinguish an empty search from failed retrieval.

Rank by relevance to the actual question. For weighted rankings use the [six-dimension rubric](references/scoring-system.md) or the user’s criteria, check caps and recompute totals. Distinguish full text, abstract and metadata only. Keep findings separate from commentary. Do not infer results from titles or pad a shortlist.

- Adapt the [digest](references/push-format.md), [gap analysis](references/gap-analysis.md) or [review synthesis](references/review-compilation-workflow.md) to the deliverable.
- For authorized archiving, use [notes](references/note-template.md) under the configured raw literature directory. Preserve earlier notes and avoid updating a wiki without approval.
- Schedule or send only when requested, using the correct destination, time zone and [available scheduler](references/cron-setup.md). Verify the actual job or delivery before reporting success. If unavailable, return a usable digest or configuration. Check delivery history before retrying.
