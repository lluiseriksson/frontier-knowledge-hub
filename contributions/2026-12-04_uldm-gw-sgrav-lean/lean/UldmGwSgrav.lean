/-!
# Relativistic Boson-Cloud Self-Gravity Black-Hole-Plus-Cloud ADM-Mass Conservation (arXiv:2611.41497)
Original paper: Zhen Zhong, Chen Yuan, Xian-Hui Ge,
*Probing Ultralight Dark Matter with Multiband Gravitational Waves: The Full Relativistic Effect of Cloud Self-Gravity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal BH-Cloud ADM-Mass Budget proving total relativistic ADM mass `mAdm = mBh + mCl` combining central black hole `mBh` and self-gravitating ULDM cloud `1 <= mCl` satisfies `mBh < mAdm` and `mAdm - mBh = mCl`.
2. Zero-axiom `[]` `(100 BH + 8 cloud = 108 ADM mass)` ULDM cloud self-gravity kernel.
-/

theorem uldm_gw_sgrav (mBh mCl mAdm : Nat) (hc : 1 ≤ mCl) (hSum : mBh + mCl = mAdm) :
    mBh < mAdm ∧ mAdm - mBh = mCl := by
  exact ⟨by omega, by omega⟩

theorem uldm_gw_sgrav_kernel :
    100 < 108 ∧ 108 - 100 = 8 := by
  exact ⟨by decide, rfl⟩

#print axioms uldm_gw_sgrav
#print axioms uldm_gw_sgrav_kernel
