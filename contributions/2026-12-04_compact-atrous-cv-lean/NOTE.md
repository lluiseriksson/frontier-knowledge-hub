# Rethinking Compact (<1M) Vision Models: Balancing Accuracy and Speed through Multi-Path Atrous Convolutions: Constructive Lean 4 Universal Atrous Dilation Receptive-Field Monotonicity proving larger dilation `r1 < r2` with kernel size `k >= 2` strictly enlarges effective receptive field `1 + (k - 1) * r1 < 1 + (k - 1) * r2`

- **Original Paper:** Christos Kyrkou, [arXiv:2612.00333](https://arxiv.org/abs/2612.00333)
- **Date (UTC):** 2026-12-04T12:06:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fdde03c8b79624ca`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_compact_atrous_cv.py`](src/verify_compact_atrous_cv.py), [`lean/CompactAtrousCv.lean`](lean/CompactAtrousCv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Christos Kyrkou ([arXiv:2612.00333](https://arxiv.org/abs/2612.00333), *Rethinking Compact (<1M) Vision Models: Balancing Accuracy and Speed through Multi-Path Atrous Convolutions*) study Rethinking Compact (<1M) Vision Models: Balancing Accuracy and Speed through Multi-Path Atrous Convolutions.

## Our Verified Contribution

1. **Universal Atrous Dilation Receptive-Field Monotonicity proving larger dilation `r1 < r2` with kernel size `k >= 2` strictly enlarges effective receptive field `1 + (k - 1) * r1 < 1 + (k - 1) * r2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multi-Path Atrous Convolution Receptive-Field Monotonicity) (Python `0/0/0`, `fdde03c8b79624ca`):** exact-Q/integer verification.
