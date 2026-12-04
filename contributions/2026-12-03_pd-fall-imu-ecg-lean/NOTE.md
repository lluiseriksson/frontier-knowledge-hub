# Predicting falls and near falls with wearable IMU and ECG in parkinson: Constructive Lean 4 Universal predictive-vs-reactive warning bound proving issuing an IMU+ECG alert with positive lead margin `1 <= tLead` before impact (`tAlert + tLead = tFall`) strictly precedes reactive impact detection (`tAlert < tFall`)

- **Original Paper:** Muqing Jian, Wenbo Ding, Xusheng Zhu, Nahid Olfati, Fahimeh Akhoundi, Enqiao Lu, [arXiv:2612.03135](https://arxiv.org/abs/2612.03135)
- **Date (UTC):** 2026-12-04T04:51:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`50386d7ca94cef3f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pd_fall_imu_ecg.py`](src/verify_pd_fall_imu_ecg.py), [`lean/PdFallImuEcg.lean`](lean/PdFallImuEcg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Muqing Jian, Wenbo Ding, Xusheng Zhu, Nahid Olfati, Fahimeh Akhoundi, Enqiao Lu ([arXiv:2612.03135](https://arxiv.org/abs/2612.03135), *Predicting falls and near falls with wearable IMU and ECG in parkinson*) study Predicting falls and near falls with wearable IMU and ECG in parkinson.

## Our Verified Contribution

1. **Universal predictive-vs-reactive warning bound proving issuing an IMU+ECG alert with positive lead margin `1 <= tLead` before impact (`tAlert + tLead = tFall`) strictly precedes reactive impact detection (`tAlert < tFall`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Wearable IMU-ECG Predictive Fall-Alert Positive Lead-Time Dominance) (Python `0/0/0`, `50386d7ca94cef3f`):** exact-Q/integer verification.
