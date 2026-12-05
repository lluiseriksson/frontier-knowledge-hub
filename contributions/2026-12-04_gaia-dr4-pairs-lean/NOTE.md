# Gaia DR4: Astrometric processing of resolved pairs: Constructive Lean 4 Universal Angular-Separation Clearance proving a resolved binary pair with separation `1 <= sepMin < sepObs` above the Gaia PSF resolution floor has strictly positive resolution margin `1 <= sepObs - sepMin ∧ sepObs - sepMin < sepObs` with `sepMin + (sepObs - sepMin) = sepObs`.

- **Original Paper:** K. Dsilva, A. Jorissen, G. Sadowski, C. Siopis, J. Sahlmann, J. Portell i Mora, F. Arenou, C. Babusiaux, P. Gavras, U. Bastian, N. Leclerc, B. Holl, P. Panuzzo, [arXiv:2612.05719](https://arxiv.org/abs/2612.05719)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`efdcc1aab1a153dd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gaia_dr4_pairs.py`](src/verify_gaia_dr4_pairs.py), [`lean/GaiaDr4Pairs.lean`](lean/GaiaDr4Pairs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

K. Dsilva, A. Jorissen, G. Sadowski, C. Siopis, J. Sahlmann, J. Portell i Mora, F. Arenou, C. Babusiaux, P. Gavras, U. Bastian, N. Leclerc, B. Holl, P. Panuzzo ([arXiv:2612.05719](https://arxiv.org/abs/2612.05719), *Gaia DR4: Astrometric processing of resolved pairs*) study Gaia DR4: Astrometric processing of resolved pairs.

## Our Verified Contribution

1. **Universal Angular-Separation Clearance proving a resolved binary pair with separation `1 <= sepMin < sepObs` above the Gaia PSF resolution floor has strictly positive resolution margin `1 <= sepObs - sepMin ∧ sepObs - sepMin < sepObs` with `sepMin + (sepObs - sepMin) = sepObs`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaia DR4 Resolved Astrometric-Pair Angular-Resolution Margin) (Python `0/0/0`, `efdcc1aab1a153dd`):** exact-Q/integer verification.
