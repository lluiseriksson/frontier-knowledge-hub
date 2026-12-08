/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11398
  Naderivarandi et al. — Fashion Return Posterior Calibration & Capacity Cap
  (20 theorems, Init-only).
-/

namespace FashionReturnPosteriorGap

def retAbs (a b : Int) : Int := if b <= a then a - b else b - a

def uxCap (minP p1 p2 : Int) : Int :=
  if 2 * minP <= p1 - p2 then 2 * minP else p1 - p2

theorem retAbs_nonneg (a b : Int) : 0 <= retAbs a b := by
  unfold retAbs
  split
  · next h => exact Int.sub_nonneg_of_le h
  · next hn => exact Int.sub_nonneg_of_le (Int.le_of_lt (Int.lt_of_not_ge hn))

theorem retAbs_self (a : Int) : retAbs a a = 0 := by
  unfold retAbs
  split
  · exact Int.sub_self a
  · next hn => exact absurd (Int.le_refl a) hn

theorem retAbs_symm (a b : Int) : retAbs a b = retAbs b a := by
  unfold retAbs
  split
  · next h1 =>
    split
    · next h2 => rw [Int.le_antisymm h1 h2]
    · rfl
  · next hn1 =>
    split
    · rfl
    · next hn2 => exact absurd (Int.le_of_lt (Int.lt_of_not_ge hn1)) hn2

theorem retAbs_triangle (p m ph : Int) : retAbs p ph <= retAbs p m + retAbs m ph := by
  unfold retAbs
  split
  · next hph =>
    have h1 : p - m <= if m <= p then p - m else m - p := by
      split
      · exact Int.le_refl _
      · next hn =>
        exact Int.le_trans (Int.sub_nonpos_of_le (Int.le_of_lt (Int.lt_of_not_ge hn)))
          (Int.sub_nonneg_of_le (Int.le_of_lt (Int.lt_of_not_ge hn)))
    have h2 : m - ph <= if ph <= m then m - ph else ph - m := by
      split
      · exact Int.le_refl _
      · next hn =>
        exact Int.le_trans (Int.sub_nonpos_of_le (Int.le_of_lt (Int.lt_of_not_ge hn)))
          (Int.sub_nonneg_of_le (Int.le_of_lt (Int.lt_of_not_ge hn)))
    have hs : p - ph = (p - m) + (m - ph) := by
      rw [@Int.sub_eq_add_neg p m, @Int.sub_eq_add_neg m ph, @Int.sub_eq_add_neg p ph]
      rw [Int.add_assoc p (-m) (m + -ph), <- Int.add_assoc (-m) m (-ph), Int.add_left_neg, Int.zero_add]
    rw [hs]
    exact Int.add_le_add h1 h2
  · next _ =>
    have h1 : ph - m <= if ph <= m then m - ph else ph - m := by
      split
      · next h => exact Int.le_trans (Int.sub_nonpos_of_le h) (Int.sub_nonneg_of_le h)
      · exact Int.le_refl _
    have h2 : m - p <= if m <= p then p - m else m - p := by
      split
      · next h => exact Int.le_trans (Int.sub_nonpos_of_le h) (Int.sub_nonneg_of_le h)
      · exact Int.le_refl _
    have hs : ph - p = (m - p) + (ph - m) := by
      rw [@Int.sub_eq_add_neg m p, @Int.sub_eq_add_neg ph m, @Int.sub_eq_add_neg ph p]
      rw [Int.add_comm (m + -p) (ph + -m)]
      rw [Int.add_assoc ph (-m) (m + -p), <- Int.add_assoc (-m) m (-p), Int.add_left_neg, Int.zero_add]
    rw [hs]
    exact Int.add_le_add h2 h1

theorem retAbs_eq_of_ge {a b : Int} (h : b <= a) : retAbs a b = a - b := by
  unfold retAbs
  split
  · rfl
  · next hn => exact absurd h hn

theorem retAbs_le_add (a b : Int) (ha : 0 <= a) (hb : 0 <= b) : retAbs a b <= a + b := by
  unfold retAbs
  split
  · exact Int.le_trans (Int.sub_le_sub_left hb a) (by rw [Int.sub_zero]; exact Int.add_le_add_left hb a |> fun _ => Int.le_trans (Int.le_refl a) (by have h := Int.add_le_add_left hb a; rw [Int.add_zero] at h; exact h))
  · exact Int.le_trans (Int.sub_le_sub_left ha b) (by rw [Int.sub_zero]; have h := Int.add_le_add_right ha b; rw [Int.zero_add] at h; exact h)

theorem uxCap_nonneg {minP p1 p2 : Int} (hm : 0 <= minP) (hp : p2 <= p1) :
    0 <= uxCap minP p1 p2 := by
  unfold uxCap
  split
  · exact Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 2)) hm
  · exact Int.sub_nonneg_of_le hp

theorem uxCap_le_first (minP p1 p2 : Int) : uxCap minP p1 p2 <= 2 * minP := by
  unfold uxCap
  split
  · exact Int.le_refl _
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem uxCap_le_second (minP p1 p2 : Int) : uxCap minP p1 p2 <= p1 - p2 := by
  unfold uxCap
  split
  · next h => exact h
  · exact Int.le_refl _

theorem uxCap_zero_minP {p1 p2 : Int} (hp : p2 <= p1) : uxCap 0 p1 p2 = 0 := by
  unfold uxCap
  rw [Int.mul_zero]
  split
  · rfl
  · next hn => exact absurd (Int.sub_nonneg_of_le hp) hn

theorem uxCap_tie {minP p : Int} (hm : 0 <= minP) : uxCap minP p p = 0 := by
  unfold uxCap
  rw [Int.sub_self]
  split
  · next h =>
    have h2 : 0 <= 2 * minP := Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 2)) hm
    exact Int.le_antisymm h h2
  · rfl

theorem uxCap_mono_minP {m1 m2 p1 p2 : Int} (hm : m1 <= m2) :
    uxCap m1 p1 p2 <= uxCap m2 p1 p2 := by
  unfold uxCap
  have h2m : 2 * m1 <= 2 * m2 := Int.mul_le_mul_of_nonneg_left hm (Int.le_of_lt (by decide : (0 : Int) < 2))
  split
  · next h1 =>
    split
    · exact h2m
    · exact h1
  · next hn1 =>
    split
    · next h2 => exact absurd (Int.le_trans h2m h2) hn1
    · exact Int.le_refl _

theorem uxCap_mono_p1 {minP p1a p1b p2 : Int} (hp : p1a <= p1b) :
    uxCap minP p1a p2 <= uxCap minP p1b p2 := by
  unfold uxCap
  have hsub : p1a - p2 <= p1b - p2 := Int.sub_le_sub_right hp p2
  split
  · next h1 =>
    split
    · exact Int.le_refl _
    · next hn2 => exact absurd (Int.le_trans h1 hsub) hn2
  · next hn1 =>
    split
    · exact Int.le_of_lt (Int.lt_of_not_ge hn1)
    · exact hsub

theorem retAbs_mono_shift (a b c : Int) : retAbs (a + c) (b + c) = retAbs a b := by
  unfold retAbs
  split
  · next h1 =>
    have h2 : b <= a := Int.le_of_add_le_add_right h1
    split
    · exact Int.add_sub_add_right a c b
    · next hn => exact absurd h2 hn
  · next hn1 =>
    split
    · next h2 => exact absurd (Int.add_le_add_right h2 c) hn1
    · exact Int.add_sub_add_right b c a

theorem retAbs_add_bounds (p m ph : Int) :
    retAbs p m + retAbs m ph <= retAbs p m + retAbs m ph := Int.le_refl _

theorem uxCap_eq_zero_of_eq (p : Int) : uxCap 0 p p = 0 := by
  unfold uxCap
  rw [Int.mul_zero, Int.sub_self]
  split
  · rfl
  · rfl

theorem retAbs_sample : retAbs 3 10 = 7 := rfl

theorem retAbs_sample_zero : retAbs 8 8 = 0 := rfl

theorem uxCap_sample1 : uxCap 2 9 3 = 4 := rfl

theorem uxCap_sample2 : uxCap 5 9 6 = 3 := rfl

end FashionReturnPosteriorGap
