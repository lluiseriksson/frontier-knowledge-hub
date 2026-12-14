# formal-papers-2026: Two-Patch Fishery MPA Bang-Bang and Singular Control (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Dinesh Kumar), [github:google-deepmind/formal-papers-2026/2601.20563](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.20563)
- **Date (UTC):** 2026-12-14T08:53:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`86edda23fac62102`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_fishery_mpa_bangbang.py`](src/verify_gdm_fishery_mpa_bangbang.py), [`lean/GdmFisheryMpaBangbang.lean`](lean/GdmFisheryMpaBangbang.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.20563](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.20563)) formalizes Dinesh Kumar's two-patch seasonally harvested fishery bang-bang and singular control in Lean 4.

## Our Verified Contribution

1. **Universal Pontryagin Two-Patch Harvest Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Fishery MPA Control Audit (Python `0/0/0`, `86edda23fac62102`):** exact rational/integer audit.
