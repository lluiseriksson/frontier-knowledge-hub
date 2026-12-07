# formal-papers-2026: Two-Level M/M/1 Queue Stationary Diffusion Limit (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Kobayashi-Miyazawa-Sakuma), [github:google-deepmind/formal-papers-2026/2601.02705](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.02705)
- **Date (UTC):** 2026-12-07T05:22:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fee5206e37da4701`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_two_level_mm1_diff.py`](src/verify_gdm_two_level_mm1_diff.py), [`lean/GdmTwoLevelMm1Diff.lean`](lean/GdmTwoLevelMm1Diff.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.02705](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.02705)) formalizes Kobayashi, Miyazawa, and Sakuma's diffusion limit for a history-dependent two-level M/M/1 queue in Lean 4.

## Our Verified Contribution

1. **Universal Reflecting-Brownian Stationary Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Two-Level M/M/1 Diffusion Audit (Python `0/0/0`, `fee5206e37da4701`):** exact-Q/integer verification.
