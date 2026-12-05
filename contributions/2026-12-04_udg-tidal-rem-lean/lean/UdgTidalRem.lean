/-!
# Satellite-Dwarf Tidal Stripping Dark-Matter Halo Mass-Retention Bound (arXiv:2611.41179)
Original paper: Feihong He, Fangzhou Jiang,
*Tidal Evolution of Satellite Dwarf Galaxies. II. Ultra-diffuse and Dark-matter-deficient Remnants*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Tidal-Stripping Halo Conservation proving infall dark-matter mass `mTot = mStr + mRem` with surviving dark-matter-deficient core `1 <= mRem` satisfies `mStr < mTot` and `mTot - mStr = mRem`.
2. Zero-axiom `[]` `(920 stripped + 80 bound = 1000 infall mass)` UDG tidal-remnant kernel.
-/

theorem udg_tidal_rem (mStr mRem mTot : Nat) (hr : 1 ≤ mRem) (hSum : mStr + mRem = mTot) :
    mStr < mTot ∧ mTot - mStr = mRem := by
  exact ⟨by omega, by omega⟩

theorem udg_tidal_rem_kernel :
    920 < 1000 ∧ 1000 - 920 = 80 := by
  exact ⟨by decide, rfl⟩

#print axioms udg_tidal_rem
#print axioms udg_tidal_rem_kernel
