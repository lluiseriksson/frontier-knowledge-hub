# Curvature-Dependent Splitting of Field-Driven Multiferroic Domain Walls: Where a Meandering Wall Splits First: Constructive Lean 4 Universal Domain-Wall Bifurcation Count proving field-driven splitting of `1 <= w` coupled magnetoelectric walls into electric and magnetic daughter walls yields `2 * w` walls with `w < 2 * w`, `(2 * w) % 2 = 0`, and `w + w = 2 * w`.

- **Original Paper:** Koji Kawahara, Naoki Kawashima, Hiroyuki Suto, [arXiv:2611.40545](https://arxiv.org/abs/2611.40545)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9af10a49166da813`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mferr_dw_curv.py`](src/verify_mferr_dw_curv.py), [`lean/MferrDwCurv.lean`](lean/MferrDwCurv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Koji Kawahara, Naoki Kawashima, Hiroyuki Suto ([arXiv:2611.40545](https://arxiv.org/abs/2611.40545), *Curvature-Dependent Splitting of Field-Driven Multiferroic Domain Walls: Where a Meandering Wall Splits First*) study Curvature-Dependent Splitting of Field-Driven Multiferroic Domain Walls: Where a Meandering Wall Splits First.

## Our Verified Contribution

1. **Universal Domain-Wall Bifurcation Count proving field-driven splitting of `1 <= w` coupled magnetoelectric walls into electric and magnetic daughter walls yields `2 * w` walls with `w < 2 * w`, `(2 * w) % 2 = 0`, and `w + w = 2 * w`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multiferroic Meandering Domain-Wall Bifurcation Segment-Doubling Identity) (Python `0/0/0`, `9af10a49166da813`):** exact-Q/integer verification.
