# Sweep #4192 — PGGR-Splat: Differentiable Polarization Guidance for Feed-Forward Gaussian Geometry Refinement: Constructive Lean 4 Universal physical-Stokes consistency proving whenever linear polarization energy satisfies `s1 * s1 + s2 * s2 <= s0 * s0`, unpolarized intensity slack `s0 * s0 - (s1 * s1 + s2 * s2)` conserves total squared intensity (`(s1 * s1 + s2 * s2) + (s0 * s0 - (s1 * s1 + s2 * s2)) = s0 * s0`) (`arXiv:2612.01184`)

- **Date (UTC):** 2026-12-04T09:45:33Z
- **Original author(s):** Rongjia Yu, Tong Jia, Yizhe Liu, Kunyang Wu ([arXiv:2612.01184](https://arxiv.org/abs/2612.01184))
- **Contribution:** `contributions/2026-12-04_pggr-pol-stokes-lean` (#4092)
- **Verification:** Python `0/0/0` (`89c746d7c6ae631a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal physical-Stokes consistency proving whenever linear polarization energy satisfies `s1 * s1 + s2 * s2 <= s0 * s0`, unpolarized intensity slack `s0 * s0 - (s1 * s1 + s2 * s2)` conserves total squared intensity (`(s1 * s1 + s2 * s2) + (s0 * s0 - (s1 * s1 + s2 * s2)) = s0 * s0`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (PGGR-Splat Physical Stokes-Vector Degree-of-Polarization Margin) (`0/0/0`):** exact arithmetic audit (`89c746d7c6ae631a`).
