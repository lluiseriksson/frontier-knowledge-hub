# Thor2: Force-Aware Humanoid Whole-Body Control from Aligned Motion-Force Priors: Constructive Lean 4 Universal Double-Support GRF Conservation proving shifting vertical load `d <= fR` from right foot to left foot preserves total humanoid support force `(fL + d) + (fR - d) = fL + fR = W` and non-negative right contact

- **Original Paper:** Gangyang Li, Weitao Zhang, Hongwu Wang, Hongzhe Shi, Chenhao Yu, Zhongyuan Wang, Shaqi Luo, [arXiv:2612.05666](https://arxiv.org/abs/2612.05666)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8af9e643a1007733`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_thor2_humanoid.py`](src/verify_thor2_humanoid.py), [`lean/Thor2Humanoid.lean`](lean/Thor2Humanoid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gangyang Li, Weitao Zhang, Hongwu Wang, Hongzhe Shi, Chenhao Yu, Zhongyuan Wang, Shaqi Luo ([arXiv:2612.05666](https://arxiv.org/abs/2612.05666), *Thor2: Force-Aware Humanoid Whole-Body Control from Aligned Motion-Force Priors*) study Thor2: Force-Aware Humanoid Whole-Body Control from Aligned Motion-Force Priors.

## Our Verified Contribution

1. **Universal Double-Support GRF Conservation proving shifting vertical load `d <= fR` from right foot to left foot preserves total humanoid support force `(fL + d) + (fR - d) = fL + fR = W` and non-negative right contact (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Thor2 Humanoid Double-Support Ground-Reaction Force Conservation) (Python `0/0/0`, `8af9e643a1007733`):** exact-Q/integer verification.
