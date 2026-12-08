/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11503
  Mo et al. — GKR Multilinear Equality Extension Polynomial
  (20 theorems, Init-only).
-/

namespace GkrEqualityExtensionPolynomial

def eqBit (b x : Nat) : Nat := b * x + (1 - b) * (1 - x)

def eqVec2 (b1 b2 x1 x2 : Nat) : Nat := eqBit b1 x1 * eqBit b2 x2

def eqInt (b x : Int) : Int := b * x + (1 - b) * (1 - x)

theorem eqBit_diag_zero : eqBit 0 0 = 1 := rfl

theorem eqBit_diag_one : eqBit 1 1 = 1 := rfl

theorem eqBit_off_01 : eqBit 0 1 = 0 := rfl

theorem eqBit_off_10 : eqBit 1 0 = 0 := rfl

theorem eqBit_diag {b : Nat} (hb : b <= 1) : eqBit b b = 1 := by
  cases b with
  | zero => rfl
  | succ k =>
    cases k with
    | zero => rfl
    | succ m => exact absurd hb (Nat.not_le_of_gt (Nat.succ_lt_succ (Nat.succ_pos m)))

theorem eqBit_eq_one_iff_diag {b x : Nat} (hb : b <= 1) (hx : x <= 1) :
    eqBit b x = 1 -> b = x := by
  intro h
  cases b with
  | zero =>
    cases x with
    | zero => rfl
    | succ x' =>
      cases x' with
      | zero => cases h
      | succ m => exact absurd hx (Nat.not_le_of_gt (Nat.succ_lt_succ (Nat.succ_pos m)))
  | succ b' =>
    cases b' with
    | zero =>
      cases x with
      | zero => cases h
      | succ x' =>
        cases x' with
        | zero => rfl
        | succ m => exact absurd hx (Nat.not_le_of_gt (Nat.succ_lt_succ (Nat.succ_pos m)))
    | succ m => exact absurd hb (Nat.not_le_of_gt (Nat.succ_lt_succ (Nat.succ_pos m)))

theorem eqBit_le_one {b x : Nat} (hb : b <= 1) (hx : x <= 1) : eqBit b x <= 1 := by
  cases b with
  | zero =>
    cases x with
    | zero => decide
    | succ x' =>
      cases x' with
      | zero => decide
      | succ m => exact absurd hx (Nat.not_le_of_gt (Nat.succ_lt_succ (Nat.succ_pos m)))
  | succ b' =>
    cases b' with
    | zero =>
      cases x with
      | zero => decide
      | succ x' =>
        cases x' with
        | zero => decide
        | succ m => exact absurd hx (Nat.not_le_of_gt (Nat.succ_lt_succ (Nat.succ_pos m)))
    | succ m => exact absurd hb (Nat.not_le_of_gt (Nat.succ_lt_succ (Nat.succ_pos m)))

theorem eqBit_sum_x {b : Nat} (hb : b <= 1) : eqBit b 0 + eqBit b 1 = 1 := by
  cases b with
  | zero => rfl
  | succ b' =>
    cases b' with
    | zero => rfl
    | succ m => exact absurd hb (Nat.not_le_of_gt (Nat.succ_lt_succ (Nat.succ_pos m)))

theorem eqBit_symm {b x : Nat} (hb : b <= 1) (hx : x <= 1) : eqBit b x = eqBit x b := by
  cases b with
  | zero =>
    cases x with
    | zero => rfl
    | succ x' =>
      cases x' with
      | zero => rfl
      | succ m => exact absurd hx (Nat.not_le_of_gt (Nat.succ_lt_succ (Nat.succ_pos m)))
  | succ b' =>
    cases b' with
    | zero =>
      cases x with
      | zero => rfl
      | succ x' =>
        cases x' with
        | zero => rfl
        | succ m => exact absurd hx (Nat.not_le_of_gt (Nat.succ_lt_succ (Nat.succ_pos m)))
    | succ m => exact absurd hb (Nat.not_le_of_gt (Nat.succ_lt_succ (Nat.succ_pos m)))

theorem eqVec2_diag {b1 b2 : Nat} (h1 : b1 <= 1) (h2 : b2 <= 1) :
    eqVec2 b1 b2 b1 b2 = 1 := by
  unfold eqVec2
  rw [eqBit_diag h1, eqBit_diag h2]

theorem eqVec2_partition {b1 b2 : Nat} (h1 : b1 <= 1) (h2 : b2 <= 1) :
    eqVec2 b1 b2 0 0 + eqVec2 b1 b2 0 1 + eqVec2 b1 b2 1 0 + eqVec2 b1 b2 1 1 = 1 := by
  unfold eqVec2
  rw [<- Nat.mul_add (eqBit b1 0) (eqBit b2 0) (eqBit b2 1), eqBit_sum_x h2, Nat.mul_one]
  rw [Nat.add_assoc (eqBit b1 0) (eqBit b1 1 * eqBit b2 0) (eqBit b1 1 * eqBit b2 1)]
  rw [<- Nat.mul_add (eqBit b1 1) (eqBit b2 0) (eqBit b2 1), eqBit_sum_x h2, Nat.mul_one]
  exact eqBit_sum_x h1

theorem eqInt_partition (b : Int) : eqInt b 0 + eqInt b 1 = 1 := by
  unfold eqInt
  rw [Int.mul_zero, Int.zero_add, Int.sub_zero, Int.mul_one, Int.mul_one]
  rw [Int.sub_self, Int.mul_zero, Int.add_zero, Int.sub_add_cancel]

theorem eqInt_symm (b x : Int) : eqInt b x = eqInt x b := by
  unfold eqInt
  rw [Int.mul_comm b x, Int.mul_comm (1 - b) (1 - x)]

theorem eqInt_at_zero_x (b : Int) : eqInt b 0 = 1 - b := by
  unfold eqInt
  rw [Int.mul_zero, Int.zero_add, Int.sub_zero, Int.mul_one]

theorem eqInt_at_one_x (b : Int) : eqInt b 1 = b := by
  unfold eqInt
  rw [Int.mul_one, Int.sub_self, Int.mul_zero, Int.add_zero]

theorem eqInt_zero_one : eqInt 0 1 = 0 := rfl

theorem eqInt_one_one : eqInt 1 1 = 1 := rfl

theorem eqInt_half_sum : eqInt 2 0 + eqInt 2 1 = 1 := rfl

theorem eqVec2_sample_hit : eqVec2 1 0 1 0 = 1 := rfl

theorem eqVec2_sample_miss : eqVec2 1 0 1 1 = 0 := rfl

end GkrEqualityExtensionPolynomial
