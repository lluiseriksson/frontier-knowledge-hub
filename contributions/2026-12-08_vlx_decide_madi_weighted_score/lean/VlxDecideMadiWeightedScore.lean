/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11416
  Zhao et al. — VLX-Decide Chance-Adjusted Score & MADI Metric
  (20 theorems, Init-only).
-/

namespace VlxDecideMadiWeightedScore

def clampUnit (x u : Int) : Int :=
  if x <= 0 then 0 else if u <= x then u else x

def chanceNum (a c : Int) : Int := a - c

def madi7 (s6 sGen : Int) : Int := s6 + sGen

theorem clampUnit_nonneg {x u : Int} (hu : 0 <= u) : 0 <= clampUnit x u := by
  unfold clampUnit
  split
  · exact Int.le_refl 0
  · next hn1 =>
    split
    · exact hu
    · exact Int.le_of_lt (Int.lt_of_not_ge hn1)

theorem clampUnit_le_u {x u : Int} (hu : 0 <= u) : clampUnit x u <= u := by
  unfold clampUnit
  split
  · exact hu
  · split
    · exact Int.le_refl u
    · next hn2 => exact Int.le_of_lt (Int.lt_of_not_ge hn2)

theorem clampUnit_at_zero (u : Int) : clampUnit 0 u = 0 := rfl

theorem clampUnit_at_u {u : Int} (hu : 0 <= u) : clampUnit u u = u := by
  unfold clampUnit
  split
  · next h => exact (Int.le_antisymm h hu).symm
  · split
    · rfl
    · next hn => exact absurd (Int.le_refl u) hn

theorem clampUnit_zero_of_nonpos {x u : Int} (h : x <= 0) : clampUnit x u = 0 := by
  unfold clampUnit
  split
  · rfl
  · next hn => exact absurd h hn

theorem clampUnit_eq_self {x u : Int} (h0 : 0 <= x) (hu : x <= u) : clampUnit x u = x := by
  unfold clampUnit
  split
  · next hle => exact Int.le_antisymm h0 hle
  · split
    · next hux => exact Int.le_antisymm hux hu
    · rfl

theorem clampUnit_mono {a b u : Int} (h : a <= b) (hu : 0 <= u) :
    clampUnit a u <= clampUnit b u := by
  unfold clampUnit
  split
  · next ha0 =>
    split
    · exact Int.le_refl 0
    · next hnb0 =>
      split
      · exact hu
      · exact Int.le_of_lt (Int.lt_of_not_ge hnb0)
  · next hna0 =>
    split
    · next hua =>
      split
      · next hb0 => exact absurd (Int.lt_of_lt_of_le (Int.lt_of_not_ge hna0) (Int.le_trans h hb0)) (Int.lt_irrefl 0)
      · split
        · exact Int.le_refl u
        · next hnub => exact absurd (Int.le_trans hua h) hnub
    · next hnua =>
      split
      · next hb0 => exact absurd (Int.lt_of_lt_of_le (Int.lt_of_not_ge hna0) (Int.le_trans h hb0)) (Int.lt_irrefl 0)
      · split
        · exact Int.le_of_lt (Int.lt_of_not_ge hnua)
        · exact h

theorem clampUnit_idem {x u : Int} (hu : 0 <= u) :
    clampUnit (clampUnit x u) u = clampUnit x u :=
  clampUnit_eq_self (clampUnit_nonneg hu) (clampUnit_le_u hu)

theorem chanceNum_below_nonpos {a c : Int} (h : a <= c) : chanceNum a c <= 0 :=
  Int.sub_nonpos_of_le h

theorem chanceNum_exact (c one : Int) : chanceNum one c = one - c := rfl

theorem chanceNum_clamped_zero {a c u : Int} (h : a <= c) :
    clampUnit (chanceNum a c) u = 0 :=
  clampUnit_zero_of_nonpos (chanceNum_below_nonpos h)

theorem chanceNum_mono_a {a1 a2 c : Int} (h : a1 <= a2) :
    chanceNum a1 c <= chanceNum a2 c :=
  Int.sub_le_sub_right h c

theorem madi7_nonneg {s6 sGen : Int} (h1 : 0 <= s6) (h2 : 0 <= sGen) :
    0 <= madi7 s6 sGen := Int.add_nonneg h1 h2

theorem madi7_le_seven {s6 sGen u : Int} (h1 : s6 <= 6 * u) (h2 : sGen <= u) :
    madi7 s6 sGen <= 7 * u := by
  unfold madi7
  have ha := Int.add_le_add h1 h2
  have h7 : (6 : Int) * u + u = 7 * u := by
    have hs : (7 : Int) = 6 + 1 := rfl
    rw [hs, Int.add_mul 6 1 u, Int.one_mul]
  rw [h7] at ha
  exact ha

theorem madi7_mono_6 {a b sGen : Int} (h : a <= b) : madi7 a sGen <= madi7 b sGen :=
  Int.add_le_add_right h sGen

theorem madi7_mono_gen {s6 a b : Int} (h : a <= b) : madi7 s6 a <= madi7 s6 b :=
  Int.add_le_add_left h s6

theorem madi7_uniform (u : Int) : madi7 (6 * u) u = 7 * u := by
  unfold madi7
  have hs : (7 : Int) = 6 + 1 := rfl
  rw [hs, Int.add_mul 6 1 u, Int.one_mul]

theorem clampUnit_sample_mid : clampUnit 3 4 = 3 := rfl

theorem chanceNum_sample : chanceNum 5 2 = 3 := rfl

theorem madi7_sample : madi7 480 75 = 555 := rfl

end VlxDecideMadiWeightedScore
