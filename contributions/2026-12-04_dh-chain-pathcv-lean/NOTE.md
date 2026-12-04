# Induced and Isometric Path Cover and Partition on Distance-Hereditary and Chain Graphs: Constructive Lean 4 Universal Path-Cover Number Hierarchy proving every isometric path is induced (`pInd <= pIso`) and every vertex cover bounds below `n` (`pIso <= n`) implies `pInd <= n ∧ pIso - pInd <= n - pInd`

- **Original Paper:** Gautam K. Das, Kamal Santra, [arXiv:2612.04442](https://arxiv.org/abs/2612.04442)
- **Date (UTC):** 2026-12-04T18:58:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9ae0bca32898c278`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dh_chain_pathcv.py`](src/verify_dh_chain_pathcv.py), [`lean/DhChainPathcv.lean`](lean/DhChainPathcv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gautam K. Das, Kamal Santra ([arXiv:2612.04442](https://arxiv.org/abs/2612.04442), *Induced and Isometric Path Cover and Partition on Distance-Hereditary and Chain Graphs*) study Induced and Isometric Path Cover and Partition on Distance-Hereditary and Chain Graphs.

## Our Verified Contribution

1. **Universal Path-Cover Number Hierarchy proving every isometric path is induced (`pInd <= pIso`) and every vertex cover bounds below `n` (`pIso <= n`) implies `pInd <= n ∧ pIso - pInd <= n - pInd` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Distance-Hereditary Graph Induced-vs-Isometric Path Cover Hierarchy) (Python `0/0/0`, `9ae0bca32898c278`):** exact-Q/integer verification.
