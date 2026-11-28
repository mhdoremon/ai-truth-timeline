# Compact Rolling Memory (Max 80 Lines)

## Current Phase
- **Phase 1 (Setup & Day-1 Baseline):** Initializing workspace, scripts, external memory system, initial verified entries, and GitHub Pages site.

## Active Priorities
1. Verify all 20 Wave-1 sources in `config/sources.json` return valid HTTP 200 feeds.
2. Seed Day-1 verified Active vs Deprecated baseline entries with official citations.
3. Build static site (`docs/index.html`, `docs/api/latest.json`, `docs/llms.txt`) and enable GitHub Pages.
4. Set up daily scheduled Antigravity automation after live permission test run.

## Standing Lessons & Watchlist
- PC is standard Windows hardware (no local LLM / no Docker). Keep all scripts lightweight Node.js (`node`) or Python (`py`).
- Python on this machine runs via `py` (Python 3.14.4), not bare `python`.
- `gh` CLI is not installed yet; git push uses `git` + Credential Manager (`mhdoremon`).

## Open Owner Decisions
- Remote repo creation on GitHub (`mhdoremon/ai-truth-timeline`) & enabling GitHub Pages (`/docs` on `main`).
- Preferred daily IST run hour for Antigravity Automations.
