# Betti Numbers, Ends, and Simplicial Volume under Mixed Curvature Bounds (`arXiv:2612.09830`)

- **Cycle:** `#2821` | **Contrib:** `#23211` | **Sweep:** `#25722`
- **Opportunity ID:** `OPP-2026-12-10-25627`
- **Domain:** `Riemannian & Metric Geometry, Mixed Curvature RCD(K,N) & CBA(0) (math.DG)`
- **Python Verifier (`-W error`):** [`verify_mixed_curvature_betti.py`](./verify_mixed_curvature_betti.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f650cde9627bdd25a436c27ea843846fe56e47f50d08d268de2f94ab56e2538a`
- **Lean 4.36.0 Module:** [`lean/MixedCurvatureBetti.lean`](./lean/MixedCurvatureBetti.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Gromov simplicial volume densities (1/4 < 3/8 < 15/8 across n=2,4,6), floor(t/s)=3 essential-volume & injectivity bounds, and excision Betti sum 9 vs chi=-1.

- Verified 3 exact-Q suites covering even-dimensional Gromov simplicial volume lower bounds, essential-volume/injectivity scaling, and Mayer-Vietoris Betti bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including fact_pos, euler_le_betti_sum, and essvol_scale_floor (ALL_ZERO_BAD)
