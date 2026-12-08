/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11400
  Xu, Lu & Nie — Dual-Distance Phase & Trend Metric Bounds
  (20 theorems, Init-only).
-/

namespace DualDistancePhaseTrend

def trendGap (t1 t2 : Int) : Int := if t2 <= t1 then t1 - t2 else t2 - t1

def phaseChordSq (x1 y1 x2 y2 : Int) : Int :=
  (x1 - x2) * (x1 - x2) + (y1 - y2) * (y1 - y2)

theorem dd_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem trendGap_nonneg (t1 t2 : Int) : 0 <= trendGap t1 t2 := by
  unfold trendGap
  split
  · next h => exact Int.sub_nonneg_of_le h
  · next hn => exact Int.sub_nonneg_of_le (Int.le_of_lt (Int.lt_of_not_ge hn))

theorem trendGap_self (t : Int) : trendGap t t = 0 := by
  unfold trendGap
  split
  · exact Int.sub_self t
  · next hn => exact absurd (Int.le_refl t) hn

theorem trendGap_symm (t1 t2 : Int) : trendGap t1 t2 = trendGap t2 t1 := by
  unfold trendGap
  split
  · next h1 =>
    split
    · next h2 => rw [Int.le_antisymm h1 h2]
    · rfl
  · next hn1 =>
    split
    · rfl
    · next hn2 => exact absurd (Int.le_of_lt (Int.lt_of_not_ge hn1)) hn2

theorem trendGap_shift (t1 t2 c : Int) : trendGap (t1 + c) (t2 + c) = trendGap t1 t2 := by
  unfold trendGap
  split
  · next h1 =>
    have h2 : t2 <= t1 := Int.le_of_add_le_add_right h1
    split
    · exact Int.add_sub_add_right t1 c t2
    · next hn => exact absurd h2 hn
  · next hn1 =>
    split
    · next h2 => exact absurd (Int.add_le_add_right h2 c) hn1
    · exact Int.add_sub_add_right t2 c t1

theorem trendGap_sub_le (t1 t2 : Int) : t1 - t2 <= trendGap t1 t2 := by
  unfold trendGap
  split
  · exact Int.le_refl (t1 - t2)
  · next hn =>
    have hlt : t1 - t2 <= 0 := Int.sub_nonpos_of_le (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hge : 0 <= t2 - t1 := Int.sub_nonneg_of_le (Int.le_of_lt (Int.lt_of_not_ge hn))
    exact Int.le_trans hlt hge

theorem trendGap_neg_sub_le (t1 t2 : Int) : t2 - t1 <= trendGap t1 t2 := by
  rw [trendGap_symm]
  exact trendGap_sub_le t2 t1

theorem trendGap_triangle (t1 t2 t3 : Int) :
    trendGap t1 t3 <= trendGap t1 t2 + trendGap t2 t3 := by
  unfold trendGap
  split
  · next h31 =>
    have h12 : t1 - t2 <= if t2 <= t1 then t1 - t2 else t2 - t1 := by
      split
      · exact Int.le_refl _
      · next hn =>
        exact Int.le_trans (Int.sub_nonpos_of_le (Int.le_of_lt (Int.lt_of_not_ge hn)))
          (Int.sub_nonneg_of_le (Int.le_of_lt (Int.lt_of_not_ge hn)))
    have h23 : t2 - t3 <= if t3 <= t2 then t2 - t3 else t3 - t2 := by
      split
      · exact Int.le_refl _
      · next hn =>
        exact Int.le_trans (Int.sub_nonpos_of_le (Int.le_of_lt (Int.lt_of_not_ge hn)))
          (Int.sub_nonneg_of_le (Int.le_of_lt (Int.lt_of_not_ge hn)))
    have hsum : t1 - t3 = (t1 - t2) + (t2 - t3) := by
      rw [@Int.sub_eq_add_neg t1 t2, @Int.sub_eq_add_neg t2 t3, @Int.sub_eq_add_neg t1 t3]
      rw [Int.add_assoc t1 (-t2) (t2 + -t3), <- Int.add_assoc (-t2) t2 (-t3), Int.add_left_neg, Int.zero_add]
    rw [hsum]
    exact Int.add_le_add h12 h23
  · next hn31 =>
    have h32 : t3 - t2 <= if t3 <= t2 then t2 - t3 else t3 - t2 := by
      split
      · next h => exact Int.le_trans (Int.sub_nonpos_of_le h) (Int.sub_nonneg_of_le h)
      · exact Int.le_refl _
    have h21 : t2 - t1 <= if t2 <= t1 then t1 - t2 else t2 - t1 := by
      split
      · next h => exact Int.le_trans (Int.sub_nonpos_of_le h) (Int.sub_nonneg_of_le h)
      · exact Int.le_refl _
    have hsum : t3 - t1 = (t2 - t1) + (t3 - t2) := by
      rw [@Int.sub_eq_add_neg t2 t1, @Int.sub_eq_add_neg t3 t2, @Int.sub_eq_add_neg t3 t1]
      rw [Int.add_comm (t2 + -t1) (t3 + -t2)]
      rw [Int.add_assoc t3 (-t2) (t2 + -t1), <- Int.add_assoc (-t2) t2 (-t1), Int.add_left_neg, Int.zero_add]
    rw [hsum]
    exact Int.add_le_add h21 h32

theorem trendGap_eq_zero_iff_eq {t1 t2 : Int} (h : trendGap t1 t2 = 0) : t1 = t2 := by
  unfold trendGap at h
  split at h
  · next hle => exact Int.le_antisymm (Int.sub_eq_zero.mp h ▸ hle) hle
  · next hn =>
    have h21 : t2 = t1 := Int.sub_eq_zero.mp h
    exact h21.symm

theorem phaseChordSq_nonneg (x1 y1 x2 y2 : Int) : 0 <= phaseChordSq x1 y1 x2 y2 :=
  Int.add_nonneg (dd_sq_nonneg (x1 - x2)) (dd_sq_nonneg (y1 - y2))

theorem phaseChordSq_self (x y : Int) : phaseChordSq x y x y = 0 := by
  unfold phaseChordSq
  rw [Int.sub_self, Int.sub_self, Int.mul_zero, Int.add_zero]

theorem phaseChordSq_symm (x1 y1 x2 y2 : Int) :
    phaseChordSq x1 y1 x2 y2 = phaseChordSq x2 y2 x1 y1 := by
  unfold phaseChordSq
  have hx : (x1 - x2) * (x1 - x2) = (x2 - x1) * (x2 - x1) := by
    rw [<- Int.neg_sub x2 x1, Int.neg_mul_neg]
  have hy : (y1 - y2) * (y1 - y2) = (y2 - y1) * (y2 - y1) := by
    rw [<- Int.neg_sub y2 y1, Int.neg_mul_neg]
  rw [hx, hy]

theorem phaseChordSq_shift (x1 y1 x2 y2 dx dy : Int) :
    phaseChordSq (x1 + dx) (y1 + dy) (x2 + dx) (y2 + dy) = phaseChordSq x1 y1 x2 y2 := by
  unfold phaseChordSq
  rw [Int.add_sub_add_right x1 dx x2, Int.add_sub_add_right y1 dy y2]

theorem phaseChordSq_ge_x (x1 y1 x2 y2 : Int) :
    (x1 - x2) * (x1 - x2) <= phaseChordSq x1 y1 x2 y2 := by
  unfold phaseChordSq
  have h := Int.add_le_add_left (dd_sq_nonneg (y1 - y2)) ((x1 - x2) * (x1 - x2))
  rw [Int.add_zero] at h
  exact h

theorem phaseChordSq_ge_y (x1 y1 x2 y2 : Int) :
    (y1 - y2) * (y1 - y2) <= phaseChordSq x1 y1 x2 y2 := by
  unfold phaseChordSq
  have h := Int.add_le_add_right (dd_sq_nonneg (x1 - x2)) ((y1 - y2) * (y1 - y2))
  rw [Int.zero_add] at h
  exact h

theorem trendGap_nonneg_left {t1 t2 : Int} (h : t2 <= t1) : trendGap t1 t2 = t1 - t2 := by
  unfold trendGap
  split
  · rfl
  · next hn => exact absurd h hn

theorem trendGap_bounded {t1 t2 span : Int} (h1 : 0 <= t1) (h1s : t1 <= span)
    (h2 : 0 <= t2) (h2s : t2 <= span) : trendGap t1 t2 <= span := by
  unfold trendGap
  split
  · exact Int.le_trans (Int.sub_le_sub_left h2 t1) (by rw [Int.sub_zero]; exact h1s)
  · exact Int.le_trans (Int.sub_le_sub_left h1 t2) (by rw [Int.sub_zero]; exact h2s)

theorem trendGap_sample : trendGap 2 7 = 5 := rfl

theorem phaseChordSq_sample : phaseChordSq 1 0 4 4 = 25 := rfl

theorem trendGap_sample_zero : trendGap 5 5 = 0 := rfl

end DualDistancePhaseTrend
