/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11240
  Guerrier, Darkhalil, Harley & Damen — Bidirectional Token Quadrupling & 2D Matching
  (20 theorems, Init-only).
-/

namespace DeformableTrackerResidualNorm

def bidirTokens (n : Int) : Int := 2 * n

def bidirPairs (n : Int) : Int := bidirTokens n * bidirTokens n

def matchDistSq (x1 y1 x2 y2 : Int) : Int := (x1 - x2) * (x1 - x2) + (y1 - y2) * (y1 - y2)

theorem cef_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem bidirPairs_quadruple (n : Int) : bidirPairs n = 4 * (n * n) := by
  unfold bidirPairs bidirTokens
  rw [Int.mul_assoc 2 n (2 * n), Int.mul_comm n (2 * n)]
  rw [Int.mul_assoc 2 n n, <- Int.mul_assoc 2 2 (n * n)]
  rfl

theorem bidirPairs_nonneg (n : Int) : 0 <= bidirPairs n := by
  rw [bidirPairs_quadruple]
  exact Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 4)) (cef_sq_nonneg n)

theorem bidirPairs_ge_single (n : Int) : n * n <= bidirPairs n := by
  rw [bidirPairs_quadruple]
  have hn := cef_sq_nonneg n
  have h1 := Int.mul_le_mul_of_nonneg_right (by decide : (1 : Int) <= 4) hn
  rw [Int.one_mul] at h1
  exact h1

theorem bidirPairs_zero : bidirPairs 0 = 0 := rfl

theorem bidirPairs_mono {n1 n2 : Int} (h0 : 0 <= n1) (h : n1 <= n2) :
    bidirPairs n1 <= bidirPairs n2 := by
  rw [bidirPairs_quadruple, bidirPairs_quadruple]
  exact Int.mul_le_mul_of_nonneg_left
    (Int.mul_le_mul h h h0 (Int.le_trans h0 h))
    (Int.le_of_lt (by decide : (0 : Int) < 4))

theorem bidirTokens_nonneg {n : Int} (h : 0 <= n) : 0 <= bidirTokens n :=
  Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 2)) h

theorem bidirTokens_add (n1 n2 : Int) : bidirTokens (n1 + n2) = bidirTokens n1 + bidirTokens n2 :=
  Int.mul_add 2 n1 n2

theorem matchDistSq_nonneg (x1 y1 x2 y2 : Int) : 0 <= matchDistSq x1 y1 x2 y2 :=
  Int.add_nonneg (cef_sq_nonneg (x1 - x2)) (cef_sq_nonneg (y1 - y2))

theorem matchDistSq_self (x y : Int) : matchDistSq x y x y = 0 := by
  unfold matchDistSq
  rw [Int.sub_self, Int.sub_self, Int.mul_zero, Int.add_zero]

theorem matchDistSq_symm (x1 y1 x2 y2 : Int) :
    matchDistSq x1 y1 x2 y2 = matchDistSq x2 y2 x1 y1 := by
  unfold matchDistSq
  rw [<- Int.neg_sub x2 x1, <- Int.neg_sub y2 y1, Int.neg_mul_neg, Int.neg_mul_neg]

theorem matchDistSq_shift (x1 y1 x2 y2 dx dy : Int) :
    matchDistSq (x1 + dx) (y1 + dy) (x2 + dx) (y2 + dy) = matchDistSq x1 y1 x2 y2 := by
  unfold matchDistSq
  rw [Int.add_sub_add_right x1 dx x2, Int.add_sub_add_right y1 dy y2]

theorem matchDistSq_neg_coords (x1 y1 x2 y2 : Int) :
    matchDistSq (-x1) (-y1) (-x2) (-y2) = matchDistSq x1 y1 x2 y2 := by
  unfold matchDistSq
  rw [@Int.sub_eq_add_neg (-x1) (-x2), <- @Int.neg_add x1 (-x2)]
  rw [@Int.sub_eq_add_neg (-y1) (-y2), <- @Int.neg_add y1 (-y2)]
  rw [Int.neg_mul_neg, Int.neg_mul_neg, <- @Int.sub_eq_add_neg x1 x2, <- @Int.sub_eq_add_neg y1 y2]

theorem matchDistSq_ge_dx (x1 y1 x2 y2 : Int) :
    (x1 - x2) * (x1 - x2) <= matchDistSq x1 y1 x2 y2 :=
  Int.le_add_of_nonneg_right (cef_sq_nonneg (y1 - y2))

theorem matchDistSq_ge_dy (x1 y1 x2 y2 : Int) :
    (y1 - y2) * (y1 - y2) <= matchDistSq x1 y1 x2 y2 :=
  Int.le_add_of_nonneg_left (cef_sq_nonneg (x1 - x2))

theorem matchDistSq_pos_x {x1 y1 x2 y2 : Int} (hx : x1 + 1 <= x2) : 0 < matchDistSq x1 y1 x2 y2 := by
  have hd : 1 <= x2 - x1 := by
    have hs := Int.sub_le_sub_right hx x1
    rw [Int.add_comm x1 1, Int.add_sub_cancel] at hs
    exact hs
  have hp : 0 < (x2 - x1) * (x2 - x1) :=
    Int.mul_pos (Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hd)
      (Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hd)
  rw [matchDistSq_symm]
  exact Int.lt_of_lt_of_le hp (matchDistSq_ge_dx x2 y2 x1 y1)

theorem bidirPairs_sample : bidirPairs 64 = 16384 := rfl

theorem bidirTokens_sample : bidirTokens 64 = 128 := rfl

theorem matchDistSq_sample : matchDistSq 3 1 0 5 = 25 := rfl

theorem matchDistSq_zero_sample : matchDistSq 7 (-2) 7 (-2) = 0 := rfl

end DeformableTrackerResidualNorm
