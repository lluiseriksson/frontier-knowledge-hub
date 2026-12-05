# Sweep #7851 — A Boundary-Tracking Scheme for Spherically Symmetric Liquid Stars: Constructive Lean 4 Universal Free-Boundary Grid Margin proving outer computational domain `rDom` strictly containing positive tracked liquid-star surface radius `1 <= rSurf` (`rSurf < rDom`) leaves positive vacuum exterior buffer `1 <= rDom - rSurf`, `2 <= rDom`, and `rSurf + (rDom - rSurf) = rDom`. (`arXiv:2611.35789`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Elliot Marshall ([arXiv:2611.35789](https://arxiv.org/abs/2611.35789))
- **Contribution:** `contributions/2026-12-04_liq-star-btrack-lean` (#7583)
- **Verification:** Python `0/0/0` (`a68690580bd01f1d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Free-Boundary Grid Margin proving outer computational domain `rDom` strictly containing positive tracked liquid-star surface radius `1 <= rSurf` (`rSurf < rDom`) leaves positive vacuum exterior buffer `1 <= rDom - rSurf`, `2 <= rDom`, and `rSurf + (rDom - rSurf) = rDom`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Spherically Symmetric Relativistic Liquid-Star Surface Boundary-Tracking Enclosure) (`0/0/0`):** exact arithmetic audit (`a68690580bd01f1d`).
