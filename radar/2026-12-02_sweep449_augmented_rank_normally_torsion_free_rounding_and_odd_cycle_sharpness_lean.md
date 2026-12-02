# Sweep #449 — An Augmented-Rank Criterion for Normally Torsion-Freeness of Square-Free Monomial Ideals: Constructive Lean 4 Proofs of lem:rounding / cor:halving & Exact Odd-Cycle Tightness (`arXiv:2612.01060`)

- **Date (UTC):** 2026-12-02T21:49:27Z
- **Original author(s):** Mehrdad Nasernejad & Jonathan T. Toledo ([arXiv:2612.01060](https://arxiv.org/abs/2612.01060))
- **Contribution:** `contributions/2026-12-02_augmented-rank-normally-torsion-free-rounding-and-odd-cycle-sharpness-lean` (#432)
- **Verification:** Python `0/0/0` (`a6421b29f6265ffd`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Constructive Lean 4 Formalization (`4/4`, `0 Classical.choice`):** proves all three coordinatewise pillars of **Lemma `lem:rounding`** & **Corollary `cor:halving`** (prime-cover superadditivity `ceil((sum v)/2) <= sum H(v)`, exact even-subset splitting `H(u+w) = u/2 + H(w)`, and `v <= 2a => H(v) <= a`), dominance of `N(I) = ceil(r(I)/2)` over Hà–Morey & Montaño–Núñez-Betancourt, odd-cycle tightness `N(I(C_{2k+1})) = k + 1`, and kernel-checked `F_2` Gaussian elimination for the `13 x 16` `K_{4,4}` hypergraph (`r = 7, N = 4`).
  - **Exact Tightness & Bipartite Rank-Drop Audit:** verifies `N(I(C_{2k+1})) = k + 1` is unimprovable on `C_3..C_{13}` (exhaustive `243`-monomial check of `I^2 = I^{(2)}` on `C_5` before first failure at `t = 3 = N(I)`), plus `10` bipartite `K_{a,b}` rank-drop cases (`0/0/0`).
