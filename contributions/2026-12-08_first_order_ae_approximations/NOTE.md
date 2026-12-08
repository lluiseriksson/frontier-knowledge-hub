# First-Order Approximations of Generalized AE-Sentences (`arXiv:2612.11608`)

- **Cycle:** `#1767` | **Contrib:** `#17938` | **Sweep:** `#19329`
- **Opportunity ID:** `OPP-2026-12-08-19359`
- **Domain:** `Mathematical Logic & Universal Algebra (math.LO)`
- **Python Verifier (`-W error`):** [`verify_first_order_ae_approximations.py`](./verify_first_order_ae_approximations.py) — `CHECKS=11`, `OVERALL: ALL PASS`, `CERT_SHA256=28fb76c5722326ef13a6fe18f15e8a0f383cdf99e9283690ef90323ab8075c03`
- **Lean 4.36.0 Module:** [`lean/FirstOrderAeApproximations.lean`](./lean/FirstOrderAeApproximations.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Approximates infinitary generalized forall-exists! sentences via directed sets of PPE-sentences and proves closure equivalence H_Q, S_c, P without local smallness hypotheses.

- Verified directed PPE transitivity psi <| chi, unique limit assignment gluing on finite Z_4 relations, and intersection-property closure operators
- Formalized 20 Init-only Lean 4.36.0 theorems for PPE preorder transitivity, unique-existential monotonicity, and Z_4 cyclic assignment checks (ALL_ZERO_BAD)
