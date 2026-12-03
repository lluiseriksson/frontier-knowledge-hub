# Sweep #589 — AV1 Non-Rectangular Shape-Adaptive Orthogonal Transforms: Constructive Lean 4 Wedge-Cut GFT Dirichlet Energy Decomposition & Arbitrary-Length Parseval Conservation (`arXiv:2612.02159`)

- **Date (UTC):** 2026-12-03T02:44:34Z
- **Original author(s):** Priyanka Das, Tim Classen, Jan Schneider & Mathias Wien ([arXiv:2612.02159](https://arxiv.org/abs/2612.02159))
- **Contribution:** `contributions/2026-12-03_av1-non-rectangular-wedge-gft-cut-energy-and-parseval-lean` (#573)
- **Verification:** Python `0/0/0` (`2fb12ca1c9f18007`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **AV1 Wedge-Cut GFT Energy Decomposition & Arbitrary-Length Parseval (Lean 4 `4/4`, `0 Classical.choice`):** proves `E_rect = E_{V1} + E_{V2} + E_cut`, exact `|E_cut|(a-b)^2` boundary-jump gap, DC zero-mode, and arbitrary-length Householder Parseval conservation.
  - **6-Wedge AV1 GFT & 2D SADCT Exact Audit (`0/0/0`):** verifies explicit `L = D - A` matrix forms on 6 4x4 wedge geometries and exact 2D SADCT Frobenius energy conservation.
