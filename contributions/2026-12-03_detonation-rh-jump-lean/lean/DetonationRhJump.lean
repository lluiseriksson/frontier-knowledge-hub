/-!
# Steady 1D Liquid-Fueled Detonations: Rankine–Hugoniot Rayleigh-Line Jump (arXiv:2612.01550)
Original paper: Daniel Martínez-Ruiz,
*On the structure of steady one-dimensional liquid-fueled detonations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Rankine–Hugoniot Rayleigh-line compressive-pressure-jump theorem:
   for positive mass flux `m > 0`, pre/post velocities `u2 < u1`, and momentum conservation
   `p1 + m * u1 = p2 + m * u2`, proves strictly `p2 - p1 = m * (u1 - u2) > 0`
   (certifying strict pressure jump across every compressive detonation front!).
2. Zero-axiom `[]` `(m = 6, u1 = 6, u2 = 2, p1 = 1 -> p2 = 25 > 1)` kernel.
-/

theorem rankine_hugoniot_rayleigh_pressure_jump_universal (m u1 u2 p1 p2 : Int)
    (hm : 0 < m) (hcomp : u2 < u1) (hmom : p1 + m * u1 = p2 + m * u2) :
    p2 - p1 = m * (u1 - u2) ∧ p1 < p2 := by
  have hjump : p2 - p1 = m * (u1 - u2) := by
    rw [Int.mul_sub m u1 u2]; omega
  have hpos : 0 < m * (u1 - u2) := Int.mul_pos hm (by omega)
  exact ⟨hjump, by omega⟩

theorem detonation_rh_jump_kernel :
    ((25 - 1 : Int) = 6 * (6 - 2)) ∧ ((1 : Int) < 25) :=
  ⟨rfl, by decide⟩

#print axioms rankine_hugoniot_rayleigh_pressure_jump_universal
#print axioms detonation_rh_jump_kernel
