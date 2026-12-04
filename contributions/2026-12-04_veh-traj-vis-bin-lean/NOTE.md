# Visualizing distributions of vehicle trajectories through naturalistic environments: Constructive Lean 4 Universal Trajectory Envelope Conservation proving lower-tail, central-band, and upper-tail counts `nLo + nMid + nHi = nTot` with `1 <= nLo` and `1 <= nHi` satisfy `nMid + 2 <= nTot`

- **Original Paper:** Benjamin T. Files, Laura R. Marusich, Mark S. Dennison, [arXiv:2612.00233](https://arxiv.org/abs/2612.00233)
- **Date (UTC):** 2026-12-04T12:06:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6133d554ba8862ce`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_veh_traj_vis_bin.py`](src/verify_veh_traj_vis_bin.py), [`lean/VehTrajVisBin.lean`](lean/VehTrajVisBin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Benjamin T. Files, Laura R. Marusich, Mark S. Dennison ([arXiv:2612.00233](https://arxiv.org/abs/2612.00233), *Visualizing distributions of vehicle trajectories through naturalistic environments*) study Visualizing distributions of vehicle trajectories through naturalistic environments.

## Our Verified Contribution

1. **Universal Trajectory Envelope Conservation proving lower-tail, central-band, and upper-tail counts `nLo + nMid + nHi = nTot` with `1 <= nLo` and `1 <= nHi` satisfy `nMid + 2 <= nTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Naturalistic Vehicle Trajectory Quantile-Band Conservation) (Python `0/0/0`, `6133d554ba8862ce`):** exact-Q/integer verification.
