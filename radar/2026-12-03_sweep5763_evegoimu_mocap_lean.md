# Sweep #5763 — EvEgoIMU: Event-based Egocentric-Inertial 3D Human Motion Capture: Constructive Lean 4 Universal Bimodal Sensor-Rate Dominance proving combining positive inertial rate `1 <= fImu` and asynchronous event stream `1 <= fEv` over duration `T >= 1` yields total observations `T * (fImu + fEv) = T * fImu + T * fEv` strictly exceeding either modality (`arXiv:2612.06320`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Wataru Ikeda, Ryosuke Hori, Mariko Isogawa, Vladislav Golyanik ([arXiv:2612.06320](https://arxiv.org/abs/2612.06320))
- **Contribution:** `contributions/2026-12-04_evegoimu-mocap-lean` (#5587)
- **Verification:** Python `0/0/0` (`376d2dedc1a450dd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Bimodal Sensor-Rate Dominance proving combining positive inertial rate `1 <= fImu` and asynchronous event stream `1 <= fEv` over duration `T >= 1` yields total observations `T * (fImu + fEv) = T * fImu + T * fEv` strictly exceeding either modality (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (EvEgoIMU Event-Camera and Inertial Bimodal Observation-Rate Fusion) (`0/0/0`):** exact arithmetic audit (`376d2dedc1a450dd`).
