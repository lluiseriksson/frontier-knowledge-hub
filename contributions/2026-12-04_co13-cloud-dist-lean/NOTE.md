# A Census of $^{13}$CO-traced Molecular Cloud Structures with Distances in the Northern Galactic Plane: Constructive Lean 4 Universal Cloud-Distance Partition proving partitioning `tot` 13CO cloud structures into distance-resolved clouds `nRes` and unresolved kinematic-ambiguity clouds `1 <= nAmb` (`nRes + nAmb = tot`) satisfies `nRes < tot` and `tot - nRes = nAmb`.

- **Original Paper:** Shiyu Zhang, Yang Su, Xuepeng Chen et al., [arXiv:2611.35575](https://arxiv.org/abs/2611.35575)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7d9d1674b4120d85`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_co13_cloud_dist.py`](src/verify_co13_cloud_dist.py), [`lean/Co13CloudDist.lean`](lean/Co13CloudDist.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shiyu Zhang, Yang Su, Xuepeng Chen et al. ([arXiv:2611.35575](https://arxiv.org/abs/2611.35575), *A Census of $^{13}$CO-traced Molecular Cloud Structures with Distances in the Northern Galactic Plane*) study A Census of $^{13}$CO-traced Molecular Cloud Structures with Distances in the Northern Galactic Plane.

## Our Verified Contribution

1. **Universal Cloud-Distance Partition proving partitioning `tot` 13CO cloud structures into distance-resolved clouds `nRes` and unresolved kinematic-ambiguity clouds `1 <= nAmb` (`nRes + nAmb = tot`) satisfies `nRes < tot` and `tot - nRes = nAmb`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Northern Galactic-Plane 13CO Molecular-Cloud Distance-Resolution Census) (Python `0/0/0`, `7d9d1674b4120d85`):** exact-Q/integer verification.
