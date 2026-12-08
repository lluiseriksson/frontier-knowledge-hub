# Sweep #18724 — Vandermonde Power-Basis Monogenicity Criterion, S_3 Witness & Even-Dihedral Parity Obstruction (`arXiv:2612.09737`, Cycle #1607)

- **Date:** 2026-12-08
- **Paper:** *The Structure of Character Rings*, `arXiv:2612.09737` (`Representation Theory, Finite Groups & Algebraic Number Theory (math.RT, math.AC)`)
- **Contribution:** [#17457 — `contributions/2026-12-08_character_rings_monogenicity/NOTE.md`](../contributions/2026-12-08_character_rings_monogenicity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18754` | **Lemma ID:** `LEM-2026-12-08-333316966`
- **Verification:** **CLEAN PASS** — python -W error verify_character_rings_monogenicity.py -> CHECKS=55/55, OVERALL: ALL PASS; lean -DwarningAsError=true CharacterRingsMonogenicity.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `3be6a94c2c5dff9416a42e8486c72b65b018735d8922a1bb55daf771d10c0070`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact integer character-table row orthogonality T_G * M * T_G^T == |G|*I and determinant law |det T_G|^2 == prod(|G|/|C_j|) verified explicitly for S_3 (36), D_4 (4096), and V_4 (256)
Constructive Vandermonde power-basis witness for S_3 standard 2D character [2,-1,0] proving |Van| = 6 = |det T_{S_3}| and |det A_rho| = 1 (monogenic mu(S_3) = 1)
Exhaustive parity obstruction proof showing even dihedral D_{2m} forbids mu = 1, plus partition bound p(n) >= 2^{floor(sqrt(n))-1} across n=1..15 explaining mu(S_n) > 1 for n >= 4
