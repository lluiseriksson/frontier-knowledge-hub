# Bias Before Pixels: A Surrogate Framework for Auditing Demographic Bias in Text-to-Image Models: Constructive Lean 4 Universal auditing-compute reduction proving prompt-level surrogate evaluation (`p * cSurr`) beats `b`-image diffusion generation (`p * (b * cDiff)`) by exact `p * (b*cDiff - cSurr)` whenever `cSurr < b * cDiff`

- **Original Paper:** Rayyan Ahmed, Enzo Tartaglione, Stephan Alaniz, [arXiv:2612.03974](https://arxiv.org/abs/2612.03974)
- **Date (UTC):** 2026-12-04T02:34:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`876caa3b61939b62`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_t2i_surrogate_audit.py`](src/verify_t2i_surrogate_audit.py), [`lean/T2iSurrogateAudit.lean`](lean/T2iSurrogateAudit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rayyan Ahmed, Enzo Tartaglione, Stephan Alaniz ([arXiv:2612.03974](https://arxiv.org/abs/2612.03974), *Bias Before Pixels: A Surrogate Framework for Auditing Demographic Bias in Text-to-Image Models*) study Bias Before Pixels: A Surrogate Framework for Auditing Demographic Bias in Text-to-Image Models.

## Our Verified Contribution

1. **Universal auditing-compute reduction proving prompt-level surrogate evaluation (`p * cSurr`) beats `b`-image diffusion generation (`p * (b * cDiff)`) by exact `p * (b*cDiff - cSurr)` whenever `cSurr < b * cDiff` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bias-Before-Pixels Surrogate Demographic Auditing Compute Dominance) (Python `0/0/0`, `876caa3b61939b62`):** exact-Q/integer verification.
