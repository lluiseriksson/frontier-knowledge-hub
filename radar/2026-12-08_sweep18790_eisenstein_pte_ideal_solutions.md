# Sweep #18790 — 75 Size-9 Eisenstein PTE Solutions & Infinite Rank-2 Elliptic Family of Size 12 (`arXiv:2612.08505`, Cycle #1673)

- **Date:** 2026-12-08
- **Paper:** *Ideal solutions in the Prouhet--Tarry--Escott problem over the Eisenstein integers*, `arXiv:2612.08505` (`Diophantine Analysis, Additive Number Theory & Elliptic Curves (math.NT)`)
- **Contribution:** [#17523 — `contributions/2026-12-08_eisenstein_pte_ideal_solutions/NOTE.md`](../contributions/2026-12-08_eisenstein_pte_ideal_solutions/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18820` | **Lemma ID:** `LEM-2026-12-08-333317032`
- **Verification:** **CLEAN PASS** — python -W error verify_eisenstein_pte_ideal_solutions.py -> CHECKS=245/245, OVERALL: ALL PASS; lean -DwarningAsError=true EisensteinPteIdealSolutions.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `1f0ba61d6c5dce3bcb29530e6235047c568137e2afe0b3481eef5ec771a82550`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Z[omega] verification of both classical Letac size-9 solutions, F_29 obstructions (eqnLocal29), and 9 three-fold symmetric size-9 Eisenstein solutions (degrees 1..8)
Exact Z[omega] verification of all 10 Table tblE12 and 3 rank-2 Table tblE12E six-fold symmetric size-12 solutions across ALL moments 1..11
Verification of eigenform Phi(U,V), discriminant Delta(F) = 680625, Cremona 330e2 model transformations, and 20 Init-only Lean 4.36.0 theorems
