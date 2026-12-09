-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace L0L1StochasticComplexity

theorem heavy_tail_p2_bound (v : Int) (hv : 0 <= v) :
    v + v * v <= 2 * v * (1 + v) := by
  rw [Int.mul_add, Int.mul_one, Int.mul_assoc 2 v v, Int.two_mul v, Int.two_mul (v * v)]
  have hv2 : 0 <= v + v * v := Int.add_nonneg hv (Int.mul_nonneg hv hv)
  have hz := Int.add_le_add_left hv2 (v + v * v)
  rw [Int.add_zero] at hz
  have hre : (v + v * v) + (v + v * v) = (v + v) + (v * v + v * v) := by
    simp only [Int.add_assoc, Int.add_left_comm]
  rw [hre] at hz
  exact hz

theorem power_four_step (sp : Int) (h : 0 <= sp) :
    2 * sp <= 4 * sp := by
  have hle : (2 : Int) <= 4 := by decide
  exact Int.mul_le_mul_of_nonneg_right hle h

theorem conjugate_exponent_identity (p : Int) :
    p + (p - 1) - (p - 1) = p := Int.add_sub_cancel p (p - 1)

theorem conjugate_sum_reciprocals (p : Int) :
    1 + (p - 1) = p := by
  rw [Int.add_comm 1 (p - 1), Int.sub_add_cancel]

def l0L1VarianceBound (sig l0 l1 d : Int) : Int :=
  sig * sig + 10 * l0 * d + 25 * (l1 * l1) * (d * d)

theorem l0_l1_variance_ge_sigma_sq (sig l0 l1 d : Int)
    (hl0 : 0 <= l0) (hd : 0 <= d) :
    sig * sig <= l0L1VarianceBound sig l0 l1 d := by
  unfold l0L1VarianceBound
  have sq_nonneg : ∀ t : Int, 0 <= t * t := by
    intro t
    cases Int.le_total 0 t with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
        have hn : 0 <= -t := Int.neg_nonneg_of_nonpos h
        have hsq : (-t) * (-t) = t * t := Int.neg_mul_neg t t
        rw [← hsq]
        exact Int.mul_nonneg hn hn
  have t1 : 0 <= 10 * l0 * d := Int.mul_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 10) hl0) hd
  have t2 : 0 <= 25 * (l1 * l1) * (d * d) :=
    Int.mul_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 25) (sq_nonneg l1)) (sq_nonneg d)
  have hadd := Int.add_le_add_left (Int.add_nonneg t1 t2) (sig * sig)
  rw [Int.add_zero] at hadd
  rw [← Int.add_assoc (sig * sig) (10 * l0 * d) (25 * (l1 * l1) * (d * d))] at hadd
  exact hadd

theorem l0_l1_variance_nonneg (sig l0 l1 d : Int)
    (hl0 : 0 <= l0) (hd : 0 <= d) :
    0 <= l0L1VarianceBound sig l0 l1 d := by
  have sq_nonneg : ∀ t : Int, 0 <= t * t := by
    intro t
    cases Int.le_total 0 t with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
        have hn : 0 <= -t := Int.neg_nonneg_of_nonpos h
        have hsq : (-t) * (-t) = t * t := Int.neg_mul_neg t t
        rw [← hsq]
        exact Int.mul_nonneg hn hn
  exact Int.le_trans (sq_nonneg sig) (l0_l1_variance_ge_sigma_sq sig l0 l1 d hl0 hd)

theorem l0_l1_reduces_to_standard_smoothness (sig l0 d : Int) :
    l0L1VarianceBound sig l0 0 d = sig * sig + 10 * l0 * d := by
  unfold l0L1VarianceBound
  rw [Int.mul_zero, Int.mul_zero, Int.zero_mul, Int.add_zero]

theorem l0_l1_reduces_to_exact_oracle (l0 l1 d : Int) :
    l0L1VarianceBound 0 l0 l1 d = 0 * 0 + 10 * l0 * d + 25 * (l1 * l1) * (d * d) := rfl

def oracleStepSizeCap (gNorm fiveL1Delta : Int) : Int :=
  if gNorm < fiveL1Delta then gNorm else fiveL1Delta

theorem clipped_gradient_le_norm (gNorm fiveL1Delta : Int) :
    oracleStepSizeCap gNorm fiveL1Delta <= gNorm := by
  unfold oracleStepSizeCap
  split
  case isTrue _ => exact Int.le_refl gNorm
  case isFalse h => exact Int.not_lt.mp h

theorem clipped_gradient_le_l1_cap (gNorm fiveL1Delta : Int) :
    oracleStepSizeCap gNorm fiveL1Delta <= fiveL1Delta := by
  unfold oracleStepSizeCap
  split
  case isTrue h => exact Int.le_of_lt h
  case isFalse _ => exact Int.le_refl fiveL1Delta

theorem clipped_gradient_nonneg (gNorm fiveL1Delta : Int)
    (hg : 0 <= gNorm) (hd : 0 <= fiveL1Delta) :
    0 <= oracleStepSizeCap gNorm fiveL1Delta := by
  unfold oracleStepSizeCap
  split
  · exact hg
  · exact hd

theorem gradient_decomposition_cancel (v g : Int) :
    v + (g - v) = g := by
  rw [Int.add_comm v (g - v), Int.sub_add_cancel]

def stepComplexityFactor (sigR2 eps2 l0R2 eps l1R : Int) : Int :=
  eps2 + sigR2 * 1 + l0R2 * eps + l1R * l1R * eps2

theorem step_complexity_monotone_in_sigma (s1 s2 eps2 l0R2 eps l1R : Int)
    (hs : s1 <= s2) :
    stepComplexityFactor s1 eps2 l0R2 eps l1R <= stepComplexityFactor s2 eps2 l0R2 eps l1R := by
  unfold stepComplexityFactor
  rw [Int.mul_one, Int.mul_one]
  exact Int.add_le_add_right (Int.add_le_add_right (Int.add_le_add_left hs eps2) _) _

theorem alpha_inverse_floor_ge_two (b : Int) :
    2 <= (if (2 : Int) < b then b else 2) := by
  split
  case isTrue h => exact Int.le_of_lt h
  case isFalse _ => exact Int.le_refl 2

theorem rational_ratio_v_r_identity (v : Int) :
    (1 + v) - v = 1 := by
  rw [Int.sub_eq_add_neg, Int.add_assoc 1 v (-v), Int.add_right_neg v, Int.add_zero]

theorem variance_monotone_in_l0 (sig l0a l0b l1 d : Int)
    (hl : l0a <= l0b) (hd : 0 <= d) :
    l0L1VarianceBound sig l0a l1 d <= l0L1VarianceBound sig l0b l1 d := by
  unfold l0L1VarianceBound
  have hm := Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_left hl (by decide : (0 : Int) <= 10)) hd
  exact Int.add_le_add_right (Int.add_le_add_left hm (sig * sig)) _

theorem log_failure_prob_scale (a s1 s2 : Int) (ha : 0 <= a) (hs : s1 <= s2) :
    a * s1 <= a * s2 := Int.mul_le_mul_of_nonneg_left hs ha

theorem delta_zero_growth_monotone (l0 r2 : Int) (hl : 0 <= l0) (hr : 0 <= r2) :
    0 <= l0 * r2 := Int.mul_nonneg hl hr

theorem quadratic_radius_factor (k r : Int) :
    (k * r) * (k * r) = k * k * (r * r) := by
  simp only [Int.mul_assoc, Int.mul_left_comm]

theorem concrete_l0_l1_variance_check :
    l0L1VarianceBound 1 2 1 1 = 46 ∧ (2 : Int) * 2 * (1 + 2) = 12 := by
  decide
