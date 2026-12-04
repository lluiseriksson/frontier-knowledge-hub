# Sweep #3198 — Predicting falls and near falls with wearable IMU and ECG in parkinson: Constructive Lean 4 Universal predictive-vs-reactive warning bound proving issuing an IMU+ECG alert with positive lead margin `1 <= tLead` before impact (`tAlert + tLead = tFall`) strictly precedes reactive impact detection (`tAlert < tFall`) (`arXiv:2612.03135`)

- **Date (UTC):** 2026-12-04T04:51:20Z
- **Original author(s):** Muqing Jian, Wenbo Ding, Xusheng Zhu, Nahid Olfati, Fahimeh Akhoundi, Enqiao Lu ([arXiv:2612.03135](https://arxiv.org/abs/2612.03135))
- **Contribution:** `contributions/2026-12-03_pd-fall-imu-ecg-lean` (#3107)
- **Verification:** Python `0/0/0` (`50386d7ca94cef3f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal predictive-vs-reactive warning bound proving issuing an IMU+ECG alert with positive lead margin `1 <= tLead` before impact (`tAlert + tLead = tFall`) strictly precedes reactive impact detection (`tAlert < tFall`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Wearable IMU-ECG Predictive Fall-Alert Positive Lead-Time Dominance) (`0/0/0`):** exact arithmetic audit (`50386d7ca94cef3f`).
