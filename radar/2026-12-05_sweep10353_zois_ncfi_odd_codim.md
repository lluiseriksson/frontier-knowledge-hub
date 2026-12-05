# Sweep #10353 — Odd-Codimension Noncommutative Foliation Invariant, Kronecker Rotations & Orbifold Hopf Values (`arXiv:2607.05430`, Cycle #801)

- **Date:** 2026-12-05
- **Paper:** *The Noncommutative Foliation Invariant (NCFI): extension to the odd codimension case and computed examples*, `arXiv:2607.05430` (`Noncommutative Geometry, Foliations & Cyclic Cohomology`)
- **Contribution:** [#9891 — `contributions/2026-12-05_zois_ncfi_odd_codim/NOTE.md`](../contributions/2026-12-05_zois_ncfi_odd_codim/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10383` | **Lemma ID:** `LEM-2026-12-05-333316160`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_zois_ncfi_odd_codim.py`, `-W error`, 131 exact weighted-orbifold/Kronecker-pairing/CPn-fibration checks, sha256 `711c98a1118a4635d44829237ab91ef7bfc91cf60fa6e8e7c3d67cfd35a2f8ec`) + Lean 4.36.0 (`ZoisNcfiOddCodim.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `711c98a1118a4635d44829237ab91ef7bfc91cf60fa6e8e7c3d67cfd35a2f8ec`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Odd-codimension NCFI extension: pairs odd transverse fundamental cyclic cocycles in HC^q with selected K_1-classes over holonomy groupoids.
- Irrational Kronecker sensitivity: computes Z(F_theta; [U]) = 0 for the Connes-Thom/Dirac longitudinal class vs 1 on transversal coordinate [V] in A_theta.
- Exact weighted orbifold benchmark: computes Z(F_{1,2,3}) = 7/3 for the non-fibrational weighted Hopf foliation of S^5 over P_orb(1,2,3).
