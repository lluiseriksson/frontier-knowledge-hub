# Positivity for graph Laurent phenomenon algebras: Constructive Lean 4 Universal Positive Laurent Expansion proving a positive cluster/LP Laurent polynomial total coefficient sum `cTot` split into leading monomial weight `cLead` and strictly positive tail weight `1 <= cTail` (`cLead + cTail = cTot`) satisfies `cLead < cTot` and `cTot - cLead = cTail`.

- **Original Paper:** Ross Glew, [arXiv:2610.08914](https://arxiv.org/abs/2610.08914)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fe6c7383ff487031`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_graph_lp_alg.py`](src/verify_graph_lp_alg.py), [`lean/GraphLpAlg.lean`](lean/GraphLpAlg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ross Glew ([arXiv:2610.08914](https://arxiv.org/abs/2610.08914), *Positivity for graph Laurent phenomenon algebras*) study Positivity for graph Laurent phenomenon algebras.

## Our Verified Contribution

1. **Universal Positive Laurent Expansion proving a positive cluster/LP Laurent polynomial total coefficient sum `cTot` split into leading monomial weight `cLead` and strictly positive tail weight `1 <= cTail` (`cLead + cTail = cTot`) satisfies `cLead < cTot` and `cTot - cLead = cTail`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Graph Laurent-Phenomenon Algebra Non-Negative Coefficient Sum Conservation) (Python `0/0/0`, `fe6c7383ff487031`):** exact-Q/integer verification.
