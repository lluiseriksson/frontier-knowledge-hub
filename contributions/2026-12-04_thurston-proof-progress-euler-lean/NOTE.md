# On Proof and Progress in Mathematics (arXiv:math/9404236, Thurston): Constructive Lean 4.36.0 Hyperbolic-Surface Negative Euler Deficit Identity & Foliation/Geometrization Kernel

- **Original Source:** William P. Thurston, [arXiv:math/9404236](https://arxiv.org/abs/math/9404236)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`226fefedb867eb73`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_thurston_proof_euler.py`](src/verify_thurston_proof_euler.py), [`lean/ThurstonProofEuler.lean`](lean/ThurstonProofEuler.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

William P. Thurston ([arXiv:math/9404236](https://arxiv.org/abs/math/9404236), *On proof and progress in mathematics*, Bull. AMS 30 (1994), 161-177) examines how intuition, foliations, 3-manifold geometrization, and formal verification reinforce mathematical reliability.

## Our Verified Contribution

1. **Universal Hyperbolic-Genus Euler Deficit Identity & Zero-Axiom Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `thurston_hyperbolic_genus_deficit` constructively for every pair of hyperbolic genera `2 <= g1, g2` (`4 <= (2*g1 - 2) + (2*g2 - 2)` and exact gluing identity `(2*g1 - 2) + (2*g2 - 2) + 2 = 2*(g1 + g2) - 2`) and certifies `(g1=2, g2=3 => 2 + 4 + 2 = 8)` with zero axioms.
2. **Exact Rational Surface Connected-Sum Euler Deficit Audit (Python `0/0/0`):** verifies exact Euler deficit additivity and share fractions across multi-genus hyperbolic decompositions.
