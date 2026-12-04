# AI Truth Timeline

> **A date-wise, primary-source-verified Active vs Deprecated truth database for AI APIs, SDKs, Agent Frameworks, and AI Coding Tools.**

AI web search frequently blends outdated 2024–2025 tutorials with current docs (**version drift**). This repository tracks verified official releases and breaking changes daily with explicit `valid_from`, `status` (`active` | `deprecated` | `removed`), `replaced_by`, and primary proof URLs.

## Machine-Readable Endpoints (For AI Agents & Developers)
- **Live Searchable Web Index:** `https://mhdoremon.github.io/ai-truth-timeline/`
- **Full JSON Feed:** `docs/api/latest.json`
- **Active vs Deprecated Snapshot:** `docs/api/active_truth.json`
- **AI Crawler Index:** `docs/llms.txt`

## Latest Verified Changes (36 total records across 14 indexed tools)

| Valid From | Tool | Status | Current Verified Truth | Source |
| :--- | :--- | :--- | :--- | :--- |
| 2026-12-30 | **GitHub Copilot** | `active` | Announced Nov 25, 2026: starting Dec 30, 2026, unset Copilot code review billing defaults to the organization  | [Proof](https://github.blog/changelog/2026-11-25-copilot-code-review-billing-will-default-to-the-organization) |
| 2026-12-04 | **Hugging Face Transformers** | `active` | v5.26.0 standardizes rotary submodule attributes to rotary_emb (e.g., visual.rotary_pos_emb -> visual.rotary_e | [Proof](https://github.com/huggingface/transformers/releases/tag/v5.26.0) |
| 2026-12-04 | **OpenAI Codex CLI** | `active` | rust-v0.174.0 adds codex --cloud / resume --cloud, Agent Command Center (features.tui_workspace), guided Verte | [Proof](https://github.com/openai/codex/releases/tag/rust-v0.174.0) |
| 2026-12-04 | **OpenAI Agents SDK** | `active` | v1.0.0-alpha.4 replaces Codex Runner with agent.run() and RealtimeRunner with agent.start(), deprecates Agent. | [Proof](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.4) |
| 2026-12-03 | **Vercel AI SDK** | `active` | ai@7.1.0 adds HarnessAgent adapters (Cline, Cursor, fx, GitHub Copilot, Grok Build), @ai-sdk/code-mode QuickJS | [Proof](https://github.com/vercel/ai/releases/tag/ai%407.1.0) |
| 2026-12-03 | **Claude Code CLI** | `active` | v2.1.335-v2.1.336 fail claude plugin validate --strict on bin/ files, cut WebFetch silence timeout to 30s (ove | [Proof](https://github.com/anthropics/claude-code/releases/tag/v2.1.336) |
| 2026-12-03 | **Anthropic Python SDK** | `active` | v2.17.0 raises anthropic.APIConnectionError / APITimeoutError on mid-stream/JSONL drops, exposes client defaul | [Proof](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.17.0) |
| 2026-12-02 | **PydanticAI** | `active` | v2.78.0 raises UserError for realtime sessions in durable workflow code, adds ModelFeatureUnsupportedError (so | [Proof](https://github.com/pydantic/pydantic-ai/releases/tag/v2.78.0) |
| 2026-12-02 | **PydanticAI** | `deprecated` | v2.78.0 deprecates CurrentTime in favor of AnnounceCurrentTime (HarnessDeprecationWarning; isinstance(Announce | [Proof](https://github.com/pydantic/pydantic-ai/releases/tag/v2.78.0) |
| 2026-12-02 | **OpenAI Codex CLI** | `active` | rust-v0.173.0 shares MCP connections by default, lets synchronous command and MCP PreToolUse hooks set onFailu | [Proof](https://github.com/openai/codex/releases/tag/rust-v0.173.0) |

## Verification & Anti-Noise Rules
1. **Official Primary Sources Only:** GitHub Releases, official SDK changelogs, and vendor release notes only.
2. **Zero Filler:** Days with zero verified updates log zero fake entries.
3. **Strict Deprecation Linking:** Superseded endpoints/models are marked `deprecated` or `removed` with `replaced_by`.

## Automation & Context Architecture
- `.agent/` holds compact identity, strict safety rules, rolling memory (`<= 80 lines`), and `STATE.json` so daily runs start clean without context bloat.
- `scripts/fetch_updates.mjs` fetches lightweight metadata across 20 official sources (`node scripts/fetch_updates.mjs`).
- `scripts/build_site.py` compiles `data/timeline.jsonl` into `docs/index.html`, JSON feeds, `llms.txt`, and `README.md` (`py scripts/build_site.py`).
