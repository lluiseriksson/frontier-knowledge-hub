# Sweep #6741 — Towards Control of High-Frequency Instabilities in Sequential-in-Time Neural PDE Solvers: Constructive Lean 4 Universal Spectral-Filter Band Partition proving retaining `1 <= kCut` low-frequency modes below Nyquist `kNyq` (`kCut < kNyq`) damps `kNyq - kCut` unstable high-frequency modes with `1 ≤ kNyq - kCut`, `kNyq - kCut < kNyq`, and `(kNyq - kCut) + kCut = kNyq`. (`arXiv:2611.39241`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Mikhail Kuvakin, Luis Lehner, Di Luo et al. ([arXiv:2611.39241](https://arxiv.org/abs/2611.39241))
- **Contribution:** `contributions/2026-12-04_seq-npde-hf-ctl-lean` (#6480)
- **Verification:** Python `0/0/0` (`674653c5c1fd5b1f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Spectral-Filter Band Partition proving retaining `1 <= kCut` low-frequency modes below Nyquist `kNyq` (`kCut < kNyq`) damps `kNyq - kCut` unstable high-frequency modes with `1 ≤ kNyq - kCut`, `kNyq - kCut < kNyq`, and `(kNyq - kCut) + kCut = kNyq`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Sequential-in-Time Neural-PDE High-Frequency Spectral-Cutoff Identity) (`0/0/0`):** exact arithmetic audit (`674653c5c1fd5b1f`).
