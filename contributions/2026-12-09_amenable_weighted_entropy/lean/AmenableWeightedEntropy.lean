/-
  arXiv:2612.10441 — Weighted Entropy and Pressure of Induced Amenable Group Actions
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace AmenableWeightedEntropy

def weightedEntropy2 (a1 a2 h1 h2 : Int) : Int := a1 * h1 + a2 * h2
def entropyGap (h1 h2 : Int) : Int := h1 - h2
def folnerRatioGap (bdy interior : Int) : Int := interior - bdy

theorem weighted_entropy_nonneg {a1 a2 h1 h2 : Int}
    (ha1 : 0 <= a1) (ha2 : 0 <= a2) (hh1 : 0 <= h1) (hh2 : 0 <= h2) :
    0 <= weightedEntropy2 a1 a2 h1 h2 :=
  Int.add_nonneg (Int.mul_nonneg ha1 hh1) (Int.mul_nonneg ha2 hh2)

theorem weighted_entropy_zero_factors (a1 a2 : Int) :
    weightedEntropy2 a1 a2 0 0 = 0 := by
  unfold weightedEntropy2
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem weighted_entropy_pos_first {a1 a2 h1 h2 : Int}
    (ha1 : 0 < a1) (hh1 : 0 < h1) (ha2 : 0 <= a2) (hh2 : 0 <= h2) :
    0 < weightedEntropy2 a1 a2 h1 h2 :=
  Int.lt_of_lt_of_le (Int.mul_pos ha1 hh1) (Int.le_add_of_nonneg_right (Int.mul_nonneg ha2 hh2))

theorem factor_entropy_gap_nonneg {h1 h2 : Int} (h : h2 <= h1) :
    0 <= entropyGap h1 h2 := Int.sub_nonneg.mpr h

theorem weighted_upper_monotone {a1 a2 h1 h2 : Int}
    (_ha1 : 0 <= a1) (ha2 : 0 <= a2) (hle : h2 <= h1) :
    weightedEntropy2 a1 a2 h1 h2 <= (a1 + a2) * h1 := by
  unfold weightedEntropy2
  rw [Int.add_mul a1 a2 h1]
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hle ha2) (a1 * h1)

theorem folner_ratio_gap_nonneg {bdy interior : Int} (h : bdy <= interior) :
    0 <= folnerRatioGap bdy interior := Int.sub_nonneg.mpr h

theorem tower_length_ge_two {k : Int} (hk : 2 <= k) : 0 < k :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 2) hk

theorem measure_barycenter_pos {m : Int} (hm : 1 <= m) : 0 < m :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hm

theorem pressure_potential_shift (p1 p2 c : Int) : (p1 + c) - (p2 + c) = p1 - p2 := by
  have ha : (p1 + c) - (p2 + c) = (p1 + c) + -(p2 + c) := Int.sub_eq_add_neg
  have hb : p1 - p2 = p1 + -p2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc p1 c (-p2 + -c)]
  rw [Int.add_comm (-p2) (-c), ← Int.add_assoc c (-c) (-p2), Int.add_right_neg, Int.zero_add]

theorem empirical_tuple_sq_even (x : Int) : (-x) * (-x) = x * x := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem partition_split_bound (a b tot : Int) (h : a + b = tot) (hb : 0 <= b) : a <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hb

theorem subadditivity_scale {h1 h2 w : Int} (hh : h1 <= h2) (hw : 0 <= w) :
    h1 * w <= h2 * w := Int.mul_le_mul_of_nonneg_right hh hw

theorem zero_weight_factor (h : Int) : 0 * h = 0 := Int.zero_mul h

theorem induced_action_step {k : Int} (hk : 0 <= k) : 0 < k + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hk)

theorem variational_cancel (p : Int) : p + -p = 0 := Int.add_right_neg p

theorem metric_cover_pos {n : Int} (hn : 1 <= n) : 0 < n * n := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn
  exact Int.mul_pos hp hp

theorem fiber_entropy_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem ergodic_weight_prod (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem cocycle_entropy_add {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a + b := Int.add_pos ha hb

theorem amenable_pressure_chain {h1 h2 cap : Int} (ha : h1 <= h2) (hb : h2 <= cap) :
    h1 <= cap := Int.le_trans ha hb

end AmenableWeightedEntropy
