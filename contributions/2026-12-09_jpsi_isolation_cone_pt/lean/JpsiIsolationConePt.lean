/-
  arXiv:2612.10654 — Activity Around J/psi Mesons as a Probe of Production Mechanism
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace JpsiIsolationConePt

def totalActivity (xUe xHr xRad : Int) : Int := xUe + xHr + xRad
def isolDoubled (to tp tm : Int) : Int := 2 * to - (tp + tm)

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem activity_nonneg {xUe xHr xRad : Int} (h1 : 0 <= xUe) (h2 : 0 <= xHr) (h3 : 0 <= xRad) :
    0 <= totalActivity xUe xHr xRad := by
  unfold totalActivity
  exact Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem activity_ge_ue {xUe xHr xRad : Int} (h2 : 0 <= xHr) (h3 : 0 <= xRad) :
    xUe <= totalActivity xUe xHr xRad := by
  unfold totalActivity
  rw [Int.add_assoc]
  exact Int.le_add_of_nonneg_right (Int.add_nonneg h2 h3)

theorem activity_ge_hr {xUe xHr xRad : Int} (h1 : 0 <= xUe) (h3 : 0 <= xRad) :
    xHr <= totalActivity xUe xHr xRad := by
  unfold totalActivity
  exact Int.le_trans (Int.le_add_of_nonneg_left h1) (Int.le_add_of_nonneg_right h3)

theorem activity_ge_rad {xUe xHr xRad : Int} (h1 : 0 <= xUe) (h2 : 0 <= xHr) :
    xRad <= totalActivity xUe xHr xRad := by
  unfold totalActivity
  exact Int.le_add_of_nonneg_left (Int.add_nonneg h1 h2)

theorem activity_monotone {u1 u2 r1 r2 k1 k2 : Int} (hu : u1 <= u2) (hr : r1 <= r2) (hk : k1 <= k2) :
    totalActivity u1 r1 k1 <= totalActivity u2 r2 k2 := by
  unfold totalActivity
  exact Int.add_le_add (Int.add_le_add hu hr) hk

theorem isol_cone_conservation (to tp tm : Int) :
    isolDoubled to tp tm + (tp + tm) = 2 * to := by
  unfold isolDoubled
  have hs : 2 * to - (tp + tm) = 2 * to + -(tp + tm) := Int.sub_eq_add_neg
  rw [hs, Int.add_assoc (2 * to) (-(tp + tm)) (tp + tm), Int.add_left_neg, Int.add_zero]

theorem isol_cone_nonneg {to tp tm : Int} (h : tp + tm <= 2 * to) :
    0 <= isolDoubled to tp tm := Int.sub_nonneg.mpr h

theorem isol_cone_zero_balanced (tp tm : Int) :
    isolDoubled (tp + tm) (tp + tm) (tp + tm) = 0 := by
  unfold isolDoubled
  have h11 : (2 : Int) = 1 + 1 := rfl
  rw [h11, Int.add_mul, Int.one_mul]
  exact Int.sub_self ((tp + tm) + (tp + tm))

theorem isol_cone_le_twice_to {to tp tm : Int} (htp : 0 <= tp) (htm : 0 <= tm) :
    isolDoubled to tp tm <= 2 * to := by
  unfold isolDoubled
  have hs : 2 * to - (tp + tm) = 2 * to + -(tp + tm) := Int.sub_eq_add_neg
  rw [hs]
  have ha := Int.add_le_add_left (Int.neg_nonpos_of_nonneg (Int.add_nonneg htp htm)) (2 * to)
  rw [Int.add_zero] at ha
  exact ha

theorem isol_symm_transverse (to tp tm : Int) :
    isolDoubled to tp tm = isolDoubled to tm tp := by
  unfold isolDoubled
  rw [Int.add_comm tp tm]

theorem isol_monotone_to {to1 to2 tp tm : Int} (h : to1 <= to2) :
    isolDoubled to1 tp tm <= isolDoubled to2 tp tm := by
  unfold isolDoubled
  have hm := Int.mul_le_mul_of_nonneg_left h (by decide : (0 : Int) <= 2)
  have h1 : 2 * to1 - (tp + tm) = 2 * to1 + -(tp + tm) := Int.sub_eq_add_neg
  have h2 : 2 * to2 - (tp + tm) = 2 * to2 + -(tp + tm) := Int.sub_eq_add_neg
  rw [h1, h2]
  exact Int.add_le_add_right hm (-(tp + tm))

theorem splitting_kernel_ge_one (z : Int) : 1 <= 1 + z * z :=
  Int.le_add_of_nonneg_right (sq_nonneg z)

theorem splitting_kernel_even (z : Int) : 1 + (-z) * (-z) = 1 + z * z := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem splitting_denom_pos {z : Int} (h : z < 1) : 0 < 1 - z :=
  Int.sub_pos.mpr h

theorem pt_threshold_nonneg {pt pMin : Int} (h : pMin <= pt) : 0 <= pt - pMin :=
  Int.sub_nonneg.mpr h

theorem charmonium_mass_pos {m : Int} (hm : 0 < m) : 0 < m * m := Int.mul_pos hm hm

theorem toward_away_cone_symm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem prompt_nonprompt_split (p np tot : Int) (h : p + np = tot) :
    tot - np = p := by
  rw [← h, Int.add_sub_cancel]

theorem jet_fragment_shift (x1 x2 d : Int) : (x1 + d) - (x2 + d) = x1 - x2 := by
  have ha : (x1 + d) - (x2 + d) = (x1 + d) + -(x2 + d) := Int.sub_eq_add_neg
  have hb : x1 - x2 = x1 + -x2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc x1 d (-x2 + -d)]
  rw [Int.add_comm (-x2) (-d), ← Int.add_assoc d (-d) (-x2), Int.add_right_neg, Int.zero_add]

theorem qcd_jpsi_production_chain {s1 s2 cap : Int} (h1 : s1 <= s2) (h2 : s2 <= cap) :
    s1 <= cap := Int.le_trans h1 h2

end JpsiIsolationConePt
