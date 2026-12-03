# Almost Affinely Disjoint (AAD) Subspace Families: Constructive Lean 4 Partial-Spread Packing Bound, Grassmann 2k Threshold & Conic-Arc 3x3 Vandermonde Non-Coplanarity

- **Original Paper:** Talha Arikan, Kamil Otal & Ferruh Ozbudak, [arXiv:2612.03583](https://arxiv.org/abs/2612.03583)
- **Date (UTC):** 2026-12-03T04:38:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bcb1b52d3139b9dd`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_almost_affinely_disjoint.py`](src/verify_almost_affinely_disjoint.py), [`lean/AlmostAffinelyDisjoint.lean`](lean/AlmostAffinelyDisjoint.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Talha Arikan, Kamil Otal, and Ferruh Ozbudak ([arXiv:2612.03583](https://arxiv.org/abs/2612.03583), *A complete solution to a conjecture on almost affinely disjoint and almost sparse families*) prove the Liu-Polyanskii-Vorobyev-Wachter-Zeh conjecture by constructing AAD families of `k`-subspaces in `F_q^n` of size `q^{n - 2k}` (`n > 2k`) with `q`-independent parameter `L` via polynomial multiplication, plus larger arc-based families at `n = 2k + 1`.

## Our Verified Contribution

1. **Partial-Spread Packing Bound, Grassmann `2k` Threshold & Conic-Arc Vandermonde Factorization (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) exact partial-spread packing bound `q^{n - 2*k} * (q^k - 1) < q^n - 1` for ALL `q >= 2, k >= 1, n > 2*k`; (b) Grassmann dimension threshold `dim(U + V) = 2*k <= n` for trivially intersecting `k`-subspaces; and (c) exact `3x3` Vandermonde factorization `det[[1,t_i,t_i^2]] = (t2 - t1)*(t3 - t1)*(t3 - t2)` certifying no 3 conic-arc lines in `F_q^3` are coplanar (`L = 1` independent of `q`!).
2. **3,624-Check Finite-Field Conic-Arc AAD & Packing Audit (`F_3, F_5, F_7`) (Python `0/0/0`):** Exhaustively checks `3,504` affine cosets `v + U_i` across `F_3^3, F_5^3, F_7^3` for the conic-arc family `{(1, t, t^2)} U {(0,0,1)}` (confirming `max L == 1` independent of `q`!) plus `120` packing triples.
