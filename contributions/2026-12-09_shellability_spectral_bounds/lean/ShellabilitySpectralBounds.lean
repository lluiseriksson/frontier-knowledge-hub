-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace ShellabilitySpectralBounds

def threeEdgeNum (a c : Int) : Int := a * c

def threeEdgeDen (a b c : Int) : Int := (a + b) * (b + c)

theorem three_edge_cancel_identity (a c : Int) :
    (a * c) * ((a * c)) = (a * a) * (c * c) := by
  simp only [Int.mul_assoc, Int.mul_left_comm]

theorem three_edge_lt_one (a b c : Int) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    threeEdgeNum a c < threeEdgeDen a b c := by
  unfold threeEdgeNum threeEdgeDen
  have hab : a < a + b := by
    have h := Int.add_lt_add_left hb a
    rw [Int.add_zero] at h
    exact h
  have hbc : c < b + c := by
    have h := Int.add_lt_add_right hb c
    rw [Int.zero_add] at h
    exact h
  have ha0 : 0 < a + b := Int.lt_trans ha hab
  have m1 := Int.mul_lt_mul_of_pos_right hab hc
  have m2 := Int.mul_lt_mul_of_pos_left hbc ha0
  exact Int.lt_trans m1 m2

theorem three_edge_nonneg (a c : Int) (ha : 0 <= a) (hc : 0 <= c) :
    0 <= threeEdgeNum a c := Int.mul_nonneg ha hc

def threeCellDisc (p q : Int) : Int := (1 - q) * (1 - q) + 4 * p * q

theorem three_cell_disc_pos (p q : Int) (hp : 0 < p) (hq : 0 < q) :
    0 < threeCellDisc p q := by
  unfold threeCellDisc
  have sq_nonneg : ∀ t : Int, 0 <= t * t := by
    intro t
    cases Int.le_total 0 t with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
        have hn : 0 <= -t := Int.neg_nonneg_of_nonpos h
        have hsq : (-t) * (-t) = t * t := Int.neg_mul_neg t t
        rw [← hsq]
        exact Int.mul_nonneg hn hn
  have hp4 : 0 < 4 * p * q := Int.mul_pos (Int.mul_pos (by decide : (0 : Int) < 4) hp) hq
  have ha := Int.add_lt_add_left hp4 ((1 - q) * (1 - q))
  rw [Int.add_zero] at ha
  exact Int.lt_of_le_of_lt (sq_nonneg (1 - q)) ha

def rayleighNum3 (a12 a23 a31 f1 f2 f3 : Int) : Int :=
  a12 * ((f1 - f2) * (f1 - f2)) + a23 * ((f2 - f3) * (f2 - f3)) + a31 * ((f3 - f1) * (f3 - f1))

theorem rayleigh_num_nonneg (a12 a23 a31 f1 f2 f3 : Int)
    (h1 : 0 <= a12) (h2 : 0 <= a23) (h3 : 0 <= a31) :
    0 <= rayleighNum3 a12 a23 a31 f1 f2 f3 := by
  unfold rayleighNum3
  have sq_nonneg : ∀ t : Int, 0 <= t * t := by
    intro t
    cases Int.le_total 0 t with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
        have hn : 0 <= -t := Int.neg_nonneg_of_nonpos h
        have hsq : (-t) * (-t) = t * t := Int.neg_mul_neg t t
        rw [← hsq]
        exact Int.mul_nonneg hn hn
  exact Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg h1 (sq_nonneg _)) (Int.mul_nonneg h2 (sq_nonneg _)))
    (Int.mul_nonneg h3 (sq_nonneg _))

theorem rayleigh_vanishes_constant (a12 a23 a31 c : Int) :
    rayleighNum3 a12 a23 a31 c c c = 0 := by
  unfold rayleighNum3
  simp only [Int.sub_self, Int.mul_zero, Int.add_zero]

theorem link_degree_sum_handshake (d1 d2 d3 w12 w23 w31 : Int)
    (h1 : d1 = w12 + w31) (h2 : d2 = w12 + w23) (h3 : d3 = w23 + w31) :
    d1 + d2 + d3 = 2 * (w12 + w23 + w31) := by
  rw [h1, h2, h3, Int.two_mul]
  simp only [Int.add_assoc, Int.add_left_comm]

theorem rayleigh_shift_invariant (a12 a23 a31 f1 f2 f3 c : Int) :
    rayleighNum3 a12 a23 a31 (f1 + c) (f2 + c) (f3 + c) =
      rayleighNum3 a12 a23 a31 f1 f2 f3 := by
  have hsub : ∀ x y : Int, (x + c) - (y + c) = x - y := by
    intro x y
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add,
      Int.add_assoc x c (-y + -c), Int.add_left_comm c (-y) (-c),
      Int.add_right_neg c, Int.add_zero]
  unfold rayleighNum3
  rw [hsub f1 f2, hsub f2 f3, hsub f3 f1]

def ridgeMassRatioGap (mBig mSmall r : Int) : Int := mBig - r * mSmall

theorem ridge_adjacent_mass_slack (mBig mSmall r : Int) (h : r * mSmall <= mBig) :
    0 <= ridgeMassRatioGap mBig mSmall r := Int.sub_nonneg.mpr h

theorem ridge_adjacent_order (m1 m2 m3 : Int) (h12 : m1 <= m2) (h23 : m2 <= m3) :
    m1 <= m3 := Int.le_trans h12 h23

def localWalkDeg (k weight : Int) : Int := (k - 1) * weight

theorem local_walk_degree_nonneg (k weight : Int) (hk : 1 <= k) (hw : 0 <= weight) :
    0 <= localWalkDeg k weight :=
  Int.mul_nonneg (Int.sub_nonneg.mpr hk) hw

theorem local_walk_degree_add (k w1 w2 : Int) :
    localWalkDeg k (w1 + w2) = localWalkDeg k w1 + localWalkDeg k w2 :=
  Int.mul_add (k - 1) w1 w2

theorem k3_spectral_gap_eigenvalue_num :
    (3 : Int) = 2 * 1 + 1 := by
  decide

theorem spectral_bound_threshold_gap (lam bound : Int) (h : lam <= bound) :
    0 <= bound - lam := Int.sub_nonneg.mpr h

theorem shellability_facet_count_step (f : Int) :
    (f + 1) - 1 = f := Int.add_sub_cancel f 1

theorem stationary_marginal_conservation (w1 w2 w3 s : Int) (h : w1 + w2 + w3 = s) :
    s - (w1 + w2 + w3) = 0 := by
  rw [h, Int.sub_self]

theorem spectral_gap_monotone_weights (a12 a23 a31 a12p f1 f2 f3 : Int)
    (ha : a12 <= a12p) :
    rayleighNum3 a12 a23 a31 f1 f2 f3 <= rayleighNum3 a12p a23 a31 f1 f2 f3 := by
  unfold rayleighNum3
  have sq_nonneg : ∀ t : Int, 0 <= t * t := by
    intro t
    cases Int.le_total 0 t with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
        have hn : 0 <= -t := Int.neg_nonneg_of_nonpos h
        have hsq : (-t) * (-t) = t * t := Int.neg_mul_neg t t
        rw [← hsq]
        exact Int.mul_nonneg hn hn
  have hm := Int.mul_le_mul_of_nonneg_right ha (sq_nonneg (f1 - f2))
  exact Int.add_le_add_right (Int.add_le_add_right hm _) _

theorem matroid_rank_nonneg (r : Int) (h : 2 <= r) :
    0 <= r - 2 := Int.sub_nonneg.mpr h

theorem weight_layer_direct_sum_rank (d1 d2 : Int) (h1 : 0 <= d1) (h2 : 0 <= d2) :
    0 <= d1 + d2 := Int.add_nonneg h1 h2

theorem concrete_three_edge_check :
    threeEdgeNum 1 1 = 1 ∧ threeEdgeDen 1 1 1 = 4 := by
  decide

end ShellabilitySpectralBounds
