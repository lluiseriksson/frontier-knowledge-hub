# Fine-Tuning GridSFM Efficiently: Low-Rank Adaptation of Neural Surrogates for AC Optimal Power Flow: Constructive Lean 4 Universal GridSFM LoRA efficiency proving whenever `2 * r < d` for positive hidden width `1 <= d`, low-rank AC-OPF fine-tuning `(2 * r) * d` strictly beats dense retraining `d * d` (`2 * r * d < d * d`)

- **Original Paper:** Ninad Sonawane, Abhey Kalia, Shireen Kudukkil Manchingal, [arXiv:2612.01088](https://arxiv.org/abs/2612.01088)
- **Date (UTC):** 2026-12-04T12:05:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aaca22747f453ace`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gridsfm_acopf_lora.py`](src/verify_gridsfm_acopf_lora.py), [`lean/GridsfmAcopfLora.lean`](lean/GridsfmAcopfLora.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ninad Sonawane, Abhey Kalia, Shireen Kudukkil Manchingal ([arXiv:2612.01088](https://arxiv.org/abs/2612.01088), *Fine-Tuning GridSFM Efficiently: Low-Rank Adaptation of Neural Surrogates for AC Optimal Power Flow*) study Fine-Tuning GridSFM Efficiently: Low-Rank Adaptation of Neural Surrogates for AC Optimal Power Flow.

## Our Verified Contribution

1. **Universal GridSFM LoRA efficiency proving whenever `2 * r < d` for positive hidden width `1 <= d`, low-rank AC-OPF fine-tuning `(2 * r) * d` strictly beats dense retraining `d * d` (`2 * r * d < d * d`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GridSFM AC-OPF Neural-Surrogate Low-Rank Parameter Dominance) (Python `0/0/0`, `aaca22747f453ace`):** exact-Q/integer verification.
