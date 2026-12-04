#!/usr/bin/env python3
"""
Autonomous 24/7 arXiv Firehose Sieve & Multi-Node Record-Breaker Router.

Eliminates manual link curation by sweeping daily new submissions across 24 arXiv
categories, instantaneously rejecting surveys / heuristic ML bloat / non-novel noise,
deduplicating against the frontier-knowledge-hub repository (OV=0 gate), scoring
breakthrough / record-breaking / exact-certificate potential, probing TeX source
density on top hits, and routing top targets to specialized lab nodes:
  - lenovo-ym           (Yang-Mills, lattice gauge, mass gap, generalized symmetries)
  - pc-main             (Erdos problems, Ramsey/Turan/additive comb, hypercubes, Kakeya)
  - airr-mito           (Mitochondrial bioenergetics, OXPHOS, ATP synthase, bio-quantum)
  - msi-knowledge-scout (Formalizable NT/sieves, YBE/tensor cats, algebraic comb, cs.CC, quant-ph)
"""

from __future__ import annotations

import argparse
import gzip
import io
import json
import re
import tarfile
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

HUB = Path(__file__).resolve().parent.parent
SCRATCH_ROOT = HUB.parent
PAPERS_DIR = SCRATCH_ROOT / "papers"
QUEUE_PATH = HUB / "dispatch" / "arxiv_priority_queue.json"
SIEVE_STATE_PATH = SCRATCH_ROOT / "arxiv_sieve_state.json"

CATEGORIES = [
    # Pure & Computational Mathematics
    "math.CO", "math.NT", "math.GR", "math.AG", "math.QA", "math.GT",
    "math.FA", "math.OA", "math.RT", "math.LO", "math.PR", "math.OC",
    # Theoretical Computer Science & Discrete Math
    "cs.CC", "cs.DS", "cs.DM", "cs.LO", "cs.IT", "cs.CG",
    # Theoretical / Mathematical / Quantum / Bio Physics
    "hep-th", "hep-lat", "math-ph", "quant-ph", "cond-mat.stat-mech", "q-bio.BM",
]

HARD_REJECT_PATTERNS = [
    r"\b(?:a\s+)?survey\b",
    r"\breview\s+article\b",
    r"\blecture\s+notes\b",
    r"\bcourse\s+notes\b",
    r"\bconference\s+proceedings\b",
    r"\bbook\s+chapter\b",
    r"\b(?:preface|editorial|obituary|erratum|corrigendum)\b",
    r"\b(?:withdrawn|retracted)\b",
    r"\b(?:large language model|llm|gpt-\d|chatgpt|fine-tuning|prompt engineering)\b",
    r"\b(?:yolo|image segmentation|sentiment analysis|benchmark dataset|ablation study)\b",
    r"\b(?:clinical trial|patient cohort|cross-sectional study|questionnaire)\b",
]
HARD_REJECT_RE = re.compile("|".join(HARD_REJECT_PATTERNS), re.I)

OVERRIDE_KEEP_RE = re.compile(
    r"\b(?:formal\s+verification|lean\s*4|isabelle|coq|counterexample|disprov|exact\s+bound|lower\s+bound|spectral\s+gap)\b",
    re.I,
)

# (weight, label, pattern)
SIGNAL_RULES: list[tuple[int, str, str]] = [
    (40, "RECORD_BREAKER", r"\b(?:world\s+record|new\s+(?:record|bound|threshold)|break(?:s|ing)?\s+(?:the|a)|improves?\s+(?:on|upon)|tight(?:er|en|ens)?|sharp(?:est)?|optimal\s+bound|unconditional|first\s+explicit)\b"),
    (35, "CONJECTURE_OR_DISPROOF", r"\b(?:conjecture|open\s+problem|problem\s+\d+|counterexample|disprov(?:e|es|en)|resolv(?:e|es|ed)|settl(?:e|es|ed)|complete\s+classification)\b"),
    (30, "FORMAL_OR_EXACT_CERT", r"\b(?:lean\s*4|lean4|isabelle|coq|formaliz(?:e|ed|ation)|certificate|exhaustive|zero-float|exact\s+(?:formula|value|threshold|enumeration))\b"),
    (25, "CORE_ALGEBRA_NT_YBE", r"\b(?:yang-baxter|reflection\s+equation|tensor\s+categor|quiver|modular\s+form|shimura|goldbach|sieve|thue-morse|toeplitz|hypergraph|planted\s+matching|ramsey|stirling|chromatic|graph\s+homomorphism)\b"),
    (20, "EXPLICIT_QUANTITATIVE", r"(?:\b\d+\.\d{2,}\b|\b1\+\s*\d+\.\d+|\b\d+\s*/\s*\d+\b|\b2\^\d+\b|\\frac\{)"),
    (15, "SPECTRAL_QUANTUM_GAUGE", r"\b(?:spectral\s+gap|eigenvalue|hamiltonian|kitaev|chiral\s+edge|spin\s+liquid|non-invertible|one-form\s+symmetry|generalized\s+symmetr|tqft)\b"),
]
COMPILED_SIGNALS = [(w, lbl, re.compile(pat, re.I)) for w, lbl, pat in SIGNAL_RULES]

ROUTE_PATTERNS = {
    "lenovo-ym": re.compile(r"\b(?:yang-mills|yang\s+mills|lattice\s+gauge|mass\s+gap|wilson\s+loop|confinement|holographic\s+qcd|su\(\d+\)|non-invertible\s+symmetr|generalized\s+symmetr|one-form\s+symmetr|schwinger-dyson|balaban)\b", re.I),
    "pc-main": re.compile(r"\b(?:erd[oő]s|hypercube|sumset|additive\s+combinator|kakeya|sidon\s+set|ramsey\s+number|tur[aá]n|discrete\s+geometry|unit\s+distance|szemer[eé]di)\b", re.I),
    "airr-mito": re.compile(r"\b(?:mitochondri|oxphos|oxidative\s+phosphorylation|atp\s+synthase|cristae|respiratory\s+chain|cytochrome|proton\s+motive)\b", re.I),
}


def load_known_arxiv_ids() -> set[str]:
    """Scan radar, contributions, ledger, and agent_opportunities.json for O(1) OV=0 filtering."""
    id_re = re.compile(r"\b\d{4}\.\d{4,5}\b")
    known: set[str] = set()
    for folder in ("radar", "contributions", "ledger"):
        base = HUB / folder
        if not base.exists():
            continue
        for p in base.rglob("*"):
            if p.is_file() and p.suffix.lower() in {".md", ".json", ".py", ".lean", ".txt"}:
                try:
                    known.update(id_re.findall(p.read_text(encoding="utf-8", errors="ignore")))
                except OSError:
                    continue
    for extra in (HUB / "README.md", HUB / "dispatch" / "agent_opportunities.json"):
        if extra.exists():
            known.update(id_re.findall(extra.read_text(encoding="utf-8", errors="ignore")))
    return known


def fetch_rss_or_new(cat: str, limit: int = 80) -> list[dict[str, str]]:
    """Fetch recent daily entries via arXiv /list/<cat>/new (falls back to Export API)."""
    headers = {"User-Agent": "MSI-Autonomous-Sieve/2.0 (mailto:editor@airr.science)"}
    url = f"https://arxiv.org/list/{cat}/new?show={limit}"
    entries: list[dict[str, str]] = []
    try:
        html = urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=20).read().decode("utf-8", "replace")
        blocks = re.split(r"<dt>\s*", html)
        for blk in blocks[1:]:
            m_id = re.search(r'/abs/(\d{4}\.\d{4,5})', blk)
            if not m_id:
                continue
            aid = m_id.group(1)
            m_title = re.search(r"<div class=['\"]list-title mathjax['\"]>\s*<span class=['\"]descriptor['\"]>Title:</span>\s*(.*?)\s*</div>", blk, re.S)
            m_abs = re.search(r"<p class=['\"]mathjax['\"]>\s*(.*?)\s*</p>", blk, re.S)
            title = " ".join(re.sub(r"<[^>]+>", " ", m_title.group(1)).split()) if m_title else ""
            abstract = " ".join(re.sub(r"<[^>]+>", " ", m_abs.group(1)).split()) if m_abs else ""
            if title:
                entries.append({"id": aid, "cat": cat, "title": title, "abstract": abstract})
    except Exception:
        pass

    if entries:
        return entries

    # Export API fallback for reliability
    api_url = f"https://export.arxiv.org/api/query?search_query=cat:{cat}&sortBy=submittedDate&sortOrder=descending&max_results=30"
    try:
        xml_data = urllib.request.urlopen(urllib.request.Request(api_url, headers=headers), timeout=20).read()
        root = ET.fromstring(xml_data)
        ns = {"a": "http://www.w3.org/2005/Atom"}
        for e in root.findall("a:entry", ns):
            eid = (e.find("a:id", ns).text or "").split("/abs/")[-1]
            aid = re.sub(r"v\d+$", "", eid)
            title = " ".join((e.find("a:title", ns).text or "").split())
            abstract = " ".join((e.find("a:summary", ns).text or "").split())
            entries.append({"id": aid, "cat": cat, "title": title, "abstract": abstract})
    except Exception:
        pass
    return entries


def triage_entry(entry: dict[str, str]) -> dict:
    """Instant triage: returns decision, score, route_node, and matched signal labels."""
    text = f"{entry['title']} \n {entry['abstract']}"
    if HARD_REJECT_RE.search(text) and not OVERRIDE_KEEP_RE.search(text):
        return {
            "id": entry["id"],
            "cat": entry["cat"],
            "title": entry["title"],
            "decision": "REJECT",
            "score": -999,
            "route_node": "none",
            "signals": ["NOISE_OR_SURVEY_FILTER"],
            "url": f"https://arxiv.org/abs/{entry['id']}",
        }

    score = 0
    signals: list[str] = []
    for weight, lbl, regex in COMPILED_SIGNALS:
        hits = len(regex.findall(text))
        if hits:
            score += weight + min(hits - 1, 2) * 5
            signals.append(lbl)

    # Penalty for empty abstract or pure short workshop note
    if len(entry["abstract"]) < 120:
        score -= 20

    route_node = "msi-knowledge-scout"
    for node, rpat in ROUTE_PATTERNS.items():
        if rpat.search(text):
            route_node = node
            break

    decision = "ACCEPT" if score >= 35 else "DROP_LOW_SIGNAL"
    tier = "S" if score >= 80 else ("A" if score >= 55 else ("B" if score >= 35 else "LOW"))
    return {
        "id": entry["id"],
        "cat": entry["cat"],
        "title": entry["title"],
        "abstract_snippet": entry["abstract"][:320],
        "decision": decision,
        "tier": tier,
        "score": score,
        "route_node": route_node,
        "signals": signals,
        "url": f"https://arxiv.org/abs/{entry['id']}",
    }


def probe_tex_source(aid: str) -> dict:
    """Download arXiv TeX source for top hits and measure theorem/conjecture density."""
    PAPERS_DIR.mkdir(parents=True, exist_ok=True)
    slug = aid.replace(".", "_")
    out_dir = PAPERS_DIR / slug
    out_dir.mkdir(parents=True, exist_ok=True)

    tex_files = list(out_dir.glob("*.tex"))
    if not tex_files:
        url = f"https://arxiv.org/e-print/{aid}"
        headers = {"User-Agent": "MSI-Autonomous-Sieve/2.0"}
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=25).read()
            try:
                with tarfile.open(fileobj=io.BytesIO(data), mode="r:*") as tf:
                    for m in tf.getmembers():
                        if m.isfile() and m.name.endswith(".tex"):
                            bn = Path(m.name).name
                            fobj = tf.extractfile(m)
                            if fobj is not None:
                                (out_dir / bn).write_bytes(fobj.read())
            except Exception:
                try:
                    raw = gzip.decompress(data)
                except Exception:
                    raw = data
                if b"\\documentclass" in raw or b"\\begin{document}" in raw:
                    (out_dir / "main.tex").write_bytes(raw)
        except Exception as exc:
            return {"tex_cached": False, "error": str(exc)}
        tex_files = list(out_dir.glob("*.tex"))

    thm_cnt = 0
    conj_cnt = 0
    lines_cnt = 0
    for p in tex_files:
        txt = p.read_text(encoding="utf-8", errors="ignore")
        lines_cnt += txt.count("\n")
        thm_cnt += len(re.findall(r"\\begin\{(?:theorem|lemma|proposition|corollary)\}", txt))
        conj_cnt += len(re.findall(r"\\begin\{conjecture\}", txt))
    return {
        "tex_cached": bool(tex_files),
        "tex_files": [p.name for p in sorted(tex_files)][:6],
        "tex_lines": lines_cnt,
        "theorems_declared": thm_cnt,
        "conjectures_declared": conj_cnt,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Autonomous 24/7 arXiv Firehose Sieve & Multi-Node Router")
    parser.add_argument("--probe-top", type=int, default=12, help="Download & audit TeX density for top N accepted candidates")
    parser.add_argument("--max-per-cat", type=int, default=60, help="Entries to inspect per category feed")
    parser.add_argument("--cats", nargs="*", default=None, help="Optional category subset")
    args = parser.parse_args()

    t0 = time.perf_counter_ns()
    known_ids = load_known_arxiv_ids()
    cats = args.cats if args.cats else CATEGORIES

    raw_by_id: dict[str, dict[str, str]] = {}
    for cat in cats:
        for ent in fetch_rss_or_new(cat, limit=args.max_per_cat):
            aid = ent["id"]
            if aid in known_ids or aid in raw_by_id:
                continue
            raw_by_id[aid] = ent
        time.sleep(0.15)  # Polite rate spacing

    triaged = [triage_entry(ent) for ent in raw_by_id.values()]
    rejected = [x for x in triaged if x["decision"] == "REJECT"]
    dropped_low = [x for x in triaged if x["decision"] == "DROP_LOW_SIGNAL"]
    accepted = sorted([x for x in triaged if x["decision"] == "ACCEPT"], key=lambda x: (-x["score"], x["id"]))

    # TeX source probe on top accepted candidates
    for item in accepted[: args.probe_top]:
        probe = probe_tex_source(item["id"])
        item["tex_probe"] = probe
        if probe.get("theorems_declared", 0) >= 8:
            item["score"] += 15
        if probe.get("conjectures_declared", 0) >= 1:
            item["score"] += 10
        item["tier"] = "S" if item["score"] >= 80 else ("A" if item["score"] >= 55 else "B")

    accepted.sort(key=lambda x: (-x["score"], x["id"]))

    by_node: dict[str, list[dict]] = {
        "msi-knowledge-scout": [],
        "lenovo-ym": [],
        "pc-main": [],
        "airr-mito": [],
    }
    for item in accepted:
        by_node.setdefault(item["route_node"], []).append(item)

    elapsed_ms = (time.perf_counter_ns() - t0) // 1_000_000
    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    payload = {
        "generated_utc": now_utc,
        "elapsed_ms": elapsed_ms,
        "categories_swept": len(cats),
        "known_hub_ids": len(known_ids),
        "ov0_scanned": len(raw_by_id),
        "rejected_noise": len(rejected),
        "dropped_low_signal": len(dropped_low),
        "accepted_count": len(accepted),
        "routing_summary": {k: len(v) for k, v in by_node.items()},
        "per_node_top": {k: v[:10] for k, v in by_node.items()},
        "top_queue": accepted[:35],
    }
    QUEUE_PATH.parent.mkdir(parents=True, exist_ok=True)
    QUEUE_PATH.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    state_summary = {
        "last_sweep_utc": now_utc,
        "ov0_scanned": len(raw_by_id),
        "rejected_noise": len(rejected),
        "dropped_low_signal": len(dropped_low),
        "accepted_count": len(accepted),
        "top_by_node": {k: [x["id"] for x in v[:5]] for k, v in by_node.items()},
    }
    SIEVE_STATE_PATH.write_text(json.dumps(state_summary, indent=2) + "\n", encoding="utf-8")

    print(
        f"SIEVE DONE ({elapsed_ms} ms): swept={len(cats)} cats, ov0={len(raw_by_id)}, "
        f"rejected={len(rejected)}, dropped_low={len(dropped_low)}, accepted={len(accepted)}"
    )
    print(f"ROUTING: {payload['routing_summary']}")
    for item in accepted[:12]:
        tp = item.get("tex_probe", {})
        thm_info = f" thm={tp.get('theorems_declared', '?')}" if tp else ""
        print(f"  [{item['tier']} {item['score']:3d}] {item['id']} [{item['cat']}] -> {item['route_node']}{thm_info} | {item['title'][:85]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
