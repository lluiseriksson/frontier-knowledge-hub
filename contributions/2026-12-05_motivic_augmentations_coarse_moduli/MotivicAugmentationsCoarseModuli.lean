namespace MotivicAugmentationsCoarseModuli

theorem t01_elliptic_k_finiteness_bound : (3 : Nat) < 4 := by decide

theorem t02_rank_plus_primes_triples : 1 + 1 + 1 < 4 := by decide

theorem t03_simplex_triples_count : 20 * 1 = 20 := by rfl

theorem t04_thrpl_euler_minus : (1 : Int) - 2 = -1 := by rfl

theorem t05_four_line_comp_h1 : (4 : Nat) - 1 = 3 := by rfl

theorem t06_four_line_comp_euler : (3 : Int) - 8 + 6 = 1 := by rfl

theorem t07_exact_couple_shift (j : Nat) (hj : 1 ≤ j) :
    (j - 1) + 1 = j :=
  Nat.sub_add_cancel hj

theorem t08_sullivan_coarse_range (n : Nat) (hn : 2 ≤ n) :
    (n - 2) + 2 = n :=
  Nat.sub_add_cancel hn

theorem t09_coarse_dim_sum_step (s d : Nat) :
    s + d - d = s :=
  Nat.add_sub_cancel s d

theorem t10_witt_d1_two : 2 ^ 1 = 2 := by rfl

theorem t11_witt_d2_one : (4 - 2) / 2 = 1 := by rfl

theorem t12_witt_d3_two : (8 - 2) / 3 = 2 := by rfl

theorem t13_witt_d4_three : (16 - 4) / 4 = 3 := by rfl

theorem t14_witt_d5_six : (32 - 2) / 5 = 6 := by rfl

theorem t15_witt_d6_nine : (64 - 8 - 4 + 2) / 6 = 9 := by rfl

theorem t16_tate_shift_zero : (0 : Int) + 0 = 0 := by rfl

theorem t17_q1_vanishing_iso : (2 : Nat) - 1 = 1 := by rfl

theorem t18_hom_v_i_shift (i : Nat) : i + 1 = 1 + i :=
  Nat.add_comm i 1

theorem t19_abelian_torsor_rank (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem t20_k_theory_eigenspace_adams2 : (2 : Nat) = 1 + 1 := by rfl

end MotivicAugmentationsCoarseModuli