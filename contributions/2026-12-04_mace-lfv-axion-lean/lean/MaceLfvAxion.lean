/-!
# MACE Lepton-Flavor-Violating Muon-Axion Kinematic Threshold Bound (arXiv:2612.01425)
Original paper: Guihao Lu, Siyuan Chen, Shihan Zhao, Jian Tang, Lorenzo Calibbi,
*Projected Sensitivity to Lepton Flavor Violating Axions at MACE*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-body LFV decay kinematics proving `mE + mA < mMu` guarantees strictly positive decay energy release (`1 <= mMu - (mE + mA)`) and caps reachable axion mass strictly below `mMu - mE`:
2. Zero-axiom `[]` `(105658, 511, 80000 keV)` MACE-LFV kernel.
-/

theorem mace_lfv_axion_kinematics (mE mA mMu : Nat) (h : mE + mA < mMu) :
    1 ≤ mMu - (mE + mA) ∧ mA < mMu - mE := by
  exact ⟨by omega, by omega⟩

theorem mace_lfv_kernel : 511 + 80000 < 105658 := by
  decide

#print axioms mace_lfv_axion_kinematics
#print axioms mace_lfv_kernel
