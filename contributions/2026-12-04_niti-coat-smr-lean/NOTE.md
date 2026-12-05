# Effect of microstructural inhomogeneity on load-dependent mechanical response and thermally induced shape memory recovery in plasma-sprayed NiTi coatings: Constructive Lean 4 Universal Shape-Memory Strain Balance proving total indentation strain `tot = rec + res` with plastic residual `1 <= res` strictly bounds thermally recovered strain `rec < tot` with `tot - rec = res`.

- **Original Paper:** Jan Tomastik, Lukas Vaclavek, Jaromir Kopecek et al., [arXiv:2611.39187](https://arxiv.org/abs/2611.39187)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4287a0f6dfb5dc03`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_niti_coat_smr.py`](src/verify_niti_coat_smr.py), [`lean/NitiCoatSmr.lean`](lean/NitiCoatSmr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jan Tomastik, Lukas Vaclavek, Jaromir Kopecek et al. ([arXiv:2611.39187](https://arxiv.org/abs/2611.39187), *Effect of microstructural inhomogeneity on load-dependent mechanical response and thermally induced shape memory recovery in plasma-sprayed NiTi coatings*) study Effect of microstructural inhomogeneity on load-dependent mechanical response and thermally induced shape memory recovery in plasma-sprayed NiTi coatings.

## Our Verified Contribution

1. **Universal Shape-Memory Strain Balance proving total indentation strain `tot = rec + res` with plastic residual `1 <= res` strictly bounds thermally recovered strain `rec < tot` with `tot - rec = res`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Plasma-Sprayed NiTi Coating Shape-Memory Strain-Recovery Conservation) (Python `0/0/0`, `4287a0f6dfb5dc03`):** exact-Q/integer verification.
