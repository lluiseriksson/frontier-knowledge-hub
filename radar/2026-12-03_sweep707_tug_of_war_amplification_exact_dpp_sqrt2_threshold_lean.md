# Sweep #707 — Boundedness of Game Value for Tug-of-War with Amplification: Constructive Lean 4 Exact Rational DPP Closed Form, Sharp sqrt(2) Positivity Wall & Zero-Axiom [] Supercritical Flip (`arXiv:2612.03523`)

- **Date (UTC):** 2026-12-03T05:43:59Z
- **Original author(s):** Jeongmin Han ([arXiv:2612.03523](https://arxiv.org/abs/2612.03523))
- **Contribution:** `contributions/2026-12-03_tug-of-war-amplification-exact-dpp-sqrt2-threshold-lean` (#689)
- **Verification:** Python `0/0/0` (`7624d2d553fce4f9`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Exact All-Rational DPP Solution & Sharp `lam < sqrt(2)` Stability Wall (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves all 3 interior DPP equations identically, strict positivity below `p^2 < 2*q^2`, and supercritical sign flip.
  - **35-Rate `N = 4` & General `N = 3..8` Chebyshev Determinant DPP Audit (`0/0/0`):** certifies `U_{N-1}(1/lam) > 0` and exact bounded positive solutions at `lam = 1 + 1/(2*N^2)`.
