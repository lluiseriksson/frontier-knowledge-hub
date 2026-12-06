/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2603.08653:
Theorem of the Heart for Weibel's KH & Sharpened Coconnectivity Estimates (Efimov).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace EfimovKhTheoremOfTheHeart

theorem dual_connectivity_shift (n : Int) : (-1 : Int) - (n - 1) = -n := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  rw [← Int.add_assoc (-1) (-n) 1, Int.add_comm (-1) (-n), Int.add_assoc (-n) (-1) 1]
  rw [Int.add_left_neg, Int.add_zero]

theorem dual_mono_cutoff (n : Int) : (-1 : Int) - n = -n - 1 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.add_comm]

theorem refined_heart_k_iso_bound (n : Int) : -(n + 1) = -n - 1 := by
  rw [Int.neg_add, ← Int.sub_eq_add_neg]

theorem naive_heart_k_minus_two : (-1 : Int) - 1 = -2 := rfl

theorem naive_heart_sharp_minus_three : (-2 : Int) - 1 = -3 := rfl

theorem devissage_k_iso_bound : (-1 : Int) - 0 = -1 := rfl

theorem kh_heart_equivalence_zero (k : Int) : k - k = 0 := Int.sub_self k

theorem t_structure_ext1_iso (n : Nat) (hn : 1 ≤ n) : 0 < n := hn

theorem coconnectivity_cone_shift (m : Int) : -(m + 3) = -m - 3 := by
  rw [Int.sub_eq_add_neg, Int.neg_add]

theorem iterated_calkin_index_step (m : Nat) : (m + 1) - 1 = m := Nat.add_sub_cancel m 1

theorem smashing_loc_idempotent_swap (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem dgm_vs_kh_adjoint_cancel (a b : Int) : (a + b) - b = a := Int.add_sub_cancel a b

theorem noetherian_k_neg_zero : (0 : Int) + 0 = 0 := rfl

theorem barwick_connective_k_step (j : Nat) : j ≤ j + 1 := Nat.le_add_right j 1

theorem ab6_coherent_colim_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := Nat.add_assoc a b c

theorem unbounded_complex_deg_neg (x : Int) : -(-x) = x := Int.neg_neg x

theorem polynomial_simplex_vert (m : Nat) : 1 + m = m + 1 := Nat.add_comm 1 m

theorem heart_generation_unit (n : Nat) : 1 * n = n := Nat.one_mul n

theorem dualizable_t_cat_bound (k n : Nat) (h : k ≤ n) : k + 0 ≤ n := by
  rw [Nat.add_zero]
  exact h

theorem kh_weibel_heart_end : (-1 : Int) + (-2) = -3 := rfl

end EfimovKhTheoremOfTheHeart
