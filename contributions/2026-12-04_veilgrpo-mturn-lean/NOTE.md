# VeilGRPO: Observation-Masked GRPO for Robust Multi-Turn LLM Agents: Constructive Lean 4 Universal Observation-Masking Conservation proving masking `tObs >= 1` environment-observation tokens out of `tTot = tAct + tObs` multi-turn tokens strictly focuses GRPO policy-gradient updates onto agent-action tokens `tAct < tTot ∧ tTot - tAct = tObs`

- **Original Paper:** Jianwei Sun, Jiaxuan Xie, Shichen Yang, Wenhui Luo, Yifeng He, Xuan Ji, Blaze Zhang, Alex Wei, [arXiv:2612.05497](https://arxiv.org/abs/2612.05497)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3c7265d637740343`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_veilgrpo_mturn.py`](src/verify_veilgrpo_mturn.py), [`lean/VeilgrpoMturn.lean`](lean/VeilgrpoMturn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jianwei Sun, Jiaxuan Xie, Shichen Yang, Wenhui Luo, Yifeng He, Xuan Ji, Blaze Zhang, Alex Wei ([arXiv:2612.05497](https://arxiv.org/abs/2612.05497), *VeilGRPO: Observation-Masked GRPO for Robust Multi-Turn LLM Agents*) study VeilGRPO: Observation-Masked GRPO for Robust Multi-Turn LLM Agents.

## Our Verified Contribution

1. **Universal Observation-Masking Conservation proving masking `tObs >= 1` environment-observation tokens out of `tTot = tAct + tObs` multi-turn tokens strictly focuses GRPO policy-gradient updates onto agent-action tokens `tAct < tTot ∧ tTot - tAct = tObs` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VeilGRPO Observation-Masked Multi-Turn Policy-Gradient Token Conservation) (Python `0/0/0`, `3c7265d637740343`):** exact-Q/integer verification.
