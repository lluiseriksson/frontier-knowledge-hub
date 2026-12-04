# Learning a Unified Policy for Flexible Job-Shop Scheduling With Composable Timing Rules: Constructive Lean 4 Universal Two-Operation Precedence Makespan Lower Bound proving that if operation 2 starts after operation 1 finishes (`s1 + d1 <= s2`) and completes within schedule makespan (`s2 + d2 <= mk`), then `s1 + d1 + d2 <= mk`

- **Original Paper:** Ziheng Zhang, Wei Zhang, Xin Lou, Hao Zhang, [arXiv:2612.05285](https://arxiv.org/abs/2612.05285)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6b0a05a5cdd38557`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fjsp_comp_rules.py`](src/verify_fjsp_comp_rules.py), [`lean/FjspCompRules.lean`](lean/FjspCompRules.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ziheng Zhang, Wei Zhang, Xin Lou, Hao Zhang ([arXiv:2612.05285](https://arxiv.org/abs/2612.05285), *Learning a Unified Policy for Flexible Job-Shop Scheduling With Composable Timing Rules*) study Learning a Unified Policy for Flexible Job-Shop Scheduling With Composable Timing Rules.

## Our Verified Contribution

1. **Universal Two-Operation Precedence Makespan Lower Bound proving that if operation 2 starts after operation 1 finishes (`s1 + d1 <= s2`) and completes within schedule makespan (`s2 + d2 <= mk`), then `s1 + d1 + d2 <= mk` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Flexible Job-Shop Scheduling Composable Precedence-Chain Makespan Bound) (Python `0/0/0`, `6b0a05a5cdd38557`):** exact-Q/integer verification.
