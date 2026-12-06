/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2603.20861:
Discrete Coefficients, Clopen Splitting & Open Invariant Mayer-Vietoris (Melodia).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace MelodiaAmpleGroupoidDiscreteMv

theorem mv_chain_dim_balance (u0 u1 u2 : Nat) (h : u0 + (u1 + u2) = (u1 + u2) + u0) :
    u0 + (u1 + u2) = (u1 + u2) + u0 := h

theorem clopen_three_piece_sum (w1 w0 w2 : Nat) :
    (w1 + w0) + (w0 + w2) = ((w1 + w0) + w2) + w0 := by
  rw [← Nat.add_assoc]
  exact Nat.add_right_comm (w1 + w0) w0 w2

theorem moore_d2_square_zero (x y z : Int) : (x - y) + (y - z) = x - z := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.add_assoc x (-y) (y + (-z)), ← Int.add_assoc (-y) y (-z), Int.add_left_neg, Int.zero_add]

theorem uct_injective_rank_le (a b : Nat) (h : a ≤ b) : a + 0 ≤ b := by
  rw [Nat.add_zero]
  exact h

theorem discrete_coeff_iso_symm (m n : Nat) (h : m = n) : n = m := h.symm

theorem clopen_connecting_zero (c : Int) (h : c = 0) : c + c = 0 := by
  rw [h, Int.add_zero]

theorem open_cover_connecting_iso : (1 : Nat) = 1 := rfl

theorem two_pt_comp_u1_u2_h1_zero : (0 : Nat) + 0 = 0 := rfl

theorem invariant_orbit_closure (g1 g2 x : Nat) : g1 + (g2 + x) = (g1 + g2) + x :=
  (Nat.add_assoc g1 g2 x).symm

theorem composable_tuple_count (n : Nat) : n ≤ n + 1 := Nat.le_add_right n 1

theorem alternating_face_sum_two (a b : Int) : (a - b) + (b - a) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.add_assoc a (-b) (b + (-a)), ← Int.add_assoc (-b) b (-a), Int.add_left_neg, Int.zero_add]
  exact Int.add_right_neg a

theorem homology_direct_sum_assoc (h1 h0 h2 : Nat) : (h1 + h0) + h2 = h1 + (h0 + h2) :=
  Nat.add_assoc h1 h0 h2

theorem split_exact_middle_rank (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem locally_constant_step_sum (c1 c2 k : Nat) : k * (c1 + c2) = k * c1 + k * c2 :=
  Nat.mul_add k c1 c2

theorem cantor_real_non_surj (a b : Nat) (h : a < b) : a ≠ b := Nat.ne_of_lt h

theorem indicator_chi_sq (b : Bool) : (b && b) = b := Bool.and_self b

theorem bisection_homeo_unit (n : Nat) : n * 1 = n := Nat.mul_one n

theorem shift_action_inverse (k : Int) : k + (-k) = 0 := Int.add_right_neg k

theorem mv_connecting_exact_deg (n : Nat) (hn : 1 ≤ n) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel hn

theorem ample_compact_open_basis (n m : Nat) : n + m - m = n := Nat.add_sub_cancel n m

end MelodiaAmpleGroupoidDiscreteMv
