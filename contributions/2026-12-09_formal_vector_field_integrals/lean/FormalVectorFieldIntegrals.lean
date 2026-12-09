-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace FormalVectorFieldIntegrals

def vfWeight (a b i j : Int) : Int := a * i + b * j

theorem resonance_first_integral_zero (a b : Int) :
    vfWeight a b b (-a) = 0 := by
  unfold vfWeight
  rw [Int.mul_neg, Int.mul_comm a b, Int.add_right_neg]

theorem resonance_mod_p_zero (a b p : Int) :
    vfWeight a b (b % p) ((-a) % p) % p = 0 := by
  unfold vfWeight
  have hs : (a * (b % p) + b * ((-a) % p)) % p =
      (a * b + b * (-a)) % p := by
    rw [Int.add_emod, Int.mul_emod a (b % p) p, Int.emod_emod, ← Int.mul_emod,
      Int.mul_emod b ((-a) % p) p, Int.emod_emod, ← Int.mul_emod, ← Int.add_emod]
  rw [hs, Int.mul_neg, Int.mul_comm a b, Int.add_right_neg, Int.zero_emod]

theorem weight_additive_leibniz (a b i1 j1 i2 j2 : Int) :
    vfWeight a b (i1 + i2) (j1 + j2) = vfWeight a b i1 j1 + vfWeight a b i2 j2 := by
  unfold vfWeight
  rw [Int.mul_add, Int.mul_add]
  simp only [Int.add_assoc, Int.add_left_comm]

theorem weight_homogeneous_scale (a b k i j : Int) :
    vfWeight a b (k * i) (k * j) = k * vfWeight a b i j := by
  unfold vfWeight
  rw [Int.mul_add, Int.mul_left_comm a k i, Int.mul_left_comm b k j]

theorem constant_monomial_in_kernel (a b : Int) :
    vfWeight a b 0 0 = 0 := by
  unfold vfWeight
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem darboux_cofactor_cancellation (n1 cF cG f g : Int) (h : n1 * cF = cG) :
    (n1 * cF * f) * g - f * (cG * g) = 0 := by
  rw [h, Int.mul_assoc cG f g, Int.mul_left_comm cG f g, Int.sub_self]

def nonSemisimpleWeight (a i j : Int) : Int := a * (i + j)

theorem non_semisimple_trace_weight (a i j : Int) :
    nonSemisimpleWeight a i j = vfWeight a a i j :=
  Int.mul_add a i j

theorem char_p_frobenius_power_weight (a b p : Int) :
    vfWeight a b p 0 % p = 0 := by
  unfold vfWeight
  rw [Int.mul_zero, Int.add_zero]
  exact Int.mul_emod_left a p

theorem frobenius_y_power_weight (a b p : Int) :
    vfWeight a b 0 p % p = 0 := by
  unfold vfWeight
  rw [Int.mul_zero, Int.zero_add]
  exact Int.mul_emod_left b p

theorem weight_zero_scaling (a b c : Int) (h : c = 0) :
    c * vfWeight a b 1 1 = 0 := by
  rw [h, Int.zero_mul]

theorem derivation_sum_of_fields (a1 b1 a2 b2 i j : Int) :
    vfWeight (a1 + a2) (b1 + b2) i j = vfWeight a1 b1 i j + vfWeight a2 b2 i j := by
  unfold vfWeight
  rw [Int.add_mul, Int.add_mul]
  simp only [Int.add_assoc, Int.add_left_comm]

theorem eigenvalue_ratio_cross_mult (a b i j : Int) (h : a * i = -b * j) :
    vfWeight a b i j = 0 := by
  unfold vfWeight
  rw [h, Int.neg_mul, Int.add_left_neg]

theorem ideal_multiplier_preserves_zero (w h : Int) (hw : w = 0) :
    h * w = 0 := by
  rw [hw, Int.mul_zero]

theorem jacobian_determinant_skew (fx fy gx gy : Int) (h : fx * gy = fy * gx) :
    fx * gy - fy * gx = 0 := by
  rw [h, Int.sub_self]

theorem formal_series_truncation_deg (d1 d2 : Int) (h1 : 0 <= d1) (h2 : 0 <= d2) :
    0 <= d1 + d2 := Int.add_nonneg h1 h2

theorem degree_nonneg_of_monomial (i j : Int) (hi : 0 <= i) (hj : 0 <= j) :
    0 <= i + j := Int.add_nonneg hi hj

theorem linear_part_invertibility (a : Int) (ha : a ≠ 0) :
    a * 1 ≠ 0 := by
  rw [Int.mul_one]
  exact ha

theorem weighted_degree_monotone (a b i1 i2 j : Int) (ha : 0 <= a) (hi : i1 <= i2) :
    vfWeight a b i1 j <= vfWeight a b i2 j := by
  unfold vfWeight
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hi ha) (b * j)

theorem prime_modulus_pos (p : Int) (hp : 2 <= p) :
    0 < p := Int.lt_of_lt_of_le (by decide : (0 : Int) < 2) hp

theorem concrete_vf_resonance_check :
    vfWeight 3 5 5 (-3) = 0 ∧ vfWeight 3 2 2 3 = 12 := by
  decide

end FormalVectorFieldIntegrals
