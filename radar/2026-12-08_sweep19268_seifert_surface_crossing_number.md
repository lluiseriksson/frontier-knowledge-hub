# Sweep #19268 — Smooth 4-Genus, Jones Degree & Alternating Crossing Bounds for Seifert Surfaces (`arXiv:2612.10656`, Cycle #1706)

- **Date:** 2026-12-08
- **Paper:** *On minimal projections of Seifert surfaces*, `arXiv:2612.10656` (`Low-Dimensional Topology & Knot Theory (math.GT)`)
- **Contribution:** [#17877 — `contributions/2026-12-08_seifert_surface_crossing_number/NOTE.md`](../contributions/2026-12-08_seifert_surface_crossing_number/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19298` | **Lemma ID:** `LEM-2026-12-08-333317065`
- **Verification:** **CLEAN PASS** — python -W error verify_seifert_surface_crossing_number.py -> CHECKS=53/53, OVERALL: ALL PASS; lean -DwarningAsError=true SeifertSurfaceCrossingNumber.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `ad7f009e35b8ee8ad4f537608182117af7b357858b545ac2be25bf2af0ff3b0c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Laurent-polynomial Jones degree and crossing-number verification for 3_1, 5_1, 6_2, and 7_2, confirming 2*g_s(6_2) = 2 < c(Sigma) = 3 < 2*g(6_2) = 4 alongside deg V_{6_2} = 5 (Theorem 1, Theorem 2)
Exact verification of canonical positive n-strand staircase fibre surfaces c(Sigma) = 2*g(Sigma) = 2*g_s(K) = 1 + l - n (Corollary 1), alternating knot sandwich (c+g)/2 <= c(Sigma) <= (c+2g-1)/2, and c(Sigma) <= c(D) - max(s^+, s^-) + 1
Formalized cobordism Euler upper bound, positive braid double-genus matching 1 + l - n = l - (n - 1), alternating twist bounds, and 4-genus separation inequalities across 20 Lean 4.36.0 theorems
