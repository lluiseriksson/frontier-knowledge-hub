# Topological Origins of the Entanglement Length in Linear Polymers: Constructive Lean 4 Universal polymer contour division proving chain length `N = k * nE + r` with unentangled end-tail `r < nE` uniquely determines entanglement count `N / nE = k` and tail remainder `N % nE = r`

- **Original Paper:** Kasturi Barkataki, Yunqi Li, Benjamin Aspinall, Eleni Panagiotou, [arXiv:2612.00051](https://arxiv.org/abs/2612.00051)
- **Date (UTC):** 2026-12-04T07:17:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`680a346ca5fd189c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_polymer_ent_len.py`](src/verify_polymer_ent_len.py), [`lean/PolymerEntLen.lean`](lean/PolymerEntLen.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kasturi Barkataki, Yunqi Li, Benjamin Aspinall, Eleni Panagiotou ([arXiv:2612.00051](https://arxiv.org/abs/2612.00051), *Topological Origins of the Entanglement Length in Linear Polymers*) study Topological Origins of the Entanglement Length in Linear Polymers.

## Our Verified Contribution

1. **Universal polymer contour division proving chain length `N = k * nE + r` with unentangled end-tail `r < nE` uniquely determines entanglement count `N / nE = k` and tail remainder `N % nE = r` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Linear-Polymer Entanglement-Length Exact Strand Decomposition) (Python `0/0/0`, `680a346ca5fd189c`):** exact-Q/integer verification.
