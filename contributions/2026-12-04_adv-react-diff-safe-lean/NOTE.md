# Joint Adversarial-Reactive Diffusion for Safety-Critical Scenario Generation: Constructive Lean 4 Universal safety-critical scenario criterion proving whenever adversarial agent interaction drives separation strictly below minimum safe clearance (`dAdv < dSafe`), breach severity `dSafe - dAdv` is strictly positive (`1 <= dSafe - dAdv`)

- **Original Paper:** Sung-Hyun Kim, Hyeon-Chang Jeon, Yujin Kim, Seung-Hun Lee, Kyung-Joong Kim, [arXiv:2612.01195](https://arxiv.org/abs/2612.01195)
- **Date (UTC):** 2026-12-04T09:45:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0ecd2855140e3bc8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_adv_react_diff_safe.py`](src/verify_adv_react_diff_safe.py), [`lean/AdvReactDiffSafe.lean`](lean/AdvReactDiffSafe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sung-Hyun Kim, Hyeon-Chang Jeon, Yujin Kim, Seung-Hun Lee, Kyung-Joong Kim ([arXiv:2612.01195](https://arxiv.org/abs/2612.01195), *Joint Adversarial-Reactive Diffusion for Safety-Critical Scenario Generation*) study Joint Adversarial-Reactive Diffusion for Safety-Critical Scenario Generation.

## Our Verified Contribution

1. **Universal safety-critical scenario criterion proving whenever adversarial agent interaction drives separation strictly below minimum safe clearance (`dAdv < dSafe`), breach severity `dSafe - dAdv` is strictly positive (`1 <= dSafe - dAdv`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Adversarial-Reactive Diffusion Safety-Critical Clearance Breach) (Python `0/0/0`, `0ecd2855140e3bc8`):** exact-Q/integer verification.
