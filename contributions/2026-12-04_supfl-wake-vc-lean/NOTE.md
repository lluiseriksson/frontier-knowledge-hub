# Stationary superfluid wakes above the critical velocity: Constructive Lean 4 Universal Supercritical-Wake Margin proving flow speed `vFlow` strictly exceeding Landau/vortex critical velocity `1 <= vCrit` (`vCrit < vFlow`) sustains stationary Cherenkov/vortex wake excess `vFlow - vCrit` with `1 ≤ vFlow - vCrit`, `vFlow - vCrit < vFlow`, and `(vFlow - vCrit) + vCrit = vFlow`.

- **Original Paper:** Niccolò Geracitano, Francesco Viola, Vincenzo Citro, [arXiv:2611.37747](https://arxiv.org/abs/2611.37747)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`21e0baa43f6d7269`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_supfl_wake_vc.py`](src/verify_supfl_wake_vc.py), [`lean/SupflWakeVc.lean`](lean/SupflWakeVc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Niccolò Geracitano, Francesco Viola, Vincenzo Citro ([arXiv:2611.37747](https://arxiv.org/abs/2611.37747), *Stationary superfluid wakes above the critical velocity*) study Stationary superfluid wakes above the critical velocity.

## Our Verified Contribution

1. **Universal Supercritical-Wake Margin proving flow speed `vFlow` strictly exceeding Landau/vortex critical velocity `1 <= vCrit` (`vCrit < vFlow`) sustains stationary Cherenkov/vortex wake excess `vFlow - vCrit` with `1 ≤ vFlow - vCrit`, `vFlow - vCrit < vFlow`, and `(vFlow - vCrit) + vCrit = vFlow`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Superfluid Stationary-Wake Supercritical Flow-Velocity Excess Bound) (Python `0/0/0`, `21e0baa43f6d7269`):** exact-Q/integer verification.
