# Sweep #414 — Faster Sum-of-Radii Clustering with Few Balls: Constructive Lean 4 Formalization of Interval (lem:interval), Projection (lem:projection) & Split (lem:split) Lemmas (`arXiv:2612.01186`)

- **Date (UTC):** 2026-12-02T19:50:52Z
- **Original author(s):** Guilherme D. da Fonseca & Yan Gerard ([arXiv:2612.01186](https://arxiv.org/abs/2612.01186))
- **Contribution:** `contributions/2026-12-02_sum-of-radii-clustering-interval-projection-split-lemmas-lean` (#397)
- **Verification:** Python `0/0/0` (`20bd32929355c644`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Constructive Lean 4 Proofs (`4/4`, `0 Classical.choice`):** proves `lem:interval` by completing the square (`2M <= w^2 + 2w(L-w) = L^2 - (L-w)^2 <= L^2`), the radius-weighted centroid slab bound `<g, u_i> >= 1 - R`, the Projection Lemma (`R >= 1` whenever `0 in conv{u_i}`), and the Split Lemma disconnection contrapositive (`R < 1` forces at least one disconnected directional projection).
  - **Exact Pure-`Q` Multiplicity & 2D/3D Audit:** verifies piecewise coverage multiplicity `nu(x) >= 1` across `6` interval families (including length-`0` degenerate and tight-chain equality) plus `3` 2D/3D octahedral ball families.
