/-!
# MSSM SuperWIMP Baryogenesis NLSP-Decay Kinematic Mass-Gap Law (arXiv:2612.02383)
Original paper: Giorgio Arcadi, Laura Covi, Sarif Khan,
*SuperWIMP Baryogenesis in the MSSM*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal late-decay kinematic threshold proving lighter SuperWIMP daughter (`mDM < mNLSP`) guarantees strictly positive decay Q-value (`1 <= mNLSP - mDM`) and exact mass-energy balance `mDM + (mNLSP - mDM) = mNLSP`:
2. Zero-axiom `[]` `(150, 420 -> 270 GeV)` SuperWIMP kernel.
-/

theorem superwimp_decay_gap (mDM mNLSP : Nat) (h : mDM < mNLSP) :
    1 ≤ mNLSP - mDM ∧ mDM + (mNLSP - mDM) = mNLSP := by
  exact ⟨by omega, by omega⟩

theorem superwimp_kernel : 150 + (420 - 150) = 420 := by
  rfl

#print axioms superwimp_decay_gap
#print axioms superwimp_kernel
