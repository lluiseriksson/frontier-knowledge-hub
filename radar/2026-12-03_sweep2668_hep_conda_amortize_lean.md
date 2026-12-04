# Sweep #2668 — HEP Packaging Coordination: Distributing the HEP software ecosystem on conda-forge: Constructive Lean 4 Universal build-amortization dominance proving single-build + binary fetch (`tBuild + u * tFetch`) beats per-user source compilation (`u * tBuild`) whenever `u * tFetch < (u - 1) * tBuild` (`arXiv:2612.04268`)

- **Date (UTC):** 2026-12-04T02:34:28Z
- **Original author(s):** Matthew Feickert, Christopher Burr, Lindsey Gray, Giordon Stark ([arXiv:2612.04268](https://arxiv.org/abs/2612.04268))
- **Contribution:** `contributions/2026-12-03_hep-conda-amortize-lean` (#2593)
- **Verification:** Python `0/0/0` (`3f3cd9fac4e1c5d4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal build-amortization dominance proving single-build + binary fetch (`tBuild + u * tFetch`) beats per-user source compilation (`u * tBuild`) whenever `u * tFetch < (u - 1) * tBuild` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (HEP Conda-Forge Binary Distribution Build-Time Amortization Bound) (`0/0/0`):** exact arithmetic audit (`3f3cd9fac4e1c5d4`).
