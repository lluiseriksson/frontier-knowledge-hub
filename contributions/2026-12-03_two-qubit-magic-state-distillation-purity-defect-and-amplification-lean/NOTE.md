# Two-Qubit Stabilizer Magic-State Distillation: Constructive Lean 4 Exact Purity-Defect Factorization, z-Amplification & Clifford S-Gate Covariance

- **Original Paper:** Yiding Zhang & Yunzhe Zheng, [arXiv:2612.01970](https://arxiv.org/abs/2612.01970)
- **Date (UTC):** 2026-12-03T01:47:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ddcf29eb865d27cc`), Lean 4.36.0 `5/5` (`0 Classical.choice`)
- **Files:** [`src/verify_two_qubit_magic_distillation.py`](src/verify_two_qubit_magic_distillation.py), [`lean/TwoQubitMagicDistillation.lean`](lean/TwoQubitMagicDistillation.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yiding Zhang and Yunzhe Zheng ([arXiv:2612.01970](https://arxiv.org/abs/2612.01970)) analyze two-qubit stabilizer magic-state distillation via the projector `P = (I + Z⊗Z)/2`, deriving the post-selected single-qubit Bloch map `(x', y', z') = ((x^2-y^2)/(1+z^2), 2xy/(1+z^2), 2z/(1+z^2))`.

## Our Verified Contribution

1. **Exact Purity-Defect Factorization, Bloch-Ball Preservation, Strict `z`-Amplification & Clifford Covariance (Lean 4 `5/5`, `0 Classical.choice`):** In homogeneous rational Bloch coordinates `(x, y, z, r) ↦ (x^2-y^2, 2xy, 2zr, r^2+z^2)`, proves constructively: (a) `purityDefect(distill v) = purityDefect(v) * (r^2 + x^2 + y^2 - z^2)` (pure-state & Bloch-ball preservation); (b) `z' r - z r' = z (r - z)(r + z)`, certifying strict `z`-amplification for all `0 < z < r`; and (c) exact Clifford `S`-gate covariance `(x, y, z) ↦ (-y, x, z)` maps `(x', y', z') ↦ (-x', -y', z')` (Pauli `Z`).
2. **215-State Exact `4×4` `Q(i)` Density-Matrix Audit (Python `0/0/0`):** Independently constructs `ρ ⊗ ρ` and projects via `P = (I + Z⊗Z)/2` over exact `Q(i)`, confirming all 215 Bloch updates, 2 pure-state invariances, and 107 strict `z`-amplifications.
