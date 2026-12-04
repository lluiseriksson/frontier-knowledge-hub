# Sweep #5146 — SpecWAM: Unlocking Real-Time World Action Models in One GPU-Hour with Draft-and-Correct Decoding: Constructive Lean 4 Universal Draft-and-Correct Speedup Bound proving that for lookahead `k >= 2` with per-step draft cost `cD` and target verification cost `cV` satisfying `k * cD < (k - 1) * cV`, total speculative latency strictly beats autoregressive decoding `k * cD + cV < k * cV` (`arXiv:2612.05210`)

- **Date (UTC):** 2026-12-04T19:00:34Z
- **Original author(s):** Yuye Li, Liulei Li, Ruoyu Qi, Guanghui Ren, Wei-Shi Zheng, Wenguan Wang ([arXiv:2612.05210](https://arxiv.org/abs/2612.05210))
- **Contribution:** `contributions/2026-12-04_specwam-draft-lean` (#5000)
- **Verification:** Python `0/0/0` (`5f08e117952f455b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Draft-and-Correct Speedup Bound proving that for lookahead `k >= 2` with per-step draft cost `cD` and target verification cost `cV` satisfying `k * cD < (k - 1) * cV`, total speculative latency strictly beats autoregressive decoding `k * cD + cV < k * cV` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SpecWAM Draft-and-Correct Real-Time World-Action Decoding Speedup Bound) (`0/0/0`):** exact arithmetic audit (`5f08e117952f455b`).
