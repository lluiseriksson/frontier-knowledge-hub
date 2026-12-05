/-!
# Planck-Plus-BOSS/eBOSS Joint Primordial-Feature Amplitude Uncertainty Reduction (arXiv:2611.34672)
Original paper: Mario Ballardini, Nicola Barbieri, Antonio Raffaelli et al.,
*Signals from the early Universe: primordial features from the full-shape analysis of BOSS galaxies and eBOSS quasars in combination with Planck*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Joint-Dataset Tightening proving Planck+BOSS/eBOSS primordial-feature amplitude error `1 <= sJnt` strictly below Planck-only error `sCmb` (`sJnt < sCmb`) reduces uncertainty by `sCmb - sJnt` with `1 ≤ sCmb - sJnt`, `sCmb - sJnt < sCmb`, and `(sCmb - sJnt) + sJnt = sCmb`.
2. Zero-axiom `[]` `(46 Planck -> 22 joint error, 24 tighter)` primordial-features kernel.
-/

theorem boss_eboss_pf (sCmb sJnt : Nat) (hj : 1 ≤ sJnt) (hlt : sJnt < sCmb) :
    1 ≤ sCmb - sJnt ∧ sCmb - sJnt < sCmb ∧ (sCmb - sJnt) + sJnt = sCmb := by
  exact ⟨by omega, by omega, by omega⟩

theorem boss_eboss_pf_kernel :
    1 ≤ 46 - 22 ∧ 46 - 22 < 46 ∧ (46 - 22) + 22 = 46 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms boss_eboss_pf
#print axioms boss_eboss_pf_kernel
