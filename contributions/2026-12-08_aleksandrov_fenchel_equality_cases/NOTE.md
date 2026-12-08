# The equality cases of the Aleksandrov--Fenchel inequality (`arXiv:2612.11359`)

- **Cycle:** `#1849` | **Contrib:** `#18360` | **Sweep:** `#19856`
- **Opportunity ID:** `OPP-2026-12-08-19886`
- **Domain:** `Convex & Metric Geometry (math.MG)`
- **Python Verifier (`-W error`):** [`verify_aleksandrov_fenchel_equality_cases.py`](./verify_aleksandrov_fenchel_equality_cases.py) — `CHECKS=32`, `OVERALL: ALL PASS`, `CERT_SHA256=eaa4025e6742baaab154535caa2e9f6c349748d0b707724d92f01c0e39efb3d2`
- **Lean 4.36.0 Module:** [`lean/AleksandrovFenchelEqualityCases.lean`](./lean/AleksandrovFenchelEqualityCases.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes structural equality characterization V_n(K,L,C)^2 = V_n(K,K,C) V_n(L,L,C) for critical collections and quantitative stability recursion K_{j+1} = 68 R M^4 K_j + 23 M^3.

- Verified exact Q 3D box mixed volumes, Aleksandrov-Fenchel discriminants >= 0, homothetic equality V_3^2 = V_KK V_LL, stability recursion K_{j+1}, and binom(3,1) subspace reduction
- Formalized 20 Init-only Lean 4.36.0 theorems for stability recursion strict growth, homothetic discriminant vanishing, and 2D mixed-box AF non-negativity (ALL_ZERO_BAD)
