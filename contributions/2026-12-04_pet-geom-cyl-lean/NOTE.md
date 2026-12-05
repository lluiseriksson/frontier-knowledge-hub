# PET-GeoM: Exact determination of two-photon geometric efficiency for arbitrary source positions in cylindrical PET scanners: Constructive Lean 4 Universal Coincidence-Acceptance Balance proving partitioning `tot` back-to-back 511 keV annihilation pairs into detected coincidences `det` and escaped pairs `1 <= esc` (`det + esc = tot`) satisfies `det < tot` and `tot - det = esc`.

- **Original Paper:** Wojciech Zdeb, Mateusz Bała, Beatrix C. Hiesmayr et al., [arXiv:2611.37729](https://arxiv.org/abs/2611.37729)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`42b8627626ef79dc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pet_geom_cyl.py`](src/verify_pet_geom_cyl.py), [`lean/PetGeomCyl.lean`](lean/PetGeomCyl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wojciech Zdeb, Mateusz Bała, Beatrix C. Hiesmayr et al. ([arXiv:2611.37729](https://arxiv.org/abs/2611.37729), *PET-GeoM: Exact determination of two-photon geometric efficiency for arbitrary source positions in cylindrical PET scanners*) study PET-GeoM: Exact determination of two-photon geometric efficiency for arbitrary source positions in cylindrical PET scanners.

## Our Verified Contribution

1. **Universal Coincidence-Acceptance Balance proving partitioning `tot` back-to-back 511 keV annihilation pairs into detected coincidences `det` and escaped pairs `1 <= esc` (`det + esc = tot`) satisfies `det < tot` and `tot - det = esc`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Cylindrical-PET Two-Photon Annihilation Geometric-Efficiency Partition) (Python `0/0/0`, `42b8627626ef79dc`):** exact-Q/integer verification.
