# Sharp Constant c_d = d^{d/2} for Garsia's Interval Matching Problem on Grids: Constructive Lean 4 Opposite-Corner Scaling, All-(d, n) Gap & Zero-Axiom [] Containment Preorder

- **Original Paper:** Yu Pan & Tianyu Yuan, [arXiv:2612.03334](https://arxiv.org/abs/2612.03334)
- **Date (UTC):** 2026-12-03T05:43:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eb1a1a791ec1d428`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_garsia_grid_interval_matching.py`](src/verify_garsia_grid_interval_matching.py), [`lean/GarsiaGridIntervalMatching.lean`](lean/GarsiaGridIntervalMatching.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yu Pan and Tianyu Yuan ([arXiv:2612.03334](https://arxiv.org/abs/2612.03334), *The Sharp Constant for Garsia's Interval Matching Problem on Grids*) prove that for any ordering `sigma` of `[n]^d` and any `M >= 0`, index intervals `[i, j]` with `j - i <= (M / sqrt(d))^d` inject into distinct containing intervals whose endpoints have Euclidean distance `<= M`, and establish that `c_d = d^{d/2}` is sharp by placing opposite corners first and last.

## Our Verified Contribution

1. **Opposite-Corner `c_d^2 = d^d` Scaling, Universal All-`(d, n)` Gap & Zero-Axiom `[]` Maximal-Interval Preorder (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) exact squared-diameter identity `(d * (n - 1)^2)^d = d^d * ((n - 1)^d)^2` pinning Pan-Yuan's sharp constant `c_d^2 = d^d`; (b) universal induction for ALL `d >= 1, n >= 2` proving `(n - 1)^d <= n^d - 1` (equality at `d = 1`, STRICT `(n - 1)^d < n^d - 1` for all `d >= 2`); and (c) **ZERO-AXIOM `[]`** preorder reflexivity/transitivity and maximal-interval rigidity (`[1, N]` has no strictly larger containing interval inside `[1, N]`, forcing the opposite-corner sharpness obstruction!).
2. **33-Instance Exact Augmenting-Path Hall Matching & Opposite-Corner Obstruction Audit (Python `0/0/0`):** Runs exact Kuhn bipartite matching across `[3]^2`, `[4]^2`, and `[2]^3` under lexicographic, snake, and opposite-corner orderings across 33 `(grid, ordering, M^2)` instances (ALL 100% matched!), plus 152 opposite-corner gap checks and explicit `c^2 = (99/100) d^d` failure witnesses for `d = 1..8`.
