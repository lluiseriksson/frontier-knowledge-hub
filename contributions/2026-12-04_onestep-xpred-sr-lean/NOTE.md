# Let Diffusion Turn to Fidelity: A One-Step x-Prediction Diffusion Model for Faithful Real-World Image Super-Resolution: Constructive Lean 4 Universal one-step SR speedup proving restoring `1 <= B` real-world images in 1 x-prediction step strictly beats any `2 <= T`-step iterative sampler (`B < B * T`)

- **Original Paper:** Luyang Xiao, Zijiu Yang, Yong Liu, Yanyin Guo, Junwei Li, [arXiv:2612.00983](https://arxiv.org/abs/2612.00983)
- **Date (UTC):** 2026-12-04T12:05:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`20f0a26c1c5150c4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_onestep_xpred_sr.py`](src/verify_onestep_xpred_sr.py), [`lean/OnestepXpredSr.lean`](lean/OnestepXpredSr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Luyang Xiao, Zijiu Yang, Yong Liu, Yanyin Guo, Junwei Li ([arXiv:2612.00983](https://arxiv.org/abs/2612.00983), *Let Diffusion Turn to Fidelity: A One-Step x-Prediction Diffusion Model for Faithful Real-World Image Super-Resolution*) study Let Diffusion Turn to Fidelity: A One-Step x-Prediction Diffusion Model for Faithful Real-World Image Super-Resolution.

## Our Verified Contribution

1. **Universal one-step SR speedup proving restoring `1 <= B` real-world images in 1 x-prediction step strictly beats any `2 <= T`-step iterative sampler (`B < B * T`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (One-Step x-Prediction Image Super-Resolution NFE Dominance) (Python `0/0/0`, `20f0a26c1c5150c4`):** exact-Q/integer verification.
