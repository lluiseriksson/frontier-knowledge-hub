# Sweep #543 — Uniform Starlikeness of Harmonic Mappings: Constructive Lean 4 Exact k-UST Coefficient Rearrangement S_k = S_0 + k U, k-Monotonicity & Strict Sense-Preservation (`arXiv:2612.02071`)

- **Date (UTC):** 2026-12-03T01:47:28Z
- **Original author(s):** Jugal Kishore Prajapat ([arXiv:2612.02071](https://arxiv.org/abs/2612.02071))
- **Contribution:** `contributions/2026-12-03_harmonic-mappings-k-ust-rearrangement-and-sense-preservation-lean` (#527)
- **Verification:** Python `0/0/0` (`4ac583b2d9f08cf5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Exact `k`-UST Rearrangement & Sense-Preservation (Lean 4 `2/2`, `0 Classical.choice`):** proves `S_k = S_0 + k U` for all `N, k`, exact `k`-monotonicity, and `S_k < D -> |g'| < |h'|` sense-preservation.
  - **360-Profile Rational `k`-UST Audit (`0/0/0`):** verifies `360` coefficient profiles across `k in {0, 1/2, 1, 2, 3}` and `261` strict sense-preservation checks.
