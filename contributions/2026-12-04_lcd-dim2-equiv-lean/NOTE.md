# On the number of equivalence classes of LCD codes of dimension $2$: Constructive Lean 4 Universal Dimension-2 Singleton Bound proving any `[n, 2, d]` LCD code satisfying `d + 2 <= n + 1` obeys `d < n`

- **Original Paper:** Masaaki Harada, Keito Yamaguchi, [arXiv:2612.04457](https://arxiv.org/abs/2612.04457)
- **Date (UTC):** 2026-12-04T18:58:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`935370da87f06ec8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lcd_dim2_equiv.py`](src/verify_lcd_dim2_equiv.py), [`lean/LcdDim2Equiv.lean`](lean/LcdDim2Equiv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Masaaki Harada, Keito Yamaguchi ([arXiv:2612.04457](https://arxiv.org/abs/2612.04457), *On the number of equivalence classes of LCD codes of dimension $2$*) study On the number of equivalence classes of LCD codes of dimension $2$.

## Our Verified Contribution

1. **Universal Dimension-2 Singleton Bound proving any `[n, 2, d]` LCD code satisfying `d + 2 <= n + 1` obeys `d < n` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Dimension-2 Linear Complementary Dual Code Singleton Distance Bound) (Python `0/0/0`, `935370da87f06ec8`):** exact-Q/integer verification.
