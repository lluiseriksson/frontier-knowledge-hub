# Sweep #23638 — Same Noise, Different Step: Coupled Counterfactual Probes for Choosing Where Language Models Branch (`arXiv:2612.10605`, Cycle #2517)

- **Date:** 2026-12-09
- **Paper:** *Same Noise, Different Step: Coupled Counterfactual Probes for Choosing Where Language Models Branch*, `arXiv:2612.10605` (`LM Branching Counterfactual Probes, Variance Reduction & Racing (cs.CL)`)
- **Contribution:** [#21407 — `contributions/2026-12-09_coupled_probe_variance_bound/NOTE.md`](../contributions/2026-12-09_coupled_probe_variance_bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23543` | **Verifier SHA-256:** `f6cb9c3ba761484ed4347a6507fb0d8bc0f9fab146599fdb82c1426f8348b592`
- **Verification:** **CLEAN PASS** — `python -W error verify_coupled_probe_variance_bound.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CoupledProbeVarianceBound.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q coupled variance reduction, control-variate unbiasedness, and uniform max-gain perturbation checks
- Formalized 20 Init-only Lean 4.36.0 theorems including coupled_var_le_uncoupled, mf_est_unbiased_at_mean, and gain_max_perturbation_upper (ALL_ZERO_BAD)
