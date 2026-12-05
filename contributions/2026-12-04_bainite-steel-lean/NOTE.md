# Deep Learning Quantification of Bainite Fractions from Optical Micrographs of Bearing Steel: Constructive Lean 4 Universal Dual-Phase Micrograph Pixel Conservation proving segmenting `tot` steel-micrograph pixels into bainite `bain` and martensite/matrix `1 <= mart` (`bain + mart = tot`) satisfies `bain < tot` and `tot - bain = mart`.

- **Original Paper:** Sebastián Echeverri Restrepo, Stephan Baggeröhr, Hanzheng Huang et al., [arXiv:2611.41545](https://arxiv.org/abs/2611.41545)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fcc6926ce3cd65bf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bainite_steel.py`](src/verify_bainite_steel.py), [`lean/BainiteSteel.lean`](lean/BainiteSteel.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sebastián Echeverri Restrepo, Stephan Baggeröhr, Hanzheng Huang et al. ([arXiv:2611.41545](https://arxiv.org/abs/2611.41545), *Deep Learning Quantification of Bainite Fractions from Optical Micrographs of Bearing Steel*) study Deep Learning Quantification of Bainite Fractions from Optical Micrographs of Bearing Steel.

## Our Verified Contribution

1. **Universal Dual-Phase Micrograph Pixel Conservation proving segmenting `tot` steel-micrograph pixels into bainite `bain` and martensite/matrix `1 <= mart` (`bain + mart = tot`) satisfies `bain < tot` and `tot - bain = mart`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bearing-Steel Optical-Micrograph Bainite/Martensite Phase-Fraction Conservation) (Python `0/0/0`, `fcc6926ce3cd65bf`):** exact-Q/integer verification.
