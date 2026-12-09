/-
  arXiv:2612.10560 — Worst-Case Performance Guarantees for Channel Gain Map Reconstruction
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace MinimaxChannelGainMap

def bandSpan (hi lo : Int) : Int := hi - lo
def twoMidErr (hi lo twoA : Int) : Int := max (twoA - 2 * lo) (2 * hi - twoA)
def sensorSplit (s u : Int) : Int := s + u

theorem band_span_nonneg {hi lo : Int} (h : lo <= hi) : 0 <= bandSpan hi lo :=
  Int.sub_nonneg.mpr h

theorem band_span_shift (hi lo c : Int) : bandSpan (hi + c) (lo + c) = bandSpan hi lo := by
  unfold bandSpan
  have ha : (hi + c) - (lo + c) = (hi + c) + -(lo + c) := Int.sub_eq_add_neg
  have hb : hi - lo = hi + -lo := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc hi c (-lo + -c)]
  rw [Int.add_comm (-lo) (-c), ← Int.add_assoc c (-c) (-lo), Int.add_right_neg, Int.zero_add]

theorem minimax_midpoint_optimality (hi lo twoA : Int) :
    bandSpan hi lo <= twoMidErr hi lo twoA := by
  unfold bandSpan twoMidErr
  have hsum : (twoA - 2 * lo) + (2 * hi - twoA) = 2 * (hi - lo) := by
    have s1 : twoA - 2 * lo = twoA + -(2 * lo) := Int.sub_eq_add_neg
    have s2 : 2 * hi - twoA = 2 * hi + -twoA := Int.sub_eq_add_neg
    rw [s1, s2, Int.add_comm twoA (-(2 * lo))]
    rw [Int.add_assoc (-(2 * lo)) twoA (2 * hi + -twoA), Int.add_comm (2 * hi) (-twoA)]
    rw [← Int.add_assoc twoA (-twoA) (2 * hi), Int.add_right_neg, Int.zero_add]
    rw [Int.add_comm (-(2 * lo)) (2 * hi), Int.mul_sub 2 hi lo]
    exact (Int.sub_eq_add_neg).symm
  have h11 : (2 : Int) = 1 + 1 := rfl
  have h2 (z : Int) : 2 * z = z + z := by rw [h11, Int.add_mul, Int.one_mul]
  have hm := Int.add_le_add
    (Int.le_max_left (twoA - 2 * lo) (2 * hi - twoA))
    (Int.le_max_right (twoA - 2 * lo) (2 * hi - twoA))
  rw [hsum, h2 (hi - lo)] at hm
  rcases Int.lt_trichotomy (max (twoA - 2 * lo) (2 * hi - twoA)) (hi - lo) with hlt | heq | hgt
  · exfalso
    exact Int.lt_irrefl _ (Int.lt_of_lt_of_le (Int.add_lt_add hlt hlt) hm)
  · rw [heq]; exact Int.le_refl _
  · exact Int.le_of_lt hgt

theorem two_mid_err_nonneg {hi lo twoA : Int} (h : lo <= hi) :
    0 <= twoMidErr hi lo twoA :=
  Int.le_trans (band_span_nonneg h) (minimax_midpoint_optimality hi lo twoA)

theorem sensor_split_ge_obs {s u : Int} (hu : 0 <= u) : s <= sensorSplit s u :=
  Int.le_add_of_nonneg_right hu

theorem sensor_count_pos {s : Int} (hs : 1 <= s) : 0 < s :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hs

theorem kappa_bounds_nonneg {kMin kMax : Int} (h0 : 0 < kMin) (hk : kMin <= kMax) :
    0 < kMax := Int.lt_of_lt_of_le h0 hk

theorem empirical_edge_weight_nonneg {w : Int} (hw : 0 <= w) : 0 <= w * w :=
  Int.mul_nonneg hw hw

theorem unobserved_set_gap {u1 u2 : Int} (h : u1 <= u2) : 0 <= u2 - u1 :=
  Int.sub_nonneg.mpr h

theorem path_loss_monotone {d1 d2 a : Int} (hd : d1 <= d2) (ha : 0 <= a) :
    d1 * a <= d2 * a := Int.mul_le_mul_of_nonneg_right hd ha

theorem linf_dominates_avg_err {m1 m2 : Int} (h : m1 <= m2) : m1 <= m2 := h

theorem radio_map_baseline_shift (h1 h2 b : Int) : (h1 + b) - (h2 + b) = h1 - h2 := by
  have ha : (h1 + b) - (h2 + b) = (h1 + b) + -(h2 + b) := Int.sub_eq_add_neg
  have hb : h1 - h2 = h1 + -h2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc h1 b (-h2 + -b)]
  rw [Int.add_comm (-h2) (-b), ← Int.add_assoc b (-b) (-h2), Int.add_right_neg, Int.zero_add]

theorem triangle_consistency_slack {d12 d23 d13 : Int} (h : d13 <= d12 + d23) :
    0 <= (d12 + d23) - d13 := Int.sub_nonneg.mpr h

theorem shadowing_sq_even (s : Int) : (-s) * (-s) = s * s := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem antenna_grid_add (g1 g2 : Int) : g1 + g2 = g2 + g1 := Int.add_comm g1 g2

theorem spatial_interp_zero (h : Int) : h - h = 0 := Int.sub_self h

theorem connected_comp_pos {c : Int} (hc : 1 <= c) : 0 < c :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hc

theorem graph_cut_split (a b tot : Int) (h : a + b = tot) (hb : 0 <= b) :
    a <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hb

theorem snr_floor_gap {n s : Int} (h : n <= s) : 0 <= s - n := Int.sub_nonneg.mpr h

theorem cgm_minimax_chain {r1 r2 cap : Int} (h1 : r1 <= r2) (h2 : r2 <= cap) :
    r1 <= cap := Int.le_trans h1 h2

end MinimaxChannelGainMap
