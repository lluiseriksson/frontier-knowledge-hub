# Counterexamples to the Generalized Terao Conjecture for 21 Lines (`arXiv:2612.11666`)

- **Cycle:** `#1752` | **Contrib:** `#17923` | **Sweep:** `#19314`
- **Opportunity ID:** `OPP-2026-12-08-19344`
- **Domain:** `Algebraic Geometry & Hyperplane Arrangements (math.AG, math.CO)`
- **Python Verifier (`-W error`):** [`verify_generalized_terao_21_lines_counterexample.py`](./verify_generalized_terao_21_lines_counterexample.py) — `CHECKS=91`, `OVERALL: ALL PASS`, `CERT_SHA256=eb68a59909145af7a653252568e1b9ce0fa4f6c7ff29635558830d401f54dd66`
- **Lean 4.36.0 Module:** [`lean/GeneralizedTerao21LinesCounterexample.lean`](./lean/GeneralizedTerao21LinesCounterexample.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Refutes the generalized Terao conjecture (GST) using an explicit 21-line lattice-isomorphic family A_tau splitting nu(A_{-1})=4 (mdr=9) from nu(A_tau)=3 (mdr=11).

- Verified 21-line census (3x8-pts, 24x3-pts, 54x2-pts -> 210 pairs, Tjurina tau=297), exact nu separation 4 != 3, and degree-9 derivation x^9 dx + y^9 dy + z^9 dz divisibility
- Checked general Kummer pullback family d = k(4n+1)+3 splitting mdr on opposite sides of (d-1)/2 and full range coverage for every d >= 53
- Formalized 20 Init-only Lean 4.36.0 theorems for intersection/Tjurina sums, Jacobian nu formula, and Kummer pullback separation mdr0 < (d-1)/2 < mdr1 (ALL_ZERO_BAD)
