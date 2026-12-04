# Sweep #3900 — Synthetic Triangulation Matting for Translucent Color-Key Assets: Constructive Lean 4 Universal Porter-Duff convex-weight conservation proving foreground opacity `alpha <= A` splits unit opacity exactly into foreground matte and background transmittance (`alpha + (A - alpha) = A`) (`arXiv:2612.02063`)

- **Date (UTC):** 2026-12-04T09:44:29Z
- **Original author(s):** Muting Wang, Yicheng Xu, Jiayin Chen ([arXiv:2612.02063](https://arxiv.org/abs/2612.02063))
- **Contribution:** `contributions/2026-12-04_triang-matte-alpha-lean` (#3800)
- **Verification:** Python `0/0/0` (`78d22036d7183458`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Porter-Duff convex-weight conservation proving foreground opacity `alpha <= A` splits unit opacity exactly into foreground matte and background transmittance (`alpha + (A - alpha) = A`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Synthetic Triangulation-Matting Translucent Alpha-Compositing Partition) (`0/0/0`):** exact arithmetic audit (`78d22036d7183458`).
