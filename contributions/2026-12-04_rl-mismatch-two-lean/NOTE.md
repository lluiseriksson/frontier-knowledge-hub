# Refresh or Reweight? Two Kinds of Training-Inference Mismatch in LLM Reinforcement Learning: Constructive Lean 4 Universal mismatch-attribution partition proving total training-inference divergence (`dStale + dPrec = dTot`) bounds both policy-staleness (`dStale <= dTot`) and numerical-kernel mismatch (`dPrec <= dTot`)

- **Original Paper:** Runguo Li, Dezhen Lu, Lingxiang Gao, [arXiv:2612.02058](https://arxiv.org/abs/2612.02058)
- **Date (UTC):** 2026-12-04T09:44:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`be4e6ceee9840737`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rl_mismatch_two.py`](src/verify_rl_mismatch_two.py), [`lean/RlMismatchTwo.lean`](lean/RlMismatchTwo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Runguo Li, Dezhen Lu, Lingxiang Gao ([arXiv:2612.02058](https://arxiv.org/abs/2612.02058), *Refresh or Reweight? Two Kinds of Training-Inference Mismatch in LLM Reinforcement Learning*) study Refresh or Reweight? Two Kinds of Training-Inference Mismatch in LLM Reinforcement Learning.

## Our Verified Contribution

1. **Universal mismatch-attribution partition proving total training-inference divergence (`dStale + dPrec = dTot`) bounds both policy-staleness (`dStale <= dTot`) and numerical-kernel mismatch (`dPrec <= dTot`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LLM Reinforcement-Learning Two-Source Train-Inference Mismatch Decomposition) (Python `0/0/0`, `be4e6ceee9840737`):** exact-Q/integer verification.
