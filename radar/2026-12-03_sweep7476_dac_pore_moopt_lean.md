# Sweep #7476 — When High Capacity Becomes Undeployable: Pore-Filling Constraints for Multi-Objective Optimization of Direct Air Capture Sorbents: Constructive Lean 4 Universal Pore-Volume Constraint proving sorbent total pore volume `vPore` decomposed into amine-impregnated volume `vFill` and open gas-diffusion headroom `1 <= vFree` (`vFill + vFree = vPore`) prevents pore-blocking with `vFill < vPore` and `vPore - vFill = vFree`. (`arXiv:2611.34154`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Yujie Liu, Xuehua Shen, Zuotai Zhang ([arXiv:2611.34154](https://arxiv.org/abs/2611.34154))
- **Contribution:** `contributions/2026-12-04_dac-pore-moopt-lean` (#7208)
- **Verification:** Python `0/0/0` (`eaeb5e1197edf772`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Pore-Volume Constraint proving sorbent total pore volume `vPore` decomposed into amine-impregnated volume `vFill` and open gas-diffusion headroom `1 <= vFree` (`vFill + vFree = vPore`) prevents pore-blocking with `vFill < vPore` and `vPore - vFill = vFree`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Direct-Air-Capture Sorbent Pore-Filling Volume-Capacity Headroom Constraint) (`0/0/0`):** exact arithmetic audit (`eaeb5e1197edf772`).
