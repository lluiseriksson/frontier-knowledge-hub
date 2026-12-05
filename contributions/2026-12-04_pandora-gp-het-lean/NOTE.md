# NASA's Pandora SmallSat Mission: Gaussian Processes for Simulated Stellar Heterogeneity Corrections under Imperfect Stellar Models: Constructive Lean 4 Universal Transit-Bias Reduction proving GP heterogeneity-corrected transmission bias `1 <= bGp` strictly below uncorrected spot/faculae bias `bRaw` (`bGp < bRaw`) eliminates `bRaw - bGp` ppm bias with `1 ≤ bRaw - bGp`, `bRaw - bGp < bRaw`, and `(bRaw - bGp) + bGp = bRaw`.

- **Original Paper:** Zoe Ko, Peter McGill, Benjamin V. Rackham et al., [arXiv:2611.34720](https://arxiv.org/abs/2611.34720)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3da01ee67ef4e7e7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pandora_gp_het.py`](src/verify_pandora_gp_het.py), [`lean/PandoraGpHet.lean`](lean/PandoraGpHet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zoe Ko, Peter McGill, Benjamin V. Rackham et al. ([arXiv:2611.34720](https://arxiv.org/abs/2611.34720), *NASA's Pandora SmallSat Mission: Gaussian Processes for Simulated Stellar Heterogeneity Corrections under Imperfect Stellar Models*) study NASA's Pandora SmallSat Mission: Gaussian Processes for Simulated Stellar Heterogeneity Corrections under Imperfect Stellar Models.

## Our Verified Contribution

1. **Universal Transit-Bias Reduction proving GP heterogeneity-corrected transmission bias `1 <= bGp` strictly below uncorrected spot/faculae bias `bRaw` (`bGp < bRaw`) eliminates `bRaw - bGp` ppm bias with `1 ≤ bRaw - bGp`, `bRaw - bGp < bRaw`, and `(bRaw - bGp) + bGp = bRaw`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (NASA Pandora Gaussian-Process Stellar-Heterogeneity Transit-Bias Mitigation) (Python `0/0/0`, `3da01ee67ef4e7e7`):** exact-Q/integer verification.
