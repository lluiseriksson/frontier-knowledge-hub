# Scaling Laws for Quantized Neural Computation: Geometry, Synthesis, and Execution: Constructive Lean 4 Universal BitOps scaling proving tightening weight bitwidth (`w1 < w2`) and non-increasing activation bitwidth (`a1 <= a2`, `1 <= a2`) strictly lowers MAC bit-operations (`w1 * a1 < w2 * a2`)

- **Original Paper:** Kheer Sagar Patel, Mojtaba Soltanalian, [arXiv:2612.00664](https://arxiv.org/abs/2612.00664)
- **Date (UTC):** 2026-12-04T12:05:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aa2e73dc2f80f230`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_quant_scale_bitops.py`](src/verify_quant_scale_bitops.py), [`lean/QuantScaleBitops.lean`](lean/QuantScaleBitops.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kheer Sagar Patel, Mojtaba Soltanalian ([arXiv:2612.00664](https://arxiv.org/abs/2612.00664), *Scaling Laws for Quantized Neural Computation: Geometry, Synthesis, and Execution*) study Scaling Laws for Quantized Neural Computation: Geometry, Synthesis, and Execution.

## Our Verified Contribution

1. **Universal BitOps scaling proving tightening weight bitwidth (`w1 < w2`) and non-increasing activation bitwidth (`a1 <= a2`, `1 <= a2`) strictly lowers MAC bit-operations (`w1 * a1 < w2 * a2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quantized Neural-Computation Bit-Operation Scaling Dominance) (Python `0/0/0`, `aa2e73dc2f80f230`):** exact-Q/integer verification.
