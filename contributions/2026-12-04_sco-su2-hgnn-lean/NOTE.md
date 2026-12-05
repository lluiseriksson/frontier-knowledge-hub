# SCO-Hyper-Meta-Double-GroupNN: A Double-Group SU(2) Hyper-/Meta-Graph Neural Network for Cooperative Spin-Crossover Potential Energy Surfaces: Constructive Lean 4 Universal Spin-Crossover Balance proving total transition-metal spin-crossover centers `nTot` partitioned into high-spin centers `1 <= nHs` and low-spin centers `nLs` (`nHs + nLs = nTot`) satisfies `nLs < nTot` and `nTot - nHs = nLs`.

- **Original Paper:** Rong Fu, Tianhao Su, Shunbo Hu et al., [arXiv:2611.34547](https://arxiv.org/abs/2611.34547)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e30168a56a07a827`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sco_su2_hgnn.py`](src/verify_sco_su2_hgnn.py), [`lean/ScoSu2Hgnn.lean`](lean/ScoSu2Hgnn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rong Fu, Tianhao Su, Shunbo Hu et al. ([arXiv:2611.34547](https://arxiv.org/abs/2611.34547), *SCO-Hyper-Meta-Double-GroupNN: A Double-Group SU(2) Hyper-/Meta-Graph Neural Network for Cooperative Spin-Crossover Potential Energy Surfaces*) study SCO-Hyper-Meta-Double-GroupNN: A Double-Group SU(2) Hyper-/Meta-Graph Neural Network for Cooperative Spin-Crossover Potential Energy Surfaces.

## Our Verified Contribution

1. **Universal Spin-Crossover Balance proving total transition-metal spin-crossover centers `nTot` partitioned into high-spin centers `1 <= nHs` and low-spin centers `nLs` (`nHs + nLs = nTot`) satisfies `nLs < nTot` and `nTot - nHs = nLs`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Cooperative Spin-Crossover High-Spin vs Low-Spin Site-Fraction Conservation) (Python `0/0/0`, `e30168a56a07a827`):** exact-Q/integer verification.
