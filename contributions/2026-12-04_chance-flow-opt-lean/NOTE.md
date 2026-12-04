# Chance-Constrained Flow Optimization: Constructive Lean 4 Universal Boole-Union Risk Allocation proving three flow chance-constraint risk budgets summing within `e1 + e2 + e3 <= eTot <= S` guarantee joint satisfaction probability `S - eTot <= S - (e1 + e2 + e3)`

- **Original Paper:** Zifan Wang, Riccardo De Santi, Michael M. Zavlanos, Andreas Krause, Karl H. Johansson, [arXiv:2612.05770](https://arxiv.org/abs/2612.05770)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6ba3aac6354e5026`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_chance_flow_opt.py`](src/verify_chance_flow_opt.py), [`lean/ChanceFlowOpt.lean`](lean/ChanceFlowOpt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zifan Wang, Riccardo De Santi, Michael M. Zavlanos, Andreas Krause, Karl H. Johansson ([arXiv:2612.05770](https://arxiv.org/abs/2612.05770), *Chance-Constrained Flow Optimization*) study Chance-Constrained Flow Optimization.

## Our Verified Contribution

1. **Universal Boole-Union Risk Allocation proving three flow chance-constraint risk budgets summing within `e1 + e2 + e3 <= eTot <= S` guarantee joint satisfaction probability `S - eTot <= S - (e1 + e2 + e3)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Chance-Constrained Flow Optimization Union-Bound Reliability Guarantee) (Python `0/0/0`, `6ba3aac6354e5026`):** exact-Q/integer verification.
