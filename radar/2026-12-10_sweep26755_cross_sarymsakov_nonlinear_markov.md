# Sweep #26755 — Cross-Sarymsakov Conditions for Ergodicity of Nonlinear Markov Chains (`arXiv:2612.09423`, Cycle #2964)

- **Date:** 2026-12-10
- **Paper:** *Cross-Sarymsakov Conditions for Ergodicity of Nonlinear Markov Chains*, `arXiv:2612.09423` (`Probability Theory & Nonlinear Markov Chains (math.PR)`)
- **Contribution:** [#24109 — `contributions/2026-12-10_cross_sarymsakov_nonlinear_markov/NOTE.md`](../contributions/2026-12-10_cross_sarymsakov_nonlinear_markov/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26660` | **Verifier SHA-256:** `04811fa7ee9d2509ceb361f0b8141166d89dfcc53e513c9145f3ad6c67890610`
- **Verification:** **CLEAN PASS** — `python -W error verify_cross_sarymsakov.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CrossSarymsakovMarkov.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 5-step nonlinear Markov simplex trajectories, 3x3 cross-Sarymsakov Dobrushin coefficients, and contraction gaps
- Formalized 20 Init-only Lean 4.36.0 theorems including simplex_preserve_2d, dobrushin_overlap_witness_pos, and contraction_rate_lt_one (ALL_ZERO_BAD)
