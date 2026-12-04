# FlexICS: A Flexible Visual Prompting Framework for Training-Free In-Context Segmentation with DINOv3: Constructive Lean 4 Universal visual-prompt context scaling proving appending one query image to `K` in-context reference images each tokenized into `P` DINOv3 patches yields exact token count `(K + 1) * P = K * P + P`

- **Original Paper:** Duc T. Nguyen, Tien-Dat Tran, Huy-Hieu Pham, Kok-Seng Wong, [arXiv:2612.01469](https://arxiv.org/abs/2612.01469)
- **Date (UTC):** 2026-12-04T09:45:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eef9c3a52bf78e54`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_flexics_dinov3_shot.py`](src/verify_flexics_dinov3_shot.py), [`lean/FlexicsDinov3Shot.lean`](lean/FlexicsDinov3Shot.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Duc T. Nguyen, Tien-Dat Tran, Huy-Hieu Pham, Kok-Seng Wong ([arXiv:2612.01469](https://arxiv.org/abs/2612.01469), *FlexICS: A Flexible Visual Prompting Framework for Training-Free In-Context Segmentation with DINOv3*) study FlexICS: A Flexible Visual Prompting Framework for Training-Free In-Context Segmentation with DINOv3.

## Our Verified Contribution

1. **Universal visual-prompt context scaling proving appending one query image to `K` in-context reference images each tokenized into `P` DINOv3 patches yields exact token count `(K + 1) * P = K * P + P` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FlexICS Training-Free DINOv3 In-Context Patch-Token Additivity) (Python `0/0/0`, `eef9c3a52bf78e54`):** exact-Q/integer verification.
