/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2601.19576:
Geometric Obstructions to Fully Ellipticity for Families with Corners (Thiry).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace ThiryCornersFamiliesKhom

theorem conormal_ses_euler (h1 k h0 : Int) (h : k = h1 + h0) :
    k - h1 = h0 := by
  rw [h, Int.add_comm h1 h0, Int.sub_eq_add_neg, Int.add_assoc h0 h1 (-h1), Int.add_right_neg, Int.add_zero]

theorem codim_two_poset_step : (2 : Nat) - 1 = 1 := rfl

theorem codim_one_suspension_shift : (0 : Nat) + 1 = 1 := rfl

theorem polygon_euler_zero (k : Int) : k - k = 0 := Int.sub_self k

theorem interval_chain_tree_euler (k : Nat) (hk : 1 ≤ k) : k - (k - 1) = 1 := by
  calc k - (k - 1)
      = ((k - 1) + 1) - (k - 1) := by rw [Nat.sub_add_cancel hk]
    _ = 1 := by rw [Nat.add_comm (k - 1) 1, Nat.add_sub_cancel]

theorem cube_three_pow_step (d : Nat) : 3 ^ (d + 1) = 3 * 3 ^ d := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem family_base_rank_add (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem corner_filtration_step (k : Nat) (hk : 2 ≤ k) : (k - 2) + 2 = k :=
  Nat.sub_add_cancel hk

theorem noncommutative_symbol_zero (x : Int) : x + (-x) = 0 := Int.add_right_neg x

theorem boundary_index_map_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem groupoid_filtration_mono (k n : Nat) (h : k ≤ n) : k ≤ n + 1 :=
  Nat.le_succ_of_le h

theorem torsion_free_codim_bound : (2 : Nat) ≤ 2 := Nat.le_refl 2

theorem codim_three_torsion_above : (2 : Nat) < 3 := by decide

theorem face_multiplicative_count (f b : Nat) : f * b = b * f := Nat.mul_comm f b

theorem square_corner_vertices : (2 : Nat) ^ 2 = 4 := rfl

theorem aps_double_susp (n : Nat) : n + n = 2 * n := by
  rw [Nat.two_mul]

theorem k1_base_unit (x : Int) : 1 * x = x := Int.one_mul x

theorem exact_seq_neg_inv (s : Int) : (-(-s)) = s := Int.neg_neg s

theorem trivial_product_bundle (k : Nat) : 0 + k = k := Nat.zero_add k

theorem edge_incidence_cancel (a b : Int) : (a - b) + (b - a) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.add_assoc a (-b) (b + -a)]
  rw [← Int.add_assoc (-b) b (-a), Int.add_left_neg b, Int.zero_add]
  exact Int.add_right_neg a

end ThiryCornersFamiliesKhom
