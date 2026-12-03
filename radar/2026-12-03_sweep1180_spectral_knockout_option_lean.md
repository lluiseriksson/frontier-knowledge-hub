# Sweep #1180 — Geometry-Adapted Spectral Pricing of Two-Asset Knockout Options: Constructive Lean 4 Universal List-Induction Knockout-vs-Vanilla Price Dominance (0 <= V_ko <= V_van) & Zero-Axiom [] Kernel (`arXiv:2612.03885`)

- **Date (UTC):** 2026-12-03T14:18:30Z
- **Original author(s):** Alvin Yadav, Soren Petrat ([arXiv:2612.03885](https://arxiv.org/abs/2612.03885))
- **Contribution:** `contributions/2026-12-03_spectral-knockout-option-lean` (#1138)
- **Verification:** Python `0/0/0` (`ced9996ef9e1339c`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Knockout-vs-Vanilla No-Arbitrage Dominance `0 <= V_ko <= V_van` (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies exact barrier-pricing dominance.
  - **Exact-Q Two-Asset Knockout Audit (`0/0/0`):** verifies `17/4 <= 25/4`.
