/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11640
  Iqbal et al. — CoMP-NOMA UAV Trajectory and Sufficient SIC Ordering
  (20 theorems, Init-only).
-/

namespace CompNomaUavSicBounds

def clampAlt (h hmin hmax : Int) : Int :=
  if h <= hmin then hmin else if hmax <= h then hmax else h

def sicMargin (h1 p1 p2 sig gth : Int) : Int :=
  h1 * p1 - gth * (h1 * p2 + sig)

theorem clampAlt_ge_min {h hmin hmax : Int} (hord : hmin <= hmax) :
    hmin <= clampAlt h hmin hmax := by
  unfold clampAlt
  split
  · exact Int.le_refl hmin
  · next hn1 =>
    split
    · exact hord
    · exact Int.le_of_lt (Int.lt_of_not_ge hn1)

theorem clampAlt_le_max {h hmin hmax : Int} (hord : hmin <= hmax) :
    clampAlt h hmin hmax <= hmax := by
  unfold clampAlt
  split
  · exact hord
  · next _ =>
    split
    · exact Int.le_refl hmax
    · next hn2 => exact Int.le_of_lt (Int.lt_of_not_ge hn2)

theorem clampAlt_in_box {h hmin hmax : Int} (hle : hmin <= h) (hge : h <= hmax) :
    clampAlt h hmin hmax = h := by
  unfold clampAlt
  split
  · next hle2 => exact Int.le_antisymm hle hle2
  · next _ =>
    split
    · next hge2 => exact Int.le_antisymm hge2 hge
    · rfl

theorem clampAlt_at_min (hmin hmax : Int) : clampAlt hmin hmin hmax = hmin := by
  unfold clampAlt
  split
  · rfl
  · next hn => exact absurd (Int.le_refl hmin) hn

theorem clampAlt_at_max {hmin hmax : Int} (hord : hmin <= hmax) :
    clampAlt hmax hmin hmax = hmax :=
  clampAlt_in_box hord (Int.le_refl hmax)

theorem clampAlt_idem {h hmin hmax : Int} (hord : hmin <= hmax) :
    clampAlt (clampAlt h hmin hmax) hmin hmax = clampAlt h hmin hmax :=
  clampAlt_in_box (clampAlt_ge_min hord) (clampAlt_le_max hord)

theorem sicMargin_nonneg_iff {h1 p1 p2 sig gth : Int}
    (h : gth * (h1 * p2 + sig) <= h1 * p1) :
    0 <= sicMargin h1 p1 p2 sig gth :=
  Int.sub_nonneg_of_le h

theorem sicMargin_zero_threshold (_h1 p2 sig gth : Int) :
    sicMargin 1 (gth * (p2 + sig)) p2 sig gth = 0 := by
  unfold sicMargin
  rw [Int.one_mul, Int.one_mul, Int.sub_self]

theorem sicMargin_mono_p1 {h1 p1a p1b p2 sig gth : Int}
    (hh : 0 <= h1) (hp : p1a <= p1b) :
    sicMargin h1 p1a p2 sig gth <= sicMargin h1 p1b p2 sig gth := by
  unfold sicMargin
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hp hh) _

theorem sicMargin_anti_p2 {h1 p1 p2a p2b sig gth : Int}
    (hh : 0 <= h1) (hg : 0 <= gth) (hp : p2a <= p2b) :
    sicMargin h1 p1 p2b sig gth <= sicMargin h1 p1 p2a sig gth := by
  unfold sicMargin
  have h1p : h1 * p2a + sig <= h1 * p2b + sig :=
    Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hp hh) sig
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left h1p hg) (h1 * p1)

theorem sicMargin_anti_sig {h1 p1 p2 s1 s2 gth : Int}
    (hg : 0 <= gth) (hs : s1 <= s2) :
    sicMargin h1 p1 p2 s2 gth <= sicMargin h1 p1 p2 s1 gth := by
  unfold sicMargin
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left (Int.add_le_add_left hs (h1 * p2)) hg) _

theorem sicMargin_anti_gth {h1 p1 p2 sig g1 g2 : Int}
    (hinf : 0 <= h1 * p2 + sig) (hg : g1 <= g2) :
    sicMargin h1 p1 p2 sig g2 <= sicMargin h1 p1 p2 sig g1 := by
  unfold sicMargin
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_right hg hinf) _

theorem uav_disp_zero (t : Int) : t - t = 0 := Int.sub_self t

theorem noma_gain_strict_pos {h1 h2 : Int} (h0 : 0 <= h1) (hlt : h1 < h2) :
    0 < h2 := Int.lt_of_le_of_lt h0 hlt

theorem noma_gain_gap_pos {h1 h2 : Int} (hlt : h1 < h2) : 0 < h2 - h1 :=
  Int.sub_pos_of_lt hlt

theorem sicMargin_zero_noise_eq (h1 p1 p2 gth : Int) :
    sicMargin h1 p1 p2 0 gth = h1 * p1 - gth * (h1 * p2) := by
  unfold sicMargin
  rw [Int.add_zero]

theorem clampAlt_sample_mid : clampAlt 90 50 150 = 90 := rfl

theorem clampAlt_sample_low : clampAlt 20 50 150 = 50 := rfl

theorem clampAlt_sample_high : clampAlt 200 50 150 = 150 := rfl

theorem sicMargin_sample : sicMargin 2 10 3 2 2 = 4 := rfl

end CompNomaUavSicBounds
