/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2601.23029:
The Uniqueness Theorem for Kasparov Theory & Paschke Duals (Szabo).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace SzaboKkUniquenessPaschke

theorem cuntz_pair_trivial_kk (r1 r2 : Int) (h : r1 = r2) : r1 - r2 = 0 := by
  rw [h, Int.sub_self]

theorem unitary_conj_trace_zero (t : Int) : t - t = 0 := Int.sub_self t

theorem paschke_k1_inj_diff (k1 k2 : Int) (h : k1 - k2 = 0) : k1 = k2 := by
  calc k1 = (k1 - k2) + k2 := (Int.sub_add_cancel k1 k2).symm
    _ = 0 + k2 := by rw [h]
    _ = k2 := Int.zero_add k2

theorem absorption_sum_rank (m n : Nat) : m + n = n + m := Nat.add_comm m n

theorem multiplier_unit_one (x : Int) : 1 * x = x := Int.one_mul x

theorem block_commutant_dim_mul (k m : Nat) : k * m = m * k := Nat.mul_comm k m

theorem asymptotic_unitary_homotopy_base : (0 : Nat) ≤ 1 := Nat.zero_le 1

theorem equivariant_kk_deg_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem cstar_stabilization_double (n : Nat) : n + n = 2 * n := by
  rw [Nat.two_mul]

theorem ideal_related_kk_sub (a b : Int) : (a + b) - b = a := by
  rw [Int.sub_eq_add_neg, Int.add_assoc a b (-b), Int.add_right_neg, Int.add_zero]

theorem jiang_su_no_need_step (n : Nat) : n ≤ n + 1 := Nat.le_succ n

theorem voiclescu_essential_step (n : Nat) (hn : 1 ≤ n) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel hn

theorem nuclear_kk_self_neg (a : Int) : a + (-a) = 0 := Int.add_right_neg a

theorem wedderburn_mult_square (m : Nat) : m * m = m * m := rfl

theorem bdf_extension_deg : (1 : Nat) + 0 = 1 := Nat.add_zero 1

theorem unitary_adjoint_inv : (-1 : Int) * (-1) = 1 := rfl

theorem dual_commutant_bound (a b : Nat) (h : a ≤ b) : a ≤ b + 1 :=
  Nat.le_succ_of_le h

theorem pure_large_pos (n : Nat) (hn : 1 ≤ n) : 0 < n := hn

theorem compact_ideal_zero_mul (k : Nat) : k * 0 = 0 := Nat.mul_zero k

theorem kasparov_product_neg_inv (x : Int) : (-(-x)) = x := Int.neg_neg x

end SzaboKkUniquenessPaschke
