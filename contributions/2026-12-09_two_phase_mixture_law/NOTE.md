# Operator inference reduced order model for two-phase free-surface flows (`arXiv:2612.10711`)

- **Cycle:** `#2467` | **Contrib:** `#20972` | **Sweep:** `#23143`
- **Opportunity ID:** `OPP-2026-12-09-22669`
- **Domain:** `Two-Phase Free-Surface Operator Inference & Mixture Laws (physics.flu-dyn)`
- **Python Verifier (`-W error`):** [`verify_two_phase_mixture_law.py`](./verify_two_phase_mixture_law.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=12d43495f2831a89ab0e569363ba025fbb968b2dcbf83517e747e2711b3f7034`
- **Lean 4.36.0 Module:** [`lean/TwoPhaseMixtureLaw.lean`](./lean/TwoPhaseMixtureLaw.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies convex mixture density/viscosity bounds rho_a <= rho(alpha) <= rho_w, inflow/outflow flux partitioning, and POD bilinear scaling.

- Verified 3 exact-Q mixture density/viscosity convex hull interpolation, domain boundary flux partition, and bilinear ROM homogeneity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including mixture_form_equiv, mix_lower_bound, and mix_upper_bound (ALL_ZERO_BAD)
