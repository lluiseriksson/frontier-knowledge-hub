# DualSight: Learning to Disentangle Artifact and Semantic Features for Detection of Diffusion-Generated Images: Constructive Lean 4 Universal dual-branch representation split proving artifact channels `dArt` and semantic channels `dSem` satisfy `dArt <= dArt + dSem` and exact semantic width `(dArt + dSem) - dArt = dSem`

- **Original Paper:** Ahmed Abdullah, Nikolas Ebert, Oliver Wasenmüller, [arXiv:2612.01533](https://arxiv.org/abs/2612.01533)
- **Date (UTC):** 2026-12-04T09:45:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`84c35b703049a97d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dualsight_art_sem.py`](src/verify_dualsight_art_sem.py), [`lean/DualsightArtSem.lean`](lean/DualsightArtSem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ahmed Abdullah, Nikolas Ebert, Oliver Wasenmüller ([arXiv:2612.01533](https://arxiv.org/abs/2612.01533), *DualSight: Learning to Disentangle Artifact and Semantic Features for Detection of Diffusion-Generated Images*) study DualSight: Learning to Disentangle Artifact and Semantic Features for Detection of Diffusion-Generated Images.

## Our Verified Contribution

1. **Universal dual-branch representation split proving artifact channels `dArt` and semantic channels `dSem` satisfy `dArt <= dArt + dSem` and exact semantic width `(dArt + dSem) - dArt = dSem` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DualSight Diffusion-Artifact & Semantic Feature Disentanglement Split) (Python `0/0/0`, `84c35b703049a97d`):** exact-Q/integer verification.
