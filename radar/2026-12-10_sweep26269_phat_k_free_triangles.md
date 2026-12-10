# Sweep #26269 — The maximum number of triangles in Phat_k-free graphs (`arXiv:2612.09525`, Cycle #2923)

- **Date:** 2026-12-10
- **Paper:** *The maximum number of triangles in Phat_k-free graphs*, `arXiv:2612.09525` (`Extremal Graph Theory & Combinatorics (math.CO)`)
- **Contribution:** [#23688 — `contributions/2026-12-10_phat_k_free_triangles/NOTE.md`](../contributions/2026-12-10_phat_k_free_triangles/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26174` | **Verifier SHA-256:** `cc49f134b737037d30a7af32ec61dd83abf9aced39fa8522a915ffa12797b44f`
- **Verification:** **CLEAN PASS** — `python -W error verify_phat_k_triangles.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PhatKFreeTriangles.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact combinatorial suites enumerating triangles in qK_{k-1} + K_r graphs and testing integer-exact eq:construction-count & optimal j across k=4..13
- Formalized 20 Init-only Lean 4.36.0 theorems including mod4_r0_cleared..mod4_r3_cleared and k4_r0_exact_match..k4_r3_exact_match (ALL_ZERO_BAD)
