# Sweep #626 — Smilansky Spectral Duality for Neumann Laplacian & Dirac Operator: Constructive Lean 4 Schur-Complement Zero Correspondence, Herglotz UHP Preservation & Cayley Scattering Unitarity (`arXiv:2612.02838`)

- **Date (UTC):** 2026-12-03T03:40:22Z
- **Original author(s):** Roman Shterenberg ([arXiv:2612.02838](https://arxiv.org/abs/2612.02838))
- **Contribution:** `contributions/2026-12-03_smilansky-spectral-duality-schur-herglotz-and-cayley-lean` (#610)
- **Verification:** Python `0/0/0` (`8be360f697d738bb`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Schur-Complement Zero Correspondence, Herglotz UHP & Cayley Scattering Unitarity (Lean 4 `3/3`, `0 Classical.choice`):** proves Schur zero equivalence, Herglotz `Im(h(z)) > 0`, Cayley unitarity `(1-k^2)^2 + (2k)^2 = (1+k^2)^2`, and Smilansky zero `2k = 0 iff k = 0`.
  - **Exact `Q(i)` `4x4` Schur & `2x2` Cayley Scattering Audit (`0/0/0`):** verifies exact block determinants, Herglotz poles, and Hermitian `S - I = 2iK(I - iK)^{-1}`.
