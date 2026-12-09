# Categorical Semantics of Ingressing Patterns (`arXiv:2612.11091`)

- **Cycle:** `#2289` | **Contrib:** `#19635` | **Sweep:** `#21631`
- **Opportunity ID:** `OPP-2026-12-09-21661`
- **Domain:** `Categorical Dynamics & Eigenform Contraction Horizons (cs.LO, cs.AI, q-bio.NC)`
- **Python Verifier (`-W error`):** [`verify_categorical_eigenform_contraction.py`](./verify_categorical_eigenform_contraction.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9306b2f9e797d6893c2a66ce85c799cc8f9202222a1bfac314c722ca5c67c48c`
- **Lean 4.36.0 Module:** [`lean/CategoricalEigenformContraction.lean`](./lean/CategoricalEigenformContraction.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies eigenform pullback defect contraction v_{t+1} <= (v_t - gamma)_+ + delta and exact defect horizon step bound k*(gamma - delta) >= R - delta.

- Verified 3 exact-Q defect-perturbed eigenform Lyapunov contraction trajectories and ceiling bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including stepPot_eq_sub_margin, stepPot_two_step, and horizonSlack_step_k (ALL_ZERO_BAD)
