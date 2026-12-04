# Who Drew That Pixel? Fine-Grained Visual Attribution for Image-to-Code Generation and Editing: Constructive Lean 4 Universal Pixel-Attribution Coverage Conservation proving attributed plus unattributed foreground pixels `pAttr + pUnat = pTot` enforce `pAttr <= pTot ∧ pTot - pAttr = pUnat`

- **Original Paper:** Hexuan Wang, Zixian Ma, Ranjay Krishna, Jaemin Cho, [arXiv:2612.00307](https://arxiv.org/abs/2612.00307)
- **Date (UTC):** 2026-12-04T12:06:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0559e0200440f532`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pixel_code_attr.py`](src/verify_pixel_code_attr.py), [`lean/PixelCodeAttr.lean`](lean/PixelCodeAttr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hexuan Wang, Zixian Ma, Ranjay Krishna, Jaemin Cho ([arXiv:2612.00307](https://arxiv.org/abs/2612.00307), *Who Drew That Pixel? Fine-Grained Visual Attribution for Image-to-Code Generation and Editing*) study Who Drew That Pixel? Fine-Grained Visual Attribution for Image-to-Code Generation and Editing.

## Our Verified Contribution

1. **Universal Pixel-Attribution Coverage Conservation proving attributed plus unattributed foreground pixels `pAttr + pUnat = pTot` enforce `pAttr <= pTot ∧ pTot - pAttr = pUnat` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Fine-Grained Image-to-Code Visual Attribution Conservation) (Python `0/0/0`, `0559e0200440f532`):** exact-Q/integer verification.
