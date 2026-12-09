-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace LightRfCartAnova

def cartAnovaGainNum (k n diff : Int) : Int := k * (n - k) * (diff * diff)

theorem anova_gain_nonneg (k n diff : Int) (hk : 0 <= k) (hkn : k <= n) :
    0 <= cartAnovaGainNum k n diff := by
  unfold cartAnovaGainNum
  have sq_nonneg : ∀ t : Int, 0 <= t * t := by
    intro t
    cases Int.le_total 0 t with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
        have hn : 0 <= -t := Int.neg_nonneg_of_nonpos h
        have hsq : (-t) * (-t) = t * t := Int.neg_mul_neg t t
        rw [← hsq]
        exact Int.mul_nonneg hn hn
  exact Int.mul_nonneg (Int.mul_nonneg hk (Int.sub_nonneg.mpr hkn)) (sq_nonneg diff)

theorem anova_zero_at_equal_means (k n : Int) :
    cartAnovaGainNum k n 0 = 0 := by
  unfold cartAnovaGainNum
  rw [Int.mul_zero, Int.mul_zero]

theorem anova_zero_at_left_boundary (n diff : Int) :
    cartAnovaGainNum 0 n diff = 0 := by
  unfold cartAnovaGainNum
  rw [Int.zero_mul, Int.zero_mul]

theorem anova_zero_at_right_boundary (n diff : Int) :
    cartAnovaGainNum n n diff = 0 := by
  unfold cartAnovaGainNum
  rw [Int.sub_self, Int.mul_zero, Int.zero_mul]

theorem anova_symmetric_split (k n diff : Int) :
    cartAnovaGainNum (n - k) n diff = cartAnovaGainNum k n diff := by
  unfold cartAnovaGainNum
  have hsub : n - (n - k) = k := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg,
      ← Int.add_assoc, Int.add_right_neg, Int.zero_add]
  rw [hsub, Int.mul_comm (n - k) k]

theorem anova_sign_flip_invariance (k n diff : Int) :
    cartAnovaGainNum k n (-diff) = cartAnovaGainNum k n diff := by
  unfold cartAnovaGainNum
  rw [Int.neg_mul_neg]

theorem split_weight_quarter_bound (k n : Int) :
    4 * (k * (n - k)) <= n * n := by
  have hd : n * n - 4 * (k * (n - k)) = (n - 2 * k) * (n - 2 * k) := by
    have h4k : (2 * k) * (2 * k) = 4 * (k * k) := by
      have hf : (4 : Int) = 2 * 2 := by decide
      rw [hf]; simp only [Int.mul_assoc, Int.mul_left_comm]
    have h2 : n * (2 * k) + (2 * k) * n = 4 * (k * n) := by
      rw [Int.mul_comm n (2 * k), ← Int.two_mul ((2 * k) * n), Int.mul_assoc 2 k n,
        ← Int.mul_assoc 2 2 (k * n)]
      have hf : (2 : Int) * 2 = 4 := by decide
      rw [hf]
    have hR : (n - 2 * k) * (n - 2 * k) = n * n + 4 * (k * k) - 4 * (k * n) := by
      have sn : n - 2 * k = n + -(2 * k) := Int.sub_eq_add_neg
      have hsR : n * n + 4 * (k * k) - 4 * (k * n) = n * n + 4 * (k * k) + -(4 * (k * n)) := Int.sub_eq_add_neg
      have hneg : -(n * (2 * k)) + -((2 * k) * n) = -(4 * (k * n)) := by
        rw [← Int.neg_add, h2]
      rw [sn, Int.add_mul, Int.mul_add, Int.mul_add,
        Int.neg_mul_neg, h4k, Int.neg_mul, Int.mul_neg, hsR]
      rw [Int.add_assoc (n * n) (-(n * (2 * k))) (-((2 * k) * n) + 4 * (k * k)),
        ← Int.add_assoc (-(n * (2 * k))) (-((2 * k) * n)) (4 * (k * k)),
        Int.add_comm (-(n * (2 * k)) + -((2 * k) * n)) (4 * (k * k)),
        hneg, ← Int.add_assoc]
    have hL : n * n - 4 * (k * (n - k)) = n * n + 4 * (k * k) - 4 * (k * n) := by
      have s1 : n * n - 4 * (k * n - k * k) = n * n + -(4 * (k * n - k * k)) := Int.sub_eq_add_neg
      have s2 : 4 * (k * n) - 4 * (k * k) = 4 * (k * n) + -(4 * (k * k)) := Int.sub_eq_add_neg
      have s3 : n * n + 4 * (k * k) - 4 * (k * n) = n * n + 4 * (k * k) + -(4 * (k * n)) := Int.sub_eq_add_neg
      rw [Int.mul_sub k n k, s1, Int.mul_sub 4 (k * n) (k * k), s2, s3,
        Int.neg_add, Int.neg_neg,
        Int.add_comm (-(4 * (k * n))) (4 * (k * k)), ← Int.add_assoc]
    rw [hL, hR]
  have sq_nonneg : ∀ t : Int, 0 <= t * t := by
    intro t
    cases Int.le_total 0 t with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
        have hn : 0 <= -t := Int.neg_nonneg_of_nonpos h
        have hsq : (-t) * (-t) = t * t := Int.neg_mul_neg t t
        rw [← hsq]
        exact Int.mul_nonneg hn hn
  exact Int.sub_nonneg.mp (by rw [hd]; exact sq_nonneg (n - 2 * k))

theorem rss_min_iff_gain_max (tss r1 r2 : Int) (h : r1 <= r2) :
    tss - r2 <= tss - r1 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg h) tss

theorem rss_le_tss_of_gain_nonneg (tss rss : Int) (h : 0 <= tss - rss) :
    rss <= tss := Int.sub_nonneg.mp h

def twoGroupRss (rL rR : Int) : Int := rL + rR

theorem two_group_rss_nonneg (rL rR : Int) (hl : 0 <= rL) (hr : 0 <= rR) :
    0 <= twoGroupRss rL rR := Int.add_nonneg hl hr

def weightedSum2 (k1 k2 y1 y2 : Int) : Int := k1 * y1 + k2 * y2

theorem weighted_mean_total_conservation (k1 k2 mu : Int) :
    weightedSum2 k1 k2 mu mu = (k1 + k2) * mu := (Int.add_mul k1 k2 mu).symm

theorem variance_shift_invariance (y mu c : Int) :
    (y + c) - (mu + c) = y - mu := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add,
    Int.add_assoc y c (-mu + -c), Int.add_left_comm c (-mu) (-c),
    Int.add_right_neg c, Int.add_zero]

theorem optimal_gain_monotone_in_diff (k n d1 d2 : Int)
    (hk : 0 <= k) (hkn : k <= n) (hd0 : 0 <= d1) (hd : d1 <= d2) :
    cartAnovaGainNum k n d1 <= cartAnovaGainNum k n d2 := by
  unfold cartAnovaGainNum
  have hkn0 : 0 <= k * (n - k) := Int.mul_nonneg hk (Int.sub_nonneg.mpr hkn)
  have hd02 : 0 <= d2 := Int.le_trans hd0 hd
  have hsq : d1 * d1 <= d2 * d2 :=
    Int.le_trans (Int.mul_le_mul_of_nonneg_left hd hd0) (Int.mul_le_mul_of_nonneg_right hd hd02)
  exact Int.mul_le_mul_of_nonneg_left hsq hkn0

theorem min_leaf_bound_valid (n nMin : Int) (h : 2 * nMin <= n) :
    nMin <= n - nMin := by
  rw [Int.two_mul nMin] at h
  have hs := Int.add_le_add_right h (-nMin)
  have hs0 : n - nMin = n + -nMin := Int.sub_eq_add_neg
  rw [Int.add_assoc nMin nMin (-nMin), Int.add_right_neg nMin, Int.add_zero,
    ← hs0] at hs
  exact hs

theorem normalized_fn_scaling (rss n : Int) (hn : 0 < n) (hr : 0 <= rss) :
    0 <= rss * n := Int.mul_nonneg hr (Int.le_of_lt hn)

theorem constant_target_zero_tss (y c : Int) (h : y = c) :
    (y - c) * (y - c) = 0 := by
  rw [h, Int.sub_self, Int.mul_zero]

theorem subsample_complement_sum (k n : Int) :
    k + (n - k) = n := by
  rw [Int.add_comm k (n - k), Int.sub_add_cancel]

theorem variance_split_two_points (y1 y2 : Int) :
    cartAnovaGainNum 1 2 (y1 - y2) = (y1 - y2) * (y1 - y2) := by
  unfold cartAnovaGainNum
  have h1 : (2 : Int) - 1 = 1 := by decide
  rw [h1, Int.mul_one, Int.one_mul]

theorem weighted_variance_additivity (v1 v2 : Int) (h1 : 0 <= v1) (h2 : 0 <= v2) :
    0 <= v1 + v2 := Int.add_nonneg h1 h2

theorem concrete_cart_anova_5pts :
    cartAnovaGainNum 3 5 6 = 216 := by
  decide

end LightRfCartAnova
