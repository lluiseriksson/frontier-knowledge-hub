# Stabilization of adjoint functors and Auslander--Reiten theory in Grothendieck categories, with applications to comodules (`arXiv:2612.09969`)

- **Cycle:** `#2752` | **Contrib:** `#22772` | **Sweep:** `#25208`
- **Opportunity ID:** `OPP-2026-12-09-25113`
- **Domain:** `Category Theory & Auslander-Reiten Theory, Adjoint Stabilization (math.CT)`
- **Python Verifier (`-W error`):** [`verify_adjoint_stabilization.py`](./verify_adjoint_stabilization.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ba528ff8eb666bfe9f11f77eb6accd2b4369dca1644badde6b2ec3661e232de`
- **Lean 4.36.0 Module:** [`lean/AdjointFunctorStabilization.lean`](./lean/AdjointFunctorStabilization.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 4-term stabilization Euler vanishing, rank-nullity exact defect (2, 6), and positive-definite A_3 Tits quadratic form sum-of-squares.

- Verified 3 exact-Z suites over injective stabilization exact sequences, morphism rank-nullity (2, 6), and positive-definite A_3 Tits Euler pairing
- Formalized 20 Init-only Lean 4.36.0 theorems including eulerAlt4_exact_vanishes, titsA3Cleared_eq_sumSq, and stableHomQuot_antitone_proj (ALL_ZERO_BAD)
