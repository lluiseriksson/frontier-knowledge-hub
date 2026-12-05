# hydroff: Exact evaluation of hydrogenic atomic form factors with unequal masses: Constructive Lean 4 Universal Two-Body Reduced-Mass Cross-Inequality proving for any two positive masses `1 <= m1, m2`, the cleared-denominator reduced mass obeys `m1 * m2 < m1 * (m1 + m2)` and `m1 * m2 < m2 * (m1 + m2)` (i.e., `mu < min m1 m2`).

- **Original Paper:** Nuzhat Anjum, Andrzej Czarnecki, Artem O. Davydov, Monica Figueroa, Ting Gao, Mohammad Rashid Taher, [arXiv:2612.06098](https://arxiv.org/abs/2612.06098)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f47ecc91b8a868bf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hydroff_uneq_m.py`](src/verify_hydroff_uneq_m.py), [`lean/HydroffUneqM.lean`](lean/HydroffUneqM.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nuzhat Anjum, Andrzej Czarnecki, Artem O. Davydov, Monica Figueroa, Ting Gao, Mohammad Rashid Taher ([arXiv:2612.06098](https://arxiv.org/abs/2612.06098), *hydroff: Exact evaluation of hydrogenic atomic form factors with unequal masses*) study hydroff: Exact evaluation of hydrogenic atomic form factors with unequal masses.

## Our Verified Contribution

1. **Universal Two-Body Reduced-Mass Cross-Inequality proving for any two positive masses `1 <= m1, m2`, the cleared-denominator reduced mass obeys `m1 * m2 < m1 * (m1 + m2)` and `m1 * m2 < m2 * (m1 + m2)` (i.e., `mu < min m1 m2`). (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Unequal-Mass Hydrogenic Reduced-Mass Strict Dominance Bound) (Python `0/0/0`, `f47ecc91b8a868bf`):** exact-Q/integer verification.
