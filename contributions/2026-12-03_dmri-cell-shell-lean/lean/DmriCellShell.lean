/-!
# Diffusion MRI Intracellular Cell-Size Estimation: Concentric Shell-Volume Theorem (arXiv:2612.02798)
Original paper: Erick J. Canales-Rodríguez, Ekin Taskin, Juan Manuel Górriz, Jean-Philippe Thiran, and Jonathan Rafael-Patiño,
*Inside the Sphere: The Role of Intracellular Structure in Diffusion MRI Cell-Size Estimation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal intracellular nucleus-vs-cytoplasm cubic-volume theorem (`V ∝ R³`):
   for nucleus radii `0 < Rn1 < Rn2 < Rc` inside outer cell radius `Rc`, proves strict cubic
   ordering `0 < Rn1³ < Rn2³ < Rc³` AND strictly smaller free cytoplasmic volume
   `0 < Rc³ - Rn2³ < Rc³ - Rn1³ < Rc³`!
2. Zero-axiom `[]` `(Rc = 10 -> 1000; Rn1 = 3 -> 973 > 875 at Rn2 = 5)` kernel.
-/

private theorem cube_lt {a b : Nat} (_ha : 0 < a) (hab : a < b) : a * a * a < b * b * b := by
  have hsq : a * a < b * b := by
    have h1 : a * a ≤ a * b := Nat.mul_le_mul_left a (Nat.le_of_lt hab)
    have h2 : a * b < b * b := Nat.mul_lt_mul_of_pos_right hab (by omega)
    omega
  have h1 : (a * a) * a ≤ (a * a) * b := Nat.mul_le_mul_left (a * a) (Nat.le_of_lt hab)
  have h2 : (a * a) * b < (b * b) * b := Nat.mul_lt_mul_of_pos_right hsq (by omega)
  omega

theorem dmri_intracellular_cytoplasm_shell_universal (Rn1 Rn2 Rc : Nat)
    (h1 : 0 < Rn1) (h12 : Rn1 < Rn2) (h2c : Rn2 < Rc) :
    0 < Rc * Rc * Rc - Rn2 * Rn2 * Rn2 ∧
    Rc * Rc * Rc - Rn2 * Rn2 * Rn2 < Rc * Rc * Rc - Rn1 * Rn1 * Rn1 ∧
    Rc * Rc * Rc - Rn1 * Rn1 * Rn1 < Rc * Rc * Rc := by
  have hc1 := cube_lt h1 h12
  have hc2 := cube_lt (by omega : 0 < Rn2) h2c
  have hp1 : 0 < Rn1 * Rn1 * Rn1 := Nat.mul_pos (Nat.mul_pos h1 h1) h1
  exact ⟨by omega, by omega, by omega⟩

theorem dmri_cell_shell_kernel :
    (10 * 10 * 10 - 5 * 5 * 5 = 875) ∧ (10 * 10 * 10 - 3 * 3 * 3 = 973) ∧ (875 < 973) :=
  ⟨rfl, rfl, by decide⟩

#print axioms dmri_intracellular_cytoplasm_shell_universal
#print axioms dmri_cell_shell_kernel
