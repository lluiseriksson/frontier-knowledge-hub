# The Selfish Models Property: 100% Zero-Axiom Lean 4 Proofs of prop:selfish-models-consequences, prop:disj, RHS Conjunction Closure & Chandra-Merlin Audit

- **Original Paper:** Hubie Chen, [arXiv:2612.02237](https://arxiv.org/abs/2612.02237)
- **Date (UTC):** 2026-12-02T22:32:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`82e51a386369a03b`), Lean 4.36.0 `4/4` (`4/4` ZERO-AXIOM `[]`!)
- **Files:** [`src/verify_selfish_models_property.py`](src/verify_selfish_models_property.py), [`lean/SelfishModelsProperty.lean`](lean/SelfishModelsProperty.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hubie Chen ([arXiv:2612.02237](https://arxiv.org/abs/2612.02237), *The Selfish Models Property: Bounding the Complexity of Query Containment and Entailment Problems*) introduces Definition `def:smp` (the selfish models property for a pair of logics `(Phi, Psi)` witnessed by `(s, p)`), proves Proposition `prop:selfish-models-consequences` (entailment and finite entailment coincide and reduce to checking `B |= psi` on `s(phi, p(psi))`), and proves Proposition `prop:disj` (closure of SMP under finite disjunction `(Disj(Phi), Psi)`).

## Our Verified Contribution

1. **100% ZERO-AXIOM (`[]`) Formalization of SMP Meta-Theory (Lean 4):** Proves ALL FOUR headline theorems with ZERO axioms whatsoever (`[]` — not even `propext` or `Quot.sound`!): (i) `prop:selfish-models-consequences` 3-way equivalence (selfish witness check <-> entailment <-> finite entailment), (ii) `prop:disj` finite disjunction closure via `sDisj`, (iii) our RHS conjunction closure extension for constant-`p` SMP (covering `(CQ, EPQ)` and `(UCQ, EPQ)`), and (iv) a zero-axiom Chandra-Merlin (`thm:chandra-merlin`) relational homomorphism certificate.
2. **Exact Finite Relational Structure Audit (Python `0/0/0`):** Verifies `(CQ, CQ)` SMP across all `36` query pairs (`20` entailments) against `15` finite relational models, `75` `(UCQ, EPQ)` pairs (`prop:disj`), and `50` `(UCQ, Conj(CQ))` pairs.
