# CAMSR: Content-Aware State Space Model for Lightweight Image Super-Resolution: Constructive Lean 4 Universal Linear-SSM vs Quadratic-Attention Bound proving that whenever image token count `n` strictly exceeds SSM state dimension `d` (`d < n`, `1 <= n`), linear-scan cost `n * d` strictly beats quadratic self-attention `n * n`

- **Original Paper:** Xiaoyan Lei, Biao Luo, Wenlong Zhang, Weifeng Cao, [arXiv:2612.04965](https://arxiv.org/abs/2612.04965)
- **Date (UTC):** 2026-12-04T18:59:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`07d8f8a6049c2c35`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_camsr_ssm_sr.py`](src/verify_camsr_ssm_sr.py), [`lean/CamsrSsmSr.lean`](lean/CamsrSsmSr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiaoyan Lei, Biao Luo, Wenlong Zhang, Weifeng Cao ([arXiv:2612.04965](https://arxiv.org/abs/2612.04965), *CAMSR: Content-Aware State Space Model for Lightweight Image Super-Resolution*) study CAMSR: Content-Aware State Space Model for Lightweight Image Super-Resolution.

## Our Verified Contribution

1. **Universal Linear-SSM vs Quadratic-Attention Bound proving that whenever image token count `n` strictly exceeds SSM state dimension `d` (`d < n`, `1 <= n`), linear-scan cost `n * d` strictly beats quadratic self-attention `n * n` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CAMSR Content-Aware State-Space Linear-vs-Quadratic Complexity Dominance) (Python `0/0/0`, `07d8f8a6049c2c35`):** exact-Q/integer verification.
