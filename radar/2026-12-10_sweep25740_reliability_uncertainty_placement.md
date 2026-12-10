# Sweep #25740 — Reliability-aware model-dependent uncertainty placement under data asymmetry for probabilistic load forecasting (`arXiv:2612.09799`, Cycle #2839)

- **Date:** 2026-12-10
- **Paper:** *Reliability-aware model-dependent uncertainty placement under data asymmetry for probabilistic load forecasting*, `arXiv:2612.09799` (`Energy Systems & Probabilistic Forecasting, Uncertainty Placement (cs.LG, cs.AI)`)
- **Contribution:** [#23229 — `contributions/2026-12-10_reliability_uncertainty_placement/NOTE.md`](../contributions/2026-12-10_reliability_uncertainty_placement/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25645` | **Verifier SHA-256:** `a3ca0bfe795806172393242d94c273798bc398962327d0b1800c721d9a3b8e5b`
- **Verification:** **CLEAN PASS** — `python -W error verify_reliability_uncertainty.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ReliabilityUncertaintyPlacement.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering exact pinball reflection balance rho_q(u)+rho_q(-u)=|u|, modular residual forecast shifts, and H=24 quantile losses (5/4)
- Formalized 20 Init-only Lean 4.36.0 theorems including pinball_pair_ge_identity, band_width_modular_invariant, and band_width_split_median (ALL_ZERO_BAD)
