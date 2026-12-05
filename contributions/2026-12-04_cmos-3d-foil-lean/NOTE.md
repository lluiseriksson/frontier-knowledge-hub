# Three-dimensional integration of complementary metal-oxide-semiconductor circuits by stacking flexible foils: Constructive Lean 4 Universal Multi-Tier Stacking Gain proving stacking `2 <= nTiers` flexible CMOS foils with `1 <= dTier` devices per footprint strictly multiplies areal device count `dTier < nTiers * dTier` with exact excess `dTier + (nTiers - 1) * dTier = nTiers * dTier`.

- **Original Paper:** Agata Piacentini, Dmitry K. Polyushkin, Fatemeh Khorramshahi, Burkay Uzlu, Alexander Löwen, Prabhat Kumar Dubey, Holger Kalisch, Michael Heuken, Andrei Vescan, Zhenxing Wang, Max C. Lemme, Gianluca Fiori, Tapio Mäkelä, Sanna Arpiainen, Karl-Magnus Persson, Thomas Mueller, Daniel Neumaier, [arXiv:2612.05661](https://arxiv.org/abs/2612.05661)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3add2d06b61d5112`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cmos_3d_foil.py`](src/verify_cmos_3d_foil.py), [`lean/Cmos3dFoil.lean`](lean/Cmos3dFoil.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Agata Piacentini, Dmitry K. Polyushkin, Fatemeh Khorramshahi, Burkay Uzlu, Alexander Löwen, Prabhat Kumar Dubey, Holger Kalisch, Michael Heuken, Andrei Vescan, Zhenxing Wang, Max C. Lemme, Gianluca Fiori, Tapio Mäkelä, Sanna Arpiainen, Karl-Magnus Persson, Thomas Mueller, Daniel Neumaier ([arXiv:2612.05661](https://arxiv.org/abs/2612.05661), *Three-dimensional integration of complementary metal-oxide-semiconductor circuits by stacking flexible foils*) study Three-dimensional integration of complementary metal-oxide-semiconductor circuits by stacking flexible foils.

## Our Verified Contribution

1. **Universal Multi-Tier Stacking Gain proving stacking `2 <= nTiers` flexible CMOS foils with `1 <= dTier` devices per footprint strictly multiplies areal device count `dTier < nTiers * dTier` with exact excess `dTier + (nTiers - 1) * dTier = nTiers * dTier`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (3D Stacked Flexible-Foil CMOS Circuit Integration Density Gain) (Python `0/0/0`, `3add2d06b61d5112`):** exact-Q/integer verification.
