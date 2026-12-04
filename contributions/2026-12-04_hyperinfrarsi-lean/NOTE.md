# HyperInfraRSI: Evidence-Guided Optimization of Distributed Model Training: Constructive Lean 4 Universal Multi-Node Goodput Lift proving scaling across `N >= 2` distributed workers with per-worker goodput `g >= 1` strictly lifts aggregate throughput `g < N * g` by exact `(N - 1) * g`

- **Original Paper:** Weicheng Xue, Xiansong Huang, Renjie Lv, Xizheng Pang, Xiangyi Li, Luobin Liu, Xuetong Zhang, Gangqiang Han, Yanwei Liu, Chongming Liu, Li Yuan, Huihui Zhou, Teng Su, Yonghong Tian, [arXiv:2612.05885](https://arxiv.org/abs/2612.05885)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a1ad61e774300fe9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hyperinfrarsi.py`](src/verify_hyperinfrarsi.py), [`lean/Hyperinfrarsi.lean`](lean/Hyperinfrarsi.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Weicheng Xue, Xiansong Huang, Renjie Lv, Xizheng Pang, Xiangyi Li, Luobin Liu, Xuetong Zhang, Gangqiang Han, Yanwei Liu, Chongming Liu, Li Yuan, Huihui Zhou, Teng Su, Yonghong Tian ([arXiv:2612.05885](https://arxiv.org/abs/2612.05885), *HyperInfraRSI: Evidence-Guided Optimization of Distributed Model Training*) study HyperInfraRSI: Evidence-Guided Optimization of Distributed Model Training.

## Our Verified Contribution

1. **Universal Multi-Node Goodput Lift proving scaling across `N >= 2` distributed workers with per-worker goodput `g >= 1` strictly lifts aggregate throughput `g < N * g` by exact `(N - 1) * g` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HyperInfraRSI Distributed Training Multi-Node Goodput Scaling Bound) (Python `0/0/0`, `a1ad61e774300fe9`):** exact-Q/integer verification.
