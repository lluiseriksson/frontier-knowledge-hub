# Sweep #6722 — Fresnel lens time-to-space encoding for single-shot ultrabroadband terahertz spectroscopy: Constructive Lean 4 Universal Single-Shot Delay Savings proving replacing `nDelay` sequential delay-stage shots (`1 < nDelay`) with a single Fresnel-encoded shot saves `nDelay - 1` shots with `1 ≤ nDelay - 1`, `nDelay - 1 < nDelay`, and `(nDelay - 1) + 1 = nDelay`. (`arXiv:2611.40833`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Alexander Holm Ohrt, Man Tou Wong, William Vang Carstensen et al. ([arXiv:2611.40833](https://arxiv.org/abs/2611.40833))
- **Contribution:** `contributions/2026-12-04_fresnel-thz-ss-lean` (#6461)
- **Verification:** Python `0/0/0` (`79516973f9132d93`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Single-Shot Delay Savings proving replacing `nDelay` sequential delay-stage shots (`1 < nDelay`) with a single Fresnel-encoded shot saves `nDelay - 1` shots with `1 ≤ nDelay - 1`, `nDelay - 1 < nDelay`, and `(nDelay - 1) + 1 = nDelay`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Fresnel-Lens Single-Shot Terahertz Spectroscopy Acquisition-Savings Bound) (`0/0/0`):** exact arithmetic audit (`79516973f9132d93`).
