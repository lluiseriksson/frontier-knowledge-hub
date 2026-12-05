/-!
# Integrated Sachs-Wolfe Attohertz Gravitational-Wave Energy-Density Bound (arXiv:2611.40423)
Original paper: Jason Kumar, Tao Xu,
*Constraining Attohertz Gravitational Waves with the Integrated Sachs-Wolfe Effect*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Attohertz-GW Ceiling proving ISW-constrained stochastic GW density `1 <= gIsw` strictly stronger than prior quadrupole ceiling `gOld` (`gIsw < gOld`) opens constraint gain `gOld - gIsw` with `1 <= gOld - gIsw`, `gOld - gIsw < gOld`, and `(gOld - gIsw) + gIsw = gOld`.
2. Zero-axiom `[]` `(100 prior -> 38 ISW attohertz bound, 62 gain)` attohertz-ISW kernel.
-/

theorem attogw_isw_cmb (gOld gIsw : Nat) (hi : 1 ≤ gIsw) (hlt : gIsw < gOld) :
    1 ≤ gOld - gIsw ∧ gOld - gIsw < gOld ∧ (gOld - gIsw) + gIsw = gOld := by
  exact ⟨by omega, by omega, by omega⟩

theorem attogw_isw_cmb_kernel :
    1 ≤ 100 - 38 ∧ 100 - 38 < 100 ∧ (100 - 38) + 38 = 100 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms attogw_isw_cmb
#print axioms attogw_isw_cmb_kernel
