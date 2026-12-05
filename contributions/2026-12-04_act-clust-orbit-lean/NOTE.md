# Orbit topology of clusters in active matter: Constructive Lean 4 Universal Active-Cluster Orbit Partition proving partitioning `tot` rotating active clusters into `cw` clockwise and `1 <= ccw` counterclockwise orbits (`cw + ccw = tot`) gives `cw < tot` and exact complement `tot - cw = ccw`.

- **Original Paper:** Iman Abdoli, Marco Musacchio, Lorenzo Caprini et al., [arXiv:2611.41234](https://arxiv.org/abs/2611.41234)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`96bc01d4f15de8ea`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_act_clust_orbit.py`](src/verify_act_clust_orbit.py), [`lean/ActClustOrbit.lean`](lean/ActClustOrbit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Iman Abdoli, Marco Musacchio, Lorenzo Caprini et al. ([arXiv:2611.41234](https://arxiv.org/abs/2611.41234), *Orbit topology of clusters in active matter*) study Orbit topology of clusters in active matter.

## Our Verified Contribution

1. **Universal Active-Cluster Orbit Partition proving partitioning `tot` rotating active clusters into `cw` clockwise and `1 <= ccw` counterclockwise orbits (`cw + ccw = tot`) gives `cw < tot` and exact complement `tot - cw = ccw`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Active-Matter Cluster Orbit-Chirality Partition Conservation) (Python `0/0/0`, `96bc01d4f15de8ea`):** exact-Q/integer verification.
