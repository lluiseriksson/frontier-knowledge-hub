# Self-Consistent Mixture Marginals for Lookahead Active Learning and Experimental Design: Constructive Lean 4 Universal mixture-marginal envelope proving for non-negative mixture weights `(w1, w2)` and component probabilities bounded by `M` (`q1 <= M`, `q2 <= M`), the exact scaled mixture marginal stays bounded (`w1 * q1 + w2 * q2 <= (w1 + w2) * M`)

- **Original Paper:** Andreas Kirsch, [arXiv:2612.01381](https://arxiv.org/abs/2612.01381)
- **Date (UTC):** 2026-12-04T09:45:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`534c3e2e56be667a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mix_marginal_al.py`](src/verify_mix_marginal_al.py), [`lean/MixMarginalAl.lean`](lean/MixMarginalAl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andreas Kirsch ([arXiv:2612.01381](https://arxiv.org/abs/2612.01381), *Self-Consistent Mixture Marginals for Lookahead Active Learning and Experimental Design*) study Self-Consistent Mixture Marginals for Lookahead Active Learning and Experimental Design.

## Our Verified Contribution

1. **Universal mixture-marginal envelope proving for non-negative mixture weights `(w1, w2)` and component probabilities bounded by `M` (`q1 <= M`, `q2 <= M`), the exact scaled mixture marginal stays bounded (`w1 * q1 + w2 * q2 <= (w1 + w2) * M`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Self-Consistent Mixture-Marginal Active-Learning Upper Bound) (Python `0/0/0`, `534c3e2e56be667a`):** exact-Q/integer verification.
