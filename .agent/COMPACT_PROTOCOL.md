# Context Control & Compaction Protocol

## Why This Exists
Long conversations fill context windows and cause mistakes. Scheduled runs wake up in a clean empty session, and manual sessions can be cleared/compacted anytime. Therefore, **all durable knowledge must stay ultra-compact inside `.agent/`**.

## Hard Limits
- `.agent/MEMORY_COMPACT.md`: **Maximum 80 lines** (never exceed).
- `.agent/STATE.json`: Compact machine state only (dates, latest version tags/hashes, counters, broken source flags). Never store full release bodies inside `STATE.json`.
- Chat window: Treat chat history as disposable scratch space.

## Daily End-of-Run Update
1. Update `STATE.json` (`last_run_date`, updated source tags/ETags, cumulative stats, `last_compacted_on`).
2. Write today's brief report to `data/daily/YYYY-MM-DD.md` (max 40 lines: updates added, sources unchanged, GitHub stats/issues status, any owner action needed).
3. Add to `MEMORY_COMPACT.md` ONLY if there is a **durable lesson** (e.g., a URL moved, an API rate limit quirk, recurring user feedback, or a strategic rule update). Do NOT log routine "today fetched 20 repos" noise in `MEMORY_COMPACT.md`.

## Weekly / Overflow Compaction Rule
Trigger compaction whenever **(a) 7+ days passed since `last_compacted_on`** OR **(b) `MEMORY_COMPACT.md` exceeds 70 lines**:
1. Move any resolved notes or detailed logs older than 7 days into `data/archive/memory-YYYY-MM.md` (append).
2. Rewrite `.agent/MEMORY_COMPACT.md` cleanly under 50 lines keeping ONLY:
   - Current phase & top 3 active priorities
   - Broken/watch-list sources
   - Standing editorial/technical lessons learned
   - Open community/owner items awaiting decision
3. Update `last_compacted_on` in `.agent/STATE.json`.
