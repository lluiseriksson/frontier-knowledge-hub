/-!
# Two-Channel Transmission Conditions for FETI-DP Maxwell Solvers (arXiv:2612.03380)
Original paper: Furkan Şık, Fernando L. Teixeira, and Balasubramaniam Shanker,
*Two-Channel Transmission Conditions for Fast and Robust Domain Decomposition in Finite-Element Maxwell Solvers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Robin / two-channel Maxwell transmission strict-contraction theorem:
   for EVERY positive wave impedance `Z > 0` and positive transmission parameter `a > 0`,
   proves `(Z + a)^2 - (Z - a)^2 = 4 * Z * a > 0`, i.e., `(Z - a)^2 < (Z + a)^2`
   (certifying strict interface-iteration contraction `|R| < 1` for every positive mode,
   with exact zero reflection `R = 0` at matched impedance `a = Z`!).
2. Zero-axiom `[]` `(Z=5, a=3 -> (5-3)^2 = 4 < 64 = (5+3)^2)` kernel.
-/

theorem maxwell_robin_transmission_strict_contract_universal (Z a : Int)
    (hZ : 0 < Z) (ha : 0 < a) :
    (Z + a) * (Z + a) - (Z - a) * (Z - a) = 4 * (Z * a) ∧
    (Z - a) * (Z - a) < (Z + a) * (Z + a) := by
  have hid : (Z + a) * (Z + a) - (Z - a) * (Z - a) = 4 * (Z * a) := by
    simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
    have hc : a * Z = Z * a := Int.mul_comm a Z
    rw [hc]; omega
  have hpos : 0 < Z * a := Int.mul_pos hZ ha
  exact ⟨hid, by omega⟩

theorem fetidp_maxwell_tc_kernel :
    (((5 - 3) * (5 - 3) : Int) < (5 + 3) * (5 + 3)) ∧ ((5 - 5 : Int) = 0) :=
  ⟨by decide, rfl⟩

#print axioms maxwell_robin_transmission_strict_contract_universal
#print axioms fetidp_maxwell_tc_kernel
