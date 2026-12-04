# Discovering Functional Clusters in Relational Databases with Probabilistic Compatibility: Constructive Lean 4 Universal Compatibility-Violation Duality proving that when compatible tuple pairs `nComp` plus violations `nViol` equal `nTot` and `nThresh <= nComp`, violations are strictly capped by `nViol <= nTot - nThresh`

- **Original Paper:** Shiyuan Liu, Jianwei Wang, Xuemin Lin, Lu Qin, Wenjie Zhang, Ying Zhang, [arXiv:2612.04857](https://arxiv.org/abs/2612.04857)
- **Date (UTC):** 2026-12-04T18:59:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e3cd2ec369588976`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_func_clust_rdb.py`](src/verify_func_clust_rdb.py), [`lean/FuncClustRdb.lean`](lean/FuncClustRdb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shiyuan Liu, Jianwei Wang, Xuemin Lin, Lu Qin, Wenjie Zhang, Ying Zhang ([arXiv:2612.04857](https://arxiv.org/abs/2612.04857), *Discovering Functional Clusters in Relational Databases with Probabilistic Compatibility*) study Discovering Functional Clusters in Relational Databases with Probabilistic Compatibility.

## Our Verified Contribution

1. **Universal Compatibility-Violation Duality proving that when compatible tuple pairs `nComp` plus violations `nViol` equal `nTot` and `nThresh <= nComp`, violations are strictly capped by `nViol <= nTot - nThresh` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Relational Database Functional-Cluster Compatibility-Threshold Bound) (Python `0/0/0`, `e3cd2ec369588976`):** exact-Q/integer verification.
