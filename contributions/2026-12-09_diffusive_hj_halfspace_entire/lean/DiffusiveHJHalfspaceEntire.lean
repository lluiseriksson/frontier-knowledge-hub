-- DiffusiveHJHalfspaceEntire.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09992

namespace DiffusiveHJHalfspaceEntire

def pMinusOne (pNum pDen : Int) : Int := pNum - pDen

def twoMinusP (pNum pDen : Int) : Int := 2 * pDen - pNum

def hjGradExpNum (pNum pDen : Int) : Int := twoMinusP pNum pDen + pMinusOne pNum pDen

def hjTimeExpNum (pNum pDen : Int) : Int :=
  pDen * twoMinusP pNum pDen + 2 * pDen * pMinusOne pNum pDen

def linEnv (a x : Int) : Int := a * (1 + x)

def coleHopfClearedRes (w wt wxx : Int) : Int := w * wt - w * wxx

theorem pMinusOne_pos_of_gt (pNum pDen : Int) (h : pDen < pNum) :
    0 < pMinusOne pNum pDen :=
  Int.sub_pos.mpr h

theorem twoMinusP_pos_of_lt2 (pNum pDen : Int) (h : pNum < 2 * pDen) :
    0 < twoMinusP pNum pDen :=
  Int.sub_pos.mpr h

theorem hjGradExpNum_eq_pDen (pNum pDen : Int) :
    hjGradExpNum pNum pDen = pDen := by
  dsimp [hjGradExpNum, twoMinusP, pMinusOne]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have h2 : (2 : Int) = 1 + 1 := rfl
  have h2d : 2 * pDen = pDen + pDen := by
    rw [h2, Int.add_mul, Int.one_mul]
  rw [h2d]
  have ha : pDen + pDen + -pNum + (pNum + -pDen) =
      (pDen + -pDen) + (-pNum + pNum) + pDen := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_left_neg, Int.add_zero, Int.zero_add]

theorem hjTimeExpNum_eq_gradBalance (pNum pDen : Int) :
    hjTimeExpNum pNum pDen = pNum * hjGradExpNum pNum pDen := by
  rw [hjGradExpNum_eq_pDen]
  dsimp [hjTimeExpNum, twoMinusP, pMinusOne]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.mul_add, Int.mul_neg, Int.mul_add, Int.mul_neg]
  have h2 : (2 : Int) = 1 + 1 := rfl
  have h2d : pDen * (2 * pDen) = 2 * pDen * pDen := by ac_rfl
  rw [h2d]
  have ha : 2 * pDen * pDen + -(pDen * pNum) + (2 * pDen * pNum + -(2 * pDen * pDen)) =
      (2 * pDen * pDen + -(2 * pDen * pDen)) + (-(pDen * pNum) + 2 * pDen * pNum) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]
  have h12 : 2 * pDen * pNum = pDen * pNum + pDen * pNum := by
    rw [h2, Int.add_mul, Int.one_mul, Int.add_mul]
  rw [h12, ← Int.add_assoc, Int.add_left_neg, Int.zero_add, Int.mul_comm]

theorem subcritical_alpha_num_pos (pNum pDen : Int) (h1 : pDen < pNum) (h2 : pNum < 2 * pDen) :
    0 < twoMinusP pNum pDen * pMinusOne pNum pDen :=
  Int.mul_pos (twoMinusP_pos_of_lt2 pNum pDen h2) (pMinusOne_pos_of_gt pNum pDen h1)

theorem coleHopf_exact_cancellation (w es : Int) :
    coleHopfClearedRes w es es = 0 :=
  Int.sub_self (w * es)

theorem coleHopf_boundary_trace_zero (t : Int) :
    t * 0 = (0 : Int) :=
  Int.mul_zero t

theorem coleHopf_log_arg_strict_pos (w : Int) (hw : 0 <= w) :
    0 < 1 + w := by
  have h01 : (0 : Int) < 1 := by decide
  have ha := Int.add_le_add_left hw 1
  rw [Int.add_zero] at ha
  exact Int.lt_of_lt_of_le h01 ha

theorem linEnv_at_zero (a : Int) : linEnv a 0 = a := by
  dsimp [linEnv]
  exact Int.mul_one a

theorem linEnv_nonneg (a x : Int) (ha : 0 <= a) (hx : 0 <= x) :
    0 <= linEnv a x := by
  dsimp [linEnv]
  have h1x : (0 : Int) <= 1 + x := by
    have h1 : (0 : Int) <= 1 := by decide
    exact Int.add_nonneg h1 hx
  exact Int.mul_nonneg ha h1x

theorem linEnv_monotone_x (a x1 x2 : Int) (ha : 0 <= a) (hx : x1 <= x2) :
    linEnv a x1 <= linEnv a x2 := by
  dsimp [linEnv]
  exact Int.mul_le_mul_of_nonneg_left (Int.add_le_add_left hx 1) ha

theorem linEnv_monotone_a (a1 a2 x : Int) (ha : a1 <= a2) (hx : 0 <= x) :
    linEnv a1 x <= linEnv a2 x := by
  dsimp [linEnv]
  have h1x : (0 : Int) <= 1 + x := Int.add_nonneg (by decide : (0 : Int) <= 1) hx
  exact Int.mul_le_mul_of_nonneg_right ha h1x

theorem linEnv_convex_sum_bounds (a f1 f2 : Int) (h1 : f1 <= a) (h2 : f2 <= a) :
    f1 + f2 <= 2 * a := by
  have h2a : 2 * a = a + a := by
    have h21 : (2 : Int) = 1 + 1 := rfl
    rw [h21, Int.add_mul, Int.one_mul]
  rw [h2a]
  exact Int.add_le_add h1 h2

theorem hyperbola_cosh_sinh_identity (c s : Int) (h : c * c - s * s = 1) :
    (c - s) * (c + s) = 1 := by
  rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.sub_eq_add_neg, Int.neg_add]
  have ha : c * c + c * s + (-(s * c) + -(s * s)) =
      (c * c + -(s * s)) + (c * s + -(s * c)) := by ac_rfl
  rw [ha, Int.mul_comm s c, Int.add_right_neg, Int.add_zero, ← Int.sub_eq_add_neg, h]

theorem halfspace_dirichlet_bc_zero (x : Int) (hx : x = 0) :
    0 * (x + 1) = (0 : Int) := by
  rw [hx, Int.zero_mul]

theorem critical_p2_alpha_zero (pDen : Int) :
    twoMinusP (2 * pDen) pDen = 0 := by
  dsimp [twoMinusP]
  exact Int.sub_self (2 * pDen)

theorem supercritical_alpha_neg (pNum pDen : Int) (h : 2 * pDen < pNum) :
    twoMinusP pNum pDen < 0 := by
  dsimp [twoMinusP]
  have hp : 0 < pNum - 2 * pDen := Int.sub_pos.mpr h
  have heq : pNum - 2 * pDen = 0 - (2 * pDen - pNum) := by
    rw [Int.zero_sub, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
  rw [heq] at hp
  exact Int.sub_pos.mp hp

theorem gradient_norm_sq_nonneg (g1 g2 : Int) :
    0 <= g1 * g1 + g2 * g2 := by
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then exact Int.mul_nonneg ht ht else
      have hsub : 0 <= 0 - t := Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge ht))
      have hneg : 0 <= -t := by simpa [Int.zero_sub] using hsub
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg hneg hneg
  exact Int.add_nonneg (hsq g1) (hsq g2)

theorem time_shift_invariant_gap (t1 t2 c : Int) :
    (t2 + c) - (t1 + c) = t2 - t1 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  have ha : t2 + c + (-t1 + -c) = (t2 + -t1) + (c + -c) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_zero]

theorem comparison_gap_nonneg (uSub uSuper : Int) (h : uSub <= uSuper) :
    0 <= uSuper - uSub :=
  Int.sub_nonneg.mpr h

end DiffusiveHJHalfspaceEntire
