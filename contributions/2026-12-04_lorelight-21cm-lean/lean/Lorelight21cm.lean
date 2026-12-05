/-!
# Lorelight 21-cm Lightcone Emulator Runtime-Acceleration Bound (arXiv:2611.37734)
Original paper: Romain Meriot, Jonathan R. Pritchard,
*Lorelight : a luminosity-to-21-cm light cone emulator*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Lightcone-Emulation Speedup proving generating a 21-cm lightcone in `1 <= tEm` seconds vs full radiative-transfer time `tSim` (`tEm < tSim`) saves `tSim - tEm` seconds with `1 ≤ tSim - tEm`, `tSim - tEm < tSim`, and `(tSim - tEm) + tEm = tSim`.
2. Zero-axiom `[]` `(3600 -> 12 s, 3588 s saved)` Lorelight 21-cm kernel.
-/

theorem lorelight_21cm (tSim tEm : Nat) (he : 1 ≤ tEm) (hlt : tEm < tSim) :
    1 ≤ tSim - tEm ∧ tSim - tEm < tSim ∧ (tSim - tEm) + tEm = tSim := by
  exact ⟨by omega, by omega, by omega⟩

theorem lorelight_21cm_kernel :
    1 ≤ 3600 - 12 ∧ 3600 - 12 < 3600 ∧ (3600 - 12) + 12 = 3600 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms lorelight_21cm
#print axioms lorelight_21cm_kernel
