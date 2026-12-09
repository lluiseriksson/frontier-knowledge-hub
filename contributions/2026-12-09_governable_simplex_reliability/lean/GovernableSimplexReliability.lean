/-
  arXiv:2612.10703 — MetaWriter: Governable Survey Metrics & Reachability Simplex
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace GovernableSimplexReliability

def tcasScore (w1 w2 w3 s1 s2 s3 : Int) : Int := w1 * s1 + w2 * s2 + w3 * s3
def reachProd (d1 d2 a1 a2 : Int) : Int := d1 * d2 - a1 * a2

theorem tcas_upper_envelope {w1 w2 w3 s1 s2 s3 m d : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hw3 : 0 <= w3)
    (h1 : s1 <= m) (h2 : s2 <= m) (h3 : s3 <= m) (hsum : w1 + w2 + w3 = d) :
    tcasScore w1 w2 w3 s1 s2 s3 <= d * m := by
  unfold tcasScore
  have hle := Int.add_le_add
    (Int.add_le_add (Int.mul_le_mul_of_nonneg_left h1 hw1) (Int.mul_le_mul_of_nonneg_left h2 hw2))
    (Int.mul_le_mul_of_nonneg_left h3 hw3)
  rw [← Int.add_mul, ← Int.add_mul, hsum] at hle
  exact hle

theorem tcas_lower_envelope {w1 w2 w3 s1 s2 s3 m d : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hw3 : 0 <= w3)
    (h1 : m <= s1) (h2 : m <= s2) (h3 : m <= s3) (hsum : w1 + w2 + w3 = d) :
    d * m <= tcasScore w1 w2 w3 s1 s2 s3 := by
  unfold tcasScore
  have hle := Int.add_le_add
    (Int.add_le_add (Int.mul_le_mul_of_nonneg_left h1 hw1) (Int.mul_le_mul_of_nonneg_left h2 hw2))
    (Int.mul_le_mul_of_nonneg_left h3 hw3)
  rw [← Int.add_mul, ← Int.add_mul, hsum] at hle
  exact hle

theorem tcas_nonneg {w1 w2 w3 s1 s2 s3 : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hw3 : 0 <= w3)
    (hs1 : 0 <= s1) (hs2 : 0 <= s2) (hs3 : 0 <= s3) :
    0 <= tcasScore w1 w2 w3 s1 s2 s3 := by
  unfold tcasScore
  exact Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg hw1 hs1) (Int.mul_nonneg hw2 hs2)) (Int.mul_nonneg hw3 hs3)

theorem shortfall_nonneg (pt ph : Int) : 0 <= max 0 (pt - ph) :=
  Int.le_max_left 0 (pt - ph)

theorem shortfall_satisfied {pt ph : Int} (h : pt <= ph) : max 0 (pt - ph) = 0 := by
  have h1 : pt - ph <= 0 := Int.neg_nonneg.mp (by rw [Int.neg_sub]; exact Int.sub_nonneg.mpr h)
  exact Int.max_eq_left h1

theorem shortfall_gap_pos {pt ph : Int} (h : ph < pt) : 0 < max 0 (pt - ph) := by
  have hp : 0 < pt - ph := Int.sub_pos.mpr h
  exact Int.lt_of_lt_of_le hp (Int.le_max_right 0 (pt - ph))

theorem reach_survive_nonneg {d1 d2 s1 s2 : Int} (h1 : s1 <= d1) (h2 : s2 <= d2) :
    0 <= (d1 - s1) * (d2 - s2) :=
  Int.mul_nonneg (Int.sub_nonneg.mpr h1) (Int.sub_nonneg.mpr h2)

theorem reach_survive_le_den {d1 d2 s1 s2 : Int}
    (hs1 : 0 <= s1) (hs2 : 0 <= s2) (hd1 : s1 <= d1) (hd2 : 0 <= d2) :
    (d1 - s1) * (d2 - s2) <= d1 * d2 := by
  have hb1 : d1 - s1 <= d1 := by
    have hs : d1 - s1 = d1 + -s1 := Int.sub_eq_add_neg
    rw [hs]
    have ha := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hs1) d1
    rw [Int.add_zero] at ha
    exact ha
  have hb2 : d2 - s2 <= d2 := by
    have hs : d2 - s2 = d2 + -s2 := Int.sub_eq_add_neg
    rw [hs]
    have ha := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hs2) d2
    rw [Int.add_zero] at ha
    exact ha
  have hp1 : 0 <= d1 - s1 := Int.sub_nonneg.mpr hd1
  exact Int.le_trans (Int.mul_le_mul_of_nonneg_left hb2 hp1) (Int.mul_le_mul_of_nonneg_right hb1 hd2)

theorem reach_prob_nonneg {d1 d2 a1 a2 : Int} (h : a1 * a2 <= d1 * d2) :
    0 <= reachProd d1 d2 a1 a2 := by
  unfold reachProd
  exact Int.sub_nonneg.mpr h

theorem reach_prob_le_den {d1 d2 a1 a2 : Int} (ha1 : 0 <= a1) (ha2 : 0 <= a2) :
    reachProd d1 d2 a1 a2 <= d1 * d2 := by
  unfold reachProd
  have hs : d1 * d2 - a1 * a2 = d1 * d2 + -(a1 * a2) := Int.sub_eq_add_neg
  rw [hs]
  have ha := Int.add_le_add_left (Int.neg_nonpos_of_nonneg (Int.mul_nonneg ha1 ha2)) (d1 * d2)
  rw [Int.add_zero] at ha
  exact ha

theorem reach_monotone_edge {d a b1 b2 : Int} (ha : 0 <= a) (hb : b1 <= b2) :
    reachProd d 1 a b2 <= reachProd d 1 a b1 := by
  unfold reachProd
  have hmul := Int.mul_le_mul_of_nonneg_left hb ha
  have h1 : d * 1 - a * b2 = d * 1 + -(a * b2) := Int.sub_eq_add_neg
  have h2 : d * 1 - a * b1 = d * 1 + -(a * b1) := Int.sub_eq_add_neg
  rw [h1, h2]
  exact Int.add_le_add_left (Int.neg_le_neg hmul) (d * 1)

theorem reach_source_certain (d : Int) : reachProd d 1 d 0 = d := by
  unfold reachProd
  rw [Int.mul_one, Int.mul_zero]
  have hs : d - 0 = d + -0 := Int.sub_eq_add_neg
  rw [hs]
  exact Int.add_zero d

theorem resp_share_nonneg {a r l : Int} (ha : 0 <= a) (hr : 0 <= r) (hl : 0 <= l) :
    0 <= a * r * l := Int.mul_nonneg (Int.mul_nonneg ha hr) hl

theorem resp_share_le_total {x rest tot : Int} (hr : 0 <= rest) (hsum : x + rest = tot) :
    x <= tot := by
  rw [← hsum]
  exact Int.le_add_of_nonneg_right hr

theorem resp_part_conservation {x1 x2 x3 tot : Int} (h : x1 + x2 + x3 = tot) :
    tot - (x1 + x2) = x3 := by
  rw [← h, Int.add_comm (x1 + x2) x3, Int.add_sub_cancel]

theorem eval_consensus_add (u q m1 m2 : Int) : u * q * (m1 + m2) = u * q * m1 + u * q * m2 :=
  Int.mul_add (u * q) m1 m2

theorem shortfall_monotone_target {pt1 pt2 ph : Int} (h : pt1 <= pt2) :
    max 0 (pt1 - ph) <= max 0 (pt2 - ph) := by
  have hd : pt1 - ph <= pt2 - ph := by
    have ha : pt1 - ph = pt1 + -ph := Int.sub_eq_add_neg
    have hb : pt2 - ph = pt2 + -ph := Int.sub_eq_add_neg
    rw [ha, hb]
    exact Int.add_le_add_right h (-ph)
  exact Int.max_le.mpr ⟨Int.le_max_left 0 (pt2 - ph), Int.le_trans hd (Int.le_max_right 0 (pt2 - ph))⟩

theorem shortfall_antitone_obs {pt ph1 ph2 : Int} (h : ph1 <= ph2) :
    max 0 (pt - ph2) <= max 0 (pt - ph1) := by
  have hd : pt - ph2 <= pt - ph1 := by
    have ha : pt - ph2 = pt + -ph2 := Int.sub_eq_add_neg
    have hb : pt - ph1 = pt + -ph1 := Int.sub_eq_add_neg
    rw [ha, hb]
    exact Int.add_le_add_left (Int.neg_le_neg h) pt
  exact Int.max_le.mpr ⟨Int.le_max_left 0 (pt - ph1), Int.le_trans hd (Int.le_max_right 0 (pt - ph1))⟩

theorem gate_temp_scale_pos {diff T : Int} (hd : 0 < diff) (hT : 0 < T) :
    0 < diff * T := Int.mul_pos hd hT

theorem governable_weight_chain {a b c : Int} (h1 : a <= b) (h2 : b <= c) :
    a <= c := Int.le_trans h1 h2

end GovernableSimplexReliability
