# Sketched tangential rational Krylov methods for large Sylvester and Riccati equations: Constructive Lean 4 Universal Krylov-sketching speedup proving projecting `1 <= K` rational Krylov basis vectors onto a compressed sketch dimension `s < N` strictly reduces inner-product work (`s * K < N * K`)

- **Original Paper:** Fei Xue, Tianqi Zhang, [arXiv:2612.00955](https://arxiv.org/abs/2612.00955)
- **Date (UTC):** 2026-12-04T12:05:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6e320b7a0c19dc86`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_krylov_sketch_dim.py`](src/verify_krylov_sketch_dim.py), [`lean/KrylovSketchDim.lean`](lean/KrylovSketchDim.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fei Xue, Tianqi Zhang ([arXiv:2612.00955](https://arxiv.org/abs/2612.00955), *Sketched tangential rational Krylov methods for large Sylvester and Riccati equations*) study Sketched tangential rational Krylov methods for large Sylvester and Riccati equations.

## Our Verified Contribution

1. **Universal Krylov-sketching speedup proving projecting `1 <= K` rational Krylov basis vectors onto a compressed sketch dimension `s < N` strictly reduces inner-product work (`s * K < N * K`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sketched Tangential Rational-Krylov Subspace-Projection Dominance) (Python `0/0/0`, `6e320b7a0c19dc86`):** exact-Q/integer verification.
