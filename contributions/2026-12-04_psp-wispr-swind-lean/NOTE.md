# Statistical Analysis of Solar Wind Density Enhancements in Parker Solar Probe/WISPR-I Observations using Machine Learning: Constructive Lean 4 Universal Solar-Wind Overdensity Bound proving positive density enhancement `dRho >= 1` with `rhoBg + dRho = rhoPeak` guarantees `rhoBg < rhoPeak`

- **Original Paper:** Greta M. Cappello, Manuela Temmer, Robert Jarolim, Paulett C. Liewer, Carlos R. Braga, Nicholeen Viall, Volker Bothmer, Yuncong Li, [arXiv:2612.04703](https://arxiv.org/abs/2612.04703)
- **Date (UTC):** 2026-12-04T12:06:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ca1d082927023ebe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_psp_wispr_swind.py`](src/verify_psp_wispr_swind.py), [`lean/PspWisprSwind.lean`](lean/PspWisprSwind.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Greta M. Cappello, Manuela Temmer, Robert Jarolim, Paulett C. Liewer, Carlos R. Braga, Nicholeen Viall, Volker Bothmer, Yuncong Li ([arXiv:2612.04703](https://arxiv.org/abs/2612.04703), *Statistical Analysis of Solar Wind Density Enhancements in Parker Solar Probe/WISPR-I Observations using Machine Learning*) study Statistical Analysis of Solar Wind Density Enhancements in Parker Solar Probe/WISPR-I Observations using Machine Learning.

## Our Verified Contribution

1. **Universal Solar-Wind Overdensity Bound proving positive density enhancement `dRho >= 1` with `rhoBg + dRho = rhoPeak` guarantees `rhoBg < rhoPeak` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Parker Solar Probe WISPR-I Solar-Wind Density-Enhancement Bound) (Python `0/0/0`, `ca1d082927023ebe`):** exact-Q/integer verification.
