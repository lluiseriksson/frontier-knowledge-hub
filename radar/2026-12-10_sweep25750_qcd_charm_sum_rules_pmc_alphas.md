# Sweep #25750 — Determination of alpha_s(M_Z) from QCD sum rules for the moments of charm-quark pseudoscalar current correlators (`arXiv:2612.09704`, Cycle #2849)

- **Date:** 2026-12-10
- **Paper:** *Determination of alpha_s(M_Z) from QCD sum rules for the moments of charm-quark pseudoscalar current correlators*, `arXiv:2612.09704` (`High Energy Particle Physics, QCD Charm Sum Rules & PMC (hep-ph)`)
- **Contribution:** [#23239 — `contributions/2026-12-10_qcd_charm_sum_rules_pmc_alphas/NOTE.md`](../contributions/2026-12-10_qcd_charm_sum_rules_pmc_alphas/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25655` | **Verifier SHA-256:** `fbec8064f7d24b6f8fa4916c48997e2bf7262a9765a462e0ab740b3e5ad6c4ef`
- **Verification:** **CLEAN PASS** — `python -W error verify_qcd_charm_pmc.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QCDCharmSumRulesPMC.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering QCD beta_0 rational steps, PMC NLO beta-absorption, Pade N4LO denominator-cleared product, and charm sum rules
- Formalized 20 Init-only Lean 4.36.0 theorems including pmc_nlo_scale_cancellation, pade_r40_sign_when_2r1r3_lt, and moment_m0_pmc_exact_sum (ALL_ZERO_BAD)
