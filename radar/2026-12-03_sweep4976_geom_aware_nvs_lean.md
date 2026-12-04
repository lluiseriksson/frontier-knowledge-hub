# Sweep #4976 — Geometry-Aware Neural Rendering for High-Resolution Novel View Synthesis: Constructive Lean 4 Universal Depth-Guided Sample-Pruning Savings proving pruning `nPrune >= 1` empty-space ray samples (`nKeep + nPrune = nFull`) per pixel across `nPix >= 1` pixels strictly reduces MLP evaluations `nPix * nKeep < nPix * nFull` (`arXiv:2612.04927`)

- **Date (UTC):** 2026-12-04T18:59:40Z
- **Original author(s):** Jialiang Wang, Runmin Zhang, Wuhao Tan, Zhu Yu, Qi Zhang, Ying Feng, Si-Yuan Cao, Huaqi Zhang, Hui-Liang Shen ([arXiv:2612.04927](https://arxiv.org/abs/2612.04927))
- **Contribution:** `contributions/2026-12-04_geom-aware-nvs-lean` (#4830)
- **Verification:** Python `0/0/0` (`0c955804acd2c1f6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Depth-Guided Sample-Pruning Savings proving pruning `nPrune >= 1` empty-space ray samples (`nKeep + nPrune = nFull`) per pixel across `nPix >= 1` pixels strictly reduces MLP evaluations `nPix * nKeep < nPix * nFull` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Geometry-Aware High-Resolution NVS Ray-Sample Pruning Savings Bound) (`0/0/0`):** exact arithmetic audit (`0c955804acd2c1f6`).
