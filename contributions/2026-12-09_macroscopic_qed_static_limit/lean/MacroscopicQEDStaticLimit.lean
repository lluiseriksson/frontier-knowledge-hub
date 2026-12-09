-- MacroscopicQEDStaticLimit.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10077

namespace MacroscopicQEDStaticLimit

def ham0 (hq hph : Int) : Int := hq + hph

def vLinear (vlon vpara vspin : Int) : Int := vlon + vpara + vspin

def vTotal (vq vlon vpara vspin vdia : Int) : Int :=
  vq + vLinear vlon vpara vspin + vdia

def hamTotal (hq hph vq vlon vpara vspin vdia : Int) : Int :=
  ham0 hq hph + vTotal vq vlon vpara vspin vdia

def diaEnergy (nd a : Int) : Int := nd * (a * a)

def staticTotal (hq vq vlon nd a : Int) : Int := hq + vq + vlon + diaEnergy nd a

theorem ham0_comm (hq hph : Int) : ham0 hq hph = ham0 hph hq := by
  dsimp [ham0]
  exact Int.add_comm hq hph

theorem hamTotal_flat (hq hph vq vlon vpara vspin vdia : Int) :
    hamTotal hq hph vq vlon vpara vspin vdia =
      hq + hph + vq + vlon + vpara + vspin + vdia := by
  dsimp [hamTotal, ham0, vTotal, vLinear]
  ac_rfl

theorem hamTotal_zero_coupling (hq hph vq : Int) :
    hamTotal hq hph vq 0 0 0 0 = hq + hph + vq := by
  dsimp [hamTotal, ham0, vTotal, vLinear]
  simp only [Int.add_zero]

theorem vTotal_linear_add (vq vlon vpara vspin vdia : Int) :
    vTotal vq vlon vpara vspin vdia = vq + (vlon + vpara + vspin) + vdia := rfl

theorem diaEnergy_nonneg (nd a : Int) (hnd : 0 <= nd) :
    0 <= diaEnergy nd a := by
  dsimp [diaEnergy]
  have hsq : 0 <= a * a := by
    if ha : 0 <= a then
      exact Int.mul_nonneg ha ha
    else
      have hlt : a < 0 := Int.lt_of_not_ge ha
      have hsub : 0 <= 0 - a := Int.le_of_lt (Int.sub_pos.mpr hlt)
      have hneg : 0 <= -a := by simpa [Int.zero_sub] using hsub
      rw [← Int.neg_mul_neg a a]
      exact Int.mul_nonneg hneg hneg
  exact Int.mul_nonneg hnd hsq

theorem diaEnergy_even_field (nd a : Int) :
    diaEnergy nd (-a) = diaEnergy nd a := by
  dsimp [diaEnergy]
  rw [Int.neg_mul_neg]

theorem diaEnergy_monotone_density (n1 n2 a : Int) (hle : n1 <= n2) :
    diaEnergy n1 a <= diaEnergy n2 a := by
  dsimp [diaEnergy]
  have hsq : 0 <= a * a := by
    if ha : 0 <= a then
      exact Int.mul_nonneg ha ha
    else
      have hlt : a < 0 := Int.lt_of_not_ge ha
      have hsub : 0 <= 0 - a := Int.le_of_lt (Int.sub_pos.mpr hlt)
      have hneg : 0 <= -a := by simpa [Int.zero_sub] using hsub
      rw [← Int.neg_mul_neg a a]
      exact Int.mul_nonneg hneg hneg
  exact Int.mul_le_mul_of_nonneg_right hle hsq

theorem diaEnergy_additive_density (n1 n2 a : Int) :
    diaEnergy (n1 + n2) a = diaEnergy n1 a + diaEnergy n2 a := by
  dsimp [diaEnergy]
  exact Int.add_mul n1 n2 (a * a)

theorem quadratic_completion_identity (c b d a : Int) :
    c * (c * (a * a) + 2 * b * a + d) =
      (c * a + b) * (c * a + b) + (c * d - b * b) := by
  have hl : c * (c * (a * a) + 2 * b * a + d) =
      c * a * (c * a) + (c * a * b + c * a * b) + c * d := by
    rw [Int.mul_add, Int.mul_add]
    have t1 : c * (c * (a * a)) = c * a * (c * a) := by ac_rfl
    have t2 : c * (2 * b * a) = c * a * b + c * a * b := by
      have h21 : (2 : Int) = 1 + 1 := rfl
      rw [h21, Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_add]
      have s : c * (b * a) = c * a * b := by ac_rfl
      rw [s]
    rw [t1, t2]
  have hr : (c * a + b) * (c * a + b) + (c * d - b * b) =
      c * a * (c * a) + (c * a * b + c * a * b) + c * d := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_eq_add_neg]
    have ha : (c * a * (c * a) + c * a * b + (b * (c * a) + b * b)) + (c * d + -(b * b)) =
        c * a * (c * a) + (c * a * b + c * a * b) + c * d + (b * b + -(b * b)) := by
      have hc : b * (c * a) = c * a * b := Int.mul_comm _ _
      rw [hc]
      ac_rfl
    rw [ha, Int.add_right_neg, Int.add_zero]
  rw [hl, hr]

theorem quadratic_stability_nonneg (c b d a : Int) (hc : 0 < c) (hdisc : b * b <= c * d) :
    0 <= c * (a * a) + 2 * b * a + d := by
  have hid := quadratic_completion_identity c b d a
  let u := c * a + b
  have hsq : 0 <= u * u := by
    if hu : 0 <= u then
      exact Int.mul_nonneg hu hu
    else
      have hlt : u < 0 := Int.lt_of_not_ge hu
      have hsub : 0 <= 0 - u := Int.le_of_lt (Int.sub_pos.mpr hlt)
      have hneg : 0 <= -u := by simpa [Int.zero_sub] using hsub
      rw [← Int.neg_mul_neg u u]
      exact Int.mul_nonneg hneg hneg
  have hrem : 0 <= c * d - b * b := Int.sub_nonneg.mpr hdisc
  have hprod : 0 <= c * (c * (a * a) + 2 * b * a + d) := by
    rw [hid]
    exact Int.add_nonneg hsq hrem
  if hres : 0 <= c * (a * a) + 2 * b * a + d then
    exact hres
  else
    have hlt : c * (a * a) + 2 * b * a + d < 0 := Int.lt_of_not_ge hres
    have hsubp : 0 < 0 - (c * (a * a) + 2 * b * a + d) := Int.sub_pos.mpr hlt
    rw [Int.zero_sub] at hsubp
    have hbadpos : 0 < -(c * (c * (a * a) + 2 * b * a + d)) := by
      rw [← Int.mul_neg]
      exact Int.mul_pos hc hsubp
    have hsumlt : c * (c * (a * a) + 2 * b * a + d) + 0 < 0 := by
      have s := Int.add_lt_add_left hbadpos (c * (c * (a * a) + 2 * b * a + d))
      rwa [Int.add_right_neg] at s
    have hcontra : (0 : Int) < 0 := Int.lt_of_le_of_lt hprod (by simpa [Int.add_zero] using hsumlt)
    exact absurd hcontra (Int.lt_irrefl 0)

theorem quadratic_stability_strict (c b d a : Int) (hc : 0 < c) (hdisc : b * b < c * d) :
    0 < c * (a * a) + 2 * b * a + d := by
  have hid := quadratic_completion_identity c b d a
  let u := c * a + b
  have hsq : 0 <= u * u := by
    if hu : 0 <= u then
      exact Int.mul_nonneg hu hu
    else
      have hlt : u < 0 := Int.lt_of_not_ge hu
      have hsub : 0 <= 0 - u := Int.le_of_lt (Int.sub_pos.mpr hlt)
      have hneg : 0 <= -u := by simpa [Int.zero_sub] using hsub
      rw [← Int.neg_mul_neg u u]
      exact Int.mul_nonneg hneg hneg
  have hrem : 0 < c * d - b * b := Int.sub_pos.mpr hdisc
  have hprod : 0 < c * (c * (a * a) + 2 * b * a + d) := by
    rw [hid]
    have hstep := Int.add_le_add_right hsq (c * d - b * b)
    rw [Int.zero_add] at hstep
    exact Int.lt_of_lt_of_le hrem hstep
  if hres : 0 < c * (a * a) + 2 * b * a + d then
    exact hres
  else
    have hle : c * (a * a) + 2 * b * a + d <= 0 := Int.not_lt.mp hres
    have hneg : 0 <= -(c * (a * a) + 2 * b * a + d) := by
      simpa [Int.zero_sub] using (Int.sub_nonneg.mpr hle)
    have hbadnn : 0 <= -(c * (c * (a * a) + 2 * b * a + d)) := by
      rw [← Int.mul_neg]
      exact Int.mul_nonneg (Int.le_of_lt hc) hneg
    have hsum : 0 + 0 < c * (c * (a * a) + 2 * b * a + d) + -(c * (c * (a * a) + 2 * b * a + d)) :=
      Int.add_lt_add_of_lt_of_le hprod hbadnn
    rw [Int.add_right_neg, Int.zero_add] at hsum
    exact absurd hsum (Int.lt_irrefl 0)

theorem static_vs_full_difference (hq hph vq vlon vpara vspin nd a : Int) :
    hamTotal hq hph vq vlon vpara vspin (diaEnergy nd a) - staticTotal hq vq vlon nd a =
      hph + vpara + vspin := by
  dsimp [hamTotal, ham0, vTotal, vLinear, staticTotal]
  rw [Int.sub_eq_add_neg, Int.neg_add, Int.neg_add, Int.neg_add]
  have ha : hq + hph + (vq + (vlon + vpara + vspin) + diaEnergy nd a) +
      (-hq + -vq + -vlon + -diaEnergy nd a) =
      (hq + -hq) + (vq + -vq) + (vlon + -vlon) + (diaEnergy nd a + -diaEnergy nd a) +
        (hph + vpara + vspin) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_right_neg, Int.add_right_neg, Int.add_right_neg]
  simp only [Int.zero_add]

theorem static_exact_when_transverse_zero (hq vq vlon nd a : Int) :
    hamTotal hq 0 vq vlon 0 0 (diaEnergy nd a) = staticTotal hq vq vlon nd a := by
  dsimp [hamTotal, ham0, vTotal, vLinear, staticTotal]
  simp only [Int.add_zero]
  ac_rfl

theorem para_spin_cancel_leaves_lon (vq vlon w vdia : Int) :
    vTotal vq vlon w (-w) vdia = vq + vlon + vdia := by
  dsimp [vTotal, vLinear]
  have ha : vq + (vlon + w + -w) + vdia = vq + vlon + (w + -w) + vdia := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_zero]

theorem denominator_gap_cleared (g2 wc wq : Int) :
    g2 * (wc + wq) - g2 * wc = g2 * wq := by
  rw [Int.mul_add, Int.sub_eq_add_neg]
  have ha : g2 * wc + g2 * wq + -(g2 * wc) = (g2 * wc + -(g2 * wc)) + g2 * wq := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]

theorem denominator_gap_pos (g2 wc wq : Int) (hg : 0 < g2) (hwq : 0 < wq) :
    g2 * wc < g2 * (wc + wq) := by
  have hp : 0 < g2 * wq := Int.mul_pos hg hwq
  have h := denominator_gap_cleared g2 wc wq
  rw [← h] at hp
  exact Int.sub_pos.mp hp

theorem diamagnetic_shift_monotone (hq hph vq vlon vpara vspin n1 n2 a : Int) (hn : n1 <= n2) :
    hamTotal hq hph vq vlon vpara vspin (diaEnergy n1 a) <=
      hamTotal hq hph vq vlon vpara vspin (diaEnergy n2 a) := by
  dsimp [hamTotal, ham0, vTotal, vLinear]
  have hd := diaEnergy_monotone_density n1 n2 a hn
  exact Int.add_le_add_left (Int.add_le_add_left hd _) _

theorem total_energy_additive_matter (hq1 hq2 hph vq1 vq2 vlon vpara vspin vdia : Int) :
    hamTotal (hq1 + hq2) hph (vq1 + vq2) vlon vpara vspin vdia =
      hamTotal hq1 hph vq1 vlon vpara vspin vdia + hq2 + vq2 := by
  dsimp [hamTotal, ham0, vTotal, vLinear]
  ac_rfl

theorem zero_field_vanishes_dia (nd : Int) : diaEnergy nd 0 = 0 := by
  dsimp [diaEnergy]
  simp

theorem zero_density_vanishes_dia (a : Int) : diaEnergy 0 a = 0 := by
  dsimp [diaEnergy]
  simp

end MacroscopicQEDStaticLimit
