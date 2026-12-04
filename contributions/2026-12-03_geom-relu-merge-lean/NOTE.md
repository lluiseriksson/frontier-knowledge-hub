# Geometry-Screened Refit-Aware Compression of ReLU Networks: Constructive Lean 4 Universal width-compression bound proving replacing `1 <= m <= W` same-sign ReLU neuron pairs with synthesized boundaries strictly shrinks hidden layer width (`W - m < W`) while conserving `(W - m) + m = W`

- **Original Paper:** Ravi Dhiman, [arXiv:2612.03236](https://arxiv.org/abs/2612.03236)
- **Date (UTC):** 2026-12-04T04:51:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3caa7f17e27d4274`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_geom_relu_merge.py`](src/verify_geom_relu_merge.py), [`lean/GeomReluMerge.lean`](lean/GeomReluMerge.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ravi Dhiman ([arXiv:2612.03236](https://arxiv.org/abs/2612.03236), *Geometry-Screened Refit-Aware Compression of ReLU Networks*) study Geometry-Screened Refit-Aware Compression of ReLU Networks.

## Our Verified Contribution

1. **Universal width-compression bound proving replacing `1 <= m <= W` same-sign ReLU neuron pairs with synthesized boundaries strictly shrinks hidden layer width (`W - m < W`) while conserving `(W - m) + m = W` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Geometry-Screened ReLU Network Same-Sign Neuron-Merging Width Reduction) (Python `0/0/0`, `3caa7f17e27d4274`):** exact-Q/integer verification.
