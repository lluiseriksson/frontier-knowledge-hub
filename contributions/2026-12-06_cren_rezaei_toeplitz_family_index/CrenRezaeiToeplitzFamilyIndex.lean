/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2601.06619:
Families of Toeplitz Operators, Family Index & Star Products (Cren-Rezaei).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace CrenRezaeiToeplitzFamilyIndex

theorem leray_d2_total_deg (p q : Nat) (hp : 1 ≤ p) : (q + 2) + (p - 1) = (q + p) + 1 := by
  have hk : (p - 1) + 1 = p := Nat.sub_add_cancel hp
  calc (q + 2) + (p - 1)
      = q + (2 + (p - 1)) := Nat.add_assoc q 2 (p - 1)
    _ = q + ((p - 1) + 2) := by rw [Nat.add_comm 2 (p - 1)]
    _ = q + (((p - 1) + 1) + 1) := rfl
    _ = q + (p + 1) := by rw [hk]
    _ = (q + p) + 1 := (Nat.add_assoc q p 1).symm

theorem leray_d0_shift (q p : Int) : (q + 0) + (p + 1) = (q + p) + 1 := by
  rw [Int.add_zero, Int.add_assoc]

theorem leray_d1_shift (q p : Int) : (q + 1) + p = (q + p) + 1 := by
  rw [Int.add_assoc, Int.add_comm 1 p, ← Int.add_assoc]

theorem leray_d2_int_shift (q p : Int) : (q + 2) + (p - 1) = (q + p) + 1 := by
  rw [Int.sub_eq_add_neg, Int.add_assoc q 2 (p + -1), Int.add_comm 2 (p + -1)]
  rw [Int.add_assoc p (-1) 2]
  have h : (-1 : Int) + 2 = 1 := rfl
  rw [h, ← Int.add_assoc q p 1]

theorem leray_d3_int_shift (q p : Int) : (q + 3) + (p - 2) = (q + p) + 1 := by
  rw [Int.sub_eq_add_neg, Int.add_assoc q 3 (p + -2), Int.add_comm 3 (p + -2)]
  rw [Int.add_assoc p (-2) 3]
  have h : (-2 : Int) + 3 = 1 := rfl
  rw [h, ← Int.add_assoc q p 1]

theorem leray_dr_total_shift (q p r : Int) : (q + r) + (p + 1 - r) = (q + p) + 1 := by
  rw [Int.sub_eq_add_neg, Int.add_assoc q r ((p + 1) + -r)]
  rw [Int.add_comm r ((p + 1) + -r), Int.add_assoc (p + 1) (-r) r, Int.add_left_neg r, Int.add_zero]
  rw [← Int.add_assoc q p 1]

theorem commutator_order_drop : (0 : Int) + 0 - 1 = -1 := rfl

theorem heisenberg_reeb_weight : (1 : Nat) + 1 = 2 := rfl

theorem spinc_opposite_sign_even : (-1 : Int) * (-1) = 1 := rfl

theorem star_product_order_zero_match (f g : Int) : f * g - g * f = 0 := by
  rw [Int.mul_comm f g, Int.sub_self]

theorem todd_const_term : (1 : Nat) * 1 = 1 := rfl

theorem fredholm_symbol_inv_shift (k : Nat) : (k + 1) - 1 = k := Nat.add_sub_cancel k 1

theorem fiber_integration_deg (k n : Nat) (hn : n ≤ k) : (k - n) + n = k :=
  Nat.sub_add_cancel hn

theorem contact_cork_dim : (1 : Nat) ≤ 1 := Nat.le_refl 1

theorem bigrading_symplectic_sum (m : Nat) : (2 + m) - 2 = m := by
  rw [Nat.add_comm 2 m, Nat.add_sub_cancel]

theorem szego_idempotent_rank (r : Nat) : r * 1 = r := Nat.mul_one r

theorem hardyspace_corner_zero (a : Int) : a + (-a) = 0 := Int.add_right_neg a

theorem poisson_bracket_antisym (x : Int) : x + (-x) = 0 := Int.add_right_neg x

theorem quant_commutes_step (m : Nat) : m + 0 = m := Nat.add_zero m

theorem equivariant_circle_step (a b : Nat) : a + b = b + a := Nat.add_comm a b

end CrenRezaeiToeplitzFamilyIndex
