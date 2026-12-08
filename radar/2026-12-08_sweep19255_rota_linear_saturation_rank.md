# Sweep #19255 — Cyclic Linear Saturation (k >= ceil(n/2)), Twofold Even-Rank Density & AT Parity (`arXiv:2612.11180`, Cycle #1693)

- **Date:** 2026-12-08
- **Paper:** *Linear saturation for Rota's basis conjecture in every rank, and two copies in almost every even rank*, `arXiv:2612.11180` (`Combinatorics, Matroid Theory & Representation Theory (math.CO, math.NT)`)
- **Contribution:** [#17864 — `contributions/2026-12-08_rota_linear_saturation_rank/NOTE.md`](../contributions/2026-12-08_rota_linear_saturation_rank/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19285` | **Lemma ID:** `LEM-2026-12-08-333317052`
- **Verification:** **CLEAN PASS** — python -W error verify_rota_linear_saturation_rank.py -> CHECKS=246/246, OVERALL: ALL PASS; lean -DwarningAsError=true RotaLinearSaturationRank.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `b10f22d4c693f39ff48eab98c5af3fcd74e537856468e0823d444d2a9f78de87`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact verification of Theorem A cyclic window colour completeness in Z/(kn) for k >= ceil(n/2) across ranks n=1..24 and exact order-4 Latin-square parity count (AT(4) != 0, E_4+O_4=24)
Verification of Theorem C prime-gap coverage n^2-(n-1)s >= n(P-1) (n=2..119), online winding omission bounds floor((n-1)^2/4), and Table 1 reduced denominators <= n-1
Formalized ceilHalf parity bounds, cyclic mod-n invariance, ordinary defect label conservation, and Levi-Civita 2x2 antisymmetry across 20 Lean 4.36.0 theorems
