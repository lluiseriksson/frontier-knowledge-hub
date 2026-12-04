# Rethinking the Final Update: Recovering Quality in Few-Step Diffusion with Distilled Students: Constructive Lean 4 Universal Final-Step Denoising Recovery proving that a refined final student update removing `gain >= 1` terminal-step error (`eRef + gain = eStd`) strictly lowers both linear and squared reconstruction error `eRef < eStd ∧ eRef * eRef < eStd * eStd`

- **Original Paper:** Jing Wang, Dehui Lin, Chen Liu, Jovin Ng, Chee Keong Kwoh, Zhuoyi Lin, [arXiv:2612.05142](https://arxiv.org/abs/2612.05142)
- **Date (UTC):** 2026-12-04T19:00:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2112e1226a10e9a8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_final_upd_diff.py`](src/verify_final_upd_diff.py), [`lean/FinalUpdDiff.lean`](lean/FinalUpdDiff.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jing Wang, Dehui Lin, Chen Liu, Jovin Ng, Chee Keong Kwoh, Zhuoyi Lin ([arXiv:2612.05142](https://arxiv.org/abs/2612.05142), *Rethinking the Final Update: Recovering Quality in Few-Step Diffusion with Distilled Students*) study Rethinking the Final Update: Recovering Quality in Few-Step Diffusion with Distilled Students.

## Our Verified Contribution

1. **Universal Final-Step Denoising Recovery proving that a refined final student update removing `gain >= 1` terminal-step error (`eRef + gain = eStd`) strictly lowers both linear and squared reconstruction error `eRef < eStd ∧ eRef * eRef < eStd * eStd` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Few-Step Distilled Diffusion Final-Update Quality-Recovery Bound) (Python `0/0/0`, `2112e1226a10e9a8`):** exact-Q/integer verification.
