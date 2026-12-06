# Sweep #11907 — Shifted Symplectic and Derived Lagrangian Geometry by Examples (`arXiv:2510.04625`, Cycle #1020)

- **Date:** 2026-12-06
- **Paper:** *Shifted Symplectic Geometry by Examples*, `arXiv:2510.04625` (`Derived Algebraic Geometry, Shifted Symplectic & Poisson Geometry`)
- **Contribution:** [#11176 — `contributions/2026-12-06_calaque_ronchi_shifted_symplectic/NOTE.md`](../contributions/2026-12-06_calaque_ronchi_shifted_symplectic/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11937` | **Lemma ID:** `LEM-2026-12-06-333316379`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_calaque_ronchi_shifted_symplectic.py`, `-W error`, 19 checks: exact Q cochain complexes, (-1)-shifted critical locus rank-nullity & Lagrangian T^*[n] isotropy checks) + Lean 4.36.0 (`CalaqueRonchiShiftedSymplectic.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `7d18fd05de8383e69a5aa4cb1d77e174ca460af87f5ab7f61bf4990bc2b4ee12`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Explicit Shifted Symplectic Dictionary: bridges derived stacks and Poisson geometry across 0, +1 (Xu groupoids), +2 (Courant), and -1 (derived critical loci / AKSZ).
- Derived Lagrangians & Moment Reduction: expresses classical Hamiltonian moment maps and Lagrangian intersections as homotopy-isotropic exact triangles.
