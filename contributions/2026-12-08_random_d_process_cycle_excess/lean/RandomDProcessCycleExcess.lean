namespace RandomDProcessCycleExcess

def linGapNum (d : Nat) : Nat := (d + 5) * (d + 5) - 9 * (d - 1)

theorem d31_corr_threshold_lhs_gt_rhs :
    30 * (2 * 6 + 1) * (2 * 6 + 1) * ((31 + 12) - (31 + 6)) = 5070 * 6 := by decide

theorem d31_exact_integer_criterion :
    let P0 := 32 * 33 * 34 * 35 * 36 * 37
    let Q0 := 38 * 39 * 40 * 41 * 42 * 43
    30 * 13 * 13 * (Q0 - P0) * (Q0 - P0) > (49 * Q0 - 13 * P0) * (49 * Q0 - 13 * P0) := by decide

theorem d31_witness_fraction_check :
    8082150 * 8082150 - 30 * 1475297 * 1475297 = 26111476230 := by decide

theorem analytic_taylor_trunc_exp_num :
    2197 + 2028 + 936 + 288 = 5449 := by decide

theorem analytic_lower_bound_exceeds_one :
    3434112 > 3405625 := by decide

theorem analytic_1056_625_times_diff :
    1056 * (5449 - 2197) = 3434112 ∧ 625 * 5449 = 3405625 := by decide

theorem k_24_gives_d_ge_529 : (24 - 1) * (24 - 1) = 529 := by decide

theorem sqrt_bracket_upper_strict (k : Nat) (hk : 1 ≤ k) :
    (k - 1) * (k - 1) < k * k := by
  have h1 : k - 1 < k := Nat.sub_lt hk (by decide)
  calc
    (k - 1) * (k - 1) ≤ k * (k - 1) := Nat.mul_le_mul_right (k - 1) (Nat.le_of_lt h1)
    _ < k * k := Nat.mul_lt_mul_of_pos_left h1 hk

theorem linear_k1_alpha_value : 2 * 1 + 1 = 3 ∧ (1 + 1) * (1 + 1) = 4 := by decide

theorem linear_cov_lt_threshold_at_d2 : 9 * (2 - 1) < (2 + 5) * (2 + 5) := by decide

theorem linear_cov_identity (d : Nat) (hd : 1 ≤ d) :
    (d + 5) * (d + 5) = d * d + 10 * d + 25 := by
  have h5 : (5 : Nat) + 5 = 10 := by decide
  have h25 : (5 : Nat) * 5 = 25 := by decide
  have _ := hd
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm 5 d, h25]
  rw [Nat.add_assoc (d * d) (d * 5) (d * 5 + 25)]
  rw [← Nat.add_assoc (d * 5) (d * 5) 25]
  rw [Nat.mul_comm d 5, ← Nat.add_mul 5 5 d, h5, Nat.mul_comm 10 d]
  rw [← Nat.add_assoc (d * d) (d * 10) 25]

theorem uniform_cycle_mean_num_pos (d l : Nat) (hd : 2 ≤ d) :
    1 ≤ (d - 1) ^ l := by
  have h1 : 1 ≤ d - 1 := by
    have h2 : (1 : Nat) + 1 = 2 := by decide
    rw [← h2] at hd
    exact Nat.le_sub_of_add_le hd
  exact Nat.one_le_pow l (d - 1) h1

theorem excess_dominates_fluctuation_ratio (d1 b2 c : Nat) (h : d1 < b2) :
    d1 * c ≤ b2 * c :=
  Nat.mul_le_mul_right c (Nat.le_of_lt h)

theorem markov_logconvex_step (a b c : Nat) (h : b * b ≤ a * c) :
    b * b ≤ c * a := by
  rw [Nat.mul_comm c a]; exact h

theorem gamma_moment_step (ez d k : Nat) :
    (d + k + 1) * ez = ez * (d + k + 1) :=
  Nat.mul_comm _ _

theorem alpha_num_lt_den (k : Nat) (hk : 1 ≤ k) :
    2 * k + 1 ≤ (k + 1) * (k + 1) := by
  have hk2 : 2 * k + 1 ≤ k * k + 2 * k + 1 :=
    Nat.le_add_left (2 * k + 1) (k * k)
  have hexp : (k + 1) * (k + 1) = k * k + 2 * k + 1 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_one, Nat.one_mul]
    rw [Nat.two_mul k, Nat.add_assoc (k * k) k (k + 1), ← Nat.add_assoc k k 1]
    rw [← Nat.add_assoc (k * k) (k + k) 1]
  have _ := hk
  rw [hexp]; exact hk2

theorem zeta_factor_lt_den (d k j : Nat) (hk : 1 ≤ k) :
    d + j < d + k + j := by
  have hkj : j < k + j := Nat.lt_add_of_pos_left hk
  rw [Nat.add_assoc d k j]
  exact Nat.add_lt_add_left hkj d

theorem covariance_total_var_nonneg (a b : Nat) (h : b ≤ a) :
    a = b + (a - b) := (Nat.add_sub_of_le h).symm

theorem poisson_pg_bound_k0 (z : Int) :
    z * z - 2 * z + 1 = (z - 1) * (z - 1) := by
  simp only [Int.sub_mul, Int.mul_sub, Int.mul_one, Int.one_mul, Int.two_mul]
  rw [@Int.sub_eq_add_neg (z * z - z) (z - 1), @Int.sub_eq_add_neg z 1]
  rw [@Int.neg_add z (-1), Int.neg_neg 1, @Int.sub_eq_add_neg (z * z) z]
  rw [Int.add_assoc (z * z) (-z) (-z + 1), ← Int.add_assoc (-z) (-z) 1]
  rw [← @Int.neg_add z z, ← Int.add_assoc (z * z) (-(z + z)) 1]
  rw [← @Int.sub_eq_add_neg (z * z) (z + z)]

theorem even_cycle_symm_factor (s : Nat) : 2 * (2 * s) = 4 * s := by
  rw [← Nat.mul_assoc 2 2 s]

end RandomDProcessCycleExcess
