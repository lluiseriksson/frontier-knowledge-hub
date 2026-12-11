# On the gonality of unicuspidal monomial curves (`arXiv:2612.17202`)

- **Cycle:** `#3564` | **Contrib:** `#27679` | **Sweep:** `#30915`
- **Opportunity ID:** `OPP-2026-12-11-30375`
- **Domain:** `Algebraic Geometry (math.AG); Commutative Algebra (math.AC)`
- **Python Verifier (`-W error`):** [`verify_unicuspidal_monomial_gonality.py`](./verify_unicuspidal_monomial_gonality.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e0a974d14946d321cde946e3446c8431cd4a80d6d8ee7d2de5ca5b258b901739`
- **Lean 4.36.0 Module:** [`UnicuspidalMonomialGonality.lean`](./UnicuspidalMonomialGonality.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies numerical-semigroup unicuspidal curve gonality invariants (degfff, gonmin): Frobenius conductor c = 2*g for symmetric <2,5>, gap-block upper bound gon(C) <= n + 1 beating multiplicity m = 4 on <4,5,6,7>, and 4-block structure {1..3},{5},{7},{11} on <4,6,9>.

- Verified 3 exact combinatorial-algebraic suites computing exact Frobenius conductors, consecutive gap-block counts, and gon(C) <= n + 1 separations
- Formalized 20 Init-only Lean 4.36.0 theorems including gonality_degree_formula_ge_rank, symmetric_semigroup_conductor_eq_two_genus, and strictly_below_both_bounds (ALL_ZERO_BAD)
