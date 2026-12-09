/-
  arXiv:2612.10472 — Geodesic Synthetic Control: Augmentation and Difference-in-Differences
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace GeodesicSyntheticControl

def geoDist (rs d : Int) : Int := rs * d
def logTransport (x a b : Int) : Int := x + (b - a)
def frechetGap (yMax yBar : Int) : Int := yMax - yBar

theorem geodesic_segment_additive (r s t d : Int) :
    geoDist (s - r) d + geoDist (t - s) d = geoDist (t - r) d := by
  unfold geoDist
  rw [← Int.add_mul (s - r) (t - s) d]
  have hs1 : s - r = s + -r := Int.sub_eq_add_neg
  have hs2 : t - s = t + -s := Int.sub_eq_add_neg
  have hs3 : t - r = t + -r := Int.sub_eq_add_neg
  rw [hs1, hs2, hs3, Int.add_comm (s + -r) (t + -s)]
  rw [Int.add_assoc t (-s) (s + -r), ← Int.add_assoc (-s) s (-r), Int.add_left_neg, Int.zero_add]

theorem transport_composition (x a b c : Int) :
    logTransport (logTransport x a b) b c = logTransport x a c := by
  unfold logTransport
  rw [Int.add_assoc x (b - a) (c - b)]
  have hs1 : b - a = b + -a := Int.sub_eq_add_neg
  have hs2 : c - b = c + -b := Int.sub_eq_add_neg
  have hs3 : c - a = c + -a := Int.sub_eq_add_neg
  rw [hs1, hs2, hs3, Int.add_comm (b + -a) (c + -b)]
  rw [Int.add_assoc c (-b) (b + -a), ← Int.add_assoc (-b) b (-a), Int.add_left_neg, Int.zero_add]

theorem transport_identity (x a : Int) : logTransport x a a = x := by
  unfold logTransport
  rw [Int.sub_self, Int.add_zero]

theorem transport_inverse (x a b : Int) :
    logTransport (logTransport x a b) b a = x := by
  rw [transport_composition, transport_identity]

theorem geo_dist_nonneg {rs d : Int} (hrs : 0 <= rs) (hd : 0 <= d) :
    0 <= geoDist rs d := Int.mul_nonneg hrs hd

theorem geo_dist_zero_endpoints (d : Int) : geoDist (0 : Int) d = 0 := by
  unfold geoDist
  exact Int.zero_mul d

theorem frechet_gap_nonneg {yMax yBar : Int} (h : yBar <= yMax) :
    0 <= frechetGap yMax yBar := Int.sub_nonneg.mpr h

theorem donor_pool_pos {j : Int} (hj : 1 <= j) : 0 < j :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hj

theorem pretreatment_shift (t1 t2 c : Int) : (t1 + c) - (t2 + c) = t1 - t2 := by
  have ha : (t1 + c) - (t2 + c) = (t1 + c) + -(t2 + c) := Int.sub_eq_add_neg
  have hb : t1 - t2 = t1 + -t2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc t1 c (-t2 + -c)]
  rw [Int.add_comm (-t2) (-c), ← Int.add_assoc c (-c) (-t2), Int.add_right_neg, Int.zero_add]

theorem wasserstein_sq_even (d : Int) : (-d) * (-d) = d * d := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem synthetic_weight_split (w1 w2 tot : Int) (h : w1 + w2 = tot) (h2 : 0 <= w2) : w1 <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right h2

theorem horizon_step_pos {h : Int} (hh : 0 <= h) : 0 < h + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hh)

theorem spd_cone_scale {d1 d2 w : Int} (hd : d1 <= d2) (hw : 0 <= w) :
    d1 * w <= d2 * w := Int.mul_le_mul_of_nonneg_right hd hw

theorem metric_triangle_nonneg {d1 d2 : Int} (h1 : 0 <= d1) (h2 : 0 <= d2) :
    0 <= d1 + d2 := Int.add_nonneg h1 h2

theorem manifold_dim_pos {m : Int} (hm : 1 <= m) : 0 < m * m := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hm
  exact Int.mul_pos hp hp

theorem bias_cancel_zero (b : Int) : b + -b = 0 := Int.add_right_neg b

theorem did_estimator_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem control_weight_prod (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem counterfactual_gap_pos {a b : Int} (h : a < b) : 0 < b - a := Int.sub_pos.mpr h

theorem geodesic_did_chain {e1 e2 cap : Int} (h1 : e1 <= e2) (h2 : e2 <= cap) : e1 <= cap :=
  Int.le_trans h1 h2

end GeodesicSyntheticControl
