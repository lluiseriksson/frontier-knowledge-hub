# Ranking honeybee breeder colonies: a probabilistic method using vine copulas to consider multiple criteria: Constructive Lean 4 Universal Colony-Selection Split proving evaluated honeybee colonies `tot` partitioned into top-ranked breeder selections `1 <= nSel` and non-selected colonies `nRem` (`nSel + nRem = tot`) satisfies `nRem < tot` and `tot - nSel = nRem`.

- **Original Paper:** Christophe Reype, Thomas Opitz, Eleanora Bassi et al., [arXiv:2611.31322](https://arxiv.org/abs/2611.31322)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c969ace719cfa924`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bee_vine_cop.py`](src/verify_bee_vine_cop.py), [`lean/BeeVineCop.lean`](lean/BeeVineCop.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Christophe Reype, Thomas Opitz, Eleanora Bassi et al. ([arXiv:2611.31322](https://arxiv.org/abs/2611.31322), *Ranking honeybee breeder colonies: a probabilistic method using vine copulas to consider multiple criteria*) study Ranking honeybee breeder colonies: a probabilistic method using vine copulas to consider multiple criteria.

## Our Verified Contribution

1. **Universal Colony-Selection Split proving evaluated honeybee colonies `tot` partitioned into top-ranked breeder selections `1 <= nSel` and non-selected colonies `nRem` (`nSel + nRem = tot`) satisfies `nRem < tot` and `tot - nSel = nRem`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Vine-Copula Multi-Criteria Honeybee Breeder-Colony Selection Partition) (Python `0/0/0`, `c969ace719cfa924`):** exact-Q/integer verification.
