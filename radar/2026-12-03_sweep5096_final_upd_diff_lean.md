# Sweep #5096 — Rethinking the Final Update: Recovering Quality in Few-Step Diffusion with Distilled Students: Constructive Lean 4 Universal Final-Step Denoising Recovery proving that a refined final student update removing `gain >= 1` terminal-step error (`eRef + gain = eStd`) strictly lowers both linear and squared reconstruction error `eRef < eStd ∧ eRef * eRef < eStd * eStd` (`arXiv:2612.05142`)

- **Date (UTC):** 2026-12-04T19:00:19Z
- **Original author(s):** Jing Wang, Dehui Lin, Chen Liu, Jovin Ng, Chee Keong Kwoh, Zhuoyi Lin ([arXiv:2612.05142](https://arxiv.org/abs/2612.05142))
- **Contribution:** `contributions/2026-12-04_final-upd-diff-lean` (#4950)
- **Verification:** Python `0/0/0` (`2112e1226a10e9a8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Final-Step Denoising Recovery proving that a refined final student update removing `gain >= 1` terminal-step error (`eRef + gain = eStd`) strictly lowers both linear and squared reconstruction error `eRef < eStd ∧ eRef * eRef < eStd * eStd` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Few-Step Distilled Diffusion Final-Update Quality-Recovery Bound) (`0/0/0`):** exact arithmetic audit (`2112e1226a10e9a8`).
