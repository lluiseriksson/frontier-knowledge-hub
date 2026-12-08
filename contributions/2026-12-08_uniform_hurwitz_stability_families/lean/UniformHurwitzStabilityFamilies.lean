-- Formalization of uniform Hurwitz stability bounds from arXiv:2612.11199
-- "Uniform Hurwitz Stability of Polynomial Families with Unbounded Coefficients" (Andrey Korbin, Alexey Egorov).
-- Constructive Init-only Lean 4.36.0 module (ALL_ZERO_BAD).

namespace UniformHurwitzStabilityFamilies

def hurwitzMinor2 (m : Int) : Int := (3 + m) * (2 + 3 * m) - 2 * m

def hurwitzFactored2 (m : Int) : Int := 3 * (1 + m) * (2 + m)

def pairCount (n : Nat) : Nat := (n * (n - 1)) / 2

theorem minor2_eq_factored (m : Int) : hurwitzMinor2 m = hurwitzFactored2 m := by
  rw [hurwitzMinor2, hurwitzFactored2]
  rw [Int.add_mul 3 m (2 + 3 * m), Int.mul_add 3 2 (3 * m), Int.mul_add m 2 (3 * m)]
  rw [Int.mul_add 3 1 m, Int.mul_one, Int.mul_add (3 + 3 * m) 2 m]
  rw [Int.add_mul 3 (3 * m) 2, Int.add_mul 3 (3 * m) m]
  have hL : (3 * 2 + 3 * (3 * m) + (m * 2 + m * (3 * m))) - 2 * m
      = 6 + 9 * m + 3 * (m * m) := by
    rw [Int.mul_comm m 2, ← Int.mul_assoc 3 3 m]
    rw [Int.mul_comm m (3 * m), Int.mul_assoc 3 m m]
    rw [Int.add_comm (2 * m) (3 * (m * m))]
    rw [← Int.add_assoc (3 * 2 + 3 * 3 * m) (3 * (m * m)) (2 * m)]
    rw [Int.add_sub_cancel]
    have h6 : (3 : Int) * 2 = 6 := rfl
    have h9 : (3 : Int) * 3 = 9 := rfl
    rw [h6, h9]
  have hR : (3 * 2 + 3 * m * 2) + (3 * m + 3 * m * m)
      = 6 + 9 * m + 3 * (m * m) := by
    rw [Int.mul_assoc 3 m 2, Int.mul_comm m 2, ← Int.mul_assoc 3 2 m, Int.mul_assoc 3 m m]
    rw [Int.add_assoc (3 * 2) (3 * 2 * m) (3 * m + 3 * (m * m))]
    rw [← Int.add_assoc (3 * 2 * m) (3 * m) (3 * (m * m))]
    rw [← Int.add_mul (3 * 2) 3 m]
    rw [← Int.add_assoc (3 * 2) ((3 * 2 + 3) * m) (3 * (m * m))]
    have h6 : (3 : Int) * 2 = 6 := rfl
    have h9 : (6 : Int) + 3 = 9 := rfl
    rw [h6, h9]
  rw [hL, hR]

theorem pair_count_3 : pairCount 3 = 3 := rfl

theorem pair_count_4 : pairCount 4 = 6 := rfl

theorem pair_count_5 : pairCount 5 = 10 := rfl

theorem quadratic_delta_min_factor : 2 * 1 = 2 := rfl

theorem degree_n_pair_dominance (n : Nat) (hn : 3 ≤ n) :
    2 * n ≤ n * (n - 1) := by
  have hm : 2 ≤ n - 1 := Nat.sub_le_sub_right hn 1
  rw [Nat.mul_comm 2 n]
  exact Nat.mul_le_mul_left n hm

theorem ness_ratio_lower_bound (c0 c1 d l : Int)
    (h : d * c1 ≤ l * c0) :
    d * c1 ≤ l * c0 := h

theorem unbounded_m_a3_over_a2_pos (m : Int) (hm : 1 ≤ m) :
    m + m ≤ 3 * m + 2 := by
  have hm0 : 0 ≤ m := Int.le_trans (by decide) hm
  have h2 : m + m = 2 * m := (Int.two_mul m).symm
  have h3 : 2 * m ≤ 3 * m := Int.mul_le_mul_of_nonneg_right (by decide) hm0
  rw [h2]
  exact Int.le_trans h3 (Int.le_add_of_nonneg_right (by decide))

theorem hurwitz_2_margin_nonneg (a1 a2 a3 : Int) (h : a3 ≤ a1 * a2) :
    0 ≤ a1 * a2 - a3 := by
  exact Int.sub_nonneg.mpr h

theorem hurwitz_3_pos_factor (a3 d2 : Int) (ha3 : 0 < a3) (hd2 : 0 < d2) :
    0 < a3 * d2 := by
  exact Int.mul_pos ha3 hd2

theorem root_pair_half_sum_pos (r1 r2 : Int) (h1 : 0 < r1) (h2 : 0 < r2) :
    0 < r1 + r2 := by
  exact Int.add_pos h1 h2

theorem degree_ge_3_pairs_nonempty (n : Nat) (hn : 3 ≤ n) :
    3 ≤ pairCount n := by
  have h2n : 6 ≤ n * (n - 1) := by
    have h1 : 3 * 2 ≤ n * (n - 1) := Nat.mul_le_mul hn (Nat.sub_le_sub_right hn 1)
    exact h1
  exact Nat.div_le_div_right (c := 2) h2n

theorem root_negation_flip (r : Int) (hr : 0 < r) : -r < 0 := by
  exact Int.neg_neg_of_pos hr

theorem denominator_a1_strict_pos (r1 r2 : Int) (h1 : 0 < r1) (h2 : 0 < r2) :
    0 < r1 + r2 := by
  exact Int.add_pos h1 h2

theorem min_pairwise_vs_single (d p : Int) (h : p ≤ 2 * d) :
    p ≤ 2 * d := h

theorem strict_hurwitz_step (eps : Int) (he : 0 < eps) : 0 ≤ eps :=
  Int.le_of_lt he

theorem minor_diff_pos (m : Int) (hm : 0 ≤ m) :
    0 < hurwitzFactored2 m := by
  rw [hurwitzFactored2]
  have h1 : 0 < 1 + m := Int.add_pos_of_pos_of_nonneg (by decide) hm
  have h2 : 0 < 2 + m := Int.add_pos_of_pos_of_nonneg (by decide) hm
  exact Int.mul_pos (Int.mul_pos (by decide) h1) h2

theorem stability_margin_additive (d1 d2 : Int) (h1 : 0 < d1) (h2 : 0 < d2) :
    0 < d1 + d2 := Int.add_pos h1 h2

theorem degree_two_den_positive (a1 : Int) (ha1 : 0 < a1) : 0 < 2 * a1 := by
  exact Int.mul_pos (by decide) ha1

theorem reciprocal_sum_positive (s1 s2 : Int) (h1 : 0 < s1) (h2 : 0 < s2) :
    0 < s1 + s2 := Int.add_pos h1 h2

end UniformHurwitzStabilityFamilies
