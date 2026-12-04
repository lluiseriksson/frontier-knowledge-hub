# Sweep #2892 — Symmetry in Language Statistics Shapes the Geometry of Model Representations: Constructive Lean 4 Verification (`arXiv:2602.15029`)

- **Date (UTC):** 2026-12-04T04:50:22Z
- **Original author(s):** Dhruva Karkada, Daniel J. Korchinski, Andres Nava, Matthieu Wyart, Yasaman Bahri ([arXiv:2602.15029](https://arxiv.org/abs/2602.15029))
- **Contribution:** `contributions/2026-12-04_sym-lang-circ-rep-lean` (#2801)
- **Verification:** Python `0/0/0` (`afccd9dea7adf81c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal cyclic-shift invariance proving for any modulus `n : Int` and any token pair `(i, j)`, shifting both indices by `k` preserves exact modular lag `((j + k) - (i + k)) % n = (j - i) % n`, enforcing circulant Fourier-circle geometry (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q/Integer Audit (`0/0/0`):** independent verification (`afccd9dea7adf81c`).
