# Sweep #6787 — Rock-bridge failure criteria: Constructive Lean 4 Universal Slope-Stability Shear Margin proving applied shear stress `1 <= tApp` strictly below rock-bridge peak strength `tPeak` (`tApp < tPeak`) maintains positive reserve `1 ≤ tPeak - tApp`, `tPeak - tApp < tPeak`, and `(tPeak - tApp) + tApp = tPeak`. (`arXiv:2611.38392`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Fengchang Bu, Michel Jaboyedoff, Lei Xue ([arXiv:2611.38392](https://arxiv.org/abs/2611.38392))
- **Contribution:** `contributions/2026-12-04_rock-brg-fail-lean` (#6526)
- **Verification:** Python `0/0/0` (`ae07af148f357407`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Slope-Stability Shear Margin proving applied shear stress `1 <= tApp` strictly below rock-bridge peak strength `tPeak` (`tApp < tPeak`) maintains positive reserve `1 ≤ tPeak - tApp`, `tPeak - tApp < tPeak`, and `(tPeak - tApp) + tApp = tPeak`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Rock-Bridge Mohr-Coulomb Peak-Shear Safety-Margin Identity) (`0/0/0`):** exact arithmetic audit (`ae07af148f357407`).
