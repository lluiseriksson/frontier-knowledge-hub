# Bayesian constraints on baryon stopping and quark deconfinement from net-proton fluctuations (`arXiv:2612.10170`)

- **Cycle:** `#2667` | **Contrib:** `#21902` | **Sweep:** `#24233`
- **Opportunity ID:** `OPP-2026-12-09-24138`
- **Domain:** `Nuclear Theory, Net-Proton Fluctuations & Baryon Stopping (nucl-th)`
- **Python Verifier (`-W error`):** [`verify_baryon_stopping_cumulants.py`](./verify_baryon_stopping_cumulants.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7fc04fccce60a4f6bcaf2346701adb49ade6370a9259706efaa29876a28cf2e2`
- **Lean 4.36.0 Module:** [`lean/BaryonStoppingCumulants.lean`](./lean/BaryonStoppingCumulants.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies binomial baryon-stopping cumulants kappa_1..kappa_4, kurtosis identity kappa_4 = kappa_2*(1 - 6*kappa_2/B_s), and deconfinement mixing.

- Verified 3 exact-Q baryon stopping cumulant identities kappa_1..kappa_4, pair cumulants, and linear deconfinement mixing
- Formalized 20 Init-only Lean 4.36.0 theorems including kappa2_quarter_bound, kappa3_antisymmetric, and mix_between_bounds (ALL_ZERO_BAD)
