# Not Intruders, but Over-Amplified Directions: Rethinking Forgetting in LoRA and Full Fine-Tuning: Constructive Lean 4 Universal update-damping bound proving shrinking an over-amplified singular direction from `sr` to `ss <= sr` reduces squared perturbation norm (`ss * ss <= sr * sr`), strictly lowering forgetting energy when `ss < sr`

- **Original Paper:** Rongguang Liang, Renchi Yang, [arXiv:2612.03595](https://arxiv.org/abs/2612.03595)
- **Date (UTC):** 2026-12-04T04:50:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8d9cc795696b5907`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lora_overamp_forgt.py`](src/verify_lora_overamp_forgt.py), [`lean/LoraOverampForgt.lean`](lean/LoraOverampForgt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rongguang Liang, Renchi Yang ([arXiv:2612.03595](https://arxiv.org/abs/2612.03595), *Not Intruders, but Over-Amplified Directions: Rethinking Forgetting in LoRA and Full Fine-Tuning*) study Not Intruders, but Over-Amplified Directions: Rethinking Forgetting in LoRA and Full Fine-Tuning.

## Our Verified Contribution

1. **Universal update-damping bound proving shrinking an over-amplified singular direction from `sr` to `ss <= sr` reduces squared perturbation norm (`ss * ss <= sr * sr`), strictly lowering forgetting energy when `ss < sr` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LoRA Over-Amplified Direction Spectral-Magnitude Shrinkage Bound) (Python `0/0/0`, `8d9cc795696b5907`):** exact-Q/integer verification.
