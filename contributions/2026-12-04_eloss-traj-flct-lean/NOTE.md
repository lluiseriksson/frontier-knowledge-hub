# Projectile-trajectory dependence of electronic-energy-loss fluctuations in solids: Constructive Lean 4 Universal Channeling Stopping-Power Suppression proving channeled projectile stopping `1 <= sChan < sRand` sits strictly below off-channeling random-trajectory stopping with positive suppression `1 <= sRand - sChan ∧ sRand - sChan < sRand` and `sChan + (sRand - sChan) = sRand`.

- **Original Paper:** Hongrui Zhang, Emilio Artacho, [arXiv:2612.06216](https://arxiv.org/abs/2612.06216)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`47b08ae685fba3c2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_eloss_traj_flct.py`](src/verify_eloss_traj_flct.py), [`lean/ElossTrajFlct.lean`](lean/ElossTrajFlct.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hongrui Zhang, Emilio Artacho ([arXiv:2612.06216](https://arxiv.org/abs/2612.06216), *Projectile-trajectory dependence of electronic-energy-loss fluctuations in solids*) study Projectile-trajectory dependence of electronic-energy-loss fluctuations in solids.

## Our Verified Contribution

1. **Universal Channeling Stopping-Power Suppression proving channeled projectile stopping `1 <= sChan < sRand` sits strictly below off-channeling random-trajectory stopping with positive suppression `1 <= sRand - sChan ∧ sRand - sChan < sRand` and `sChan + (sRand - sChan) = sRand`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Solid-State Electronic Stopping Channeling-vs-Random Trajectory Contrast) (Python `0/0/0`, `47b08ae685fba3c2`):** exact-Q/integer verification.
