# Differential algebra and rational torsion points on abelian varieties (`arXiv:2612.08671`)

- **Cycle:** `#3244` | **Contrib:** `#25499` | **Sweep:** `#28370`
- **Opportunity ID:** `OPP-2026-12-10-28275`
- **Domain:** `Algebraic Geometry / Logic / Number Theory (math.AG; math.LO; math.NT)`
- **Python Verifier (`-W error`):** [`verify_abelian_torsion_diff_alg.py`](./verify_abelian_torsion_diff_alg.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9c4107c9cc71bb9ba1ffbe18279ae8f90b7057dc5a1f574f6516701223b6129f`
- **Lean 4.36.0 Module:** [`AbelianTorsionDiffAlg.lean`](./AbelianTorsionDiffAlg.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies abelian quotient torsion exponent monotonicity 16*(g-g0)+8*g0 <= 16*g and 2*g0+8*(g-g0) <= 8*g (thm:main), exact 3x3 differential Wronskian linear independence criterion det = 2 vs det = 0 (lem:wr-lin-dep), and Bezout-volume / height-degree bounds (lem:ht-containment).

- Verified 3 exact-Q differential-algebraic suites confirming quotient exponent bounds across g <= 5, Wronskian independence/dependence determinants, and scaling factor 12 with height-degree product 5184
- Formalized 20 Init-only Lean 4.36.0 theorems including mixed_volume_scaling_pos, zero_trace_quotient_dim, and linear_dependence_wronskian_zero (ALL_ZERO_BAD)
