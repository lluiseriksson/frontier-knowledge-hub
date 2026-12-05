namespace MixedTateMotivesNumberFields

theorem t01_borel_weight_to_h1 (n : Nat) (hn : 1 ≤ n) :
    (2 * n - 1) - (2 * n - 2) = 1 := by
  have h2 : 2 ≤ 2 * n := Nat.mul_le_mul_left 2 hn
  have hm : 2 * n = (2 * n - 2) + 2 := (Nat.sub_add_cancel h2).symm
  have h1 : 2 * n - 1 = (2 * n - 2) + 1 := by
    rw [hm, ← Nat.add_assoc (2 * n - 2) 1 1]
    exact Nat.add_sub_cancel ((2 * n - 2) + 1) 1
  rw [h1, Nat.add_comm (2 * n - 2) 1]
  exact Nat.add_sub_cancel 1 (2 * n - 2)

theorem t02_st_drop_twice (n : Nat) : 2 * (n - 1) = 2 * n - 2 := by
  cases n with
  | zero => rfl
  | succ k =>
    rw [Nat.add_sub_cancel k 1, Nat.mul_add 2 k 1, Nat.add_sub_cancel (2 * k) 2]

theorem t03_tits_sphere_dim (n : Nat) (hn : 2 ≤ n) :
    (n - 2) + 2 = n :=
  Nat.sub_add_cancel hn

theorem t04_field_deg_split (r1 r2 : Nat) :
    (r1 + 2 * r2) - (r1 + r2) = r2 := by
  rw [Nat.two_mul r2, ← Nat.add_assoc r1 r2 r2, Nat.add_comm (r1 + r2) r2]
  exact Nat.add_sub_cancel r2 (r1 + r2)

theorem t05_field_deg_even_split (r1 r2 : Nat) :
    (r1 + 2 * r2) - r2 = r1 + r2 := by
  rw [Nat.two_mul r2, ← Nat.add_assoc r1 r2 r2]
  exact Nat.add_sub_cancel (r1 + r2) r2

theorem t06_zagier_lines_2n (n : Nat) : n + n = 2 * n :=
  (Nat.two_mul n).symm

theorem t07_euler_q_pi_exp (n : Nat) : n * (1 - 0) = n :=
  Nat.mul_one n

theorem t08_slope2_bound_slope (n : Nat) : 2 * n + 0 = 2 * n :=
  Nat.add_zero (2 * n)

theorem t09_binom_period4_step (n : Nat) : (n + 4) % 4 = n % 4 := by
  calc (n + 4) % 4 = (n + 4 * 1) % 4 := by rw [Nat.mul_one 4]
    _ = n % 4 := Nat.add_mul_mod_self_left n 4 1

theorem t10_cobracket_wedge_two : (2 : Nat) * 1 = 2 := by rfl

theorem t11_borel_odd_k3_dim (r1 r2 : Nat) : r1 + r2 = r2 + r1 :=
  Nat.add_comm r1 r2

theorem t12_borel_min_n2 : (1 : Nat) < 2 := by decide

theorem t13_gln_bidegree_sum (n : Nat) : n + (2 * n - 1) = 3 * n - 1 ∨ n = 0 := by
  cases n with
  | zero => right; rfl
  | succ k =>
    left
    have h2 : 1 ≤ 2 * (k + 1) := by
      have hk : 1 ≤ k + 1 := Nat.succ_le_succ (Nat.zero_le k)
      exact Nat.le_trans (by decide : 1 ≤ 2 * 1) (Nat.mul_le_mul_left 2 hk)
    have h3 : 1 ≤ 3 * (k + 1) := by
      have hk : 1 ≤ k + 1 := Nat.succ_le_succ (Nat.zero_le k)
      exact Nat.le_trans (by decide : 1 ≤ 3 * 1) (Nat.mul_le_mul_left 3 hk)
    have hmul : (k + 1) + (2 * (k + 1) - 1) + 1 = 3 * (k + 1) := by
      calc (k + 1) + (2 * (k + 1) - 1) + 1
          = (k + 1) + ((2 * (k + 1) - 1) + 1) := Nat.add_assoc _ _ _
        _ = (k + 1) + 2 * (k + 1) := by rw [Nat.sub_add_cancel h2]
        _ = 1 * (k + 1) + 2 * (k + 1) := by rw [Nat.one_mul (k + 1)]
        _ = (1 + 2) * (k + 1) := (Nat.add_mul 1 2 (k + 1)).symm
        _ = 3 * (k + 1) := rfl
    calc (k + 1) + (2 * (k + 1) - 1)
        = ((k + 1) + (2 * (k + 1) - 1) + 1) - 1 := (Nat.add_sub_cancel _ 1).symm
      _ = 3 * (k + 1) - 1 := by rw [hmul]

theorem t14_motivic_tannakian_assoc (a b c : Nat) : a + b + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem t15_rognes_rank_shift (n : Nat) : (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

theorem t16_goncharov_cocycle_sign_n1 : (-1 : Int) ^ (1 - 1) = 1 := by rfl

theorem t17_goncharov_cocycle_sign_n2 : (-1 : Int) ^ (2 - 1) = -1 := by rfl

theorem t18_det_period_size (d : Nat) : 0 ≤ d * d := Nat.zero_le (d * d)

theorem t19_cluster_grass_dim (n : Nat) : n + n = 2 * n := (Nat.two_mul n).symm

theorem t20_tate_depth_filter (a b : Nat) : a + b - b = a :=
  Nat.add_sub_cancel a b

end MixedTateMotivesNumberFields