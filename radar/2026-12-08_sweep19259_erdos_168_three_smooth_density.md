# Sweep #19259 — Exact Resolution of Erdos #168 Asymptotic Density via 3-Smooth Corner Formula g(t) (`arXiv:2612.11149`, Cycle #1697)

- **Date:** 2026-12-08
- **Paper:** *An exact formula for the density of sets without {n,2n,3n}*, `arXiv:2612.11149` (`Combinatorics & Extremal Number Theory — Erdos Problem #168 (math.CO, math.NT)`)
- **Contribution:** [#17868 — `contributions/2026-12-08_erdos_168_three_smooth_density/NOTE.md`](../contributions/2026-12-08_erdos_168_three_smooth_density/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19289` | **Lemma ID:** `LEM-2026-12-08-333317056`
- **Verification:** **CLEAN PASS** — python -W error verify_erdos_168_three_smooth_density.py -> CHECKS=63/63, OVERALL: ALL PASS; lean -DwarningAsError=true Erdos168ThreeSmoothDensity.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `c46e4a55c572ad04d85781a31c54f9cd62a099a7e548b393f471e5b9336ce887`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact column-mask DP verification across all 3-smooth staircases t <= 2500 matching tau(t) = g(t) = min_c(N_c(t) - gamma_c(t)), confirming v_24=162 (7), v_30=324 (9), v_43=1296 (13 < 14 GSW), and v_45=1536 (14 < 15 CEG)
Exact verification of Lemma 8.1 weighted dual corner packings (v=3..54) and exact Fraction GSW density sum over V <= 10^6 certifying rho in (0.80096, 0.80150)
Formalized mod-3 corner rainbow coloring, corner total weight duality, 1536 three-for-two exchange arithmetic, and all 9 small dual packing bounds across 20 Lean 4.36.0 theorems
