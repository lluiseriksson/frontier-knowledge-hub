# Revisiting Autoregressive GCNs for Vehicle Routing Problems: Constructive Lean 4 Universal VRP route-edge additivity proving serving `n` customer stops across `k >= 1` depot-anchored routes uses exactly `n + k` directed tour edges, strictly exceeding single-tour length `n + 1` whenever `k >= 2`

- **Original Paper:** Zhipeng Zhong, Junquan Huang, Yu Huang, Boyuan Zheng, Jungang Li, Zihao Dongfang, [arXiv:2612.02972](https://arxiv.org/abs/2612.02972)
- **Date (UTC):** 2026-12-04T02:34:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3ae2d7ef6c94b576`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ar_gcn_vrp_tour_len.py`](src/verify_ar_gcn_vrp_tour_len.py), [`lean/ArGcnVrpTourLen.lean`](lean/ArGcnVrpTourLen.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhipeng Zhong, Junquan Huang, Yu Huang, Boyuan Zheng, Jungang Li, Zihao Dongfang ([arXiv:2612.02972](https://arxiv.org/abs/2612.02972), *Revisiting Autoregressive GCNs for Vehicle Routing Problems*) study Revisiting Autoregressive GCNs for Vehicle Routing Problems.

## Our Verified Contribution

1. **Universal VRP route-edge additivity proving serving `n` customer stops across `k >= 1` depot-anchored routes uses exactly `n + k` directed tour edges, strictly exceeding single-tour length `n + 1` whenever `k >= 2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Autoregressive-GCN Vehicle Routing Multi-Route Edge-Count Conservation) (Python `0/0/0`, `3ae2d7ef6c94b576`):** exact-Q/integer verification.
