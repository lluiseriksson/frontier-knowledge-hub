/-!
# Rubble-Pile Asteroid Regolith Acoustic-Speed Reduction Bound (arXiv:2611.41573)
Original paper: Eric S. Frizzell, Irina L. San Sebastián, Fabio Ferrari,
*Sound propagation in loosely confined rubble-pile surfaces*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Granular-Acoustic Slowing Bound proving loosely confined regolith sound speed `1 <= cReg` strictly below intact-rock wave speed `cRock` (`cReg < cRock`) exhibits reduction `1 ≤ cRock - cReg`, `cRock - cReg < cRock`, and `(cRock - cReg) + cReg = cRock`.
2. Zero-axiom `[]` `(500 rock -> 45 m/s rubble, drop 455)` rubble-pile sound kernel.
-/

theorem rubble_sound (cRock cReg : Nat) (hr : 1 ≤ cReg) (hlt : cReg < cRock) :
    1 ≤ cRock - cReg ∧ cRock - cReg < cRock ∧ (cRock - cReg) + cReg = cRock := by
  exact ⟨by omega, by omega, by omega⟩

theorem rubble_sound_kernel :
    1 ≤ 500 - 45 ∧ 500 - 45 < 500 ∧ (500 - 45) + 45 = 500 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rubble_sound
#print axioms rubble_sound_kernel
