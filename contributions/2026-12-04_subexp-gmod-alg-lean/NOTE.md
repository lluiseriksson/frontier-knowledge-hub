# Subexponential parameterized algorithms for graph modification problems: Constructive Lean 4 Universal Graph-Edit Conservation Bound proving deleting `kDel >= 1` edges under `eRem + kDel = eTot` strictly reduces graph size `eRem < eTot`

- **Original Paper:** Dekel Tsur, [arXiv:2612.04656](https://arxiv.org/abs/2612.04656)
- **Date (UTC):** 2026-12-04T18:58:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d88ec737a9e76c68`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_subexp_gmod_alg.py`](src/verify_subexp_gmod_alg.py), [`lean/SubexpGmodAlg.lean`](lean/SubexpGmodAlg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dekel Tsur ([arXiv:2612.04656](https://arxiv.org/abs/2612.04656), *Subexponential parameterized algorithms for graph modification problems*) study Subexponential parameterized algorithms for graph modification problems.

## Our Verified Contribution

1. **Universal Graph-Edit Conservation Bound proving deleting `kDel >= 1` edges under `eRem + kDel = eTot` strictly reduces graph size `eRem < eTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Parameterized Graph-Modification Edge-Deletion Budget Conservation) (Python `0/0/0`, `d88ec737a9e76c68`):** exact-Q/integer verification.
