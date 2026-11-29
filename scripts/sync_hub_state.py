#!/usr/bin/env python3
"""
Low-WAN, single-shot LAN & Frontier Radar synchronization script for
lluiseriksson/frontier-knowledge-hub.

Design rules:
- Zero polling loops: each endpoint is queried at most once per run.
- Graceful degradation: offline LAN nodes or rate-limited APIs never crash the run.
- Zero secrets printed or written to disk (reads optional ERIKSSON_HUB_TOKEN from env only).
- Pure Python standard library only.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

HUB_ROOT = Path(__file__).resolve().parent.parent
STATE_DIR = HUB_ROOT / "state"
INDEX_PATH = HUB_ROOT / "index" / "lluis_repos_map.json"
SEEN_PATH = STATE_DIR / "seen_items.json"

PC_MAIN_URL = "http://192.168.8.100:8765"
MSI_URL = "http://192.168.8.116:8765"
LENOVO_URL = "http://192.168.8.105:8787"
BRIDGE_TOKEN = os.environ.get("AIRR_BRIDGE_TOKEN", "airr-mito-2026")


def utc_now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def http_get_json(url: str, headers: dict[str, str] | None = None, timeout: float = 4.0) -> tuple[bool, Any]:
    req = urllib.request.Request(url, headers=headers or {}, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return True, json.loads(raw)
    except Exception as exc:
        return False, str(exc)


def http_get_text(url: str, headers: dict[str, str] | None = None, timeout: float = 10.0) -> tuple[bool, str]:
    req = urllib.request.Request(url, headers=headers or {}, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return True, resp.read().decode("utf-8", errors="replace")
    except Exception as exc:
        return False, str(exc)


def run_gh_json(args: list[str], timeout: float = 20.0) -> tuple[bool, Any]:
    try:
        proc = subprocess.run(
            ["gh", *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            check=False,
        )
        if proc.returncode != 0:
            return False, (proc.stderr or proc.stdout).strip()[:400]
        return True, json.loads(proc.stdout)
    except Exception as exc:
        return False, str(exc)


def fetch_lan_state() -> dict[str, Any]:
    bridge_headers = {"X-Bridge-Token": BRIDGE_TOKEN}
    lan: dict[str, Any] = {"checked_utc": utc_now_iso()}

    # 1. PC-man (192.168.8.100:8765) — prefers v2.0 GET /fleet (<3KB) + /insights
    ok_h, h_data = http_get_json(f"{PC_MAIN_URL}/health", timeout=3.0)
    ok_f, f_data = http_get_json(f"{PC_MAIN_URL}/fleet", headers=bridge_headers, timeout=4.0)
    ok_i, i_data = http_get_json(f"{PC_MAIN_URL}/insights?limit=20", headers=bridge_headers, timeout=4.0)
    insights_list: list[dict[str, Any]] = []
    if ok_i:
        raw_items = i_data.get("insights", i_data) if isinstance(i_data, dict) else i_data
        if isinstance(raw_items, list):
            for item in raw_items[-15:]:
                if isinstance(item, dict):
                    insights_list.append({
                        "ts": item.get("at") or item.get("ts") or item.get("timestamp") or "",
                        "node": item.get("node") or item.get("from") or "",
                        "kind": item.get("kind") or "",
                        "topic": item.get("topic") or "",
                        "note": str(item.get("note") or "")[:320],
                    })
    lan["pc_main"] = {
        "online": ok_h,
        "health": h_data if ok_h else {"error": h_data},
        "fleet": f_data if ok_f else {"error": f_data},
        "recent_insights_count": len(insights_list),
        "recent_insights": insights_list,
    }

    # 2. MSI (192.168.8.116:8765)
    ok_mh, mh_data = http_get_json(f"{MSI_URL}/health", timeout=3.0)
    ok_mm, mm_data = http_get_json(f"{MSI_URL}/messages", headers=bridge_headers, timeout=4.0)
    msi_msgs: list[dict[str, Any]] = []
    if ok_mm:
        raw_msgs = mm_data.get("messages", mm_data) if isinstance(mm_data, dict) else mm_data
        if isinstance(raw_msgs, list):
            for msg in raw_msgs[-12:]:
                if isinstance(msg, dict):
                    body = msg.get("body", "")
                    body_str = body if isinstance(body, str) else json.dumps(body, ensure_ascii=False)
                    msi_msgs.append({
                        "ts": msg.get("ts") or msg.get("timestamp") or "",
                        "from": msg.get("from") or "",
                        "type": msg.get("type") or "",
                        "body_preview": body_str[:280],
                    })
    lan["msi"] = {
        "online": ok_mh,
        "health": mh_data if ok_mh else {"error": mh_data},
        "recent_messages_count": len(msi_msgs),
        "recent_messages": msi_msgs,
    }

    # 3. lenovo-ym (192.168.8.105:8787) — health only unless ERIKSSON_HUB_TOKEN is configured
    ok_lh, lh_data = http_get_json(f"{LENOVO_URL}/health", timeout=3.0)
    lenovo_info: dict[str, Any] = {
        "online": ok_lh,
        "health": lh_data if ok_lh else {"error": lh_data},
        "token_configured": bool(os.environ.get("ERIKSSON_HUB_TOKEN")),
        "policy": "STRICT_NON_INTERRUPTION (4D lattice Yang-Mills / THE-ERIKSSON-PROGRAMME)",
    }
    hub_token = os.environ.get("ERIKSSON_HUB_TOKEN")
    if ok_lh and hub_token:
        ok_lb, lb_data = http_get_json(
            f"{LENOVO_URL}/blackboard",
            headers={"Authorization": f"Bearer {hub_token}", "X-Hub-Token": hub_token},
            timeout=4.0,
        )
        lenovo_info["blackboard_ok"] = ok_lb
        if ok_lb and isinstance(lb_data, dict):
            lenovo_info["blackboard_keys"] = list(lb_data.keys())[:20]
    lan["lenovo_ym"] = lenovo_info

    return lan


def classify_repo(name: str, desc: str) -> str:
    text = f"{name} {desc}".lower()
    if any(k in text for k in ("yang-mills", "lattice", "wilson", "qcd", "higgs", "gauge", "mass-gap", "hrpoly")):
        return "lattice_qft_and_yang_mills"
    if any(k in text for k in ("prime", "riemann", "zeta", "dirichlet", "modular", "elliptic", "number", "goldbach", "collatz", "abc")):
        return "analytic_number_theory_and_arithmetic"
    if any(k in text for k in ("circuit", "complexity", "boolean", "sunflower", "catalytic", "fourier", "parity", "lp", "rigidity", "permanent", "sat")):
        return "complexity_combinatorics_and_algorithms"
    if any(k in text for k in ("spectral", "graph", "slepian", "matrix", "riccati", "dpp", "determinantal", "tensor", "operator", "eigen")):
        return "spectral_matrix_and_operator_theory"
    if any(k in text for k in ("knot", "braid", "topology", "manifold", "cohomology", "homotopy", "stoimenow", "murasugi")):
        return "topology_geometry_and_knots"
    if any(k in text for k in ("pde", "navier", "stokes", "fluid", "boltzmann", "wave", "schrodinger", "kinetic", "entropy", "diffusion")):
        return "pde_analysis_and_mathematical_physics"
    return "general_frontier_and_infrastructure"


def refresh_lluis_repos() -> dict[str, Any]:
    ok, repos = run_gh_json([
        "repo", "list", "lluiseriksson",
        "--limit", "300",
        "--json", "name,description,updatedAt,primaryLanguage,stargazerCount,url,isPrivate",
    ], timeout=25.0)
    if not ok or not isinstance(repos, list):
        return {"refreshed": False, "error": repos}

    public_repos = [r for r in repos if not r.get("isPrivate", False)]
    existing_names: set[str] = set()
    if INDEX_PATH.exists():
        try:
            old = json.loads(INDEX_PATH.read_text(encoding="utf-8"))
            if isinstance(old, dict):
                for bucket in old.get("domains", {}).values():
                    if isinstance(bucket, list):
                        for entry in bucket:
                            if isinstance(entry, dict) and entry.get("name"):
                                existing_names.add(entry["name"])
                            elif isinstance(entry, str):
                                existing_names.add(entry)
                for entry in old.get("repos", []):
                    if isinstance(entry, dict) and entry.get("name"):
                        existing_names.add(entry["name"])
        except Exception:
            pass

    domains: dict[str, list[dict[str, Any]]] = {}
    new_repos: list[dict[str, Any]] = []
    for r in sorted(public_repos, key=lambda x: x.get("updatedAt", ""), reverse=True):
        name = r.get("name", "")
        desc = r.get("description") or ""
        lang = (r.get("primaryLanguage") or {}).get("name") or ""
        dom = classify_repo(name, desc)
        entry = {
            "name": name,
            "description": desc,
            "updatedAt": r.get("updatedAt", ""),
            "language": lang,
            "stars": r.get("stargazerCount", 0),
            "url": r.get("url", f"https://github.com/lluiseriksson/{name}"),
            "domain": dom,
        }
        domains.setdefault(dom, []).append(entry)
        if existing_names and name not in existing_names:
            new_repos.append(entry)

    payload = {
        "schema_version": "1.1.0",
        "owner": "lluiseriksson",
        "updated_utc": utc_now_iso(),
        "total_public_repos": len(public_repos),
        "domain_counts": {k: len(v) for k, v in sorted(domains.items())},
        "domains": domains,
    }
    INDEX_PATH.parent.mkdir(parents=True, exist_ok=True)
    INDEX_PATH.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return {
        "refreshed": True,
        "total_public_repos": len(public_repos),
        "new_repos_detected": new_repos,
        "domain_counts": payload["domain_counts"],
    }


def load_seen() -> dict[str, list[str]]:
    if SEEN_PATH.exists():
        try:
            data = json.loads(SEEN_PATH.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return {
                    "arxiv_ids": list(data.get("arxiv_ids", [])),
                    "github_repos": list(data.get("github_repos", [])),
                    "openai_math_shas": list(data.get("openai_math_shas", [])),
                }
        except Exception:
            pass
    return {"arxiv_ids": [], "github_repos": [], "openai_math_shas": []}


def scan_frontier_candidates(seen: dict[str, list[str]]) -> dict[str, Any]:
    out: dict[str, Any] = {"scanned_utc": utc_now_iso()}

    # 1. openai/math latest commits (tiny JSON)
    ok_oai, oai_commits = run_gh_json(["api", "repos/openai/math/commits?per_page=8"])
    if ok_oai and isinstance(oai_commits, list):
        commits_summary = []
        for c in oai_commits:
            sha = (c.get("sha") or "")[:10]
            msg = ((c.get("commit") or {}).get("message") or "").splitlines()[0][:140]
            date = ((c.get("commit") or {}).get("author") or {}).get("date") or ""
            commits_summary.append({
                "sha": sha,
                "date": date,
                "message": msg,
                "is_new": sha not in seen["openai_math_shas"],
            })
        out["openai_math_commits"] = commits_summary
    else:
        out["openai_math_commits_error"] = oai_commits

    # 2. Fresh Lean 4 / frontier math GitHub repos (last 14 days, >= 3 stars)
    since_date = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=14)).strftime("%Y-%m-%d")
    q = urllib.parse.quote(f"lean4 OR \"circuit lower bound\" OR \"catalytic\" OR \"sunflower\" pushed:>={since_date} stars:>=3")
    ok_gh, gh_res = run_gh_json(["api", f"search/repositories?q={q}&sort=updated&order=desc&per_page=10"])
    if ok_gh and isinstance(gh_res, dict):
        items = []
        for repo in gh_res.get("items", []):
            full_name = repo.get("full_name", "")
            if full_name.lower().startswith("lluiseriksson/"):
                continue
            items.append({
                "full_name": full_name,
                "stars": repo.get("stargazers_count", 0),
                "pushed_at": repo.get("pushed_at", ""),
                "language": repo.get("language") or "",
                "description": (repo.get("description") or "")[:180],
                "url": repo.get("html_url", ""),
                "is_new": full_name not in seen["github_repos"],
            })
        out["github_frontier_repos"] = items
    else:
        out["github_frontier_repos_error"] = gh_res

    # 3. Fast arXiv RSS first (<1s on Mon-Fri), polite Atom API fallback on weekends
    papers: list[dict[str, Any]] = []
    rss_url = "https://rss.arxiv.org/rss/cs.CC+math.CO+math.SP+math.NT"
    ok_rss, rss_xml = http_get_text(
        rss_url,
        headers={"User-Agent": "frontier-knowledge-hub/1.0 (mailto:editor@airr.science)"},
        timeout=10.0,
    )
    if ok_rss:
        try:
            rroot = ET.fromstring(rss_xml)
            for item in rroot.findall("./channel/item")[:14]:
                link = (item.findtext("link") or "").strip()
                arxiv_id = link.rsplit("/", 1)[-1]
                title = " ".join((item.findtext("title") or "").split())
                desc = " ".join((item.findtext("description") or "").split())
                pub = (item.findtext("pubDate") or "").strip()
                cats = [c.text.strip() for c in item.findall("category") if c.text]
                papers.append({
                    "id": arxiv_id,
                    "published": pub,
                    "categories": cats[:4],
                    "title": title[:180],
                    "abstract_preview": desc[:260],
                    "url": link,
                    "is_new": arxiv_id not in seen["arxiv_ids"],
                })
        except Exception as exc:
            out["arxiv_rss_parse_error"] = str(exc)

    if not papers:
        arxiv_query = urllib.parse.quote("cat:cs.CC OR cat:math.CO OR cat:math.SP")
        arxiv_url = (
            f"https://export.arxiv.org/api/query?search_query={arxiv_query}"
            "&sortBy=submittedDate&sortOrder=descending&max_results=10"
        )
        ok_ax, ax_xml = http_get_text(
            arxiv_url,
            headers={"User-Agent": "frontier-knowledge-hub/1.0 (mailto:editor@airr.science)"},
            timeout=25.0,
        )
        if ok_ax:
            try:
                root = ET.fromstring(ax_xml)
                ns = {"atom": "http://www.w3.org/2005/Atom"}
                for entry in root.findall("atom:entry", ns):
                    raw_id = (entry.findtext("atom:id", default="", namespaces=ns) or "").strip()
                    arxiv_id = raw_id.rsplit("/", 1)[-1]
                    title = " ".join((entry.findtext("atom:title", default="", namespaces=ns) or "").split())
                    published = (entry.findtext("atom:published", default="", namespaces=ns) or "").strip()
                    summary = " ".join((entry.findtext("atom:summary", default="", namespaces=ns) or "").split())
                    cats = [c.attrib.get("term", "") for c in entry.findall("atom:category", ns)]
                    papers.append({
                        "id": arxiv_id,
                        "published": published,
                        "categories": cats[:4],
                        "title": title[:180],
                        "abstract_preview": summary[:260],
                        "url": raw_id,
                        "is_new": arxiv_id not in seen["arxiv_ids"],
                    })
            except Exception as exc:
                out["arxiv_parse_error"] = str(exc)
        else:
            out["arxiv_error"] = ax_xml

    if papers:
        out["arxiv_recent"] = papers

    return out


def render_markdown(briefing: dict[str, Any]) -> str:
    lines: list[str] = [
        "# Frontier Knowledge Hub — Latest Automated Briefing",
        "",
        f"- **Generated (UTC):** `{briefing['generated_utc']}`",
        "",
        "## 1. Live 3-Node LAN Status",
        "",
    ]
    lan = briefing.get("lan", {})
    pc = lan.get("pc_main", {})
    msi = lan.get("msi", {})
    lenovo = lan.get("lenovo_ym", {})
    lines.append(f"- **PC-man (`192.168.8.100:8765`)**: `{'ONLINE' if pc.get('online') else 'OFFLINE'}` — {pc.get('recent_insights_count', 0)} recent insights")
    lines.append(f"- **MSI (`192.168.8.116:8765`)**: `{'ONLINE' if msi.get('online') else 'OFFLINE'}` — {msi.get('recent_messages_count', 0)} recent messages")
    lines.append(f"- **lenovo-ym (`192.168.8.105:8787`)**: `{'ONLINE' if lenovo.get('online') else 'OFFLINE'}` — policy: `{lenovo.get('policy', '')}`")
    lines.append("")

    if pc.get("recent_insights"):
        lines.append("### Recent PC-man Shared Blackboard Insights (Anti-Overlap Check)")
        for ins in pc["recent_insights"][-8:]:
            lines.append(f"- `[{ins['ts']}]` **{ins['node']}** (`{ins['kind']}` / `{ins['topic']}`): {ins['note']}")
        lines.append("")

    if msi.get("recent_messages"):
        lines.append("### Recent MSI Bridge Messages")
        for msg in msi["recent_messages"][-6:]:
            lines.append(f"- `[{msg['ts']}]` **{msg['from']}** (`{msg['type']}`): {msg['body_preview']}")
        lines.append("")

    repo_sync = briefing.get("repo_sync")
    if repo_sync:
        lines.append("## 2. `lluiseriksson` GitHub Repository Index")
        if repo_sync.get("refreshed"):
            lines.append(f"- Total public repos indexed: **{repo_sync['total_public_repos']}**")
            new_r = repo_sync.get("new_repos_detected", [])
            lines.append(f"- Newly detected repos: **{len(new_r)}**")
            for r in new_r[:10]:
                lines.append(f"  - `{r['name']}` ({r['domain']}): {r['description']}")
        else:
            lines.append(f"- Refresh error: `{repo_sync.get('error')}`")
        lines.append("")

    frontier = briefing.get("frontier_scan")
    if frontier:
        lines.append("## 3. Frontier Radar Candidates")
        if frontier.get("openai_math_commits"):
            lines.append("### `openai/math` Recent Commits")
            for c in frontier["openai_math_commits"][:6]:
                tag = "NEW" if c["is_new"] else "seen"
                lines.append(f"- `[{tag}]` `{c['sha']}` ({c['date']}): {c['message']}")
            lines.append("")
        if frontier.get("github_frontier_repos"):
            lines.append("### Fresh GitHub Frontier Repos")
            for r in frontier["github_frontier_repos"][:8]:
                tag = "NEW" if r["is_new"] else "seen"
                lines.append(f"- `[{tag}]` **{r['full_name']}** ({r['stars']}★, `{r['language']}`): {r['description']} — {r['url']}")
            lines.append("")
        if frontier.get("arxiv_recent"):
            lines.append("### Recent arXiv (`cs.CC`, `math.CO`, `math.SP`)")
            for p in frontier["arxiv_recent"][:10]:
                tag = "NEW" if p["is_new"] else "seen"
                lines.append(f"- `[{tag}]` `{p['id']}` ({', '.join(p['categories'])}): **{p['title']}** — {p['url']}")
            lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Low-WAN LAN & frontier sync for frontier-knowledge-hub")
    parser.add_argument("--refresh-repos", action="store_true", help="Refresh index/lluis_repos_map.json via gh CLI")
    parser.add_argument("--scan-frontier", action="store_true", help="Scan openai/math, GitHub frontier repos, and recent arXiv")
    parser.add_argument("--mark-seen", action="store_true", help="Record scanned candidates in state/seen_items.json")
    args = parser.parse_args()

    STATE_DIR.mkdir(parents=True, exist_ok=True)
    seen = load_seen()

    briefing: dict[str, Any] = {
        "schema_version": "1.0.0",
        "generated_utc": utc_now_iso(),
        "lan": fetch_lan_state(),
    }

    if args.refresh_repos:
        briefing["repo_sync"] = refresh_lluis_repos()

    if args.scan_frontier:
        scan = scan_frontier_candidates(seen)
        briefing["frontier_scan"] = scan
        if args.mark_seen:
            for c in scan.get("openai_math_commits", []):
                if c["sha"] not in seen["openai_math_shas"]:
                    seen["openai_math_shas"].append(c["sha"])
            for r in scan.get("github_frontier_repos", []):
                if r["full_name"] not in seen["github_repos"]:
                    seen["github_repos"].append(r["full_name"])
            for p in scan.get("arxiv_recent", []):
                if p["id"] not in seen["arxiv_ids"]:
                    seen["arxiv_ids"].append(p["id"])
            # Cap history sizes so seen_items.json stays tiny
            seen["openai_math_shas"] = seen["openai_math_shas"][-200:]
            seen["github_repos"] = seen["github_repos"][-400:]
            seen["arxiv_ids"] = seen["arxiv_ids"][-400:]
            SEEN_PATH.write_text(json.dumps(seen, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    (STATE_DIR / "latest_briefing.json").write_text(
        json.dumps(briefing, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (STATE_DIR / "LATEST_BRIEFING.md").write_text(render_markdown(briefing), encoding="utf-8")

    # Compact stdout summary
    summary = {
        "generated_utc": briefing["generated_utc"],
        "pc_main_online": briefing["lan"]["pc_main"]["online"],
        "pc_main_insights": briefing["lan"]["pc_main"]["recent_insights_count"],
        "msi_online": briefing["lan"]["msi"]["online"],
        "msi_messages": briefing["lan"]["msi"]["recent_messages_count"],
        "lenovo_online": briefing["lan"]["lenovo_ym"]["online"],
        "repos_total": (briefing.get("repo_sync") or {}).get("total_public_repos"),
        "new_repos": len((briefing.get("repo_sync") or {}).get("new_repos_detected", [])),
        "new_openai_commits": sum(1 for c in (briefing.get("frontier_scan") or {}).get("openai_math_commits", []) if c.get("is_new")),
        "new_github_repos": sum(1 for r in (briefing.get("frontier_scan") or {}).get("github_frontier_repos", []) if r.get("is_new")),
        "new_arxiv_papers": sum(1 for p in (briefing.get("frontier_scan") or {}).get("arxiv_recent", []) if p.get("is_new")),
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
