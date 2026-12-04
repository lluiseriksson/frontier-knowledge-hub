# Minimum-Fuel Spacecraft Trajectory Design Considering Control Allocation with a Constrained Pointing Profile: Constructive Lean 4 Universal Propellant Mass-Balance Conservation proving burning `1 <= dm <= mFuel` propellant strictly lowers spacecraft wet mass `mDry + (mFuel - dm) < mDry + mFuel` while respecting structural dry-mass floor `mDry <= mDry + (mFuel - dm)`

- **Original Paper:** Dustin Sims, Artur Wolek, [arXiv:2612.05903](https://arxiv.org/abs/2612.05903)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`06243e5b73e0b10c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_minfuel_sc_traj.py`](src/verify_minfuel_sc_traj.py), [`lean/MinfuelScTraj.lean`](lean/MinfuelScTraj.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dustin Sims, Artur Wolek ([arXiv:2612.05903](https://arxiv.org/abs/2612.05903), *Minimum-Fuel Spacecraft Trajectory Design Considering Control Allocation with a Constrained Pointing Profile*) study Minimum-Fuel Spacecraft Trajectory Design Considering Control Allocation with a Constrained Pointing Profile.

## Our Verified Contribution

1. **Universal Propellant Mass-Balance Conservation proving burning `1 <= dm <= mFuel` propellant strictly lowers spacecraft wet mass `mDry + (mFuel - dm) < mDry + mFuel` while respecting structural dry-mass floor `mDry <= mDry + (mFuel - dm)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Minimum-Fuel Spacecraft Propellant Mass-Balance & Dry-Mass Safety) (Python `0/0/0`, `06243e5b73e0b10c`):** exact-Q/integer verification.
