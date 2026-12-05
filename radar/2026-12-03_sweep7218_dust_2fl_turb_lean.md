# Sweep #7218 — A comparison of two- and one-fluid dust solvers for dusty, supersonic turbulence: Constructive Lean 4 Universal Two-Fluid Mixture Conservation proving total mixture mass `mTot` summed over gas fluid `mGas` and solid dust fluid `1 <= mDst` (`mGas + mDst = mTot`) satisfies `mGas < mTot` and `mTot - mGas = mDst`. (`arXiv:2611.34910`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Narges Vadood, Terrence S. Tricco ([arXiv:2611.34910](https://arxiv.org/abs/2611.34910))
- **Contribution:** `contributions/2026-12-04_dust-2fl-turb-lean` (#6956)
- **Verification:** Python `0/0/0` (`2d965b1c58acf8fd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Two-Fluid Mixture Conservation proving total mixture mass `mTot` summed over gas fluid `mGas` and solid dust fluid `1 <= mDst` (`mGas + mDst = mTot`) satisfies `mGas < mTot` and `mTot - mGas = mDst`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Supersonic Dusty-Turbulence Two-Fluid Gas-Plus-Dust Mass Conservation) (`0/0/0`):** exact arithmetic audit (`2d965b1c58acf8fd`).
