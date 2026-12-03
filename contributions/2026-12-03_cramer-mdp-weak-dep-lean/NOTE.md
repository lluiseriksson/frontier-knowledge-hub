# Optimal Cramér-Type Moderate Deviations & Weak Dependence: Constructive Lean 4 Universal Finite-Moment Decay Threshold Monotonicity 1/2 + 1/(2p), Coupling-Order Admissibility (p >= 4 -> 2 <= p - 2) & Zero-Axiom [] Kernel

- **Original Paper:** Moritz Jirak, [arXiv:2612.02925](https://arxiv.org/abs/2612.02925)
- **Date (UTC):** 2026-12-03T15:43:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a44a0ddeff511478`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_cramer_mdp_weak_dep.py`](src/verify_cramer_mdp_weak_dep.py), [`lean/CramerMdpWeakDep.lean`](lean/CramerMdpWeakDep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Moritz Jirak ([arXiv:2612.02925](https://arxiv.org/abs/2612.02925), *Optimal Cramér-type moderate deviation principles, optimal transport and weak dependence*) establishes sharp weak-dependence decay thresholds alpha > 1/2 + 1/(2p) under finite p-moments and uniformly bounded Gaussian coupling costs for 2 <= q <= p - 2 (p >= 4).

## Our Verified Contribution

1. **Universal Finite-Moment Decay-Threshold Monotonicity (`0 < p1 < p2 -> (p2+1)*(2*p1) < (p1+1)*(2*p2)`), Universal Coupling-Order Admissibility (`p >= 4 -> 2 <= p - 2`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies exact strict descent toward `1/2`.
2. **Exact-Q 5-Moment Decay & Coupling Audit (`p = 4..20`, Python `0/0/0`):** verifies `5/8 > ... > 21/40 > 1/2`.
