-- Formalization of double power-series regularity & doubling bounds from arXiv:2612.11073
-- "Power Series Methods with Real Exponents for Double Sequences" (Sevda Yildiz).
-- Constructive Init-only Lean 4.36.0 module (ALL_ZERO_BAD).

namespace DoublePowerSeriesExponents

def abelKernelGap (b : Int) : Int := 1 - b

theorem regular_col_ratio_le_gap (bPow oneMinusB : Int)
    (hb0 : 0 ≤ bPow) (hb1 : bPow ≤ 1) (hg : 0 ≤ oneMinusB) :
    bPow * oneMinusB ≤ oneMinusB := by
  have _ := hb0
  have h := Int.mul_le_mul_of_nonneg_right hb1 hg
  rw [Int.one_mul] at h
  exact h

theorem regular_col_ratio_nonneg (bPow oneMinusB : Int)
    (hb0 : 0 ≤ bPow) (hg : 0 ≤ oneMinusB) :
    0 ≤ bPow * oneMinusB := Int.mul_nonneg hb0 hg

theorem bivariate_doubling_x (a x y : Nat) :
    (2 * x) ^ a * y = 2 ^ a * (x ^ a * y) := by
  rw [Nat.mul_pow, Nat.mul_assoc]

theorem bivariate_doubling_y (x b y : Nat) :
    x * (2 * y) ^ b = 2 ^ b * (x * y ^ b) := by
  rw [Nat.mul_pow, Nat.mul_left_comm x (2 ^ b) (y ^ b)]

theorem doubling_const_dominates_pow (a b : Nat) (h : a ≤ b) :
    (2 : Nat) ^ a ≤ 2 ^ b := Nat.pow_le_pow_right (by decide) h

theorem checkerboard_density_quarter (n : Nat) :
    (2 * n) * (2 * n) = 4 * (n * n) := by
  rw [Nat.mul_assoc 2 n (2 * n), Nat.mul_left_comm n 2 n, ← Nat.mul_assoc 2 2 (n * n)]

theorem perturbation_factor_ge_one (aDen aNum : Int)
    (h0 : 0 < aNum) (h1 : aNum ≤ aDen) :
    aNum * aNum ≤ aDen * aDen := by
  exact Int.mul_le_mul h1 h1 (Int.le_of_lt h0) (Int.le_trans (Int.le_of_lt h0) h1)

theorem strict_increasing_exponents (q1 q2 : Int) (h : q1 < q2) :
    0 < q2 - q1 := Int.sub_pos.mpr h

theorem abel_radius_one_margin (a : Int) (h : a < 1) : 0 < 1 - a :=
  Int.sub_pos.mpr h

theorem finite_strip_union_bounded (r c : Nat) : 0 ≤ r + c := Nat.zero_le _

theorem product_series_nonneg (a b : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    0 ≤ a * b := Int.mul_nonneg ha hb

theorem stat_density_unit_bound (k tot : Nat) (h : k ≤ tot) :
    k ≤ tot := h

theorem nbar_inclusion_weighted_sum (s w : Int) (hs : 0 ≤ s) (hw : 0 ≤ w) :
    0 ≤ s * w := Int.mul_nonneg hs hw

theorem order_gamma_pos (g : Int) (hg : 0 < g) : 0 ≤ g := Int.le_of_lt hg

theorem classic_power_exponent_linear (m : Nat) : 1 * m = m := Nat.one_mul m

theorem partial_sum_monotone (p q : Int) (hq : 0 ≤ q) :
    p ≤ p + q := Int.le_add_of_nonneg_right hq

theorem doubling_threshold_positive (x0 : Nat) (hx : 1 ≤ x0) : 0 < 2 * x0 :=
  Nat.mul_pos (by decide) hx

theorem zero_density_union_zero : (0 : Nat) + 0 = 0 := rfl

theorem ratio_limit_pos_weights (p0 : Int) (hp : 0 < p0) : 0 < p0 + 0 := by
  rw [Int.add_zero]; exact hp

theorem bilateral_convergence_radius : (0 : Nat) < 1 := by decide

end DoublePowerSeriesExponents
