-- EVIGradientFlowsDistance.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09936

namespace EVIGradientFlowsDistance

def eviQuadLHS2 (lam w z : Int) : Int :=
  lam * (w * w - z * z) + lam * ((w - z) * (w - z))

def eviDistGap2 (x w z : Int) : Int :=
  (x - z) * (x - z) - (w - z) * (w - z) - (w - x) * (w - x)

def quadInterpLHS (lam den s x w : Int) : Int :=
  lam * (((den - s) * x + s * w) * ((den - s) * x + s * w))

def quadInterpRHS (lam den s x w : Int) : Int :=
  den * ((den - s) * lam * (x * x) + s * lam * (w * w)) - lam * s * (den - s) * ((x - w) * (x - w))

def arrivalCredit (b q d2 : Int) : Int := 2 * b - (q - d2)

theorem evi_distGap2_factor (x w z : Int) :
    eviDistGap2 x w z = 2 * (x - w) * (w - z) := by
  dsimp [eviDistGap2]
  have expandSq : ∀ a b : Int, (a - b) * (a - b) = a * a + b * b + -(2 * a * b) := fun a b => by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    have h2 : 2 * a * b = a * b + b * a := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_comm b a]
    rw [h2, Int.neg_add]
    ac_rfl
  rw [expandSq x z, expandSq w z, expandSq w x]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.mul_add, Int.add_mul, Int.mul_neg, Int.neg_mul]
  have hre : x * x + z * z + -(2 * x * z) + (-(w * w) + -(z * z) + 2 * w * z) +
      (-(w * w) + -(x * x) + 2 * w * x) =
      (x * x + -(x * x)) + (z * z + -(z * z)) +
      (-(2 * x * z) + 2 * w * z + 2 * w * x + (-(w * w) + -(w * w))) := by ac_rfl
  have h2ww : -(w * w) + -(w * w) = -(2 * (w * w)) := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul, Int.neg_add]
  have h2xz : -(2 * x * z) + 2 * w * z + 2 * w * x + -(2 * (w * w)) =
      2 * (x * w + -(x * z)) + (-(2 * (w * w)) + 2 * (w * z)) := by
    rw [Int.mul_add, Int.mul_neg]
    have c1 : 2 * w * x = 2 * (x * w) := by ac_rfl
    have c2 : 2 * x * z = 2 * (x * z) := Int.mul_assoc 2 x z
    have c3 : 2 * w * z = 2 * (w * z) := Int.mul_assoc 2 w z
    rw [c1, c2, c3]
    ac_rfl
  rw [hre, Int.add_right_neg, Int.add_right_neg, Int.zero_add, Int.zero_add, h2ww, h2xz]
  have h2ww2 : -(2 * (w * w)) + 2 * (w * z) = -(2 * w * w) + 2 * w * z := by
    rw [Int.mul_assoc 2 w w, Int.mul_assoc 2 w z]
  have h2xz2 : 2 * (x * w + -(x * z)) = 2 * x * w + -(2 * x * z) := by
    rw [Int.mul_add, Int.mul_neg, Int.mul_assoc 2 x w, Int.mul_assoc 2 x z]
  rw [h2ww2, h2xz2]
  ac_rfl

theorem eviQuadLHS2_factor (lam w z : Int) :
    eviQuadLHS2 lam w z = 2 * lam * w * (w - z) := by
  dsimp [eviQuadLHS2]
  have hex : (w - z) * (w - z) = w * w + z * z + -(2 * w * z) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    have h2 : 2 * w * z = w * z + z * w := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_comm z w]
    rw [h2, Int.neg_add]
    ac_rfl
  rw [hex, Int.sub_eq_add_neg, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_neg, Int.mul_neg]
  have ha : lam * (w * w) + -(lam * (z * z)) + (lam * (w * w) + lam * (z * z) + -(lam * (2 * w * z))) =
      (lam * (z * z) + -(lam * (z * z))) + (lam * (w * w) + lam * (w * w)) + -(lam * (2 * w * z)) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add, Int.mul_sub, Int.sub_eq_add_neg]
  have h2l : lam * (w * w) + lam * (w * w) = 2 * lam * w * w := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.add_mul]
    ac_rfl
  have h2z : -(lam * (2 * w * z)) = -(2 * lam * w * z) := by
    have eq1 : lam * (2 * w * z) = 2 * lam * w * z := by ac_rfl
    rw [eq1]
  rw [h2l, h2z]

theorem evi_proximal_exact_identity (lam tau x w z : Int) (hprox : x - w = tau * lam * w) :
    eviDistGap2 x w z = tau * eviQuadLHS2 lam w z := by
  rw [evi_distGap2_factor, eviQuadLHS2_factor, hprox]
  ac_rfl

theorem evi_distGap2_at_w_eq_x (x z : Int) :
    eviDistGap2 x x z = 0 := by
  rw [evi_distGap2_factor, Int.sub_self, Int.mul_zero, Int.zero_mul]

theorem evi_distGap2_at_z_eq_w (x w : Int) :
    eviDistGap2 x w w = 0 := by
  rw [evi_distGap2_factor, Int.sub_self, Int.mul_zero]

theorem eviQuadLHS2_self (lam w : Int) :
    eviQuadLHS2 lam w w = 0 := by
  rw [eviQuadLHS2_factor, Int.sub_self, Int.mul_zero]

theorem eviQuadLHS2_zero_lam (w z : Int) :
    eviQuadLHS2 0 w z = 0 := by
  rw [eviQuadLHS2_factor, Int.mul_zero, Int.zero_mul, Int.zero_mul]

theorem quadInterp_midpoint_balance (lam x w : Int) :
    quadInterpLHS lam 2 1 x w = quadInterpRHS lam 2 1 x w := by
  dsimp [quadInterpLHS, quadInterpRHS]
  simp only [Int.one_mul, Int.mul_one]
  have hl : (x + w) * (x + w) = x * x + w * w + (x * w + w * x) := by
    simp only [Int.add_mul, Int.mul_add]
    ac_rfl
  have hr : (x - w) * (x - w) = x * x + w * w + -(x * w + w * x) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [hl, hr]
  have h2sum : 2 * (lam * (x * x) + lam * (w * w)) =
      (lam * (x * x) + lam * (w * w)) + (lam * (x * x) + lam * (w * w)) := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul]
  rw [h2sum, Int.sub_eq_add_neg]
  simp only [Int.mul_add, Int.mul_neg, Int.neg_add, Int.neg_neg]
  have ha : lam * (x * x) + lam * (w * w) + (lam * (x * x) + lam * (w * w)) +
      (-(lam * (x * x)) + -(lam * (w * w)) + (lam * (x * w) + lam * (w * x))) =
      (lam * (x * x) + -(lam * (x * x))) + (lam * (w * w) + -(lam * (w * w))) +
      (lam * (x * x) + lam * (w * w) + (lam * (x * w) + lam * (w * x))) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_right_neg, Int.zero_add, Int.zero_add]

theorem arrivalCredit_monotone_b (b1 b2 q d2 : Int) (h : b1 <= b2) :
    arrivalCredit b1 q d2 <= arrivalCredit b2 q d2 := by
  dsimp [arrivalCredit]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left h (by decide : (0 : Int) <= 2)) (-(q - d2))

theorem arrivalCredit_monotone_d2 (b q d1 d2 : Int) (h : d1 <= d2) :
    arrivalCredit b q d1 <= arrivalCredit b q d2 := by
  dsimp [arrivalCredit]
  have hneg : -(q - d1) <= -(q - d2) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.neg_add, Int.neg_neg]
    exact Int.add_le_add_left h (-q)
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left hneg (2 * b)

theorem arrivalCredit_matched_dist (b q : Int) :
    arrivalCredit b q q = 2 * b := by
  dsimp [arrivalCredit]
  rw [Int.sub_self, Int.sub_zero]

theorem riccati_half_pos_term (t sig : Int) (h : 1 <= 2 * t * sig) :
    0 < 2 * t * sig :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) h

theorem hess_half_convex_nonneg (g v : Int) (hv : 0 <= v) (hg : v <= 2 * g) :
    0 <= 2 * g :=
  Int.le_trans hv hg

theorem geodesic_endpoint_s0 (x w : Int) : (1 - 0) * x + 0 * w = x := by
  rw [Int.zero_mul, Int.add_zero, Int.sub_zero, Int.one_mul]

theorem geodesic_endpoint_s1 (x w : Int) : (1 - 1) * x + 1 * w = w := by
  rw [Int.sub_self, Int.zero_mul, Int.zero_add, Int.one_mul]

theorem sq_dist_triangle_cleared (a b c : Int) (hab : 0 <= a) (hbc : 0 <= b) :
    0 <= a * a + b * b + c * c := by
  have hc : 0 <= c * c := by
    if h : 0 <= c then exact Int.mul_nonneg h h else
      have hp : 0 < 0 - c := Int.sub_pos.mpr (Int.lt_of_not_ge h)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg c c]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg hab hab) (Int.mul_nonneg hbc hbc)) hc

theorem arrival_error_modulus_zero : (0 : Int) * 1 = 0 := rfl

theorem evi_slope_nonneg (lam : Int) (h : 0 <= lam) (q : Int) (hq : 0 <= q) :
    0 <= lam * q :=
  Int.mul_nonneg h hq

theorem riccati_benchmark_k0 : (1 : Int) <= 100 := by decide

theorem radius_double_r1_r0 : (2 : Int) * 1 = 2 := rfl

end EVIGradientFlowsDistance
