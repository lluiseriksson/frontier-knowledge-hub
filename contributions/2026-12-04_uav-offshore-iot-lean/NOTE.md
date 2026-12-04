# Throughput Optimization for Multi-UAV-Assisted Offshore Internet of Things: A Hypergraph Approach: Constructive Lean 4 Universal 3-UAV Hyperedge Sum-Rate Monotonicity proving per-link rate gains (`a1 <= b1`, `a2 <= b2`, `a3 <= b3`) lift aggregate offshore throughput `a1 + a2 + a3 <= b1 + b2 + b3` by exact additive gain `(b1 - a1) + (b2 - a2) + (b3 - a3)`

- **Original Paper:** Shuang Qi, Bin Lin, Xu Hu, Chaoyue Zhang, Luyao Zheng, Liping Qian, Yuan Wu, [arXiv:2612.05771](https://arxiv.org/abs/2612.05771)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`630dbaf194bab37a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_uav_offshore_iot.py`](src/verify_uav_offshore_iot.py), [`lean/UavOffshoreIot.lean`](lean/UavOffshoreIot.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shuang Qi, Bin Lin, Xu Hu, Chaoyue Zhang, Luyao Zheng, Liping Qian, Yuan Wu ([arXiv:2612.05771](https://arxiv.org/abs/2612.05771), *Throughput Optimization for Multi-UAV-Assisted Offshore Internet of Things: A Hypergraph Approach*) study Throughput Optimization for Multi-UAV-Assisted Offshore Internet of Things: A Hypergraph Approach.

## Our Verified Contribution

1. **Universal 3-UAV Hyperedge Sum-Rate Monotonicity proving per-link rate gains (`a1 <= b1`, `a2 <= b2`, `a3 <= b3`) lift aggregate offshore throughput `a1 + a2 + a3 <= b1 + b2 + b3` by exact additive gain `(b1 - a1) + (b2 - a2) + (b3 - a3)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multi-UAV Offshore IoT Hypergraph Aggregate Throughput Monotonicity) (Python `0/0/0`, `630dbaf194bab37a`):** exact-Q/integer verification.
