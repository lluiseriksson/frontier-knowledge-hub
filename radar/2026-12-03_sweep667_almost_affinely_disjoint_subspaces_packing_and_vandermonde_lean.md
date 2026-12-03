# Sweep #667 — Almost Affinely Disjoint (AAD) Subspace Families: Constructive Lean 4 Partial-Spread Packing Bound, Grassmann 2k Threshold & Conic-Arc 3x3 Vandermonde Non-Coplanarity (`arXiv:2612.03583`)

- **Date (UTC):** 2026-12-03T04:38:59Z
- **Original author(s):** Talha Arikan, Kamil Otal & Ferruh Ozbudak ([arXiv:2612.03583](https://arxiv.org/abs/2612.03583))
- **Contribution:** `contributions/2026-12-03_almost-affinely-disjoint-subspaces-packing-and-vandermonde-lean` (#651)
- **Verification:** Python `0/0/0` (`bcb1b52d3139b9dd`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Partial-Spread Packing Bound & Conic-Arc `3x3` Vandermonde Factorization (Lean 4 `3/3`, `0 Classical.choice`):** proves `q^{n-2k}*(q^k - 1) < q^n - 1` for all `q >= 2, n > 2k`, Grassmann `2k` bound, and exact `3x3` Vandermonde determinant.
  - **3,504-Coset Exact Finite-Field AAD Audit (`F_3, F_5, F_7`) (`0/0/0`):** exhaustively confirms `L = 1` independent of `q` on `n = 3 = 2k + 1` conic arcs.
