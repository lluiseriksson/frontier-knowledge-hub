# Preradical-Induced Structures in Extriangulated Categories: 100% Zero-Axiom Lean 4 Complete Preradical Lattice, Full Invariance & Idempotent-Join / Radical-Meet Duality

- **Original Paper:** Frank Murphy-Hernandez & Fernando Cornejo-Montano, [arXiv:2612.00513](https://arxiv.org/abs/2612.00513)
- **Date (UTC):** 2026-12-03T01:47:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`575e6c447fb84b0a`), Lean 4.36.0 `2/2` (**2/2 ZERO AXIOMS `[]`**)
- **Files:** [`src/verify_preradical_lattice.py`](src/verify_preradical_lattice.py), [`lean/PreradicalLatticeStructures.lean`](lean/PreradicalLatticeStructures.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Frank Murphy-Hernandez and Fernando Cornejo-Montano ([arXiv:2612.00513](https://arxiv.org/abs/2612.00513), *Preradical-Induced Structures in Extriangulated Categories*) develop the order-theoretic correspondence between preradicals (`def:prerad`), fully invariant submodules (`def:fully-invariant`), idempotent preradicals and radicals (`def:idempotent-radical`), and extriangulated sub-bifunctors.

## Our Verified Contribution

1. **100% Zero-Axiom (`2/2 []`) Preradical Complete-Lattice & Idempotent/Radical Duality Formalization (Lean 4):** Over ANY module category `ModCat Obj` and ANY complete subobject poset `CompPoset α`, proves with **ZERO axioms (`[]`)**: (a) every preradical `σ` produces a fully invariant subobject `σ(M)` at every `M`; (b) preradicals are closed under arbitrary pointwise meets `⋀_i σ_i` AND arbitrary pointwise joins `⋁_i σ_i`; AND (c) exact duality: arbitrary joins of idempotent deflating operators are idempotent, and arbitrary meets of radical closure operators are radical!
2. **Complete `Z/nZ`-Mod Preradical Lattice Enumeration (`n in {4, 6, 8, 9, 12}`, Python `0/0/0`):** Enumerates all `28` exact preradicals across 5 rings (`Z/4Z:4, Z/6Z:4, Z/8Z:8, Z/9Z:4, Z/12Z:8`), verifying meet/join closure, idempotent join-closure, and radical meet-closure.
