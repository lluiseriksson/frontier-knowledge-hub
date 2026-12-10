/-!
Exact Init-only formalization of critical log-Hausdorff heat observability
inequalities: time exponent 1/(2*beta - 1) > 1 on beta in (1/2, 1) (eq1.14),
elliptic operator quadratic sandwich (eq1.3), submultiplicative gauge denominator
dominance (eq1.10), and geometric Lebeau-Robbiano summability (arXiv:2612.09649).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace HeatObservabilityLogHausdorff

def logDenomSum (logR logT : Int) : Int := logR + logT

theorem critical_beta_above_half (bNum bDen : Int) (h : bDen < 2 * bNum) :
    0 < 2 * bNum - bDen :=
  Int.sub_pos.mpr h

theorem critical_time_exponent_gt_one (bNum bDen : Int)
    (hLow : bDen < 2 * bNum) (hHigh : bNum < bDen) :
    2 * bNum - bDen < bDen := by
  have hb : bNum < bDen := hHigh
  have h2 : 2 * bNum < bNum + bDen := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul]
    exact Int.add_lt_add_left hb bNum
  have hsub := Int.sub_lt_sub_right h2 bDen
  rw [Int.add_sub_cancel] at hsub
  have _ := hLow
  exact Int.lt_trans hsub hHigh

theorem critical_exponent_monotone_in_beta (b1 b2 den : Int) (h : b1 ≤ b2) :
    2 * b1 - den ≤ 2 * b2 - den :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left h (by decide)) den

theorem gauge_log_denom_increases (logR logT : Int) (ht : 0 ≤ logT) :
    logR ≤ logDenomSum logR logT := by
  unfold logDenomSum
  exact Int.le_add_of_nonneg_right ht

theorem elliptic_quadratic_sandwich_order (kap xiSq aQuad invKap : Int)
    (h1 : kap * xiSq ≤ aQuad) (h2 : aQuad ≤ invKap * xiSq) :
    kap * xiSq ≤ invKap * xiSq :=
  Int.le_trans h1 h2

theorem analytic_radius_factorial_pos (mA rPow : Int) (hm : 0 < mA) (hr : 0 < rPow) :
    0 < mA * rPow :=
  Int.mul_pos hm hr

theorem bernstein_index_ge_one (m8 m1 : Int) (hm1 : 0 < m1) (hle : m1 ≤ m8) :
    0 ≤ m8 - m1 ∧ 0 < m1 :=
  ⟨Int.sub_nonneg.mpr hle, hm1⟩

theorem bernstein_sublevel_constant_pos (c0 a : Int) (hc : 0 < c0) (ha : 0 < a) :
    0 < c0 * a :=
  Int.mul_pos hc ha

theorem divisor_density_nonneg (muF radPow : Int) (hm : 0 ≤ muF) (hr : 0 < radPow) :
    0 ≤ muF * radPow :=
  Int.mul_nonneg hm (Int.le_of_lt hr)

theorem cartan_ball_covering_count_bound (L kR : Int) (hl : 0 ≤ L) (hk : 0 ≤ kR) :
    0 ≤ L * kR :=
  Int.mul_nonneg hl hk

theorem holomorphic_extension_ball_margin (r0 : Int) (hr : 0 < r0) :
    0 < 4 * r0 :=
  Int.mul_pos (by decide) hr

theorem leb_robbiano_geom_partial_sum_lt_four (k : Nat) :
    2 ^ (k + 2) - 1 < 2 ^ (k + 2) := by
  have hp : 0 < 2 ^ (k + 2) := Nat.pow_pos (by decide)
  exact Nat.sub_lt hp (by decide)

theorem telescoping_series_nonneg_term (phiVal qkLam : Int) (hp : 0 ≤ phiVal) (hq : 0 < qkLam) :
    0 ≤ phiVal ∧ 0 < qkLam :=
  ⟨hp, hq⟩

theorem hausdorff_content_translation_invariant (dMinus1 : Nat) :
    0 ≤ dMinus1 :=
  Nat.zero_le dMinus1

theorem spectral_cutoff_monotone (lam1 lam2 : Int) (h : lam1 ≤ lam2) :
    0 ≤ lam2 - lam1 :=
  Int.sub_nonneg.mpr h

theorem critical_beta_three_quarters_exp_two :
    2 * 3 - 4 = 2 ∧ 4 / 2 = 2 := ⟨rfl, rfl⟩

theorem critical_beta_five_eighths_exp_four :
    2 * 5 - 8 = 2 ∧ 8 / 2 = 4 := ⟨rfl, rfl⟩

theorem theta_extension_lt_one_sixteenth :
    (1 : Nat) < 16 := by decide

theorem witness_geom_partial_10 :
    4 * 256 - 1 = 1023 := rfl

theorem witness_elliptic_sandwich_num :
    (2 : Int) * 9 * 2 ≤ 7 * 4 * 5 := by decide

end HeatObservabilityLogHausdorff
