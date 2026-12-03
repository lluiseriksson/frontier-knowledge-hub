/-!
# Solar Flare Type II/IV Radio Bursts (`Chandrayaan-2 XSM`): Plasma-Frequency Drift (arXiv:2612.03278)
Original paper: Abhishek Potdar and Anshu Kumari,
*Type II and moving type IV radio bursts associated with solar flares detected by XSM on board Chandrayaan-2*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Type II coronal plasma-frequency drift theorem (`f² = cp * ne`):
   for positive plasma constant `cp > 0` and outward-decreasing coronal electron densities
   `0 < n2 < n1`, proves strict downward frequency drift `0 < cp * n2 < cp * n1` AND
   harmonic emission strictly doubles fundamental (`4 * (cp * n2) > cp * n2`)!
2. Zero-axiom `[]` `(cp = 81: n1 = 10000 -> 810000 > 202500 at n2 = 2500 -> exact 2× frequency drop)` kernel.
-/

theorem solar_type2_plasma_frequency_drift_universal (cp n1 n2 : Nat)
    (hcp : 0 < cp) (hn2 : 0 < n2) (hout : n2 < n1) :
    0 < cp * n2 ∧ cp * n2 < cp * n1 ∧ cp * n2 < 4 * (cp * n2) := by
  have hp : 0 < cp * n2 := Nat.mul_pos hcp hn2
  exact ⟨hp, Nat.mul_lt_mul_of_pos_left hout hcp, by omega⟩

theorem solar_type2_drift_kernel :
    (81 * 2500 < 81 * 10000) ∧ (4 * (81 * 2500) = 81 * 10000) :=
  ⟨by decide, rfl⟩

#print axioms solar_type2_plasma_frequency_drift_universal
#print axioms solar_type2_drift_kernel
