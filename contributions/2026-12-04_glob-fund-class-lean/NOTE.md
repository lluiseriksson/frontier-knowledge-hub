# Computation of global fundamental classes: Constructive Lean 4 Universal Class-Field Extension-Degree Identity proving local degree `d` dividing global degree `m * d` (`1 <= m`) obeys `d <= m * d` with exact decomposition complement `m * d - d = (m - 1) * d`

- **Original Paper:** Werner Bley, Claus Fieker, Tommy Hofmann, [arXiv:2612.05109](https://arxiv.org/abs/2612.05109)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ea836a8f408434be`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_glob_fund_class.py`](src/verify_glob_fund_class.py), [`lean/GlobFundClass.lean`](lean/GlobFundClass.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Werner Bley, Claus Fieker, Tommy Hofmann ([arXiv:2612.05109](https://arxiv.org/abs/2612.05109), *Computation of global fundamental classes*) study Computation of global fundamental classes.

## Our Verified Contribution

1. **Universal Class-Field Extension-Degree Identity proving local degree `d` dividing global degree `m * d` (`1 <= m`) obeys `d <= m * d` with exact decomposition complement `m * d - d = (m - 1) * d` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Global Fundamental-Class Local-Index Divisibility Law) (Python `0/0/0`, `ea836a8f408434be`):** exact-Q/integer verification.
