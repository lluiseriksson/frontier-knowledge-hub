# Sweep #469 — The Selfish Models Property: 100% Zero-Axiom Lean 4 Proofs of prop:selfish-models-consequences, prop:disj, RHS Conjunction Closure & Chandra-Merlin Audit (`arXiv:2612.02237`)

- **Date (UTC):** 2026-12-02T22:32:01Z
- **Original author(s):** Hubie Chen ([arXiv:2612.02237](https://arxiv.org/abs/2612.02237))
- **Contribution:** `contributions/2026-12-02_selfish-models-property-zero-axiom-disj-conj-closure-and-cm-lean` (#452)
- **Verification:** Python `0/0/0` (`82e51a386369a03b`), Lean 4.36.0 `4/4` (`4/4` ZERO-AXIOM `[]`!)
- **Key verified results:**
  - **100% ZERO-AXIOM (`[]` on ALL `4/4` theorems!) Lean 4 Formalization:** proves `prop:selfish-models-consequences` (3-way equivalence of witness check, entailment, and finite entailment), `prop:disj` (disjunction closure), RHS conjunction closure for constant-`p` SMP, and a Chandra-Merlin relational homomorphism cert with literally ZERO axioms.
  - **Finite Relational Structure & Homomorphism Audit (`0/0/0`):** verifies exact SMP equivalence across `36` `(CQ, CQ)` pairs (`15` finite models), `75` `(UCQ, EPQ)` pairs (`prop:disj`), and `50` `(UCQ, Conj(CQ))` pairs.
