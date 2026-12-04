# Sweep #4024 — Anisotropic Stochasticity for Inference-Time Scaling of Flow Models: Constructive Lean 4 Universal anisotropic variance bound proving whenever parallel exploration variance strictly exceeds orthogonal noise (`vPerp < vPar`), doubling orthogonal variance stays strictly below total trace (`2 * vPerp < vPar + vPerp`) (`arXiv:2612.01677`)

- **Date (UTC):** 2026-12-04T09:44:58Z
- **Original author(s):** Yeonwoo Cha, Yunseo Park, Seunghoon Hong ([arXiv:2612.01677](https://arxiv.org/abs/2612.01677))
- **Contribution:** `contributions/2026-12-04_aniso-flow-scale-lean` (#3924)
- **Verification:** Python `0/0/0` (`a65cd9e4f71961a9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal anisotropic variance bound proving whenever parallel exploration variance strictly exceeds orthogonal noise (`vPerp < vPar`), doubling orthogonal variance stays strictly below total trace (`2 * vPerp < vPar + vPerp`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Anisotropic Flow-Model Directional Variance-Trace Split) (`0/0/0`):** exact arithmetic audit (`a65cd9e4f71961a9`).
