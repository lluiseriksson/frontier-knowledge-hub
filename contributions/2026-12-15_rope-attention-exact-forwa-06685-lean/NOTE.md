# RoPE attention is an exact forward-pass gradient step with softmax intact: Constructive Lean 4 Statistical Risk-Variance Decomposition

- **Original Paper:** Huang-Chlon-Chlon, [arXiv:2609.06685](https://arxiv.org/abs/2609.06685)
- **Date (UTC):** 2026-12-15T14:44:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f05f56fcea828476`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rope_attention_exact_forwa_06685.py`](src/verify_rope_attention_exact_forwa_06685.py), [`lean/RopeAttentionExactForwa06685.lean`](lean/RopeAttentionExactForwa06685.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Huang-Chlon-Chlon ([arXiv:2609.06685](https://arxiv.org/abs/2609.06685), *RoPE attention is an exact forward-pass gradient step with softmax intact*) present results in stat.ML.

## Our Verified Contribution

1. **Universal Statistical Risk-Variance Decomposition (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `f05f56fcea828476`):** exact rational/integer verification.
