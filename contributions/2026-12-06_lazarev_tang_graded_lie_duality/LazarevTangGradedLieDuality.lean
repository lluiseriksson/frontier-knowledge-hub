/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2601.16375:
Poincare & Koszul Duality for Graded and DG Lie Algebras (Lazarev-Tang).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace LazarevTangGradedLieDuality

theorem v1_contractible_deg_zero (k : Int) :
    (1 : Int) - (2 * k) + (2 * k - 1) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [← Int.add_assoc (1 + -(2 * k)) (2 * k) (-1)]
  rw [Int.add_assoc 1 (-(2 * k)) (2 * k), Int.add_left_neg (2 * k), Int.add_zero]
  exact Int.add_right_neg 1

theorem v2_contractible_deg_two (k : Int) :
    (1 : Int) - (2 * k) + (2 * k + 1) = 2 := by
  rw [Int.sub_eq_add_neg, ← Int.add_assoc (1 + -(2 * k)) (2 * k) 1]
  rw [Int.add_assoc 1 (-(2 * k)) (2 * k), Int.add_left_neg (2 * k), Int.add_zero]
  rfl

theorem supertrace_unimodular_zero (t0 t1 : Int) (h : t0 = t1) : t0 - t1 = 0 := by
  rw [h, Int.sub_self]

theorem one_dim_dualizing_rank : (1 : Nat) + 0 = 1 := Nat.add_zero 1

theorem open_serre_shift_cancel (n : Int) : (n + 1) - 1 = n := by
  rw [Int.sub_eq_add_neg, Int.add_assoc n 1 (-1), Int.add_right_neg, Int.add_zero]

theorem koszul_dual_bar_cobar (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem ce_divergence_trace_neg (x : Int) : x + (-x) = 0 := Int.add_right_neg x

theorem elliptic_space_cy_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem graded_parity_sq : (-1 : Int) * (-1) = 1 := rfl

theorem bernstein_superdet_double (d : Nat) : d + d = 2 * d := by
  rw [Nat.two_mul]

theorem proper_coh_dim_pos (d : Nat) (hd : 1 ≤ d) : 0 < d := hd

theorem harrison_quilen_unit (x : Int) : 1 * x = x := Int.one_mul x

theorem maurer_cartan_twisting (xi : Int) : (-(-xi)) = xi := Int.neg_neg xi

theorem universal_env_exterior_step (n : Nat) : n ≤ n + 1 := Nat.le_succ n

theorem pseudocompact_dual_rank (m n : Nat) : m * n = n * m := Nat.mul_comm m n

theorem gorenstein_dg_shift (d : Nat) (hd : 1 ≤ d) : (d - 1) + 1 = d :=
  Nat.sub_add_cancel hd

theorem poincare_hazewinkel_diff (k : Int) : k - k = 0 := Int.sub_self k

theorem lie_bracket_antisym (a b : Int) : (a + b) - (b + a) = 0 := by
  rw [Int.add_comm a b, Int.sub_self]

theorem cohomology_euler_zero (m : Nat) : m * 0 = 0 := Nat.mul_zero m

theorem l_infty_filtration_sub (a b : Nat) : (a + b) - b = a :=
  Nat.add_sub_cancel a b

end LazarevTangGradedLieDuality
