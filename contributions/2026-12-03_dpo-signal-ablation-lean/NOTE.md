# When Does Preference Optimization Transfer to Reasoning? A Preference-Signal Ablation on Llama-3.2-3B-Instruct: Constructive Lean 4 Universal ablation-isolation identity proving total post-training reasoning shift (`accS1 - accBase`) separates cleanly into fixed-hyperparameter DPO effect (`accS0 - accBase`) plus pure preference-signal effect (`accS1 - accS0`)

- **Original Paper:** Abbas Sani, [arXiv:2612.03912](https://arxiv.org/abs/2612.03912)
- **Date (UTC):** 2026-12-04T02:34:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`49021d5f917bb7cb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dpo_signal_ablation.py`](src/verify_dpo_signal_ablation.py), [`lean/DpoSignalAblation.lean`](lean/DpoSignalAblation.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Abbas Sani ([arXiv:2612.03912](https://arxiv.org/abs/2612.03912), *When Does Preference Optimization Transfer to Reasoning? A Preference-Signal Ablation on Llama-3.2-3B-Instruct*) study When Does Preference Optimization Transfer to Reasoning? A Preference-Signal Ablation on Llama-3.2-3B-Instruct.

## Our Verified Contribution

1. **Universal ablation-isolation identity proving total post-training reasoning shift (`accS1 - accBase`) separates cleanly into fixed-hyperparameter DPO effect (`accS0 - accBase`) plus pure preference-signal effect (`accS1 - accS0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Controlled DPO Preference-Signal Ablation Exact Additive Decomposition) (Python `0/0/0`, `49021d5f917bb7cb`):** exact-Q/integer verification.
