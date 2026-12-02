# Sweep #468 — P-Generalized Determinant Moore-Penrose Inverse Over Quaternions: Constructive H(Z) Ring, 2x2 Hermitian Adjugate & Exact 2x2/3x3 H(Q) Penrose Audit (`arXiv:2612.01799`)

- **Date (UTC):** 2026-12-02T22:32:01Z
- **Original author(s):** Jiale Gao & Qing-Wen Wang ([arXiv:2612.01799](https://arxiv.org/abs/2612.01799))
- **Contribution:** `contributions/2026-12-02_quaternion-p-determinant-moore-penrose-adjugate-and-faddeev-audit-lean` (#451)
- **Verification:** Python `0/0/0` (`537ae1128603b2e7`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Constructive Quaternion Ring, 2x2 Hermitian Adjugate & Zero-Axiom Penrose Cert (Lean 4 `4/4`, `0 Classical.choice`, `1` axiom-free):** proves `(p*q)^* = q^* * p^*`, `p * p^* = N(p)`, `M * adj(M) = (a*d - N(q))*I_2`, and certifies all 4 Penrose equations on both full-rank (`det_P = 5`) and singular rank-1 (`det_P = 0, tr = 8`) 2x2 quaternion matrices with zero axioms.
  - **Exact `H(Q)` 2x2 & 3x3 Principal-Minor Cayley-Hamilton & Moore-Penrose Audit (`0/0/0`):** verifies 100 Euler 4-square norm pairs and all 4 Penrose equations across 2x2 (ranks 2, 1) and 3x3 (ranks 3, 2) non-commutative quaternion matrices.
