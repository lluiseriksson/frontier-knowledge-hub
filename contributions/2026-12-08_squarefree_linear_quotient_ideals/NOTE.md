# Squarefree monomial ideals with linear quotients (`arXiv:2612.11296`)

- **Cycle:** `#1874` | **Contrib:** `#18385` | **Sweep:** `#19881`
- **Opportunity ID:** `OPP-2026-12-08-19911`
- **Domain:** `Commutative Algebra & Monomial Ideals (math.AC)`
- **Python Verifier (`-W error`):** [`verify_squarefree_linear_quotient_ideals.py`](./verify_squarefree_linear_quotient_ideals.py) — `CHECKS=11`, `OVERALL: ALL PASS`, `CERT_SHA256=1ce34cd8005c94450c16ca86559f786aea2cd570a1c419fc201d706b9d4294b5`
- **Lean 4.36.0 Module:** [`lean/SquarefreeLinearQuotientIdeals.lean`](./lean/SquarefreeLinearQuotientIdeals.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves componentwise linear quotients imply linear quotients for squarefree monomial ideals minimally generated in distinct degrees via degree-isolated colon variables.

- Verified exact minimal colon-ideal variable checks (u_1..u_{k-1}):u_k of cardinality 1, order-reversal failure detection, antichain non-containment, and regularity bounds
- Formalized 20 Init-only Lean 4.36.0 theorems for mapping-cone regularity shifts, degree-stratum strict chains, and squarefree colon degree arithmetic (ALL_ZERO_BAD)
