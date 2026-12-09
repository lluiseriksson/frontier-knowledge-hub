# Generalized optimum filtering for pulse reconstruction and triggering on decaying baselines (`arXiv:2612.10860`)

- **Cycle:** `#2384` | **Contrib:** `#20120` | **Sweep:** `#22171`
- **Opportunity ID:** `OPP-2026-12-09-22201`
- **Domain:** `Generalized Optimum Filtering Pulse Reconstruction & MLE Chi-Squared (physics.ins-det, astro-ph.IM)`
- **Python Verifier (`-W error`):** [`verify_opt_filter_pulse_chi2.py`](./verify_opt_filter_pulse_chi2.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4023b702686e8e9c713a34a6ac56271a0c8fc8a4db4cf45358cd2250349d8ae3`
- **Lean 4.36.0 Module:** [`lean/OptFilterPulseChi2.lean`](./lean/OptFilterPulseChi2.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies weighted optimum-filter Pythagorean chi^2 identity chi2(a) = chi2(aHat) + (a-aHat)^2*||s||_w^2 under orthogonal normal equations.

- Verified 3 exact-Q weighted optimum-filter MLE optimality, quadratic log-likelihood peak, and decaying-baseline covariance scaling checks
- Formalized 20 Init-only Lean 4.36.0 theorems including chi2Amp_pythagoras, chi2Amp_ge_mle, and chi2Amp_scale_d (ALL_ZERO_BAD)
