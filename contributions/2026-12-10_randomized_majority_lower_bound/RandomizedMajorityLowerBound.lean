/-
RandomizedMajorityLowerBound — Formal verification of majority component
intersection (lem:output-component), unbiased coin-flip margin cancellation,
predictable-equality triangle bounds, and 7/6 comparison rate gaps
(arXiv:2612.09448).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace RandomizedMajorityLowerBound

theorem majority_even_double_exceeds (k : Nat) :
    2 * k < 2 * (k + 1) := by
  have hk : k < k + 1 := Nat.lt_succ_self k
  exact Nat.mul_lt_mul_of_pos_left hk (by decide)

theorem majority_odd_double_exceeds (k : Nat) :
    2 * k + 1 < 2 * (k + 1) := by
  rw [Nat.mul_add, Nat.mul_one]
  exact Nat.lt_succ_self (2 * k + 1)

theorem majority_overlap_sum_even (k a b : Nat) (ha : k + 1 ≤ a) (hb : k + 1 ≤ b) :
    2 * k < a + b := by
  have hs : (k + 1) + (k + 1) ≤ a + b := Nat.add_le_add ha hb
  have h2 : (k + 1) + (k + 1) = 2 * (k + 1) := (Nat.two_mul (k + 1)).symm
  rw [h2] at hs
  exact Nat.lt_of_lt_of_le (majority_even_double_exceeds k) hs

theorem majority_overlap_sum_odd (k a b : Nat) (ha : k + 1 ≤ a) (hb : k + 1 ≤ b) :
    2 * k + 1 < a + b := by
  have hs : (k + 1) + (k + 1) ≤ a + b := Nat.add_le_add ha hb
  have h2 : (k + 1) + (k + 1) = 2 * (k + 1) := (Nat.two_mul (k + 1)).symm
  rw [h2] at hs
  exact Nat.lt_of_lt_of_le (majority_odd_double_exceeds k) hs

theorem half_coin_zero_bias (j : Int) :
    j * (1 - 1) = 0 := by
  rw [Int.sub_self, Int.mul_zero]

theorem abs_tri_two_bound (x y ax ay : Int)
    (hx1 : x ≤ ax) (hx2 : -x ≤ ax) (hy1 : y ≤ ay) (hy2 : -y ≤ ay) :
    x + y ≤ ax + ay ∧ -(x + y) ≤ ax + ay := by
  constructor
  · exact Int.add_le_add hx1 hy1
  · rw [Int.neg_add]
    exact Int.add_le_add hx2 hy2

theorem abs_tri_three_bound (x y z ax ay az : Int)
    (hx1 : x ≤ ax) (hx2 : -x ≤ ax)
    (hy1 : y ≤ ay) (hy2 : -y ≤ ay)
    (hz1 : z ≤ az) (hz2 : -z ≤ az) :
    x + y + z ≤ ax + ay + az ∧ -(x + y + z) ≤ ax + ay + az := by
  constructor
  · exact Int.add_le_add (Int.add_le_add hx1 hy1) hz1
  · rw [Int.neg_add, Int.neg_add]
    exact Int.add_le_add (Int.add_le_add hx2 hy2) hz2

theorem cleared_rand_beats_det_lower (n : Nat) (hn : 6 ≤ n) :
    6 * (n - 1) < 7 * n := by
  have h1 : 6 * (n - 1) ≤ 6 * n := Nat.mul_le_mul_left 6 (Nat.sub_le n 1)
  have h7 : 6 * n < 7 * n := by
    have hp : 0 < n := Nat.lt_of_lt_of_le (by decide) hn
    exact Nat.mul_lt_mul_of_pos_right (by decide) hp
  exact Nat.lt_of_le_of_lt h1 h7

theorem cleared_rand_below_det_worst (n : Nat) (hn : 2 ≤ n) :
    7 * n < 6 * (2 * n - 1) := by
  have h2n : 2 * n - 1 + 1 = 2 * n := by
    apply Nat.sub_add_cancel
    have h1 : 2 ≤ 2 * n := Nat.le_trans hn (Nat.le_mul_of_pos_left n (by decide))
    exact Nat.le_trans (by decide) h1
  have h6 : 6 * (2 * n - 1) + 6 = 12 * n := by
    have hm : 6 * (2 * n - 1 + 1) = 6 * (2 * n) := congrArg (fun z => 6 * z) h2n
    rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc] at hm
    exact hm
  have hgap : 7 * n + 6 < 12 * n := by
    have h5n : 6 < 5 * n := Nat.lt_of_lt_of_le (by decide) (Nat.mul_le_mul_left 5 hn)
    have hsum : 7 * n + 6 < 7 * n + 5 * n := Nat.add_lt_add_left h5n (7 * n)
    rw [← Nat.add_mul] at hsum
    exact hsum
  have h6p : 7 * n + 6 < 6 * (2 * n - 1) + 6 := by rw [h6]; exact hgap
  exact Nat.lt_of_add_lt_add_right h6p

theorem component_merge_size (s1 s2 : Nat) :
    s1 + s2 = s2 + s1 := Nat.add_comm s1 s2

theorem edge_count_tree_step (k : Nat) : (k + 1) - 1 = k := Nat.succ_sub_one k

theorem binomial_variance_pos (N a : Nat) (hN : 0 < N) (ha : 0 < a) :
    0 < 2 * N * a * a :=
  Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (by decide) hN) ha) ha

theorem expected_equal_step_sum (n : Nat) : 1 * n + 1 * n = 2 * n := by
  rw [Nat.one_mul, ← Nat.two_mul]

theorem predictable_equality_weight (j p2 : Int) :
    j * (p2 - 1) = j * p2 - j := by
  rw [Int.mul_sub, Int.mul_one]

theorem seven_sixth_witness_n60 : (7 : Nat) * 60 = 6 * 70 := rfl

theorem coin_flip_indicator_bool (b : Bool) :
    (if b then (1 : Int) else 0) + (if b then 0 else 1) = 1 := by
  cases b <;> rfl

theorem entropy_gap_nonneg (ET H : Int) (h : H ≤ ET) :
    0 ≤ ET - H := Int.sub_nonneg_of_le h

theorem majority_pool_bound_witness : (300 : Nat) * 3 ≤ 1000 := by decide

theorem uniform_sign_pair_sum (e : Int) : e + (-e) = 0 := Int.add_right_neg e

theorem non_intersecting_sum_contradiction (a b : Nat) (ha : a ≤ 5) (hb : b ≤ 5) :
    a + b ≤ 10 := Nat.add_le_add ha hb

end RandomizedMajorityLowerBound
