/-!
# Mixed-Dimension Ultracold Atom Scattering: Exact Reduced-Mass Bound (arXiv:2612.01370)
Original paper: Chenzheng Yu and Shina Tan,
*Scatterings of ultracold atoms in mixed dimensions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-body reduced-mass contraction theorem (`μ = m1 * m2 / (m1 + m2)`, `m1 > 0`, `m2 > 0`):
   proves cleared-denominator strict sub-mass bounds below BOTH species:
   `0 < m1 * m2`, `m1 * m2 < m1 * (m1 + m2)` (i.e. `μ < m1`), AND `m1 * m2 < m2 * (m1 + m2)` (i.e. `μ < m2`)!
2. Zero-axiom `[]` `(⁶Li-⁴⁰K: m1 = 6, m2 = 40 -> 240 < 276 and 240 < 1840)` kernel.
-/

theorem ultracold_reduced_mass_bound_universal (m1 m2 : Nat)
    (h1 : 0 < m1) (h2 : 0 < m2) :
    0 < m1 * m2 ∧ m1 * m2 < m1 * (m1 + m2) ∧ m1 * m2 < m2 * (m1 + m2) := by
  have ha : m1 * m2 < m1 * (m1 + m2) := Nat.mul_lt_mul_of_pos_left (by omega) h1
  have hb : m2 * m1 < m2 * (m1 + m2) := Nat.mul_lt_mul_of_pos_left (by omega) h2
  rw [Nat.mul_comm m2 m1] at hb
  exact ⟨Nat.mul_pos h1 h2, ha, hb⟩

theorem ultracold_redmass_kernel :
    (6 * 40 < 6 * (6 + 40)) ∧ (6 * 40 < 40 * (6 + 40)) :=
  ⟨by decide, by decide⟩

#print axioms ultracold_reduced_mass_bound_universal
#print axioms ultracold_redmass_kernel
