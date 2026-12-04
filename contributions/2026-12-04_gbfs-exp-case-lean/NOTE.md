# Expected-Case Behavior of Greedy Best First Search: Constructive Lean 4 Universal GBFS Plateau-Overhead Conservation proving optimal solution depth `dOpt` plus plateau exploration `nPlat` equals total expansions `nExp` (`dOpt <= nExp ∧ nExp - dOpt = nPlat`)

- **Original Paper:** Masataro Asai, [arXiv:2612.04456](https://arxiv.org/abs/2612.04456)
- **Date (UTC):** 2026-12-04T18:58:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0aafd1219d212e0f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gbfs_exp_case.py`](src/verify_gbfs_exp_case.py), [`lean/GbfsExpCase.lean`](lean/GbfsExpCase.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Masataro Asai ([arXiv:2612.04456](https://arxiv.org/abs/2612.04456), *Expected-Case Behavior of Greedy Best First Search*) study Expected-Case Behavior of Greedy Best First Search.

## Our Verified Contribution

1. **Universal GBFS Plateau-Overhead Conservation proving optimal solution depth `dOpt` plus plateau exploration `nPlat` equals total expansions `nExp` (`dOpt <= nExp ∧ nExp - dOpt = nPlat`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Greedy Best-First Search Node-Expansion Lower Bound) (Python `0/0/0`, `0aafd1219d212e0f`):** exact-Q/integer verification.
