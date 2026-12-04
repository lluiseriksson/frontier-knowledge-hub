# Mapping the Milky Way extinction curve with classical Cepheids: Constructive Lean 4 Universal dust-extinction conservation proving under `mObs = mInt + aLam`, interstellar extinction vanishes (`aLam = 0`) IFF apparent Cepheid magnitude equals intrinsic unreddened magnitude (`mObs = mInt`)

- **Original Paper:** Huajian Wang, Xiaodian Chen, Shu Wang, Richard I. Anderson, [arXiv:2612.02325](https://arxiv.org/abs/2612.02325)
- **Date (UTC):** 2026-12-04T07:16:53Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dd8571cc3d6604cb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mw_cepheid_ext.py`](src/verify_mw_cepheid_ext.py), [`lean/MwCepheidExt.lean`](lean/MwCepheidExt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Huajian Wang, Xiaodian Chen, Shu Wang, Richard I. Anderson ([arXiv:2612.02325](https://arxiv.org/abs/2612.02325), *Mapping the Milky Way extinction curve with classical Cepheids*) study Mapping the Milky Way extinction curve with classical Cepheids.

## Our Verified Contribution

1. **Universal dust-extinction conservation proving under `mObs = mInt + aLam`, interstellar extinction vanishes (`aLam = 0`) IFF apparent Cepheid magnitude equals intrinsic unreddened magnitude (`mObs = mInt`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Classical-Cepheid Galactic Dust-Extinction Zero-Reddening Equivalence) (Python `0/0/0`, `dd8571cc3d6604cb`):** exact-Q/integer verification.
