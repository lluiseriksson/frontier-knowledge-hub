# Sweep #400 — Plane Intersection Supports for Non-Piercing Rectangles: Constructive Lean 4 Non-Piercing Spine Dichotomy & Exact 601-Cell Dual-Support Audit (`arXiv:2612.01728`)

- **Date (UTC):** 2026-12-02T19:13:44Z
- **Original author(s):** Suryendu Dalal & Rajiv Raman ([arXiv:2612.01728](https://arxiv.org/abs/2612.01728))
- **Contribution:** `contributions/2026-12-02_non-piercing-rectangles-plane-supports-spine-and-dual-audit-lean` (#382)
- **Verification:** Python `0/0/0` (`03f20e0236661aee`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Constructive Lean 4 Proofs (`4/4`, `0 Classical.choice`):** proves the non-piercing no-interior-hole dichotomy, rightward-monotone survivor section containment, vertical spine convexity (`lem:connected-removal`), and a kernel non-piercing certificate for a 6-rectangle general-position benchmark.
  - **Exact Left-Endpoint Dual-Support Audit (`601` Arrangement Cells):** verifies 4-connectivity and rightward monotonicity of every survivor stub `E_i`, Euler planarity `|E| <= 3|V|-6`, and induced subgraph connectivity `C[H cap S]` across all `601` nonempty cells of 3 non-piercing families (`lem:label-access`).
