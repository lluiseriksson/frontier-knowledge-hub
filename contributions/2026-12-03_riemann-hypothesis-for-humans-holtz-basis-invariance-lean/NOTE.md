# The Riemann Hypothesis for Humans (Basis-Invariant Column-Space Estimate & j^4 Inert-Prime Sampling): Constructive Lean 4 Universal Gram Change-of-Basis Invariance & Zero-Axiom [] Character-Orthogonality Kernel

- **Original Paper:** Olga Holtz, [arXiv:2612.03144](https://arxiv.org/abs/2612.03144)
- **Date (UTC):** 2026-12-03T08:16:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ad7810eff8db803c`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_riemann_hypothesis_for_humans_holtz.py`](src/verify_riemann_hypothesis_for_humans_holtz.py), [`lean/RiemannHypothesisForHumansHoltz.lean`](lean/RiemannHypothesisForHumansHoltz.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Olga Holtz ([arXiv:2612.03144](https://arxiv.org/abs/2612.03144), *The Riemann Hypothesis for humans*, following Alpoge/Claude, Sernau, and Rubinstein) presents a short derivation of RH from a one-sided weighted inert-prime average at `j^4` via Mellin pole preservation, quadratic large sieve, and a basis-invariant column-space reformulation of the remaining iterated theta-lift estimate.

## Our Verified Contribution

1. **Universal `2x2` Gram Change-of-Basis Invariance `v^T G v = w^T (P^T G P) w`, Universal Fourth-Power Strip Scaling & Zero-Axiom `[]` Character-Orthogonality / Inert-Prime Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that symmetric bilinear/Gram forms are identically invariant under arbitrary linear basis changes `v = P w` (formalizing Holtz's basis-invariant column-space estimate), proves `j^4 >= 0` and `Re(s) > 1/2 => Re(4s) > 2`, and kernel-certifies quadratic Dirichlet character orthogonality (`q <= 19`) plus exact inert/split prime separation for `D=1`.
2. **Exact `SL_2(Z)` Basis-Invariance, 5-Discriminant Inert-Prime & Fourth-Power Residue Index Audit (Python `0/0/0`):** confirms 49/49 unimodular Gram invariance, 100% Legendre-vs-irreducibility match for `D in {1,2,3,7,11}` up to `p=150`, and exact `j^4` residue-subgroup index.
