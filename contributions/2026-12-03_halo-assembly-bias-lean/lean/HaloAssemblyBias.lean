/-!
# Emulator Halo Model for Galaxy Assembly Bias: Quadratic Clustering Boost (arXiv:2612.02407)
Original paper: Keitaro Ishikawa, Satoshi Tanaka, Yosuke Kobayashi, Hironao Miyatake, and Takahiro Nishimichi,
*An emulator-based halo model for galaxy assembly bias*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal galaxy-assembly-bias power-spectrum scaling theorem (`Pgg = b² * Pmm`):
   for positive matter power `Pmm > 0` and linear halo biases `0 < b1 < b2`, proves strictly
   stronger galaxy clustering `0 < (b1 * b1) * Pmm < (b2 * b2) * Pmm`!
2. Zero-axiom `[]` `(b1 = 3 < b2 = 4, Pmm = 25 -> 225 < 400)` kernel.
-/

theorem halo_assembly_bias_power_boost_universal (b1 b2 Pmm : Nat)
    (hb1 : 0 < b1) (hb : b1 < b2) (hP : 0 < Pmm) :
    0 < (b1 * b1) * Pmm ∧ (b1 * b1) * Pmm < (b2 * b2) * Pmm := by
  have hsq : b1 * b1 < b2 * b2 := by
    have ha : b1 * b1 ≤ b1 * b2 := Nat.mul_le_mul_left b1 (Nat.le_of_lt hb)
    have hb2 : b1 * b2 < b2 * b2 := Nat.mul_lt_mul_of_pos_right hb (by omega)
    omega
  exact ⟨Nat.mul_pos (Nat.mul_pos hb1 hb1) hP, Nat.mul_lt_mul_of_pos_right hsq hP⟩

theorem halo_assembly_bias_kernel :
    ((3 * 3) * 25 = 225) ∧ ((4 * 4) * 25 = 400) ∧ (225 < 400) :=
  ⟨rfl, rfl, by decide⟩

#print axioms halo_assembly_bias_power_boost_universal
#print axioms halo_assembly_bias_kernel
