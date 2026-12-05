# Sweep #6680 — Magnetic feedback cooling of a Meissner-levitated micromagnet: Constructive Lean 4 Universal Feedback-Cooling Reduction proving cooling a Meissner-levitated oscillator from `tInit` down to `1 <= tCool` (`tCool < tInit`) removes `tInit - tCool` thermal quanta with `1 ≤ tInit - tCool`, `tInit - tCool < tInit`, and `(tInit - tCool) + tCool = tInit`. (`arXiv:2611.41477`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Andrea Marchese, Pietro Oreglia, Gianluca Rastelli et al. ([arXiv:2611.41477](https://arxiv.org/abs/2611.41477))
- **Contribution:** `contributions/2026-12-04_meissner-fb-cool-lean` (#6419)
- **Verification:** Python `0/0/0` (`2dded5bbab476b84`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Feedback-Cooling Reduction proving cooling a Meissner-levitated oscillator from `tInit` down to `1 <= tCool` (`tCool < tInit`) removes `tInit - tCool` thermal quanta with `1 ≤ tInit - tCool`, `tInit - tCool < tInit`, and `(tInit - tCool) + tCool = tInit`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Meissner-Levitated Micromagnet Feedback-Cooling Temperature-Drop Identity) (`0/0/0`):** exact arithmetic audit (`2dded5bbab476b84`).
