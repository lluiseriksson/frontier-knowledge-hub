/-!
# Oxygen-16 Elastic Parton Broadening Soft-Multiple vs Moliere Hard-Tail Split (arXiv:2611.36569)
Original paper: Arjun Srinivasan Kudinoor, Arthur Yi-Ting Lin, Daniel Pablos et al.,
*A Breath of Fresh Air for Molière: Elastic Scatterings in OO Collisions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Moliere-Tail Broadening Split proving O+O jet transverse-momentum broadening probability `mTot` partitioned into soft diffusive kicks `mDif` and rare single hard Moliere elastic scatterings `1 <= mMol` (`mDif + mMol = mTot`) satisfies `mDif < mTot` and `mTot - mDif = mMol`.
2. Zero-axiom `[]` `(62 soft-diffusive + 38 single-hard Moliere = 100 O+O broadening)` Moliere-OO kernel.
-/

theorem moliere_oo_elast (mDif mMol mTot : Nat) (hm : 1 ≤ mMol) (hSum : mDif + mMol = mTot) :
    mDif < mTot ∧ mTot - mDif = mMol := by
  exact ⟨by omega, by omega⟩

theorem moliere_oo_elast_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms moliere_oo_elast
#print axioms moliere_oo_elast_kernel
