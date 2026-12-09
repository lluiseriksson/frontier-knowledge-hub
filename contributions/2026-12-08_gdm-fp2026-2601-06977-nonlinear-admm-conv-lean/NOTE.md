# formal-papers-2026: ADMM for Nonlinear Constrained Convex Problems (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Xiong-Xu), [github:google-deepmind/formal-papers-2026/2601.06977](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06977)
- **Date (UTC):** 2026-12-09T09:37:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f782d2b93414fe3f`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_nonlinear_admm_conv.py`](src/verify_gdm_nonlinear_admm_conv.py), [`lean/GdmNonlinearAdmmConv.lean`](lean/GdmNonlinearAdmmConv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.06977](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06977)) formalizes Xiong and Xu's ADMM for nonlinear constrained convex optimization in Lean 4.

## Our Verified Contribution

1. **Universal Augmented-Lagrangian Residual Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Nonlinear ADMM Audit (Python `0/0/0`, `f782d2b93414fe3f`):** exact-Q/integer verification.
