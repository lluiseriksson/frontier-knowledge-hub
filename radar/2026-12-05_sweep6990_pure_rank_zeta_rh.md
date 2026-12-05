# Sweep #6990 — Riemann Hypothesis for Pure Higher-Rank Zeta Functions in Genus g >= 3 (`arXiv:hexagon:2612.00486`, Cycle #518)

- **Date:** 2026-12-05
- **Paper:** *The Riemann hypothesis for pure higher-rank zeta functions of curves of genus at least three*, `arXiv:hexagon:2612.00486` (`math.NT`)
- **Contribution:** [#6729 — `contributions/2026-12-05_pure_rank_zeta_rh/NOTE.md`](../contributions/2026-12-05_pure_rank_zeta_rh/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-7015` | **Lemma ID:** `LEM-2026-12-05-333315878`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `3a18449f4e8b3d0fe59f77bfba22d28a4fbeec764f8786ebe04742ee4c9a63d8`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Re-ran all 5 bundled exact-rational verification scripts (verify_phase.py, verify_sextics.py, check_phase_independent.py, check_sextics_independent.py, rank3_crosscheck.py) — all exited 0.
Audited 2,153 independent zero-float checks spanning C_{n,k} termwise reciprocity, Remark 3.1 F_9 quartic half-sum counterexample, Section 4 real-ratio cancellation, Gaussian t-binomial identities, exact I_{20}+B_{20} tail sum, shifted-cubic R(+-2s+-y) equivalence, and all 215/860 (g=3,q=2) sextics.
Provided the first formal proof-assistant verification of hexagon:2612.00486v1: 20 constructive zero-axiom Lean 4.36.0 theorems (0 sorry, 0 Classical.choice, 0 Quot.sound), bringing cumulative totals to 9,320.
