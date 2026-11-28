import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import { execFile } from "node:child_process";
import { promisify } from "node:util";

const execFileAsync = promisify(execFile);
const ROOT = path.resolve(import.meta.dirname, "..");
const SOURCES_PATH = path.join(ROOT, "config", "sources.json");
const STATE_PATH = path.join(ROOT, ".agent", "STATE.json");
const OUT_DIR = path.join(ROOT, "data", "raw_cache");
const OUT_PATH = path.join(OUT_DIR, "latest_fetch.json");

const USER_AGENT = "ai-truth-timeline-bot/1.0 (https://github.com/mhdoremon)";
const GH_FALLBACK_BIN = "C:\\Program Files\\GitHub CLI\\gh.exe";

function sha256(text) {
  return crypto.createHash("sha256").update(text).digest("hex").slice(0, 16);
}

function stripHtml(html) {
  return html
    .replace(/<script[\s\S]*?<\/script>/gi, " ")
    .replace(/<style[\s\S]*?<\/style>/gi, " ")
    .replace(/<[^>]+>/g, " ")
    .replace(/\s+/g, " ")
    .trim();
}

async function fetchWithTimeout(url, headers = {}, timeoutMs = 15000) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);
  try {
    const res = await fetch(url, {
      headers: { "User-Agent": USER_AGENT, ...headers },
      signal: controller.signal,
    });
    const text = await res.text();
    return { ok: res.ok, status: res.status, text };
  } catch (err) {
    return { ok: false, status: 0, error: String(err) };
  } finally {
    clearTimeout(timer);
  }
}

function resolveGhBinary() {
  return fs.existsSync(GH_FALLBACK_BIN) ? GH_FALLBACK_BIN : "gh";
}

async function fetchGithubJson(endpointPath) {
  if (!process.env.GITHUB_TOKEN) {
    try {
      const { stdout } = await execFileAsync(
        resolveGhBinary(),
        ["api", endpointPath],
        { timeout: 15000, maxBuffer: 5 * 1024 * 1024 }
      );
      return { ok: true, status: 200, data: JSON.parse(stdout) };
    } catch {
      // Fall back to direct HTTPS fetch if gh CLI is unavailable or unauthenticated.
    }
  }
  const headers = { Accept: "application/vnd.github+json" };
  if (process.env.GITHUB_TOKEN) {
    headers.Authorization = `Bearer ${process.env.GITHUB_TOKEN}`;
  }
  const res = await fetchWithTimeout(`https://api.github.com${endpointPath}`, headers);
  if (!res.ok) {
    return { ok: false, status: res.status, error: res.error || res.text?.slice(0, 200) };
  }
  return { ok: true, status: res.status, data: JSON.parse(res.text) };
}

async function checkGithubRepo(source, prevState) {
  const res = await fetchGithubJson(`/repos/${source.repo}/releases?per_page=3`);
  if (!res.ok) {
    return {
      id: source.id,
      name: source.name,
      status: "error",
      http_status: res.status,
      error: res.error,
    };
  }
  const releases = res.data;
  if (!Array.isArray(releases) || releases.length === 0) {
    return { id: source.id, name: source.name, status: "empty_releases" };
  }
  const sortedReleases = [...releases].sort((a, b) =>
    String(b.published_at || "").localeCompare(String(a.published_at || ""))
  );
  const latest = sortedReleases[0];
  const latestTag = latest.tag_name || latest.name || "";
  const prevTag = prevState?.latest_tag || null;
  const changed = latestTag !== prevTag;

  return {
    id: source.id,
    name: source.name,
    category: source.category,
    type: source.type,
    status: changed ? "updated" : "unchanged",
    latest_tag: latestTag,
    published_at: latest.published_at || null,
    url: latest.html_url || source.docs_url,
    docs_url: source.docs_url,
    releases: sortedReleases.map((r) => ({
      tag: r.tag_name,
      name: r.name,
      published_at: r.published_at,
      url: r.html_url,
      body_excerpt: (r.body || "").slice(0, 2500),
    })),
  };
}

async function checkWebOrRss(source, prevState) {
  const res = await fetchWithTimeout(source.url);
  if (!res.ok) {
    return {
      id: source.id,
      name: source.name,
      status: "error",
      http_status: res.status,
      error: res.error || "Fetch failed",
    };
  }
  const cleaned = stripHtml(res.text);
  const contentHash = sha256(cleaned.slice(0, 12000));
  const changed = contentHash !== (prevState?.content_hash || null);
  return {
    id: source.id,
    name: source.name,
    category: source.category,
    type: source.type,
    status: changed ? "updated" : "unchanged",
    content_hash: contentHash,
    url: source.url,
    docs_url: source.docs_url,
    text_excerpt: cleaned.slice(0, 3500),
  };
}

async function checkOwnRepoHealth(ownerRepo) {
  const [repoRes, issuesRes, viewsRes, clonesRes, referrersRes] = await Promise.all([
    fetchGithubJson(`/repos/${ownerRepo}`),
    fetchGithubJson(`/repos/${ownerRepo}/issues?state=open&per_page=10`),
    fetchGithubJson(`/repos/${ownerRepo}/traffic/views`),
    fetchGithubJson(`/repos/${ownerRepo}/traffic/clones`),
    fetchGithubJson(`/repos/${ownerRepo}/traffic/popular/referrers`),
  ]);
  if (!repoRes.ok) {
    return { exists: false, http_status: repoRes.status };
  }
  const repo = repoRes.data;
  const issues = issuesRes.ok
    ? issuesRes.data
        .filter((i) => !i.pull_request)
        .map((i) => ({
          number: i.number,
          author: i.user?.login || "unknown",
          created_at: i.created_at,
          url: i.html_url,
          untrusted_title: String(i.title || "").slice(0, 160),
          untrusted_body_excerpt: String(i.body || "").slice(0, 600),
        }))
    : [];

  return {
    exists: true,
    stars: repo.stargazers_count ?? 0,
    forks: repo.forks_count ?? 0,
    open_issues_count: repo.open_issues_count ?? 0,
    topics: Array.isArray(repo.topics) ? repo.topics : [],
    has_pages: Boolean(repo.has_pages),
    views_14d: viewsRes.ok ? (viewsRes.data.count ?? 0) : null,
    unique_visitors_14d: viewsRes.ok ? (viewsRes.data.uniques ?? 0) : null,
    clones_14d: clonesRes.ok ? (clonesRes.data.count ?? 0) : null,
    unique_cloners_14d: clonesRes.ok ? (clonesRes.data.uniques ?? 0) : null,
    top_referrers: referrersRes.ok && Array.isArray(referrersRes.data)
      ? referrersRes.data.slice(0, 5).map((r) => ({
          referrer: r.referrer,
          count: r.count,
          uniques: r.uniques,
        }))
      : [],
    recent_open_issues: issues,
  };
}

async function main() {
  const sourcesCfg = JSON.parse(fs.readFileSync(SOURCES_PATH, "utf8"));
  const state = fs.existsSync(STATE_PATH)
    ? JSON.parse(fs.readFileSync(STATE_PATH, "utf8"))
    : { sources_state: {} };

  const results = [];
  const batchSize = 5;
  for (let i = 0; i < sourcesCfg.sources.length; i += batchSize) {
    const batch = sourcesCfg.sources.slice(i, i + batchSize);
    const batchResults = await Promise.all(
      batch.map((src) => {
        const prev = state.sources_state?.[src.id];
        return src.type === "github_releases"
          ? checkGithubRepo(src, prev)
          : checkWebOrRss(src, prev);
      })
    );
    results.push(...batchResults);
  }

  const repoSlug = `${state.owner || "mhdoremon"}/${state.project || "ai-truth-timeline"}`;
  const engagement = await checkOwnRepoHealth(repoSlug);

  fs.mkdirSync(OUT_DIR, { recursive: true });
  const payload = {
    fetched_at: new Date().toISOString(),
    total_sources: results.length,
    updated_count: results.filter((r) => r.status === "updated").length,
    error_count: results.filter((r) => r.status === "error").length,
    own_repo_health: engagement,
    results,
  };
  fs.writeFileSync(OUT_PATH, JSON.stringify(payload, null, 2), "utf8");

  console.log(
    `Fetched ${payload.total_sources} sources | updated=${payload.updated_count} | errors=${payload.error_count} | repo_live=${engagement.exists}`
  );
  for (const r of results) {
    console.log(
      ` - [${r.status.toUpperCase()}] ${r.id}: ${r.latest_tag || r.content_hash || r.error || ""}`
    );
  }
}

main();
