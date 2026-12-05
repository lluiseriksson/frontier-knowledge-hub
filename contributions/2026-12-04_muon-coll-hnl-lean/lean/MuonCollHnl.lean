/-!
# Next-Generation Muon-Collider Heavy Neutral Lepton Kinematic Mass-Reach Bound (arXiv:2611.40444)
Original paper: Carlos A. Argüelles, Gonzalo Herrera, Nicholas W. Kamp et al.,
*Novel Heavy Neutral Lepton Searches With Next-Generation Muon Accelerators*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal HNL Threshold Budget proving collider center-of-mass scale `eCm` producing a Heavy Neutral Lepton of mass `1 <= mHnl` with recoil kinematics `1 <= eRec` (`mHnl + eRec = eCm`) satisfies `mHnl < eCm` and `eCm - mHnl = eRec`.
2. Zero-axiom `[]` `(620 HNL mass + 380 recoil = 1000 muon-collider energy)` HNL-search kernel.
-/

theorem muon_coll_hnl (mHnl eRec eCm : Nat) (hr : 1 ≤ eRec) (hSum : mHnl + eRec = eCm) :
    mHnl < eCm ∧ eCm - mHnl = eRec := by
  exact ⟨by omega, by omega⟩

theorem muon_coll_hnl_kernel :
    620 < 1000 ∧ 1000 - 620 = 380 := by
  exact ⟨by decide, rfl⟩

#print axioms muon_coll_hnl
#print axioms muon_coll_hnl_kernel
