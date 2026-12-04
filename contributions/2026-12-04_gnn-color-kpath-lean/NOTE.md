# Can Graph Neural Networks Learn Colorful $k$-Path?: Constructive Lean 4 Universal Color-Coding Receptive-Field Bound proving that detecting a `k`-vertex colorful path (`k >= 1`) requires at least `k - 1` message-passing hops; any deeper GNN `k - 1 <= L` covers all `k' <= k` sub-paths `k' - 1 <= L`

- **Original Paper:** Xingzhi Dai, Yaqiao Li, Bingkai Lin, Yuekai Zhai, [arXiv:2612.05095](https://arxiv.org/abs/2612.05095)
- **Date (UTC):** 2026-12-04T19:00:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3f66c4dbcea08ffd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gnn_color_kpath.py`](src/verify_gnn_color_kpath.py), [`lean/GnnColorKpath.lean`](lean/GnnColorKpath.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xingzhi Dai, Yaqiao Li, Bingkai Lin, Yuekai Zhai ([arXiv:2612.05095](https://arxiv.org/abs/2612.05095), *Can Graph Neural Networks Learn Colorful $k$-Path?*) study Can Graph Neural Networks Learn Colorful $k$-Path?.

## Our Verified Contribution

1. **Universal Color-Coding Receptive-Field Bound proving that detecting a `k`-vertex colorful path (`k >= 1`) requires at least `k - 1` message-passing hops; any deeper GNN `k - 1 <= L` covers all `k' <= k` sub-paths `k' - 1 <= L` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GNN Colorful k-Path Message-Passing Depth Lower-Bound Monotonicity) (Python `0/0/0`, `3f66c4dbcea08ffd`):** exact-Q/integer verification.
