# Sweep #7888 — Unified Probabilistic Error Cancellation and Zero-Noise Extrapolation for Mid-Circuit Quantum Measurements: Constructive Lean 4 Universal Hybrid MCM-Mitigation Budget proving total mid-circuit readout error mitigation budget `mTot` decomposed into exact probabilistic measurement-cancellation share `1 <= mPec` and unitary noise-scaled ZNE share `1 <= mZne` (`mPec + mZne = mTot`) satisfies `2 <= mTot`, `mPec < mTot`, and `mTot - mPec = mZne`. (`arXiv:2611.41265`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Hyunseong Jang, Hwan-Seop Yeo, Jiman Choi et al. ([arXiv:2611.41265](https://arxiv.org/abs/2611.41265))
- **Contribution:** `contributions/2026-12-04_midcirc-pec-zne-lean` (#7620)
- **Verification:** Python `0/0/0` (`1cc2d975167ce8b9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Hybrid MCM-Mitigation Budget proving total mid-circuit readout error mitigation budget `mTot` decomposed into exact probabilistic measurement-cancellation share `1 <= mPec` and unitary noise-scaled ZNE share `1 <= mZne` (`mPec + mZne = mTot`) satisfies `2 <= mTot`, `mPec < mTot`, and `mTot - mPec = mZne`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Unified Mid-Circuit Measurement PEC + Zero-Noise Extrapolation Mitigation Split) (`0/0/0`):** exact arithmetic audit (`1cc2d975167ce8b9`).
