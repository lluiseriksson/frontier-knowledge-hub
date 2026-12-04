# Sweep #4011 — Noise Stability Predicts Which Face Images Are Easy to Attack: A Benchmark of Fragility Estimators Across Face Recognizers: Constructive Lean 4 Universal fragility-radius ordering proving whenever an image's noise-stability margin `rFrag` is strictly below attack budget `eps` and a robust image exceeds it (`rFrag < eps` and `eps < rRob`), their resilience gap is strictly positive (`rFrag + 2 <= rRob` and `1 <= rRob - rFrag`) (`arXiv:2612.01708`)

- **Date (UTC):** 2026-12-04T09:44:55Z
- **Original author(s):** Alexander Apartsin, Yehudit Aperstein ([arXiv:2612.01708](https://arxiv.org/abs/2612.01708))
- **Contribution:** `contributions/2026-12-04_face-noise-fragility-lean` (#3911)
- **Verification:** Python `0/0/0` (`86dc61349f67daf2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal fragility-radius ordering proving whenever an image's noise-stability margin `rFrag` is strictly below attack budget `eps` and a robust image exceeds it (`rFrag < eps` and `eps < rRob`), their resilience gap is strictly positive (`rFrag + 2 <= rRob` and `1 <= rRob - rFrag`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Face-Recognizer Noise-Stability Fragility Ordering) (`0/0/0`):** exact arithmetic audit (`86dc61349f67daf2`).
