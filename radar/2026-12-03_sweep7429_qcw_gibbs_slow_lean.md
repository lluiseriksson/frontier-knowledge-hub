# Sweep #7429 — Slow mixing of Gibbs sampling for the quantum Curie-Weiss model: Constructive Lean 4 Universal Slow-Mixing Barrier proving low-temperature ordered-phase mixing time `tSlow` strictly exceeding high-temperature paramagnetic rapid-mixing time `1 <= tFast` (`tFast < tSlow`) incurs tunneling slowdown `tSlow - tFast` with `1 ≤ tSlow - tFast`, `tSlow - tFast < tSlow`, and `(tSlow - tFast) + tFast = tSlow`. (`arXiv:2611.34682`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Xiaoyang Huang ([arXiv:2611.34682](https://arxiv.org/abs/2611.34682))
- **Contribution:** `contributions/2026-12-04_qcw-gibbs-slow-lean` (#7167)
- **Verification:** Python `0/0/0` (`beca5a493516c80f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Slow-Mixing Barrier proving low-temperature ordered-phase mixing time `tSlow` strictly exceeding high-temperature paramagnetic rapid-mixing time `1 <= tFast` (`tFast < tSlow`) incurs tunneling slowdown `tSlow - tFast` with `1 ≤ tSlow - tFast`, `tSlow - tFast < tSlow`, and `(tSlow - tFast) + tFast = tSlow`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Quantum Curie-Weiss Low-Temperature Gibbs-Sampling Mixing-Time Slowdown Bound) (`0/0/0`):** exact arithmetic audit (`beca5a493516c80f`).
