# The Complexity of Connecting Polygons: Constructive Lean 4 Universal Component-Merge Bridge Lower Bound proving each bridge segment merges at most two connected polygon components, so connecting `k >= 1` disjoint polygons into `1` component requires `m >= k - 1` bridges (any `m < k - 1` leaves `k - m >= 2` disconnected components)

- **Original Paper:** Tonan Kamata, Keigo Oka, Yushi Uno, [arXiv:2612.05360](https://arxiv.org/abs/2612.05360)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`939f1faa784e53cc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_connect_polygons.py`](src/verify_connect_polygons.py), [`lean/ConnectPolygons.lean`](lean/ConnectPolygons.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tonan Kamata, Keigo Oka, Yushi Uno ([arXiv:2612.05360](https://arxiv.org/abs/2612.05360), *The Complexity of Connecting Polygons*) study The Complexity of Connecting Polygons.

## Our Verified Contribution

1. **Universal Component-Merge Bridge Lower Bound proving each bridge segment merges at most two connected polygon components, so connecting `k >= 1` disjoint polygons into `1` component requires `m >= k - 1` bridges (any `m < k - 1` leaves `k - m >= 2` disconnected components) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Polygon-Connection Spanning-Bridge Lower Bound) (Python `0/0/0`, `939f1faa784e53cc`):** exact-Q/integer verification.
