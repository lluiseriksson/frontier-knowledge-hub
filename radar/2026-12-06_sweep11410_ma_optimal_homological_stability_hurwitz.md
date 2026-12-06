# Sweep #11410 — Staircase Extrapolation Homological Stability for Hurwitz Spaces and Secondary Terms over F_q[t] (`arXiv:2611.23721`, Cycle #968)

- **Date:** 2026-12-06
- **Paper:** *Optimal homological stability: bounding secondary terms of Cohen-Lenstra moments and S_d-fields over F_q[t]*, `arXiv:2611.23721` (`Homological Stability, Hurwitz Spaces & Arithmetic Statistics`)
- **Contribution:** [#10748 — `contributions/2026-12-06_ma_optimal_homological_stability_hurwitz/NOTE.md`](../contributions/2026-12-06_ma_optimal_homological_stability_hurwitz/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11440` | **Lemma ID:** `LEM-2026-12-06-333316327`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_ma_optimal_homological_stability_hurwitz.py`, `-W error`, 2351 exact (N,I) staircase extrapolation, S_3 transposition jump n=9 & secondary exponent checks, sha256 `72ded48c5fe17c423bf8d4dc8b35d4fde961b92210a7be6645f00e93aa157154`) + Lean 4.36.0 (`MaOptimalHomologicalStabilityHurwitz.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `72ded48c5fe17c423bf8d4dc8b35d4fde961b92210a7be6645f00e93aa157154`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Staircase Extrapolation Theorem (Theorem 1.2): promotes finite-range Hurwitz homology stability on an (N, I)-staircase to a global linear stability range of slope (I+1)/(N+1).
- Function-Field Secondary Bounds (Section 1): obtains tight H_1 stabilization at n=9 for S_3 transpositions and state-of-the-art secondary term exponents for S_5/S_6/S_7 extensions and Cohen-Lenstra moments.
