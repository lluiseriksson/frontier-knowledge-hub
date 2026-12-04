# The youth of the intracluster medium. II. A parametric model for the electron number density profiles of $z \simeq 2$ protoclusters: Constructive Lean 4 Universal radial profile monotonicity proving core electron density exceeding outskirts (`nOut < nCore`) guarantees positive radial contrast (`1 <= nCore - nOut`) and exact additive recovery `nOut + (nCore - nOut) = nCore`

- **Original Paper:** David Vallés-Pérez, Annalisa Bonafede, Klaus Dolag, [arXiv:2612.00138](https://arxiv.org/abs/2612.00138)
- **Date (UTC):** 2026-12-04T07:17:48Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4b085dd474e67bfa`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_icm_z2_ne_prof.py`](src/verify_icm_z2_ne_prof.py), [`lean/IcmZ2NeProf.lean`](lean/IcmZ2NeProf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

David Vallés-Pérez, Annalisa Bonafede, Klaus Dolag ([arXiv:2612.00138](https://arxiv.org/abs/2612.00138), *The youth of the intracluster medium. II. A parametric model for the electron number density profiles of $z \simeq 2$ protoclusters*) study The youth of the intracluster medium. II. A parametric model for the electron number density profiles of $z \simeq 2$ protoclusters.

## Our Verified Contribution

1. **Universal radial profile monotonicity proving core electron density exceeding outskirts (`nOut < nCore`) guarantees positive radial contrast (`1 <= nCore - nOut`) and exact additive recovery `nOut + (nCore - nOut) = nCore` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (High-z Protocluster ICM Radial Electron-Density Core-Contrast Law) (Python `0/0/0`, `4b085dd474e67bfa`):** exact-Q/integer verification.
