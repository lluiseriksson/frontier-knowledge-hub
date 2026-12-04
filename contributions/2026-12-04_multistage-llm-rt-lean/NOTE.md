# Trajectory-Cost Optimization for Multi-Stage LLM Routing with Finite-Sample Deployment Guarantees: Constructive Lean 4 Universal three-stage routing budget bound proving cumulative stage costs `c1 + c2 + c3 <= B` bound final-stage escalation cost (`c3 <= B - (c1 + c2)`) and leave exact residual budget slack

- **Original Paper:** Xueyang Li, Naihao Xu, Gelei Xu, Ching-Hao Chiu, Kun Huang, Danny Z. Chen, [arXiv:2612.02027](https://arxiv.org/abs/2612.02027)
- **Date (UTC):** 2026-12-04T09:44:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`73c3ae308497efdc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_multistage_llm_rt.py`](src/verify_multistage_llm_rt.py), [`lean/MultistageLlmRt.lean`](lean/MultistageLlmRt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xueyang Li, Naihao Xu, Gelei Xu, Ching-Hao Chiu, Kun Huang, Danny Z. Chen ([arXiv:2612.02027](https://arxiv.org/abs/2612.02027), *Trajectory-Cost Optimization for Multi-Stage LLM Routing with Finite-Sample Deployment Guarantees*) study Trajectory-Cost Optimization for Multi-Stage LLM Routing with Finite-Sample Deployment Guarantees.

## Our Verified Contribution

1. **Universal three-stage routing budget bound proving cumulative stage costs `c1 + c2 + c3 <= B` bound final-stage escalation cost (`c3 <= B - (c1 + c2)`) and leave exact residual budget slack (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multi-Stage LLM-Routing Trajectory-Cost Budget Feasibility Law) (Python `0/0/0`, `73c3ae308497efdc`):** exact-Q/integer verification.
