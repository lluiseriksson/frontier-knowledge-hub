# Sweep #19285 — Dual-Server vs 2-Domination Tightness, Bipartite Extremals & Harmonic Degree Bound (`arXiv:2612.10822`, Cycle #1723)

- **Date:** 2026-12-08
- **Paper:** *Dual-Server Domination in Graphs: Complexity and Connections with 2-Domination*, `arXiv:2612.10822` (`Graph Theory, Domination Parameters & Computational Complexity (cs.DM, cs.CC, math.CO)`)
- **Contribution:** [#17894 — `contributions/2026-12-08_dual_server_domination_graphs/NOTE.md`](../contributions/2026-12-08_dual_server_domination_graphs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19315` | **Lemma ID:** `LEM-2026-12-08-333317082`
- **Verification:** **CLEAN PASS** — python -W error verify_dual_server_domination_graphs.py -> CHECKS=13/13, OVERALL: ALL PASS; lean -DwarningAsError=true DualServerDominationGraphs.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `db3f20f68019f693cd72702dee96468d84e9e06010dd2363a23f5a9b7ac8c6f6`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact brute-force gamma_2 vs gamma_ds verification: tightness gamma_2 == gamma_ds on P_6 (4), K_4 (2), and chordal bipartite K_{3,3} (3), contrasted with sharp forbidden-subgraph separations gamma_2 = 3 < 4 = gamma_ds on 3-sun S_3 and C_6
Exact verification of infinite bipartite gap family B_{3,t} (t=1,2,3) proving gamma_2 = 3 while gamma_ds = 3 + t grows unboundedly, alongside exact rational harmonic degree bound gamma_ds <= 2n(1 + H_{delta+1})/(delta+1)
Formalized pigeonhole 2 <= d1 or 2 <= d2 on 3-element bipartitions, 2 <= |D1| + |D2| domination transfer, B_{3,t} gap monotonicity, and degree denominator bounds across 20 Lean 4.36.0 theorems
