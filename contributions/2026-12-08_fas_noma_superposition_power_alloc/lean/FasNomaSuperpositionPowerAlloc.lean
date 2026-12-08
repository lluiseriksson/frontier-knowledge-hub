/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11245
  Adam, Aldababsa & Yahya — FAS-NOMA Power Allocation & Port Spacing Geometry
  (20 theorems, Init-only).
-/

namespace FasNomaSuperpositionPowerAlloc

def txSum (a1 a2 a3 pTot : Int) : Int := a1 * pTot + a2 * pTot + a3 * pTot

def sicRem (pTot pWeak : Int) : Int := pTot - pWeak

def portDistSq (x1 y1 x2 y2 : Int) : Int := (x1 - x2) * (x1 - x2) + (y1 - y2) * (y1 - y2)

theorem fas_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem txSum_factor (a1 a2 a3 pTot : Int) :
    txSum a1 a2 a3 pTot = (a1 + a2 + a3) * pTot := by
  unfold txSum
  rw [<- Int.add_mul a1 a2 pTot, <- Int.add_mul (a1 + a2) a3 pTot]

theorem txSum_unit_budget {a1 a2 a3 : Int} (h : a1 + a2 + a3 = 1) (pTot : Int) :
    txSum a1 a2 a3 pTot = pTot := by
  rw [txSum_factor, h, Int.one_mul]

theorem txSum_zero_power (a1 a2 a3 : Int) : txSum a1 a2 a3 0 = 0 := by
  rw [txSum_factor, Int.mul_zero]

theorem txSum_nonneg {a1 a2 a3 pTot : Int}
    (h1 : 0 <= a1) (h2 : 0 <= a2) (h3 : 0 <= a3) (hp : 0 <= pTot) :
    0 <= txSum a1 a2 a3 pTot := by
  rw [txSum_factor]
  exact Int.mul_nonneg (Int.add_nonneg (Int.add_nonneg h1 h2) h3) hp

theorem txSum_mono_power {a1 a2 a3 p1 p2 : Int}
    (ha : 0 <= a1 + a2 + a3) (hp : p1 <= p2) :
    txSum a1 a2 a3 p1 <= txSum a1 a2 a3 p2 := by
  rw [txSum_factor, txSum_factor]
  exact Int.mul_le_mul_of_nonneg_left hp ha

theorem sicRem_nonneg {pTot pWeak : Int} (h : pWeak <= pTot) : 0 <= sicRem pTot pWeak :=
  Int.sub_nonneg_of_le h

theorem sicRem_le_total {pTot pWeak : Int} (h : 0 <= pWeak) : sicRem pTot pWeak <= pTot :=
  Int.sub_le_self pTot h

theorem sicRem_conserved (pTot pWeak : Int) : sicRem pTot pWeak + pWeak = pTot :=
  Int.sub_add_cancel pTot pWeak

theorem sicRem_anti_weak {pTot w1 w2 : Int} (h : w1 <= w2) : sicRem pTot w2 <= sicRem pTot w1 :=
  Int.sub_le_sub_left h pTot

theorem sicRem_mono_total {p1 p2 pWeak : Int} (h : p1 <= p2) : sicRem p1 pWeak <= sicRem p2 pWeak :=
  Int.sub_le_sub_right h pWeak

theorem portDistSq_nonneg (x1 y1 x2 y2 : Int) : 0 <= portDistSq x1 y1 x2 y2 :=
  Int.add_nonneg (fas_sq_nonneg (x1 - x2)) (fas_sq_nonneg (y1 - y2))

theorem portDistSq_self (x y : Int) : portDistSq x y x y = 0 := by
  unfold portDistSq
  rw [Int.sub_self, Int.sub_self, Int.mul_zero, Int.add_zero]

theorem portDistSq_symm (x1 y1 x2 y2 : Int) :
    portDistSq x1 y1 x2 y2 = portDistSq x2 y2 x1 y1 := by
  unfold portDistSq
  rw [<- Int.neg_sub x2 x1, <- Int.neg_sub y2 y1, Int.neg_mul_neg, Int.neg_mul_neg]

theorem portDistSq_shift (x1 y1 x2 y2 dx dy : Int) :
    portDistSq (x1 + dx) (y1 + dy) (x2 + dx) (y2 + dy) = portDistSq x1 y1 x2 y2 := by
  unfold portDistSq
  rw [Int.add_sub_add_right x1 dx x2, Int.add_sub_add_right y1 dy y2]

theorem portDistSq_linear_1d (x1 x2 y : Int) :
    portDistSq x1 y x2 y = (x1 - x2) * (x1 - x2) := by
  unfold portDistSq
  rw [Int.sub_self, Int.mul_zero, Int.add_zero]

theorem txSum_add_alloc (a1 a2 a3 p1 p2 : Int) :
    txSum a1 a2 a3 (p1 + p2) = txSum a1 a2 a3 p1 + txSum a1 a2 a3 p2 := by
  rw [txSum_factor, txSum_factor, txSum_factor, Int.mul_add]

theorem txSum_sample : txSum 5 3 2 20 = 200 := rfl

theorem sicRem_sample : sicRem 20 10 = 10 := rfl

theorem portDistSq_sample : portDistSq 1 2 4 6 = 25 := rfl

end FasNomaSuperpositionPowerAlloc
