# Sweep #25707 — Cusp Sum Rules in CFTs with Line Defects (`arXiv:2612.09858`, Cycle #2806)

- **Date:** 2026-12-10
- **Paper:** *Cusp Sum Rules in CFTs with Line Defects*, `arXiv:2612.09858` (`Conformal Field Theory & Line Defects, Cusp Sum Rules (hep-th)`)
- **Contribution:** [#23196 — `contributions/2026-12-10_cusp_sum_rules_line_defects/NOTE.md`](../contributions/2026-12-10_cusp_sum_rules_line_defects/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25612` | **Verifier SHA-256:** `dd8ae7972078ed0986a5a8bba376560811e70a4363454ddd3729d05fad279602`
- **Verification:** **CLEAN PASS** — `python -W error verify_cusp_sum_rules.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CuspSumRulesDefects.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 1D cross-ratio Plucker/conformal invariance, bremsstrahlung & quartic Gamma(phi,theta) expansion, and beta-kernel moments
- Formalized 20 Init-only Lean 4.36.0 theorems including plucker_cross_ratio_identity, poly_x2_x_1_nonneg_scaled, and ordered_times_cross_pos (ALL_ZERO_BAD)
