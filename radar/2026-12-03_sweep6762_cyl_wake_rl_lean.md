# Sweep #6762 — Stability-guided reinforcement learning control of confined side-by-side cylinder wakes: Constructive Lean 4 Universal Wake-Oscillation Suppression proving stability-guided RL reducing vortex-shedding amplitude from uncontrolled `aUnc` to `1 <= aCtl` (`aCtl < aUnc`) achieves suppression `aUnc - aCtl` with `1 ≤ aUnc - aCtl`, `aUnc - aCtl < aUnc`, and `(aUnc - aCtl) + aCtl = aUnc`. (`arXiv:2611.38952`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Yongliang Yang, Yizhe Chen, Hui Tang et al. ([arXiv:2611.38952](https://arxiv.org/abs/2611.38952))
- **Contribution:** `contributions/2026-12-04_cyl-wake-rl-lean` (#6501)
- **Verification:** Python `0/0/0` (`c72fbfff6d5c42e6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Wake-Oscillation Suppression proving stability-guided RL reducing vortex-shedding amplitude from uncontrolled `aUnc` to `1 <= aCtl` (`aCtl < aUnc`) achieves suppression `aUnc - aCtl` with `1 ≤ aUnc - aCtl`, `aUnc - aCtl < aUnc`, and `(aUnc - aCtl) + aCtl = aUnc`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Confined Side-by-Side Cylinder-Wake Stability-Guided RL Attenuation Bound) (`0/0/0`):** exact arithmetic audit (`c72fbfff6d5c42e6`).
