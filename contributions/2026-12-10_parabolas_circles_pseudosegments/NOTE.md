# Cutting Circles and Parabolas into Fewer Pseudosegments (`arXiv:2612.08300`)

- **Cycle:** `#3352` | **Contrib:** `#25937` | **Sweep:** `#28923`
- **Opportunity ID:** `OPP-2026-12-10-28828`
- **Domain:** `Combinatorics (math.CO); Computational Geometry (cs.CG)`
- **Python Verifier (`-W error`):** [`verify_parabolas_circles_pseudosegments.py`](./verify_parabolas_circles_pseudosegments.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=081490260a210f281469566d878b6cb596e7c17d4ae6d794292d70a7e45fb87e`
- **Lean 4.36.0 Module:** [`ParabolasCirclesPseudosegments.lean`](./ParabolasCirclesPseudosegments.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies sub-3/2 pseudosegment cutting exponent 13/9 with gap 1/18 below 3/2 (thm:main), bipartite curve-slab-cell convexity weighting (5/9)*1 + (4/9)*2 = 13/9, and explicit quadratic lens splitting at x = 0.

- Verified 3 exact-Q incidence-geometry suites confirming exponent 13/9 < 3/2, bipartite slab degree bound 543, and quadratic lens splitting
- Formalized 20 Init-only Lean 4.36.0 theorems including cutting_exponent_below_three_halves, parabola_pair_two_crossings, and vertical_decomposition_cells (ALL_ZERO_BAD)
