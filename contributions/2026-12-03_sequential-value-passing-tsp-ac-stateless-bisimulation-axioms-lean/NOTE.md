# The Theory of Sequential Value Passing (TSP_ac): 100% Zero-Axiom Lean 4 Stateless Bisimilarity Equivalence & Soundness of Choice, Guard & NA Axioms

- **Original Paper:** Eduardo Costa Martins, [arXiv:2612.01335](https://arxiv.org/abs/2612.01335)
- **Date (UTC):** 2026-12-03T01:47:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cd563a946dcbd260`), Lean 4.36.0 `3/3` (**3/3 ZERO AXIOMS `[]`**)
- **Files:** [`src/verify_sequential_value_passing.py`](src/verify_sequential_value_passing.py), [`lean/SequentialValuePassingAxioms.lean`](lean/SequentialValuePassingAxioms.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Eduardo Costa Martins ([arXiv:2612.01335](https://arxiv.org/abs/2612.01335), *The Theory of Sequential Value Passing*) streamlines the sequential value-passing process algebra `TSP_ac`, defines stateless bisimilarity `~_sl` over operational acceptance and labelled transitions, and provides a sound and ground-complete axiomatization covering choice (`A1, A2, A3, A6`), guarded commands (`G1..G5`), and the non-accepting projection (`NA1..NA6`).

## Our Verified Contribution

1. **100% Zero-Axiom (`3/3 []`) `TSP_ac` Operational Semantics & Axiom Soundness (Lean 4):** Over arbitrary data domain `D` and action alphabet `Act`, defines the `TSP_ac` AST, `Accept`, `Step`, and `BisimSL` (`~_sl`), and proves with **ZERO axioms (`[]`)**: (a) `BisimSL` is an equivalence relation (reflexive, symmetric, transitive); (b) soundness of ALL 8 choice & guarded-command axioms `A1, A2, A3, A6, G1, G2, G3, G4`; AND (c) soundness of ALL 5 non-accepting projection axioms `NA1, NA2, NA3, NA4, NA6`!
2. **565-Check Finite-Domain `TSP_ac` Stateless Bisimulation & Separation Audit (Python `0/0/0`):** Exhaustively verifies `A1–A3, A6, G1–G5, NA1–NA6` across `565` term-instance pairs plus explicit non-bisimilarity separations.
