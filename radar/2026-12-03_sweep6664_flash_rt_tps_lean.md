# Sweep #6664 — An open-source treatment planning system for preclinical and clinical electron ultra-high dose rate radiotherapy: Constructive Lean 4 Universal FLASH Dose-Rate Margin proving any beam exceeding the FLASH threshold `thresh` by safety margin `1 <= margin` satisfies `thresh < thresh + margin` with exact headroom `(thresh + margin) - thresh = margin`. (`arXiv:2611.41654`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Dixin Chen, Joseph B. Schulz, Angela Corvino et al. ([arXiv:2611.41654](https://arxiv.org/abs/2611.41654))
- **Contribution:** `contributions/2026-12-04_flash-rt-tps-lean` (#6403)
- **Verification:** Python `0/0/0` (`f54029f0c4b20e27`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal FLASH Dose-Rate Margin proving any beam exceeding the FLASH threshold `thresh` by safety margin `1 <= margin` satisfies `thresh < thresh + margin` with exact headroom `(thresh + margin) - thresh = margin`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Electron FLASH Ultra-High-Dose-Rate Threshold-Margin Identity) (`0/0/0`):** exact arithmetic audit (`f54029f0c4b20e27`).
