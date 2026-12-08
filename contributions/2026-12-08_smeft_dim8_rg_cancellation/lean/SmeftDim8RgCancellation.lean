/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11160
  Das Bakshi & Ren — SMEFT Dim-8 On-Shell Redundant Operator RG Cancellation
  (20 theorems, Init-only).
-/

namespace SmeftDim8RgCancellation

def redundantR8 (g1 c : Int) : Int := 4 * g1 * c

def redundantR7 (g1 y2 c : Int) : Int := 12 * g1 * y2 * c

def onShellBetaScaled (g1 y y2 c : Int) : Int :=
  3 * (g1 * g1) * y * redundantR8 g1 c - 12 * y * redundantR7 g1 y2 c

def closedBetaScaled (g1 y y2 c : Int) : Int :=
  12 * (g1 * y * (g1 * g1 - 12 * y2) * c)

theorem smeft_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem onShellBeta_eq_closed (g1 y y2 c : Int) :
    onShellBetaScaled g1 y y2 c = closedBetaScaled g1 y y2 c := by
  unfold onShellBetaScaled redundantR8 redundantR7 closedBetaScaled
  have h34 : (3 : Int) * 4 = 12 := rfl
  have h1 : 3 * (g1 * g1) * y * (4 * g1 * c) = 12 * (g1 * y * (g1 * g1) * c) := by
    rw [<- Int.mul_assoc (3 * (g1 * g1) * y) (4 * g1) c]
    rw [Int.mul_assoc (3 * (g1 * g1)) y (4 * g1), Int.mul_comm y (4 * g1)]
    rw [<- Int.mul_assoc (3 * (g1 * g1)) (4 * g1) y]
    rw [Int.mul_assoc 3 (g1 * g1) (4 * g1), Int.mul_comm (g1 * g1) (4 * g1)]
    rw [<- Int.mul_assoc 3 (4 * g1) (g1 * g1), <- Int.mul_assoc 3 4 g1, h34]
    rw [Int.mul_assoc 12 g1 (g1 * g1), Int.mul_assoc 12 (g1 * (g1 * g1)) y]
    rw [Int.mul_assoc g1 (g1 * g1) y, Int.mul_comm (g1 * g1) y, <- Int.mul_assoc g1 y (g1 * g1)]
    rw [Int.mul_assoc 12 (g1 * y * (g1 * g1)) c]
  have h2 : 12 * y * (12 * g1 * y2 * c) = 12 * (g1 * y * (12 * y2) * c) := by
    rw [<- Int.mul_assoc (12 * y) (12 * g1 * y2) c, Int.mul_assoc 12 y (12 * g1 * y2)]
    rw [Int.mul_comm y (12 * g1 * y2), Int.mul_assoc (12 * g1) y2 y, Int.mul_comm y2 y]
    rw [Int.mul_assoc 12 g1 (y * y2), Int.mul_comm 12 (g1 * (y * y2))]
    rw [<- Int.mul_assoc g1 y y2, Int.mul_assoc (g1 * y) y2 12, Int.mul_comm y2 12]
    rw [Int.mul_assoc 12 (g1 * y * (12 * y2)) c]
  rw [h1, h2]
  rw [<- Int.mul_sub 12 (g1 * y * (g1 * g1) * c) (g1 * y * (12 * y2) * c)]
  rw [<- Int.sub_mul (g1 * y * (g1 * g1)) (g1 * y * (12 * y2)) c]
  rw [<- Int.mul_sub (g1 * y) (g1 * g1) (12 * y2)]

theorem redundant14_16_cancel (r14 : Int) : r14 - r14 = 0 :=
  Int.sub_self r14

theorem redundantR8_zero_g1 (c : Int) : redundantR8 0 c = 0 := by
  unfold redundantR8
  rw [Int.mul_zero 4, Int.zero_mul c]

theorem redundantR8_zero_c (g1 : Int) : redundantR8 g1 0 = 0 := by
  unfold redundantR8
  rw [Int.mul_zero]

theorem redundantR7_zero_y (g1 c : Int) : redundantR7 g1 0 c = 0 := by
  unfold redundantR7
  rw [Int.mul_zero (12 * g1), Int.zero_mul c]

theorem redundantR7_zero_g1 (y2 c : Int) : redundantR7 0 y2 c = 0 := by
  unfold redundantR7
  rw [Int.mul_zero 12, Int.zero_mul y2, Int.zero_mul c]

theorem closedBeta_zero_g1 (y y2 c : Int) : closedBetaScaled 0 y y2 c = 0 := by
  unfold closedBetaScaled
  rw [Int.zero_mul y, Int.zero_mul, Int.zero_mul c, Int.mul_zero 12]

theorem closedBeta_zero_y (g1 y2 c : Int) : closedBetaScaled g1 0 y2 c = 0 := by
  unfold closedBetaScaled
  rw [Int.mul_zero g1, Int.zero_mul, Int.zero_mul c, Int.mul_zero 12]

theorem closedBeta_zero_c (g1 y y2 : Int) : closedBetaScaled g1 y y2 0 = 0 := by
  unfold closedBetaScaled
  rw [Int.mul_zero, Int.mul_zero 12]

theorem closedBeta_odd_g1 (g1 y y2 c : Int) :
    closedBetaScaled (-g1) y y2 c = -(closedBetaScaled g1 y y2 c) := by
  unfold closedBetaScaled
  rw [Int.neg_mul_neg g1 g1, Int.neg_mul g1 y, Int.neg_mul (g1 * y) (g1 * g1 - 12 * y2)]
  rw [Int.neg_mul (g1 * y * (g1 * g1 - 12 * y2)) c, Int.mul_neg 12]

theorem closedBeta_odd_y (g1 y y2 c : Int) :
    closedBetaScaled g1 (-y) y2 c = -(closedBetaScaled g1 y y2 c) := by
  unfold closedBetaScaled
  rw [Int.mul_neg g1 y, Int.neg_mul (g1 * y) (g1 * g1 - 12 * y2)]
  rw [Int.neg_mul (g1 * y * (g1 * g1 - 12 * y2)) c, Int.mul_neg 12]

theorem closedBeta_odd_c (g1 y y2 c : Int) :
    closedBetaScaled g1 y y2 (-c) = -(closedBetaScaled g1 y y2 c) := by
  unfold closedBetaScaled
  rw [Int.mul_neg (g1 * y * (g1 * g1 - 12 * y2)) c, Int.mul_neg 12]

theorem closedBeta_crit_vanish {g1 y y2 c : Int} (hcrit : g1 * g1 = 12 * y2) :
    closedBetaScaled g1 y y2 c = 0 := by
  unfold closedBetaScaled
  rw [hcrit, Int.sub_self, Int.mul_zero, Int.zero_mul, Int.mul_zero]

theorem closedBeta_nonneg_above {g1 y y2 c : Int}
    (hg : 0 <= g1) (hy : 0 <= y) (hcrit : 12 * y2 <= g1 * g1) (hc : 0 <= c) :
    0 <= closedBetaScaled g1 y y2 c := by
  unfold closedBetaScaled
  exact Int.mul_nonneg (by decide : (0 : Int) <= 12)
    (Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg hg hy) (Int.sub_nonneg_of_le hcrit)) hc)

theorem redundantR8_scale_c (k g1 c : Int) : redundantR8 g1 (k * c) = k * redundantR8 g1 c := by
  unfold redundantR8
  rw [<- Int.mul_assoc (4 * g1) k c, Int.mul_comm (4 * g1) k, Int.mul_assoc k (4 * g1) c]

theorem redundantR7_scale_c (k g1 y2 c : Int) : redundantR7 g1 y2 (k * c) = k * redundantR7 g1 y2 c := by
  unfold redundantR7
  rw [<- Int.mul_assoc (12 * g1 * y2) k c, Int.mul_comm (12 * g1 * y2) k, Int.mul_assoc k (12 * g1 * y2) c]

theorem closedBeta_scale_c (k g1 y y2 c : Int) :
    closedBetaScaled g1 y y2 (k * c) = k * closedBetaScaled g1 y y2 c := by
  unfold closedBetaScaled
  rw [<- Int.mul_assoc (g1 * y * (g1 * g1 - 12 * y2)) k c]
  rw [Int.mul_comm (g1 * y * (g1 * g1 - 12 * y2)) k]
  rw [Int.mul_assoc k (g1 * y * (g1 * g1 - 12 * y2)) c]
  rw [<- Int.mul_assoc 12 k (g1 * y * (g1 * g1 - 12 * y2) * c), Int.mul_comm 12 k]
  rw [Int.mul_assoc k 12 (g1 * y * (g1 * g1 - 12 * y2) * c)]

theorem closedBeta_sample : closedBetaScaled 4 1 1 1 = 192 := rfl

theorem onShellBeta_sample : onShellBetaScaled 4 1 1 1 = 192 := rfl

end SmeftDim8RgCancellation
