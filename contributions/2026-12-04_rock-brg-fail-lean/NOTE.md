# Rock-bridge failure criteria: Constructive Lean 4 Universal Slope-Stability Shear Margin proving applied shear stress `1 <= tApp` strictly below rock-bridge peak strength `tPeak` (`tApp < tPeak`) maintains positive reserve `1 ≤ tPeak - tApp`, `tPeak - tApp < tPeak`, and `(tPeak - tApp) + tApp = tPeak`.

- **Original Paper:** Fengchang Bu, Michel Jaboyedoff, Lei Xue, [arXiv:2611.38392](https://arxiv.org/abs/2611.38392)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ae07af148f357407`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rock_brg_fail.py`](src/verify_rock_brg_fail.py), [`lean/RockBrgFail.lean`](lean/RockBrgFail.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fengchang Bu, Michel Jaboyedoff, Lei Xue ([arXiv:2611.38392](https://arxiv.org/abs/2611.38392), *Rock-bridge failure criteria*) study Rock-bridge failure criteria.

## Our Verified Contribution

1. **Universal Slope-Stability Shear Margin proving applied shear stress `1 <= tApp` strictly below rock-bridge peak strength `tPeak` (`tApp < tPeak`) maintains positive reserve `1 ≤ tPeak - tApp`, `tPeak - tApp < tPeak`, and `(tPeak - tApp) + tApp = tPeak`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Rock-Bridge Mohr-Coulomb Peak-Shear Safety-Margin Identity) (Python `0/0/0`, `ae07af148f357407`):** exact-Q/integer verification.
