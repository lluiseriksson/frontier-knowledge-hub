/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11680
  Wagg et al. — Gaia BH15 Piecewise-Linear Alpha-Metallicity Separator
  (20 theorems, Init-only).
-/

namespace GaiaBh15MetallicitySeparator

def sepExact (mh : Int) : Int :=
  if mh <= -300 then 150000
  else if 120 <= mh then 50000
  else 150000 - 238 * (mh + 300)

theorem sepExact_left {mh : Int} (h : mh <= -300) : sepExact mh = 150000 := by
  unfold sepExact
  split
  · rfl
  · next hn => exact absurd h hn

theorem sepExact_right {mh : Int} (h : 120 <= mh) : sepExact mh = 50000 := by
  unfold sepExact
  split
  · next hl => exact absurd (Int.le_trans h hl) (by decide)
  · rfl

theorem sepExact_mid {mh : Int} (h1 : -299 <= mh) (h2 : mh <= 119) :
    sepExact mh = 150000 - 238 * (mh + 300) := by
  unfold sepExact
  split
  · next hle => exact absurd (Int.le_trans h1 hle) (by decide)
  · next _ =>
    split
    · next hge => exact absurd (Int.le_trans hge h2) (by decide)
    · rfl

theorem sepExact_ge_floor (mh : Int) : 50000 <= sepExact mh := by
  unfold sepExact
  split
  · decide
  · next _ =>
    split
    · decide
    · next hlt =>
      have hm : mh <= 119 := Int.le_sub_one_of_lt (Int.lt_of_not_ge hlt)
      have h1 : mh + 300 <= 419 := Int.add_le_add_right hm 300
      have h2 : 238 * (mh + 300) <= 238 * 419 := Int.mul_le_mul_of_nonneg_left h1 (by decide)
      have h3 : 150000 - 238 * 419 <= 150000 - 238 * (mh + 300) := Int.sub_le_sub_left h2 150000
      exact Int.le_trans (by decide : (50000 : Int) <= 150000 - 238 * 419) h3

theorem sepExact_le_ceil (mh : Int) : sepExact mh <= 150000 := by
  unfold sepExact
  split
  · decide
  · next hgt =>
    have h1 : -300 <= mh := Int.le_of_lt (Int.lt_of_not_ge hgt)
    have h2 : 0 <= mh + 300 := by
      have ht := Int.add_le_add_right h1 300
      rw [Int.add_left_neg] at ht
      exact ht
    have h3 : 0 <= 238 * (mh + 300) := Int.mul_nonneg (by decide) h2
    split
    · decide
    · rw [@Int.sub_eq_add_neg 150000 _]
      have h4 := Int.add_le_add_left (Int.neg_nonpos_of_nonneg h3) 150000
      rw [Int.add_zero] at h4
      exact h4

theorem sepExact_anti {m1 m2 : Int} (h : m1 <= m2) : sepExact m2 <= sepExact m1 := by
  unfold sepExact
  split
  · next h2 =>
    have h1 : m1 <= -300 := Int.le_trans h h2
    split
    · exact Int.le_refl 150000
    · next hn1 => exact absurd h1 hn1
  · next hn2 =>
    have h2lo : -300 <= m2 := Int.le_of_lt (Int.lt_of_not_ge hn2)
    split
    · next _ =>
      have hlo : (50000 : Int) <= sepExact m1 := sepExact_ge_floor m1
      unfold sepExact at hlo
      exact hlo
    · next hn2r =>
      have h2hi : m2 <= 119 := Int.le_sub_one_of_lt (Int.lt_of_not_ge hn2r)
      split
      · next _ =>
        have h1s : 0 <= m2 + 300 := by
          have ht := Int.add_le_add_right h2lo 300
          rw [Int.add_left_neg] at ht
          exact ht
        have h3 : 0 <= 238 * (m2 + 300) := Int.mul_nonneg (by decide) h1s
        rw [@Int.sub_eq_add_neg 150000 _]
        have h4 := Int.add_le_add_left (Int.neg_nonpos_of_nonneg h3) 150000
        rw [Int.add_zero] at h4
        exact h4
      · next hn1 =>
        split
        · next h1r => exact absurd (Int.le_trans h1r h) hn2r
        · exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left (Int.add_le_add_right h 300) (by decide)) 150000

theorem sepExact_at_left_knot : sepExact (-300) = 150000 := rfl

theorem sepExact_at_right_knot : sepExact 120 = 50000 := rfl

theorem sepExact_at_zero : sepExact 0 = 78600 := rfl

theorem sepExact_at_119 : sepExact 119 = 50278 := rfl

theorem sepExact_at_m500 : sepExact (-500) = 150000 := rfl

theorem sepExact_at_300 : sepExact 300 = 50000 := rfl

theorem sepExact_drop_at_knots : sepExact 120 < sepExact (-300) := by decide

theorem sepExact_gap_pos (mh : Int) : 0 <= 150000 - sepExact mh :=
  Int.sub_nonneg_of_le (sepExact_le_ceil mh)

theorem sepExact_margin_pos (mh : Int) : 0 <= sepExact mh - 50000 :=
  Int.sub_nonneg_of_le (sepExact_ge_floor mh)

theorem sepExact_mid_strict {m1 m2 : Int} (h1 : -299 <= m1) (h2 : m2 <= 119) (hlt : m1 < m2) :
    sepExact m2 < sepExact m1 := by
  have hm1 : m1 <= 119 := Int.le_trans (Int.le_of_lt hlt) h2
  have hm2 : -299 <= m2 := Int.le_trans h1 (Int.le_of_lt hlt)
  rw [sepExact_mid hm2 h2, sepExact_mid h1 hm1]
  exact Int.sub_lt_sub_left (Int.mul_lt_mul_of_pos_left (Int.add_lt_add_right hlt 300) (by decide)) 150000

theorem sepExact_pos (mh : Int) : 0 < sepExact mh :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 50000) (sepExact_ge_floor mh)

theorem sepExact_nonneg (mh : Int) : 0 <= sepExact mh :=
  Int.le_of_lt (sepExact_pos mh)

theorem sepExact_span : 150000 - 50000 = 100000 := rfl

theorem sepExact_slope_unit : (238 : Int) * 1 = 238 := rfl

end GaiaBh15MetallicitySeparator
