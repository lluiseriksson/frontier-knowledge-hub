# Statistical Limits in Learning Multi-Head Attention Interactions: Constructive Lean 4 Universal multi-head width-conservation theorem (`H1 * d1 = H2 * d2`, `0 < H1 < H2`, `0 < d2`)

- **Original Paper:** Shai Zucker, Fei Lu, Inbar Seroussi, [arXiv:2612.02751](https://arxiv.org/abs/2612.02751)
- **Date (UTC):** 2026-12-03T22:41:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`20a3cf57edd6c09b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mha_head_dim.py`](src/verify_mha_head_dim.py), [`lean/MhaHeadDim.lean`](lean/MhaHeadDim.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shai Zucker, Fei Lu, Inbar Seroussi ([arXiv:2612.02751](https://arxiv.org/abs/2612.02751), *Statistical Limits in Learning Multi-Head Attention Interactions*) study Statistical Limits in Learning Multi-Head Attention Interactions.

## Our Verified Contribution

1. **Universal multi-head width-conservation theorem (`H1 * d1 = H2 * d2`, `0 < H1 < H2`, `0 < d2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Statistical Limits of Multi-Head Attention: Fixed-Width Head-Dimension Trade-Off) (Python `0/0/0`, `20a3cf57edd6c09b`):** exact-Q/integer verification.
