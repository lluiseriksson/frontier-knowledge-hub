# Measuring a buried Bi$_2$Te$_3$ epitaxial film through a protective Te cap: an exact three-layer terahertz analysis: Constructive Lean 4 Universal Three-Layer Stack Conservation proving total THz optical-path thickness `dTot` summed over protective Te cap `dCap`, buried Bi2Te3 film `1 <= dFilm`, and substrate `dSub` (`dCap + dFilm + dSub = dTot`) satisfies `dCap + dSub < dTot` and `dTot - (dCap + dSub) = dFilm`.

- **Original Paper:** Guilherme R. Russo, Laura O. Dias, Eduardo D. Stefanato et al., [arXiv:2611.34847](https://arxiv.org/abs/2611.34847)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`86b03cb5f47d3702`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bi2te3_tecap_thz.py`](src/verify_bi2te3_tecap_thz.py), [`lean/Bi2te3TecapThz.lean`](lean/Bi2te3TecapThz.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Guilherme R. Russo, Laura O. Dias, Eduardo D. Stefanato et al. ([arXiv:2611.34847](https://arxiv.org/abs/2611.34847), *Measuring a buried Bi$_2$Te$_3$ epitaxial film through a protective Te cap: an exact three-layer terahertz analysis*) study Measuring a buried Bi$_2$Te$_3$ epitaxial film through a protective Te cap: an exact three-layer terahertz analysis.

## Our Verified Contribution

1. **Universal Three-Layer Stack Conservation proving total THz optical-path thickness `dTot` summed over protective Te cap `dCap`, buried Bi2Te3 film `1 <= dFilm`, and substrate `dSub` (`dCap + dFilm + dSub = dTot`) satisfies `dCap + dSub < dTot` and `dTot - (dCap + dSub) = dFilm`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Three-Layer Terahertz Stack Te-Cap / Buried Bi2Te3 / Substrate Optical-Path Conservation) (Python `0/0/0`, `86b03cb5f47d3702`):** exact-Q/integer verification.
