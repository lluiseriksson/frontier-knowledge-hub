# Sweep #25218 — A lower bound for the Turan number of K_{3,5} (`arXiv:2612.09946`, Cycle #2762)

- **Date:** 2026-12-09
- **Paper:** *A lower bound for the Turan number of K_{3,5}*, `arXiv:2612.09946` (`Extremal Combinatorics, Turan Number of K_{3,5} Lower Bound (math.CO)`)
- **Contribution:** [#22782 — `contributions/2026-12-09_turan_k35_lower_bound/NOTE.md`](../contributions/2026-12-09_turan_k35_lower_bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25123` | **Verifier SHA-256:** `09282e07bd687d770a5670ae7d78675228f3c2e9915cccb6afcd1f063d57788a`
- **Verification:** **CLEAN PASS** — `python -W error verify_turan_k35_lower_bound.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TuranK35LowerBound.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q/Z suites covering Livinsky K_{3,5} constant 432/3125, exhaustive F_5^2 quadric-line incidences (<=2), and PG(2,2) K_{2,2}-freedom
- Formalized 20 Init-only Lean 4.36.0 theorems including livinsky_beats_half_cube, quadLineEval_diff_step, and line_meets_quad_sum_roots (ALL_ZERO_BAD)
