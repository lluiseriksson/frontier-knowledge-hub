# Sweep #5174 — Tetrahedral Chiral Coarsening (`arXiv:2612.05974`, Cycle #363)

- **Date:** 2026-12-04
- **Paper:** *Coarsening of Emergent Chiral Order in a Frustrated Triangular-Lattice Magnet*, `arXiv:2612.05974` (`cond-mat.stat-mech`)
- **Contribution:** [#5028 — `contributions/2026-12-04_tetrahedral_chiral_coarsening/NOTE.md`](../contributions/2026-12-04_tetrahedral_chiral_coarsening/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5199` | **Lemma ID:** `LEM-2026-12-04-333315723`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float Q(sqrt(2),sqrt(3)) first-principles Hessian & O(p^4) perturbation verifier (SHA-256 `5d5372a27c401eafcebfb0e0c0f63c5462c42e2f1ab66bee51d5d9ff4ad47971`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Re-derived D=(2J+32K/3)I_2 and all 2x2 Hessian blocks A_{1..3}, B_{1..3}, C_{1..3} from first principles over exact Q(sqrt(2),sqrt(3)) using all bonds and 3 diamond-plaquette orientations.
- Verified 4-sector parity block decomposition and k=0 spectrum {0^3, (32K/3)^2, [16(J+4K)/3]^3}.
- Verified O(p^2) eigenvalues {-2K, J-2K/3} and O(p^4) degenerate perturbation branches lambda_< and lambda_> with exact +/-(7K/72+J/96)*cos(6*theta) anisotropy (3 parameter sets).
