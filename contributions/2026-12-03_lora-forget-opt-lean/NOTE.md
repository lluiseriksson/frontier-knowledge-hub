# What Predicts Forgetting in LoRA Fine-Tuning Across Optimizers: Constructive Lean 4 Universal forgetting-conservation criterion proving under `accRet <= accBase`, catastrophic forgetting drop `accBase - accRet` vanishes IFF post-LoRA retention equals base capability (`accRet = accBase`)

- **Original Paper:** Zhiyong Jin, [arXiv:2612.02912](https://arxiv.org/abs/2612.02912)
- **Date (UTC):** 2026-12-04T04:51:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4c529e05a15fffdc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lora_forget_opt.py`](src/verify_lora_forget_opt.py), [`lean/LoraForgetOpt.lean`](lean/LoraForgetOpt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhiyong Jin ([arXiv:2612.02912](https://arxiv.org/abs/2612.02912), *What Predicts Forgetting in LoRA Fine-Tuning Across Optimizers*) study What Predicts Forgetting in LoRA Fine-Tuning Across Optimizers.

## Our Verified Contribution

1. **Universal forgetting-conservation criterion proving under `accRet <= accBase`, catastrophic forgetting drop `accBase - accRet` vanishes IFF post-LoRA retention equals base capability (`accRet = accBase`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LoRA Fine-Tuning Retention-Forgetting Zero-Drop Equivalence) (Python `0/0/0`, `4c529e05a15fffdc`):** exact-Q/integer verification.
