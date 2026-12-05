# Sweep #6809 — Probe-informed phase retrieval for X-ray inline holography and holo-tomography: Constructive Lean 4 Universal Probe-Informed Phase-Error Reduction proving replacing plane-wave approximation error `ePl` with probe-informed error `1 <= ePr` (`ePr < ePl`) removes `ePl - ePr` artifact error with `1 ≤ ePl - ePr`, `ePl - ePr < ePl`, and `(ePl - ePr) + ePr = ePl`. (`arXiv:2611.37834`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Jens Lucht, Carlo von Carnap, Yuri R. Tonin et al. ([arXiv:2611.37834](https://arxiv.org/abs/2611.37834))
- **Contribution:** `contributions/2026-12-04_xray-holo-probe-lean` (#6548)
- **Verification:** Python `0/0/0` (`993a6b79e2ad8ed9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Probe-Informed Phase-Error Reduction proving replacing plane-wave approximation error `ePl` with probe-informed error `1 <= ePr` (`ePr < ePl`) removes `ePl - ePr` artifact error with `1 ≤ ePl - ePr`, `ePl - ePr < ePl`, and `(ePl - ePr) + ePr = ePl`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Probe-Informed X-Ray Holo-Tomography Phase-Retrieval Artifact-Reduction Bound) (`0/0/0`):** exact arithmetic audit (`993a6b79e2ad8ed9`).
