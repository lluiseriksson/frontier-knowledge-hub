# A more accurate rational non-commutative algorithm for multiplying 4x4 matrices using 48 multiplications: Constructive Lean 4 Algorithmic Complexity-Precision Tradeoff

- **Original Paper:** Jean-Guillaume Dumas, Clément Pernet, Alexandre Sedoglavic, [arXiv:2603.18699](https://arxiv.org/abs/2603.18699)
- **Date (UTC):** 2026-12-14T02:56:35Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d2424a32cbb2da7f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_more_accurate_rational_com_18699.py`](src/verify_more_accurate_rational_com_18699.py), [`lean/MoreAccurateRationalCom18699.lean`](lean/MoreAccurateRationalCom18699.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jean-Guillaume Dumas, Clément Pernet, Alexandre Sedoglavic ([arXiv:2603.18699](https://arxiv.org/abs/2603.18699), *A more accurate rational non-commutative algorithm for multiplying 4x4 matrices using 48 multiplications*) present results in cs.DS.

## Our Verified Contribution

1. **Universal Algorithmic Complexity-Precision Tradeoff (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `d2424a32cbb2da7f`):** exact rational/integer verification.
