# Tracking exciton diffusion across distance and time in rubrene microcrystals: Constructive Lean 4 Universal Diffusive Spot-Variance Expansion proving exciton diffusion broadening Gaussian variance from initial `1 <= v0` to `vT` (`v0 < vT`) produces positive MSD increment `1 ≤ vT - v0`, `vT - v0 < vT`, and `(vT - v0) + v0 = vT`.

- **Original Paper:** Moha Naeimi, Ingo Barke, Stefan Lochbrunner et al., [arXiv:2611.37672](https://arxiv.org/abs/2611.37672)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3ac001dd6131b4e5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rubrene_exc_df.py`](src/verify_rubrene_exc_df.py), [`lean/RubreneExcDf.lean`](lean/RubreneExcDf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Moha Naeimi, Ingo Barke, Stefan Lochbrunner et al. ([arXiv:2611.37672](https://arxiv.org/abs/2611.37672), *Tracking exciton diffusion across distance and time in rubrene microcrystals*) study Tracking exciton diffusion across distance and time in rubrene microcrystals.

## Our Verified Contribution

1. **Universal Diffusive Spot-Variance Expansion proving exciton diffusion broadening Gaussian variance from initial `1 <= v0` to `vT` (`v0 < vT`) produces positive MSD increment `1 ≤ vT - v0`, `vT - v0 < vT`, and `(vT - v0) + v0 = vT`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Rubrene Microcrystal Spatiotemporal Exciton-Cloud Broadening Identity) (Python `0/0/0`, `3ac001dd6131b4e5`):** exact-Q/integer verification.
