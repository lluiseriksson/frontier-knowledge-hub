# Sweep #6071 — 5d Coulomb Branch Seifert Cones & Rank 2/3 SCFT Singularities (`arXiv:2612.06085`, Cycle #441)

- **Date:** 2026-12-05
- **Paper:** *From 5d Coulomb branch to isolated singularities: rank two and three SCFTs*, `arXiv:2612.06085` (`hep-th`)
- **Contribution:** [#5895 — `contributions/2026-12-05_coulomb_singularities/NOTE.md`](../contributions/2026-12-05_coulomb_singularities/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6096` | **Lemma ID:** `LEM-2026-12-05-333315801`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `88218fc0d4d374e489ddb35f6a7c68965e93eaec3d5ab91b25d17a127228e358`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact Riemann-Roch Hilbert series for Rank-1 d=1..9, Rank-2 #45 (Sp(2)+7F, D^2=5/4) and #39 (D^2=4/3), plus Table t:summary totals (64 rank-2, 264 rank-3).
Certified all 65 binomials, 14 Z_7 Hilbert basis generators, 3 Table t:toric1 gradings, and 1-form minor gcd=7 (Z_7) for Rank-3 #1 C^3/Z_7(1,1,5).
Computed local Milnor mu=41, Tjurina tau=38 (< mu), Higgs dim d_H=24 for Rank-2 E_6 (#55) vs naive mu=40 via multi-cutoff Nakayama elimination over F_101, plus 20 zero-axiom Lean 4.36.0 theorems.
