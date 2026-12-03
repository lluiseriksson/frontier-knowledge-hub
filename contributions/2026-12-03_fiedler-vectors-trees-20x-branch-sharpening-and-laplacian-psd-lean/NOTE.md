# Extremal Entries of Fiedler Vectors on Trees: Constructive Lean 4 20x Branch-Length Sharpening, Combinatorial Laplacian PSD & Monotone Path Diametral Extremality

- **Original Paper:** Santiago Pineda Montoya, Edisson Gallego Gonzalez, Jaiberth Porras Barrera & Johan Heriberto Rua Munoz, [arXiv:2612.02764](https://arxiv.org/abs/2612.02764)
- **Date (UTC):** 2026-12-03T04:38:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c10ee6548c9e771c`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_fiedler_tree_branches.py`](src/verify_fiedler_tree_branches.py), [`lean/FiedlerTreeBranches.lean`](lean/FiedlerTreeBranches.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Santiago Pineda Montoya, Edisson Gallego Gonzalez, Jaiberth Porras Barrera, and Johan Heriberto Rua Munoz ([arXiv:2612.02764](https://arxiv.org/abs/2612.02764), *When the branches fit inside the diameter: extremal entries of Fiedler vectors on trees*) prove that whenever every degree->=3 vertex of a tree lies on a diametral path (sharpening Lederman-Steinerberger's `(1/20)*min(k, n - k)` bound by a factor of `20` to `min(k, n - k) - 1`), every global maximum and minimum of every Fiedler vector lie at distance `diam(T)`.

## Our Verified Contribution

1. **Exact 20x Branch-Length Sharpening, Combinatorial Laplacian PSD & Monotone Diametral Extremality (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) exact 20x sharpening `1 <= m - 1`, `m / 20 < m - 1`, and `m <= 20*(m - 1)` for EVERY interior depth `m = min(k, n - k) >= 2`; (b) combinatorial Laplacian positive semidefiniteness `Q_E(u) = sum_{(i,j) in E} (u i - u j)^2 >= 0` and exact constant-vector annihilation `Q_E(const c) = 0` for EVERY finite edge list; and (c) universal monotone-path diametral extremality: any non-decreasing vector on `P_{n+1}` attains global min at `0` and global max at `n` (distance `diam = n`).
2. **703-Pair 20x Sharpening, Path Rayleigh Quotient & 12-Vertex Rose-Tree Audit (Python `0/0/0`):** Audits `703` `(n, k)` pairs (`n = 4..40`), `13` exact path Rayleigh quotients `12/(n*(n + 1))`, and a 12-vertex rose-type tree Laplacian (`diam = 6`, `11` edges).
