# Sweep #2831 — Scaling Gain Estimator: Learning to Allocate Test-Time Compute Dynamically for Vision-Language-Action Models: Constructive Lean 4 Universal dynamic-TTS sample-allocation bound proving assigning `kl <= kh` samples on `e` low-gain steps and `kh` on `h` high-gain steps saves exactly `e * (kh - kl)` candidate evaluations vs uniform `kh` (`arXiv:2612.02941`)

- **Date (UTC):** 2026-12-04T02:34:55Z
- **Original author(s):** Yangchenchen Jin, Yuning Han, Yudong Liu, Yunze Man, Lin Duan, Tamer Kahveci ([arXiv:2612.02941](https://arxiv.org/abs/2612.02941))
- **Contribution:** `contributions/2026-12-03_scale-gain-tts-dyn-lean` (#2756)
- **Verification:** Python `0/0/0` (`5d8641543916257a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal dynamic-TTS sample-allocation bound proving assigning `kl <= kh` samples on `e` low-gain steps and `kh` on `h` high-gain steps saves exactly `e * (kh - kl)` candidate evaluations vs uniform `kh` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Scaling Gain Estimator Dynamic Test-Time Compute Allocation Savings) (`0/0/0`):** exact arithmetic audit (`5d8641543916257a`).
