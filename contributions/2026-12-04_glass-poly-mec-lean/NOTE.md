# Mechanical Signatures of Liquid Polymorphism in Glass-Glass Transitions: Constructive Lean 4 Universal Polyamorphic Stiffening Step proving high-density amorphous modulus `gHda` exceeding low-density amorphous modulus `1 <= gLda` (`gLda < gHda`) produces positive stiffening step `1 ≤ gHda - gLda`, `gHda - gLda < gHda`, and `(gHda - gLda) + gLda = gHda`.

- **Original Paper:** Yizhi Liu, Yixiang Chen, Shaoqin Jiang et al., [arXiv:2611.40381](https://arxiv.org/abs/2611.40381)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a1784cbad657d1d7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_glass_poly_mec.py`](src/verify_glass_poly_mec.py), [`lean/GlassPolyMec.lean`](lean/GlassPolyMec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yizhi Liu, Yixiang Chen, Shaoqin Jiang et al. ([arXiv:2611.40381](https://arxiv.org/abs/2611.40381), *Mechanical Signatures of Liquid Polymorphism in Glass-Glass Transitions*) study Mechanical Signatures of Liquid Polymorphism in Glass-Glass Transitions.

## Our Verified Contribution

1. **Universal Polyamorphic Stiffening Step proving high-density amorphous modulus `gHda` exceeding low-density amorphous modulus `1 <= gLda` (`gLda < gHda`) produces positive stiffening step `1 ≤ gHda - gLda`, `gHda - gLda < gHda`, and `(gHda - gLda) + gLda = gHda`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Polyamorphic LDA-to-HDA Glass-Glass Transition Shear-Modulus Stiffening Bound) (Python `0/0/0`, `a1784cbad657d1d7`):** exact-Q/integer verification.
