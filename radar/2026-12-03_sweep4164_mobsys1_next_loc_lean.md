# Sweep #4164 — MobSys1-Bench: Benchmarking Decision Models for Next-Location Prediction: Constructive Lean 4 Universal top-k mobility recall law proving whenever top-1 hits `h1` are included in top-5 hits `h5` within `N` trajectories (`h1 <= h5` and `h5 <= N`), top-5 misses never exceed top-1 misses (`N - h5 <= N - h1`) (`arXiv:2612.01275`)

- **Date (UTC):** 2026-12-04T09:45:28Z
- **Original author(s):** Ciro Beneduce, Bruno Lepri, Massimiliano Luca ([arXiv:2612.01275](https://arxiv.org/abs/2612.01275))
- **Contribution:** `contributions/2026-12-04_mobsys1-next-loc-lean` (#4064)
- **Verification:** Python `0/0/0` (`43945d0c60715cb2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal top-k mobility recall law proving whenever top-1 hits `h1` are included in top-5 hits `h5` within `N` trajectories (`h1 <= h5` and `h5 <= N`), top-5 misses never exceed top-1 misses (`N - h5 <= N - h1`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (MobSys1-Bench Next-Location Top-K Recall Monotonicity) (`0/0/0`):** exact arithmetic audit (`43945d0c60715cb2`).
