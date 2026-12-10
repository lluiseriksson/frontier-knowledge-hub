# Sweep #25722 — Betti Numbers, Ends, and Simplicial Volume under Mixed Curvature Bounds (`arXiv:2612.09830`, Cycle #2821)

- **Date:** 2026-12-10
- **Paper:** *Betti Numbers, Ends, and Simplicial Volume under Mixed Curvature Bounds*, `arXiv:2612.09830` (`Riemannian & Metric Geometry, Mixed Curvature RCD(K,N) & CBA(0) (math.DG)`)
- **Contribution:** [#23211 — `contributions/2026-12-10_mixed_curvature_betti_simplicial_vol/NOTE.md`](../contributions/2026-12-10_mixed_curvature_betti_simplicial_vol/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25627` | **Verifier SHA-256:** `f650cde9627bdd25a436c27ea843846fe56e47f50d08d268de2f94ab56e2538a`
- **Verification:** **CLEAN PASS** — `python -W error verify_mixed_curvature_betti.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MixedCurvatureBetti.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering even-dimensional Gromov simplicial volume lower bounds, essential-volume/injectivity scaling, and Mayer-Vietoris Betti bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including fact_pos, euler_le_betti_sum, and essvol_scale_floor (ALL_ZERO_BAD)
