# When Low Precision Weakens Adversarial Attacks:Analysis and Targeted Corrections: Constructive Lean 4 Universal robustness-inflation identity proving whenever low-precision quantization weakens attack successes `a_lo <= a_hi <= N`, reported robust accuracy `N - a_lo` overestimates true robustness `N - a_hi` by exact gap `a_hi - a_lo`

- **Original Paper:** Erh-Chung Chen, Che-Rung Lee, [arXiv:2612.03977](https://arxiv.org/abs/2612.03977)
- **Date (UTC):** 2026-12-04T04:50:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ffb589edd050d75c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lowprec_adv_inflate.py`](src/verify_lowprec_adv_inflate.py), [`lean/LowprecAdvInflate.lean`](lean/LowprecAdvInflate.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Erh-Chung Chen, Che-Rung Lee ([arXiv:2612.03977](https://arxiv.org/abs/2612.03977), *When Low Precision Weakens Adversarial Attacks:Analysis and Targeted Corrections*) study When Low Precision Weakens Adversarial Attacks:Analysis and Targeted Corrections.

## Our Verified Contribution

1. **Universal robustness-inflation identity proving whenever low-precision quantization weakens attack successes `a_lo <= a_hi <= N`, reported robust accuracy `N - a_lo` overestimates true robustness `N - a_hi` by exact gap `a_hi - a_lo` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Low-Precision Weakened Adversarial Attack Robustness-Inflation Identity) (Python `0/0/0`, `ffb589edd050d75c`):** exact-Q/integer verification.
