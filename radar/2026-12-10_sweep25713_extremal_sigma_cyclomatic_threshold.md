# Sweep #25713 — Extremal sigma-irregularity under cyclomatic constraints: threshold structure of the extremal graphs (`arXiv:2612.09846`, Cycle #2812)

- **Date:** 2026-12-10
- **Paper:** *Extremal sigma-irregularity under cyclomatic constraints: threshold structure of the extremal graphs*, `arXiv:2612.09846` (`Extremal Graph Theory & Sigma-Irregularity, Threshold Structures (math.CO)`)
- **Contribution:** [#23202 — `contributions/2026-12-10_extremal_sigma_cyclomatic_threshold/NOTE.md`](../contributions/2026-12-10_extremal_sigma_cyclomatic_threshold/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25618` | **Verifier SHA-256:** `08a59e5822ec78810cc3fb2feab5c96b06c91cf334a2198623e543965358b1ec`
- **Verification:** **CLEAN PASS** — `python -W error verify_extremal_sigma_cycles.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ExtremalSigmaIrreg.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 18 F_{n,c} graphs, Kelmans neighborhood-nesting shift M_1 gain = 2|X||Y| = 4, and exact 2D cell-difference PDE
- Formalized 20 Init-only Lean 4.36.0 theorems including sigmaAli_star, m1_disjoint_pairs, and kelmans_m1_gain (ALL_ZERO_BAD)
