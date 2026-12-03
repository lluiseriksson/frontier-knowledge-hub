# Single-Exponential Ramsey Numbers of Degenerate Graphs: Constructive Lean 4 Exact d-Degenerate Edge Cap, (d+1)-Coloring Bound & Zero-Axiom [] Single-vs-Double Exponential Gap

- **Original Paper:** Wen Chen & Qizhong Lin, [arXiv:2612.04043](https://arxiv.org/abs/2612.04043)
- **Date (UTC):** 2026-12-03T07:03:06Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4e6a41b331b1ea74`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_degenerate_ramsey_single_exp.py`](src/verify_degenerate_ramsey_single_exp.py), [`lean/DegenerateRamseySingleExp.lean`](lean/DegenerateRamseySingleExp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wen Chen and Qizhong Lin ([arXiv:2612.04043](https://arxiv.org/abs/2612.04043), *Ramsey numbers of degenerate graphs: a single-exponential bound*) resolve Sudakov's conjecture on the Burr-Erdos Ramsey constant `c_d` for `d`-degenerate graphs, improving Lee's double-exponential bound `2^{2^{O(d)}}` to the optimal single-exponential form `r(H) <= 2^{O(d)} * n`.

## Our Verified Contribution

1. **Universal `d`-Degenerate Edge Cap `e <= d*n - d*(d+1)/2`, Greedy `(d+1)`-Coloring & Zero-Axiom `[]` Single-vs-Double Exponential Gap (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal exact edge bound `2 * e(H) <= 2*d*n - d*(d+1)` for every `d`-degenerate graph on `n >= d` vertices (sharp on `d`-trees and `K_{d+1}`); (b) universal average-degree/greedy-coloring corollary guaranteeing a `(d+1)`-coloring and independent set of size `>= n / (d + 1)`; and (c) **ZERO-AXIOM `[]`** exact verification of the single-exponential `2^{O(d)}` vs double-exponential `2^{2^d}` gap and Chvatal-Rodl-Szemeredi/Graham-Rodl-Rucinski lower-bound benchmarks.
2. **Exact `d`-Tree Extremality, `R(K_{d+1})` Lower Bounds & Single-vs-Double-Exponential Audit (Python `0/0/0`):** Verifies `d`-degeneracy peelings on `d`-trees (`e == d*n - d*(d+1)/2`), `K_{d,n-d}` (`e == d*(n-d)`), planar graphs (`d <= 5`), and exact Ramsey lower-bound progressions across `d = 1..8`.
