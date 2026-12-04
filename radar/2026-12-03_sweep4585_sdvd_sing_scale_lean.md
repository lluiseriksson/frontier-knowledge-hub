# Sweep #4585 — SDVD Fine-Tuning with One Trainable Scale per Singular Value: Constructive Lean 4 Universal SDVD-vs-LoRA Parameter Dominance proving `r >= 1` singular-value scales strictly beat rank-`r` LoRA adapter cost `r * (2 * d)` whenever `d >= 1` (`arXiv:2612.00071`)

- **Date (UTC):** 2026-12-04T12:06:34Z
- **Original author(s):** Zijiang Yang ([arXiv:2612.00071](https://arxiv.org/abs/2612.00071))
- **Contribution:** `contributions/2026-12-04_sdvd-sing-scale-lean` (#4482)
- **Verification:** Python `0/0/0` (`7ec5c9c4786de366`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal SDVD-vs-LoRA Parameter Dominance proving `r >= 1` singular-value scales strictly beat rank-`r` LoRA adapter cost `r * (2 * d)` whenever `d >= 1` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SDVD Singular-Value Scale Parameter Compression vs LoRA) (`0/0/0`):** exact arithmetic audit (`7ec5c9c4786de366`).
