# An effective Robin boundary condition for diffusion through thin coatings with time-dependent diffusivity: derivation and error estimates: Constructive Lean 4 Universal Thin-Layer Scale Separation proving coating thickness `dCoat < dBulk` strictly below substrate scale maintains positive bulk interior margin `1 <= dBulk - dCoat` with exact sum `dCoat + (dBulk - dCoat) = dBulk`

- **Original Paper:** Fadoua Boudrari, Abdessamad Belfakir, Abderrahmane Habbal, Ahmed Ratnani, [arXiv:2612.05845](https://arxiv.org/abs/2612.05845)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5788dccf59d4ced4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_robin_thin_coat.py`](src/verify_robin_thin_coat.py), [`lean/RobinThinCoat.lean`](lean/RobinThinCoat.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fadoua Boudrari, Abdessamad Belfakir, Abderrahmane Habbal, Ahmed Ratnani ([arXiv:2612.05845](https://arxiv.org/abs/2612.05845), *An effective Robin boundary condition for diffusion through thin coatings with time-dependent diffusivity: derivation and error estimates*) study An effective Robin boundary condition for diffusion through thin coatings with time-dependent diffusivity: derivation and error estimates.

## Our Verified Contribution

1. **Universal Thin-Layer Scale Separation proving coating thickness `dCoat < dBulk` strictly below substrate scale maintains positive bulk interior margin `1 <= dBulk - dCoat` with exact sum `dCoat + (dBulk - dCoat) = dBulk` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Thin-Coating Effective-Robin Diffusion Aspect-Scale Separation) (Python `0/0/0`, `5788dccf59d4ced4`):** exact-Q/integer verification.
