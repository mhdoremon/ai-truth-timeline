# AI Truth Timeline

> **A date-wise, primary-source-verified Active vs Deprecated truth database for AI APIs, SDKs, Agent Frameworks, and AI Coding Tools.**

AI web search frequently blends outdated 2024–2025 tutorials with current docs (**version drift**). This repository tracks verified official releases and breaking changes daily with explicit `valid_from`, `status` (`active` | `deprecated` | `removed`), `replaced_by`, and primary proof URLs.

## Machine-Readable Endpoints (For AI Agents & Developers)
- **Live Searchable Web Index:** `https://mhdoremon.github.io/ai-truth-timeline/`
- **Full JSON Feed:** `docs/api/latest.json`
- **Active vs Deprecated Snapshot:** `docs/api/active_truth.json`
- **AI Crawler Index:** `docs/llms.txt`

## Latest Verified Changes (12 total records across 8 indexed tools)

| Valid From | Tool | Status | Current Verified Truth | Source |
| :--- | :--- | :--- | :--- | :--- |
| 2026-12-30 | **GitHub Copilot** | `active` | Announced Nov 25, 2026: starting Dec 30, 2026, unset Copilot code review billing defaults to the organization  | [Proof](https://github.blog/changelog/2026-11-25-copilot-code-review-billing-will-default-to-the-organization) |
| 2026-11-27 | **PydanticAI** | `active` | Use SqliteSessionStore, SessionConflict, and new compact_history() / CompactionStartEvent hooks introduced in  | [Proof](https://github.com/pydantic/pydantic-ai/releases/tag/v2.77.0) |
| 2026-11-27 | **PydanticAI** | `deprecated` | Renamed to SqliteSessionStore and SessionConflict in v2.77.0 (old names still import with HarnessDeprecationWa | [Proof](https://github.com/pydantic/pydantic-ai/releases/tag/v2.77.0) |
| 2026-11-26 | **PydanticAI** | `deprecated` | v2.76.0+ emits DeprecatedModelWarning (UserWarning) on requests to gemini-2.5-pro and gemini-2.5-flash (fails  | [Proof](https://github.com/pydantic/pydantic-ai/releases/tag/v2.76.0) |
| 2026-11-26 | **OpenAI Python SDK** | `active` | v3.60.0 adds spend alerts, response compaction fields, and session vault updates in the official API surface. | [Proof](https://github.com/openai/openai-python/releases/tag/v3.60.0) |
| 2026-11-24 | **Anthropic Python SDK** | `active` | In v2.14.0+, explicit proxy= routes all requests (including NO_PROXY hosts) through that proxy; pass mounts={" | [Proof](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.14.0) |
| 2026-11-23 | **OpenAI Agents SDK** | `active` | v1.0.0-alpha.2 writes RunState schema 1.24 (and v2 ResumableSession checkpoints); upgrade checkpoint readers b | [Proof](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.2) |
| 2026-11-23 | **Anthropic Python SDK** | `deprecated` | Claude Opus 4.5 marked deprecated in v2.13.0 with end-of-life scheduled for January 22, 2027; migrate before E | [Proof](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.13.0) |
| 2026-11-20 | **Anthropic Python SDK** | `active` | In v2.12.0+, user_profile_id is sent in the request body instead of the header; unsupported Bedrock models now | [Proof](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.12.0) |
| 2026-11-18 | **Google GenAI Python SDK** | `active` | Official v3.5.0 docs clarify Live API and caches are not available on v1; use v1alpha/v1beta (or new experimen | [Proof](https://github.com/googleapis/python-genai/releases/tag/v3.5.0) |

## Verification & Anti-Noise Rules
1. **Official Primary Sources Only:** GitHub Releases, official SDK changelogs, and vendor release notes only.
2. **Zero Filler:** Days with zero verified updates log zero fake entries.
3. **Strict Deprecation Linking:** Superseded endpoints/models are marked `deprecated` or `removed` with `replaced_by`.

## Automation & Context Architecture
- `.agent/` holds compact identity, strict safety rules, rolling memory (`<= 80 lines`), and `STATE.json` so daily runs start clean without context bloat.
- `scripts/fetch_updates.mjs` fetches lightweight metadata across 20 official sources (`node scripts/fetch_updates.mjs`).
- `scripts/build_site.py` compiles `data/timeline.jsonl` into `docs/index.html`, JSON feeds, `llms.txt`, and `README.md` (`py scripts/build_site.py`).
