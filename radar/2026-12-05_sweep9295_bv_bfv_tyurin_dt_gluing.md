# Sweep #9295 — BV-BFV Boundary Gluing for Tyurin Degenerations & Donaldson-Thomas Series (`arXiv:2612.00032`, Cycle #642)

- **Date:** 2026-12-05
- **Paper:** *BV-BFV Geometry and Donaldson-Thomas Theory (arXiv:2612.00032)*, `arXiv:2612.00032` (`Algebraic Geometry / Derived Symplectic & DT Theory`)
- **Contribution:** [#8961 — `contributions/2026-12-05_bv_bfv_tyurin_dt_gluing/NOTE.md`](../contributions/2026-12-05_bv_bfv_tyurin_dt_gluing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9325` | **Lemma ID:** `LEM-2026-12-05-333316001`
- **Verification:** **CLEAN PASS** — OVH Python (python -W error verify_bv_bfv_tyurin_dt_gluing.py) passed 27 exact Chern-class, Tyurin quintic two-resolution, MacMahon M(-q)^{-200} / conifold, and MNOP rational vertex checks (`CERT_SHA256=9514e19a5c54b5464f469f7f9da812d5127bb299a6cf3d5608d359f3c4d24873`); Lean 4.36.0 (`BvBfvTyurinDtGluing.lean`) typechecked 20 theorems cleanly with -DwarningAsError=true and 0 forbidden axioms. (SHA-256 `9514e19a5c54b5464f469f7f9da812d5127bb299a6cf3d5608d359f3c4d24873`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Checked smooth quartic (-56), K3 (24), genus-51 degree-20 curve (-100), and both quintic Tyurin small resolutions hitting exact exponent -200 with exact MacMahon coefficients to q^8 (27 checks).
Verified resolved conifold DT expansion M(-q)^2 prod (1-(-q)^k Q)^k and exact Q(a,b,c) MNOP straight-vertex cancellation V_0 + V_1 == T_lambda(b,c) across five partitions.
Lean 4 BvBfvTyurinDtGluing.lean typechecked 20 theorems cleanly (0 bad axioms, CERT_SHA256 9514e19a5c54b5464f469f7f9da812d5127bb299a6cf3d5608d359f3c4d24873).
