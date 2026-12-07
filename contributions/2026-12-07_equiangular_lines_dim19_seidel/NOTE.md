# Cycle #1340 — Equiangular Lines in Dimension 19 and the Lattice of a Seidel Matrix

- **Source:** [arXiv:2612.07140](https://arxiv.org/abs/2612.07140) (`math.CO` / `math.MG`)
- **Authors:** Gary Greaves, Huu An Phan, Haoran Zhu
- **Scope:** Zero-float exact verification of $N(19) = 72$, exact 73rd-degree Seidel candidate polynomials `(x+5)^54(x-9)^2(x-12)(x-15)^16` and `(x+5)^54(x-8)(x-11)^2(x-15)^16`, trace invariants ($\mathrm{tr}(S)=0, \mathrm{tr}(S^2)=5256, 6 \mid \mathrm{tr}(S^3)$), Lemma `lem:triple-bounds` Cauchy–Schwarz & $z_i = \theta_i(\theta_i+1) \ge -1/4$ bounds, plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, zero float): [`verify_equiangular_lines_dim19_seidel.py`](verify_equiangular_lines_dim19_seidel.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`EquiangularLinesDim19Seidel.lean`](lean/EquiangularLinesDim19Seidel.lean)
