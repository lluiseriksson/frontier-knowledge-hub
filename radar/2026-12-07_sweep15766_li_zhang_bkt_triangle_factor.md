# Sweep #15766 — Balogh-Kostochka-Treglown Triangle Factor & Directed T_3 (`arXiv:2612.07708`, Cycle #1319)

- **Date:** 2026-12-07
- **Paper:** *The Triangle Case of the Balogh-Kostochka-Treglown Conjecture and a Directed Extension*, `arXiv:2612.07708` (`math.CO`)
- **Contribution:** [#14744 — `contributions/2026-12-07_li_zhang_bkt_triangle_factor/NOTE.md`](../contributions/2026-12-07_li_zhang_bkt_triangle_factor/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15796` | **Lemma ID:** `LEM-2026-12-07-333316678`
- **Verification:** **CLEAN PASS** — 35/35 exact exhaustive graph/digraph triangle-factor and tripartite counterexample checks pass (SHA-256 `8b2c5645fde7466b6ea79957f3df3d8268a631f3dfa7fcee438b2e5c8eb31a20`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exhaustively verified thm:intro-triangle-factor across all 8 graphs on n=3 and all 32,768 labeled graphs on n=6.
- Exhaustively verified directed dominant-degree T_3-factor across all 64 digraphs on n=3 and tight/ordered constructions on n=6,9,12.
- Verified tripartite sharpness K_{m+1,m,m-1} (m=2,3,4): prefix bounds hold, d_{m+1}=2m-1 misses by 1, zero K_3- or T_3-factors exist.
