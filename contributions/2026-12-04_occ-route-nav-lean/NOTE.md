# Similarity Is Not Recurrence: Self-Normalized Occupancy Routing for Continual Offline Navigation: Constructive Lean 4 Universal Self-Normalized Routing Monotonicity proving combining two policy experts with occupancy weights `w1 + w2 = Z` and ordered returns `r1 <= r2` bounds routed return `Z * r1 <= w1 * r1 + w2 * r2 <= Z * r2`

- **Original Paper:** Chaofan Pan, Jiafen Liu, Xiangyu Jiang, Zhiyong Li, Wei Wei, Xin Yang, [arXiv:2612.05201](https://arxiv.org/abs/2612.05201)
- **Date (UTC):** 2026-12-04T19:00:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`32aa76a84589b081`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_occ_route_nav.py`](src/verify_occ_route_nav.py), [`lean/OccRouteNav.lean`](lean/OccRouteNav.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chaofan Pan, Jiafen Liu, Xiangyu Jiang, Zhiyong Li, Wei Wei, Xin Yang ([arXiv:2612.05201](https://arxiv.org/abs/2612.05201), *Similarity Is Not Recurrence: Self-Normalized Occupancy Routing for Continual Offline Navigation*) study Similarity Is Not Recurrence: Self-Normalized Occupancy Routing for Continual Offline Navigation.

## Our Verified Contribution

1. **Universal Self-Normalized Routing Monotonicity proving combining two policy experts with occupancy weights `w1 + w2 = Z` and ordered returns `r1 <= r2` bounds routed return `Z * r1 <= w1 * r1 + w2 * r2 <= Z * r2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Self-Normalized Occupancy Routing Convex-Routing Bound) (Python `0/0/0`, `32aa76a84589b081`):** exact-Q/integer verification.
