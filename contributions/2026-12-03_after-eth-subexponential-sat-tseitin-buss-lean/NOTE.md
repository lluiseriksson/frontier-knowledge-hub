# After ETH — Foundations of Subexponential Parameterized Algorithms: Constructive Lean 4 Universal Subexponential Dominance, Tseitin 4-CNF->3-CNF Equisatisfiability & Zero-Axiom [] Buss Star Kernel

- **Original Paper:** Madhumita Kundu, Fahad Panolan, Saket Saurabh, Jie Xue, Meirav Zehavi, [arXiv:2612.03668](https://arxiv.org/abs/2612.03668)
- **Date (UTC):** 2026-12-03T09:22:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3bb9e2e3f4f28b82`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_after_eth_subexponential_sat.py`](src/verify_after_eth_subexponential_sat.py), [`lean/AfterETHSubexponentialSAT.lean`](lean/AfterETHSubexponentialSAT.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Madhumita Kundu, Fahad Panolan, Saket Saurabh, Jie Xue, and Meirav Zehavi ([arXiv:2612.03668](https://arxiv.org/abs/2612.03668), *After ETH: Foundations of Subexponential Parameterized Algorithms*) develop structural foundations and lower-bound frameworks for subexponential parameterized complexity beyond the Exponential Time Hypothesis.

## Our Verified Contribution

1. **Universal Subexponential-vs-Exponential Exponent Separation `C*D*m < m^2`, Universal Tseitin 4-CNF->3-CNF Equisatisfiability & Zero-Axiom `[]` Buss High-Degree Vertex-Cover Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively strict exponent dominance for `m > C*D`, proves exact 4-clause Tseitin splitting equisatisfiability over all Boolean assignments, and exhaustively certifies over all `32` subsets of `K_{1,4}` that every vertex cover of size `<= 3` contains the center with zero axioms.
2. **Subexponential Threshold, 16-Assignment Tseitin Width-Reduction & 32-Subset Buss Kernelization Audit (Python `0/0/0`):** certifies exact literal conservation `3*(w-2) = w + 2*(w-3)` and exact count of `11` valid covers of size `<= 3`.
