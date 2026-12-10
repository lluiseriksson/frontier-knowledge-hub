# Convergence of GMRES for preconditioned weakly T-coercive operator equations with an application to operator preconditioning (`arXiv:2612.08715`)

- **Cycle:** `#3227` | **Contrib:** `#25482` | **Sweep:** `#28353`
- **Opportunity ID:** `OPP-2026-12-10-28258`
- **Domain:** `Numerical Analysis (math.NA)`
- **Python Verifier (`-W error`):** [`verify_weak_t_coercive_gmres.py`](./verify_weak_t_coercive_gmres.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=82fc4aee390eaf411264d603d13f68a60233ebd3859d07fa16dcca76bb7a67cb`
- **Lean 4.36.0 Module:** [`WeakTCoerciveGmres.lean`](./WeakTCoerciveGmres.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 2x2 matrix generalized derivation inverse identities eq:generalized derivation 1/eq:generalized derivation 2, weak T-coercivity Garding pairing eq:weakly T coercive, and preconditioned system equivalence.

- Verified 3 exact-Q operator-preconditioning suites confirming -A^{-1} delta_{B,C}(A) A^{-1} = A^{-1}C - BA^{-1}, weak T-coercivity pairing, and exact PAu = Pb match
- Formalized 20 Init-only Lean 4.36.0 theorems including generalized_derivation_inverse_id, generalized_derivation_rhs_id, and garding_coercivity_slack (ALL_ZERO_BAD)
