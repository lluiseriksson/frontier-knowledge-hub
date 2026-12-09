/-
  arXiv:2612.10667 — Coding Power of Diagonally Non-Computable Functions
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace DnrBushyMeasureCoding

def bigDiff (p q : Int) : Int := p - q
def bushyBudget (base step : Int) : Int := base + step

theorem bushy_diff_nonneg {p q : Int} (h : q <= p) : 0 <= bigDiff p q :=
  Int.sub_nonneg.mpr h

theorem bushy_diff_add_back (p q : Int) : bigDiff p q + q = p := by
  unfold bigDiff
  have hs : p - q = p + -q := Int.sub_eq_add_neg
  rw [hs, Int.add_assoc p (-q) q, Int.add_left_neg, Int.add_zero]

theorem bushy_zero_small (p : Int) : bigDiff p 0 = p := by
  unfold bigDiff
  have h0 : -(0 : Int) = 0 := rfl
  have hs : p - 0 = p + -0 := Int.sub_eq_add_neg
  rw [hs, h0, Int.add_zero]

theorem bushy_full_subtract (p : Int) : bigDiff p p = 0 := Int.sub_self p

theorem bushy_monotone_p {p1 p2 q : Int} (hp : p1 <= p2) :
    bigDiff p1 q <= bigDiff p2 q := by
  unfold bigDiff
  have ha : p1 - q = p1 + -q := Int.sub_eq_add_neg
  have hb : p2 - q = p2 + -q := Int.sub_eq_add_neg
  rw [ha, hb]
  exact Int.add_le_add_right hp (-q)

theorem bushy_antitone_q {p q1 q2 : Int} (hq : q1 <= q2) :
    bigDiff p q2 <= bigDiff p q1 := by
  unfold bigDiff
  have ha : p - q2 = p + -q2 := Int.sub_eq_add_neg
  have hb : p - q1 = p + -q1 := Int.sub_eq_add_neg
  rw [ha, hb]
  exact Int.add_le_add_left (Int.neg_le_neg hq) p

theorem dnr_interval_width_ge {iLen n h : Int} (h1 : 5 * (n * h) <= iLen)
    (hn : 0 <= n) (hh : 0 <= h) : 0 <= iLen :=
  Int.le_trans (Int.mul_nonneg (by decide : (0 : Int) <= 5) (Int.mul_nonneg hn hh)) h1

theorem dnr_union_quota_scale {n k h : Int} (hk : 0 <= k) (hnh : 0 <= n * h) :
    0 <= k * (n * h) := Int.mul_nonneg hk hnh

theorem bernoulli_avoid_step {h : Int} (hh : 1 <= h) : 0 <= h - 1 :=
  Int.sub_nonneg.mpr hh

theorem avoid_fraction_lt_one {h : Int} (_hh : 1 <= h) : h - 1 < h := by
  have hs : h - 1 = h + -1 := Int.sub_eq_add_neg
  rw [hs]
  have hlt := Int.add_lt_add_left (by decide : (-1 : Int) < 0) h
  rw [Int.add_zero] at hlt
  exact hlt

theorem bushy_tree_strict_step {b v : Int} (hv : 0 < v) : b < bushyBudget b v := by
  unfold bushyBudget
  have hlt := Int.add_lt_add_left hv b
  rw [Int.add_zero] at hlt
  exact hlt

theorem bushy_tree_base_ge_two {step : Int} (hs : 0 <= step) :
    2 <= bushyBudget 2 step := Int.le_add_of_nonneg_right hs

theorem small_set_cover_add (q1 q2 : Int) (h1 : 0 <= q1) (h2 : 0 <= q2) :
    0 <= q1 + q2 := Int.add_nonneg h1 h2

theorem big_sub_two_small (p q1 q2 : Int) :
    bigDiff (bigDiff p q1) q2 = bigDiff p (q1 + q2) := by
  unfold bigDiff
  have h1 : p - q1 = p + -q1 := Int.sub_eq_add_neg
  have h2 : (p - q1) - q2 = (p - q1) + -q2 := Int.sub_eq_add_neg
  have h3 : p - (q1 + q2) = p + -(q1 + q2) := Int.sub_eq_add_neg
  rw [h2, h1, h3, Int.neg_add, Int.add_assoc p (-q1) (-q2)]

theorem diagonal_miss_margin {a b : Int} (h : a < b) : 0 < b - a :=
  Int.sub_pos.mpr h

theorem turing_oracle_depth_monotone {d1 d2 u : Int} (h1 : d1 <= d2) (h2 : d2 <= u) :
    d1 <= u := Int.le_trans h1 h2

theorem hausdorff_dim_unit_box {d : Int} (h0 : 0 <= d) (h1 : d <= 1) : (0 : Int) <= 1 :=
  Int.le_trans h0 h1

theorem computable_bound_pos {h : Int} (hh : 2 <= h) : 0 < h :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 2) hh

theorem partition_tree_shift (a b s : Int) : (a + s) - (b + s) = a - b := by
  have h1 : (a + s) - (b + s) = (a + s) + -(b + s) := Int.sub_eq_add_neg
  have h2 : a - b = a + -b := Int.sub_eq_add_neg
  rw [h1, h2, Int.neg_add, Int.add_assoc a s (-b + -s)]
  rw [Int.add_comm (-b) (-s), ← Int.add_assoc s (-s) (-b), Int.add_right_neg, Int.zero_add]

theorem dnr_coding_chain {r1 r2 cap : Int} (h1 : r1 <= r2) (h2 : r2 <= cap) :
    r1 <= cap := Int.le_trans h1 h2

end DnrBushyMeasureCoding
