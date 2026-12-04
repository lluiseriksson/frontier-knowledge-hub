# How Far Should Unlearning Go? Reference-Calibrated LLM Unlearning with Retain-Only Proxies: Constructive Lean 4 Universal unlearning-overshoot equivalence proving continued optimization incurs strictly positive overshoot (`1 <= p_ret - p_unl`) IFF target preference is pushed strictly below the retain-only oracle (`p_unl < p_ret`)

- **Original Paper:** Ran Chen, Xinyang Deng, Qianli Zhou, Wen Jiang, Yubo Huang, [arXiv:2612.03711](https://arxiv.org/abs/2612.03711)
- **Date (UTC):** 2026-12-04T04:50:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6df598554a3103c9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_refcal_unlearn_ov.py`](src/verify_refcal_unlearn_ov.py), [`lean/RefcalUnlearnOv.lean`](lean/RefcalUnlearnOv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ran Chen, Xinyang Deng, Qianli Zhou, Wen Jiang, Yubo Huang ([arXiv:2612.03711](https://arxiv.org/abs/2612.03711), *How Far Should Unlearning Go? Reference-Calibrated LLM Unlearning with Retain-Only Proxies*) study How Far Should Unlearning Go? Reference-Calibrated LLM Unlearning with Retain-Only Proxies.

## Our Verified Contribution

1. **Universal unlearning-overshoot equivalence proving continued optimization incurs strictly positive overshoot (`1 <= p_ret - p_unl`) IFF target preference is pushed strictly below the retain-only oracle (`p_unl < p_ret`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Reference-Calibrated LLM Unlearning Distributional-Overshoot Criterion) (Python `0/0/0`, `6df598554a3103c9`):** exact-Q/integer verification.
