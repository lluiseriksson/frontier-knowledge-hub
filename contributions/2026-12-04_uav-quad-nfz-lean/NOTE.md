# Performance Analysis of a UAV Swarm Around a Quadrilateral No-Fly Zone: Constructive Lean 4 Universal NFZ-Detour Overhead Bound proving positive avoidance detour `ovh >= 1` added to direct line-of-sight distance `dDir + ovh = dDet` enforces `dDir < dDet`

- **Original Paper:** Harilaos G. Sandalidis, Alexander Vavoulas, Nicholas Vaiopoulos, Konstantinos K. Delibasis, [arXiv:2612.04647](https://arxiv.org/abs/2612.04647)
- **Date (UTC):** 2026-12-04T18:58:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`04cd8141edd16b9f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_uav_quad_nfz.py`](src/verify_uav_quad_nfz.py), [`lean/UavQuadNfz.lean`](lean/UavQuadNfz.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Harilaos G. Sandalidis, Alexander Vavoulas, Nicholas Vaiopoulos, Konstantinos K. Delibasis ([arXiv:2612.04647](https://arxiv.org/abs/2612.04647), *Performance Analysis of a UAV Swarm Around a Quadrilateral No-Fly Zone*) study Performance Analysis of a UAV Swarm Around a Quadrilateral No-Fly Zone.

## Our Verified Contribution

1. **Universal NFZ-Detour Overhead Bound proving positive avoidance detour `ovh >= 1` added to direct line-of-sight distance `dDir + ovh = dDet` enforces `dDir < dDet` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (UAV Swarm Quadrilateral No-Fly-Zone Detour Path-Overhead Bound) (Python `0/0/0`, `04cd8141edd16b9f`):** exact-Q/integer verification.
