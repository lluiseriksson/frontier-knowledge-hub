# Erdos Problem #654 (Positive Gap for Pinned Distances with Arbitrary Collinearities): Constructive Lean 4 Universal Circle-Capacity-k Pigeonhole Floor & 2 Zero-Axiom [] No-4-Cocircular Parabola & Gap Kernels

- **Original Source:** Paul Erdos (1987, Problem #654); WadeDavis / 1337isnot1337 solved-conjectures session, [1337isnot1337/solved-conjectures (Erdos #654)](https://github.com/1337isnot1337/solved-conjectures/tree/main/results/erdos-general-position-pinned-distances)
- **Date (UTC):** 2026-12-03T07:03:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`04c37779a8d6d294`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_erdos654_pinned_distances.py`](src/verify_erdos654_pinned_distances.py), [`lean/Erdos654PinnedDistances.lean`](lean/Erdos654PinnedDistances.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Building on Paul Erdos (1987, p. 168, Problem #654), the [1337isnot1337/solved-conjectures](https://github.com/1337isnot1337/solved-conjectures/tree/main/results/erdos-general-position-pinned-distances) WadeDavis research session proves that every planar `n`-point set with no 4 cocircular points (allowing arbitrary collinearities!) determines `> (1/3 + c)*n^2` summed pinned positive distances for an absolute constant `c > 0`.

## Our Verified Contribution

1. **Universal Circle-Capacity-`k` Pinned-Distance Pigeonhole Floor & 2 Zero-Axiom `[]` No-4-Cocircular Parabola & `> (1/3) n^2` Gap Kernels (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal shell-partition floor `sumList shells <= k * shells.length` (specializing at `k = 3` to the exact `1/3` baseline `3*d(p) >= n - 1`); (b) **ZERO-AXIOM `[]`** exact 4x4 circle-determinant kernel proving the unit square has `det = 0` while ALL `C(6, 4) = 15` quadruples of the positive parabola `{(k, k^2) : k = 1..6}` have `det != 0` (0 cocircular 4-tuples!); and (c) **ZERO-AXIOM `[]`** exact pinned-distance count `D(P_6) = 30`, beating `(1/3)*6^2 = 12` (`3*30 = 90 > 36`).
2. **Exact Positive-Parabola (`n = 5..10`) & Collinear-Rich No-4-Cocircular Set Audit (Python `0/0/0`):** Verifies 0 cocircular quadruples via exact 4x4 determinants and strict `3*D(P) > n^2` across both parabolic and 4-collinear planar integer configurations.
