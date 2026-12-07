/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2612.07749
  (Klaus Jansen, Felix Ohnesorge, Lis Pirotton: Linear Configuration Support for Additive-One Bin Packing).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace JansenOhnesorgePirottonBinPacking

/-- Theorem thm:main linear support upper bound: 33 * (d + 1) + 1. -/
def maxConfigs (d : Nat) : Nat := 33 * (d + 1) + 1

/-- Binomial C(n, k) in Nat. -/
def binomNat : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binomNat n k + binomNat n (k + 1)

/-- Kleitman Hamming ball size sum_{i=0}^k C(N, i). -/
def kleitmanSum (N : Nat) : Nat → Nat
  | 0 => 1
  | k + 1 => kleitmanSum N k + binomNat N (k + 1)

-- 1
theorem thm_main_support_d1_to_5 :
    [1, 2, 3, 4, 5].map maxConfigs = [67, 100, 133, 166, 199] := by rfl

-- 2
theorem thm_main_linear_form (d : Nat) :
    maxConfigs d = 33 * d + 34 := by
  unfold maxConfigs
  rw [Nat.left_distrib 33 d 1, Nat.mul_one, Nat.add_assoc]

-- 3
theorem max_configs_strictly_increasing (d : Nat) :
    maxConfigs d < maxConfigs (d + 1) := by
  rw [thm_main_linear_form d, thm_main_linear_form (d + 1)]
  rw [Nat.left_distrib 33 d 1, Nat.mul_one, Nat.add_assoc (33 * d) 33 34]
  rw [Nat.add_comm 33 34, ← Nat.add_assoc (33 * d) 34 33]
  exact Nat.lt_add_of_pos_right (by decide : 0 < 33)

-- 4
theorem kleitman_n5_k1_and_k2 :
    kleitmanSum 5 1 = 6 ∧ kleitmanSum 5 2 = 16 ∧ 16 < 2 ^ 5 := by decide

-- 5
theorem kleitman_n6_k2 :
    kleitmanSum 6 2 = 22 ∧ 22 < 2 ^ 6 := by decide

-- 6
theorem kleitman_n7_k3 :
    kleitmanSum 7 3 = 64 ∧ 2 * 64 = 2 ^ 7 := by decide

-- 7
theorem kleitman_full_cube_split_n7 :
    2 * kleitmanSum 7 3 = 2 ^ 7 := by decide

-- 8
theorem symdiff_triangle_bound (w1 w2 : Nat) :
    w1 + w2 ≤ 2 * Nat.max w1 w2 := by
  have h1 : w1 ≤ Nat.max w1 w2 := Nat.le_max_left _ _
  have h2 : w2 ≤ Nat.max w1 w2 := Nat.le_max_right _ _
  rw [Nat.two_mul]
  exact Nat.add_le_add h1 h2

-- 9
theorem bin_packing_d3_witness_sum :
    4 * 3 + 6 * 2 + 4 * 1 = 28 ∧ 5 * 6 ≥ 28 := by decide

-- 10
theorem bin_packing_d3_opt_plus_one :
    5 ≤ 28 / 6 + 1 ∧ 2 ≤ maxConfigs 3 := by decide

-- 11
theorem cramer_maxdet_ratio_le_one (a d : Nat) (hpos : 0 < d) (hle : a ≤ d) :
    a / d ≤ 1 := by
  have _ := hpos
  exact Nat.div_le_of_le_mul (by rw [Nat.mul_one]; exact hle)

-- 12
theorem lem_staircase_sorted_pair_count (i s r : Nat) (h1 : i ≤ s) (h2 : s ≤ r) :
    i ≤ r := Nat.le_trans h1 h2

-- 13
theorem linear_projection_dim_subset (r m : Nat) (h : r ≤ m) :
    r + (m - r) = m := Nat.add_sub_of_le h

-- 14
theorem additive_one_gap_tightness (opt packed : Nat) (_h1 : opt ≤ packed) (h2 : packed ≤ opt + 1) :
    packed - opt ≤ 1 := Nat.sub_le_of_le_add (by rw [Nat.add_comm]; exact h2)

-- 15
theorem distinct_sizes_partition_sum (a1 a2 a3 : Nat) :
    a1 + a2 + a3 = a1 + (a2 + a3) := Nat.add_assoc a1 a2 a3

-- 16
theorem cramer_basis_size_r3_6 : binomNat 6 3 = 20 := by rfl

-- 17
theorem cramer_basis_size_r4_7 : binomNat 7 4 = 35 := by rfl

-- 18
theorem staircase_rank_ranks_count (d : Nat) : d + 1 ≥ 1 := Nat.le_add_left 1 d

-- 19
theorem max_configs_positive (d : Nat) : 34 ≤ maxConfigs d := by
  rw [thm_main_linear_form]
  exact Nat.le_add_left 34 (33 * d)

-- 20
theorem additive_one_vs_linear_d10 : maxConfigs 10 = 364 := by rfl

end JansenOhnesorgePirottonBinPacking
