# Energy-Efficient Trajectory Optimization for Movable Antenna Systems With Residual Vibrations: Constructive Lean 4 Universal Trajectory-Damping Energy Bound proving reducing mechanical transit energy `eMov' <= eMov` and residual vibration penalty `eVib' <= eVib` monotonically lowers total antenna energy `eMov' + eVib' <= eMov + eVib`

- **Original Paper:** Mingyu Hu, Nan Liu, Wei Kang, [arXiv:2612.05278](https://arxiv.org/abs/2612.05278)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f46ef6008df67e87`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mov_ant_vib_opt.py`](src/verify_mov_ant_vib_opt.py), [`lean/MovAntVibOpt.lean`](lean/MovAntVibOpt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mingyu Hu, Nan Liu, Wei Kang ([arXiv:2612.05278](https://arxiv.org/abs/2612.05278), *Energy-Efficient Trajectory Optimization for Movable Antenna Systems With Residual Vibrations*) study Energy-Efficient Trajectory Optimization for Movable Antenna Systems With Residual Vibrations.

## Our Verified Contribution

1. **Universal Trajectory-Damping Energy Bound proving reducing mechanical transit energy `eMov' <= eMov` and residual vibration penalty `eVib' <= eVib` monotonically lowers total antenna energy `eMov' + eVib' <= eMov + eVib` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Movable Antenna Systems Actuation-Plus-Vibration Energy Monotonicity) (Python `0/0/0`, `f46ef6008df67e87`):** exact-Q/integer verification.
