# Reflective Hyperbolic Lattices of Rank 3 over Z[sqrt(3)]: Mark's Method Without a Unit of Norm -1 (`arXiv:2612.11508`)

- **Cycle:** `#1795` | **Contrib:** `#18306` | **Sweep:** `#19802`
- **Opportunity ID:** `OPP-2026-12-08-19832`
- **Domain:** `Number Theory & Hyperbolic Lattices (math.CO, math.NT)`
- **Python Verifier (`-W error`):** [`verify_reflective_hyperbolic_lattices_zsqrt3.py`](./verify_reflective_hyperbolic_lattices_zsqrt3.py) — `CHECKS=2613`, `OVERALL: ALL PASS`, `CERT_SHA256=8ab64d3ef672c98163b4e3d64b4f39e2de335a52c9403da8a4f31c99848b0190`
- **Lean 4.36.0 Module:** [`lean/ReflectiveHyperbolicLatticesZsqrt3.lean`](./lean/ReflectiveHyperbolicLatticesZsqrt3.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Adapts Mark's classification of reflective rank-3 hyperbolic lattices to Z[sqrt(3)] without norm -1 units via narrow-class index-2 invariants and mod-12 splitting.

- Verified a^2 - 3b^2 != -1 across [-25,25]^2 via mod-3 residue exclusion, fundamental unit N(2+sqrt(3))=1, ramification pi_2^2 = 2*eps, and mod-12 splitting laws
- Formalized 20 Init-only Lean 4.36.0 theorems for Z[sqrt(3)] norm multiplicativity under 2+sqrt(3), mod-3 quadratic non-residue exclusion of -1, and ramified norms (ALL_ZERO_BAD)
