# Same Noise, Different Step: Coupled Counterfactual Probes for Choosing Where Language Models Branch (`arXiv:2612.10605`)

- **Cycle:** `#2517` | **Contrib:** `#21407` | **Sweep:** `#23638`
- **Opportunity ID:** `OPP-2026-12-09-23543`
- **Domain:** `LM Branching Counterfactual Probes, Variance Reduction & Racing (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_coupled_probe_variance_bound.py`](./verify_coupled_probe_variance_bound.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f6cb9c3ba761484ed4347a6507fb0d8bc0f9fab146599fdb82c1426f8348b592`
- **Lean 4.36.0 Module:** [`lean/CoupledProbeVarianceBound.lean`](./lean/CoupledProbeVarianceBound.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies shared-noise variance decomposition Var(D_t) = Var(Y_a)+Var(Y_0)-2*Cov, unbiased control variate mf estimator, and l_inf max-gain stability.

- Verified 3 exact-Q coupled variance reduction, control-variate unbiasedness, and uniform max-gain perturbation checks
- Formalized 20 Init-only Lean 4.36.0 theorems including coupled_var_le_uncoupled, mf_est_unbiased_at_mean, and gain_max_perturbation_upper (ALL_ZERO_BAD)
