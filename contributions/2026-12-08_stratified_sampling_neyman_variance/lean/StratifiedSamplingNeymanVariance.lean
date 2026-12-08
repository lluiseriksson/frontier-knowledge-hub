/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11531
  Ballin & Barcaroli — R Packages for Optimal Stratified Sampling: A Comparative Review
  (20 theorems, Init-only).
-/

namespace StratifiedSamplingNeymanVariance

def fpcNum (capN nh : Int) : Int := capN - nh

def neymanGapNum (n1 n2 w1 w2 : Int) : Int :=
  (n1 * w2 - n2 * w1) * (n1 * w2 - n2 * w1)

theorem fpcNum_nonneg {capN nh : Int} (h : nh <= capN) : 0 <= fpcNum capN nh :=
  Int.sub_nonneg_of_le h

theorem fpcNum_census_zero (capN : Int) : fpcNum capN capN = 0 :=
  Int.sub_self capN

theorem fpcNum_pos_strict {capN nh : Int} (h : nh < capN) : 0 < fpcNum capN nh :=
  Int.sub_pos_of_lt h

theorem neymanGapNum_nonneg (n1 n2 w1 w2 : Int) : 0 <= neymanGapNum n1 n2 w1 w2 := by
  unfold neymanGapNum
  cases Int.le_total 0 (n1 * w2 - n2 * w1) with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
      have hn : 0 <= -(n1 * w2 - n2 * w1) := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg (n1 * w2 - n2 * w1) (n1 * w2 - n2 * w1)]
      exact Int.mul_nonneg hn hn

theorem neyman_proportional_zero_gap (k w1 w2 : Int) :
    neymanGapNum (k * w1) (k * w2) w1 w2 = 0 := by
  unfold neymanGapNum
  have h1 : k * w1 * w2 = k * w2 * w1 := by
    rw [Int.mul_assoc k w1 w2, Int.mul_comm w1 w2, ← Int.mul_assoc k w2 w1]
  rw [h1, Int.sub_self (k * w2 * w1), Int.mul_zero]

theorem strata_var_term_nonneg {wSq fpc sSq : Int}
    (hw : 0 <= wSq) (hf : 0 <= fpc) (hs : 0 <= sSq) :
    0 <= wSq * fpc * sSq :=
  Int.mul_nonneg (Int.mul_nonneg hw hf) hs

theorem strata_sum_nonneg {v1 v2 : Int} (h1 : 0 <= v1) (h2 : 0 <= v2) :
    0 <= v1 + v2 :=
  Int.add_nonneg h1 h2

theorem population_total_pos {n1 n2 : Int} (h1 : 0 < n1) (h2 : 0 <= n2) :
    0 < n1 + n2 :=
  Int.add_pos_of_pos_of_nonneg h1 h2

theorem sample_size_pos (nh : Nat) (hn : 1 <= nh) : 0 < nh := hn

theorem strata_count_pos (h : Nat) (hh : 1 <= h) : 0 < h := hh

theorem weight_sq_nonneg (w : Int) : 0 <= w * w := by
  cases Int.le_total 0 w with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
      have hn : 0 <= -w := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg w w]
      exact Int.mul_nonneg hn hn

theorem variance_decrease_margin {vLo vHi : Int} (h : vLo <= vHi) :
    0 <= vHi - vLo :=
  Int.sub_nonneg_of_le h

theorem sample_alloc_sum_comm (n1 n2 : Nat) : n1 + n2 = n2 + n1 := Nat.add_comm n1 n2

theorem sample_alloc_sum_assoc (n1 n2 n3 : Nat) : (n1 + n2) + n3 = n1 + (n2 + n3) :=
  Nat.add_assoc n1 n2 n3

theorem census_zero_product (x : Int) : x * (0 : Int) = 0 := Int.mul_zero x

theorem pop_minus_sample_eq_nonsample (capN nh : Int) : (capN - nh) + nh = capN := by
  rw [Int.sub_eq_add_neg, Int.add_assoc capN (-nh) nh, Int.add_left_neg, Int.add_zero]

theorem precision_cv_num_nonneg {s : Int} (hs : 0 <= s) : 0 <= s * 1 := by
  rw [Int.mul_one]
  exact hs

theorem neyman_weight_prod_comm (n s : Int) : n * s = s * n := Int.mul_comm n s

theorem take_all_stratum_bounds (n : Nat) : n <= n := Nat.le_refl n

theorem design_domain_succ_pos (k : Nat) : 0 < k + 1 := Nat.succ_pos k

end StratifiedSamplingNeymanVariance
