# Agentic Hill Climbing: Test-Time Policy Optimization for Robot Learning: Constructive Lean 4 Universal Two-Step Greedy Policy Ascent proving accept-if-better updates `v1 = max v0 c1`, `v2 = max v1 c2` guarantee monotone non-regression `v0 <= v1 <= v2` and strict improvement whenever either candidate beats `v0`

- **Original Paper:** Wenxuan Yuan, Haoyu Wang, Yiming Yang, Xiaohang Tang, Zhuo Sun, Xiaoyuan Cheng, [arXiv:2612.05579](https://arxiv.org/abs/2612.05579)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`47372b29f89fdfc9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_agent_hill_climb.py`](src/verify_agent_hill_climb.py), [`lean/AgentHillClimb.lean`](lean/AgentHillClimb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wenxuan Yuan, Haoyu Wang, Yiming Yang, Xiaohang Tang, Zhuo Sun, Xiaoyuan Cheng ([arXiv:2612.05579](https://arxiv.org/abs/2612.05579), *Agentic Hill Climbing: Test-Time Policy Optimization for Robot Learning*) study Agentic Hill Climbing: Test-Time Policy Optimization for Robot Learning.

## Our Verified Contribution

1. **Universal Two-Step Greedy Policy Ascent proving accept-if-better updates `v1 = max v0 c1`, `v2 = max v1 c2` guarantee monotone non-regression `v0 <= v1 <= v2` and strict improvement whenever either candidate beats `v0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Agentic Hill-Climbing Test-Time Policy Monotonicity) (Python `0/0/0`, `47372b29f89fdfc9`):** exact-Q/integer verification.
