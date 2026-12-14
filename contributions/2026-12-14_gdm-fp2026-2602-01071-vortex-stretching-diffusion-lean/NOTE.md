# formal-papers-2026: Vortex Stretching in Navier-Stokes and Diffusion Models (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Yoneda), [github:google-deepmind/formal-papers-2026/2602.01071](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.01071)
- **Date (UTC):** 2026-12-14T23:34:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8e7cc13d92bd58e4`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_vortex_stretching_diffusion.py`](src/verify_gdm_vortex_stretching_diffusion.py), [`lean/GdmVortexStretchingDiffusion.lean`](lean/GdmVortexStretchingDiffusion.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.01071](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.01071)) formalizes Yoneda's PDE reformulation linking Navier-Stokes vortex stretching and information dissipation in diffusion models in Lean 4.

## Our Verified Contribution

1. **Universal Enstrophy-Score Dissipation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Vortex Stretching Diffusion Audit (Python `0/0/0`, `8e7cc13d92bd58e4`):** exact rational/integer audit.
