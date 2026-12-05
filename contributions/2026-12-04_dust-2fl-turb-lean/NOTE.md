# A comparison of two- and one-fluid dust solvers for dusty, supersonic turbulence: Constructive Lean 4 Universal Two-Fluid Mixture Conservation proving total mixture mass `mTot` summed over gas fluid `mGas` and solid dust fluid `1 <= mDst` (`mGas + mDst = mTot`) satisfies `mGas < mTot` and `mTot - mGas = mDst`.

- **Original Paper:** Narges Vadood, Terrence S. Tricco, [arXiv:2611.34910](https://arxiv.org/abs/2611.34910)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2d965b1c58acf8fd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dust_2fl_turb.py`](src/verify_dust_2fl_turb.py), [`lean/Dust2flTurb.lean`](lean/Dust2flTurb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Narges Vadood, Terrence S. Tricco ([arXiv:2611.34910](https://arxiv.org/abs/2611.34910), *A comparison of two- and one-fluid dust solvers for dusty, supersonic turbulence*) study A comparison of two- and one-fluid dust solvers for dusty, supersonic turbulence.

## Our Verified Contribution

1. **Universal Two-Fluid Mixture Conservation proving total mixture mass `mTot` summed over gas fluid `mGas` and solid dust fluid `1 <= mDst` (`mGas + mDst = mTot`) satisfies `mGas < mTot` and `mTot - mGas = mDst`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Supersonic Dusty-Turbulence Two-Fluid Gas-Plus-Dust Mass Conservation) (Python `0/0/0`, `2d965b1c58acf8fd`):** exact-Q/integer verification.
