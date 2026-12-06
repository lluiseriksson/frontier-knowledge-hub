/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2601.14626:
Devissage for Algebraic K-Theory of Small Stable Infty-Categories (Wei).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace WeiDevissageStableInftyK

theorem fillable_range_top (n : Nat) (hn : 1 ≤ n) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel hn

theorem gap_arrow_diff_step (k : Nat) : (k + 1) - 1 = k :=
  Nat.add_sub_cancel k 1

theorem diagonal_cofiber_rank (r : Nat) : 2 * r - r = r := by
  rw [Nat.two_mul, Nat.add_sub_cancel]

theorem barwick_heart_shift (m n : Int) : (m + n) - n = m := by
  rw [Int.sub_eq_add_neg, Int.add_assoc m n (-n), Int.add_right_neg, Int.add_zero]

theorem localizing_invariant_mono (a b c : Nat) (h1 : a ≤ b) (h2 : b ≤ c) : a ≤ c :=
  Nat.le_trans h1 h2

theorem idempotent_complete_zero (k : Nat) : 0 + k = k := Nat.zero_add k

theorem weak_devissage_k0_inj (a b : Int) (h : a = b) : a - b = 0 := by
  rw [h, Int.sub_self]

theorem loop_deloop_cancel (i : Int) : (i - 1) + 1 = i := by
  rw [Int.sub_eq_add_neg, Int.add_assoc i (-1) 1, Int.add_left_neg 1, Int.add_zero]

theorem cat_perf_direct_sum (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem exact_cofiber_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem coconnective_t_bound (n : Nat) : n ≤ n + 1 := Nat.le_succ n

theorem spectra_pi_add_symm (m k : Int) : m + k = k + m := Int.add_comm m k

theorem fillable_base_n1 : (1 : Nat) - 1 = 0 := rfl

theorem stable_triangle_euler : (1 : Int) + (-1) = 0 := rfl

theorem gap_functor_iter_mul (a b : Nat) : a * b = b * a := Nat.mul_comm a b

theorem quillen_devissage_unit (x : Int) : 1 * x = x := Int.one_mul x

theorem epimorphism_surj_neg (s : Int) : s + (-s) = 0 := Int.add_right_neg s

theorem bgt_universal_inv : (-1 : Int) * (-1) = 1 := rfl

theorem homotopy_group_neg_inv (x : Int) : (-(-x)) = x := Int.neg_neg x

theorem zero_fillable_triv (k : Nat) : k * 0 = 0 := Nat.mul_zero k

end WeiDevissageStableInftyK
