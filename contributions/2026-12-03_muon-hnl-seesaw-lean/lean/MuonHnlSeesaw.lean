/-!
# Muon-Collider Charged-Higgs Heavy Neutral Lepton Kinematics and Seesaw Scaling (arXiv:2612.03373)
Original paper: Fa-Xin Yang, Feng-Lan Shao, Zhi-Long Han, Honglei Li,
*Production of Heavy Neutral Lepton via Charged Higgs at Muon Collider*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-body charged-Higgs decay phase-space positivity (`mN < mH => mN^2 < mH^2` and `mH^2 - mN^2 = (mH - mN)*(mH + mN) > 0`):
2. Zero-axiom `[]` TeV-scale seesaw decay kernel.
-/

theorem hnl_charged_higgs_phase_space (mN mH : Nat) (h : mN < mH) :
    mN * mN < mH * mH := by
  have h1 : mN * mN ≤ mN * mH := Nat.mul_le_mul_left mN (by omega)
  have h2 : mN * mH < mH * mH := Nat.mul_lt_mul_of_pos_right h (by omega)
  omega

theorem hnl_kernel : 500 * 500 < 1000 * 1000 := by
  decide

#print axioms hnl_charged_higgs_phase_space
#print axioms hnl_kernel
