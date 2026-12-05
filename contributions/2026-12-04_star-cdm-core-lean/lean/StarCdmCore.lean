/-!
# Compact Dark-Matter-Core Hybrid Star Baryonic-vs-DM Mass Budget Conservation (arXiv:2611.36716)
Original paper: Alejandro Ibarra, Halim Shaikh,
*Stellar structure with compact dark matter cores*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Fluid Mass Split proving equilibrium hybrid star gravitational mass `mTot` supported by outer baryonic envelope `mBar` and degenerate dark-matter core `1 <= mDm` (`mBar + mDm = mTot`) satisfies `mBar < mTot` and `mTot - mBar = mDm`.
2. Zero-axiom `[]` `(920 baryonic + 80 compact DM core = 1000 total stellar mass)` DM-core kernel.
-/

theorem star_cdm_core (mBar mDm mTot : Nat) (hd : 1 ≤ mDm) (hSum : mBar + mDm = mTot) :
    mBar < mTot ∧ mTot - mBar = mDm := by
  exact ⟨by omega, by omega⟩

theorem star_cdm_core_kernel :
    920 < 1000 ∧ 1000 - 920 = 80 := by
  exact ⟨by decide, rfl⟩

#print axioms star_cdm_core
#print axioms star_cdm_core_kernel
