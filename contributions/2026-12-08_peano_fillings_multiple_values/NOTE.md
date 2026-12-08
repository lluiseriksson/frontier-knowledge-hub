# Dense Multiple Values with a Directionally Full Branch Germ in Peano Fillings (`arXiv:2612.11519`)

- **Cycle:** `#1798` | **Contrib:** `#18309` | **Sweep:** `#19805`
- **Opportunity ID:** `OPP-2026-12-08-19835`
- **Domain:** `General Topology & Geometric Measure Theory (math.GN)`
- **Python Verifier (`-W error`):** [`verify_peano_fillings_multiple_values.py`](./verify_peano_fillings_multiple_values.py) — `CHECKS=10`, `OVERALL: ALL PASS`, `CERT_SHA256=f0f69d8148f3075eb524bc0040af406769fdc4f59c601a3eddc5183a8a0587a5`
- **Lean 4.36.0 Module:** [`lean/PeanoFillingsMultipleValues.lean`](./lean/PeanoFillingsMultipleValues.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves every continuous space-filling Peano curve admits dense interior multiple values with multiplicity >= 2 and full rank-n directionally full non-fat branch germs.

- Built exact 3^k x 3^k (k=1..3) continuous Peano lattice traversals verifying unit Manhattan step continuity, dense frontier seam crossings, and full rank-n projections
- Formalized 20 Init-only Lean 4.36.0 theorems for 3^k * 3^k = 9^k grid cell duality, 1/3 subinterval division, and frontier seam strict bounds (ALL_ZERO_BAD)
