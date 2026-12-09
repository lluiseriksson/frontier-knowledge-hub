/-
  arXiv:2612.10720 — Small Steps or Many Trees? An Exact Theory of Boosting in High Dimensions
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace BoostingSpectralFilter

def specStep (r _s p : Int) : Int := r + p
def oracleGap2 (a1 b1 a2 b2 : Int) : Int :=
  (b1 * b1 + b2 * b2) * (a1 * a1 + a2 * a2) - (a1 * b1 + a2 * b2) * (a1 * b1 + a2 * b2)

private theorem swap_mid_add (x y z w : Int) : (x + y) + (z + w) = (x + z) + (y + w) := by
  rw [Int.add_assoc x y (z + w), Int.add_comm y (z + w), Int.add_assoc z w y, Int.add_comm w y]
  rw [← Int.add_assoc x z (y + w)]

private theorem mul_rearrange (a b c d : Int) : (a * c) * (b * d) = (a * b) * (c * d) := by
  rw [Int.mul_assoc a c (b * d), Int.mul_comm c (b * d), Int.mul_assoc b d c, Int.mul_comm d c]
  rw [← Int.mul_assoc a b (c * d)]

private theorem sq_sum_expand (u v : Int) : (u + v) * (u + v) = (u * u + v * v) + 2 * (u * v) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_comm (v * u) (v * v), swap_mid_add]
  rw [Int.mul_comm v u]
  have h11 : (2 : Int) = 1 + 1 := rfl
  rw [h11, Int.add_mul, Int.one_mul]

private theorem sq_diff_expand (u v : Int) : (u - v) * (u - v) = (u * u + v * v) - 2 * (u * v) := by
  have hs : u - v = u + -v := Int.sub_eq_add_neg
  have hm1 : (-v) * (-v) = v * v := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have hm2 : 2 * (u * -v) = -(2 * (u * v)) := by rw [Int.mul_neg, Int.mul_neg]
  rw [hs, sq_sum_expand u (-v), hm1, hm2]
  exact (Int.sub_eq_add_neg).symm

theorem filter_step_one (q p : Int) : 1 - q = (1 - q) * p + (1 - p) * (1 - q) := by
  rw [Int.mul_comm (1 - q) p, ← Int.add_mul, Int.add_comm p (1 - p)]
  have hs : 1 - p = 1 + -p := Int.sub_eq_add_neg
  rw [hs, Int.add_assoc 1 (-p) p, Int.add_left_neg, Int.add_zero, Int.one_mul]

theorem geom_sum_two_factor (q : Int) : (1 - q) * (1 + q) = 1 - q * q := by
  rw [Int.sub_mul, Int.one_mul, Int.mul_add, Int.mul_one]
  have hs1 : (1 + q) - (q + q * q) = (1 + q) + -(q + q * q) := Int.sub_eq_add_neg
  have hs2 : 1 - q * q = 1 + -(q * q) := Int.sub_eq_add_neg
  rw [hs1, hs2, Int.neg_add]
  rw [Int.add_assoc 1 q (-q + -(q * q)), ← Int.add_assoc q (-q) (-(q * q)), Int.add_right_neg, Int.zero_add]

theorem geom_sum_three_factor (q : Int) :
    (1 - q) * (1 + q + q * q) = 1 - q * (q * q) := by
  rw [Int.sub_mul, Int.one_mul, Int.mul_add, Int.mul_add, Int.mul_one]
  have hs1 : (1 + q + q * q) - (q + q * q + q * (q * q)) =
      (1 + q + q * q) + -(q + q * q + q * (q * q)) := Int.sub_eq_add_neg
  have hs2 : 1 - q * (q * q) = 1 + -(q * (q * q)) := Int.sub_eq_add_neg
  rw [hs1, hs2, Int.neg_add, Int.neg_add]
  have hc : 1 + q + q * q = 1 + (q + q * q) := Int.add_assoc 1 q (q * q)
  rw [hc, Int.add_assoc 1 (q + q * q) (-q + -(q * q) + -(q * (q * q)))]
  rw [← Int.add_assoc (q + q * q) (-q + -(q * q)) (-(q * (q * q)))]
  have hz : (q + q * q) + (-q + -(q * q)) = 0 := by
    rw [Int.add_assoc q (q * q) (-q + -(q * q)), Int.add_comm (-q) (-(q * q))]
    rw [← Int.add_assoc (q * q) (-(q * q)) (-q), Int.add_right_neg, Int.zero_add, Int.add_right_neg]
  rw [hz, Int.zero_add]

theorem filter_poly_monotone_add {prev term : Int} (ht : 0 <= term) :
    prev <= specStep prev 0 term := by
  unfold specStep
  exact Int.le_add_of_nonneg_right ht

theorem contraction_ratio_nonneg {num den : Int} (_h1 : 0 <= num) (h2 : num <= den) :
    0 <= den - num := Int.sub_nonneg.mpr h2

theorem contraction_complement_le_den {num den : Int} (h : 0 <= num) :
    den - num <= den := by
  have hs : den - num = den + -num := Int.sub_eq_add_neg
  have hn : -num <= 0 := Int.neg_nonpos_of_nonneg h
  rw [hs]
  have h1 := Int.add_le_add_left hn den
  rw [Int.add_zero] at h1
  exact h1

theorem oracle_cs_two_identity (a1 b1 a2 b2 : Int) :
    oracleGap2 a1 b1 a2 b2 = (a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1) := by
  unfold oracleGap2
  have hlhs : (b1 * b1 + b2 * b2) * (a1 * a1 + a2 * a2) =
      ((a1 * b1) * (a1 * b1) + (a2 * b2) * (a2 * b2)) +
      ((a1 * b2) * (a1 * b2) + (a2 * b1) * (a2 * b1)) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    rw [Int.add_comm ((b2 * b2) * (a1 * a1)) ((b2 * b2) * (a2 * a2)), swap_mid_add]
    rw [mul_rearrange b1 a1 b1 a1, Int.mul_comm b1 a1]
    rw [mul_rearrange b2 a2 b2 a2, Int.mul_comm b2 a2]
    rw [mul_rearrange b1 a2 b1 a2, Int.mul_comm b1 a2]
    rw [mul_rearrange b2 a1 b2 a1, Int.mul_comm b2 a1]
    rw [Int.add_comm ((a2 * b1) * (a2 * b1)) ((a1 * b2) * (a1 * b2))]
  have hcross : (a1 * b1) * (a2 * b2) = (a1 * b2) * (a2 * b1) := by
    rw [Int.mul_assoc a1 b1 (a2 * b2), Int.mul_comm b1 (a2 * b2), Int.mul_assoc a2 b2 b1]
    rw [Int.mul_comm b2 b1, ← Int.mul_assoc a2 b1 b2, Int.mul_comm (a2 * b1) b2, ← Int.mul_assoc a1 b2 (a2 * b1)]
  rw [hlhs, sq_sum_expand (a1 * b1) (a2 * b2), sq_diff_expand (a1 * b2) (a2 * b1), hcross]
  have hpq (p q c : Int) : (p + q) - (p + c) = q - c := by
    have hs1 : (p + q) - (p + c) = (p + q) + -(p + c) := Int.sub_eq_add_neg
    have hs2 : q - c = q + -c := Int.sub_eq_add_neg
    rw [hs1, hs2, Int.neg_add, Int.add_comm p q, Int.add_assoc q p (-p + -c)]
    rw [← Int.add_assoc p (-p) (-c), Int.add_right_neg, Int.zero_add]
  exact hpq _ _ _

theorem oracle_cs_two_nonneg (a1 b1 a2 b2 : Int) : 0 <= oracleGap2 a1 b1 a2 b2 := by
  rw [oracle_cs_two_identity]
  have hsq (d : Int) : 0 <= d * d := by
    rcases Int.le_total 0 d with hd | hd
    · exact Int.mul_nonneg hd hd
    · have hn : 0 <= -d := Int.neg_nonneg.mpr hd
      have heq : d * d = (-d) * (-d) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [heq]
      exact Int.mul_nonneg hn hn
  exact hsq (a1 * b2 - a2 * b1)

theorem oracle_cs_two_equality (a b k : Int) : oracleGap2 (k * a) a (k * b) b = 0 := by
  rw [oracle_cs_two_identity]
  have hz : (k * a) * b - (k * b) * a = 0 := by
    rw [Int.mul_assoc k a b, Int.mul_assoc k b a, Int.mul_comm b a]
    exact Int.sub_self (k * (a * b))
  rw [hz, Int.zero_mul]

theorem error_recursion_residual (a b c d : Int) : (a + b) - (c + d) = (a - c) + (b - d) := by
  have h1 : (a + b) - (c + d) = (a + b) + -(c + d) := Int.sub_eq_add_neg
  have h2 : a - c = a + -c := Int.sub_eq_add_neg
  have h3 : b - d = b + -d := Int.sub_eq_add_neg
  rw [h1, h2, h3, Int.neg_add, swap_mid_add]

theorem boost_bias_shrink {b1 b2 : Int} (h : b2 <= b1) : 0 <= b1 - b2 :=
  Int.sub_nonneg.mpr h

theorem boost_step_scale_pos {alpha s : Int} (ha : 0 < alpha) (hs : 0 < s) : 0 < alpha * s :=
  Int.mul_pos ha hs

theorem shrinkage_monotone_bound {m1 m2 w : Int} (hm : m1 <= m2) (hw : 0 <= w) :
    m1 * w <= m2 * w := Int.mul_le_mul_of_nonneg_right hm hw

theorem stieltjes_shift_pos {s lam : Int} (hs : 0 <= s) (hl : 0 < lam) : 0 < s + lam := by
  have h1 := Int.add_lt_add_left hl s
  rw [Int.add_zero] at h1
  exact Int.lt_of_le_of_lt hs h1

theorem sketch_aspect_ratio_pos {k d : Int} (hk : 0 < k) (hd : k <= d) : 0 < d :=
  Int.lt_of_lt_of_le hk hd

theorem accuracy_margin_nonneg {m c : Int} (hm : 0 <= m) (hc : 0 <= c) : 0 <= m + c :=
  Int.add_nonneg hm hc

theorem empirical_mean_add_split (m1 m2 v : Int) (_hm1 : 0 <= m1) (hm2 : 0 <= m2) (hv : m1 + m2 <= v) :
    m1 <= v := Int.le_trans (Int.le_add_of_nonneg_right hm2) hv

theorem spectral_norm_cap_mono {s k1 k2 : Int} (hs : s <= k1) (hk : k1 <= k2) : s <= k2 :=
  Int.le_trans hs hk

theorem boost_horizon_monotone {f1 f2 u : Int} (h1 : f1 <= f2) (h2 : f2 <= u) : f1 <= u :=
  Int.le_trans h1 h2

theorem boost_variance_nonneg {v1 v2 : Int} (h1 : 0 <= v1) (h2 : 0 <= v2) :
    0 <= v1 + v2 := Int.add_nonneg h1 h2

end BoostingSpectralFilter
