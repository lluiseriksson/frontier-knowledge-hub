# Sweep #4194 — LumiBench: Benchmarking Illumination Robustness in Robotic Manipulation Policies: Constructive Lean 4 Universal worst-case illumination floor proving `min a b <= max a b` and exact robustness drop `(max a b - min a b) + min a b = max a b` across any two lighting conditions `(a, b)` (`arXiv:2612.01180`)

- **Date (UTC):** 2026-12-04T09:45:34Z
- **Original author(s):** Yiman Pang, Haoming Gu, Wenjie Zhang, Yu Yan, Xiangyu Chen, Mingqian Zhou ([arXiv:2612.01180](https://arxiv.org/abs/2612.01180))
- **Contribution:** `contributions/2026-12-04_lumibench-illum-rng-lean` (#4094)
- **Verification:** Python `0/0/0` (`b6eb80511608d6d6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal worst-case illumination floor proving `min a b <= max a b` and exact robustness drop `(max a b - min a b) + min a b = max a b` across any two lighting conditions `(a, b)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (LumiBench Illumination-Robustness Min-Max Spread Bound) (`0/0/0`):** exact arithmetic audit (`b6eb80511608d6d6`).
