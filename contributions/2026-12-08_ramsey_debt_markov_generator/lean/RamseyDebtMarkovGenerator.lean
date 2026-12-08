/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11165
  Li, Wu & Zhu — Continuous-Time Markov Generator Row Conservation & Public Debt Drift
  (20 theorems, Init-only).
-/

namespace RamseyDebtMarkovGenerator

def diagRate (q12 q13 : Int) : Int := -(q12 + q13)

def rowSum3 (q11 q12 q13 : Int) : Int := q11 + q12 + q13

def debtDrift (r b netInc cons : Int) : Int := r * b + netInc - cons

theorem rowSum3_gen_zero (q12 q13 : Int) : rowSum3 (diagRate q12 q13) q12 q13 = 0 := by
  unfold rowSum3 diagRate
  rw [Int.add_assoc (-(q12 + q13)) q12 q13, Int.add_left_neg]

theorem diagRate_nonpos {q12 q13 : Int} (h1 : 0 <= q12) (h2 : 0 <= q13) :
    diagRate q12 q13 <= 0 := by
  unfold diagRate
  exact Int.neg_nonpos_of_nonneg (Int.add_nonneg h1 h2)

theorem diagRate_add (a1 a2 b1 b2 : Int) :
    diagRate (a1 + a2) (b1 + b2) = diagRate a1 b1 + diagRate a2 b2 := by
  unfold diagRate
  rw [@Int.neg_add (a1 + a2) (b1 + b2), @Int.neg_add a1 a2, @Int.neg_add b1 b2]
  rw [@Int.neg_add a1 b1, @Int.neg_add a2 b2]
  rw [Int.add_assoc (-a1) (-a2) (-b1 + -b2)]
  rw [Int.add_comm (-a2) (-b1 + -b2), Int.add_assoc (-b1) (-b2) (-a2)]
  rw [<- Int.add_assoc (-a1) (-b1) (-b2 + -a2), Int.add_comm (-b2) (-a2)]

theorem diagRate_scale (k q12 q13 : Int) :
    diagRate (k * q12) (k * q13) = k * diagRate q12 q13 := by
  unfold diagRate
  rw [<- Int.mul_add k q12 q13, Int.mul_neg k (q12 + q13)]

theorem diagRate_comm (q12 q13 : Int) : diagRate q12 q13 = diagRate q13 q12 := by
  unfold diagRate
  rw [Int.add_comm q12 q13]

theorem diagRate_zero : diagRate 0 0 = 0 := rfl

theorem diagRate_anti1 {a1 a2 b : Int} (h : a1 <= a2) : diagRate a2 b <= diagRate a1 b := by
  unfold diagRate
  exact Int.neg_le_neg (Int.add_le_add_right h b)

theorem diagRate_anti2 {a b1 b2 : Int} (h : b1 <= b2) : diagRate a b2 <= diagRate a b1 := by
  unfold diagRate
  exact Int.neg_le_neg (Int.add_le_add_left h a)

theorem debtDrift_balanced (b cons : Int) : debtDrift 0 b cons cons = 0 := by
  unfold debtDrift
  rw [Int.zero_mul b, Int.zero_add, Int.sub_self]

theorem debtDrift_zero_r (b netInc cons : Int) : debtDrift 0 b netInc cons = netInc - cons := by
  unfold debtDrift
  rw [Int.zero_mul b, Int.zero_add]

theorem debtDrift_zero_b (r netInc cons : Int) : debtDrift r 0 netInc cons = netInc - cons := by
  unfold debtDrift
  rw [Int.mul_zero r, Int.zero_add]

theorem debtDrift_mono_r {r1 r2 b netInc cons : Int} (hb : 0 <= b) (hr : r1 <= r2) :
    debtDrift r1 b netInc cons <= debtDrift r2 b netInc cons := by
  unfold debtDrift
  exact Int.sub_le_sub_right (Int.add_le_add_right (Int.mul_le_mul_of_nonneg_right hr hb) netInc) cons

theorem debtDrift_mono_b {r b1 b2 netInc cons : Int} (hr : 0 <= r) (hb : b1 <= b2) :
    debtDrift r b1 netInc cons <= debtDrift r b2 netInc cons := by
  unfold debtDrift
  exact Int.sub_le_sub_right (Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hb hr) netInc) cons

theorem debtDrift_mono_inc {r b n1 n2 cons : Int} (hn : n1 <= n2) :
    debtDrift r b n1 cons <= debtDrift r b n2 cons := by
  unfold debtDrift
  exact Int.sub_le_sub_right (Int.add_le_add_left hn (r * b)) cons

theorem debtDrift_anti_cons {r b netInc c1 c2 : Int} (hc : c1 <= c2) :
    debtDrift r b netInc c2 <= debtDrift r b netInc c1 := by
  unfold debtDrift
  exact Int.sub_le_sub_left hc (r * b + netInc)

theorem debtDrift_shift_budget (r b netInc cons c : Int) :
    debtDrift r b (netInc + c) (cons + c) = debtDrift r b netInc cons := by
  unfold debtDrift
  rw [<- Int.add_assoc (r * b) netInc c, Int.add_sub_add_right]

theorem debtDrift_scale (k r b netInc cons : Int) :
    debtDrift r (k * b) (k * netInc) (k * cons) = k * debtDrift r b netInc cons := by
  unfold debtDrift
  rw [<- Int.mul_assoc r k b, Int.mul_comm r k, Int.mul_assoc k r b]
  rw [<- Int.mul_add k (r * b) netInc, <- Int.mul_sub k (r * b + netInc) cons]

theorem diagRate_sample : diagRate 3 4 = -7 := by decide

theorem debtDrift_sample : debtDrift 2 10 15 12 = 23 := rfl

theorem rowSum3_sample : rowSum3 (-7) 3 4 = 0 := rfl

end RamseyDebtMarkovGenerator
