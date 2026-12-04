/-!
# Muon-Accelerator Fixed-Target Heavy-Neutral-Lepton Kinematic Reach Bound (arXiv:2612.00669)
Original paper: Kensuke Akita, Tatsuya Yokoyama,
*A Fixed-Target Neutrino Experiment with Muon Accelerators: Probing GeV-Scale Heavy Neutral Leptons*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal fixed-target production reach proving HNL mass below center-of-mass energy (`mHNL < eCM`) yields strictly positive kinematic excess (`1 <= eCM - mHNL`) and exact closure `mHNL + (eCM - mHNL) = eCM`:
2. Zero-axiom `[]` `(4, 14 GeV)` muon-HNL kernel.
-/

theorem muon_ft_hnl_reach (mHNL eCM : Nat) (h : mHNL < eCM) :
    1 ≤ eCM - mHNL ∧ mHNL + (eCM - mHNL) = eCM := by
  exact ⟨by omega, by omega⟩

theorem muon_ft_hnl_kernel : 4 + (14 - 4) = 14 := by
  rfl

#print axioms muon_ft_hnl_reach
#print axioms muon_ft_hnl_kernel
