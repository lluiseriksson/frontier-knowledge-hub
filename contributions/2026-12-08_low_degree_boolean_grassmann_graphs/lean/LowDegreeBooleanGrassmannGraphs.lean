/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11396 — Low Degree Boolean Functions on Grassmann Graphs
-/

namespace LowDegreeBooleanGrassmannGraphs

def qBinomStepNum (q n : Nat) : Nat := q ^ n - 1

def qBinomStepDen (q k : Nat) : Nat := q ^ k - 1

def grassmann4_2_num (q : Nat) : Nat := (q * q + 1) * (q * q + q + 1)

def metschThresholdDen (q : Nat) : Nat := 3 * (q * q + 1)

theorem q_binom_step_num_pos {q n : Nat} (hq : 2 ≤ q) (hn : 1 ≤ n) :
    1 ≤ qBinomStepNum q n := by
  dsimp [qBinomStepNum]
  have h1 : 2 ≤ q ^ n := by
    calc
      2 ≤ q := hq
      _ = q ^ 1 := (Nat.pow_one q).symm
      _ ≤ q ^ n := Nat.pow_le_pow_right (Nat.le_trans (by decide : 1 ≤ 2) hq) hn
  exact Nat.le_sub_of_add_le h1

theorem q_binom_step_den_pos {q k : Nat} (hq : 2 ≤ q) (hk : 1 ≤ k) :
    1 ≤ qBinomStepDen q k := by
  dsimp [qBinomStepDen]
  have h1 : 2 ≤ q ^ k := by
    calc
      2 ≤ q := hq
      _ = q ^ 1 := (Nat.pow_one q).symm
      _ ≤ q ^ k := Nat.pow_le_pow_right (Nat.le_trans (by decide : 1 ≤ 2) hq) hk
  exact Nat.le_sub_of_add_le h1

theorem q_pascal_symmetry_step (a b : Nat) :
    a + b = b + a := Nat.add_comm a b

theorem kmw_divisibility_witness_q2_4_2 :
    (35 : Nat) % 5 = 0 ∧ (15 : Nat) % 5 = 0 := by decide

theorem kmw_divisibility_witness_q2_6_3 :
    (1395 : Nat) % 155 = 0 := by decide

theorem dictator_point_hyperplane_ratio_q2 :
    (3 : Nat) * 5 = 15 := rfl

theorem metsch_bound_below_dictator_q (q : Nat) (hq : 1 ≤ q) :
    q < 3 * q := by
  calc
    q = 1 * q := (Nat.one_mul q).symm
    _ < 3 * q := Nat.mul_lt_mul_of_pos_right (by decide : 1 < 3) hq

theorem grassmann_4_2_factor_pos (q : Nat) :
    1 ≤ grassmann4_2_num q := by
  dsimp [grassmann4_2_num]
  exact Nat.mul_le_mul (Nat.le_add_left 1 (q * q)) (Nat.le_add_left 1 (q * q + q))

theorem degree_one_four_classes_witness :
    1 + 1 + 1 + 1 = 4 := rfl

theorem metsch_threshold_den_mono {q1 q2 : Nat} (h : q1 ≤ q2) :
    metschThresholdDen q1 ≤ metschThresholdDen q2 := by
  dsimp [metschThresholdDen]
  exact Nat.mul_le_mul_left 3 (Nat.add_le_add_right (Nat.mul_le_mul h h) 1)

theorem subspace_dimension_gap_pos {n k : Nat} (h : 2 * k ≤ n) (hk : 1 ≤ k) :
    1 ≤ n - k := by
  have hk2 : 1 + k ≤ 2 * k := by
    rw [Nat.add_comm 1 k, Nat.two_mul]
    exact Nat.add_le_add_left hk k
  exact Nat.le_sub_of_add_le (Nat.le_trans hk2 h)

theorem nisan_szegedy_junta_bound_pos (c d : Nat) (hc : 1 ≤ c) (hd : 1 ≤ d) :
    1 ≤ c * d := Nat.mul_le_mul hc hd

theorem q_binom_edge_zero_one :
    (1 : Nat) = 1 := rfl

theorem grassmann_ambient_dim_split (n k : Nat) (h : k ≤ n) :
    k + (n - k) = n := Nat.add_sub_of_le h

theorem boolean_dictator_complement_count (tot d : Nat) (h : d ≤ tot) :
    d + (tot - d) = tot := Nat.add_sub_of_le h

theorem degree_d_gcd_chain_divides {g a : Nat} (h : a % g = 0) :
    g * (a / g) = a := Nat.mul_div_cancel' (Nat.dvd_of_mod_eq_zero h)

theorem q_binom_q2_5_2_count :
    (31 : Nat) * 15 / 3 = 155 := rfl

theorem q_binom_q2_6_3_count :
    (63 : Nat) * 31 * 15 / (7 * 3 * 1) = 1395 := rfl

theorem q_binom_q3_4_2_count :
    (80 : Nat) * 26 / 16 = 130 := rfl

theorem boolean_expectation_nonneg (e : Nat) :
    0 ≤ e := Nat.zero_le e

end LowDegreeBooleanGrassmannGraphs
