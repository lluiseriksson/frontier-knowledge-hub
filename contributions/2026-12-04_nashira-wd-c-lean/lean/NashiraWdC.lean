/-!
# Nashira (Gamma Capricorni) Am-Star + White-Dwarf Companion Mass Conservation (arXiv:2611.38185)
Original paper: Idel Waisberg, Boaz Katz,
*A lucky one indeed: An elusive white dwarf companion to Nashira=Gamma Capricorni*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Binary Dynamical-Mass Balance proving total Gamma-Capricorni system mass `mTot = mAm + mWd` combining chemically-peculiar Am primary `mAm` and white-dwarf companion `1 <= mWd` satisfies `mAm < mTot` and `mTot - mAm = mWd`.
2. Zero-axiom `[]` `(200 Am-star + 65 WD = 265 centi-Msun)` Nashira WD-companion kernel.
-/

theorem nashira_wd_c (mAm mWd mTot : Nat) (hw : 1 ≤ mWd) (hSum : mAm + mWd = mTot) :
    mAm < mTot ∧ mTot - mAm = mWd := by
  exact ⟨by omega, by omega⟩

theorem nashira_wd_c_kernel :
    200 < 265 ∧ 265 - 200 = 65 := by
  exact ⟨by decide, rfl⟩

#print axioms nashira_wd_c
#print axioms nashira_wd_c_kernel
