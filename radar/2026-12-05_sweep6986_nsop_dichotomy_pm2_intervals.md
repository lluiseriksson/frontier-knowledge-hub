# Sweep #6986 — NSOP_3 vs PM^(2) Dichotomy & Interval Graph Realizations (`arXiv:2611.36324`, Cycle #514)

- **Date:** 2026-12-05
- **Paper:** *Toward a new dichotomy in NSOP theories*, `arXiv:2611.36324` (`math.LO`)
- **Contribution:** [#6725 — `contributions/2026-12-05_nsop_dichotomy_pm2_intervals/NOTE.md`](../contributions/2026-12-05_nsop_dichotomy_pm2_intervals/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-7011` | **Lemma ID:** `LEM-2026-12-05-333315874`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `b863a0f92a9d539ab18138db5467cc5a1d37f0527286777f55811eec6a4907c2`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Audited 3,152 exact zero-float checks spanning integer interval realizations, rational Urysohn {1/3,2/3,1} Fraction triangles, bipartite K_n-free blowups, and 2-nilpotent Lazard Lie brackets.
Caught structural bugs in main.tex: induced C_4 (a0-b1-e0-d1) in Sec 5.2 X_{31} graph (line 1103), off-by-one disjunctions (line 1153 i<4 for 5 vars; line 1272 i<3 for 4 vars), and subscript mismatches (line 297 a_{k+1}, line 846 a_C^{N-1}, line 674 b_{2_i}, line 751 b_{i_1}^0).
Proved 20 constructive zero-axiom Lean 4.36.0 theorems reaching 9,240 cumulative theorems with 0 Classical.choice, 0 Quot.sound, and 0 sorry.
