/-
  arXiv:2612.10643 — Analytical Growth Rates of Parametric Instabilities of Alfven Waves (CGL Model)
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace AlfvenCglParametricGrowth

def pumpFreq (v k : Int) : Int := v * k
def sidebandUp (w w0 : Int) : Int := w + w0
def sidebandDown (w w0 : Int) : Int := w - w0
def cglAnisoNum (b xi : Int) : Int := 3 + b * b * xi

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem pump_freq_zero_k (v : Int) : pumpFreq v 0 = 0 := Int.mul_zero v

theorem pump_freq_monotone_k {v k1 k2 : Int} (hv : 0 <= v) (hk : k1 <= k2) :
    pumpFreq v k1 <= pumpFreq v k2 := Int.mul_le_mul_of_nonneg_left hk hv

theorem sideband_gap (w w0 : Int) :
    sidebandUp w w0 - sidebandDown w w0 = 2 * w0 := by
  unfold sidebandUp sidebandDown
  have h1 : (w + w0) - (w - w0) = (w + w0) + -(w - w0) := Int.sub_eq_add_neg
  have h2 : w - w0 = w + -w0 := Int.sub_eq_add_neg
  rw [h1, h2, Int.neg_add, Int.neg_neg, Int.add_assoc w w0 (-w + w0)]
  rw [Int.add_comm w0 (-w + w0), ← Int.add_assoc w (-w + w0) w0]
  rw [← Int.add_assoc w (-w) w0, Int.add_right_neg, Int.zero_add]
  have h11 : (2 : Int) = 1 + 1 := rfl
  rw [h11, Int.add_mul, Int.one_mul]

theorem sideband_sum (w w0 : Int) :
    sidebandUp w w0 + sidebandDown w w0 = 2 * w := by
  unfold sidebandUp sidebandDown
  have h2 : w - w0 = w + -w0 := Int.sub_eq_add_neg
  rw [h2, Int.add_assoc w w0 (w + -w0), Int.add_comm w0 (w + -w0)]
  rw [Int.add_assoc w (-w0) w0, Int.add_left_neg, Int.add_zero]
  have h11 : (2 : Int) = 1 + 1 := rfl
  rw [h11, Int.add_mul, Int.one_mul]

theorem three_wave_conservation (w1 ws w0 : Int) (h : w1 + ws = w0) :
    w0 - ws = w1 := by
  rw [← h, Int.add_sub_cancel]

theorem backscatter_k_gap (k0 k1 : Int) : (k0 + k1) - k1 = k0 :=
  Int.add_sub_cancel k0 k1

theorem cgl_aniso_ge_base {b xi : Int} (hxi : 0 <= xi) :
    3 <= cglAnisoNum b xi := by
  unfold cglAnisoNum
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg (sq_nonneg b) hxi)

theorem cgl_aniso_pos {b xi : Int} (hxi : 0 <= xi) :
    0 < cglAnisoNum b xi :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 3) (cgl_aniso_ge_base hxi)

theorem cgl_aniso_even_b (b xi : Int) :
    cglAnisoNum (-b) xi = cglAnisoNum b xi := by
  unfold cglAnisoNum
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem acoustic_branch_diff (w b k : Int) :
    (w * w - b * (k * k)) + b * (k * k) = w * w := Int.sub_add_cancel _ _

theorem acoustic_root_vanishes {w a k : Int} (h : w = a * k) :
    w * w - (a * a) * (k * k) = 0 := by
  rw [h, Int.mul_assoc a k (a * k), Int.mul_comm k (a * k)]
  rw [Int.mul_assoc a k k, ← Int.mul_assoc a a (k * k)]
  exact Int.sub_self _

theorem growth_rate_nonneg_sq (g : Int) : 0 <= g * g := sq_nonneg g

theorem transverse_amp_sq_nonneg (bx by_ : Int) : 0 <= bx * bx + by_ * by_ :=
  Int.add_nonneg (sq_nonneg bx) (sq_nonneg by_)

theorem pressure_ratio_slack {pPar pPerp : Int} (h : pPerp <= pPar) :
    0 <= pPar - pPerp := Int.sub_nonneg.mpr h

theorem beta_plasma_scaled_nonneg {b t : Int} (hb : 0 <= b) (ht : 0 <= t) :
    0 <= b * t := Int.mul_nonneg hb ht

theorem decay_threshold_margin {gMax gCrit : Int} (h : gCrit <= gMax) :
    0 <= gMax - gCrit := Int.sub_nonneg.mpr h

theorem alfven_wave_momentum_add (k1 k2 d : Int) :
    (k1 + d) - (k2 + d) = k1 - k2 := by
  have ha : (k1 + d) - (k2 + d) = (k1 + d) + -(k2 + d) := Int.sub_eq_add_neg
  have hb : k1 - k2 = k1 + -k2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc k1 d (-k2 + -d)]
  rw [Int.add_comm (-k2) (-d), ← Int.add_assoc d (-d) (-k2), Int.add_right_neg, Int.zero_add]

theorem wave_energy_add_comm (e1 e2 : Int) : e1 + e2 = e2 + e1 := Int.add_comm e1 e2

theorem modulational_branch_monotone {r1 r2 s : Int} (h : r1 <= r2) (hs : 0 <= s) :
    r1 * s <= r2 * s := Int.mul_le_mul_of_nonneg_right h hs

theorem parametric_instability_chain {g1 g2 gCap : Int} (h1 : g1 <= g2) (h2 : g2 <= gCap) :
    g1 <= gCap := Int.le_trans h1 h2

end AlfvenCglParametricGrowth
