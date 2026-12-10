# On certain central elements in the monodromy of compatible systems in positive characteristic (`arXiv:2612.09552`)

- **Cycle:** `#2908` | **Contrib:** `#23673` | **Sweep:** `#26254`
- **Opportunity ID:** `OPP-2026-12-10-26159`
- **Domain:** `Algebraic Geometry & Arithmetic Monodromy (math.AG)`
- **Python Verifier (`-W error`):** [`verify_monodromy_central.py`](./verify_monodromy_central.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8237bab79b4567a5f3c6b4fd6ebb0c454a83ed6ad86a3ceab98681f637f151f`
- **Lean 4.36.0 Module:** [`CentralElementsMonodromy.lean`](./CentralElementsMonodromy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies central homothety determinant characters chi_l(b*I_t) = b^t eq:chi, GL_3(Q) commutator triviality det([A,B]) = 1, conjugation invariance eq:hjprod, and Frobenius purity bounds eq:eqnabtst.

- Verified 3 exact-Q matrix determinant/inverse suites covering homothety determinants, commutator cancellation, and Frobenius purity relations
- Formalized 20 Init-only Lean 4.36.0 theorems including int_pow_add, conjugation_central_commutes, and purity_exponent_even (ALL_ZERO_BAD)
