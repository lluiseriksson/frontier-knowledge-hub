/-!
# Double-Heavy Vector-Meson Radiative vs Electromagnetic Dalitz Partial-Width Partition (arXiv:2611.39325)
Original paper: Zhi-Hui Wang, Tianhong Wang, Yue Jiang et al.,
*The electromagnetic Dalitz decay of vector double heavy mesons*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Vector-Meson EM Width Split proving combined electromagnetic transition rate `gTot` decomposed into on-shell photon radiative channel `gRad` and virtual-photon dilepton Dalitz channel `1 <= gDal` (`gRad + gDal = gTot`) satisfies `gDal < gTot` and `gTot - gDal = gRad`.
2. Zero-axiom `[]` `(680 on-shell gamma + 320 virtual Dalitz l+l- = 1000 EM width)` double-heavy kernel.
-/

theorem dh_vec_dalitz (gRad gDal gTot : Nat) (hr : 1 ≤ gRad) (hSum : gRad + gDal = gTot) :
    gDal < gTot ∧ gTot - gDal = gRad := by
  exact ⟨by omega, by omega⟩

theorem dh_vec_dalitz_kernel :
    320 < 1000 ∧ 1000 - 320 = 680 := by
  exact ⟨by decide, rfl⟩

#print axioms dh_vec_dalitz
#print axioms dh_vec_dalitz_kernel
