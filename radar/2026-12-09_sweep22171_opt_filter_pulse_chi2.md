# Sweep #22171 — Generalized optimum filtering for pulse reconstruction and triggering on decaying baselines (`arXiv:2612.10860`, Cycle #2384)

- **Date:** 2026-12-09
- **Paper:** *Generalized optimum filtering for pulse reconstruction and triggering on decaying baselines*, `arXiv:2612.10860` (`Generalized Optimum Filtering Pulse Reconstruction & MLE Chi-Squared (physics.ins-det, astro-ph.IM)`)
- **Contribution:** [#20120 — `contributions/2026-12-09_opt_filter_pulse_chi2/NOTE.md`](../contributions/2026-12-09_opt_filter_pulse_chi2/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22201` | **Verifier SHA-256:** `4023b702686e8e9c713a34a6ac56271a0c8fc8a4db4cf45358cd2250349d8ae3`
- **Verification:** **CLEAN PASS** — `python -W error verify_opt_filter_pulse_chi2.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OptFilterPulseChi2.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q weighted optimum-filter MLE optimality, quadratic log-likelihood peak, and decaying-baseline covariance scaling checks
- Formalized 20 Init-only Lean 4.36.0 theorems including chi2Amp_pythagoras, chi2Amp_ge_mle, and chi2Amp_scale_d (ALL_ZERO_BAD)
