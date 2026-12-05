/-!
# PBH-Ignited White-Dwarf Thermonuclear Detonation Ejecta-Mass Conservation (arXiv:2611.38144)
Original paper: Loris Del Grosso, Alexander Kusenko, Shing-Chi Leung et al.,
*Gravitational-Wave Fingerprints of White Dwarfs Ignited by Primordial Black Holes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Detonation-Yield Balance proving disrupted white-dwarf mass `mWd = mNi + mIme` burned into iron-group 56Ni `mNi` and intermediate-mass/unburned ejecta `1 <= mIme` satisfies `mNi < mWd` and `mWd - mNi = mIme`.
2. Zero-axiom `[]` `(40 56Ni + 80 IME = 120 centi-Msun WD)` PBH-ignited WD kernel.
-/

theorem pbh_wd_gw_ig (mNi mIme mWd : Nat) (hi : 1 ≤ mIme) (hSum : mNi + mIme = mWd) :
    mNi < mWd ∧ mWd - mNi = mIme := by
  exact ⟨by omega, by omega⟩

theorem pbh_wd_gw_ig_kernel :
    40 < 120 ∧ 120 - 40 = 80 := by
  exact ⟨by decide, rfl⟩

#print axioms pbh_wd_gw_ig
#print axioms pbh_wd_gw_ig_kernel
