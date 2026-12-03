# Non-Positive Curvature of Quasi-Cubical Metrics: Dimension-Universal Lean 4 Z^d Cubical Median Existence, Uniqueness, Gromov-Product & 1-Lipschitz Stability

- **Original Paper:** Matthew Gentry Durham & Becky Eastham, [arXiv:2612.02182](https://arxiv.org/abs/2612.02182)
- **Date (UTC):** 2026-12-03T01:47:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9e159a10d00b261d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cubical_median_metric.py`](src/verify_cubical_median_metric.py), [`lean/CubicalMedianMetric.lean`](lean/CubicalMedianMetric.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Matthew Gentry Durham and Becky Eastham ([arXiv:2612.02182](https://arxiv.org/abs/2612.02182), *Non-positive curvature properties of quasi-cubical metrics via web graphs*) establish non-positive curvature and median metric geometry properties for quasi-cubical metrics on mapping class groups and colorable HHGs.

## Our Verified Contribution

1. **Dimension-Universal `Z^d` Cubical Median, Uniqueness, Gromov-Product & 1-Lipschitz Stability (Lean 4 `2/2`, `0 Classical.choice`):** Proves constructively in 1D AND lifts to EVERY dimension `d : Nat`: (a) exact triple geodesic-interval intersection `d_1(x, m) + d_1(m, y) = d_1(x, y)` (and cyclically) at the coordinatewise median `m = medVec x y z`; (b) exact median uniqueness in 1D; (c) exact Gromov product identity `2 d_1(x, m) = d_1(x, y) + d_1(x, z) - d_1(y, z)`; AND (d) exact 1-Lipschitz stability `d_1(med(x, y, z), med(x', y, z)) <= d_1(x, x')`!
2. **3,369-Check 3D Cubical Median & 1-Lipschitz Audit (Python `0/0/0`):** Audits `2,744` 3D triples for exact median interval & Gromov-product identities plus `625` 1-Lipschitz perturbation checks.
