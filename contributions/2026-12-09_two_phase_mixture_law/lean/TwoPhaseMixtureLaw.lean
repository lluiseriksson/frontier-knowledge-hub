/-
  arXiv:2612.10711 — Operator Inference ROM for Two-Phase Free-Surface Flows
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace TwoPhaseMixtureLaw

def mixDensity (rhoA rhoW a num : Int) : Int :=
  (num - a) * rhoA + a * rhoW

def mixDensityInc (rhoA drho a num : Int) : Int :=
  num * rhoA + a * drho

theorem mixture_form_equiv (rhoA rhoW a num : Int) :
    mixDensity rhoA rhoW a num = mixDensityInc rhoA (rhoW - rhoA) a num := by
  unfold mixDensity mixDensityInc
  rw [Int.sub_mul, Int.mul_sub]
  have hs1 : (num * rhoA - a * rhoA) + a * rhoW = (num * rhoA + -(a * rhoA)) + a * rhoW := by
    have h1 : num * rhoA - a * rhoA = num * rhoA + -(a * rhoA) := Int.sub_eq_add_neg
    rw [h1]
  have hs2 : num * rhoA + (a * rhoW - a * rhoA) = num * rhoA + (a * rhoW + -(a * rhoA)) := by
    have h2 : a * rhoW - a * rhoA = a * rhoW + -(a * rhoA) := Int.sub_eq_add_neg
    rw [h2]
  rw [hs1, hs2, Int.add_assoc (num * rhoA) (-(a * rhoA)) (a * rhoW), Int.add_comm (-(a * rhoA)) (a * rhoW)]

theorem mix_pure_air (rhoA rhoW num : Int) :
    mixDensity rhoA rhoW 0 num = num * rhoA := by
  unfold mixDensity
  have h0 : -(0 : Int) = 0 := rfl
  have hs : num - 0 = num + -0 := Int.sub_eq_add_neg
  rw [hs, h0, Int.add_zero, Int.zero_mul, Int.add_zero]

theorem mix_pure_water (rhoA rhoW num : Int) :
    mixDensity rhoA rhoW num num = num * rhoW := by
  unfold mixDensity
  rw [Int.sub_self num, Int.zero_mul, Int.zero_add]

theorem mix_lower_bound {rhoA rhoW a num : Int}
    (ha : 0 <= a) (han : a <= num) (hAW : rhoA <= rhoW) :
    num * rhoA <= mixDensity rhoA rhoW a num := by
  rw [mixture_form_equiv]
  unfold mixDensityInc
  have hd : 0 <= rhoW - rhoA := Int.sub_nonneg.mpr hAW
  have _unused : 0 <= num - a := Int.sub_nonneg.mpr han
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg ha hd)

theorem mix_upper_bound {rhoA rhoW a num : Int}
    (ha : 0 <= a) (han : a <= num) (hAW : rhoA <= rhoW) :
    mixDensity rhoA rhoW a num <= num * rhoW := by
  unfold mixDensity
  have h1 : 0 <= num - a := Int.sub_nonneg.mpr han
  have hm := Int.mul_le_mul_of_nonneg_left hAW h1
  have hsum := Int.add_le_add_right hm (a * rhoW)
  rw [← Int.add_mul] at hsum
  have hs : (num - a) + a = num := by
    have ha1 : num - a = num + -a := Int.sub_eq_add_neg
    rw [ha1, Int.add_assoc num (-a) a, Int.add_left_neg, Int.add_zero]
  rw [hs] at hsum
  have _ha : 0 <= a := ha
  exact hsum

theorem mix_monotone_in_alpha {rhoA rhoW a1 a2 num : Int}
    (h12 : a1 <= a2) (hAW : rhoA <= rhoW) :
    mixDensity rhoA rhoW a1 num <= mixDensity rhoA rhoW a2 num := by
  rw [mixture_form_equiv, mixture_form_equiv]
  unfold mixDensityInc
  have hd : 0 <= rhoW - rhoA := Int.sub_nonneg.mpr hAW
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right h12 hd) (num * rhoA)

theorem mix_viscosity_nonneg {muA muW a num : Int}
    (hma : 0 <= muA) (hmw : 0 <= muW) (ha : 0 <= a) (han : a <= num) :
    0 <= mixDensity muA muW a num := by
  unfold mixDensity
  exact Int.add_nonneg (Int.mul_nonneg (Int.sub_nonneg.mpr han) hma) (Int.mul_nonneg ha hmw)

theorem density_jump_nonneg {rhoA rhoW : Int} (h : rhoA <= rhoW) :
    0 <= rhoW - rhoA := Int.sub_nonneg.mpr h

theorem reduced_pressure_shift (p r g : Int) :
    (p - r * g) + r * g = p := by
  have hs : p - r * g = p + -(r * g) := Int.sub_eq_add_neg
  rw [hs, Int.add_assoc p (-(r * g)) (r * g), Int.add_left_neg, Int.add_zero]

theorem inflow_outflow_sum_split (fIn fOut fTot : Int) (h : fIn + fOut = fTot) :
    fTot - fIn = fOut := by
  rw [← h, Int.add_comm fIn fOut, Int.add_sub_cancel]

theorem pod_mode_scale_left (c a b : Int) : (2 * a) * c * b = 2 * (a * c * b) := by
  rw [Int.mul_assoc 2 a c, Int.mul_assoc 2 (a * c) b]

theorem pod_mode_scale_right (c a b : Int) : a * c * (2 * b) = 2 * (a * c * b) := by
  rw [Int.mul_comm (a * c) (2 * b), Int.mul_assoc 2 b (a * c), Int.mul_comm b (a * c)]

theorem pod_bilinear_add_left (a1 a2 c b : Int) :
    (a1 + a2) * c * b = a1 * c * b + a2 * c * b := by
  rw [Int.add_mul, Int.add_mul]

theorem pod_bilinear_add_right (a c b1 b2 : Int) :
    a * c * (b1 + b2) = a * c * b1 + a * c * b2 := by
  rw [Int.mul_add]

theorem pod_bilinear_zero_left (c b : Int) : 0 * c * b = 0 := by
  rw [Int.zero_mul, Int.zero_mul]

theorem pod_bilinear_zero_right (a c : Int) : a * c * 0 = 0 := Int.mul_zero (a * c)

theorem rom_residual_sub_linear (x y z : Int) : (x - y) + (y - z) = x - z := by
  have h1 : x - y = x + -y := Int.sub_eq_add_neg
  have h2 : y - z = y + -z := Int.sub_eq_add_neg
  have h3 : x - z = x + -z := Int.sub_eq_add_neg
  rw [h1, h2, h3, Int.add_assoc x (-y) (y + -z), ← Int.add_assoc (-y) y (-z), Int.add_left_neg, Int.zero_add]

theorem volume_fraction_bounds_add {a1 a2 n1 n2 : Int} (h1 : a1 <= n1) (h2 : a2 <= n2) :
    a1 + a2 <= n1 + n2 := Int.add_le_add h1 h2

theorem two_phase_momentum_nonneg {m k : Int} (hm : 0 <= m) (hk : 0 <= k) :
    0 <= m + k := Int.add_nonneg hm hk

theorem hydro_static_head_monotone {z1 z2 rg : Int} (hz : z1 <= z2) (hrg : 0 <= rg) :
    z1 * rg <= z2 * rg := Int.mul_le_mul_of_nonneg_right hz hrg

end TwoPhaseMixtureLaw
