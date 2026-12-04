# Sweep #5574 — Minimum-Fuel Spacecraft Trajectory Design Considering Control Allocation with a Constrained Pointing Profile: Constructive Lean 4 Universal Propellant Mass-Balance Conservation proving burning `1 <= dm <= mFuel` propellant strictly lowers spacecraft wet mass `mDry + (mFuel - dm) < mDry + mFuel` while respecting structural dry-mass floor `mDry <= mDry + (mFuel - dm)` (`arXiv:2612.05903`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Dustin Sims, Artur Wolek ([arXiv:2612.05903](https://arxiv.org/abs/2612.05903))
- **Contribution:** `contributions/2026-12-04_minfuel-sc-traj-lean` (#5410)
- **Verification:** Python `0/0/0` (`06243e5b73e0b10c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Propellant Mass-Balance Conservation proving burning `1 <= dm <= mFuel` propellant strictly lowers spacecraft wet mass `mDry + (mFuel - dm) < mDry + mFuel` while respecting structural dry-mass floor `mDry <= mDry + (mFuel - dm)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Minimum-Fuel Spacecraft Propellant Mass-Balance & Dry-Mass Safety) (`0/0/0`):** exact arithmetic audit (`06243e5b73e0b10c`).
