# COAST: Accurate and Efficient Homomorphic Softmax via Anchor Error Cancellation: Constructive Lean 4 Universal homomorphic-softmax invariance proving subtracting a shared anchor offset `a` from encrypted logits `z1, z2` preserves exact pairwise softmax exponent differences (`(z1 - a) - (z2 - a) = z1 - z2`)

- **Original Paper:** Rui Li, Wenyuan Wu, Weijie Miao, [arXiv:2612.00710](https://arxiv.org/abs/2612.00710)
- **Date (UTC):** 2026-12-04T12:05:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`853326e178f59fa5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_coast_he_softmax.py`](src/verify_coast_he_softmax.py), [`lean/CoastHeSoftmax.lean`](lean/CoastHeSoftmax.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rui Li, Wenyuan Wu, Weijie Miao ([arXiv:2612.00710](https://arxiv.org/abs/2612.00710), *COAST: Accurate and Efficient Homomorphic Softmax via Anchor Error Cancellation*) study COAST: Accurate and Efficient Homomorphic Softmax via Anchor Error Cancellation.

## Our Verified Contribution

1. **Universal homomorphic-softmax invariance proving subtracting a shared anchor offset `a` from encrypted logits `z1, z2` preserves exact pairwise softmax exponent differences (`(z1 - a) - (z2 - a) = z1 - z2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (COAST Homomorphic-Softmax Anchor-Shift Logit-Difference Invariance) (Python `0/0/0`, `853326e178f59fa5`):** exact-Q/integer verification.
