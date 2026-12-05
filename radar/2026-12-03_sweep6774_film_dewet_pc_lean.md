# Sweep #6774 — Direct numerical simulations of micrometre-scale film dewetting with phase change: Constructive Lean 4 Universal Phase-Change Mass Conservation proving initial liquid film mass `mInit = mLiq + mVap` with evaporated vapor loss `1 <= mVap` strictly reduces liquid film mass `mLiq < mInit` with `mInit - mLiq = mVap`. (`arXiv:2611.38557`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Tianyang Han, Jieyun Pan, Tian Long et al. ([arXiv:2611.38557](https://arxiv.org/abs/2611.38557))
- **Contribution:** `contributions/2026-12-04_film-dewet-pc-lean` (#6513)
- **Verification:** Python `0/0/0` (`014f9e1526d80b84`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Phase-Change Mass Conservation proving initial liquid film mass `mInit = mLiq + mVap` with evaporated vapor loss `1 <= mVap` strictly reduces liquid film mass `mLiq < mInit` with `mInit - mLiq = mVap`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Evaporative Micrometre-Film Dewetting Liquid-Vapor Mass Conservation) (`0/0/0`):** exact arithmetic audit (`014f9e1526d80b84`).
