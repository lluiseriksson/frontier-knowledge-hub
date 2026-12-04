# Quantity-Aware Planning and Grasping for Efficient Multi-Food Packing: Constructive Lean 4 Universal Batch-Grasp Cycle Savings proving packing `q * g` food items with batch grasp size `g >= 2` (`q >= 1`) strictly beats single-item pick cycles `q < q * g` by exact saved picks `q * (g - 1)`

- **Original Paper:** Prashant Kumar, Weiwei Wan, Kensuke Harada, [arXiv:2612.05857](https://arxiv.org/abs/2612.05857)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d08a6aa16d794a84`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_multi_food_pack.py`](src/verify_multi_food_pack.py), [`lean/MultiFoodPack.lean`](lean/MultiFoodPack.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Prashant Kumar, Weiwei Wan, Kensuke Harada ([arXiv:2612.05857](https://arxiv.org/abs/2612.05857), *Quantity-Aware Planning and Grasping for Efficient Multi-Food Packing*) study Quantity-Aware Planning and Grasping for Efficient Multi-Food Packing.

## Our Verified Contribution

1. **Universal Batch-Grasp Cycle Savings proving packing `q * g` food items with batch grasp size `g >= 2` (`q >= 1`) strictly beats single-item pick cycles `q < q * g` by exact saved picks `q * (g - 1)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quantity-Aware Multi-Food Batch Grasping Pick-Cycle Reduction) (Python `0/0/0`, `d08a6aa16d794a84`):** exact-Q/integer verification.
