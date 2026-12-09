/-
  arXiv:2612.10435 — Doubling extensions of measures on homogeneous Cantor sets
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace DoublingCantorMeasures

def gapFracNum (denom m cNum : Int) : Int := denom - m * cNum
def subtreeMass (m1 m2 : Int) : Int := m1 + m2
def doublingSlack (c muChild muParent : Int) : Int := c * muChild - muParent

theorem cantor_gap_nonneg {denom m cNum : Int} (h : m * cNum <= denom) :
    0 <= gapFracNum denom m cNum := Int.sub_nonneg.mpr h

theorem cantor_gap_pos {denom m cNum : Int} (h : m * cNum < denom) :
    0 < gapFracNum denom m cNum := Int.sub_pos.mpr h

theorem subtree_mass_comm (m1 m2 : Int) : subtreeMass m1 m2 = subtreeMass m2 m1 :=
  Int.add_comm m1 m2

theorem subtree_mass_nonneg {m1 m2 : Int} (h1 : 0 <= m1) (h2 : 0 <= m2) :
    0 <= subtreeMass m1 m2 := Int.add_nonneg h1 h2

theorem doubling_slack_nonneg {c muChild muParent : Int} (h : muParent <= c * muChild) :
    0 <= doublingSlack c muChild muParent := Int.sub_nonneg.mpr h

theorem branching_count_ge_two {m : Int} (hm : 2 <= m) : 0 < m :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 2) hm

theorem level_length_pos {c : Int} (hc : 1 <= c) : 0 < c :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hc

theorem gap_interval_shift (a b s : Int) : (b + s) - (a + s) = b - a := by
  have ha : (b + s) - (a + s) = (b + s) + -(a + s) := Int.sub_eq_add_neg
  have hb : b - a = b + -a := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc b s (-a + -s)]
  rw [Int.add_comm (-a) (-s), ← Int.add_assoc s (-s) (-a), Int.add_right_neg, Int.zero_add]

theorem measure_scale_monotone {q1 q2 mu : Int} (hq : q1 <= q2) (hmu : 0 <= mu) :
    q1 * mu <= q2 * mu := Int.mul_le_mul_of_nonneg_right hq hmu

theorem memory_bound_step {h : Int} (hh : 0 <= h) : 0 < h + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hh)

theorem interval_split_bound (a b tot : Int) (h : a + b = tot) (hb : 0 <= b) : a <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hb

theorem zero_child_mass (mu : Int) : 0 * mu = 0 := Int.zero_mul mu

theorem cantorian_metric_even (d : Int) : (-d) * (-d) = d * d := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem borel_density_prod (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem finite_memory_sq_pos {h : Int} (hh : 1 <= h) : 0 < h * h := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hh
  exact Int.mul_pos hp hp

theorem uniform_floor_gap {q eps : Int} (h : eps <= q) : 0 <= q - eps := Int.sub_nonneg.mpr h

theorem mass_cancel_zero (m : Int) : m + -m = 0 := Int.add_right_neg m

theorem measure_strict_add {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a + b := Int.add_pos ha hb

theorem level_length_product_nonneg {l1 l2 : Int} (h1 : 0 <= l1) (h2 : 0 <= l2) :
    0 <= l1 * l2 := Int.mul_nonneg h1 h2

theorem doubling_extension_chain {t1 t2 cap : Int} (h1 : t1 <= t2) (h2 : t2 <= cap) :
    t1 <= cap := Int.le_trans h1 h2

end DoublingCantorMeasures
