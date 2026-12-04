# Conserving Relevance in Explaining Transformers with Layer-Wise Relevance Propagation: Constructive Lean 4 Universal Multi-Layer LRP Conservation Transitivity proving that if Layer 1->2 conserves signed relevance `a1 + a2 + a3 = b1 + b2 + b3` and Layer 2->3 conserves `b1 + b2 + b3 = c1 + c2 + c3`, then end-to-end relevance is strictly conserved `a1 + a2 + a3 = c1 + c2 + c3`

- **Original Paper:** Ukyo Hayashi, Yoshimasa Tsuruoka, [arXiv:2612.05029](https://arxiv.org/abs/2612.05029)
- **Date (UTC):** 2026-12-04T19:00:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8c5b189f81bba5e9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lrp_trans_cons.py`](src/verify_lrp_trans_cons.py), [`lean/LrpTransCons.lean`](lean/LrpTransCons.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ukyo Hayashi, Yoshimasa Tsuruoka ([arXiv:2612.05029](https://arxiv.org/abs/2612.05029), *Conserving Relevance in Explaining Transformers with Layer-Wise Relevance Propagation*) study Conserving Relevance in Explaining Transformers with Layer-Wise Relevance Propagation.

## Our Verified Contribution

1. **Universal Multi-Layer LRP Conservation Transitivity proving that if Layer 1->2 conserves signed relevance `a1 + a2 + a3 = b1 + b2 + b3` and Layer 2->3 conserves `b1 + b2 + b3 = c1 + c2 + c3`, then end-to-end relevance is strictly conserved `a1 + a2 + a3 = c1 + c2 + c3` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Transformer Layer-Wise Relevance Propagation Exact Two-Layer Conservation Law) (Python `0/0/0`, `8c5b189f81bba5e9`):** exact-Q/integer verification.
