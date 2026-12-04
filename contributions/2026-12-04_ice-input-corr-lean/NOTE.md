# ICE: One Input Corrector for Many Frozen Models Across Unseen Domains: Constructive Lean 4 Universal Shared-Corrector Amortization proving one input corrector `pC >= 1` serving `M >= 2` frozen models strictly saves `(M - 1) * pC` parameters relative to `M` separate correctors `pC < M * pC`

- **Original Paper:** Xintao Pang, Wei Li, Sihan Huang, Ting Qiu, Luyi Han, Yue Sun, Cheng Lu, Aaron Fenster, Chan-Tong Lam, Tao Tan, [arXiv:2612.05649](https://arxiv.org/abs/2612.05649)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`85e86d4eb1c8e62f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ice_input_corr.py`](src/verify_ice_input_corr.py), [`lean/IceInputCorr.lean`](lean/IceInputCorr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xintao Pang, Wei Li, Sihan Huang, Ting Qiu, Luyi Han, Yue Sun, Cheng Lu, Aaron Fenster, Chan-Tong Lam, Tao Tan ([arXiv:2612.05649](https://arxiv.org/abs/2612.05649), *ICE: One Input Corrector for Many Frozen Models Across Unseen Domains*) study ICE: One Input Corrector for Many Frozen Models Across Unseen Domains.

## Our Verified Contribution

1. **Universal Shared-Corrector Amortization proving one input corrector `pC >= 1` serving `M >= 2` frozen models strictly saves `(M - 1) * pC` parameters relative to `M` separate correctors `pC < M * pC` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ICE Shared Input-Corrector Multi-Model Parameter Savings) (Python `0/0/0`, `85e86d4eb1c8e62f`):** exact-Q/integer verification.
