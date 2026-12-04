# A Singleton bound for codes with transversal non-Clifford gates, and a Tsfasman-Vlăduţ-Zink construction for large alphabets: Constructive Lean 4 Universal quantum Singleton consequence proving `k + 2 * (d - 1) <= n` implies both logical-rate admissibility (`k <= n`) and twice-distance redundancy bound (`2 * (d - 1) <= n - k`)

- **Original Paper:** Shiroman Prakash, [arXiv:2612.00424](https://arxiv.org/abs/2612.00424)
- **Date (UTC):** 2026-12-04T07:17:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`53c8a7870ace1857`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tvz_noncliff_sing.py`](src/verify_tvz_noncliff_sing.py), [`lean/TvzNoncliffSing.lean`](lean/TvzNoncliffSing.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shiroman Prakash ([arXiv:2612.00424](https://arxiv.org/abs/2612.00424), *A Singleton bound for codes with transversal non-Clifford gates, and a Tsfasman-Vlăduţ-Zink construction for large alphabets*) study A Singleton bound for codes with transversal non-Clifford gates, and a Tsfasman-Vlăduţ-Zink construction for large alphabets.

## Our Verified Contribution

1. **Universal quantum Singleton consequence proving `k + 2 * (d - 1) <= n` implies both logical-rate admissibility (`k <= n`) and twice-distance redundancy bound (`2 * (d - 1) <= n - k`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Transversal Non-Clifford Quantum Singleton Distance-Rate Bound) (Python `0/0/0`, `53c8a7870ace1857`):** exact-Q/integer verification.
