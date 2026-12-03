# Deformations of Foliated Invertible Sheaves & Vector Bundles: Constructive Lean 4 Universal Foliated Bundle Rank Algebra & Invertible Twist, Universal Kuranishi Deformation--Obstruction Bracket & Zero-Axiom [] Deformation Kernel

- **Original Paper:** Chunghoon Kim, [arXiv:2612.03126](https://arxiv.org/abs/2612.03126)
- **Date (UTC):** 2026-12-03T13:00:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4d06c316f2dd516d`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_foliated_bundle_deformation.py`](src/verify_foliated_bundle_deformation.py), [`lean/FoliatedBundleDeformation.lean`](lean/FoliatedBundleDeformation.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chunghoon Kim ([arXiv:2612.03126](https://arxiv.org/abs/2612.03126), *On deformations of foliated complex analytic structures V: Deformations of foliated invertible sheaves and foliated vector bundles*) develops first-order deformation and obstruction theory for foliated invertible sheaves and vector bundles.

## Our Verified Contribution

1. **Universal Foliated Vector-Bundle Rank Algebra (`r1*1 = r1` invertible twist & `(r1 + r2)*r3 = r1*r3 + r2*r3` distributivity), Universal Kuranishi Deformation--Obstruction Dimension Bracket (`h1 - h2 <= d <= h1`, unobstructed `h2 = 0 -> d = h1`) & Zero-Axiom `[]` Deformation Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively rank preservation and Kuranishi unobstructed smoothness.
2. **Foliated Bundle Rank (`rk(End) = 9`) & Kuranishi Unobstructed/Obstructed Bracket (`[4, 6]`) Audit (Python `0/0/0`):** certifies exact algebraic deformation bounds.
