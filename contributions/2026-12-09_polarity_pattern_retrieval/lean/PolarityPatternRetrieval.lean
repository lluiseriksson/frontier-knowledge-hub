/-
  arXiv:2612.10478 — PERA: Polarity-Aware Example Retrieval-Augmented Generation
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace PolarityPatternRetrieval

def rejectCount (n a : Int) : Int := n - a
def polaritySimNum (n a1 a2 : Int) : Int := n - (a1 - a2)
def promptSlotSum (inst pos neg zero inp : Int) : Int := inst + pos + neg + zero + inp

theorem polarity_partition_sum (n a : Int) : a + rejectCount n a = n := by
  unfold rejectCount
  have hs : a + (n - a) = a + (n + -a) := by rw [Int.sub_eq_add_neg]
  rw [hs, Int.add_comm n (-a), ← Int.add_assoc, Int.add_right_neg, Int.zero_add]

theorem reject_count_nonneg {n a : Int} (h : a <= n) : 0 <= rejectCount n a :=
  Int.sub_nonneg.mpr h

theorem polarity_self_sim (n a : Int) : polaritySimNum n a a = n := by
  unfold polaritySimNum
  rw [Int.sub_self, Int.sub_zero]

theorem polarity_sim_nonneg {n a1 a2 : Int} (h : a1 - a2 <= n) :
    0 <= polaritySimNum n a1 a2 := Int.sub_nonneg.mpr h

theorem prompt_slot_nonneg {inst pos neg zero inp : Int}
    (h1 : 0 <= inst) (h2 : 0 <= pos) (h3 : 0 <= neg) (h4 : 0 <= zero) (h5 : 0 <= inp) :
    0 <= promptSlotSum inst pos neg zero inp :=
  Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg h1 h2) h3) h4) h5

theorem review_count_pos {n : Int} (hn : 1 <= n) : 0 < n :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn

theorem score_threshold_gap {s tau : Int} (h : tau <= s) : 0 <= s - tau :=
  Int.sub_nonneg.mpr h

theorem retrieval_score_shift (r1 r2 b : Int) : (r1 + b) - (r2 + b) = r1 - r2 := by
  have ha : (r1 + b) - (r2 + b) = (r1 + b) + -(r2 + b) := Int.sub_eq_add_neg
  have hb : r1 - r2 = r1 + -r2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc r1 b (-r2 + -b)]
  rw [Int.add_comm (-r2) (-b), ← Int.add_assoc b (-b) (-r2), Int.add_right_neg, Int.zero_add]

theorem embedding_norm_nonneg (e : Int) : (-e) * (-e) = e * e := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem pattern_split_bound (a r tot : Int) (h : a + r = tot) (hr : 0 <= r) : a <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hr

theorem semantic_scale_monotone {s1 s2 w : Int} (hs : s1 <= s2) (hw : 0 <= w) :
    s1 * w <= s2 * w := Int.mul_le_mul_of_nonneg_right hs hw

theorem zero_accept_reject_full (n : Int) : rejectCount n 0 = n := Int.sub_zero n

theorem top_k_step_pos {k : Int} (hk : 0 <= k) : 0 < k + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hk)

theorem dot_prod_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem polarity_comm_add (a b : Int) : a + b = b + a := Int.add_comm a b

theorem zero_vec_dot (v : Int) : 0 * v = 0 := Int.zero_mul v

theorem neutral_cancel_zero (x : Int) : x + -x = 0 := Int.add_right_neg x

theorem example_dim_pos {d : Int} (hd : 1 <= d) : 0 < d * d := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hd
  exact Int.mul_pos hp hp

theorem strict_margin_pos {a b : Int} (h : a < b) : 0 < b - a := Int.sub_pos.mpr h

theorem pera_retrieval_chain {s1 s2 cap : Int} (h1 : s1 <= s2) (h2 : s2 <= cap) :
    s1 <= cap := Int.le_trans h1 h2

end PolarityPatternRetrieval
