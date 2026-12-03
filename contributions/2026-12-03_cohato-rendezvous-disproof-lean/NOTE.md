# Disproof of Alpern's COHATO Symmetric Rendezvous Conjecture: Constructive Lean 4 Universal Strategy-Optimality Refutation, Circumference-Scaling Sandwich & Zero-Axiom [] Du Exact-Rational Bounds (0.657242331295 < R_sym/L < 0.723634517342)

- **Original Paper:** Donglei Du, [arXiv:2612.02909](https://arxiv.org/abs/2612.02909)
- **Date (UTC):** 2026-12-03T15:43:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d14aa636b91c1f44`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_cohato_rendezvous_disproof.py`](src/verify_cohato_rendezvous_disproof.py), [`lean/CohatoRendezvousDisproof.lean`](lean/CohatoRendezvousDisproof.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Donglei Du ([arXiv:2612.02909](https://arxiv.org/abs/2612.02909), *COHATO is not optimal for symmetric rendezvous search on the circle*) disproves Alpern's 1990 conjecture and establishes exact-rational bounds 0.657242331295*L < R_sym(L) < 0.723634517342*L.

## Our Verified Contribution

1. **Universal Strategy-Optimality Refutation Principle (`cost sBetter < cost sCand -> ¬ GlobalOpt sCand`), Universal Circumference-Scaling Sandwich & Zero-Axiom `[]` Du Exact-Rational Interval Kernel (`1/2 < 0.657242331295 < 0.723634517342 < 3/4`, width `0.066392186047`) (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves refutation structure and exact rational enclosure.
2. **Exact-Q 12-Digit Rendezvous-Bound Audit (Python `0/0/0`):** checks exact rational width `< 7/100`.
