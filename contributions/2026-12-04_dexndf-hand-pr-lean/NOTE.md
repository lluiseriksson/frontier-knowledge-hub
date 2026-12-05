# DexNDF: Object-Aware Geometric Dexterous Hand Priors: Constructive Lean 4 Universal Signed-Distance Non-Penetration Safety proving any finger-surface clearance `0 <= dSdf` in `Int` shifted outward by positive grasp margin `1 <= m` strictly avoids object penetration `0 < dSdf + m` and `dSdf < dSdf + m`

- **Original Paper:** Zuhao Liu, Tolga Birdal, [arXiv:2612.06306](https://arxiv.org/abs/2612.06306)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b3e2f579f1b9a284`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dexndf_hand_pr.py`](src/verify_dexndf_hand_pr.py), [`lean/DexndfHandPr.lean`](lean/DexndfHandPr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zuhao Liu, Tolga Birdal ([arXiv:2612.06306](https://arxiv.org/abs/2612.06306), *DexNDF: Object-Aware Geometric Dexterous Hand Priors*) study DexNDF: Object-Aware Geometric Dexterous Hand Priors.

## Our Verified Contribution

1. **Universal Signed-Distance Non-Penetration Safety proving any finger-surface clearance `0 <= dSdf` in `Int` shifted outward by positive grasp margin `1 <= m` strictly avoids object penetration `0 < dSdf + m` and `dSdf < dSdf + m` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DexNDF Object-Aware Dexterous-Hand Non-Penetration Clearance Bound) (Python `0/0/0`, `b3e2f579f1b9a284`):** exact-Q/integer verification.
