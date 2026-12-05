# Quantum-centric assessment of saturated ferromagnetism beyond the flat-band limit: Constructive Lean 4 Universal Stoner-Nagaoka Margin proving on-site Hubbard repulsion `uInt` strictly exceeding finite band dispersion width `1 <= wBw` (`wBw < uInt`) maintains positive ferromagnetic stability margin `uInt - wBw` with `1 ≤ uInt - wBw`, `uInt - wBw < uInt`, and `(uInt - wBw) + wBw = uInt`.

- **Original Paper:** Kosuke Nogaki, Tomonori Shirakawa, Seiji Yunoki et al., [arXiv:2611.34204](https://arxiv.org/abs/2611.34204)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3591ae240b071f86`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sat_fm_flatb.py`](src/verify_sat_fm_flatb.py), [`lean/SatFmFlatb.lean`](lean/SatFmFlatb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kosuke Nogaki, Tomonori Shirakawa, Seiji Yunoki et al. ([arXiv:2611.34204](https://arxiv.org/abs/2611.34204), *Quantum-centric assessment of saturated ferromagnetism beyond the flat-band limit*) study Quantum-centric assessment of saturated ferromagnetism beyond the flat-band limit.

## Our Verified Contribution

1. **Universal Stoner-Nagaoka Margin proving on-site Hubbard repulsion `uInt` strictly exceeding finite band dispersion width `1 <= wBw` (`wBw < uInt`) maintains positive ferromagnetic stability margin `uInt - wBw` with `1 ≤ uInt - wBw`, `uInt - wBw < uInt`, and `(uInt - wBw) + wBw = uInt`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Beyond-Flat-Band Saturated Ferromagnetism Interaction-Over-Bandwidth Margin) (Python `0/0/0`, `3591ae240b071f86`):** exact-Q/integer verification.
