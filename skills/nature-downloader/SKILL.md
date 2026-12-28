---
name: nature-downloader
description: "Retrieve authorized academic full text or supplements by DOI, title or list. Use for 文献下载、知网、开放获取、机构访问与补充材料. Distinguish PDF, CAJ and HTML."
metadata:
  compatibility: Requires Node.js 22+ and Python 3. CNKI, Web Access, and SI routes additionally require the user's authenticated Chrome session and remote debugging. Uses only lawful OA, publisher API, and user-authorized institutional access.
---

# Lawful full-text retrieval

Resolve the requested records, language, version, allowed sources, format and destination. A link check or metadata question can end without a download. For a download, respect a stated main-text or Supporting Information (SI) choice. If unspecified, ask once for the batch before fetching files. Keep to the agreed list or search limit, pace requests and reuse verified successes.

## Choose an available route

- Follow explicit restrictions such as open access only. Use a supplied lawful public URL when appropriate. Chinese institutional retrieval uses CNKI. For English Elsevier, Springer Nature and IEEE papers with configured credentials, try the publisher API first. On failure, retain its status and check article-level open access. Other English publishers start with open access. Check legitimate repositories and version identity.
- After both a configured publisher API and open access fail, mark `api_fallback_confirmation_required` and confirm institutional Web Access before switching. Stop at the requested route boundary. A missing tool, login or usable browser session does not establish lack of entitlement.
- Configure only the selected route using the user’s library resource URL and [local setup](README.md). Use authorized access only. Keep credentials out of chat, logs and deliverables. Leave passwords, identity checks, CAPTCHA and MFA to the user. Stop on access controls. Never bypass paywalls or DRM.

## Execute and verify

For batches use [batch_download.mjs](scripts/batch_download.mjs) with Node.js 22+, exactly one of `--si` or `--no-si`, the selected input and `--out`. Use Python 3 for the supporting checks. For example, after a main-text-only request:

```sh
node scripts/batch_download.mjs --title "Exact paper title" --open-access --no-si --out "project"
```

Use the [route index](manifest.yaml) for configuration, provider details and institutional setup. Keep document bytes out of chat. With no execution capability, provide verified links or a ready command and identify what remains untested.

## Status Categories

Maintain the [per-paper statuses](scripts/lib/status-codes.mjs) and [delivery checks](references/delivery-verification-and-failures.md). Confirm actual file type, readable content and article identity. A login page, CAJ file or HTML abstract cannot satisfy a PDF request. Check requested supplements separately. Keep source, route, access mode, format, bytes, digest, SI choice and typed failures in manifest.json. Return verified paths and unresolved items. Retry only when the cause changes.
