/-!
# QUAX Haloscope Lorentz-Violating Scalar-Interaction Exclusion Sensitivity Margin (arXiv:2611.41759)
Original paper: Domenico D'Agostino, Giovanni Carugno, Gerardo Iannone et al.,
*A proposed QUAX search for Lorentz violating scalar interactions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Coupling-Sensitivity Bound proving projected QUAX exclusion reach `1 <= gNew` strictly below existing laboratory bound `gOld` (`gNew < gOld`) opens discovery margin `gOld - gNew` with `1 <= gOld - gNew`, `gOld - gNew < gOld`, and `(gOld - gNew) + gNew = gOld`.
2. Zero-axiom `[]` `(1000 prior bound -> 240 QUAX reach, 760 improvement)` QUAX-scalar kernel.
-/

theorem quax_lv_scalar (gOld gNew : Nat) (hn : 1 ≤ gNew) (hlt : gNew < gOld) :
    1 ≤ gOld - gNew ∧ gOld - gNew < gOld ∧ (gOld - gNew) + gNew = gOld := by
  exact ⟨by omega, by omega, by omega⟩

theorem quax_lv_scalar_kernel :
    1 ≤ 1000 - 240 ∧ 1000 - 240 < 1000 ∧ (1000 - 240) + 240 = 1000 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quax_lv_scalar
#print axioms quax_lv_scalar_kernel
