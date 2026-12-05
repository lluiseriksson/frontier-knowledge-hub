# No Polynomial Bound for Phylogenetic Complexity of Cyclic Groups (hexagon:2612.00436v1, Graham): Constructive Lean 4.36.0 Exponential Exceedance

- **Original Source:** Peter Graham, [hexagon:2612.00436v1](https://hexagonmath.org/2612.00436)
- **Date (UTC):** 2026-12-05T16:38:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a75e295352f421cd`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_phylo_cyclic_exp_lb.py`](src/verify_phylo_cyclic_exp_lb.py), [`lean/PhyloCyclicExpLb.lean`](lean/PhyloCyclicExpLb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Peter Graham ([hexagon:2612.00436v1](https://hexagonmath.org/2612.00436), *No polynomial bound for the phylogenetic complexity of cyclic groups*) refutes Michalek's polynomial-bound conjecture by showing exponential-in-sqrt(N) binomials.

## Our Verified Contribution

1. **Universal Phylogenetic Toric Degree Exceedance Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Exponential-vs-Polynomial Bound Audit (Python `0/0/0`, `a75e295352f421cd`):** exact-Q/integer verification.
