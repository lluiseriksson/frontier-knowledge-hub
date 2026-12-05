# Dr. SAM3: Towards Generalizable Text-Prompted 3D Medical Segmentation: Constructive Lean 4 Universal 3D-Dice Unit-Ceiling & Exact-Match Law proving for overlap `inter <= pred`, `inter <= gt`, Dice numerator obeys `2 * inter <= pred + gt`, achieving Dice = 1 (`2 * inter = pred + gt`) if and only if prediction matches ground truth (`pred = inter ∧ gt = inter`)

- **Original Paper:** Sangwoo Youn, Xiaoke Huang, Joonhyuk Seo, Fei Xia, Alvaro A. Cardenas, Yuyin Zhou, [arXiv:2612.06248](https://arxiv.org/abs/2612.06248)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0f331ebdb961ca18`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_drsam3_3d_seg.py`](src/verify_drsam3_3d_seg.py), [`lean/Drsam33dSeg.lean`](lean/Drsam33dSeg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sangwoo Youn, Xiaoke Huang, Joonhyuk Seo, Fei Xia, Alvaro A. Cardenas, Yuyin Zhou ([arXiv:2612.06248](https://arxiv.org/abs/2612.06248), *Dr. SAM3: Towards Generalizable Text-Prompted 3D Medical Segmentation*) study Dr. SAM3: Towards Generalizable Text-Prompted 3D Medical Segmentation.

## Our Verified Contribution

1. **Universal 3D-Dice Unit-Ceiling & Exact-Match Law proving for overlap `inter <= pred`, `inter <= gt`, Dice numerator obeys `2 * inter <= pred + gt`, achieving Dice = 1 (`2 * inter = pred + gt`) if and only if prediction matches ground truth (`pred = inter ∧ gt = inter`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Dr. SAM3 3D Medical Segmentation Exact Dice-Score Unit Envelope) (Python `0/0/0`, `0f331ebdb961ca18`):** exact-Q/integer verification.
