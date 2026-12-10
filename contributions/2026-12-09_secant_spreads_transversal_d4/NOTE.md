# Secant spreads and transversal closures: point-line operators beyond the plane (`arXiv:2612.09891`)

- **Cycle:** `#2790` | **Contrib:** `#22810` | **Sweep:** `#25246`
- **Opportunity ID:** `OPP-2026-12-09-25151`
- **Domain:** `Combinatorial & Projective Geometry, Secant Spreads & D_4 Klein Points (math.CO, math.AG)`
- **Python Verifier (`-W error`):** [`verify_secant_spreads_d4.py`](./verify_secant_spreads_d4.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4a6c7f7c14e65d936fdc7b6999a24b3a542d288d1edb6106803d5bc97959c3e8`
- **Lean 4.36.0 Module:** [`lean/SecantSpreadsD4.lean`](./lean/SecantSpreadsD4.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies D_4 bisecant 6-spread partition of 12 Klein points, F_3 affine 36-incidence double count, and P^4 polar complementarity [4,3,2,1,0].

- Verified 3 exact combinatorial suites covering D_4 root system 6-line bisecant partition (12 pts), F_3 plane incidence balance (36), and P^4 polar dims
- Formalized 20 Init-only Lean 4.36.0 theorems including polarDim_complement_sum, orthDiagDot_eq_diff_sq, and secantPairs_step (ALL_ZERO_BAD)
