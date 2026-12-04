# Native Autoregressive Few-step Video Diffusion Model: Constructive Lean 4 Universal NFE-savings identity proving few-step causal distillation (`sFew <= sFull`) across `t` video chunks saves exact `t * (sFull - sFew)` function evaluations (`t*sFew + t*(sFull - sFew) = t*sFull`)

- **Original Paper:** Haoyu Wu, Weiyang Jin, Sijin Chen, Jun-hao Zhuang, Yaowei Li, Zihan Su, [arXiv:2612.04334](https://arxiv.org/abs/2612.04334)
- **Date (UTC):** 2026-12-04T02:34:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d8adb47da5f22548`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ar_fewstep_vid_nfe.py`](src/verify_ar_fewstep_vid_nfe.py), [`lean/ArFewstepVidNfe.lean`](lean/ArFewstepVidNfe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haoyu Wu, Weiyang Jin, Sijin Chen, Jun-hao Zhuang, Yaowei Li, Zihan Su ([arXiv:2612.04334](https://arxiv.org/abs/2612.04334), *Native Autoregressive Few-step Video Diffusion Model*) study Native Autoregressive Few-step Video Diffusion Model.

## Our Verified Contribution

1. **Universal NFE-savings identity proving few-step causal distillation (`sFew <= sFull`) across `t` video chunks saves exact `t * (sFull - sFew)` function evaluations (`t*sFew + t*(sFull - sFew) = t*sFull`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Native Autoregressive Few-Step Video Diffusion NFE Savings) (Python `0/0/0`, `d8adb47da5f22548`):** exact-Q/integer verification.
