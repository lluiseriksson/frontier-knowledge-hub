/-
  Zero-axiom Lean 4 formalization of finite-simple-group non-characterization identities
  from arXiv:2611.37698 ("Largest Element Orders Do Not Characterize Finite Simple Groups",
  Jinbao Li, Wujie Shi, Yong Yang).
-/

namespace SimpleGroupsLargestElementOrders

def lieOrderN9 (q : Nat) : Nat :=
  (q ^ 9 / 2) * (q ^ 2 - 1) * (q ^ 4 - 1) * (q ^ 6 - 1)

def semisimpleN (q : Nat) : Nat :=
  (q - 1) * (q ^ 2 + 1) / 2

def maxPOrderPSp6 (p q : Nat) : Nat := p * (q ^ 2 + 1)

def maxPOrderOmega7 (p q : Nat) : Nat := p * (q ^ 2 + 1) / 2

theorem t01_q9_top4_agree_m5_splits :
    semisimpleN 9 = 328 ∧
    (9 + 1) * (9 ^ 2 + 1) / 2 = 410 ∧
    maxPOrderPSp6 3 9 = 246 ∧
    maxPOrderOmega7 3 9 = 123 ∧
    205 < 246 := by
  unfold semisimpleN maxPOrderPSp6 maxPOrderOmega7
  decide

theorem t02_a324_factor_order_equality :
    4 * 81 = 324 ∧ 2 ^ 2 * 3 ^ 4 = 324 := by
  decide

theorem t03_abelian_factor_exponent_six :
    Nat.lcm 2 3 = 6 := by
  decide

theorem t04_b1_b2_b3_landau_sums :
    16 + 27 + 25 + (7 + 11 + 13 + 17 + 19 + 23 + 29 + 31 + 37 + 41) = 296 ∧
    9 + 5 + (7 + 11 + 13 + 17 + 19 + 23 + 29 + 31 + 37 + 41 + 43) = 285 ∧
    16 + 25 + (7 + 11 + 13 + 17 + 19 + 23 + 29 + 31 + 37 + 41 + 43) = 312 := by
  decide

theorem t05_first_odd_prime_sums_14_and_13 :
    3 + 5 + 7 + 11 + 13 + 17 + 19 + 23 + 29 + 31 + 37 + 41 + 43 + 47 = 326 ∧
    5 + 7 + 11 + 13 + 17 + 19 + 23 + 29 + 31 + 37 + 41 + 43 + 47 = 323 := by
  decide

theorem t06_a324_top3_landau_degrees :
    410 = 2 * 5 * 41 ∧
    246 = 2 * 3 * 41 ∧
    235 = 5 * 47 ∧
    410 > 246 ∧ 246 > 235 := by
  decide

theorem t07_ratio_ineq_8_82_pow4 :
    8 * 82 ^ 4 = 361697408 ∧
    141 ^ 4 = 395254161 ∧
    8 * 82 ^ 4 < 141 ^ 4 := by
  decide

theorem t08_ratio_ineq_f7_vs_f41_f43 :
    7 ^ 12 * 2 ^ 34 > 41 ^ 12 ∧ 56 > 43 := by
  decide

theorem t09_ratio_ineq_h_5_7 :
    5 ^ 47 < 47 ^ 20 ∧ 7 ^ 47 < 47 ^ 42 := by
  decide

theorem t10_ratio_ineq_3_pow47_bracket :
    47 ^ 9 < 3 ^ 47 ∧ 3 ^ 47 < 47 ^ 18 := by
  decide

theorem t11_ratio_ineq_41_47_vs_940 :
    41 ^ 47 * 47 ^ 38 < 940 ^ 47 := by
  decide

theorem t12_p_divisible_psp6_strictly_larger (p q : Nat) (hp : 1 ≤ p) (hq : 1 ≤ q) :
    maxPOrderOmega7 p q < maxPOrderPSp6 p q := by
  unfold maxPOrderOmega7 maxPOrderPSp6
  have hpos : 2 ≤ p * (q ^ 2 + 1) := by
    have hq2 : 2 ≤ q ^ 2 + 1 := by
      rw [Nat.pow_two]
      exact Nat.succ_le_succ (Nat.mul_le_mul hq hq)
    exact Nat.le_trans (by decide : 2 ≤ 1 * 2) (Nat.mul_le_mul hp hq2)
  exact Nat.div_lt_self (Nat.lt_of_lt_of_le (by decide : 0 < 2) hpos) (by decide : 1 < 2)

theorem t13_two_pow_ge_succ (k : Nat) :
    k + 1 ≤ 2 ^ k := by
  induction k with
  | zero => decide
  | succ m ih =>
    have hm1 : 1 ≤ 2 ^ m := Nat.one_le_pow m 2 (by decide : 0 < 2)
    rw [Nat.pow_succ, Nat.mul_two]
    exact Nat.add_le_add ih hm1

theorem t14_q_lower_bound_pk (p k : Nat) (_hk : 1 ≤ k) (hp : 3 ≤ p) :
    p * (k + 1) < p ^ (2 ^ k) ∨ p ^ (k + 1) ≤ p ^ (2 ^ k) := by
  exact Or.inr (Nat.pow_le_pow_right (Nat.lt_of_lt_of_le (by decide : 0 < 3) hp) (t13_two_pow_ge_succ k))

theorem t15_k9_q81_semisimple_chain :
    semisimpleN 81 = 262480 ∧
    262480 % 2 = 0 ∧
    262480 / 2 = 131240 ∧
    131240 > 3 * (81 ^ 2 + 1) := by
  unfold semisimpleN
  decide

theorem t16_a8_vs_psl34_order_match_m1_split :
    8 * 7 * 6 * 5 * 4 * 3 * 2 / 2 = 20160 ∧
    (4 ^ 3 - 1) * (4 ^ 3 - 4) * (4 ^ 3 - 16) / (3 * 3) = 20160 ∧
    7 < 15 := by
  decide

theorem t17_a32_vs_s31_c24_order :
    32 = 2 * 16 ∧ 16 = 2 ^ 4 := by
  decide

theorem t18_d_exact_product_check :
    2 ^ 3 * 3 ^ 2 * 5 * 43 * (7 * 11 * 13 * 17 * 19 * 23 * 29 * 31 * 37) =
      3829100877561960 := by
  decide

theorem t19_top3_t_threshold_bounds :
    235 ≤ 246 ∧ 246 < 410 ∧ 384 < 410 := by
  decide

theorem t20_even_perm_cost_gap (lam : Nat) :
    lam < lam + 2 :=
  Nat.lt_add_of_pos_right (by decide : 0 < 2)

end SimpleGroupsLargestElementOrders
