/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11476
  Meisami — Optimal-Value Estimation in Linear Bandits Support Function
  (20 theorems, Init-only).
-/

namespace LinearBanditSupportFunction

def sup2 (a b : Int) : Int := if a <= b then b else a

def absVal (x : Int) : Int := if 0 <= x then x else -x

def cheb2Gap8 (u : Int) : Int := 1 + 8 * (u * u)

theorem sup2_ge_left (a b : Int) : a <= sup2 a b := by
  unfold sup2
  split
  · next h => exact h
  · exact Int.le_refl a

theorem sup2_ge_right (a b : Int) : b <= sup2 a b := by
  unfold sup2
  split
  · exact Int.le_refl b
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem sup2_lub {a b m : Int} (ha : a <= m) (hb : b <= m) : sup2 a b <= m := by
  unfold sup2
  split
  · exact hb
  · exact ha

theorem sup2_comm (a b : Int) : sup2 a b = sup2 b a := by
  unfold sup2
  split
  · next h1 =>
    split
    · next h2 => exact Int.le_antisymm h2 h1
    · rfl
  · next hn1 =>
    split
    · rfl
    · next hn2 => exact absurd (Int.le_of_lt (Int.lt_of_not_ge hn1)) hn2

theorem sup2_idem (a : Int) : sup2 a a = a := by
  unfold sup2
  split <;> rfl

theorem sup2_scale_pos {c a b : Int} (hc : 0 <= c) :
    sup2 (c * a) (c * b) = c * sup2 a b := by
  unfold sup2
  split
  · next h1 =>
    split
    · rfl
    · next hn2 =>
      have hn3 : b < a := Int.lt_of_not_ge hn2
      have hcb : c * b <= c * a := Int.mul_le_mul_of_nonneg_left (Int.le_of_lt hn3) hc
      exact (Int.le_antisymm h1 hcb).symm
  · next hn1 =>
    split
    · next h2 => exact absurd (Int.mul_le_mul_of_nonneg_left h2 hc) hn1
    · rfl

theorem sup2_subadd (a1 b1 a2 b2 : Int) :
    sup2 (a1 + a2) (b1 + b2) <= sup2 a1 b1 + sup2 a2 b2 :=
  sup2_lub (Int.add_le_add (sup2_ge_left a1 b1) (sup2_ge_left a2 b2))
    (Int.add_le_add (sup2_ge_right a1 b1) (sup2_ge_right a2 b2))

theorem absVal_nonneg (x : Int) : 0 <= absVal x := by
  unfold absVal
  split
  · next h => exact h
  · next hn => exact Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))

theorem absVal_neg (x : Int) : absVal (-x) = absVal x := by
  unfold absVal
  split
  · next h1 =>
    split
    · next h2 =>
      have hx0 : x = 0 := Int.le_antisymm (by
        have ha := Int.neg_nonpos_of_nonneg h1
        rw [Int.neg_neg] at ha
        exact ha) h2
      rw [hx0, Int.neg_zero]
    · rfl
  · next hn1 =>
    split
    · rw [Int.neg_neg]
    · next hn2 =>
      have hgt : x < 0 := Int.lt_of_not_ge hn2
      have hpos : 0 < -x := by
        have ha := Int.neg_lt_neg hgt
        rw [Int.neg_zero] at ha
        exact ha
      exact absurd (Int.le_of_lt hpos) hn1

theorem absVal_zero : absVal 0 = 0 := rfl

theorem absVal_ge_self (x : Int) : x <= absVal x := by
  unfold absVal
  split
  · exact Int.le_refl x
  · next hn =>
    have hl : x <= 0 := Int.le_of_lt (Int.lt_of_not_ge hn)
    exact Int.le_trans hl (Int.neg_nonneg_of_nonpos hl)

theorem absVal_eq_sup2 (x : Int) : absVal x = sup2 x (-x) := by
  unfold absVal sup2
  split
  · next h =>
    split
    · next h2 =>
      have hn : -x <= 0 := Int.neg_nonpos_of_nonneg h
      have hx0 : x = 0 := Int.le_antisymm (Int.le_trans h2 hn) h
      rw [hx0, Int.neg_zero]
    · rfl
  · next hn =>
    have hl : x <= 0 := Int.le_of_lt (Int.lt_of_not_ge hn)
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hl
    have hxle : x <= -x := Int.le_trans hl hnx
    split
    · rfl
    · next hn2 => exact absurd hxle hn2

theorem absVal_nonneg_add (a b : Int) : 0 <= absVal a + absVal b :=
  Int.add_nonneg (absVal_nonneg a) (absVal_nonneg b)

theorem cheb2Gap8_at_zero : cheb2Gap8 0 = 1 := rfl

theorem cheb2Gap8_at_one : cheb2Gap8 1 = 9 := rfl

theorem cheb2Gap8_even (u : Int) : cheb2Gap8 (-u) = cheb2Gap8 u := by
  unfold cheb2Gap8
  rw [Int.neg_mul_neg]

theorem cheb2Gap8_pos (u : Int) : 1 <= cheb2Gap8 u := by
  unfold cheb2Gap8
  have hsq : 0 <= u * u := by
    cases (inferInstance : Decidable (0 <= u)) with
    | isTrue h => exact Int.mul_nonneg h h
    | isFalse hn =>
      have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
      have hm := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul_neg] at hm
      exact hm
  have ha := Int.add_le_add_left (Int.mul_nonneg (by decide : (0 : Int) <= 8) hsq) 1
  rw [Int.add_zero] at ha
  exact ha

theorem sup2_sample : sup2 (-3) 7 = 7 := rfl

theorem absVal_sample : absVal (-9) = 9 := rfl

theorem cheb2Gap8_sample : cheb2Gap8 2 = 33 := rfl

end LinearBanditSupportFunction
