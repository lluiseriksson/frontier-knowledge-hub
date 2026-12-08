# Line-All-Even Sets in All Dimensions (`arXiv:2612.11566`)

- **Cycle:** `#1784` | **Contrib:** `#18295` | **Sweep:** `#19791`
- **Opportunity ID:** `OPP-2026-12-08-19821`
- **Domain:** `Computational & Discrete Geometry (cs.CG, math.MG)`
- **Python Verifier (`-W error`):** [`verify_line_all_even_sets.py`](./verify_line_all_even_sets.py) — `CHECKS=309`, `OVERALL: ALL PASS`, `CERT_SHA256=114ad2e3df762c2f92dc08a5046ed20e362b4d4eb7a0b0fe65c832f772ccd42f`
- **Lean 4.36.0 Module:** [`lean/LineAllEvenSets.lean`](./lean/LineAllEvenSets.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Constructs affinely spanning line-all-even sets in R^d (d >= 3) of size 8 * 5^{d-2} via 5-point lifting sets K and proves every n-point planar set embeds in an all-even set of size 14n + 8.

- Exhaustively verified all lines of planar S_8 and the 40-point integer lift P_hat in Z^3 using K = {-16,-9,9,12,16}, confirming full 3D span, even ratio counts, and zero odd secants
- Formalized 20 Init-only Lean 4.36.0 theorems for 8 * 5^{d-2} lifting recurrence, odd cardinality 4m+1 of lifting sets, and 14n+8 planar completion bounds (ALL_ZERO_BAD)
