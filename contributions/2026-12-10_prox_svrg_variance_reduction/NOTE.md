# Variance Reduction Note 7: The Convergence of Prox-SVRG (`arXiv:2612.09832`)

- **Cycle:** `#2820` | **Contrib:** `#23210` | **Sweep:** `#25721`
- **Opportunity ID:** `OPP-2026-12-10-25626`
- **Domain:** `Composite Optimization & Variance Reduction, Prox-SVRG (math.OC)`
- **Python Verifier (`-W error`):** [`verify_prox_svrg_convergence.py`](./verify_prox_svrg_convergence.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=31ab5ad0582f1fc1a1c81af36b0386f994934011c28699f062c41a4aa0c2bd11`
- **Lean 4.36.0 Module:** [`lean/ProxSVRGConvergence.lean`](./lean/ProxSVRGConvergence.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact contraction rate rho=1/2 at eta=1/(20L), m=100*kappa+1 (all kappa in {1,2,5,10}), proximal L1 Lyapunov step, and sparse activation bound 25/64.

- Verified 3 exact-Q suites covering Prox-SVRG snapshot rate identity rho=1/2, composite L1 proximal step Lyapunov decay, and gradient-mapping zero
- Formalized 20 Init-only Lean 4.36.0 theorems including prox_svrg_rho_exact_kappa, svrg_eta_quarter_vs_half, and rho_numerator_diff (ALL_ZERO_BAD)
