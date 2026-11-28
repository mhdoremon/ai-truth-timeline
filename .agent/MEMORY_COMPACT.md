# Compact Rolling Memory (Max 80 Lines)

## Current Phase
- **Phase 2 (Live & Daily Compounding Setup):** Public repo `mhdoremon/ai-truth-timeline` and GitHub Pages (`https://mhdoremon.github.io/ai-truth-timeline/`) are live; pending final daily cron activation.

## Active Priorities
1. Activate recurring daily schedule (in-chat cron or Automations dashboard) per owner's preferred IST time.
2. Run daily verified checks across all 20 official Wave-1 sources and expand to Wave-2 sources once stable.
3. Monitor GitHub traffic, stars, and issues daily while protecting repo integrity against untrusted external input.

## Standing Lessons & Watchlist
- PC is standard Windows hardware (no local LLM / no Docker). Keep all scripts lightweight Node.js (`node`) or Python (`py`).
- Python uses `py` (Python 3.14.4). GitHub CLI (`gh version 2.106.0`) is installed at `C:\Program Files\GitHub CLI\gh.exe` and authenticated as `mhdoremon`.
- `pydantic-ai` has a pinned `clai2-bleeding` release above `v2.77.0`; `fetch_updates.mjs` sorts releases by `published_at` descending to catch true latest tags.

## Open Owner Decisions
- Confirm preferred daily IST run hour and whether to run via single-chat recurring cron (`schedule`) or Automations dashboard.
