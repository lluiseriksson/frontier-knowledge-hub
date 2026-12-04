# TurnBench (v1) Can Be Solved Without Predicting Turn-Taking: Lessons for Turn-Taking Benchmarks: Constructive Lean 4 Universal Shortcut-Contamination Reduction proving any positive count `1 <= nShort <= nTot` of shortcut-solvable items strictly shrinks genuine turn-taking coverage `nTot - nShort < nTot` with exact partition `(nTot - nShort) + nShort = nTot`

- **Original Paper:** Gabriel Skantze, [arXiv:2612.05869](https://arxiv.org/abs/2612.05869)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`db18b08d84198fcd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_turnbench_short.py`](src/verify_turnbench_short.py), [`lean/TurnbenchShort.lean`](lean/TurnbenchShort.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gabriel Skantze ([arXiv:2612.05869](https://arxiv.org/abs/2612.05869), *TurnBench (v1) Can Be Solved Without Predicting Turn-Taking: Lessons for Turn-Taking Benchmarks*) study TurnBench (v1) Can Be Solved Without Predicting Turn-Taking: Lessons for Turn-Taking Benchmarks.

## Our Verified Contribution

1. **Universal Shortcut-Contamination Reduction proving any positive count `1 <= nShort <= nTot` of shortcut-solvable items strictly shrinks genuine turn-taking coverage `nTot - nShort < nTot` with exact partition `(nTot - nShort) + nShort = nTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TurnBench v1 Shortcut-Contamination Effective-Evaluation Partition) (Python `0/0/0`, `db18b08d84198fcd`):** exact-Q/integer verification.
