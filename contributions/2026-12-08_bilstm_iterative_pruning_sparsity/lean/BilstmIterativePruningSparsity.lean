/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11281
  Chaudhary et al. — BiLSTM Parameter Counts & Pruning Density Recurrence
  (20 theorems, Init-only).
-/

namespace BilstmIterativePruningSparsity

def bilstmParams (vocab : Int) : Int := 64 * vocab + (66560 + 99328) + 8321

def qClamp127 (x : Int) : Int := if x <= -127 then -127 else if 127 <= x then 127 else x

def densRem (scale sPrev sCurr : Int) : Int := (scale - sPrev) - (sCurr - sPrev)

theorem bilstmParams_exact (v : Int) : bilstmParams v = 64 * v + 174209 := by
  unfold bilstmParams
  rw [Int.add_assoc (64 * v) (66560 + 99328) 8321]
  rfl

theorem bilstmParams_empty_vocab : bilstmParams 0 = 174209 := rfl

theorem bilstmParams_mono {v1 v2 : Int} (h : v1 <= v2) :
    bilstmParams v1 <= bilstmParams v2 :=
  Int.add_le_add_right
    (Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left h (Int.le_of_lt (by decide : (0 : Int) < 64))) _)
    _

theorem bilstmParams_pos {v : Int} (h : 0 <= v) : 0 < bilstmParams v := by
  rw [bilstmParams_exact]
  exact Int.add_pos_of_nonneg_of_pos
    (Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 64)) h)
    (by decide : (0 : Int) < 174209)

theorem bilstmParams_add_vocab (v1 v2 : Int) :
    bilstmParams (v1 + v2) = bilstmParams v1 + 64 * v2 := by
  rw [bilstmParams_exact, bilstmParams_exact, Int.mul_add 64 v1 v2]
  rw [Int.add_assoc (64 * v1) (64 * v2) 174209, Int.add_comm (64 * v2) 174209]
  rw [<- Int.add_assoc (64 * v1) 174209 (64 * v2)]

theorem densRem_eq_complement (scale sPrev sCurr : Int) :
    densRem scale sPrev sCurr = scale - sCurr := by
  unfold densRem
  rw [@Int.sub_eq_add_neg (scale - sPrev) (sCurr - sPrev), @Int.neg_sub sCurr sPrev]
  rw [@Int.sub_eq_add_neg scale sPrev, @Int.sub_eq_add_neg sPrev sCurr]
  rw [Int.add_assoc scale (-sPrev) (sPrev + -sCurr), <- Int.add_assoc (-sPrev) sPrev (-sCurr)]
  rw [Int.add_left_neg, Int.zero_add, <- @Int.sub_eq_add_neg scale sCurr]

theorem densRem_nonneg {scale sPrev sCurr : Int} (h : sCurr <= scale) :
    0 <= densRem scale sPrev sCurr := by
  rw [densRem_eq_complement]
  exact Int.sub_nonneg_of_le h

theorem densRem_le_prev {scale sPrev sCurr : Int} (h : sPrev <= sCurr) :
    densRem scale sPrev sCurr <= scale - sPrev := by
  rw [densRem_eq_complement]
  exact Int.sub_le_sub_left h scale

theorem densRem_noop (scale s : Int) : densRem scale s s = scale - s := by
  unfold densRem
  rw [Int.sub_self, Int.sub_zero]

theorem densRem_full (scale sPrev : Int) : densRem scale sPrev scale = 0 := by
  rw [densRem_eq_complement, Int.sub_self]

theorem qClamp127_lower (x : Int) : -127 <= qClamp127 x := by
  unfold qClamp127
  split
  · exact Int.le_refl (-127)
  · next hnx =>
    split
    · decide
    · exact Int.le_of_lt (Int.lt_of_not_ge hnx)

theorem qClamp127_upper (x : Int) : qClamp127 x <= 127 := by
  unfold qClamp127
  split
  · decide
  · split
    · exact Int.le_refl 127
    · next hnu => exact Int.le_of_lt (Int.lt_of_not_ge hnu)

theorem qClamp127_self {x : Int} (hlo : -127 <= x) (hhi : x <= 127) : qClamp127 x = x := by
  unfold qClamp127
  split
  · next h => exact Int.le_antisymm hlo h
  · split
    · next h => exact Int.le_antisymm h hhi
    · rfl

theorem qClamp127_idem (x : Int) : qClamp127 (qClamp127 x) = qClamp127 x :=
  qClamp127_self (qClamp127_lower x) (qClamp127_upper x)

theorem qClamp127_zero : qClamp127 0 = 0 := rfl

theorem maskSquare_idem (b : Int) (h : b = 0 \/ b = 1) : b * b = b := by
  cases h with
  | inl z => rw [z]; rfl
  | inr o => rw [o]; rfl

theorem bilstmParams_sample : bilstmParams 100 = 180609 := rfl

theorem qClamp127_sample_hi : qClamp127 250 = 127 := rfl

theorem qClamp127_sample_lo : qClamp127 (-250) = -127 := rfl

theorem densRem_sample : densRem 100 20 50 = 50 := rfl

end BilstmIterativePruningSparsity
