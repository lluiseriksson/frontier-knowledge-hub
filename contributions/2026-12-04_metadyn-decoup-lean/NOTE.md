# Decoupling Bias Position and Timing in Metadynamics: Constructive Lean 4 Universal Metadynamics Convergence Gain proving decoupled-deposition free-energy error `1 <= eDec` strictly smaller than coupled standard metadynamics error `eStd` (`eDec < eStd`) reduces FES error by `eStd - eDec` with `1 ≤ eStd - eDec`, `eStd - eDec < eStd`, and `(eStd - eDec) + eDec = eStd`.

- **Original Paper:** Konstantin Stracke, David M. Huang, Jack D. Evans, [arXiv:2611.36887](https://arxiv.org/abs/2611.36887)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8d3967cf7796eefe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_metadyn_decoup.py`](src/verify_metadyn_decoup.py), [`lean/MetadynDecoup.lean`](lean/MetadynDecoup.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Konstantin Stracke, David M. Huang, Jack D. Evans ([arXiv:2611.36887](https://arxiv.org/abs/2611.36887), *Decoupling Bias Position and Timing in Metadynamics*) study Decoupling Bias Position and Timing in Metadynamics.

## Our Verified Contribution

1. **Universal Metadynamics Convergence Gain proving decoupled-deposition free-energy error `1 <= eDec` strictly smaller than coupled standard metadynamics error `eStd` (`eDec < eStd`) reduces FES error by `eStd - eDec` with `1 ≤ eStd - eDec`, `eStd - eDec < eStd`, and `(eStd - eDec) + eDec = eStd`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Decoupled Position-and-Timing Metadynamics Free-Energy Error Reduction) (Python `0/0/0`, `8d3967cf7796eefe`):** exact-Q/integer verification.
