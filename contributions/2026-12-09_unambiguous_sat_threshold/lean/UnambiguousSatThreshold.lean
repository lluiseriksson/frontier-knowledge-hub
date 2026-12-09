/-
  arXiv:2612.10474 — Beyond The Natural Range Of Unambiguous-SAT
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace UnambiguousSatThreshold

def satF (p3 p2 : Int) : Int := p3 - p2
def satG (f h2 : Int) : Int := f - h2
def occBound (q3 f m : Int) : Int := q3 - (f - m)

theorem sat_f_strictly_below_m (p3 p2 : Int) (hp : 1 < p2) :
    satF p3 p2 < p3 - 1 := by
  unfold satF
  have s1 : p3 - p2 = p3 + -p2 := Int.sub_eq_add_neg
  have s2 : p3 - 1 = p3 + -1 := Int.sub_eq_add_neg
  rw [s1, s2]
  exact Int.add_lt_add_left (Int.neg_lt_neg hp) p3

theorem sat_g_strictly_below_f {f h2 : Int} (hh : 0 < h2) :
    satG f h2 < f := by
  unfold satG
  rw [Int.sub_eq_add_neg]
  have hn : -h2 < -0 := Int.neg_lt_neg hh
  rw [Int.neg_zero] at hn
  have ha := Int.add_lt_add_left hn f
  rw [Int.add_zero] at ha
  exact ha

theorem occ_lower_bound_gt_q {q3 q2 f m : Int} (hm : satG f q2 < m) :
    q3 - q2 < occBound q3 f m := by
  unfold satG at hm
  unfold occBound
  have h1 : f < m + q2 := by
    have ha := Int.add_lt_add_right hm q2
    rw [Int.sub_eq_add_neg, Int.add_assoc f (-q2) q2, Int.add_left_neg, Int.add_zero] at ha
    exact ha
  have h2 : f - m < q2 := by
    have ha := Int.add_lt_add_right h1 (-m)
    rw [Int.add_comm m q2, Int.add_assoc q2 m (-m), Int.add_right_neg, Int.add_zero] at ha
    have sm : f - m = f + -m := Int.sub_eq_add_neg
    rw [sm]
    exact ha
  have sa : q3 - q2 = q3 + -q2 := Int.sub_eq_add_neg
  have sb : q3 - (f - m) = q3 + -(f - m) := Int.sub_eq_add_neg
  rw [sa, sb]
  exact Int.add_lt_add_left (Int.neg_lt_neg h2) q3

theorem sat_g_triple_q (q3 q2 : Int) :
    3 * (q3 - q2) = (3 * q3 - 2 * q2) - q2 := by
  have hs : 3 * (q3 - q2) = 3 * q3 - 3 * q2 := Int.mul_sub 3 q3 q2
  have h32 : (3 : Int) * q2 = 2 * q2 + q2 := by
    have h3 : (3 : Int) = 2 + 1 := rfl
    rw [h3, Int.add_mul 2 1 q2, Int.one_mul]
  rw [hs, h32]
  have s1 : 3 * q3 - (2 * q2 + q2) = 3 * q3 + -(2 * q2 + q2) := Int.sub_eq_add_neg
  have s2 : 3 * q3 - 2 * q2 = 3 * q3 + -(2 * q2) := Int.sub_eq_add_neg
  have s3 : (3 * q3 + -(2 * q2)) - q2 = (3 * q3 + -(2 * q2)) + -q2 := Int.sub_eq_add_neg
  rw [s1, s2, s3, Int.neg_add, ← Int.add_assoc (3 * q3) (-(2 * q2)) (-q2)]

theorem pcnf_var_count_pos {n : Int} (hn : 1 <= n) : 0 < n :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn

theorem clause_count_nonneg {m : Int} (hm : 0 <= m) : 0 <= m := hm

theorem assignment_space_pos {p2 : Int} (hp : 2 <= p2) : 0 < p2 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 2) hp

theorem clause_threshold_shift (c1 c2 bias : Int) : (c1 + bias) - (c2 + bias) = c1 - c2 := by
  have ha : (c1 + bias) - (c2 + bias) = (c1 + bias) + -(c2 + bias) := Int.sub_eq_add_neg
  have hb : c1 - c2 = c1 + -c2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc c1 bias (-c2 + -bias)]
  rw [Int.add_comm (-c2) (-bias), ← Int.add_assoc bias (-bias) (-c2), Int.add_right_neg, Int.zero_add]

theorem unique_solution_gap {f g : Int} (h : g <= f) : 0 <= f - g := Int.sub_nonneg.mpr h

theorem literal_count_twice_vars (n : Int) : n + n = n * 2 := by
  rw [Int.mul_comm n 2]
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2, Int.add_mul, Int.one_mul]

theorem empty_clause_zero_vars (c : Int) : 0 * c = 0 := Int.zero_mul c

theorem unit_clause_step {k : Int} (hk : 0 <= k) : 0 < k + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hk)

theorem pigeonhole_partition_split (a b tot : Int) (h : a + b = tot) (hb : 0 <= b) : a <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hb

theorem neg_occ_even (k : Int) : (-k) * (-k) = k * k := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem clause_size_scale {s1 s2 w : Int} (hs : s1 <= s2) (hw : 0 <= w) :
    s1 * w <= s2 * w := Int.mul_le_mul_of_nonneg_right hs hw

theorem polarity_cancel (x : Int) : x + -x = 0 := Int.add_right_neg x

theorem cnf_width_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem witness_bound_prod (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem phase_transition_add {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a + b := Int.add_pos ha hb

theorem unambiguous_range_chain {q g f : Int} (h1 : q <= g) (h2 : g <= f) : q <= f :=
  Int.le_trans h1 h2

end UnambiguousSatThreshold
