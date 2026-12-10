# Squashed Black Hole with Scalar Hair in Scalar-Tensor Gravity (`arXiv:2612.09307`)

- **Cycle:** `#3011` | **Contrib:** `#24526` | **Sweep:** `#27247`
- **Opportunity ID:** `OPP-2026-12-10-27152`
- **Domain:** `General Relativity & Quantum Cosmology (gr-qc; hep-th)`
- **Python Verifier (`-W error`):** [`verify_squashed_bh_hair.py`](./verify_squashed_bh_hair.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a713b2e45fa4e85166458b9ef1702f8224cc4c929ce864ce7a34d0fb471c8c5c`
- **Lean 4.36.0 Module:** [`SquashedBlackHoleHair.lean`](./SquashedBlackHoleHair.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 4D scalar stress-energy trace identity Eq. acg2 / Eqs1 Tr(T) = -K - 4*V, 2x2 field-space metric tensor PSD Cauchy-Schwarz completion Eq. cnstrnt1, and Einstein tensor coupling scaling G_{mn} = -2*kappa^2*mathcal{G}_{mn}.

- Verified 3 exact-Q suites covering 4D stress-energy trace evaluation, positive-definite sigma-model quadratic forms, and GR coupling scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including stress_trace_4d_cleared, four_d_trace_simplify, and sigma_model_metric_psd (ALL_ZERO_BAD)
