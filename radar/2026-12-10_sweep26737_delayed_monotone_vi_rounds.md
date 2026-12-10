# Sweep #26737 — Minimax Round Complexity of Delayed First-Order Methods for Monotone Variational Inequalities (`arXiv:2612.09460`, Cycle #2946)

- **Date:** 2026-12-10
- **Paper:** *Minimax Round Complexity of Delayed First-Order Methods for Monotone Variational Inequalities*, `arXiv:2612.09460` (`Optimization, Variational Inequalities & Numerical Analysis (math.OC; math.FA; math.NA)`)
- **Contribution:** [#24091 — `contributions/2026-12-10_delayed_monotone_vi_rounds/NOTE.md`](../contributions/2026-12-10_delayed_monotone_vi_rounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26642` | **Verifier SHA-256:** `98ba6027af67a71bccfcfb4256e427cadbd6464f740491fc365e74b470d04a54`
- **Verification:** **CLEAN PASS** — `python -W error verify_delayed_vi_rounds.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DelayedMonotoneVIRounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering delayed minimax round ratios, monotone skew-affine operator Minty gaps, and spaced schedules r_j = (j-1)*tau + 1
- Formalized 20 Init-only Lean 4.36.0 theorems including cauchy_schwarz_2d, normal_cone_shift_bound, and skew_operator_monotonicity_2d (ALL_ZERO_BAD)
