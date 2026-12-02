# AI Truth Timeline

> **A date-wise, primary-source-verified Active vs Deprecated truth database for AI APIs, SDKs, Agent Frameworks, and AI Coding Tools.**

AI web search frequently blends outdated 2024–2025 tutorials with current docs (**version drift**). This repository tracks verified official releases and breaking changes daily with explicit `valid_from`, `status` (`active` | `deprecated` | `removed`), `replaced_by`, and primary proof URLs.

## Machine-Readable Endpoints (For AI Agents & Developers)
- **Live Searchable Web Index:** `https://mhdoremon.github.io/ai-truth-timeline/`
- **Full JSON Feed:** `docs/api/latest.json`
- **Active vs Deprecated Snapshot:** `docs/api/active_truth.json`
- **AI Crawler Index:** `docs/llms.txt`

## Latest Verified Changes (25 total records across 13 indexed tools)

| Valid From | Tool | Status | Current Verified Truth | Source |
| :--- | :--- | :--- | :--- | :--- |
| 2026-12-30 | **GitHub Copilot** | `active` | Announced Nov 25, 2026: starting Dec 30, 2026, unset Copilot code review billing defaults to the organization  | [Proof](https://github.blog/changelog/2026-11-25-copilot-code-review-billing-will-default-to-the-organization) |
| 2026-12-02 | **OpenAI Codex CLI** | `active` | rust-v0.173.0 shares MCP connections by default, lets synchronous command and MCP PreToolUse hooks set onFailu | [Proof](https://github.com/openai/codex/releases/tag/rust-v0.173.0) |
| 2026-12-01 | **Vercel AI SDK** | `deprecated` | ai@7.0.187 promotes streamSpeechTranslation, streamTranscription, and speechTranslation() to stable; experimen | [Proof](https://github.com/vercel/ai/releases/tag/ai%407.0.187) |
| 2026-12-01 | **Hugging Face Transformers** | `deprecated` | v5.25.0 deprecates TP on MoE (#50897) and non-keyword sub-processor loading (adding ProcessorMixin.from_dict,  | [Proof](https://github.com/huggingface/transformers/releases/tag/v5.25.0) |
| 2026-12-01 | **Hugging Face Transformers** | `active` | v5.25.0 makes kernels a base dependency with use_kernels=True by default in from_pretrained() (flash_attention | [Proof](https://github.com/huggingface/transformers/releases/tag/v5.25.0) |
| 2026-12-01 | **OpenAI Agents SDK** | `active` | v0.26.2 fixes the tool-approval security risk by preserving per-call decisions, sends ModelSettings.max_tokens | [Proof](https://github.com/openai/openai-agents-python/releases/tag/v0.26.2) |
| 2026-12-01 | **GitHub Copilot** | `deprecated` | Closed to new enterprise adoption on Dec 1, 2026; GitHub will migrate remaining rules to org/enterprise model  | [Proof](https://github.blog/changelog/2026-12-01-deprecation-of-org-model-targeting-rules-preview/) |
| 2026-12-01 | **Claude Code CLI** | `active` | v2.1.334 sets auto-compact near 400K on most current 1M models (including -p and SDK runs), errors on managed  | [Proof](https://github.com/anthropics/claude-code/releases/tag/v2.1.334) |
| 2026-12-01 | **Anthropic Python SDK** | `active` | v2.16.0 requires BashSession.start(), refuses bash calls after shell end until restart, sets 295s bash / 325s  | [Proof](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.16.0) |
| 2026-11-30 | **OpenAI Python SDK** | `deprecated` | v3.61.0 marks Evals methods @deprecated (emitting DeprecationWarning; fails strict warning filters) and deprec | [Proof](https://github.com/openai/openai-python/releases/tag/v3.61.0) |

## Verification & Anti-Noise Rules
1. **Official Primary Sources Only:** GitHub Releases, official SDK changelogs, and vendor release notes only.
2. **Zero Filler:** Days with zero verified updates log zero fake entries.
3. **Strict Deprecation Linking:** Superseded endpoints/models are marked `deprecated` or `removed` with `replaced_by`.

## Automation & Context Architecture
- `.agent/` holds compact identity, strict safety rules, rolling memory (`<= 80 lines`), and `STATE.json` so daily runs start clean without context bloat.
- `scripts/fetch_updates.mjs` fetches lightweight metadata across 20 official sources (`node scripts/fetch_updates.mjs`).
- `scripts/build_site.py` compiles `data/timeline.jsonl` into `docs/index.html`, JSON feeds, `llms.txt`, and `README.md` (`py scripts/build_site.py`).
