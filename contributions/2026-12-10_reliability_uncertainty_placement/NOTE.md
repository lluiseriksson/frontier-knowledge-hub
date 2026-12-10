# Reliability-aware model-dependent uncertainty placement under data asymmetry for probabilistic load forecasting (`arXiv:2612.09799`)

- **Cycle:** `#2839` | **Contrib:** `#23229` | **Sweep:** `#25740`
- **Opportunity ID:** `OPP-2026-12-10-25645`
- **Domain:** `Energy Systems & Probabilistic Forecasting, Uncertainty Placement (cs.LG, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_reliability_uncertainty.py`](./verify_reliability_uncertainty.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a3ca0bfe795806172393242d94c273798bc398962327d0b1800c721d9a3b8e5b`
- **Lean 4.36.0 Module:** [`ReliabilityUncertaintyPlacement.lean`](./ReliabilityUncertaintyPlacement.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies pinball-loss reflection identity rho_q(u)+rho_q(-u)=|u| across q in [0,1], modular residual error conservation Y-Y^(q)=r-r^(q), and 80% interval width invariance.

- Verified 3 exact-Q suites covering exact pinball reflection balance rho_q(u)+rho_q(-u)=|u|, modular residual forecast shifts, and H=24 quantile losses (5/4)
- Formalized 20 Init-only Lean 4.36.0 theorems including pinball_pair_ge_identity, band_width_modular_invariant, and band_width_split_median (ALL_ZERO_BAD)
