# Stochastic order symbols form a ring that Lean verifies: Constructive Lean 4 ALL 3/3 Zero-Axiom [] Universal Ideal-Absorption Ring Laws (O_p * o_p = o_p) & Quotient-Projection Homomorphism

- **Original Paper:** Carlos Garcia Meixide, [arXiv:2612.00203](https://arxiv.org/abs/2612.00203)
- **Date (UTC):** 2026-12-03T17:03:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3034b1c12236e0d9`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**)
- **Files:** [`src/verify_stoch_order_ring.py`](src/verify_stoch_order_ring.py), [`lean/StochOrderRing.lean`](lean/StochOrderRing.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Carlos Garcia Meixide ([arXiv:2612.00203](https://arxiv.org/abs/2612.00203), *Stochastic order symbols form a ring that Lean verifies*) show stochastic order symbols O_p(1) and o_p(1) form a commutative ring with o_p(1) as an ideal, formalizing asymptotic calculus in Lean.

## Our Verified Contribution

1. **ALL 3/3 Zero-Axiom [] Universal Ideal-Absorption Ring Laws (O_p * o_p = o_p) & Quotient-Projection Homomorphism (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Stochastic-Order Ring/Ideal Cayley Table Audit (Python `0/0/0`, `3034b1c12236e0d9`):** exact-Q/integer verification.
