# Sweep #6661 — Separating Ideal and Dissipative Dynamics in a Neural Operator for Non-Ideal Magnetohydrodynamics: Constructive Lean 4 Universal Ideal-Dissipative Operator Splitting proving splitting total MHD evolution budget `tot = ideal + diss` with nonzero resistive/viscous dissipation `1 <= diss` gives `ideal < tot` and exact dissipative remainder `tot - ideal = diss`. (`arXiv:2611.41690`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Dmitry Bylinkin, Xiaowei Jin, Aleksandr Beznosikov et al. ([arXiv:2611.41690](https://arxiv.org/abs/2611.41690))
- **Contribution:** `contributions/2026-12-04_mhd-ideal-diss-lean` (#6400)
- **Verification:** Python `0/0/0` (`e8996091656bf379`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Ideal-Dissipative Operator Splitting proving splitting total MHD evolution budget `tot = ideal + diss` with nonzero resistive/viscous dissipation `1 <= diss` gives `ideal < tot` and exact dissipative remainder `tot - ideal = diss`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Non-Ideal MHD Neural-Operator Ideal/Dissipative Splitting Identity) (`0/0/0`):** exact arithmetic audit (`e8996091656bf379`).
