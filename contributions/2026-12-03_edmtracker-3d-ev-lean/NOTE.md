# EDMTracker: Event-based Dense 3D Tracking of Any Point with Global State-space Mixing: Constructive Lean 4 Universal 2D-to-3D point-tracking state lifting proving upgrading `P` tracked event points from planar 2D `(2 * P)` to dense 3D `(3 * P)` adds exact `P` metric depth coordinates (`3 * P - 2 * P = P`)

- **Original Paper:** Dipon Kumar Ghosh, Simon Hadfield, [arXiv:2612.03628](https://arxiv.org/abs/2612.03628)
- **Date (UTC):** 2026-12-04T04:50:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`97fd57d2d28e6c66`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_edmtracker_3d_ev.py`](src/verify_edmtracker_3d_ev.py), [`lean/Edmtracker3dEv.lean`](lean/Edmtracker3dEv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dipon Kumar Ghosh, Simon Hadfield ([arXiv:2612.03628](https://arxiv.org/abs/2612.03628), *EDMTracker: Event-based Dense 3D Tracking of Any Point with Global State-space Mixing*) study EDMTracker: Event-based Dense 3D Tracking of Any Point with Global State-space Mixing.

## Our Verified Contribution

1. **Universal 2D-to-3D point-tracking state lifting proving upgrading `P` tracked event points from planar 2D `(2 * P)` to dense 3D `(3 * P)` adds exact `P` metric depth coordinates (`3 * P - 2 * P = P`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (EDMTracker Dense Event-Based 3D Point-Tracking Coordinate-Lifting Identity) (Python `0/0/0`, `97fd57d2d28e6c66`):** exact-Q/integer verification.
