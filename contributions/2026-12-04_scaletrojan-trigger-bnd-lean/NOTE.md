# ScaleTrojan: Uncovering Backdoor Vulnerability in Visual Autoregressive Text-to-Image Generation: Constructive Lean 4 Universal multi-scale trigger budget proving poisoning `t <= N` visual autoregressive tokens across scales preserves exact token count `t + (N - t) = N`

- **Original Paper:** Bin Cui, Qianqian Xu, Shilong Bao, Feiran Li, Boyu Han, Qingming Huang, [arXiv:2612.01780](https://arxiv.org/abs/2612.01780)
- **Date (UTC):** 2026-12-04T09:44:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`05b7b10b7a2aa92b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_scaletrojan_trigger_bnd.py`](src/verify_scaletrojan_trigger_bnd.py), [`lean/ScaletrojanTriggerBnd.lean`](lean/ScaletrojanTriggerBnd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bin Cui, Qianqian Xu, Shilong Bao, Feiran Li, Boyu Han, Qingming Huang ([arXiv:2612.01780](https://arxiv.org/abs/2612.01780), *ScaleTrojan: Uncovering Backdoor Vulnerability in Visual Autoregressive Text-to-Image Generation*) study ScaleTrojan: Uncovering Backdoor Vulnerability in Visual Autoregressive Text-to-Image Generation.

## Our Verified Contribution

1. **Universal multi-scale trigger budget proving poisoning `t <= N` visual autoregressive tokens across scales preserves exact token count `t + (N - t) = N` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ScaleTrojan Multi-Scale Visual-AR Token-Poisoning Conservation) (Python `0/0/0`, `05b7b10b7a2aa92b`):** exact-Q/integer verification.
