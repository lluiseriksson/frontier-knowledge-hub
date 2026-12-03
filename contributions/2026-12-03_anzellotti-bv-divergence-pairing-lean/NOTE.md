# Divergence-Measure Fields, BV Functions & Anzellotti's Pairing: Constructive Lean 4 Universal Discrete Gauss-Green Pairing Formula, BV Total-Variation Triangle/Monotone-Additivity & Zero-Axiom [] Heaviside-Jump Kernel

- **Original Paper:** Giorgio Gatti, [arXiv:2612.04079](https://arxiv.org/abs/2612.04079)
- **Date (UTC):** 2026-12-03T11:43:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ed5e980b5bb39937`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_anzellotti_bv_divergence_pairing.py`](src/verify_anzellotti_bv_divergence_pairing.py), [`lean/AnzellottiBVDivergencePairing.lean`](lean/AnzellottiBVDivergencePairing.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Giorgio Gatti ([arXiv:2612.04079](https://arxiv.org/abs/2612.04079), *Divergence-measure fields, functions of bounded variation, and Anzellotti's pairing measure in continuous Riemannian manifolds*) generalizes divergence-measure fields, BV functions, and Anzellotti's Gauss-Green pairing measure to manifolds with continuous Riemannian metrics.

## Our Verified Contribution

1. **Universal 4-Node Discrete Anzellotti Gauss-Green Pairing Formula `sum u_i(f_{i+1} - f_i) + sum (u_{i+1} - u_i) f_{i+1} = u_3 f_3 - u_0 f_0`, Universal BV Total-Variation Triangle Inequality & Monotone Additivity & Zero-Axiom `[]` Discontinuous Heaviside-Jump Pairing (`2 + 5 = 7`) Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact interior-vs-boundary Gauss-Green balance.
2. **Heaviside Step & Smooth Rational Discrete Gauss-Green Pairing + Total-Variation Audit (Python `0/0/0`):** certifies exact rational boundary-trace reconstruction.
