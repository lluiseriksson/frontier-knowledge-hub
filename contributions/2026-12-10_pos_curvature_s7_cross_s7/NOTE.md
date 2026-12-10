# Positive sectional curvature on S^7 x S^7 and Riemannian submersions onto a factor (`arXiv:2612.08416`)

- **Cycle:** `#3322` | **Contrib:** `#25907` | **Sweep:** `#28893`
- **Opportunity ID:** `OPP-2026-12-10-28798`
- **Domain:** `Differential Geometry (math.DG)`
- **Python Verifier (`-W error`):** [`verify_pos_curvature_s7_cross_s7.py`](./verify_pos_curvature_s7_cross_s7.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5644305380f7602a8685126e555d1b08bc3e69fc261079d930dbd33ecaee2452`
- **Lean 4.36.0 Module:** [`PosCurvatureS7CrossS7.lean`](./PosCurvatureS7CrossS7.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 4x4 quaternion Clifford anticommutation L_a L_b + L_b L_a = -2<a,b> I (eq:left-clifford), principal bracket positivity c1 + c2 - 2 c1 c2 = c1(1-c2) + (1-c1)c2 >= 0 (eq:principal-bracket), and Cheeger background cometric 20/3 on dim-14 S^7 x S^7.

- Verified 3 exact-Q Hopf-conjecture geometry suites confirming quaternion Clifford algebra, principal bracket factorization, and Cheeger cometric 20/3
- Formalized 20 Init-only Lean 4.36.0 theorems including principal_bracket_identity, principal_bracket_nonneg, and cometric_scaled_pos (ALL_ZERO_BAD)
