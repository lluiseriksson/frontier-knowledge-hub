# Sweep #5185 — Refinements of Bernstein-Kushnirenko after Philippon & Sombra (`arXiv:2612.05084`, Cycle #374)

- **Date:** 2026-12-04
- **Paper:** *Refinements of Bernstein-Kushnirenko estimate after Philippon and Sombra*, `arXiv:2612.05084` (`math.AG / math.CO`)
- **Contribution:** [#5039 — `contributions/2026-12-04_philippon_sombra_bkk/NOTE.md`](../contributions/2026-12-04_philippon_sombra_bkk/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5210` | **Lemma ID:** `LEM-2026-12-04-333315734`
- **Verification:** **CLEAN PASS** — python -W error verify_philippon_sombra_bkk.py (OVERALL: ALL PASS, ZERO floats; O(N*F) exact 3D integer convex-hull mixed volume MV3=3 on ex:ps:1, 5-2=3 defect, 6 Sylvester resultant cross-checks, 25 ND/NP + 10 toric-bundle checks) + Lean 4.36.0 (20/20 theorems, 0 sorry, 0 warnings, 0 Classical.choice). (SHA-256 `b80b67bff224fe7b85506a46b200aa62b5aa679be04fe524eaebcecc279f7b5d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact O(N*F) integer 3D hull polarization verifies lifted MV_3(Q1,Q2,Q3)=3 == MV_2-M_{2,1,nu}=5-2, and algebraic elimination on ex:ps:1 reveals 4y^3-12y^2-15y-4 = (2y+1)^2(y-4) (multiplicity 2+1=3 in k* x (k \ {1})).
6/6 Theorem 1 vs exact Sylvester resultant cross-checks (4 primitive + 2 non-primitive unique-factor), 25 ND/NP checks, and 10 toric-bundle intersection identities verified + 20 Lean 4.36.0 theorems [6,440/6,440].
