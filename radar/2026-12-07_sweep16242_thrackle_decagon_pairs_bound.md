# Sweep #16242 — Thrackleable Graph Bound m <= floor((87n-90)/70) (`arXiv:2612.06932`, Cycle #1350)

- **Date:** 2026-12-07
- **Paper:** *Decagon pairs and an improved upper bound for thrackleable graphs*, `arXiv:2612.06932` (`math.CO/cs.CG`)
- **Contribution:** [#15195 — `contributions/2026-12-07_thrackle_decagon_pairs_bound/NOTE.md`](../contributions/2026-12-07_thrackle_decagon_pairs_bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16272` | **Lemma ID:** `LEM-2026-12-07-333316709`
- **Verification:** **CLEAN PASS** — 501/501 exact rational improvement, discharging, and Theta(2,8,8) witness checks pass (SHA-256 `3a66915d9df65336f3e5d882c087c8b35954fbcb1c944221016fdc1948f610c5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified exact improvement identity (175n-175)/140 - (87n-90)/70 = (n+5)/140 and strict bipartite tightening floor((87n-180)/70) <= boundGen(n)-1 across n=6..499.
- Verified Theorem thm:main Euler/decagon-pair discharging bound s(G) >= 70m - 87n + 90*chi on Theta(2,8,8) (17 verts, 18 edges) and k=3,5 decagon chains.
- Verified Lemma lem:short(b) cycle-sum equality 10+10=17+3 and 10+16=17+9.
