# A Formal Theory of Algebraic Field Extensions: Constructive Lean 4 Universal Field-Tower Strict Growth proving composing two nontrivial finite field extensions `[F : K] = d1 >= 2` and `[L : F] = d2 >= 2` yields total tower degree `d1 * d2` strictly exceeding both `d1` and `d2` and at least `4`

- **Original Paper:** David M. Russinoff, [arXiv:2612.05741](https://arxiv.org/abs/2612.05741)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0c76df2ed0895785`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_alg_field_ext.py`](src/verify_alg_field_ext.py), [`lean/AlgFieldExt.lean`](lean/AlgFieldExt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

David M. Russinoff ([arXiv:2612.05741](https://arxiv.org/abs/2612.05741), *A Formal Theory of Algebraic Field Extensions*) study A Formal Theory of Algebraic Field Extensions.

## Our Verified Contribution

1. **Universal Field-Tower Strict Growth proving composing two nontrivial finite field extensions `[F : K] = d1 >= 2` and `[L : F] = d2 >= 2` yields total tower degree `d1 * d2` strictly exceeding both `d1` and `d2` and at least `4` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Algebraic Field-Extension Tower-Law Degree Multiplicativity Bound) (Python `0/0/0`, `0c76df2ed0895785`):** exact-Q/integer verification.
