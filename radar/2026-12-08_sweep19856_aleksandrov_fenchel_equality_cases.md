# Sweep #19856 — The equality cases of the Aleksandrov--Fenchel inequality (`arXiv:2612.11359`, Cycle #1849)

- **Date:** 2026-12-08
- **Paper:** *The equality cases of the Aleksandrov--Fenchel inequality*, `arXiv:2612.11359` (`Convex & Metric Geometry (math.MG)`)
- **Contribution:** [#18360 — `contributions/2026-12-08_aleksandrov_fenchel_equality_cases/NOTE.md`](../contributions/2026-12-08_aleksandrov_fenchel_equality_cases/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19886` | **Verifier SHA-256:** `eaa4025e6742baaab154535caa2e9f6c349748d0b707724d92f01c0e39efb3d2`
- **Verification:** **CLEAN PASS** — `python -W error verify_aleksandrov_fenchel_equality_cases.py` -> `CHECKS=32`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AleksandrovFenchelEqualityCases.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q 3D box mixed volumes, Aleksandrov-Fenchel discriminants >= 0, homothetic equality V_3^2 = V_KK V_LL, stability recursion K_{j+1}, and binom(3,1) subspace reduction
- Formalized 20 Init-only Lean 4.36.0 theorems for stability recursion strict growth, homothetic discriminant vanishing, and 2D mixed-box AF non-negativity (ALL_ZERO_BAD)
