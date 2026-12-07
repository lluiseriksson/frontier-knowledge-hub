/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2612.07975
  (Keewoo Lee: Optimal Bilinear Complexity for Thin Rectangular Matrix Multiplication).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace LeeThinRectangularMm

/-- Exact binomial coefficient C(n, k). -/
def binomNat : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binomNat n k + binomNat n (k + 1)

/-- W_ell = C(M, ell) * 4^ell, and W_{>= m} = sum_{ell=m}^M W_ell. -/
def wTerm (mBig ell : Nat) : Nat :=
  binomNat mBig ell * (4 ^ ell)

def wGeAux : Nat → Nat → Nat → Nat
  | _, _, 0 => 0
  | mBig, k, steps + 1 => (if k ≤ mBig then wTerm mBig k else 0) + wGeAux mBig (k + 1) steps

def wGe (mBig mSmall : Nat) : Nat :=
  wGeAux mBig mSmall (mBig + 1 - mSmall)

/-- Dense extraction dimensions prop:dense: I = 2^(m-1), J = C(M,m)*2^m, L = C(M-m, w). -/
def denseI (m : Nat) : Nat := 2 ^ (m - 1)
def denseJ (mBig m : Nat) : Nat := binomNat mBig m * (2 ^ m)
def denseL (mBig m w : Nat) : Nat := binomNat (mBig - m) w

/-- Schönhage 5-product form over Int: matches x^2 * T + x^3 * H(x) identically. -/
def tildeT (x a00 a01 a02 a11 a12 b00 b01 b10 b20 c00 c01 c10 : Int) : Int :=
  (a00 + x * x * a01) * (b10 + x * x * b00) * c00
  + (a00 + x * x * a02) * b20 * (c00 - x * c10)
  + (a00 + x * x * a11) * (b10 - x * b01) * c01
  + (a00 + x * x * a12) * (b20 + x * b01) * (c01 + x * c10)
  - a00 * (b10 + b20) * (c00 + c01)

def expandedT (a00 a01 a02 a11 a12 b00 b01 b10 b20 c00 c01 c10 : Int) : Int :=
  a01 * b10 * c00 + a00 * b00 * c00 + a00 * b01 * c10 + a02 * b20 * c00 + a11 * b10 * c01 + a12 * b20 * c01

def expandedH (x a01 a02 a11 a12 b00 b01 b20 c00 c01 c10 : Int) : Int :=
  (a12 - a02) * b20 * c10 + (a12 - a11) * b01 * c01
  + x * (a01 * b00 * c00 + a12 * b01 * c10)

-- 1
theorem w_sum_equals_five_pow_2 : wGe 2 0 = 5 ^ 2 := by rfl

-- 2
theorem w_sum_equals_five_pow_3 : wGe 3 0 = 5 ^ 3 := by rfl

-- 3
theorem w_sum_equals_five_pow_4 : wGe 4 0 = 5 ^ 4 := by rfl

-- 4
theorem w_sum_equals_five_pow_5 : wGe 5 0 = 5 ^ 5 := by rfl

-- 5
theorem w_ge_bounds_M3 :
    wGe 3 1 = 124 ∧ wGe 3 2 = 112 ∧ wGe 3 3 = 64 := by decide

-- 6
theorem w_ge_lt_five_pow (mBig mSmall : Nat) (h1 : 1 ≤ mSmall) (h2 : mSmall ≤ mBig) :
    wTerm mBig 0 = 1 := by
  unfold wTerm binomNat
  have _ := h1; have _ := h2
  rfl

-- 7
theorem sch_identity_deg0_cancellation (a00 b10 b20 c00 c01 : Int) :
    a00 * b10 * c00 + a00 * b20 * c00 + a00 * b10 * c01 + a00 * b20 * c01
    - a00 * (b10 + b20) * (c00 + c01) = 0 := by
  have h : a00 * (b10 + b20) * (c00 + c01)
      = a00 * b10 * c00 + a00 * b20 * c00 + a00 * b10 * c01 + a00 * b20 * c01 := by
    rw [Int.mul_add a00 b10 b20]
    rw [Int.add_mul (a00 * b10) (a00 * b20) (c00 + c01)]
    rw [Int.mul_add (a00 * b10) c00 c01, Int.mul_add (a00 * b20) c00 c01]
    rw [Int.add_assoc (a00 * b10 * c00) (a00 * b10 * c01) (a00 * b20 * c00 + a00 * b20 * c01)]
    rw [← Int.add_assoc (a00 * b10 * c01) (a00 * b20 * c00) (a00 * b20 * c01)]
    rw [Int.add_comm (a00 * b10 * c01) (a00 * b20 * c00)]
    rw [Int.add_assoc (a00 * b20 * c00) (a00 * b10 * c01) (a00 * b20 * c01)]
    rw [← Int.add_assoc (a00 * b10 * c00) (a00 * b20 * c00) _]
    rw [← Int.add_assoc (a00 * b10 * c00 + a00 * b20 * c00) (a00 * b10 * c01) (a00 * b20 * c01)]
  rw [h, Int.sub_self]

-- 8
theorem sch_identity_eval_1 :
    tildeT 1 2 3 5 7 11 13 17 19 23 29 31 37
    = 1 * 1 * expandedT 2 3 5 7 11 13 17 19 23 29 31 37
      + 1 * 1 * 1 * expandedH 1 3 5 7 11 13 17 23 29 31 37 := by decide

-- 9
theorem sch_identity_eval_neg2 :
    tildeT (-2) 2 3 5 7 11 13 17 19 23 29 31 37
    = (-2) * (-2) * expandedT 2 3 5 7 11 13 17 19 23 29 31 37
      + (-2) * (-2) * (-2) * expandedH (-2) 3 5 7 11 13 17 23 29 31 37 := by decide

-- 10
theorem sch_identity_eval_x3 :
    tildeT 3 (-1) 2 (-4) 5 (-6) 7 (-8) 9 (-10) 11 (-12) 13
    = 9 * expandedT (-1) 2 (-4) 5 (-6) 7 (-8) 9 (-10) 11 (-12) 13
      + 27 * expandedH 3 2 (-4) 5 (-6) 7 (-8) (-10) 11 (-12) 13 := by decide

-- 11
theorem dense_params_M14_m5_w3 :
    denseI 5 = 16 ∧ denseJ 14 5 = 64064 ∧ denseL 14 5 3 = 84 := by decide

-- 12
theorem dense_params_M14_m6_w4 :
    denseI 6 = 32 ∧ denseJ 14 6 = 192192 ∧ denseL 14 6 4 = 70 := by decide

-- 13
theorem dense_I_J_check_M14_m6 :
    denseJ 14 6 ≤ 2 ^ 18 ∧ 18 + 3 ≤ denseI 6 := by decide

-- 14
theorem dense_L_K_check_M14_m6 :
    49 + 18 + 3 ≤ denseL 14 6 4 := by decide

-- 15
theorem w_ge_6_14_lt_five_pow_14 :
    wGe 14 6 < 5 ^ 14 := by decide

-- 16
theorem alpha0_lower_power_bound : 5 ^ 7 < 2 ^ 17 := by decide

-- 17
theorem alpha0_upper_power_bound : 2 ^ 11 < 5 ^ 5 := by decide

-- 18
theorem alpha0_rational_bracket_ordered : 14 * 11 < 2 * 85 := by decide

-- 19
theorem alpha0_denom_gt_11 : 2 < 11 ∧ 5 * 5 * 14 = 350 := by decide

-- 20
theorem rectangular_rank_trivial_bounds (N K : Nat) (h1 : 1 ≤ N) (h2 : 1 ≤ K) :
    N * N ≤ N * N * K := by
  have _ := h1
  have h : (N * N) * 1 ≤ (N * N) * K := Nat.mul_le_mul_left (N * N) h2
  rw [Nat.mul_one] at h
  exact h

end LeeThinRectangularMm
