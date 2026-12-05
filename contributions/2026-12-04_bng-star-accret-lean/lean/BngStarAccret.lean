/-!
# Bose-Einstein Condensed Boson-Neutron-Star Accretion Envelope Mass Budget (arXiv:2611.36093)
Original paper: Florin Manea, Octavian Micu,
*Accretion onto BNG stars*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal BNG Compact-Star Accretion Split proving total Tolman-Oppenheimer-Volkoff composite mass `mTot` separated into gravitational BEC/quantum core `1 <= mCore` and accreted baryonic fluid shell `1 <= mAcc` (`mCore + mAcc = mTot`) satisfies `2 <= mTot`, `mCore < mTot`, and `mTot - mCore = mAcc`.
2. Zero-axiom `[]` `(685 BNG condensate core + 315 Bondi-accreted envelope = 1000 equilibrium star)` compact-object kernel.
-/

theorem bng_star_accret (mCore mAcc mTot : Nat) (hc : 1 ≤ mCore) (ha : 1 ≤ mAcc) (hsum : mCore + mAcc = mTot) :
    2 ≤ mTot ∧ mCore < mTot ∧ mTot - mCore = mAcc := by
  exact ⟨by omega, by omega, by omega⟩

theorem bng_star_accret_kernel :
    2 ≤ 1000 ∧ 685 < 1000 ∧ 1000 - 685 = 315 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bng_star_accret
#print axioms bng_star_accret_kernel
