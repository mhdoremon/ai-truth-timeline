# AI Truth Timeline

> **A date-wise, primary-source-verified Active vs Deprecated truth database for AI APIs, SDKs, Agent Frameworks, and AI Coding Tools.**

AI web search frequently blends outdated 2024–2025 tutorials with current docs (**version drift**). This repository tracks verified official releases and breaking changes daily with explicit `valid_from`, `status` (`active` | `deprecated` | `removed`), `replaced_by`, and primary proof URLs.

## Machine-Readable Endpoints (For AI Agents & Developers)
- **Live Searchable Web Index:** `https://mhdoremon.github.io/ai-truth-timeline/`
- **Full JSON Feed:** `docs/api/latest.json`
- **Active vs Deprecated Snapshot:** `docs/api/active_truth.json`
- **AI Crawler Index:** `docs/llms.txt`

## Latest Verified Changes (17 total records across 10 indexed tools)

| Valid From | Tool | Status | Current Verified Truth | Source |
| :--- | :--- | :--- | :--- | :--- |
| 2026-12-30 | **GitHub Copilot** | `active` | Announced Nov 25, 2026: starting Dec 30, 2026, unset Copilot code review billing defaults to the organization  | [Proof](https://github.blog/changelog/2026-11-25-copilot-code-review-billing-will-default-to-the-organization) |
| 2026-11-30 | **OpenAI Python SDK** | `deprecated` | v3.61.0 marks Evals methods @deprecated (emitting DeprecationWarning; fails strict warning filters) and deprec | [Proof](https://github.com/openai/openai-python/releases/tag/v3.61.0) |
| 2026-11-30 | **GitHub Copilot** | `deprecated` | Deprecated and removed from the Copilot model picker on Nov 30, 2026 after Anthropic ended model access; updat | [Proof](https://github.blog/changelog/2026-11-30-claude-opus-4-8-fast-deprecated-on-november-30-2026) |
| 2026-11-30 | **Cursor IDE** | `active` | Cursor rebranded to Grok Build on Nov 30, 2026 (new non-VS-Code Agents Window and Grok Build TUI); switch @Cur | [Proof](https://grok.com/news/cursor-is-now-grok-build) |
| 2026-11-30 | **Claude Code CLI** | `active` | v2.1.333 halts launch on multi-value --allowedTools/--tools (pass one comma-separated value like "Read,Edit,Wr | [Proof](https://github.com/anthropics/claude-code/releases/tag/v2.1.333) |
| 2026-11-30 | **Anthropic Python SDK** | `removed` | v2.15.0 removes retired claude-sonnet-4-5 and claude-sonnet-4-5-20250929 model literals and deprecation entrie | [Proof](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.15.0) |
| 2026-11-27 | **PydanticAI** | `active` | Use SqliteSessionStore, SessionConflict, and new compact_history() / CompactionStartEvent hooks introduced in  | [Proof](https://github.com/pydantic/pydantic-ai/releases/tag/v2.77.0) |
| 2026-11-27 | **PydanticAI** | `deprecated` | Renamed to SqliteSessionStore and SessionConflict in v2.77.0 (old names still import with HarnessDeprecationWa | [Proof](https://github.com/pydantic/pydantic-ai/releases/tag/v2.77.0) |
| 2026-11-26 | **PydanticAI** | `deprecated` | v2.76.0+ emits DeprecatedModelWarning (UserWarning) on requests to gemini-2.5-pro and gemini-2.5-flash (fails  | [Proof](https://github.com/pydantic/pydantic-ai/releases/tag/v2.76.0) |
| 2026-11-26 | **OpenAI Python SDK** | `active` | v3.60.0 adds spend alerts, response compaction fields, and session vault updates in the official API surface. | [Proof](https://github.com/openai/openai-python/releases/tag/v3.60.0) |

## Verification & Anti-Noise Rules
1. **Official Primary Sources Only:** GitHub Releases, official SDK changelogs, and vendor release notes only.
2. **Zero Filler:** Days with zero verified updates log zero fake entries.
3. **Strict Deprecation Linking:** Superseded endpoints/models are marked `deprecated` or `removed` with `replaced_by`.

## Automation & Context Architecture
- `.agent/` holds compact identity, strict safety rules, rolling memory (`<= 80 lines`), and `STATE.json` so daily runs start clean without context bloat.
- `scripts/fetch_updates.mjs` fetches lightweight metadata across 20 official sources (`node scripts/fetch_updates.mjs`).
- `scripts/build_site.py` compiles `data/timeline.jsonl` into `docs/index.html`, JSON feeds, `llms.txt`, and `README.md` (`py scripts/build_site.py`).
