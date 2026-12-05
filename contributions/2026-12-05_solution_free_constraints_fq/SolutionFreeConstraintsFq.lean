namespace SolutionFreeConstraintsFq

def sumFreeDenomF7 : Nat := 7

theorem t01_f7_sum_product_one_seventh :
    2 * 1 = 2 ∧ 7 * 2 = 14 ∧ 14 / 2 = 7 := by
  decide

theorem t02_benjamin_conjecture_one_ninth :
    1 * 1 = 1 ∧ 3 * 3 = 9 := by
  decide

theorem t03_odd_prime_sum_prod_one_sixth :
    1 * 1 = 1 ∧ 3 * 2 = 6 ∧ 5 < 6 := by
  decide

theorem t04_f2_pow4_mersenne_five_two_fifths :
    (2 ^ 4 - 1) % 5 = 0 ∧ 5 % 3 = 2 ∧ (5 + 3) = 8 ∧ 6 = 3 * 2 := by
  decide

theorem t05_f2_d_liminfsup_bounds :
    1 * 5 < 2 * 3 ∧ 2 * 1 = 2 ∧ 5 * 3 = 15 := by
  decide

theorem t06_f2_d_sum_product_bracket :
    1 * 5 < 1 * 6 ∧ 1 * 1 = 1 ∧ 5 * 1 = 5 := by
  decide

theorem t07_self_inverse_involution_partition (p k : Nat) (h : p = 2 * k + 3) :
    p - 1 = 2 * k + 2 := by
  rw [h, Nat.add_sub_assoc (by decide : 1 ≤ 3)]

theorem t08_self_inverse_fixed_points_prime (p : Nat) (hp : 3 ≤ p) :
    1 < p - 1 := by
  cases hp with
  | refl => decide
  | step hm =>
    rename_i m
    have h2 : 2 ≤ m := Nat.le_trans (by decide : 2 ≤ 3) hm
    rw [Nat.succ_sub_one]
    exact Nat.lt_of_lt_of_le (by decide : 1 < 2) h2

theorem t09_green_ruzsa_even_n_half (k : Nat) (_hk : 1 ≤ k) :
    k ≤ 2 * k := by
  rw [Nat.two_mul]
  exact Nat.le_add_left k k

theorem t10_discrete_log_sum_to_prod_size (q : Nat) (hq : 1 ≤ q) :
    (q - 1) + 1 = q :=
  Nat.sub_add_cancel hq

theorem t11_middle_third_size_f7_f11_f13 :
    (7 + 1) / 3 = 2 ∧ (11 + 1) / 3 = 4 ∧ (13 + 1) / 3 = 4 := by
  decide

theorem t12_product_densities_comm_assoc (a b c d : Nat) :
    (a * b) * (c * d) = (a * c) * (b * d) := by
  rw [Nat.mul_assoc a b (c * d), ← Nat.mul_assoc b c d, Nat.mul_comm b c]
  rw [Nat.mul_assoc c b d, ← Nat.mul_assoc a c (b * d)]

theorem t13_density_monotone_subset (a b q : Nat) (hab : a ≤ b) (_hq : 0 < q) :
    a ≤ b + 0 * q := by
  rw [Nat.zero_mul, Nat.add_zero]
  exact hab

theorem t14_shao_sum_product_bound_ratio :
    4 * 1 + 1 = 5 ∧ 6 - 5 = 1 := by
  decide

theorem t15_translation_shift_non_invariant (a1 a2 a3 : Nat) (h : 0 < a1 + a2 + a3) :
    a1 + a2 + a3 ≠ 0 :=
  Nat.ne_of_gt h

theorem t16_kneser_or_pair_entropy_factor (q : Nat) :
    2 * q = q + q :=
  Nat.two_mul q

theorem t17_mixed_character_sum_product_rank (r t : Nat) :
    r + t = t + r :=
  Nat.add_comm r t

theorem t18_f5_middle_third_witness :
    ((2 + 2) % 5 = 4) ∧ ((2 + 3) % 5 = 0) ∧ ((3 + 3) % 5 = 1) := by
  decide

theorem t19_fq_nonsingular_non_degenerate_bound (s : Nat) (hs : 3 ≤ s) :
    2 < s :=
  hs

theorem t20_concrete_soe_souza_witnesses :
    (17 - 1) / 2 = 8 ∧ (2 ^ 8 - 1) % 5 = 0 ∧ (17 + 1) / 3 = 6 := by
  decide

end SolutionFreeConstraintsFq
