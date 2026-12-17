# formal-papers-2026: Energy Stable Structure Preserving Landau-Lifshitz Method (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Xie-Miao-Yang), [github:google-deepmind/formal-papers-2026/2602.10689](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.10689)
- **Date (UTC):** 2026-12-17T12:46:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7225dc980621bc49`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_landau_lifshitz_energy_stab.py`](src/verify_gdm_landau_lifshitz_energy_stab.py), [`lean/GdmLandauLifshitzEnergyStab.lean`](lean/GdmLandauLifshitzEnergyStab.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.10689](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.10689)) formalizes Xie, Miao, and Yang's efficient energy stable structure preserving method for the Landau-Lifshitz equation in Lean 4.

## Our Verified Contribution

1. **Universal Micromagnetic Energy-Dissipation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Landau-Lifshitz Energy Stability Audit (Python `0/0/0`, `7225dc980621bc49`):** exact rational/integer audit.
