# Gaia DR4 Reveals the Coplanarity of Giant-Planet Pairs: Constructive Lean 4 Universal Coplanar Alignment Margin proving observed mutual inclination `1 <= iCopl < iIso` below isotropic dispersion yields strictly positive alignment deficit `1 <= iIso - iCopl ∧ iIso - iCopl < iIso` obeying `iCopl + (iIso - iCopl) = iIso`.

- **Original Paper:** Caleb Lammers, Juan I. Espinoza-Retamal, Joshua N. Winn, [arXiv:2612.06296](https://arxiv.org/abs/2612.06296)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6fb246e487aefea4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gaia_dr4_coplan.py`](src/verify_gaia_dr4_coplan.py), [`lean/GaiaDr4Coplan.lean`](lean/GaiaDr4Coplan.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Caleb Lammers, Juan I. Espinoza-Retamal, Joshua N. Winn ([arXiv:2612.06296](https://arxiv.org/abs/2612.06296), *Gaia DR4 Reveals the Coplanarity of Giant-Planet Pairs*) study Gaia DR4 Reveals the Coplanarity of Giant-Planet Pairs.

## Our Verified Contribution

1. **Universal Coplanar Alignment Margin proving observed mutual inclination `1 <= iCopl < iIso` below isotropic dispersion yields strictly positive alignment deficit `1 <= iIso - iCopl ∧ iIso - iCopl < iIso` obeying `iCopl + (iIso - iCopl) = iIso`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaia DR4 Giant-Planet Pair Coplanarity Below-Isotropic Alignment Bound) (Python `0/0/0`, `6fb246e487aefea4`):** exact-Q/integer verification.
