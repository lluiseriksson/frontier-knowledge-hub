# Trust-region Constraint Improves Continual Learning of Self-distillation Fine-tuning (`arXiv:2612.08430`)

- **Cycle:** `#3316` | **Contrib:** `#25901` | **Sweep:** `#28887`
- **Opportunity ID:** `OPP-2026-12-10-28792`
- **Domain:** `Machine Learning / AI / CL (cs.LG; cs.AI; cs.CL)`
- **Python Verifier (`-W error`):** [`verify_trust_region_self_distillation.py`](./verify_trust_region_self_distillation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=95eedfbb5653ddfa6136744a385763e5740aebb961f460a43b5ee4c43e37b75f`
- **Lean 4.36.0 Module:** [`TrustRegionSelfDistillation.lean`](./TrustRegionSelfDistillation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies generalized Fisher Rayleigh forgetting ceiling Phi = 67/200 <= kappa * eps_quad with kappa = 2 and eps_quad = 43/200 (eq:mainbound), f-divergence chi-square geometry D_f = 3/200 (eq:app-f-local-geometry), and KL interpolation path beta_C = 1/3.

- Verified 3 exact-Q continual-learning suites confirming Fisher Rayleigh forgetting ceiling 67/200, chi-square local divergence 3/200, and KL path exponent 1/3
- Formalized 20 Init-only Lean 4.36.0 theorems including rayleigh_fisher_bound, forgetting_bound_add, and chi_square_fdiv_nonneg (ALL_ZERO_BAD)
