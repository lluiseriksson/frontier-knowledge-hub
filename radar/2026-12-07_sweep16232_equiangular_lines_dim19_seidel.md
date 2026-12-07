# Sweep #16232 — Equiangular Lines in Dimension 19 & N(19)=72 (`arXiv:2612.07140`, Cycle #1340)

- **Date:** 2026-12-07
- **Paper:** *Equiangular lines in dimension 19 and the lattice of a Seidel matrix*, `arXiv:2612.07140` (`math.CO/math.MG`)
- **Contribution:** [#15185 — `contributions/2026-12-07_equiangular_lines_dim19_seidel/NOTE.md`](../contributions/2026-12-07_equiangular_lines_dim19_seidel/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16262` | **Lemma ID:** `LEM-2026-12-07-333316699`
- **Verification:** **CLEAN PASS** — 1414/1414 exact integer Seidel polynomial, trace, and Cauchy-Schwarz triple checks pass (SHA-256 `93b2c52cadded0b59c5940de3b42a0cd726f663dff9212b4b0e0aa643586172b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified exact 73rd-degree candidate characteristic polynomials (x+5)^54(x-9)^2(x-12)(x-15)^16 and (x+5)^54(x-8)(x-11)^2(x-15)^16: tr(S)=0, tr(S^2)=73*72=5256, x^71 coeff=-2628, 6 | tr(S^3).
- Exhaustively enumerated all 705 multiplicity quadruples (a,b,c,k) satisfying cross-multiplied Lemma lem:triple-bounds Cauchy-Schwarz & z_i >= -1/4 inequalities, including k=1 equality at (a,c)=(2,2).
- Verified 4*(t*(t+1))+1 = (2t+1)^2 >= 0 across exact rational Fraction grid.
