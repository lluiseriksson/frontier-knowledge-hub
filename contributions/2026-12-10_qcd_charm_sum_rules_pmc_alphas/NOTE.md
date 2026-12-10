# Determination of alpha_s(M_Z) from QCD sum rules for the moments of charm-quark pseudoscalar current correlators (`arXiv:2612.09704`)

- **Cycle:** `#2849` | **Contrib:** `#23239` | **Sweep:** `#25750`
- **Opportunity ID:** `OPP-2026-12-10-25655`
- **Domain:** `High Energy Particle Physics, QCD Charm Sum Rules & PMC (hep-ph)`
- **Python Verifier (`-W error`):** [`verify_qcd_charm_pmc.py`](./verify_qcd_charm_pmc.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=fbec8064f7d24b6f8fa4916c48997e2bf7262a9765a462e0ab740b3e5ad6c4ef`
- **Lean 4.36.0 Module:** [`QCDCharmSumRulesPMC.lean`](./QCDCharmSumRulesPMC.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies QCD beta_0=(33-2*n_f)/3 across n_f=3..6, exact PMC beta_0-absorption invariance, N4LO Pade identity, and published charm-moment sums M_0=1.7050 and R_1=1.1886.

- Verified 3 exact-Q suites covering QCD beta_0 rational steps, PMC NLO beta-absorption, Pade N4LO denominator-cleared product, and charm sum rules
- Formalized 20 Init-only Lean 4.36.0 theorems including pmc_nlo_scale_cancellation, pade_r40_sign_when_2r1r3_lt, and moment_m0_pmc_exact_sum (ALL_ZERO_BAD)
