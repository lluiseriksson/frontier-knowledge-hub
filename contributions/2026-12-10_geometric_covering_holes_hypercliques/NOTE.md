# Exact Geometric Covering via Holes and Hypercliques (`arXiv:2612.09663`)

- **Cycle:** `#2861` | **Contrib:** `#23251` | **Sweep:** `#25762`
- **Opportunity ID:** `OPP-2026-12-10-25667`
- **Domain:** `Computational Geometry & Exact Algorithms, Cover Polynomials (cs.CG)`
- **Python Verifier (`-W error`):** [`verify_geometric_covering_holes.py`](./verify_geometric_covering_holes.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=dbb82c5054e1910ad4770ea68f883fa83b16adb6b0447b365ff598c4f3fcb5ef`
- **Lean 4.36.0 Module:** [`GeometricCoveringHoles.lean`](./GeometricCoveringHoles.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact equivalence of brute-force, inclusion-exclusion, and 3-partite hole trace tr(M_AB * M_BC * M_CA) cover polynomials, eq:plc-recurrence, and Fano 6/7 exponent gain.

- Verified 3 exact combinatorial suites covering 7-element 3-partite hole matrix traces, 6-point collinear Point Line Cover recurrence, and 61/84 Fano thresholds
- Formalized 20 Init-only Lean 4.36.0 theorems including plc_recurrence_factor_nonneg, trace_2x2_cyclic_ab, and rational_beats_real_line_cover (ALL_ZERO_BAD)
