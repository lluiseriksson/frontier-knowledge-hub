# The maximum number of triangles in Phat_k-free graphs (`arXiv:2612.09525`)

- **Cycle:** `#2923` | **Contrib:** `#23688` | **Sweep:** `#26269`
- **Opportunity ID:** `OPP-2026-12-10-26174`
- **Domain:** `Extremal Graph Theory & Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_phat_k_triangles.py`](./verify_phat_k_triangles.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=cc49f134b737037d30a7af32ec61dd83abf9aced39fa8522a915ffa12797b44f`
- **Lean 4.36.0 Module:** [`PhatKFreeTriangles.lean`](./PhatKFreeTriangles.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Chakraborti-Chen P_k-free clique triangle enumeration thm:triangles-path, exact integer integrity and j-optimality of the Phat_k extremal count eq:construction-count across k = 4..13, and floor(n^2/8) identities for k in {4,5}.

- Verified 3 exact combinatorial suites enumerating triangles in qK_{k-1} + K_r graphs and testing integer-exact eq:construction-count & optimal j across k=4..13
- Formalized 20 Init-only Lean 4.36.0 theorems including mod4_r0_cleared..mod4_r3_cleared and k4_r0_exact_match..k4_r3_exact_match (ALL_ZERO_BAD)
