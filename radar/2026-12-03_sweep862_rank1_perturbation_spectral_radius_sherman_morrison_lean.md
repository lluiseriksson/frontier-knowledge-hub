# Sweep #862 — Bounded Spectral Radii of Rank-One Perturbations & Invariant Subspaces: Constructive Lean 4 Universal 2x2 Matrix Determinant Lemma, 3x3 Trace Shift & Zero-Axiom [] 3x3 Determinant Kernel (`arXiv:2612.04103`)

- **Date (UTC):** 2026-12-03T10:29:44Z
- **Original author(s):** Janko Bracic, Roman Drnovsek, Marko Kandic, Vladimir Muller ([arXiv:2612.04103](https://arxiv.org/abs/2612.04103))
- **Contribution:** `contributions/2026-12-03_rank1-perturbation-spectral-radius-sherman-morrison-lean` (#832)
- **Verification:** Python `0/0/0` (`ed27c63ebe4159c0`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal 2x2 Matrix Determinant Lemma & 3x3 Trace Shift (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies exact rank-1 resolvent/determinant algebra.
  - **3x3 Sherman-Morrison Exact Inverse & Nilpotent Spectral Jump Audit (`0/0/0`):** confirms exact `(A + uv^T)^{-1}` and spectral radius jump `0 -> 1`.
