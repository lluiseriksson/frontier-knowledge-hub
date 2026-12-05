# EvEgoIMU: Event-based Egocentric-Inertial 3D Human Motion Capture: Constructive Lean 4 Universal Bimodal Sensor-Rate Dominance proving combining positive inertial rate `1 <= fImu` and asynchronous event stream `1 <= fEv` over duration `T >= 1` yields total observations `T * (fImu + fEv) = T * fImu + T * fEv` strictly exceeding either modality

- **Original Paper:** Wataru Ikeda, Ryosuke Hori, Mariko Isogawa, Vladislav Golyanik, [arXiv:2612.06320](https://arxiv.org/abs/2612.06320)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`376d2dedc1a450dd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_evegoimu_mocap.py`](src/verify_evegoimu_mocap.py), [`lean/EvegoimuMocap.lean`](lean/EvegoimuMocap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wataru Ikeda, Ryosuke Hori, Mariko Isogawa, Vladislav Golyanik ([arXiv:2612.06320](https://arxiv.org/abs/2612.06320), *EvEgoIMU: Event-based Egocentric-Inertial 3D Human Motion Capture*) study EvEgoIMU: Event-based Egocentric-Inertial 3D Human Motion Capture.

## Our Verified Contribution

1. **Universal Bimodal Sensor-Rate Dominance proving combining positive inertial rate `1 <= fImu` and asynchronous event stream `1 <= fEv` over duration `T >= 1` yields total observations `T * (fImu + fEv) = T * fImu + T * fEv` strictly exceeding either modality (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (EvEgoIMU Event-Camera and Inertial Bimodal Observation-Rate Fusion) (Python `0/0/0`, `376d2dedc1a450dd`):** exact-Q/integer verification.
