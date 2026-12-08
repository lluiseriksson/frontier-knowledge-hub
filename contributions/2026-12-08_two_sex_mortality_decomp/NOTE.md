# Coherent Bayesian two-sex mortality forecasts for annuities and retirement ages (`arXiv:2612.11141`)

- **Cycle:** `#2271` | **Contrib:** `#19207` | **Sweep:** `#21168`
- **Opportunity ID:** `OPP-2026-12-08-21198`
- **Domain:** `Actuarial Two-Sex Mortality Modeling (stat.AP)`
- **Python Verifier (`-W error`):** [`verify_two_sex_mortality_decomp.py`](./verify_two_sex_mortality_decomp.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ae58a79185d9c2f5e5d82666a49cfe6be99c907a42c1c2a255431593971227ba`
- **Lean 4.36.0 Module:** [`lean/TwoSexMortalityDecomp.lean`](./lean/TwoSexMortalityDecomp.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies coherent two-sex mortality level-gap identity (l - g/2)^2 + (l + g/2)^2 = 2 l^2 + g^2/2 and Kronecker GMRF precision weights.

- Verified 3 exact-Q two-sex log-mortality regimes confirming exact sum, gap recovery, and quadratic energy decomposition
- Formalized 20 Init-only Lean 4.36.0 theorems including mort_energy_identity, mort_ordering, and covWeightSum_diag (ALL_ZERO_BAD)
