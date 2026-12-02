# AI Truth Timeline

> **A date-wise, primary-source-verified Active vs Deprecated truth database for AI APIs, SDKs, Agent Frameworks, and AI Coding Tools.**

AI web search frequently blends outdated 2024–2025 tutorials with current docs (**version drift**). This repository tracks verified official releases and breaking changes daily with explicit `valid_from`, `status` (`active` | `deprecated` | `removed`), `replaced_by`, and primary proof URLs.

## Machine-Readable Endpoints (For AI Agents & Developers)
- **Live Searchable Web Index:** `https://mhdoremon.github.io/ai-truth-timeline/`
- **Full JSON Feed:** `docs/api/latest.json`
- **Active vs Deprecated Snapshot:** `docs/api/active_truth.json`
- **AI Crawler Index:** `docs/llms.txt`

## Latest Verified Changes (30 total records across 14 indexed tools)

| Valid From | Tool | Status | Current Verified Truth | Source |
| :--- | :--- | :--- | :--- | :--- |
| 2026-12-30 | **GitHub Copilot** | `active` | Announced Nov 25, 2026: starting Dec 30, 2026, unset Copilot code review billing defaults to the organization  | [Proof](https://github.blog/changelog/2026-11-25-copilot-code-review-billing-will-default-to-the-organization) |
| 2026-12-02 | **PydanticAI** | `active` | v2.78.0 raises UserError for realtime sessions in durable workflow code, adds ModelFeatureUnsupportedError (so | [Proof](https://github.com/pydantic/pydantic-ai/releases/tag/v2.78.0) |
| 2026-12-02 | **PydanticAI** | `deprecated` | v2.78.0 deprecates CurrentTime in favor of AnnounceCurrentTime (HarnessDeprecationWarning; isinstance(Announce | [Proof](https://github.com/pydantic/pydantic-ai/releases/tag/v2.78.0) |
| 2026-12-02 | **OpenAI Codex CLI** | `active` | rust-v0.173.0 shares MCP connections by default, lets synchronous command and MCP PreToolUse hooks set onFailu | [Proof](https://github.com/openai/codex/releases/tag/rust-v0.173.0) |
| 2026-12-02 | **OpenAI Agents SDK** | `active` | v1.0.0-alpha.3 removes the agents alias and root provider switch: openai_agents.Agent/Runner always uses the C | [Proof](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.3) |
| 2026-12-02 | **GitHub Copilot** | `active` | Usage reports with a username column now insert a user_id column next to it, shifting every subsequent column  | [Proof](https://github.blog/changelog/2026-12-02-usage-reports-now-include-a-user-id-column/) |
| 2026-12-02 | **Gemini CLI** | `active` | v0.72.0 enforces bearer token auth (GEMINI_IPC_SECRET or CODER_AGENT_AUTH_TOKEN; 500 if unset, 401 if missing/ | [Proof](https://github.com/google-gemini/gemini-cli/releases/tag/v0.72.0) |
| 2026-12-01 | **Vercel AI SDK** | `deprecated` | ai@7.0.187 promotes streamSpeechTranslation, streamTranscription, and speechTranslation() to stable; experimen | [Proof](https://github.com/vercel/ai/releases/tag/ai%407.0.187) |
| 2026-12-01 | **Hugging Face Transformers** | `deprecated` | v5.25.0 deprecates TP on MoE (#50897) and non-keyword sub-processor loading (adding ProcessorMixin.from_dict,  | [Proof](https://github.com/huggingface/transformers/releases/tag/v5.25.0) |
| 2026-12-01 | **Hugging Face Transformers** | `active` | v5.25.0 makes kernels a base dependency with use_kernels=True by default in from_pretrained() (flash_attention | [Proof](https://github.com/huggingface/transformers/releases/tag/v5.25.0) |

## Verification & Anti-Noise Rules
1. **Official Primary Sources Only:** GitHub Releases, official SDK changelogs, and vendor release notes only.
2. **Zero Filler:** Days with zero verified updates log zero fake entries.
3. **Strict Deprecation Linking:** Superseded endpoints/models are marked `deprecated` or `removed` with `replaced_by`.

## Automation & Context Architecture
- `.agent/` holds compact identity, strict safety rules, rolling memory (`<= 80 lines`), and `STATE.json` so daily runs start clean without context bloat.
- `scripts/fetch_updates.mjs` fetches lightweight metadata across 20 official sources (`node scripts/fetch_updates.mjs`).
- `scripts/build_site.py` compiles `data/timeline.jsonl` into `docs/index.html`, JSON feeds, `llms.txt`, and `README.md` (`py scripts/build_site.py`).
