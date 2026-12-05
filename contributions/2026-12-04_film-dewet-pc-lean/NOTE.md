# Direct numerical simulations of micrometre-scale film dewetting with phase change: Constructive Lean 4 Universal Phase-Change Mass Conservation proving initial liquid film mass `mInit = mLiq + mVap` with evaporated vapor loss `1 <= mVap` strictly reduces liquid film mass `mLiq < mInit` with `mInit - mLiq = mVap`.

- **Original Paper:** Tianyang Han, Jieyun Pan, Tian Long et al., [arXiv:2611.38557](https://arxiv.org/abs/2611.38557)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`014f9e1526d80b84`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_film_dewet_pc.py`](src/verify_film_dewet_pc.py), [`lean/FilmDewetPc.lean`](lean/FilmDewetPc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tianyang Han, Jieyun Pan, Tian Long et al. ([arXiv:2611.38557](https://arxiv.org/abs/2611.38557), *Direct numerical simulations of micrometre-scale film dewetting with phase change*) study Direct numerical simulations of micrometre-scale film dewetting with phase change.

## Our Verified Contribution

1. **Universal Phase-Change Mass Conservation proving initial liquid film mass `mInit = mLiq + mVap` with evaporated vapor loss `1 <= mVap` strictly reduces liquid film mass `mLiq < mInit` with `mInit - mLiq = mVap`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Evaporative Micrometre-Film Dewetting Liquid-Vapor Mass Conservation) (Python `0/0/0`, `014f9e1526d80b84`):** exact-Q/integer verification.
