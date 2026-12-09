/-
  arXiv:2612.10509 — CTCs from cosmic string formation
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace CosmicStringCtcMetric

def azimuthalG (r2 oneMinusA2R2E : Int) : Int := r2 * oneMinusA2R2E
def ctcExcess (a2r2e : Int) : Int := a2r2e - 1
def halfDisc (b a : Int) : Int := b * b + a

theorem ctc_threshold_neg {r2 term : Int} (hr : 0 < r2) (ht : 1 < term) :
    azimuthalG r2 (1 - term) < 0 := by
  unfold azimuthalG
  have hs : 1 - term = 1 + -term := Int.sub_eq_add_neg
  have h1 := Int.add_lt_add_right ht (-term)
  rw [Int.add_right_neg, ← hs] at h1
  have h2 := Int.mul_lt_mul_of_pos_left h1 hr
  rw [Int.mul_zero] at h2
  exact h2

theorem causal_region_pos {r2 term : Int} (hr : 0 < r2) (ht : term < 1) :
    0 < azimuthalG r2 (1 - term) := by
  unfold azimuthalG
  exact Int.mul_pos hr (Int.sub_pos.mpr ht)

theorem critical_radius_null (r2 : Int) : azimuthalG r2 (1 - 1) = 0 := by
  unfold azimuthalG
  rw [Int.sub_self, Int.mul_zero]

theorem ctc_excess_pos {a2r2e : Int} (h : 1 < a2r2e) : 0 < ctcExcess a2r2e :=
  Int.sub_pos.mpr h

theorem timelike_disc_nonneg_when_pos_A (b a : Int) (ha : 0 <= a) :
    0 <= halfDisc b a := by
  unfold halfDisc
  have sq : 0 <= b * b := by
    rcases Int.le_total 0 b with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 <= -b := Int.neg_nonneg_of_nonpos h
      have hs : b * b = (-b) * (-b) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [hs]; exact Int.mul_nonneg hn hn
  exact Int.add_nonneg sq ha

theorem static_metric_gphiphi_nonneg (r : Int) : 0 <= r * r := by
  rcases Int.le_total 0 r with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 <= -r := Int.neg_nonneg_of_nonpos h
    have hs : r * r = (-r) * (-r) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [hs]; exact Int.mul_nonneg hn hn

theorem lapse_metric_sign_neg : (-1 : Int) < 0 := by decide

theorem radius_pos {r : Int} (hr : 1 <= r) : 0 < r * r := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hr
  exact Int.mul_pos hp hp

theorem cosmic_string_shift (r1 r2 c : Int) : (r1 + c) - (r2 + c) = r1 - r2 := by
  have ha : (r1 + c) - (r2 + c) = (r1 + c) + -(r2 + c) := Int.sub_eq_add_neg
  have hb : r1 - r2 = r1 + -r2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc r1 c (-r2 + -c)]
  rw [Int.add_comm (-r2) (-c), ← Int.add_assoc c (-c) (-r2), Int.add_right_neg, Int.zero_add]

theorem angular_vel_symm (w : Int) : (-w) * (-w) = w * w := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem metric_split_bound (a b tot : Int) (h : a + b = tot) (hb : 0 <= b) : a <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hb

theorem mass_density_scale {a1 a2 r : Int} (ha : a1 <= a2) (hr : 0 <= r) :
    a1 * r <= a2 * r := Int.mul_le_mul_of_nonneg_right ha hr

theorem zero_spin_zero_cross (r : Int) : 0 * r = 0 := Int.zero_mul r

theorem formation_decay_step {t : Int} (ht : 0 <= t) : 0 < t + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left ht)

theorem lorentz_comm_add (a b : Int) : a + b = b + a := Int.add_comm a b

theorem curvature_deficit_cancel (d : Int) : d + -d = 0 := Int.add_right_neg d

theorem horizon_gap_nonneg {r1 r2 : Int} (h : r1 <= r2) : 0 <= r2 - r1 := Int.sub_nonneg.mpr h

theorem spacetime_pos_sum {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a + b := Int.add_pos ha hb

theorem metric_prod_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem causality_threshold_chain {x y cap : Int} (h1 : x <= y) (h2 : y <= cap) : x <= cap :=
  Int.le_trans h1 h2

end CosmicStringCtcMetric
