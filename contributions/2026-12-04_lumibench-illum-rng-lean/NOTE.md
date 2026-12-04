# LumiBench: Benchmarking Illumination Robustness in Robotic Manipulation Policies: Constructive Lean 4 Universal worst-case illumination floor proving `min a b <= max a b` and exact robustness drop `(max a b - min a b) + min a b = max a b` across any two lighting conditions `(a, b)`

- **Original Paper:** Yiman Pang, Haoming Gu, Wenjie Zhang, Yu Yan, Xiangyu Chen, Mingqian Zhou, [arXiv:2612.01180](https://arxiv.org/abs/2612.01180)
- **Date (UTC):** 2026-12-04T09:45:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b6eb80511608d6d6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lumibench_illum_rng.py`](src/verify_lumibench_illum_rng.py), [`lean/LumibenchIllumRng.lean`](lean/LumibenchIllumRng.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yiman Pang, Haoming Gu, Wenjie Zhang, Yu Yan, Xiangyu Chen, Mingqian Zhou ([arXiv:2612.01180](https://arxiv.org/abs/2612.01180), *LumiBench: Benchmarking Illumination Robustness in Robotic Manipulation Policies*) study LumiBench: Benchmarking Illumination Robustness in Robotic Manipulation Policies.

## Our Verified Contribution

1. **Universal worst-case illumination floor proving `min a b <= max a b` and exact robustness drop `(max a b - min a b) + min a b = max a b` across any two lighting conditions `(a, b)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LumiBench Illumination-Robustness Min-Max Spread Bound) (Python `0/0/0`, `b6eb80511608d6d6`):** exact-Q/integer verification.
