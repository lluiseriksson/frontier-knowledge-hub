# Sweep #3522 — Hierarchical Calibration for Bayesian Inference of Stellar Metallicities and Unresolved Binarity across Heterogeneous Photometric Surveys: Constructive Lean 4 Universal unresolved-binary flux bound proving any positive secondary companion (`1 <= fComp`) strictly increases observed combined photometric flux above the single-star baseline (`fPrim < fPrim + fComp`), and equals at most twice primary flux for equal-mass twins (`fComp <= fPrim -> fPrim + fComp <= 2 * fPrim`) (`arXiv:2612.01029`)

- **Date (UTC):** 2026-12-04T07:17:18Z
- **Original author(s):** Deokkeun An ([arXiv:2612.01029](https://arxiv.org/abs/2612.01029))
- **Contribution:** `contributions/2026-12-03_stellar-metal-bin-lean` (#3421)
- **Verification:** Python `0/0/0` (`fdddea006318e219`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal unresolved-binary flux bound proving any positive secondary companion (`1 <= fComp`) strictly increases observed combined photometric flux above the single-star baseline (`fPrim < fPrim + fComp`), and equals at most twice primary flux for equal-mass twins (`fComp <= fPrim -> fPrim + fComp <= 2 * fPrim`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Unresolved-Binary Stellar-Flux Excess & Photometric Brightening Law) (`0/0/0`):** exact arithmetic audit (`fdddea006318e219`).
