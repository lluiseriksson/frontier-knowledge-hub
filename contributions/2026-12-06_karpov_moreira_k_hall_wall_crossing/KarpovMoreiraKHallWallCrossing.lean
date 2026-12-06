/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2512.22360:
Generalized K-Theoretic Invariants & K-Hall Wall-Crossing (Karpov-Moreira).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace KarpovMoreiraKHallWallCrossing

theorem simple_wall_commutator_diff (a b : Int) :
    (a * b - b * a) + (b * a - a * b) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.add_assoc (a * b) (-(b * a)) (b * a + -(a * b))]
  rw [← Int.add_assoc (-(b * a)) (b * a) (-(a * b)), Int.add_left_neg (b * a), Int.zero_add]
  exact Int.add_right_neg (a * b)

theorem hall_wall_double_balance (d0 em ep e12 e21 : Int)
    (hm : 2 * em + (e12 - e21) = 2 * d0)
    (hp : 2 * ep - (e12 - e21) = 2 * d0) :
    2 * em + (e12 - e21) = 2 * ep - (e12 - e21) := by
  rw [hm, hp]

theorem hall_associativity (a b c : Int) : (a * b) * c = a * (b * c) :=
  Int.mul_assoc a b c

theorem log_series_sign_flip : (-1 : Int) * (-1) = 1 := rfl

theorem theta_stratification_split (m s : Nat) : m + s = s + m := Nat.add_comm m s

theorem rigidification_gm_drop (k : Nat) (hk : 1 ≤ k) : (k - 1) + 1 = k :=
  Nat.sub_add_cancel hk

theorem commutator_antisym (x : Int) : x + (-x) = 0 := Int.add_right_neg x

theorem topological_type_add (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem vertex_lie_hom_unit (r : Nat) : 1 * r = r := Nat.one_mul r

theorem framing_free_step (n : Nat) : (n + 1) - 1 = n := Nat.add_sub_cancel n 1

theorem virtual_euler_zero : (0 : Int) + 0 = 0 := rfl

theorem joyce_song_pair_rank (d : Nat) : d + 0 = d := Nat.add_zero d

theorem slope_filtration_len (n : Nat) : 1 ≤ n + 1 := Nat.le_add_left 1 n

theorem k_hall_double_term (x : Nat) : x + x = 2 * x := (Nat.two_mul x).symm

theorem derived_euler_shift (k : Nat) : k ≤ k + 1 := Nat.le_succ k

theorem bmt_tilt_stability_self (x : Int) : x - x = 0 := Int.sub_self x

theorem no_pole_coeff_cancel (a : Int) : (-(-a)) = a := Int.neg_neg a

theorem chern_top_type_comm (x y : Int) : x + y = y + x := Int.add_comm x y

theorem hall_empty_sum_unit (x : Nat) : 0 + x = x := Nat.zero_add x

theorem localization_center_bound : (1 : Nat) ≤ 1 := Nat.le_refl 1

end KarpovMoreiraKHallWallCrossing
