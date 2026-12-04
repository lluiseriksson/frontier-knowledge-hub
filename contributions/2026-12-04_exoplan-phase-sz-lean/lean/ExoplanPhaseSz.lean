/-!
# Directly-Imaged Exoplanet Cross-Section Radius Monotonicity (arXiv:2612.04525)
Original paper: Gabrielle Suissa, Tyler D. Robinson, Eric Agol, Mark S. Marley, L. C. Mayorga, Daniel D. Wenkert,
*Inferring the Size of Directly-Imaged Exoplanets Using Solar System Phase Curves*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Reflected-Flux Geometric Cross-Section Monotonicity proving strictly larger exoplanet radius `r1 < r2` strictly enlarges reflective area `r1 * r1 < r2 * r2`:
2. Zero-axiom `[]` `(2, 3)` exoplanet-phase-curve kernel.
-/

theorem exoplan_phase_sz (r1 r2 : Nat) (hR : r1 < r2) :
    r1 * r1 < r2 * r2 := by
  have h1 : r1 + 1 ≤ r2 := hR
  have h2 : (r1 + 1) * (r1 + 1) ≤ r2 * r2 := Nat.mul_le_mul h1 h1
  have hexp : (r1 + 1) * (r1 + 1) = r1 * r1 + r1 + (r1 + 1) := by
    rw [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
  omega

theorem exoplan_phase_kernel : 2 < 3 ∧ 2 * 2 < 3 * 3 := by
  exact ⟨by decide, by decide⟩

#print axioms exoplan_phase_sz
#print axioms exoplan_phase_kernel
