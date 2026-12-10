# A lower bound for the Turan number of K_{3,5} (`arXiv:2612.09946`)

- **Cycle:** `#2762` | **Contrib:** `#22782` | **Sweep:** `#25218`
- **Opportunity ID:** `OPP-2026-12-09-25123`
- **Domain:** `Extremal Combinatorics, Turan Number of K_{3,5} Lower Bound (math.CO)`
- **Python Verifier (`-W error`):** [`verify_turan_k35_lower_bound.py`](./verify_turan_k35_lower_bound.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=09282e07bd687d770a5670ae7d78675228f3c2e9915cccb6afcd1f063d57788a`
- **Lean 4.36.0 Module:** [`lean/TuranK35LowerBound.lean`](./lean/TuranK35LowerBound.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Livinsky K_{3,5} leading constant cubed 432/3125 > 1/8, F_5 anisotropic quadric <= 2 line intersections, and Fano PG(2,2) 21-edge K_{2,2}-free incidence.

- Verified 3 exact-Q/Z suites covering Livinsky K_{3,5} constant 432/3125, exhaustive F_5^2 quadric-line incidences (<=2), and PG(2,2) K_{2,2}-freedom
- Formalized 20 Init-only Lean 4.36.0 theorems including livinsky_beats_half_cube, quadLineEval_diff_step, and line_meets_quad_sum_roots (ALL_ZERO_BAD)
