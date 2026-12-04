# Feasibility-Aware Hybrid Quantum Optimization for Engineering Coverage Problems: A Unified Set Covering and Dominating Set Framework: Constructive Lean 4 Universal dominating-set cardinality conservation proving selecting a feasible dominating set `nDom <= nV` partitions graph vertices exactly (`nDom + (nV - nDom) = nV`)

- **Original Paper:** M. F. de Andrade, A. K. F. Iwakami, F. S. Luiz, M. C. de Oliveira, S. S. V. Vianna, [arXiv:2612.00353](https://arxiv.org/abs/2612.00353)
- **Date (UTC):** 2026-12-04T07:17:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c6a8a78576ca3bb7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qopt_set_dom_cov.py`](src/verify_qopt_set_dom_cov.py), [`lean/QoptSetDomCov.lean`](lean/QoptSetDomCov.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

M. F. de Andrade, A. K. F. Iwakami, F. S. Luiz, M. C. de Oliveira, S. S. V. Vianna ([arXiv:2612.00353](https://arxiv.org/abs/2612.00353), *Feasibility-Aware Hybrid Quantum Optimization for Engineering Coverage Problems: A Unified Set Covering and Dominating Set Framework*) study Feasibility-Aware Hybrid Quantum Optimization for Engineering Coverage Problems: A Unified Set Covering and Dominating Set Framework.

## Our Verified Contribution

1. **Universal dominating-set cardinality conservation proving selecting a feasible dominating set `nDom <= nV` partitions graph vertices exactly (`nDom + (nV - nDom) = nV`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hybrid Quantum Dominating-Set Vertex-Cover Partition Identity) (Python `0/0/0`, `c6a8a78576ca3bb7`):** exact-Q/integer verification.
