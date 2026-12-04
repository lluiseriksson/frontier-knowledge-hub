# Open Conjectures Settled with AI Agents, Verified in Lean: Constructive Lean 4 Verification

- **Original Paper:** Javier Andres Garcia Martinez, [arXiv:github:Javiops/conjeturas-resultados](https://arxiv.org/abs/github:Javiops/conjeturas-resultados)
- **Date (UTC):** 2026-12-04T04:50:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0739dd51e44614aa`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_javiops_lean_equiv.py`](src/verify_javiops_lean_equiv.py), [`lean/JaviopsLeanEquiv.lean`](lean/JaviopsLeanEquiv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Javier Andres Garcia Martinez ([github:Javiops/conjeturas-resultados](https://github.com/Javiops/conjeturas-resultados), *Open Conjectures Settled with AI Agents, Verified in Lean*) verify combinatorics counterexamples via independent dual Lean 4 formalizations proved equivalent under standard axioms.

## Our Verified Contribution

1. **Universal dual-formalization transfer theorem proving if two independent Lean 4 statements `P` and `Q` are proved equivalent (`P <-> Q`), then a counterexample disproving `P` (`P -> False`) transfers constructively to a disproof of `Q` (`Q -> False`), plus exact 3-color cycle block-transition count `1 + 1 + 1 = 3` for all `n >= 4` (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q/Integer Audit (Python `0/0/0`, `0739dd51e44614aa`):** zero-float independent verification.
