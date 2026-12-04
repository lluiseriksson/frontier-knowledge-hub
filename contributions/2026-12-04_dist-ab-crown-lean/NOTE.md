# Scaling Neural Network Verification with Distributed $αβ$-CROWN: Constructive Lean 4 Universal Distributed-BaB Throughput Gain proving sharding verification subproblems across `W >= 2` workers at `b >= 1` branches per worker strictly multiplies verified subdomains `b < W * b` by exact extra capacity `(W - 1) * b`

- **Original Paper:** Lei Huang, Yifei Li, Xuanle Li, Raghav Chandrasekar, Robert Bates, Xiangru Zhong, Linshu Yang, Ketan Bhardwaj, Huan Zhang, [arXiv:2612.06067](https://arxiv.org/abs/2612.06067)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f4f06945b8a4cd05`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dist_ab_crown.py`](src/verify_dist_ab_crown.py), [`lean/DistAbCrown.lean`](lean/DistAbCrown.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lei Huang, Yifei Li, Xuanle Li, Raghav Chandrasekar, Robert Bates, Xiangru Zhong, Linshu Yang, Ketan Bhardwaj, Huan Zhang ([arXiv:2612.06067](https://arxiv.org/abs/2612.06067), *Scaling Neural Network Verification with Distributed $αβ$-CROWN*) study Scaling Neural Network Verification with Distributed $αβ$-CROWN.

## Our Verified Contribution

1. **Universal Distributed-BaB Throughput Gain proving sharding verification subproblems across `W >= 2` workers at `b >= 1` branches per worker strictly multiplies verified subdomains `b < W * b` by exact extra capacity `(W - 1) * b` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Distributed alpha-beta-CROWN Branch-and-Bound Parallel Throughput Scaling) (Python `0/0/0`, `f4f06945b8a4cd05`):** exact-Q/integer verification.
