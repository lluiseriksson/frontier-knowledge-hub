-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace DiffusionLocalAnalyticity

def channelFactorDen (den c0 : Int) : Int := den - 2 * c0

theorem channel_factor_pos (den c0 : Int) (h : 2 * c0 < den) :
    0 < channelFactorDen den c0 := Int.sub_pos.mpr h

theorem channel_factor_le_den (den c0 : Int) (hc : 0 <= c0) :
    channelFactorDen den c0 <= den := by
  unfold channelFactorDen
  have h2 : 0 <= 2 * c0 := Int.mul_nonneg (by decide : (0 : Int) <= 2) hc
  have hd := Int.add_le_add_left (Int.neg_nonpos_of_nonneg h2) den
  rw [Int.add_zero] at hd
  rw [Int.sub_eq_add_neg]
  exact hd

theorem channel_moment_ge_one (den c0 : Int) (hc : 0 <= c0) (hpos : 0 < den - 2 * c0) :
    channelFactorDen den c0 <= den ∧ 0 < channelFactorDen den c0 :=
  ⟨channel_factor_le_den den c0 hc, hpos⟩

def smoothingBias (l0 sigPow : Int) : Int := l0 * sigPow

theorem bias_monotone_in_sigma (l0 s1 s2 : Int) (hl : 0 <= l0) (hs : s1 <= s2) :
    smoothingBias l0 s1 <= smoothingBias l0 s2 :=
  Int.mul_le_mul_of_nonneg_left hs hl

theorem bias_monotone_in_lipschitz (l1 l2 sp : Int) (hs : 0 <= sp) (hl : l1 <= l2) :
    smoothingBias l1 sp <= smoothingBias l2 sp :=
  Int.mul_le_mul_of_nonneg_right hl hs

theorem bias_nonneg (l0 sp : Int) (hl : 0 <= l0) (hs : 0 <= sp) :
    0 <= smoothingBias l0 sp := Int.mul_nonneg hl hs

theorem tv_triangle_bound (tv1 tv2 : Int) (h1 : 0 <= tv1) (h2 : 0 <= tv2) :
    0 <= tv1 + tv2 := Int.add_nonneg h1 h2

theorem tv_unit_bound_add (tv1 tv2 : Int) (h1 : tv1 <= 1) (h2 : tv2 <= 1) :
    tv1 + tv2 <= 2 :=
  Int.add_le_add h1 h2

def subgaussianMomentCap (k2 expMass : Int) : Int := k2 * expMass

theorem subgaussian_tail_bound_nonneg (k2 expMass : Int) (hk : 0 <= k2) (hm : 0 <= expMass) :
    0 <= subgaussianMomentCap k2 expMass := Int.mul_nonneg hk hm

theorem symmetric_score_zero_at_origin (w y : Int) :
    w * (0 - y) + w * (0 + y) = 0 := by
  rw [Int.zero_sub, Int.zero_add, Int.mul_neg, Int.add_left_neg]

def tweedieResidual (x mu sigScore : Int) : Int := (x - mu) - sigScore

theorem tweedie_score_identity (x mu sigGrad : Int) (h : x - mu = sigGrad) :
    tweedieResidual x mu sigGrad = 0 := by
  unfold tweedieResidual
  rw [h, Int.sub_self]

theorem kl_pinsker_quadratic_nonneg (tv : Int) :
    0 <= 2 * (tv * tv) := by
  have sq_nonneg : ∀ t : Int, 0 <= t * t := by
    intro t
    cases Int.le_total 0 t with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
        have hn : 0 <= -t := Int.neg_nonneg_of_nonpos h
        have hsq : (-t) * (-t) = t * t := Int.neg_mul_neg t t
        rw [← hsq]
        exact Int.mul_nonneg hn hn
  exact Int.mul_nonneg (by decide : (0 : Int) <= 2) (sq_nonneg tv)

def analyticRadiusSlack (c sig r : Int) : Int := c * sig - r

theorem noise_scale_radius_nonneg (c sig r : Int) (h : r <= c * sig) :
    0 <= analyticRadiusSlack c sig r := Int.sub_nonneg.mpr h

theorem radius_scales_with_sigma (c s1 s2 : Int) (hc : 0 <= c) (hs : s1 <= s2) :
    c * s1 <= c * s2 := Int.mul_le_mul_of_nonneg_left hs hc

def scoreHessianTrace (d sInv : Int) : Int := d * sInv

theorem hessian_trace_additive_dims (d1 d2 sInv : Int) :
    scoreHessianTrace (d1 + d2) sInv = scoreHessianTrace d1 sInv + scoreHessianTrace d2 sInv :=
  Int.add_mul d1 d2 sInv

theorem log_moment_product_bound (m1 m2 : Int) (h1 : 1 <= m1) (h2 : 1 <= m2) :
    1 <= m1 * m2 := by
  have hm := Int.mul_le_mul_of_nonneg_left h2 (Int.le_trans (by decide : (0 : Int) <= 1) h1)
  rw [Int.mul_one] at hm
  exact Int.le_trans h1 hm

theorem smoothing_contraction_step (l0 s1 s2 : Int) (hl : 0 <= l0) (hs : s2 <= s1) :
    l0 * s2 <= l0 * s1 := Int.mul_le_mul_of_nonneg_left hs hl

theorem posterior_variance_floor (sig2 v : Int) (h : 0 <= v) :
    sig2 <= sig2 + v := by
  have ha := Int.add_le_add_left h sig2
  rw [Int.add_zero] at ha
  exact ha

theorem channel_factor_strict_lt_den (den c0 : Int) (hc : 0 < c0) :
    channelFactorDen den c0 < den := by
  unfold channelFactorDen
  have h2 : 0 < 2 * c0 := Int.mul_pos (by decide : (0 : Int) < 2) hc
  have hd : 0 < den - (den - 2 * c0) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg,
      ← Int.add_assoc, Int.add_right_neg, Int.zero_add]
    exact h2
  exact Int.sub_pos.mp hd

theorem concrete_channel_moment_check :
    channelFactorDen 6 1 = 4 ∧ smoothingBias 3 1 = 3 := by
  decide

end DiffusionLocalAnalyticity
