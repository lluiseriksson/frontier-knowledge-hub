# Sweep #6164 — From Fluxes to Traits: Uncertainty-aware one-point estimation of ecosystem-scale maximum carboxylation rate: Constructive Lean 4 Universal Trait Confidence-Interval Split proving an uncertainty-aware one-point Vcmax estimate `lo <= vEst <= hi` decomposes total interval width into exact lower and upper half-widths `(vEst - lo) + (hi - vEst) = hi - lo`. (`arXiv:2612.05137`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Jisu Han, Weiwei Zhan, Jiangong Liu, Youngryel Ryu, Francesco Giardina, Pierre Gentine ([arXiv:2612.05137](https://arxiv.org/abs/2612.05137))
- **Contribution:** `contributions/2026-12-04_onept-vcmax-flux-lean` (#5951)
- **Verification:** Python `0/0/0` (`4d013b0597027d91`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Trait Confidence-Interval Split proving an uncertainty-aware one-point Vcmax estimate `lo <= vEst <= hi` decomposes total interval width into exact lower and upper half-widths `(vEst - lo) + (hi - vEst) = hi - lo`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (One-Point Ecosystem Maximum Carboxylation Rate Uncertainty Bracket) (`0/0/0`):** exact arithmetic audit (`4d013b0597027d91`).
