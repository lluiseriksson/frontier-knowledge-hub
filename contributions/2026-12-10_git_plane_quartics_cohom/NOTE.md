# The space of GIT-stable plane quartic curves: cohomology ring, natural maps and comparison with nodal quartics (`arXiv:2612.08882`)

- **Cycle:** `#3167` | **Contrib:** `#25422` | **Sweep:** `#28293`
- **Opportunity ID:** `OPP-2026-12-10-28198`
- **Domain:** `Algebraic Geometry (math.AG)`
- **Python Verifier (`-W error`):** [`verify_git_plane_quartics_cohom.py`](./verify_git_plane_quartics_cohom.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=eb0887d09ad6b95dd7d869e4e50507b1760deac58c4269efb7078a8b0baf1a6c`
- **Lean 4.36.0 Module:** [`GitPlaneQuarticsCohom.lean`](./GitPlaneQuarticsCohom.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Betti table total rank 14 and vanishing Euler characteristic chi(U/C^x) = 7 - 7 = 0 Sec1-introduction, moduli dimension dim Sym^4(C^3) - 9 = 6, and supercommutative degree-16 skew relations.

- Verified 3 exact cohomology-ring suites confirming zero Euler characteristic of U/C^x, genus-3 moduli dim 6, and graded skew-commutativity of k_7, k'
- Formalized 20 Init-only Lean 4.36.0 theorems including quartic_euler_char_zero, sym4_moduli_dimension_six, and serre_tate_twist_additive (ALL_ZERO_BAD)
