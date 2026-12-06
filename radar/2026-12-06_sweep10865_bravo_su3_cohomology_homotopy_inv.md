# Sweep #10865 — Hochschild-Serre Split Formula & Pure Twisted H^1 Homotopy Invariance for SU_3(F[t]) (`arXiv:2604.03887`, Cycle #868)

- **Date:** 2026-12-06
- **Paper:** *Cohomology of special unitary groups and congruence subgroups*, `arXiv:2604.03887` (`Group Cohomology, Special Unitary P^1-Group Schemes & Twisted Homotopy Invariance`)
- **Contribution:** [#10316 — `contributions/2026-12-06_bravo_su3_cohomology_homotopy_inv/NOTE.md`](../contributions/2026-12-06_bravo_su3_cohomology_homotopy_inv/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10895` | **Lemma ID:** `LEM-2026-12-06-333316227`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_bravo_su3_cohomology_homotopy_inv.py`, `-W error`, 192 exact Hermitian 3x3 SU_3 torus/unipotent closure and congruence reduction checks, sha256 `7551d61a6c47cbc56fb79a7ed25159341c7a59b8fd59f4c0281c33260502110c`) + Lean 4.36.0 (`BravoSu3CohomologyHomotopyInv.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `7551d61a6c47cbc56fb79a7ed25159341c7a59b8fd59f4c0281c33260502110c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exact H^1 Hochschild-Serre splitting (Theorem main teo 0): decomposes H^1(SU_3(F[t]), M) via Gamma(t)^ab amalgamation and the split congruence sequence to PGL_2(F).
- Pure twisted homotopy invariance (Theorem main teo 1): proves Hom_{B(F)}(J, V) = 0 for every irreducible PGL_2(F)-representation V in char(F) = 0.
- Contrast with Knudson's SL_n(F[t]): SU_3(F[t]) exhibits zero extra adjoint-representation summand in H^1(-, Ad).
