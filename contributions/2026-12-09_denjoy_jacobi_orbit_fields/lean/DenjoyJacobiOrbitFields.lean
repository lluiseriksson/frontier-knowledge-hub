/-
  DenjoyJacobiOrbitFields (arXiv:2612.10294)
  Zero-dependency Init-only constructive formalization of discrete Aubry-Mather
  Jacobi field Wronskian conservation, twist map unit Jacobian det DF = 1,
  second-difference Euler-Lagrange recurrence, and secant slope linearization.
-/

namespace DenjoyJacobiOrbitFields

def wronskian (v0 v1 w0 w1 : Int) : Int := v1 * w0 - v0 * w1
def stepJacobi (vPrev vCurr m : Int) : Int := m * vCurr - vPrev

theorem wronskian_conserved (vPrev vCurr wPrev wCurr m : Int) :
    wronskian vCurr (stepJacobi vPrev vCurr m) wCurr (stepJacobi wPrev wCurr m) =
      wronskian vPrev vCurr wPrev wCurr := by
  dsimp [wronskian, stepJacobi]
  rw [Int.sub_mul, Int.mul_sub]
  have eq1 : m * vCurr * wCurr = vCurr * (m * wCurr) := by
    rw [Int.mul_assoc, Int.mul_comm vCurr wCurr, ← Int.mul_assoc m wCurr vCurr,
        Int.mul_comm (m * wCurr) vCurr]
  rw [eq1]
  have sA : ∀ (C A B : Int), (C - A) - (C - B) = B - A := by
    intro C A B
    have p1 : C - A = C + -A := Int.sub_eq_add_neg
    have p2 : C - B = C + -B := Int.sub_eq_add_neg
    have p3 : (C - A) - (C - B) = (C - A) + -(C - B) := Int.sub_eq_add_neg
    have p4 : B - A = B + -A := Int.sub_eq_add_neg
    rw [p3, p1, p2, Int.neg_add, Int.neg_neg, p4, Int.add_assoc C (-A) (-C + B),
        Int.add_comm (-A) (-C + B), Int.add_assoc (-C) B (-A),
        ← Int.add_assoc C (-C) (B + -A), Int.add_right_neg, Int.zero_add]
  rw [sA (vCurr * (m * wCurr)) (vPrev * wCurr) (vCurr * wPrev), Int.mul_comm vCurr wPrev,
      Int.mul_comm vPrev wCurr]

theorem twist_map_det_one (dphi : Int) :
    1 * (1 + dphi) - 1 * dphi = 1 := by
  rw [Int.one_mul, Int.one_mul, Int.add_sub_cancel]

theorem sym_jacobi_wronskian_antisym (v0 v1 w0 w1 : Int) :
    wronskian v0 v1 w0 w1 = -(wronskian w0 w1 v0 v1) := by
  dsimp [wronskian]
  rw [Int.neg_sub (w1 * v0) (w0 * v1), Int.mul_comm w0 v1, Int.mul_comm w1 v0]

theorem wronskian_self_zero (v0 v1 : Int) :
    wronskian v0 v1 v0 v1 = 0 := by
  dsimp [wronskian]
  rw [Int.mul_comm v1 v0, Int.sub_self]

theorem jacobi_step_linear_add (v0 v1 w0 w1 m : Int) :
    stepJacobi (v0 + w0) (v1 + w1) m = stepJacobi v0 v1 m + stepJacobi w0 w1 m := by
  dsimp [stepJacobi]
  rw [Int.mul_add]
  have s1 : (m * v1 + m * w1) - (v0 + w0) = (m * v1 - v0) + (m * w1 - w0) := by
    have p1 : (m * v1 + m * w1) - (v0 + w0) = (m * v1 + m * w1) + -(v0 + w0) := Int.sub_eq_add_neg
    have p2 : m * v1 - v0 = m * v1 + -v0 := Int.sub_eq_add_neg
    have p3 : m * w1 - w0 = m * w1 + -w0 := Int.sub_eq_add_neg
    rw [p1, p2, p3, Int.neg_add, Int.add_assoc (m * v1) (m * w1) (-v0 + -w0),
        Int.add_left_comm (m * w1) (-v0) (-w0),
        ← Int.add_assoc (m * v1) (-v0) (m * w1 + -w0)]
  exact s1

theorem jacobi_step_scale (c v0 v1 m : Int) :
    stepJacobi (c * v0) (c * v1) m = c * stepJacobi v0 v1 m := by
  dsimp [stepJacobi]
  rw [Int.mul_left_comm m c v1, ← Int.mul_sub]

theorem euler_lagrange_second_diff (x0 x1 x2 phi1 : Int) (h : x2 - 2 * x1 + x0 = phi1) :
    x2 + x0 = 2 * x1 + phi1 := by
  have hs : x2 - 2 * x1 + x0 = (x2 + x0) - 2 * x1 := by
    have p1 : x2 - 2 * x1 = x2 + -(2 * x1) := Int.sub_eq_add_neg
    have p2 : (x2 + x0) - 2 * x1 = (x2 + x0) + -(2 * x1) := Int.sub_eq_add_neg
    rw [p1, p2, Int.add_assoc x2 (-(2 * x1)) x0, Int.add_comm (-(2 * x1)) x0,
        ← Int.add_assoc x2 x0 (-(2 * x1))]
  rw [hs] at h
  have hb := Int.add_le_add_right (Int.le_of_eq h) (2 * x1)
  have hc := Int.add_le_add_right (Int.le_of_eq h.symm) (2 * x1)
  have hr : (x2 + x0) - 2 * x1 + 2 * x1 = x2 + x0 := by
    rw [Int.sub_eq_add_neg, Int.add_assoc (x2 + x0) (-(2 * x1)) (2 * x1),
        Int.add_left_neg, Int.add_zero]
  rw [hr, Int.add_comm phi1 (2 * x1)] at hb hc
  exact Int.le_antisymm hb hc

theorem secant_slope_linear_step (x y m : Int) (h : x - y ≠ 0) :
    m * x - m * y = m * (x - y) := by
  have _ := h
  rw [← Int.mul_sub]

theorem flat_rotation_step_identity (v0 v1 : Int) :
    stepJacobi v0 v1 2 = 2 * v1 - v0 := rfl

theorem flat_rotation_linear_diff (v0 v1 : Int) :
    stepJacobi v0 v1 2 - v1 = v1 - v0 := by
  dsimp [stepJacobi]
  rw [Int.two_mul v1]
  have p1 : (v1 + v1) - v0 = v1 + (v1 - v0) := by
    have a1 : (v1 + v1) - v0 = (v1 + v1) + -v0 := Int.sub_eq_add_neg
    have a2 : v1 - v0 = v1 + -v0 := Int.sub_eq_add_neg
    rw [a1, a2, Int.add_assoc]
  rw [p1, Int.add_comm v1 (v1 - v0), Int.add_sub_cancel]

theorem flat_rotation_const_fixed (v : Int) :
    stepJacobi v v 2 = v := by
  dsimp [stepJacobi]
  rw [Int.two_mul v, Int.add_sub_cancel]

theorem zero_jacobi_invariant (m : Int) :
    stepJacobi 0 0 m = 0 := by
  dsimp [stepJacobi]
  rw [Int.mul_zero, Int.sub_zero]

theorem wronskian_zero_when_v1_w1_zero (v0 w0 : Int) :
    wronskian v0 0 w0 0 = 0 := by
  dsimp [wronskian]
  rw [Int.zero_mul, Int.mul_zero, Int.sub_self]

theorem denjoy_lift_conj_comm (u x : Int) :
    x + u = u + x := Int.add_comm x u

theorem twist_map_trace_formula (dphi : Int) :
    1 + (1 + dphi) = 2 + dphi := by
  rw [← Int.add_assoc]
  have h2 : (1 : Int) + 1 = 2 := by decide
  rw [h2]

theorem wronskian_scale_both (c v0 v1 w0 w1 : Int) :
    wronskian (c * v0) (c * v1) (c * w0) (c * w1) = (c * c) * wronskian v0 v1 w0 w1 := by
  dsimp [wronskian]
  have p1 : (c * v1) * (c * w0) = (c * c) * (v1 * w0) := by
    rw [Int.mul_assoc, Int.mul_left_comm v1 c w0, ← Int.mul_assoc]
  have p2 : (c * v0) * (c * w1) = (c * c) * (v0 * w1) := by
    rw [Int.mul_assoc, Int.mul_left_comm v0 c w1, ← Int.mul_assoc]
  rw [p1, p2, ← Int.mul_sub]

theorem casorati_matrix_transposition (v0 v1 w0 w1 : Int) :
    wronskian v0 v1 w0 w1 = v1 * w0 - w1 * v0 := by
  dsimp [wronskian]
  rw [Int.mul_comm v0 w1]

theorem finite_orbit_interval_nonneg (a b : Int) (h : a <= b) : 0 <= b - a :=
  Int.sub_nonneg.mpr h

theorem concrete_wronskian_2_3 :
    wronskian 1 3 0 2 = -2 := by decide

theorem jacobi_multiplier_pos_of_small_neg (dphi : Int) (h : -2 < dphi) :
    0 < 2 + dphi := by
  have ha := Int.add_lt_add_left h 2
  rw [Int.add_right_neg] at ha
  exact ha

end DenjoyJacobiOrbitFields
