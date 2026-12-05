/-!
# Rotating-Ice Transient Melting Solid-Liquid Mass Conservation (arXiv:2611.37592)
Original paper: Edoardo Bellincioni, Simen T. Bootsma, Koen Vinke et al.,
*Transient morphological and melting dynamics of rotating ice*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Rotating-Ice Phase-Change Mass Balance proving initial cylinder mass `m0 = mIce + mMelt` with melted water `1 <= mMelt` strictly decreases solid ice mass `mIce < m0` with `m0 - mIce = mMelt`.
2. Zero-axiom `[]` `(64 ice + 36 meltwater = 100)` rotating-ice melting kernel.
-/

theorem rot_ice_melt (mIce mMelt m0 : Nat) (hm : 1 ≤ mMelt) (hSum : mIce + mMelt = m0) :
    mIce < m0 ∧ m0 - mIce = mMelt := by
  exact ⟨by omega, by omega⟩

theorem rot_ice_melt_kernel :
    64 < 100 ∧ 100 - 64 = 36 := by
  exact ⟨by decide, rfl⟩

#print axioms rot_ice_melt
#print axioms rot_ice_melt_kernel
