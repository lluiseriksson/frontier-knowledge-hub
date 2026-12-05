# Sweep #7352 — Decoupling Bias Position and Timing in Metadynamics: Constructive Lean 4 Universal Metadynamics Convergence Gain proving decoupled-deposition free-energy error `1 <= eDec` strictly smaller than coupled standard metadynamics error `eStd` (`eDec < eStd`) reduces FES error by `eStd - eDec` with `1 ≤ eStd - eDec`, `eStd - eDec < eStd`, and `(eStd - eDec) + eDec = eStd`. (`arXiv:2611.36887`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Konstantin Stracke, David M. Huang, Jack D. Evans ([arXiv:2611.36887](https://arxiv.org/abs/2611.36887))
- **Contribution:** `contributions/2026-12-04_metadyn-decoup-lean` (#7090)
- **Verification:** Python `0/0/0` (`8d3967cf7796eefe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Metadynamics Convergence Gain proving decoupled-deposition free-energy error `1 <= eDec` strictly smaller than coupled standard metadynamics error `eStd` (`eDec < eStd`) reduces FES error by `eStd - eDec` with `1 ≤ eStd - eDec`, `eStd - eDec < eStd`, and `(eStd - eDec) + eDec = eStd`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Decoupled Position-and-Timing Metadynamics Free-Energy Error Reduction) (`0/0/0`):** exact arithmetic audit (`8d3967cf7796eefe`).
