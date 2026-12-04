# Whose Risk Is It? Session-Level Risk Control for Selective Answering When Users Rephrase After a Refusal: Constructive Lean 4 Universal multi-turn conformal-risk inflation bound proving `k >= 2` user rephrase attempts at per-query risk `a >= 1` strictly inflate the union risk budget (`a < k * a`) by exact `(k - 1) * a`

- **Original Paper:** Zhongliang Guo, Yan Lin, Yifei Qian, Chun Tong Lei, Shuai Zhao, Chun Pong Lau, [arXiv:2612.03821](https://arxiv.org/abs/2612.03821)
- **Date (UTC):** 2026-12-04T04:50:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5a7687bdec451e4c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sess_risk_rephrase.py`](src/verify_sess_risk_rephrase.py), [`lean/SessRiskRephrase.lean`](lean/SessRiskRephrase.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhongliang Guo, Yan Lin, Yifei Qian, Chun Tong Lei, Shuai Zhao, Chun Pong Lau ([arXiv:2612.03821](https://arxiv.org/abs/2612.03821), *Whose Risk Is It? Session-Level Risk Control for Selective Answering When Users Rephrase After a Refusal*) study Whose Risk Is It? Session-Level Risk Control for Selective Answering When Users Rephrase After a Refusal.

## Our Verified Contribution

1. **Universal multi-turn conformal-risk inflation bound proving `k >= 2` user rephrase attempts at per-query risk `a >= 1` strictly inflate the union risk budget (`a < k * a`) by exact `(k - 1) * a` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Session-Level Selective-Answering Union-Risk Inflation Under User Rephrases) (Python `0/0/0`, `5a7687bdec451e4c`):** exact-Q/integer verification.
