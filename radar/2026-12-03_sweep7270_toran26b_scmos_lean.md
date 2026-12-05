# Sweep #7270 — High-Precision Photometry with a scientific CMOS Camera: III Lab and on-Sky testing of Andor Toran-26B: Constructive Lean 4 Universal Read-Noise Advantage proving Toran-26B sCMOS read noise `1 <= rCmos` strictly below legacy CCD read noise `rCcd` (`rCmos < rCcd`) lowers noise floor by `rCcd - rCmos` with `1 ≤ rCcd - rCmos`, `rCcd - rCmos < rCcd`, and `(rCcd - rCmos) + rCmos = rCcd`. (`arXiv:2611.34182`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Ioannis Apergis, Leonidas Asimakoulas, Daniel Bayliss et al. ([arXiv:2611.34182](https://arxiv.org/abs/2611.34182))
- **Contribution:** `contributions/2026-12-04_toran26b-scmos-lean` (#7008)
- **Verification:** Python `0/0/0` (`c7197dea7e5c9cba`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Read-Noise Advantage proving Toran-26B sCMOS read noise `1 <= rCmos` strictly below legacy CCD read noise `rCcd` (`rCmos < rCcd`) lowers noise floor by `rCcd - rCmos` with `1 ≤ rCcd - rCmos`, `rCcd - rCmos < rCcd`, and `(rCcd - rCmos) + rCmos = rCcd`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Andor Toran-26B Scientific-CMOS Read-Noise Reduction Below Legacy CCDs) (`0/0/0`):** exact arithmetic audit (`c7197dea7e5c9cba`).
