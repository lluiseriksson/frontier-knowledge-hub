-- FordCircleDensity.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09915

namespace FordCircleDensity

def fordTangentGap (a q c s : Int) : Int :=
  (2 * (a * s - c * q) * q * s) * (2 * (a * s - c * q) * q * s) +
    (s * s - q * q) * (s * s - q * q) - (s * s + q * q) * (s * s + q * q)

def mollifierOp (w0 w1 w2 w3 d0 d1 d2 d3 : Int) : Int :=
  w0 * d0 + w1 * d1 + w2 * d2 + w3 * d3

theorem eqG_coeff_sum : (1 : Int) + (-7) + 14 + (-8) = 0 := rfl

theorem dilated_weight_order0 : (8 : Int) + (-14) + 7 + (-1) = 0 := rfl

theorem dilated_weight_order1 : (8 : Int) * 1 + (-14) * 2 + 7 * 4 + (-1) * 8 = 0 := rfl

theorem dilated_weight_order2 : (8 : Int) * 1 + (-14) * 4 + 7 * 16 + (-1) * 64 = 0 := rfl

theorem dilated_to_eqG_0 : (2 : Int) * 8 * 1 = 16 * 1 := rfl

theorem dilated_to_eqG_1 : (2 : Int) * (-14) * 4 = 16 * (-7) := rfl

theorem dilated_to_eqG_2 : (2 : Int) * 7 * 16 = 16 * 14 := rfl

theorem dilated_to_eqG_3 : (2 : Int) * (-1) * 64 = 16 * (-8) := rfl

theorem fordRadii_diff_sub_sum (r1 r2 : Int) :
    (r1 - r2) * (r1 - r2) - (r1 + r2) * (r1 + r2) = -(4 * r1 * r2) := by
  have h1 : (r1 - r2) * (r1 - r2) = r1 * r1 + r2 * r2 + -(2 * r1 * r2) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    have h2 : 2 * r1 * r2 = r1 * r2 + r2 * r1 := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_comm r2 r1]
    rw [h2, Int.neg_add]
    ac_rfl
  have h2 : (r1 + r2) * (r1 + r2) = r1 * r1 + r2 * r2 + 2 * r1 * r2 := by
    simp only [Int.add_mul, Int.mul_add]
    have hx : 2 * r1 * r2 = r1 * r2 + r2 * r1 := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_comm r2 r1]
    rw [hx]
    ac_rfl
  rw [h1, h2, Int.sub_eq_add_neg, Int.neg_add]
  have ha : r1 * r1 + r2 * r2 + -(2 * r1 * r2) + (-(r1 * r1 + r2 * r2) + -(2 * r1 * r2)) =
      (r1 * r1 + r2 * r2 + -(r1 * r1 + r2 * r2)) + (-(2 * r1 * r2) + -(2 * r1 * r2)) := by ac_rfl
  have h4 : -(2 * r1 * r2) + -(2 * r1 * r2) = -(4 * r1 * r2) := by
    have c4 : (4 : Int) = 2 + 2 := rfl
    rw [c4, Int.add_mul, Int.add_mul, Int.neg_add]
  rw [ha, Int.add_right_neg, Int.zero_add, h4]

theorem fordTangentGap_factor (a q c s : Int) :
    fordTangentGap a q c s = 4 * (q * s) * (q * s) * ((a * s - c * q) * (a * s - c * q) - 1) := by
  dsimp [fordTangentGap]
  have hrad := fordRadii_diff_sub_sum (s * s) (q * q)
  have hsub : (s * s - q * q) * (s * s - q * q) - (s * s + q * q) * (s * s + q * q) =
      -(4 * (q * s) * (q * s)) := by
    rw [hrad]
    have hm : 4 * (s * s) * (q * q) = 4 * (q * s) * (q * s) := by ac_rfl
    rw [hm]
  have hfirst : (2 * (a * s - c * q) * q * s) * (2 * (a * s - c * q) * q * s) =
      4 * (q * s) * (q * s) * ((a * s - c * q) * (a * s - c * q)) := by
    have c4 : (4 : Int) = 2 * 2 := rfl
    rw [c4]
    ac_rfl
  have hres : ∀ u v : Int, u * v + -u = u * (v - 1) := fun u v => by
    rw [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.mul_one]
  rw [Int.add_sub_assoc, hsub, hfirst, hres]

theorem fordTangentGap_tangent (a q c s : Int) (h : a * s - c * q = 1) :
    fordTangentGap a q c s = 0 := by
  rw [fordTangentGap_factor, h, Int.mul_one, Int.sub_self, Int.mul_zero]

theorem fordTangentGap_tangent_neg (a q c s : Int) (h : a * s - c * q = -1) :
    fordTangentGap a q c s = 0 := by
  rw [fordTangentGap_factor, h]
  have hm : (-1 : Int) * (-1) - 1 = 0 := rfl
  rw [hm, Int.mul_zero]

theorem fordTangentGap_disjoint_of_ge1 (a q c s : Int) (h : 1 <= (a * s - c * q) * (a * s - c * q)) :
    0 <= fordTangentGap a q c s := by
  rw [fordTangentGap_factor]
  have hqs : 0 <= 4 * (q * s) * (q * s) := by
    have hnn : 0 <= (q * s) * (q * s) := by
      if hz : 0 <= q * s then exact Int.mul_nonneg hz hz else
        have hp : 0 < 0 - q * s := Int.sub_pos.mpr (Int.lt_of_not_ge hz)
        rw [Int.zero_sub] at hp
        rw [← Int.neg_mul_neg (q * s) (q * s)]
        exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
    rw [Int.mul_assoc 4 (q * s) (q * s)]
    exact Int.mul_nonneg (by decide : (0 : Int) <= 4) hnn
  exact Int.mul_nonneg hqs (Int.sub_nonneg.mpr h)

theorem fordTangentGap_symm (a q c s : Int) :
    fordTangentGap c s a q = fordTangentGap a q c s := by
  rw [fordTangentGap_factor, fordTangentGap_factor]
  have hf : c * q - a * s = -(a * s - c * q) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
  rw [hf, Int.neg_mul_neg, Int.mul_comm s q]

theorem mollifierOp_const_annihilate (w0 w1 w2 w3 c : Int) (hw : w0 + w1 + w2 + w3 = 0) :
    mollifierOp w0 w1 w2 w3 c c c c = 0 := by
  dsimp [mollifierOp]
  rw [← Int.add_mul, ← Int.add_mul, ← Int.add_mul, hw, Int.zero_mul]

theorem mollifierOp_linear (w0 w1 w2 w3 a0 a1 a2 a3 b0 b1 b2 b3 : Int) :
    mollifierOp w0 w1 w2 w3 (a0 + b0) (a1 + b1) (a2 + b2) (a3 + b3) =
      mollifierOp w0 w1 w2 w3 a0 a1 a2 a3 + mollifierOp w0 w1 w2 w3 b0 b1 b2 b3 := by
  dsimp [mollifierOp]
  simp only [Int.mul_add]
  ac_rfl

theorem mollifierOp_scale (w0 w1 w2 w3 k d0 d1 d2 d3 : Int) :
    mollifierOp w0 w1 w2 w3 (k * d0) (k * d1) (k * d2) (k * d3) =
      k * mollifierOp w0 w1 w2 w3 d0 d1 d2 d3 := by
  dsimp [mollifierOp]
  simp only [Int.mul_add]
  have hm : ∀ w d : Int, w * (k * d) = k * (w * d) := fun w d => by ac_rfl
  rw [hm w0 d0, hm w1 d1, hm w2 d2, hm w3 d3]

theorem mollifierOp_shift_inv (w0 w1 w2 w3 d0 d1 d2 d3 c : Int) (hw : w0 + w1 + w2 + w3 = 0) :
    mollifierOp w0 w1 w2 w3 (d0 + c) (d1 + c) (d2 + c) (d3 + c) =
      mollifierOp w0 w1 w2 w3 d0 d1 d2 d3 := by
  rw [mollifierOp_linear, mollifierOp_const_annihilate w0 w1 w2 w3 c hw, Int.add_zero]

theorem mollifierOp_neg (w0 w1 w2 w3 d0 d1 d2 d3 : Int) :
    mollifierOp w0 w1 w2 w3 (-d0) (-d1) (-d2) (-d3) =
      -mollifierOp w0 w1 w2 w3 d0 d1 d2 d3 := by
  dsimp [mollifierOp]
  simp only [Int.mul_neg, Int.neg_add]

theorem square_nonneg_mean (x y : Int) :
    0 <= x * x + y * y := by
  have sq_nn : ∀ t : Int, 0 <= t * t := fun t => by
    if h : 0 <= t then exact Int.mul_nonneg h h else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge h)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.add_nonneg (sq_nn x) (sq_nn y)

end FordCircleDensity
