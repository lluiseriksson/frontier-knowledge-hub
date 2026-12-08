# Sweep #19791 — Line-All-Even Sets in All Dimensions (`arXiv:2612.11566`, Cycle #1784)

- **Date:** 2026-12-08
- **Paper:** *Line-All-Even Sets in All Dimensions*, `arXiv:2612.11566` (`Computational & Discrete Geometry (cs.CG, math.MG)`)
- **Contribution:** [#18295 — `contributions/2026-12-08_line_all_even_sets/NOTE.md`](../contributions/2026-12-08_line_all_even_sets/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19821` | **Verifier SHA-256:** `114ad2e3df762c2f92dc08a5046ed20e362b4d4eb7a0b0fe65c832f772ccd42f`
- **Verification:** **CLEAN PASS** — `python -W error verify_line_all_even_sets.py` -> `CHECKS=309`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LineAllEvenSets.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Exhaustively verified all lines of planar S_8 and the 40-point integer lift P_hat in Z^3 using K = {-16,-9,9,12,16}, confirming full 3D span, even ratio counts, and zero odd secants
- Formalized 20 Init-only Lean 4.36.0 theorems for 8 * 5^{d-2} lifting recurrence, odd cardinality 4m+1 of lifting sets, and 14n+8 planar completion bounds (ALL_ZERO_BAD)
