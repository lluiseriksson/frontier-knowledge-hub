# Sweep #26212 — Tight Complexity of Randomly Permuted Coordinate Descent (`arXiv:2612.09654`, Cycle #2866)

- **Date:** 2026-12-10
- **Paper:** *Tight Complexity of Randomly Permuted Coordinate Descent*, `arXiv:2612.09654` (`Continuous Optimization, Randomly Permuted Coordinate Descent (math.OC)`)
- **Contribution:** [#23631 — `contributions/2026-12-10_rpcd_tight_complexity/NOTE.md`](../contributions/2026-12-10_rpcd_tight_complexity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26117` | **Verifier SHA-256:** `a2144c6eaf1acf0b785ac587565916669ca2f93d00880fa42bd45600f38970cc`
- **Verification:** **CLEAN PASS** — `python -W error verify_rpcd_tight_complexity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RPCDTightComplexity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 3x3 Q_mu unit-diagonal realization, exact S_3 epoch operator E[T^T Q T], and minimax rate rho_bar(1/2) = 1/2
- Formalized 20 Init-only Lean 4.36.0 theorems including spectrum_det_factor_identity, rho_bar_small_mu_bound, and coordinate_drop_nonneg (ALL_ZERO_BAD)
