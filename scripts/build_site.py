import json
from datetime import datetime, timezone
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TIMELINE_PATH = ROOT / "data" / "timeline.jsonl"
ACTIVE_TRUTH_PATH = ROOT / "data" / "active_truth.json"
DOCS_DIR = ROOT / "docs"
API_DIR = DOCS_DIR / "api"
README_PATH = ROOT / "README.md"


def load_records() -> list[dict]:
    if not TIMELINE_PATH.exists():
        return []
    records = []
    for line in TIMELINE_PATH.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            records.append(json.loads(line))
    records.sort(key=lambda r: (r.get("valid_from", ""), r.get("id", "")), reverse=True)
    return records


def build_active_truth(records: list[dict]) -> dict:
    by_tool: dict[str, dict] = {}
    for rec in records:
        tool = rec["tool"]
        bucket = by_tool.setdefault(
            tool,
            {"tool": tool, "active": [], "deprecated_or_removed": [], "latest_date": rec["valid_from"]},
        )
        if rec["valid_from"] > bucket["latest_date"]:
            bucket["latest_date"] = rec["valid_from"]
        if rec["status"] == "active":
            bucket["active"].append(rec)
        else:
            bucket["deprecated_or_removed"].append(rec)
    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_records": len(records),
        "tools_count": len(by_tool),
        "tools": list(by_tool.values()),
    }


def build_llms_txt(records: list[dict], active_truth: dict) -> str:
    tools = ", ".join(t["tool"] for t in active_truth["tools"])
    return f"""# AI Truth Timeline

> Date-wise, primary-source-verified Active vs Deprecated truth database for AI APIs, SDKs, agent frameworks, and AI coding tools.

## Machine-Readable Endpoints
- Latest full verified timeline (JSON): ./api/latest.json
- Per-tool Active vs Deprecated map (JSON): ./api/active_truth.json

## Provenance Policy
- Every record cites an official GitHub release, vendor changelog, or official documentation URL.
- Entries carry `valid_from`, `status` (`active` | `deprecated` | `removed`), and `replaced_by` to prevent version drift.

## Currently Indexed Tools ({active_truth["tools_count"]} tools, {len(records)} verified records)
{tools}
"""


def render_rows_html(records: list[dict]) -> str:
    rows = []
    for r in records:
        status = r["status"]
        badge_cls = f"badge badge-{escape(status)}"
        impact_cls = f"impact impact-{escape(r.get('impact', 'medium'))}"
        replaced = (
            f'<div class="replaced"><strong>Replaced by:</strong> {escape(str(r["replaced_by"]))}</div>'
            if r.get("replaced_by")
            else ""
        )
        rows.append(
            f"""<tr data-tool="{escape(r['tool'].lower())}" data-status="{escape(status)}" data-category="{escape(r['category'])}" data-search="{escape((r['tool'] + ' ' + r['category'] + ' ' + r['old_way'] + ' ' + r['new_way']).lower())}">
  <th scope="row">{escape(r['tool'])}</th>
  <td>{escape(r['valid_from'])}</td>
  <td><span class="{badge_cls}">{escape(status)}</span></td>
  <td><span class="cat-pill">{escape(r['category'].replace('_', ' '))}</span><br><span class="{impact_cls}">{escape(r.get('impact', 'medium'))} impact</span></td>
  <td>{escape(r['old_way'])}</td>
  <td>{escape(r['new_way'])}{replaced}</td>
  <td><a href="{escape(r['source_url'])}" target="_blank" rel="noopener noreferrer">Official source</a></td>
</tr>"""
        )
    return "\n".join(rows)


def build_html(records: list[dict], active_truth: dict) -> str:
    tools_sorted = sorted({r["tool"] for r in records})
    tool_options = "\n".join(f'<option value="{escape(t.lower())}">{escape(t)}</option>' for t in tools_sorted)
    rows_html = render_rows_html(records)
    updated_date = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    active_count = sum(1 for r in records if r["status"] == "active")
    dep_count = sum(1 for r in records if r["status"] != "active")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light dark">
  <title>AI Truth Timeline | Verified Active vs Deprecated AI Changes</title>
  <meta name="description" content="Date-wise, official-source-verified Active vs Deprecated truth timeline for AI APIs, SDKs, agent frameworks, and AI coding tools.">
  <style>
    @layer reset, base, theme, components;

    @layer theme {{
      :root {{
        --bg-light: #f8fafc;
        --bg-dark: #0b1120;
        --surface-light: #ffffff;
        --surface-dark: #111827;
        --surface-alt-light: #f1f5f9;
        --surface-alt-dark: #1e293b;
        --text-light: #0f172a;
        --text-dark: #f1f5f9;
        --muted-light: #475569;
        --muted-dark: #94a3b8;
        --border-light: #cbd5e1;
        --border-dark: #334155;
        --accent-light: #1d4ed8;
        --accent-dark: #60a5fa;
        --ok-bg-light: #dcfce7;
        --ok-bg-dark: #14532d;
        --ok-fg-light: #166534;
        --ok-fg-dark: #bbf7d0;
        --warn-bg-light: #fef3c7;
        --warn-bg-dark: #78350f;
        --warn-fg-light: #92400e;
        --warn-fg-dark: #fde68a;
        --err-bg-light: #fee2e2;
        --err-bg-dark: #7f1d1d;
        --err-fg-light: #991b1b;
        --err-fg-dark: #fecaca;

        --bg: var(--bg-light);
        --surface: var(--surface-light);
        --surface-alt: var(--surface-alt-light);
        --text: var(--text-light);
        --muted: var(--muted-light);
        --border: var(--border-light);
        --accent: var(--accent-light);
        --ok-bg: var(--ok-bg-light);
        --ok-fg: var(--ok-fg-light);
        --warn-bg: var(--warn-bg-light);
        --warn-fg: var(--warn-fg-light);
        --err-bg: var(--err-bg-light);
        --err-fg: var(--err-fg-light);

        color-scheme: light dark;
        accent-color: var(--accent);
        scrollbar-color: var(--muted) var(--surface-alt);
      }}

      @media (prefers-color-scheme: dark) {{
        :root {{
          --bg: var(--bg-dark);
          --surface: var(--surface-dark);
          --surface-alt: var(--surface-alt-dark);
          --text: var(--text-dark);
          --muted: var(--muted-dark);
          --border: var(--border-dark);
          --accent: var(--accent-dark);
          --ok-bg: var(--ok-bg-dark);
          --ok-fg: var(--ok-fg-dark);
          --warn-bg: var(--warn-bg-dark);
          --warn-fg: var(--warn-fg-dark);
          --err-bg: var(--err-bg-dark);
          --err-fg: var(--err-fg-dark);
        }}
      }}

      @supports (color: light-dark(white, black)) {{
        :root {{
          --bg: light-dark(var(--bg-light), var(--bg-dark));
          --surface: light-dark(var(--surface-light), var(--surface-dark));
          --surface-alt: light-dark(var(--surface-alt-light), var(--surface-alt-dark));
          --text: light-dark(var(--text-light), var(--text-dark));
          --muted: light-dark(var(--muted-light), var(--muted-dark));
          --border: light-dark(var(--border-light), var(--border-dark));
          --accent: light-dark(var(--accent-light), var(--accent-dark));
          --ok-bg: light-dark(var(--ok-bg-light), var(--ok-bg-dark));
          --ok-fg: light-dark(var(--ok-fg-light), var(--ok-fg-dark));
          --warn-bg: light-dark(var(--warn-bg-light), var(--warn-bg-dark));
          --warn-fg: light-dark(var(--warn-fg-light), var(--warn-fg-dark));
          --err-bg: light-dark(var(--err-bg-light), var(--err-bg-dark));
          --err-fg: light-dark(var(--err-fg-light), var(--err-fg-dark));
        }}
      }}
    }}

    @layer base {{
      body {{
        margin: 0;
        font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
        line-height: 1.55;
        background: var(--bg);
        color: var(--text);
      }}

      a {{
        color: var(--accent);
      }}

      :where(a:any-link, button, input, select, .table-wrapper):focus-visible {{
        outline: 3px solid var(--accent);
        outline-offset: 2px;
      }}

      .visually-hidden:where(:not(:focus-within, :active)) {{
        position: absolute !important;
        clip-path: inset(50%) !important;
        overflow: hidden !important;
        width: 1px !important;
        height: 1px !important;
        margin: -1px !important;
        padding: 0 !important;
        border: 0 !important;
        white-space: nowrap !important;
      }}

      .skip-link:focus {{
        position: fixed;
        inset-block-start: 0.75rem;
        inset-inline-start: 0.75rem;
        z-index: 100;
        padding: 0.5rem 0.9rem;
        background: var(--surface);
        border: 2px solid var(--accent);
        border-radius: 0.4rem;
      }}
    }}

    @layer components {{
      .container {{
        max-inline-size: 1200px;
        margin-inline: auto;
        padding-inline: 1rem;
        padding-block: 1.25rem;
      }}

      header {{
        border-block-end: 1px solid var(--border);
        background: var(--surface);
      }}

      .header-inner {{
        display: flex;
        flex-wrap: wrap;
        justify-content: space-between;
        align-items: center;
        gap: 1rem;
      }}

      h1 {{
        margin: 0;
        font-size: clamp(1.4rem, 2.5vw, 2rem);
      }}

      .subtitle {{
        margin-block: 0.25rem 0;
        color: var(--muted);
      }}

      nav ul {{
        display: flex;
        flex-wrap: wrap;
        gap: 0.75rem;
        list-style: none;
        padding: 0;
        margin: 0;
      }}

      nav a {{
        display: inline-flex;
        align-items: center;
        min-block-size: 36px;
        padding-inline: 0.65rem;
        border: 1px solid var(--border);
        border-radius: 0.4rem;
        text-decoration: none;
        font-size: 0.9rem;
      }}

      .stats-grid {{
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
        gap: 0.75rem;
        margin-block: 1.25rem;
      }}

      .stat-card {{
        background: var(--surface);
        border: 1px solid var(--border);
        border-radius: 0.6rem;
        padding: 0.85rem 1rem;
      }}

      .stat-label {{
        font-size: 0.8rem;
        color: var(--muted);
      }}

      .stat-value {{
        font-size: 1.5rem;
        font-weight: 700;
      }}

      .filters {{
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
        gap: 0.85rem;
        background: var(--surface);
        border: 1px solid var(--border);
        border-radius: 0.6rem;
        padding: 1rem;
        margin-block-end: 1rem;
      }}

      .field label {{
        display: block;
        font-size: 0.85rem;
        font-weight: 600;
        margin-block-end: 0.3rem;
      }}

      .field input,
      .field select {{
        inline-size: 100%;
        box-sizing: border-box;
        min-block-size: 40px;
        padding: 0.45rem 0.65rem;
        border: 1px solid var(--border);
        border-radius: 0.4rem;
        background: var(--bg);
        color: var(--text);
        font: inherit;
      }}

      .filter-status {{
        margin-block: 0.5rem;
        color: var(--muted);
        font-size: 0.9rem;
      }}

      .table-wrapper {{
        overflow: auto;
        max-inline-size: 100%;
        max-block-size: min(680px, 78vh);
        container-type: inline-size;
        background: var(--surface);
        border: 1px solid var(--border);
        border-radius: 0.6rem;
      }}

      table {{
        inline-size: 100%;
        border-collapse: separate;
        border-spacing: 0;
        text-align: start;
        --label-1: "Tool";
        --label-2: "Valid From";
        --label-3: "Status";
        --label-4: "Category";
        --label-5: "Old / Broken Way";
        --label-6: "Current Verified Way";
        --label-7: "Official Proof";
      }}

      caption {{
        text-align: start;
        padding: 0.85rem 1rem;
        font-weight: 600;
        border-block-end: 1px solid var(--border);
      }}

      thead {{
        position: sticky;
        inset-block-start: 0;
        z-index: 2;
        background: var(--surface-alt);
      }}

      th, td {{
        padding: 0.75rem 0.85rem;
        border-block-end: 1px solid var(--border);
        vertical-align: top;
        font-size: 0.92rem;
      }}

      tbody th {{
        position: sticky;
        inset-inline-start: 0;
        z-index: 1;
        background: var(--surface);
        font-weight: 600;
        min-inline-size: 140px;
      }}

      tbody tr[hidden] {{
        display: none;
      }}

      .badge {{
        display: inline-block;
        padding: 0.15rem 0.5rem;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 700;
        text-transform: uppercase;
      }}

      .badge-active {{
        background: var(--ok-bg);
        color: var(--ok-fg);
      }}

      .badge-deprecated {{
        background: var(--warn-bg);
        color: var(--warn-fg);
      }}

      .badge-removed {{
        background: var(--err-bg);
        color: var(--err-fg);
      }}

      .cat-pill {{
        font-weight: 600;
        text-transform: capitalize;
      }}

      .impact {{
        font-size: 0.78rem;
        color: var(--muted);
      }}

      .replaced {{
        margin-block-start: 0.4rem;
        padding: 0.35rem 0.5rem;
        background: var(--surface-alt);
        border-radius: 0.35rem;
        font-size: 0.84rem;
      }}

      @container (width < 700px) {{
        table, thead, tbody, tr, th, td {{
          display: block;
        }}

        thead {{
          display: none;
        }}

        tr {{
          margin-block-end: 1rem;
          border-block-end: 2px solid var(--border);
        }}

        tbody th {{
          position: sticky;
          inset-block-start: 0;
          z-index: 2;
          background: var(--surface-alt);
        }}

        td:nth-child(2)::before {{ content: var(--label-2) ": "; font-weight: 700; }}
        td:nth-child(3)::before {{ content: var(--label-3) ": "; font-weight: 700; }}
        td:nth-child(4)::before {{ content: var(--label-4) ": "; font-weight: 700; }}
        td:nth-child(5)::before {{ content: var(--label-5) ": "; font-weight: 700; }}
        td:nth-child(6)::before {{ content: var(--label-6) ": "; font-weight: 700; }}
        td:nth-child(7)::before {{ content: var(--label-7) ": "; font-weight: 700; }}
      }}

      footer {{
        margin-block-start: 1.5rem;
        padding-block: 1rem;
        border-block-start: 1px solid var(--border);
        color: var(--muted);
        font-size: 0.85rem;
      }}
    }}
  </style>
</head>
<body>
  <header>
    <a href="#main-heading" class="skip-link visually-hidden">Skip to main content</a>
    <div class="container header-inner">
      <div>
        <h1 id="main-heading" tabindex="-1">AI Truth Timeline</h1>
        <p class="subtitle">Official-source-verified Active vs Deprecated changes across AI APIs, SDKs, Agent Frameworks, and Coding Tools.</p>
      </div>
      <nav aria-label="Primary">
        <ul>
          <li><a href="./api/latest.json">JSON Feed</a></li>
          <li><a href="./api/active_truth.json">Active Map JSON</a></li>
          <li><a href="./llms.txt">llms.txt</a></li>
          <li><a href="https://github.com/mhdoremon/ai-truth-timeline" target="_blank" rel="noopener noreferrer">GitHub Repo</a></li>
        </ul>
      </nav>
    </div>
  </header>

  <main class="container">
    <section class="stats-grid" aria-label="Summary metrics">
      <div class="stat-card">
        <div class="stat-label">Verified Records</div>
        <div class="stat-value">{len(records)}</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">Tools Indexed</div>
        <div class="stat-value">{active_truth['tools_count']}</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">Active Rules</div>
        <div class="stat-value">{active_count}</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">Deprecated / Removed</div>
        <div class="stat-value">{dep_count}</div>
      </div>
    </section>

    <section class="filters" aria-label="Filter timeline">
      <div class="field">
        <label for="search-input">Search keyword or syntax</label>
        <input id="search-input" type="search" placeholder="e.g. Claude Opus, vLLM, proxy, RunState">
      </div>
      <div class="field">
        <label for="tool-filter">Filter by tool</label>
        <select id="tool-filter">
          <option value="">All tools</option>
          {tool_options}
        </select>
      </div>
      <div class="field">
        <label for="status-filter">Filter by status</label>
        <select id="status-filter">
          <option value="">All statuses</option>
          <option value="active">Active</option>
          <option value="deprecated">Deprecated</option>
          <option value="removed">Removed</option>
        </select>
      </div>
    </section>

    <p id="filter-status" class="filter-status" aria-live="polite">Showing {len(records)} of {len(records)} verified records.</p>

    <div tabindex="0" role="region" aria-labelledby="truth-table-caption" class="table-wrapper">
      <table>
        <caption id="truth-table-caption">Verified AI SDK, Model, and Coding Tool Changes (Latest First)</caption>
        <thead>
          <tr>
            <th scope="col">Tool</th>
            <th scope="col">Valid From</th>
            <th scope="col">Status</th>
            <th scope="col">Category</th>
            <th scope="col">Old / Broken Way</th>
            <th scope="col">Current Verified Way</th>
            <th scope="col">Official Proof</th>
          </tr>
        </thead>
        <tbody id="truth-tbody">
          {rows_html}
        </tbody>
      </table>
    </div>
  </main>

  <footer class="container">
    Last built: {updated_date} &middot; Maintained with strict primary-source provenance by <code>mhdoremon/ai-truth-timeline</code>.
  </footer>

  <script>
    const searchInput = document.getElementById("search-input");
    const toolFilter = document.getElementById("tool-filter");
    const statusFilter = document.getElementById("status-filter");
    const rows = Array.from(document.querySelectorAll("#truth-tbody tr"));
    const statusEl = document.getElementById("filter-status");
    let announceTimer = null;

    function applyFilters() {{
      const q = searchInput.value.trim().toLowerCase();
      const tool = toolFilter.value;
      const st = statusFilter.value;
      let visible = 0;

      for (const row of rows) {{
        const matchTool = !tool || row.dataset.tool === tool;
        const matchStatus = !st || row.dataset.status === st;
        const matchQuery = !q || row.dataset.search.includes(q);
        const show = matchTool && matchStatus && matchQuery;
        row.hidden = !show;
        if (show) visible++;
      }}

      clearTimeout(announceTimer);
      announceTimer = setTimeout(() => {{
        statusEl.textContent = `Showing ${{visible}} of ${{rows.length}} verified records.`;
      }}, 150);
    }}

    searchInput.addEventListener("input", applyFilters);
    toolFilter.addEventListener("change", applyFilters);
    statusFilter.addEventListener("change", applyFilters);
  </script>
</body>
</html>
"""


def build_readme(records: list[dict], active_truth: dict) -> str:
    latest_rows = []
    for r in records[:10]:
        latest_rows.append(
            f"| {r['valid_from']} | **{r['tool']}** | `{r['status']}` | {r['new_way'][:110].replace('|', '/')} | [Proof]({r['source_url']}) |"
        )
    table_block = "\n".join(latest_rows)
    return f"""# AI Truth Timeline

> **A date-wise, primary-source-verified Active vs Deprecated truth database for AI APIs, SDKs, Agent Frameworks, and AI Coding Tools.**

AI web search frequently blends outdated 2024–2025 tutorials with current docs (**version drift**). This repository tracks verified official releases and breaking changes daily with explicit `valid_from`, `status` (`active` | `deprecated` | `removed`), `replaced_by`, and primary proof URLs.

## Machine-Readable Endpoints (For AI Agents & Developers)
- **Live Searchable Web Index:** `https://mhdoremon.github.io/ai-truth-timeline/`
- **Full JSON Feed:** `docs/api/latest.json`
- **Active vs Deprecated Snapshot:** `docs/api/active_truth.json`
- **AI Crawler Index:** `docs/llms.txt`

## Latest Verified Changes ({len(records)} total records across {active_truth['tools_count']} indexed tools)

| Valid From | Tool | Status | Current Verified Truth | Source |
| :--- | :--- | :--- | :--- | :--- |
{table_block}

## Verification & Anti-Noise Rules
1. **Official Primary Sources Only:** GitHub Releases, official SDK changelogs, and vendor release notes only.
2. **Zero Filler:** Days with zero verified updates log zero fake entries.
3. **Strict Deprecation Linking:** Superseded endpoints/models are marked `deprecated` or `removed` with `replaced_by`.

## Automation & Context Architecture
- `.agent/` holds compact identity, strict safety rules, rolling memory (`<= 80 lines`), and `STATE.json` so daily runs start clean without context bloat.
- `scripts/fetch_updates.mjs` fetches lightweight metadata across 20 official sources (`node scripts/fetch_updates.mjs`).
- `scripts/build_site.py` compiles `data/timeline.jsonl` into `docs/index.html`, JSON feeds, `llms.txt`, and `README.md` (`py scripts/build_site.py`).
"""


def build_sitemap(records: list[dict]) -> str:
    latest_date = records[0]["valid_from"] if records else datetime.now(timezone.utc).strftime("%Y-%m-%d")
    base = "https://mhdoremon.github.io/ai-truth-timeline"
    urls = [
        (f"{base}/", "daily", "1.0"),
        (f"{base}/llms.txt", "daily", "0.8"),
        (f"{base}/api/latest.json", "daily", "0.9"),
        (f"{base}/api/active_truth.json", "daily", "0.8"),
    ]
    items = "\n".join(
        f"  <url><loc>{loc}</loc><lastmod>{latest_date}</lastmod><changefreq>{freq}</changefreq><priority>{prio}</priority></url>"
        for loc, freq, prio in urls
    )
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{items}
</urlset>
"""


def build_robots() -> str:
    return """User-agent: *
Allow: /

Sitemap: https://mhdoremon.github.io/ai-truth-timeline/sitemap.xml
"""


def main() -> None:
    records = load_records()
    active_truth = build_active_truth(records)

    API_DIR.mkdir(parents=True, exist_ok=True)
    ACTIVE_TRUTH_PATH.write_text(json.dumps(active_truth, indent=2), encoding="utf-8")
    (API_DIR / "active_truth.json").write_text(json.dumps(active_truth, indent=2), encoding="utf-8")
    (API_DIR / "latest.json").write_text(
        json.dumps(
            {
                "generated_at": active_truth["generated_at"],
                "total_records": len(records),
                "records": records,
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    (DOCS_DIR / "llms.txt").write_text(build_llms_txt(records, active_truth), encoding="utf-8")
    (DOCS_DIR / "index.html").write_text(build_html(records, active_truth), encoding="utf-8")
    (DOCS_DIR / "sitemap.xml").write_text(build_sitemap(records), encoding="utf-8")
    (DOCS_DIR / "robots.txt").write_text(build_robots(), encoding="utf-8")
    README_PATH.write_text(build_readme(records, active_truth), encoding="utf-8")
    print(f"Built site and feeds: {len(records)} records across {active_truth['tools_count']} tools.")


if __name__ == "__main__":
    main()
