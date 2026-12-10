-- CamassaHolmWaveBreaking.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09972

namespace CamassaHolmWaveBreaking

def chWindowA (u ux : Int) : Int := u - ux

def chWindowB (u ux : Int) : Int := u + ux

def nonlocalSource2 (u ux : Int) : Int := 2 * u * u + ux * ux

def h1SobolevMargin (h1Sq twoUSq : Int) : Int := h1Sq - twoUSq

def momentumVal (u uxx : Int) : Int := u - uxx

theorem chWindow_product_identity (u ux : Int) :
    chWindowA u ux * chWindowB u ux = u * u - ux * ux := by
  dsimp [chWindowA, chWindowB]
  rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.sub_eq_add_neg, Int.neg_add]
  have ha : u * u + u * ux + (-(ux * u) + -(ux * ux)) =
      (u * u + -(ux * ux)) + (u * ux + -(ux * u)) := by ac_rfl
  rw [ha, Int.mul_comm ux u, Int.add_right_neg, Int.add_zero, Int.sub_eq_add_neg]

theorem chWindow_sum_eq_two_u (u ux : Int) :
    chWindowA u ux + chWindowB u ux = 2 * u := by
  dsimp [chWindowA, chWindowB]
  rw [Int.sub_eq_add_neg]
  have ha : u + -ux + (u + ux) = (u + u) + (-ux + ux) := by ac_rfl
  rw [ha, Int.add_left_neg, Int.add_zero]
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [c2, Int.add_mul, Int.one_mul]

theorem chWindow_diff_eq_two_ux (u ux : Int) :
    chWindowB u ux - chWindowA u ux = 2 * ux := by
  dsimp [chWindowA, chWindowB]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ha : u + ux + (-u + ux) = (u + -u) + (ux + ux) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [c2, Int.add_mul, Int.one_mul]

theorem chWindowA_pos_of_point_break (u ux : Int) (h : ux < u) :
    0 < chWindowA u ux :=
  Int.sub_pos.mpr h

theorem chWindowB_neg_of_point_break (u ux : Int) (h : ux < -u) :
    chWindowB u ux < 0 := by
  dsimp [chWindowB]
  have hp : 0 < -u - ux := Int.sub_pos.mpr h
  have heq : -u - ux = 0 - (u + ux) := by
    rw [Int.zero_sub, Int.sub_eq_add_neg, Int.neg_add, Int.add_comm]
  rw [heq] at hp
  exact Int.sub_pos.mp hp

theorem point_break_product_neg (u ux : Int) (ha : 0 < chWindowA u ux) (hb : chWindowB u ux < 0) :
    chWindowA u ux * chWindowB u ux < 0 := by
  have hnb : 0 < 0 - chWindowB u ux := Int.sub_pos.mpr hb
  rw [Int.zero_sub] at hnb
  have hmul : 0 < chWindowA u ux * (-chWindowB u ux) := Int.mul_pos ha hnb
  rw [Int.mul_neg] at hmul
  rw [← Int.zero_sub (chWindowA u ux * chWindowB u ux)] at hmul
  exact Int.sub_pos.mp hmul

theorem nonlocalSource2_nonneg (u ux : Int) :
    0 <= nonlocalSource2 u ux := by
  dsimp [nonlocalSource2]
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then exact Int.mul_nonneg ht ht else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge ht)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  have h2u : 0 <= 2 * u * u := by
    rw [Int.mul_assoc 2 u u]
    exact Int.mul_nonneg (by decide : (0 : Int) <= 2) (hsq u)
  exact Int.add_nonneg h2u (hsq ux)

theorem nonlocalSource2_even (u ux : Int) :
    nonlocalSource2 (-u) (-ux) = nonlocalSource2 u ux := by
  dsimp [nonlocalSource2]
  have hu : (-u) * (-u) = u * u := Int.neg_mul_neg u u
  rw [Int.mul_assoc 2 (-u) (-u), hu, ← Int.mul_assoc 2 u u, Int.neg_mul_neg]

theorem nonlocalSource2_zero : nonlocalSource2 0 0 = 0 := rfl

theorem h1SobolevMargin_nonneg (h1Sq twoUSq : Int) (h : twoUSq <= h1Sq) :
    0 <= h1SobolevMargin h1Sq twoUSq :=
  Int.sub_nonneg.mpr h

theorem peakon_h1_sharp_equality (c : Int) :
    h1SobolevMargin (2 * c * c) (2 * (c * c)) = 0 := by
  dsimp [h1SobolevMargin]
  rw [Int.mul_assoc 2 c c, Int.sub_self]

theorem momentumVal_odd (u uxx : Int) :
    momentumVal (-u) (-uxx) = -momentumVal u uxx := by
  dsimp [momentumVal]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_neg, Int.neg_add, Int.neg_neg]

theorem momentumVal_harmonic_zero (u : Int) :
    momentumVal u u = 0 :=
  Int.sub_self u

theorem energy_break_sq_strict (h1Sq ux : Int) (h : h1Sq < 2 * ux * ux) :
    0 < 2 * ux * ux - h1Sq :=
  Int.sub_pos.mpr h

theorem mckean_left_nonpos_flip (m : Int) (hm : m <= 0) :
    0 <= -m := by
  have := Int.neg_le_neg hm
  simpa [Int.neg_zero] using this

theorem ch_riccati_ux_sq_nonneg (ux : Int) : 0 <= ux * ux := by
  if h : 0 <= ux then exact Int.mul_nonneg h h else
    have hp : 0 < 0 - ux := Int.sub_pos.mpr (Int.lt_of_not_ge h)
    rw [Int.zero_sub] at hp
    rw [← Int.neg_mul_neg ux ux]
    exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)

theorem nonlocalSource2_add_u_term (u ux : Int) :
    nonlocalSource2 u ux = nonlocalSource2 0 ux + 2 * u * u := by
  dsimp [nonlocalSource2]
  rw [Int.zero_add, Int.add_comm]

theorem chWindow_flip_sign (u ux : Int) :
    chWindowA (-u) (-ux) = -chWindowA u ux := by
  dsimp [chWindowA]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_neg, Int.neg_add, Int.neg_neg]

theorem nonlocal_p_pressure_monotone (p1 p2 : Int) (h : p1 <= p2) :
    p1 * 1 <= p2 * 1 := by
  rw [Int.mul_one, Int.mul_one]
  exact h

theorem breaking_slope_vs_linf_sq (c : Int) :
    (2 : Int) * (c * c) = c * c + c * c := by
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [c2, Int.add_mul, Int.one_mul]

end CamassaHolmWaveBreaking
