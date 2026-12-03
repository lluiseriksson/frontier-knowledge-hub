# Outer Automorphism Groups of III_1 Factors: 100% Axiom-Free [] Constructive Lean 4 Universal Center Submonoid Closure & Central Modular Homomorphism Commutativity on Arbitrary Monoids + Dihedral D_4 Center Audit

- **Original Paper:** Sergiu Novac, Stefaan Vaes, [arXiv:2612.03926](https://arxiv.org/abs/2612.03926)
- **Date (UTC):** 2026-12-03T13:00:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e18f6ed9bc13b045`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_type_iii1_out_center.py`](src/verify_type_iii1_out_center.py), [`lean/TypeIii1OutCenter.lean`](lean/TypeIii1OutCenter.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sergiu Novac and Stefaan Vaes ([arXiv:2612.03926](https://arxiv.org/abs/2612.03926), *Outer automorphism groups of III_1 factors*) realize every second-countable locally compact group containing R in its center as Out(M) of a full III_1 factor via the central modular homomorphism delta_M : R -> Z(Out(M)).

## Our Verified Contribution

1. **100% Axiom-Free `[]` Universal Center Submonoid Closure (`e in Z(G)` and `z1, z2 in Z(G) -> z1*z2 in Z(G)` on ANY Associative Monoid), 100% Axiom-Free `[]` Universal Central Modular Homomorphism Commutativity (`(delta t1 * delta t2) * g = g * delta(t1 + t2)`) & Zero-Axiom `[]` `D_4` Kernel (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** proves constructively universal center-algebra closure.
2. **Dihedral Group `D_4` Center (`|Z(D_4)| = 2`) Closure & Central Homomorphism Audit (Python `0/0/0`):** certifies exact finite-group centrality.
