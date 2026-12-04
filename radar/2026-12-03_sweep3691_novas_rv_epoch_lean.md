# Sweep #3691 — A Radial-Velocity Error in NOVAS Stellar Epoch Propagation: Constructive Lean 4 Universal astrometric bias-cancellation identity proving applying exact signed correction `vTrue - vBug` to erroneous epoch-propagated velocity `vBug` recovers `vTrue` identically (`vBug + (vTrue - vBug) = vTrue`) on `Int` (`arXiv:2612.00035`)

- **Date (UTC):** 2026-12-04T07:17:52Z
- **Original author(s):** Mike Kretlow ([arXiv:2612.00035](https://arxiv.org/abs/2612.00035))
- **Contribution:** `contributions/2026-12-04_novas-rv-epoch-lean` (#3590)
- **Verification:** Python `0/0/0` (`b477ee54c0e3292a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal astrometric bias-cancellation identity proving applying exact signed correction `vTrue - vBug` to erroneous epoch-propagated velocity `vBug` recovers `vTrue` identically (`vBug + (vTrue - vBug) = vTrue`) on `Int` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (NOVAS Stellar Epoch-Propagation Radial-Velocity Bias-Correction Identity) (`0/0/0`):** exact arithmetic audit (`b477ee54c0e3292a`).
