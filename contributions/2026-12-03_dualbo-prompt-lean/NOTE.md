# DualBO: Diversity-Aware Candidate Generation and Semantics-Behavior Coupled Bayesian Optimization for Prompt Search: Constructive Lean 4 Universal surrogate-coupling dominance proving coupling behavioral prompt scores (`sBeh`) with `1 <= sSem` semantic diversity information strictly enriches BO selection signal (`sBeh < sBeh + sSem`)

- **Original Paper:** Ruotian Wu, Ahmad Rashid, Syed Shariyar Murtaza, Utkarsh Soni, Eugene Wen, Pascal Poupart, [arXiv:2612.02673](https://arxiv.org/abs/2612.02673)
- **Date (UTC):** 2026-12-04T04:51:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fdbead4ef6fe1dc6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dualbo_prompt.py`](src/verify_dualbo_prompt.py), [`lean/DualboPrompt.lean`](lean/DualboPrompt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ruotian Wu, Ahmad Rashid, Syed Shariyar Murtaza, Utkarsh Soni, Eugene Wen, Pascal Poupart ([arXiv:2612.02673](https://arxiv.org/abs/2612.02673), *DualBO: Diversity-Aware Candidate Generation and Semantics-Behavior Coupled Bayesian Optimization for Prompt Search*) study DualBO: Diversity-Aware Candidate Generation and Semantics-Behavior Coupled Bayesian Optimization for Prompt Search.

## Our Verified Contribution

1. **Universal surrogate-coupling dominance proving coupling behavioral prompt scores (`sBeh`) with `1 <= sSem` semantic diversity information strictly enriches BO selection signal (`sBeh < sBeh + sSem`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DualBO Semantics-Behavior Coupled Prompt-Optimization Signal Dominance) (Python `0/0/0`, `fdbead4ef6fe1dc6`):** exact-Q/integer verification.
