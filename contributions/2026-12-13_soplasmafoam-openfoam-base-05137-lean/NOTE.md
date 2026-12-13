# SoPlasmaFoam: an OpenFOAM-based solver for streamer and dielectric barrier discharges with adaptive mesh refinement: Constructive Lean 4 Physical Conservation-Dissipation Budget Split

- **Original Paper:** R. Pasolari, K. Kourtzanidis, [arXiv:2607.05137](https://arxiv.org/abs/2607.05137)
- **Date (UTC):** 2026-12-13T06:12:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f2741b1294b865f5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_soplasmafoam_openfoam_base_05137.py`](src/verify_soplasmafoam_openfoam_base_05137.py), [`lean/SoplasmafoamOpenfoamBase05137.lean`](lean/SoplasmafoamOpenfoamBase05137.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

R. Pasolari, K. Kourtzanidis ([arXiv:2607.05137](https://arxiv.org/abs/2607.05137), *SoPlasmaFoam: an OpenFOAM-based solver for streamer and dielectric barrier discharges with adaptive mesh refinement*) present results in physics.plasm-ph.

## Our Verified Contribution

1. **Universal Physical Conservation-Dissipation Budget Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `f2741b1294b865f5`):** exact rational/integer verification.
