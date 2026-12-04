# Sweep #4245 — Fine-Tuning GridSFM Efficiently: Low-Rank Adaptation of Neural Surrogates for AC Optimal Power Flow: Constructive Lean 4 Universal GridSFM LoRA efficiency proving whenever `2 * r < d` for positive hidden width `1 <= d`, low-rank AC-OPF fine-tuning `(2 * r) * d` strictly beats dense retraining `d * d` (`2 * r * d < d * d`) (`arXiv:2612.01088`)

- **Date (UTC):** 2026-12-04T12:05:16Z
- **Original author(s):** Ninad Sonawane, Abhey Kalia, Shireen Kudukkil Manchingal ([arXiv:2612.01088](https://arxiv.org/abs/2612.01088))
- **Contribution:** `contributions/2026-12-04_gridsfm-acopf-lora-lean` (#4142)
- **Verification:** Python `0/0/0` (`aaca22747f453ace`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal GridSFM LoRA efficiency proving whenever `2 * r < d` for positive hidden width `1 <= d`, low-rank AC-OPF fine-tuning `(2 * r) * d` strictly beats dense retraining `d * d` (`2 * r * d < d * d`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (GridSFM AC-OPF Neural-Surrogate Low-Rank Parameter Dominance) (`0/0/0`):** exact arithmetic audit (`aaca22747f453ace`).
