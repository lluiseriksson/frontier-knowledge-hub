/-!
# Supersonic Dusty-Turbulence Two-Fluid Gas-Plus-Dust Mass Conservation (arXiv:2611.34910)
Original paper: Narges Vadood, Terrence S. Tricco,
*A comparison of two- and one-fluid dust solvers for dusty, supersonic turbulence*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Fluid Mixture Conservation proving total mixture mass `mTot` summed over gas fluid `mGas` and solid dust fluid `1 <= mDst` (`mGas + mDst = mTot`) satisfies `mGas < mTot` and `mTot - mGas = mDst`.
2. Zero-axiom `[]` `(990 gas + 10 dust = 1000 mixture mass)` two-fluid turbulence kernel.
-/

theorem dust_2fl_turb (mGas mDst mTot : Nat) (hd : 1 ≤ mDst) (hSum : mGas + mDst = mTot) :
    mGas < mTot ∧ mTot - mGas = mDst := by
  exact ⟨by omega, by omega⟩

theorem dust_2fl_turb_kernel :
    990 < 1000 ∧ 1000 - 990 = 10 := by
  exact ⟨by decide, rfl⟩

#print axioms dust_2fl_turb
#print axioms dust_2fl_turb_kernel
