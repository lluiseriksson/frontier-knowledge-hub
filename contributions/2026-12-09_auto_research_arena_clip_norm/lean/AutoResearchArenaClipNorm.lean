/-
  arXiv:2612.10395 — AutoResearch Arena: Evidence-Linked Benchmark Normalization
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace AutoResearchArenaClipNorm

def runningBest (bPrev vNext : Int) : Int := max bPrev vNext
def clippedNorm (span num : Int) : Int := min span (max 0 num)
def validTotalSplit (v inv : Int) : Int := v + inv

theorem running_best_nondecreasing (bPrev vNext : Int) : bPrev <= runningBest bPrev vNext :=
  Int.le_max_left bPrev vNext

theorem running_best_ge_cand (bPrev vNext : Int) : vNext <= runningBest bPrev vNext :=
  Int.le_max_right bPrev vNext

theorem clipped_norm_nonneg {span num : Int} (hs : 0 <= span) :
    0 <= clippedNorm span num := by
  unfold clippedNorm
  exact Int.le_min.mpr ⟨hs, Int.le_max_left 0 num⟩

theorem clipped_norm_le_span (span num : Int) : clippedNorm span num <= span :=
  Int.min_le_left span (max 0 num)

theorem clipped_at_poor (span : Int) (hs : 0 <= span) : clippedNorm span 0 = 0 := by
  unfold clippedNorm
  rw [Int.max_eq_left (Int.le_refl 0)]
  exact Int.min_eq_right hs

theorem clipped_at_good {span : Int} (hs : 0 <= span) : clippedNorm span span = span := by
  unfold clippedNorm
  rw [Int.max_eq_right hs]
  exact Int.min_eq_left (Int.le_refl span)

theorem valid_split_comm (v inv : Int) : validTotalSplit v inv = validTotalSplit inv v :=
  Int.add_comm v inv

theorem benchmark_task_pos {t : Int} (ht : 1 <= t) : 0 < t :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ht

theorem metric_score_shift (s1 s2 b : Int) : (s1 + b) - (s2 + b) = s1 - s2 := by
  have ha : (s1 + b) - (s2 + b) = (s1 + b) + -(s2 + b) := Int.sub_eq_add_neg
  have hb : s1 - s2 = s1 + -s2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc s1 b (-s2 + -b)]
  rw [Int.add_comm (-s2) (-b), ← Int.add_assoc b (-b) (-s2), Int.add_right_neg, Int.zero_add]

theorem normalized_gain_even (g : Int) : (-g) * (-g) = g * g := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem metric_grid_card_pos {t m : Int} (ht : 1 <= t) (hm : 1 <= m) : 0 < t * m :=
  Int.mul_pos (Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ht)
    (Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hm)

theorem trace_step_pos {k : Int} (hk : 0 <= k) : 0 < k + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hk)

theorem benchmark_weight_scale {g1 g2 w : Int} (hg : g1 <= g2) (hw : 0 <= w) :
    g1 * w <= g2 * w := Int.mul_le_mul_of_nonneg_right hg hw

theorem zero_valid_rate (m : Int) : 0 * m = 0 := Int.zero_mul m

theorem improvement_gap_nonneg {b0 bT : Int} (h : b0 <= bT) : 0 <= bT - b0 :=
  Int.sub_nonneg.mpr h

theorem baseline_cancel_zero (b : Int) : b + -b = 0 := Int.add_right_neg b

theorem trial_prod_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem evidence_count_add {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a + b := Int.add_pos ha hb

theorem good_poor_strict_gap {p g : Int} (h : p < g) : 0 < g - p := Int.sub_pos.mpr h

theorem arena_eval_chain {b1 b2 cap : Int} (h1 : b1 <= b2) (h2 : b2 <= cap) : b1 <= cap :=
  Int.le_trans h1 h2

end AutoResearchArenaClipNorm
