/-
  arXiv:2612.10439 — A Unified Framework for Efficient Movable Antenna Position Optimization
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace MovableAntennaSimplexMap

def apertureSlack (db sN : Int) : Int := db - sN
def antennaGap (xNext xCurr : Int) : Int := xNext - xCurr
def cumSpacing3 (d1 d2 : Int) : Int := d1 + d2

theorem telescope_three_antennas (x1 x2 x3 : Int) :
    antennaGap x2 x1 + antennaGap x3 x2 = antennaGap x3 x1 := by
  unfold antennaGap
  have s1 : x2 - x1 = x2 + -x1 := Int.sub_eq_add_neg
  have s2 : x3 - x2 = x3 + -x2 := Int.sub_eq_add_neg
  have s3 : x3 - x1 = x3 + -x1 := Int.sub_eq_add_neg
  rw [s1, s2, s3, Int.add_comm (x2 + -x1) (x3 + -x2)]
  rw [Int.add_assoc x3 (-x2) (x2 + -x1), ← Int.add_assoc (-x2) x2 (-x1)]
  rw [Int.add_left_neg, Int.zero_add]

theorem aperture_slack_pos {db sN : Int} (h : sN < db) : 0 < apertureSlack db sN :=
  Int.sub_pos.mpr h

theorem spacing_to_ordered_slack (s1 s2 d1 y1 y2 : Int)
    (hs : s2 = s1 + d1) (hy : y1 <= y2) :
    d1 <= (s2 + y2) - (s1 + y1) := by
  rw [hs]
  have hr : (s1 + d1 + y2) - (s1 + y1) = d1 + (y2 - y1) := by
    have s_sub : (s1 + d1 + y2) - (s1 + y1) = (s1 + d1 + y2) + -(s1 + y1) := Int.sub_eq_add_neg
    have y_sub : y2 - y1 = y2 + -y1 := Int.sub_eq_add_neg
    rw [s_sub, y_sub, Int.neg_add, Int.add_assoc s1 d1 y2, Int.add_assoc s1 (d1 + y2) (-s1 + -y1)]
    rw [Int.add_comm (d1 + y2) (-s1 + -y1), Int.add_assoc (-s1) (-y1) (d1 + y2)]
    rw [← Int.add_assoc s1 (-s1) (-y1 + (d1 + y2)), Int.add_right_neg, Int.zero_add]
    rw [Int.add_comm (-y1) (d1 + y2), Int.add_assoc d1 y2 (-y1)]
  rw [hr]
  exact Int.le_add_of_nonneg_right (Int.sub_nonneg.mpr hy)

theorem cum_spacing_nonneg {d1 d2 : Int} (h1 : 0 <= d1) (h2 : 0 <= d2) :
    0 <= cumSpacing3 d1 d2 := Int.add_nonneg h1 h2

theorem upper_aperture_feasible (sN yN db : Int) (h : yN <= db - sN) :
    sN + yN <= db := by
  have ha := Int.add_le_add_left h sN
  rw [Int.sub_eq_add_neg, Int.add_comm db (-sN), ← Int.add_assoc sN (-sN) db, Int.add_right_neg, Int.zero_add] at ha
  exact ha

theorem subarray_count_pos {b : Int} (hb : 1 <= b) : 0 < b :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hb

theorem antenna_count_pos {n : Int} (hn : 1 <= n) : 0 < n :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn

theorem position_shift_invar (x1 x2 c : Int) : (x1 + c) - (x2 + c) = x1 - x2 := by
  have ha : (x1 + c) - (x2 + c) = (x1 + c) + -(x2 + c) := Int.sub_eq_add_neg
  have hb : x1 - x2 = x1 + -x2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc x1 c (-x2 + -c)]
  rw [Int.add_comm (-x2) (-c), ← Int.add_assoc c (-c) (-x2), Int.add_right_neg, Int.zero_add]

theorem path_coeff_even (a : Int) : (-a) * (-a) = a * a := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem aperture_split (used free tot : Int) (h : used + free = tot) (hf : 0 <= free) :
    used <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hf

theorem beam_gain_scale {g1 g2 p : Int} (hg : g1 <= g2) (hp : 0 <= p) :
    g1 * p <= g2 * p := Int.mul_le_mul_of_nonneg_right hg hp

theorem zero_power_gain (x : Int) : 0 * x = 0 := Int.zero_mul x

theorem kkt_iter_step {k : Int} (hk : 0 <= k) : 0 < k + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hk)

theorem phase_offset_cancel (phi : Int) : phi + -phi = 0 := Int.add_right_neg phi

theorem array_norm_pos {n : Int} (hn : 1 <= n) : 0 < n * n := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn
  exact Int.mul_pos hp hp

theorem spacing_slack_nonneg {a b : Int} (h : a <= b) : 0 <= b - a := Int.sub_nonneg.mpr h

theorem mimo_prod_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem multipath_sum_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem curvature_pos_add {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a + b := Int.add_pos ha hb

theorem movable_antenna_chain {x1 x2 cap : Int} (h1 : x1 <= x2) (h2 : x2 <= cap) :
    x1 <= cap := Int.le_trans h1 h2

end MovableAntennaSimplexMap
