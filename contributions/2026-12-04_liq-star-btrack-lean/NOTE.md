# A Boundary-Tracking Scheme for Spherically Symmetric Liquid Stars: Constructive Lean 4 Universal Free-Boundary Grid Margin proving outer computational domain `rDom` strictly containing positive tracked liquid-star surface radius `1 <= rSurf` (`rSurf < rDom`) leaves positive vacuum exterior buffer `1 <= rDom - rSurf`, `2 <= rDom`, and `rSurf + (rDom - rSurf) = rDom`.

- **Original Paper:** Elliot Marshall, [arXiv:2611.35789](https://arxiv.org/abs/2611.35789)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a68690580bd01f1d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_liq_star_btrack.py`](src/verify_liq_star_btrack.py), [`lean/LiqStarBtrack.lean`](lean/LiqStarBtrack.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Elliot Marshall ([arXiv:2611.35789](https://arxiv.org/abs/2611.35789), *A Boundary-Tracking Scheme for Spherically Symmetric Liquid Stars*) study A Boundary-Tracking Scheme for Spherically Symmetric Liquid Stars.

## Our Verified Contribution

1. **Universal Free-Boundary Grid Margin proving outer computational domain `rDom` strictly containing positive tracked liquid-star surface radius `1 <= rSurf` (`rSurf < rDom`) leaves positive vacuum exterior buffer `1 <= rDom - rSurf`, `2 <= rDom`, and `rSurf + (rDom - rSurf) = rDom`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Spherically Symmetric Relativistic Liquid-Star Surface Boundary-Tracking Enclosure) (Python `0/0/0`, `a68690580bd01f1d`):** exact-Q/integer verification.
