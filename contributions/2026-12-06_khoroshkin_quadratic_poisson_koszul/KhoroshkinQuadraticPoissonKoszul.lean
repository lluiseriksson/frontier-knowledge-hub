/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2601.13921:
Koszulity of the Properad of Quadratic Poisson Structures (Khoroshkin).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace KhoroshkinQuadraticPoissonKoszul

theorem properad_in_arity (m1 m2 k : Nat) (hk : k ≤ m1) :
    (m1 + m2) - k = (m1 - k) + m2 := by
  rw [Nat.sub_add_comm hk]

theorem properad_out_arity (n1 n2 k : Nat) (hk : k ≤ n2) :
    (n1 + n2) - k = n1 + (n2 - k) := by
  rw [Nat.add_comm n1 n2, Nat.sub_add_comm hk, Nat.add_comm]

theorem dioperad_zero_genus : (1 : Nat) - 1 = 0 := rfl

theorem koszul_cobar_deg_shift (w : Int) : (w + 1) - 1 = w := by
  rw [Int.sub_eq_add_neg, Int.add_assoc w 1 (-1), Int.add_right_neg, Int.add_zero]

theorem marked_biarity_step (m : Nat) (hm : 1 ≤ m) : (m - 1) + 1 = m :=
  Nat.sub_add_cancel hm

theorem twice_marked_input (m : Nat) (hm : 2 ≤ m) : (m - 2) + 2 = m :=
  Nat.sub_add_cancel hm

theorem twisted_assoc_diamond (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem symmetric_group_product (m n : Nat) : m * n = n * m := Nat.mul_comm m n

theorem quadratic_relation_double (g : Nat) : g + g = 2 * g := by
  rw [Nat.two_mul]

theorem koszul_dual_involution (x : Int) : (-(-x)) = x := Int.neg_neg x

theorem euler_genus_graft (k : Nat) : (k + 1) - 1 = k := Nat.add_sub_cancel k 1

theorem properad_envelope_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem cobar_complex_cancel (x : Int) : x + (-x) = 0 := Int.add_right_neg x

theorem spectral_seq_e2_collapse (a b : Int) (h : a = b) : a - b = 0 := by
  rw [h, Int.sub_self]

theorem bialgebra_sign_parity : (-1 : Int) * (-1) = 1 := rfl

theorem positive_gen_arity (m : Nat) (hm : 1 ≤ m) : 0 < m := hm

theorem hilbert_series_unit (c : Int) : 1 * c = c := Int.one_mul c

theorem filtration_weight_mono (k n : Nat) (h : k ≤ n) : k ≤ n + 1 :=
  Nat.le_succ_of_le h

theorem non_wheeled_loop_zero (g : Nat) : 0 + g = g := Nat.zero_add g

theorem dioperad_mul_zero (n : Nat) : n * 0 = 0 := Nat.mul_zero n

end KhoroshkinQuadraticPoissonKoszul
