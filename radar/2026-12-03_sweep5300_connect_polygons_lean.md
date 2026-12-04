# Sweep #5300 — The Complexity of Connecting Polygons: Constructive Lean 4 Universal Component-Merge Bridge Lower Bound proving each bridge segment merges at most two connected polygon components, so connecting `k >= 1` disjoint polygons into `1` component requires `m >= k - 1` bridges (any `m < k - 1` leaves `k - m >= 2` disconnected components) (`arXiv:2612.05360`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Tonan Kamata, Keigo Oka, Yushi Uno ([arXiv:2612.05360](https://arxiv.org/abs/2612.05360))
- **Contribution:** `contributions/2026-12-04_connect-polygons-lean` (#5136)
- **Verification:** Python `0/0/0` (`939f1faa784e53cc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Component-Merge Bridge Lower Bound proving each bridge segment merges at most two connected polygon components, so connecting `k >= 1` disjoint polygons into `1` component requires `m >= k - 1` bridges (any `m < k - 1` leaves `k - m >= 2` disconnected components) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Polygon-Connection Spanning-Bridge Lower Bound) (`0/0/0`):** exact arithmetic audit (`939f1faa784e53cc`).
