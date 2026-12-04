# Recovering LoRA Adapter Weights from Log-Probabilities: Constructive Lean 4 Universal LoRA Recovery Query Lower Bound proving query budget `d * r <= q` for positive rank `r >= 1` and ambient dimension `d >= 1` bounds both `r <= q` and `d <= q`

- **Original Paper:** Xujun Che, Xi Niu, Haopeng Zhang, Depeng Xu, [arXiv:2612.00549](https://arxiv.org/abs/2612.00549)
- **Date (UTC):** 2026-12-04T12:05:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d0c2c5894bdec15e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lora_logprob_recov.py`](src/verify_lora_logprob_recov.py), [`lean/LoraLogprobRecov.lean`](lean/LoraLogprobRecov.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xujun Che, Xi Niu, Haopeng Zhang, Depeng Xu ([arXiv:2612.00549](https://arxiv.org/abs/2612.00549), *Recovering LoRA Adapter Weights from Log-Probabilities*) study Recovering LoRA Adapter Weights from Log-Probabilities.

## Our Verified Contribution

1. **Universal LoRA Recovery Query Lower Bound proving query budget `d * r <= q` for positive rank `r >= 1` and ambient dimension `d >= 1` bounds both `r <= q` and `d <= q` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LoRA Adapter Log-Probability Query Complexity Bound) (Python `0/0/0`, `d0c2c5894bdec15e`):** exact-Q/integer verification.
