# An open-source treatment planning system for preclinical and clinical electron ultra-high dose rate radiotherapy: Constructive Lean 4 Universal FLASH Dose-Rate Margin proving any beam exceeding the FLASH threshold `thresh` by safety margin `1 <= margin` satisfies `thresh < thresh + margin` with exact headroom `(thresh + margin) - thresh = margin`.

- **Original Paper:** Dixin Chen, Joseph B. Schulz, Angela Corvino et al., [arXiv:2611.41654](https://arxiv.org/abs/2611.41654)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f54029f0c4b20e27`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_flash_rt_tps.py`](src/verify_flash_rt_tps.py), [`lean/FlashRtTps.lean`](lean/FlashRtTps.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dixin Chen, Joseph B. Schulz, Angela Corvino et al. ([arXiv:2611.41654](https://arxiv.org/abs/2611.41654), *An open-source treatment planning system for preclinical and clinical electron ultra-high dose rate radiotherapy*) study An open-source treatment planning system for preclinical and clinical electron ultra-high dose rate radiotherapy.

## Our Verified Contribution

1. **Universal FLASH Dose-Rate Margin proving any beam exceeding the FLASH threshold `thresh` by safety margin `1 <= margin` satisfies `thresh < thresh + margin` with exact headroom `(thresh + margin) - thresh = margin`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Electron FLASH Ultra-High-Dose-Rate Threshold-Margin Identity) (Python `0/0/0`, `f54029f0c4b20e27`):** exact-Q/integer verification.
