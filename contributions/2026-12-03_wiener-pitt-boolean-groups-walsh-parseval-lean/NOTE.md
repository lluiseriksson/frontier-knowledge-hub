# Wiener-Pitt Sets for Compact Boolean Groups: Constructive Lean 4 Universal F_2^2 Parseval Identity, F_2 Convolution Theorem & Zero-Axiom [] 64-Pair Walsh F_2^3 Orthogonality Kernel

- **Original Paper:** Przemyslaw Ohrysko, Tom Sanders, Michal Wojciechowski, [arXiv:2612.03824](https://arxiv.org/abs/2612.03824)
- **Date (UTC):** 2026-12-03T09:22:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a1f4f16055b3edd6`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_wiener_pitt_boolean_groups.py`](src/verify_wiener_pitt_boolean_groups.py), [`lean/WienerPittBooleanGroups.lean`](lean/WienerPittBooleanGroups.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Przemyslaw Ohrysko, Tom Sanders, and Michal Wojciechowski ([arXiv:2612.03824](https://arxiv.org/abs/2612.03824), *Wiener-Pitt sets for compact Boolean groups*) investigate Wiener-Pitt phenomena and spectral behavior in measure algebras of compact Boolean groups.

## Our Verified Contribution

1. **Universal `F_2^2` Parseval/Plancherel Identity, Universal `F_2` Convolution-to-Multiplication Theorem & Zero-Axiom `[]` 64-Pair Walsh `F_2^3` Orthogonality Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively `sum_{chi} |mu^hat(chi)|^2 = 4*sum |mu(x)|^2` on `F_2^2` and `(mu*nu)^hat = mu^hat * nu^hat` on `F_2`, and exhaustively certifies all `64` Walsh character inner products on `F_2^3` with zero axioms.
2. **Exact `F_2^3` Walsh Convolution, Parseval, `L^1` Spectral Bound & Haar Subgroup Idempotent Audit (Python `0/0/0`):** verifies exact convolution theorem, `||mu^hat||_infty <= ||mu||_1`, and subgroup Haar idempotent spectrum `{0, 1}`.
