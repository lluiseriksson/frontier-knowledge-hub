# Kovacs memory without a peak in colloidal glass: Constructive Lean 4 Universal Two-Step Quench-Reheat Bracket proving Kovacs protocol target state `pLo < pTarget < pInit` decomposes total quench depth into exact reheat step plus residual step `(pTarget - pLo) + (pInit - pTarget) = pInit - pLo`.

- **Original Paper:** Maitri Mandal, Pappu Acharya, Maneesa Chakraborty, Rituparno Mandal, Sayantan Majumdar, [arXiv:2612.05461](https://arxiv.org/abs/2612.05461)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0b318bdf0126f4b4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_kovacs_coll_gl.py`](src/verify_kovacs_coll_gl.py), [`lean/KovacsCollGl.lean`](lean/KovacsCollGl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Maitri Mandal, Pappu Acharya, Maneesa Chakraborty, Rituparno Mandal, Sayantan Majumdar ([arXiv:2612.05461](https://arxiv.org/abs/2612.05461), *Kovacs memory without a peak in colloidal glass*) study Kovacs memory without a peak in colloidal glass.

## Our Verified Contribution

1. **Universal Two-Step Quench-Reheat Bracket proving Kovacs protocol target state `pLo < pTarget < pInit` decomposes total quench depth into exact reheat step plus residual step `(pTarget - pLo) + (pInit - pTarget) = pInit - pLo`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Colloidal-Glass Two-Step Kovacs Protocol Control-Parameter Bracket) (Python `0/0/0`, `0b318bdf0126f4b4`):** exact-Q/integer verification.
