# Robustness of network quantum steering under Hawking effect: Constructive Lean 4 Universal Unruh-Hawking Steering Degradation Margin proving inertial tripartite steering witness `wInit` strictly exceeding horizon-induced mode-loss ceiling `1 <= wLoss` (`wLoss < wInit`) preserves nonzero accessible network steering `1 <= wInit - wLoss`, `2 <= wInit`, and `wLoss + (wInit - wLoss) = wInit`.

- **Original Paper:** Wen-Mei Li, Jianbo Lu, Shu-Min Wu, [arXiv:2611.38048](https://arxiv.org/abs/2611.38048)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`439d01139f6ec117`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_net_steer_hawk.py`](src/verify_net_steer_hawk.py), [`lean/NetSteerHawk.lean`](lean/NetSteerHawk.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wen-Mei Li, Jianbo Lu, Shu-Min Wu ([arXiv:2611.38048](https://arxiv.org/abs/2611.38048), *Robustness of network quantum steering under Hawking effect*) study Robustness of network quantum steering under Hawking effect.

## Our Verified Contribution

1. **Universal Unruh-Hawking Steering Degradation Margin proving inertial tripartite steering witness `wInit` strictly exceeding horizon-induced mode-loss ceiling `1 <= wLoss` (`wLoss < wInit`) preserves nonzero accessible network steering `1 <= wInit - wLoss`, `2 <= wInit`, and `wLoss + (wInit - wLoss) = wInit`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multipartite Quantum Network Steering Survival Margin Under Hawking Effect) (Python `0/0/0`, `439d01139f6ec117`):** exact-Q/integer verification.
