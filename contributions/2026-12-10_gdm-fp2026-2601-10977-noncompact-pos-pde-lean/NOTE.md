# formal-papers-2026: Positivity-Preserving Scheme for Parabolic PDE via Conditional Expectation (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Xu-Ren et al.), [github:google-deepmind/formal-papers-2026/2601.10977](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.10977)
- **Date (UTC):** 2026-12-10T14:16:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4e1c92a1a2380270`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_noncompact_pos_pde.py`](src/verify_gdm_noncompact_pos_pde.py), [`lean/GdmNoncompactPosPde.lean`](lean/GdmNoncompactPosPde.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.10977](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.10977)) formalizes Xu, Ren et al.'s non-compact positivity-preserving conditional-expectation scheme for parabolic PDEs in Lean 4.

## Our Verified Contribution

1. **Universal Conditional-Expectation Parabolic Positivity Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Positivity-Preserving PDE Audit (Python `0/0/0`, `4e1c92a1a2380270`):** exact rational/integer audit.
