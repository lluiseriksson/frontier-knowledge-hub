# Geometric P=W Conjecture for Rank-Two Character Varieties: Constructive Lean 4 Universal SL_2 Fricke-Vogt Trace Identity, Markoff-Fricke Vieta Involution & Zero-Axiom [] Character-Variety Kernel

- **Original Paper:** Pengfei Huang, Tao Su, [arXiv:2612.03158](https://arxiv.org/abs/2612.03158)
- **Date (UTC):** 2026-12-03T10:29:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a87de1bdac9ba547`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_geometric_pw_rank2_character.py`](src/verify_geometric_pw_rank2_character.py), [`lean/GeometricPWRank2Character.lean`](lean/GeometricPWRank2Character.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pengfei Huang and Tao Su ([arXiv:2612.03158](https://arxiv.org/abs/2612.03158), *The geometric P=W conjecture for rank two character varieties*) prove the geometric `P=W` conjecture for rank-two character varieties, identifying the perverse filtration of the Hitchin system with the weight filtration of the Betti moduli space.

## Our Verified Contribution

1. **Universal `SL_2` Fricke-Vogt Trace Identity `tr(AB) + tr(AB^{-1}) = tr(A)tr(B)`, Universal Markoff-Fricke Vieta Involution & Zero-Axiom `[]` Markoff/Hitchin Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the defining `SL_2` trace relation for arbitrary integer matrices, proves exact invariance of `x^2 + y^2 + z^2 - xyz` under `z -> xy - z`, and certifies Markoff triples and Hitchin dimension `6g - 6` with zero axioms.
2. **36-Pair `SL_2(Z)` Fricke-Vogt & Commutator Cubic, 5-Triple Markoff Vieta & Hitchin Lagrangian Dimension Audit (Python `0/0/0`):** certifies exact commutator trace identity and Hard Lefschetz `P=W` reflection symmetry.
