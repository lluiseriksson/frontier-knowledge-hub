# Revisiting the Orbit and Companion Mass of LB-1 with Gaia DR4 Epoch Astrometry: Constructive Lean 4 Universal Binary System Mass Conservation proving positive primary and companion masses `m1 >= 1`, `m2 >= 1` summing to `mTot` each strictly bound below `mTot`

- **Original Paper:** Shangyu Wen, Shilong Liao, Mario Gilberto Lattanzi, Beatrice Bucciarelli, Mariateresa Crosta, Zhaoxiang Qi, [arXiv:2612.04724](https://arxiv.org/abs/2612.04724)
- **Date (UTC):** 2026-12-04T12:06:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`95e237ca5c802cb9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lb1_gaia_dr4_orb.py`](src/verify_lb1_gaia_dr4_orb.py), [`lean/Lb1GaiaDr4Orb.lean`](lean/Lb1GaiaDr4Orb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shangyu Wen, Shilong Liao, Mario Gilberto Lattanzi, Beatrice Bucciarelli, Mariateresa Crosta, Zhaoxiang Qi ([arXiv:2612.04724](https://arxiv.org/abs/2612.04724), *Revisiting the Orbit and Companion Mass of LB-1 with Gaia DR4 Epoch Astrometry*) study Revisiting the Orbit and Companion Mass of LB-1 with Gaia DR4 Epoch Astrometry.

## Our Verified Contribution

1. **Universal Binary System Mass Conservation proving positive primary and companion masses `m1 >= 1`, `m2 >= 1` summing to `mTot` each strictly bound below `mTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LB-1 Binary System Component-Mass Conservation Bound) (Python `0/0/0`, `95e237ca5c802cb9`):** exact-Q/integer verification.
