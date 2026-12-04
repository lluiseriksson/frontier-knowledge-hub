# DLA: Decomposed Latent Attention for Looped Language Models: Constructive Lean 4 Universal KV-compression dominance proving storing one full-dimensional loop mean (`dFull`) plus `1 <= L` compressed residuals (`dComp < dFull`) strictly saves KV memory over storing `L + 1` uncompressed loop states (`dFull + L * dComp < (L + 1) * dFull`)

- **Original Paper:** Zhenhe Wu, Weihua He, Xinlai Kang, Yaping Jin, Haoyu Wang, Hanlin Xu, [arXiv:2612.02990](https://arxiv.org/abs/2612.02990)
- **Date (UTC):** 2026-12-04T04:51:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7d41b917547fad93`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dla_looped_kv.py`](src/verify_dla_looped_kv.py), [`lean/DlaLoopedKv.lean`](lean/DlaLoopedKv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhenhe Wu, Weihua He, Xinlai Kang, Yaping Jin, Haoyu Wang, Hanlin Xu ([arXiv:2612.02990](https://arxiv.org/abs/2612.02990), *DLA: Decomposed Latent Attention for Looped Language Models*) study DLA: Decomposed Latent Attention for Looped Language Models.

## Our Verified Contribution

1. **Universal KV-compression dominance proving storing one full-dimensional loop mean (`dFull`) plus `1 <= L` compressed residuals (`dComp < dFull`) strictly saves KV memory over storing `L + 1` uncompressed loop states (`dFull + L * dComp < (L + 1) * dFull`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DLA Decomposed Mean-Plus-Residual Looped-LLM KV-Cache Memory Dominance) (Python `0/0/0`, `7d41b917547fad93`):** exact-Q/integer verification.
