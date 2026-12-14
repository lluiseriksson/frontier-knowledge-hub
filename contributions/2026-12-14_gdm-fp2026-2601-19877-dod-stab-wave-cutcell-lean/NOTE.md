# formal-papers-2026: Energy-Preserving DoD Stabilization for Linear Wave on Cut-Cell Meshes (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Birke-Engwer-May), [github:google-deepmind/formal-papers-2026/2601.19877](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.19877)
- **Date (UTC):** 2026-12-14T05:49:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d693689a7ca62a43`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_dod_stab_wave_cutcell.py`](src/verify_gdm_dod_stab_wave_cutcell.py), [`lean/GdmDodStabWaveCutcell.lean`](lean/GdmDodStabWaveCutcell.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.19877](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.19877)) formalizes Birke, Engwer, and May's energy-preserving DoD stabilization on cut-cell meshes in Lean 4.

## Our Verified Contribution

1. **Universal Cut-Cell CFL-Energy Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Cut-Cell DoD Wave Stabilization Audit (Python `0/0/0`, `d693689a7ca62a43`):** exact rational/integer audit.
