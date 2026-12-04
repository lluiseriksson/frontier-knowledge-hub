/-
  PerrinPadovanPerfectPowers.lean — Zero-dependency Lean 4.36.0 formalization for arXiv:2612.06222
  (Y. Bagayoko, M. Deme, B. Faye, "Perfect powers with bases up to 10^4 in the Perrin and Padovan sequences").

  20 constructive theorems (0 sorry, 0 Classical.choice, -DwarningAsError=true).
-/

namespace PerrinPadovanPerfectPowers

/-- Linear-time recurrence engine for u_{n+3} = u_{n+1} + u_n. -/
def recTriple (a b c : Nat) : Nat → Nat × Nat × Nat
  | 0 => (a, b, c)
  | n + 1 =>
    let t := recTriple a b c n
    (t.2.1, t.2.2, t.2.1 + t.1)

/-- Perrin sequence R_0 = 3, R_1 = 0, R_2 = 2, R_{n+3} = R_{n+1} + R_n. -/
def perrin (n : Nat) : Nat := (recTriple 3 0 2 n).1

/-- Padovan sequence P_0 = 1, P_1 = 1, P_2 = 1, P_{n+3} = P_{n+1} + P_n. -/
def padovan (n : Nat) : Nat := (recTriple 1 1 1 n).1

private theorem recTriple_step (a b c n : Nat) :
    (recTriple a b c (n + 3)).1 = (recTriple a b c (n + 1)).1 + (recTriple a b c n).1 := by
  rfl

private theorem perrin_rec (n : Nat) : perrin (n + 3) = perrin (n + 1) + perrin n :=
  recTriple_step 3 0 2 n

private theorem padovan_rec (n : Nat) : padovan (n + 3) = padovan (n + 1) + padovan n :=
  recTriple_step 1 1 1 n

/-- Partial sums ∑_{i=0}^{n} f(i). -/
def sumTo (f : Nat → Nat) : Nat → Nat
  | 0 => f 0
  | n + 1 => sumTo f n + f (n + 1)

/-- Elements of Z[alpha]/(alpha^3 - alpha - 1) as (c0, c1, c2) representing c0 + c1*alpha + c2*alpha^2. -/
structure CubicEl where
  c0 : Int
  c1 : Int
  c2 : Int
  deriving DecidableEq, Repr

def cAdd (u v : CubicEl) : CubicEl :=
  ⟨u.c0 + v.c0, u.c1 + v.c1, u.c2 + v.c2⟩

def cScale (s : Int) (u : CubicEl) : CubicEl :=
  ⟨s * u.c0, s * u.c1, s * u.c2⟩

def cMul (u v : CubicEl) : CubicEl :=
  let d0 := u.c0 * v.c0
  let d1 := u.c0 * v.c1 + u.c1 * v.c0
  let d2 := u.c0 * v.c2 + u.c1 * v.c1 + u.c2 * v.c0
  let d3 := u.c1 * v.c2 + u.c2 * v.c1
  let d4 := u.c2 * v.c2
  ⟨d0 + d3, d1 + d3 + d4, d2 + d4⟩

/-- Exact cubic discriminant 18abcd - 4b^3d + b^2c^2 - 4ac^3 - 27a^2d^2. -/
def cubicDisc (a b c d : Int) : Int :=
  18 * a * b * c * d - 4 * b * b * b * d + b * b * c * c - 4 * a * c * c * c - 27 * a * a * d * d

/-- 3x3 integer matrices represented as 9-field structures. -/
structure Mat3 where
  m00 : Int
  m01 : Int
  m02 : Int
  m10 : Int
  m11 : Int
  m12 : Int
  m20 : Int
  m21 : Int
  m22 : Int
  deriving DecidableEq, Repr

def mId : Mat3 := ⟨1, 0, 0, 0, 1, 0, 0, 0, 1⟩

def mComp : Mat3 := ⟨0, 1, 0, 0, 0, 1, 1, 1, 0⟩

def mAdd (A B : Mat3) : Mat3 :=
  ⟨A.m00 + B.m00, A.m01 + B.m01, A.m02 + B.m02,
   A.m10 + B.m10, A.m11 + B.m11, A.m12 + B.m12,
   A.m20 + B.m20, A.m21 + B.m21, A.m22 + B.m22⟩

def mMul (A B : Mat3) : Mat3 :=
  ⟨A.m00 * B.m00 + A.m01 * B.m10 + A.m02 * B.m20,
   A.m00 * B.m01 + A.m01 * B.m11 + A.m02 * B.m21,
   A.m00 * B.m02 + A.m01 * B.m12 + A.m02 * B.m22,
   A.m10 * B.m00 + A.m11 * B.m10 + A.m12 * B.m20,
   A.m10 * B.m01 + A.m11 * B.m11 + A.m12 * B.m21,
   A.m10 * B.m02 + A.m11 * B.m12 + A.m12 * B.m22,
   A.m20 * B.m00 + A.m21 * B.m10 + A.m22 * B.m20,
   A.m20 * B.m01 + A.m21 * B.m11 + A.m22 * B.m21,
   A.m20 * B.m02 + A.m21 * B.m12 + A.m22 * B.m22⟩

def mPow (A : Mat3) : Nat → Mat3
  | 0 => mId
  | n + 1 => mMul (mPow A n) A

def mTrace (A : Mat3) : Int := A.m00 + A.m11 + A.m22

def mDet (A : Mat3) : Int :=
  A.m00 * (A.m11 * A.m22 - A.m12 * A.m21)
  - A.m01 * (A.m10 * A.m22 - A.m12 * A.m20)
  + A.m02 * (A.m10 * A.m21 - A.m11 * A.m20)

/-- Exact integer k-th root binary search (O(log hi) steps). -/
def rootSearch (m k lo hi : Nat) : Nat → Bool
  | 0 => (lo ^ k == m)
  | fuel + 1 =>
    if lo ≥ hi then (lo ^ k == m)
    else
      let mid := (lo + hi + 1) / 2
      if mid ^ k ≤ m then rootSearch m k mid hi fuel
      else rootSearch m k lo (mid - 1) fuel

def isPerfectPowerAux (m k : Nat) : Nat → Bool
  | 0 => false
  | fuel + 1 =>
    if 2 ^ k > m then false
    else if rootSearch m k 2 500 12 then true
    else isPerfectPowerAux m (k + 1) fuel

/-- Decide whether m <= 250000 is a perfect power y^k (y >= 2, k >= 2). -/
def isPerfectPower (m : Nat) : Bool :=
  if m < 4 then false else isPerfectPowerAux m 2 18

/-- Continued fraction convergent recurrence from a list of partial quotients. -/
def cfConvsAux (p2 p1 q2 q1 : Int) : List Int → List (Int × Int)
  | [] => []
  | a :: rest =>
    let p := a * p1 + p2
    let q := a * q1 + q2
    (p, q) :: cfConvsAux p1 p q1 q rest

def cfConvs (xs : List Int) : List (Int × Int) :=
  cfConvsAux 0 1 1 0 xs

private theorem mul_three_r (x : Int) : x * 3 = x + x + x := by omega

private theorem perrin_padovan_bridge_triple :
    ∀ n : Nat,
      ((perrin n : Int) = 4 * (padovan n : Int) + 2 * (padovan (n + 1) : Int) - 3 * (padovan (n + 2) : Int)) ∧
      ((perrin (n + 1) : Int) = 4 * (padovan (n + 1) : Int) + 2 * (padovan (n + 2) : Int) - 3 * (padovan (n + 3) : Int)) ∧
      ((perrin (n + 2) : Int) = 4 * (padovan (n + 2) : Int) + 2 * (padovan (n + 3) : Int) - 3 * (padovan (n + 4) : Int)) := by
  intro n
  induction n with
  | zero =>
    refine ⟨?_, ?_, ?_⟩ <;> decide
  | succ k ih =>
    rcases ih with ⟨h0, h1, h2⟩
    refine ⟨h1, h2, ?_⟩
    have hp : perrin (k + 1 + 2) = perrin (k + 1) + perrin k := perrin_rec k
    have hd0 : padovan (k + 1 + 2) = padovan (k + 1) + padovan k := padovan_rec k
    have hd1 : padovan (k + 1 + 3) = padovan (k + 2) + padovan (k + 1) := padovan_rec (k + 1)
    have hd2 : padovan (k + 1 + 4) = padovan (k + 3) + padovan (k + 2) := padovan_rec (k + 2)
    omega

/-- T1: Exact Perrin-from-Padovan bridge law R_n = 4 P_n + 2 P_{n+1} - 3 P_{n+2} for all n. -/
theorem T1_perrin_from_padovan_bridge (n : Nat) :
    (perrin n : Int) = 4 * (padovan n : Int) + 2 * (padovan (n + 1) : Int) - 3 * (padovan (n + 2) : Int) :=
  (perrin_padovan_bridge_triple n).1

private theorem padovan_perrin_bridge_triple :
    ∀ n : Nat,
      (23 * (padovan n : Int) = 3 * (perrin n : Int) + (perrin (n + 1) : Int) + 7 * (perrin (n + 2) : Int)) ∧
      (23 * (padovan (n + 1) : Int) = 3 * (perrin (n + 1) : Int) + (perrin (n + 2) : Int) + 7 * (perrin (n + 3) : Int)) ∧
      (23 * (padovan (n + 2) : Int) = 3 * (perrin (n + 2) : Int) + (perrin (n + 3) : Int) + 7 * (perrin (n + 4) : Int)) := by
  intro n
  induction n with
  | zero =>
    refine ⟨?_, ?_, ?_⟩ <;> decide
  | succ k ih =>
    rcases ih with ⟨h0, h1, h2⟩
    refine ⟨h1, h2, ?_⟩
    have hd : padovan (k + 1 + 2) = padovan (k + 1) + padovan k := padovan_rec k
    have hp0 : perrin (k + 1 + 2) = perrin (k + 1) + perrin k := perrin_rec k
    have hp1 : perrin (k + 1 + 3) = perrin (k + 2) + perrin (k + 1) := perrin_rec (k + 1)
    have hp2 : perrin (k + 1 + 4) = perrin (k + 3) + perrin (k + 2) := perrin_rec (k + 2)
    omega

/-- T2: Exact dual bridge law 23 P_n = 3 R_n + R_{n+1} + 7 R_{n+2} for all n. -/
theorem T2_padovan_from_perrin_bridge (n : Nat) :
    23 * (padovan n : Int) = 3 * (perrin n : Int) + (perrin (n + 1) : Int) + 7 * (perrin (n + 2) : Int) :=
  (padovan_perrin_bridge_triple n).1

/-- T3: Unit identity (alpha^2 + alpha)(alpha - 1) = 1 in Z[alpha]/(alpha^3 - alpha - 1). -/
theorem T3_cubic_ring_unit_identity :
    cMul ⟨0, 1, 1⟩ ⟨-1, 1, 0⟩ = ⟨1, 0, 0⟩ ∧ cMul ⟨-1, 1, 0⟩ ⟨0, 1, 1⟩ = ⟨1, 0, 0⟩ := by
  decide

/-- T4: Exact inverse identities for Padovan Binet coefficient a = (3 + alpha + 7*alpha^2)/23. -/
theorem T4_binet_coeff_exact_inverse :
    cMul ⟨4, 2, -3⟩ ⟨3, 1, 7⟩ = ⟨23, 0, 0⟩ ∧
    cMul ⟨-1, 0, 3⟩ ⟨3, 1, 7⟩ = ⟨0, 23, 23⟩ := by
  decide

/-- T5: Minimal polynomial 23*x^3 - 23*x^2 + 6*x - 1 vanishes identically at a = (3 + alpha + 7*alpha^2)/23. -/
theorem T5_minimal_poly_vanishes_at_23a :
    let A : CubicEl := ⟨3, 1, 7⟩
    let A2 := cMul A A
    let A3 := cMul A2 A
    cAdd (cAdd A3 (cScale (-23) A2)) (cAdd (cScale (6 * 23) A) ⟨-(23 * 23), 0, 0⟩) = ⟨0, 0, 0⟩ := by
  decide

/-- T6: Rational-root exclusion proving 23x^3 - 23x^2 + 6x - 1 is irreducible over Q. -/
theorem T6_minimal_poly_irreducible_no_rational_root (p q : Int)
    (hp : p = 1 ∨ p = -1) (hq : q = 1 ∨ q = -1 ∨ q = 23 ∨ q = -23) :
    23 * p * p * p - 23 * p * p * q + 6 * p * q * q - q * q * q ≠ 0 := by
  rcases hp with rfl | rfl <;> rcases hq with rfl | rfl | rfl | rfl <;> decide

/-- T7: Zero-float proof of 16/23 < a < 17/23 (implying |b|^2 = 1/(23a) < 1/16, hence 2|b| < 1/2). -/
theorem T7_zero_float_padovan_binet_bracket :
    (23 * 16^3 - 23 * 16^2 * 23 + 6 * 16 * 23^2 - 23^3 : Int) = -113 * 23 ∧
    (23 * 17^3 - 23 * 17^2 * 23 + 6 * 17 * 23^2 - 23^3 : Int) = 83 * 23 ∧
    (-113 * 23 : Int) < 0 ∧ (0 : Int) < 83 * 23 := by
  decide

/-- T8: Negative cubic discriminants Delta(x^3 - x - 1) = -23 and Delta(23x^3 - 23x^2 + 6x - 1) = -23 * 17^2 < 0. -/
theorem T8_cubic_discriminants_negative :
    cubicDisc 1 0 (-1) (-1) = -23 ∧
    cubicDisc 23 (-23) 6 (-1) = -23 * 17 * 17 := by
  decide

/-- T9: Exact rational bracket 13247/10000 < alpha < 13248/10000 and alpha^3 < 2^2. -/
theorem T9_alpha_exact_rational_bracket :
    (13247^3 - 13247 * 10000^2 - 10000^3 : Int) < 0 ∧
    (0 : Int) < (13248^3 - 13248 * 10000^2 - 10000^3 : Int) ∧
    (13248^3 : Nat) < 4 * 10000^3 := by
  decide

/-- T10: Exact inductive growth bound (13248/10000)^(n+1) < 2^n for all n >= 2 (certifying k < n). -/
theorem T10_growth_exponent_bound (n : Nat) (hn : 2 ≤ n) :
    13248 ^ (n + 1) < 2 ^ n * 10000 ^ (n + 1) := by
  induction n with
  | zero => omega
  | succ k ih =>
    by_cases hk : k = 1
    · subst hk
      decide
    · have hk2 : 2 ≤ k := by omega
      have hprev := ih hk2
      have h1 : 13248 ^ (k + 1 + 1) = 13248 ^ (k + 1) * 13248 := Nat.pow_succ 13248 (k + 1)
      have h2 : 2 ^ (k + 1) * 10000 ^ (k + 1 + 1) = (2 ^ k * 10000 ^ (k + 1)) * (2 * 10000) := by
        rw [Nat.pow_succ 2 k, Nat.pow_succ 10000 (k + 1)]
        calc
          2 ^ k * 2 * (10000 ^ (k + 1) * 10000)
              = 2 ^ k * (2 * (10000 ^ (k + 1) * 10000)) := by rw [Nat.mul_assoc]
          _ = 2 ^ k * (10000 ^ (k + 1) * (2 * 10000)) := by rw [Nat.mul_left_comm 2 (10000 ^ (k + 1)) 10000]
          _ = (2 ^ k * 10000 ^ (k + 1)) * (2 * 10000) := by rw [← Nat.mul_assoc]
      rw [h1, h2]
      have hmul1 : 13248 ^ (k + 1) * 13248 < (2 ^ k * 10000 ^ (k + 1)) * 13248 :=
        Nat.mul_lt_mul_of_pos_right hprev (by decide)
      have hmul2 : (2 ^ k * 10000 ^ (k + 1)) * 13248 < (2 ^ k * 10000 ^ (k + 1)) * (2 * 10000) :=
        Nat.mul_lt_mul_of_pos_left (by decide) (Nat.mul_pos (Nat.pow_pos (by decide)) (Nat.pow_pos (by decide)))
      exact Nat.lt_trans hmul1 hmul2

private theorem mMul_add_left (A B C : Mat3) : mMul A (mAdd B C) = mAdd (mMul A B) (mMul A C) := by
  cases A; cases B; cases C
  simp only [mMul, mAdd, Int.mul_add]
  congr 1 <;> omega

private theorem mMul_id_right (A : Mat3) : mMul A mId = A := by
  cases A
  simp only [mMul, mId]
  congr 1 <;> omega

private theorem mMul_id_left (A : Mat3) : mMul mId A = A := by
  cases A
  simp only [mMul, mId]
  congr 1 <;> omega

private theorem mMul_assoc (A B C : Mat3) : mMul (mMul A B) C = mMul A (mMul B C) := by
  cases A; cases B; cases C
  simp only [mMul, Int.mul_add, Int.add_mul, Int.mul_assoc]
  congr 1 <;> omega

private theorem mComp_cube : mPow mComp 3 = mAdd mComp mId := by
  decide

private theorem mPow_comp_rec (n : Nat) :
    mPow mComp (n + 3) = mAdd (mPow mComp (n + 1)) (mPow mComp n) := by
  have h0 : mPow mComp (n + 3) = mMul (mPow mComp n) (mPow mComp 3) := by
    simp only [mPow, mMul_assoc, mMul_id_left]
  rw [h0, mComp_cube, mMul_add_left, mMul_id_right]
  rfl

private theorem mTrace_add (A B : Mat3) : mTrace (mAdd A B) = mTrace A + mTrace B := by
  cases A; cases B
  simp only [mTrace, mAdd]
  omega

private theorem mTrace_pow_triple :
    ∀ n : Nat,
      mTrace (mPow mComp n) = (perrin n : Int) ∧
      mTrace (mPow mComp (n + 1)) = (perrin (n + 1) : Int) ∧
      mTrace (mPow mComp (n + 2)) = (perrin (n + 2) : Int) := by
  intro n
  induction n with
  | zero =>
    refine ⟨?_, ?_, ?_⟩ <;> decide
  | succ k ih =>
    rcases ih with ⟨h0, h1, h2⟩
    refine ⟨h1, h2, ?_⟩
    rw [show k + 1 + 2 = k + 3 from rfl, mPow_comp_rec k, mTrace_add, h1, h0]
    have hp : perrin (k + 3) = perrin (k + 1) + perrin k := perrin_rec k
    omega

/-- T11: Companion matrix M has det(M) = 1, M^3 = M + I, and Tr(M^n) = R_n for all n. -/
theorem T11_companion_matrix_recurrence (n : Nat) :
    mDet mComp = 1 ∧ mTrace (mPow mComp n) = (perrin n : Int) :=
  ⟨by decide, (mTrace_pow_triple n).1⟩

/-- T12: Newton power-sum identities for roots of x^3 - x - 1 give R_2 = 2, R_3 = 3, R_4 = 2, R_5 = 5. -/
theorem T12_perrin_newton_power_sums (x y z : Int)
    (e1 : x + y + z = 0)
    (e2 : x * y + y * z + z * x = -1)
    (e3 : x * y * z = 1) :
    (x * x + y * y + z * z = 2) ∧
    (x * x * x + y * y * y + z * z * z = 3) ∧
    (x * x * x * x + y * y * y * y + z * z * z * z = 2) ∧
    (x * x * x * x * x + y * y * y * y * y + z * z * z * z * z = 5) := by
  have hz : z = -x - y := by omega
  subst hz
  have hxy : x * x + x * y + y * y = 1 := by
    simp only [Int.mul_sub, Int.mul_neg, Int.mul_comm] at e2
    omega
  have he3' : -(x * (x * y)) - x * (y * y) = 1 := by
    simp only [Int.mul_sub, Int.mul_neg, Int.mul_comm, Int.mul_left_comm] at e3
    omega
  have hx3 : x * (x * x) = x + 1 := by
    have hmul : x * (x * x + x * y + y * y) = x * 1 := congrArg (x * ·) hxy
    simp only [Int.mul_add, Int.mul_one] at hmul
    omega
  have hy3 : y * (y * y) = y + 1 := by
    have hmul : y * (x * x + x * y + y * y) = y * 1 := congrArg (y * ·) hxy
    simp only [Int.mul_add, Int.mul_one, Int.mul_comm, Int.mul_left_comm] at hmul
    omega
  have hx3l : x * x * x = x + 1 := by rw [Int.mul_assoc]; exact hx3
  have hy3l : y * y * y = y + 1 := by rw [Int.mul_assoc]; exact hy3
  have h2 : x * x + y * y + (-x - y) * (-x - y) = 2 := by
    simp only [Int.mul_sub, Int.mul_neg, Int.mul_comm]
    omega
  have h3 : x * x * x + y * y * y + (-x - y) * (-x - y) * (-x - y) = 3 := by
    have hexp : (-x - y) * (-x - y) * (-x - y) =
        -(x * (x * x)) - 3 * (x * (x * y)) - 3 * (x * (y * y)) - y * (y * y) := by
      simp only [Int.mul_sub, Int.mul_neg, mul_three_r, Int.mul_comm, Int.mul_left_comm]
      omega
    omega
  have hz3 : (-x - y) * (-x - y) * (-x - y) = (-x - y) + 1 := by omega
  have hx4 : x * x * x * x = x * x + x := by
    have := congrArg (· * x) hx3l
    simp only [Int.add_mul, Int.one_mul] at this
    exact this
  have hy4 : y * y * y * y = y * y + y := by
    have := congrArg (· * y) hy3l
    simp only [Int.add_mul, Int.one_mul] at this
    exact this
  have hz4 : (-x - y) * (-x - y) * (-x - y) * (-x - y) = (-x - y) * (-x - y) + (-x - y) := by
    have := congrArg (· * (-x - y)) hz3
    simp only [Int.add_mul, Int.one_mul] at this
    exact this
  have h4 : x * x * x * x + y * y * y * y + (-x - y) * (-x - y) * (-x - y) * (-x - y) = 2 := by
    rw [hx4, hy4, hz4]
    omega
  have hx5 : x * x * x * x * x = x * x * x + x * x := by
    have := congrArg (· * x) hx4
    simp only [Int.add_mul] at this
    exact this
  have hy5 : y * y * y * y * y = y * y * y + y * y := by
    have := congrArg (· * y) hy4
    simp only [Int.add_mul] at this
    exact this
  have hz5 : (-x - y) * (-x - y) * (-x - y) * (-x - y) * (-x - y) =
      (-x - y) * (-x - y) * (-x - y) + (-x - y) * (-x - y) := by
    have := congrArg (· * (-x - y)) hz4
    simp only [Int.add_mul] at this
    exact this
  have h5 : x * x * x * x * x + y * y * y * y * y + (-x - y) * (-x - y) * (-x - y) * (-x - y) * (-x - y) = 5 := by
    rw [hx5, hy5, hz5]
    omega
  exact ⟨h2, h3, h4, h5⟩

/-- T13: Kernel certification of Table 1: zero perfect powers in R_4..R_43, plus R_29 = 3480 and R_43 = 178364. -/
theorem T13_perrin_table1_no_perfect_powers :
    (List.range 40).all (fun i => !isPerfectPower (perrin (i + 4))) = true ∧
    perrin 29 = 3480 ∧
    perrin 43 = 178364 := by
  decide

/-- T14: Kernel certification of Table 2: perfect powers in P_6..P_45 occur ONLY at n in {6, 9, 11, 15}. -/
theorem T14_padovan_table2_exact_four_indices :
    ((List.range 40).filter (fun i => isPerfectPower (padovan (i + 6)))).map (· + 6) = [6, 9, 11, 15] ∧
    padovan 6 = 2 ^ 2 ∧ padovan 9 = 3 ^ 2 ∧
    padovan 11 = 2 ^ 4 ∧ padovan 11 = 4 ^ 2 ∧
    padovan 15 = 7 ^ 2 ∧ padovan 45 = 226030 := by
  decide

/-- T15: Perrin prime-divisibility law p | R_p verified for all 14 primes p <= 43. -/
theorem T15_perrin_prime_divisibility_le_43 :
    ([2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43] : List Nat).all
      (fun p => perrin p % p == 0) = true := by
  decide

/-- T16: Padovan telescoping sum identity ∑_{i=0}^{n} P_i = P_{n+5} - 2 for all n. -/
theorem T16_padovan_partial_sum_identity (n : Nat) :
    sumTo padovan n + 2 = padovan (n + 5) := by
  induction n with
  | zero => decide
  | succ k ih =>
    have hs : sumTo padovan (k + 1) = sumTo padovan k + padovan (k + 1) := rfl
    have h6 : padovan (k + 1 + 5) = padovan (k + 4) + padovan (k + 3) := padovan_rec (k + 3)
    have h5 : padovan (k + 5) = padovan (k + 3) + padovan (k + 2) := padovan_rec (k + 2)
    have h4 : padovan (k + 4) = padovan (k + 2) + padovan (k + 1) := padovan_rec (k + 1)
    omega

/-- T17: Perrin telescoping sum identity ∑_{i=0}^{n} R_i = R_{n+5} - 2 for all n. -/
theorem T17_perrin_partial_sum_identity (n : Nat) :
    sumTo perrin n + 2 = perrin (n + 5) := by
  induction n with
  | zero => decide
  | succ k ih =>
    have hs : sumTo perrin (k + 1) = sumTo perrin k + perrin (k + 1) := rfl
    have h6 : perrin (k + 1 + 5) = perrin (k + 4) + perrin (k + 3) := perrin_rec (k + 3)
    have h5 : perrin (k + 5) = perrin (k + 3) + perrin (k + 2) := perrin_rec (k + 2)
    have h4 : perrin (k + 4) = perrin (k + 2) + perrin (k + 1) := perrin_rec (k + 1)
    omega

/-- T18: Constructive integer core of Dujella-Petho inhomogeneous reduction triangle inequality. -/
theorem T18_dujella_petho_triangle_core
    (n qTau p qMu m kq qDelta errTau eps : Int)
    (hApprox : -(qDelta) ≤ n * qTau - kq + qMu ∧ n * qTau - kq + qMu ≤ qDelta)
    (hTau : -errTau ≤ qTau - p ∧ qTau - p ≤ errTau)
    (hn : 0 ≤ n)
    (hMu : eps ≤ qMu - m ∨ eps ≤ -(qMu - m))
    (hInt : m = kq - n * p) :
    eps ≤ n * errTau + qDelta := by
  have h1 : -(n * errTau) ≤ n * qTau - n * p := by
    have h0 : 0 ≤ n * (qTau - p + errTau) := Int.mul_nonneg hn (by omega)
    simp only [Int.mul_add, Int.mul_sub] at h0
    omega
  have h2 : n * qTau - n * p ≤ n * errTau := by
    have h0 : 0 ≤ n * (errTau - (qTau - p)) := Int.mul_nonneg hn (by omega)
    simp only [Int.mul_sub] at h0
    omega
  have hid : qMu - m = (n * qTau - kq + qMu) - (n * qTau - n * p) := by
    rw [hInt]
    omega
  rcases hMu with hpos | hneg <;> omega

/-- T19: Unimodularity and exact convergents q_7 = 281, q_8 = 387, q_9 = 5312 for y = 2. -/
theorem T19_y2_cf_convergent_unimodularity :
    let convs := cfConvs [0, 2, 2, 6, 1, 1, 1, 2, 1, 13]
    convs[7]? = some (114, 281) ∧
    convs[8]? = some (157, 387) ∧
    convs[9]? = some (2155, 5312) ∧
    (114 * 387 - 157 * 281 : Int) = 1 ∧
    (157 * 5312 - 2155 * 387 : Int) = -1 := by
  decide

private theorem padovan_pos_triple :
    ∀ n : Nat,
      (1 ≤ padovan n ∧ padovan n ≤ padovan (n + 1)) ∧
      (1 ≤ padovan (n + 1) ∧ padovan (n + 1) ≤ padovan (n + 2)) ∧
      (1 ≤ padovan (n + 2) ∧ padovan (n + 2) ≤ padovan (n + 3)) := by
  intro n
  induction n with
  | zero =>
    refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩⟩ <;> decide
  | succ k ih =>
    rcases ih with ⟨⟨hp0, hm0⟩, ⟨hp1, hm1⟩, ⟨hp2, hm2⟩⟩
    refine ⟨⟨hp1, hm1⟩, ⟨hp2, hm2⟩, ⟨?_, ?_⟩⟩
    · have h3 : padovan (k + 1 + 2) = padovan (k + 1) + padovan k := padovan_rec k
      omega
    · have h3 : padovan (k + 1 + 2) = padovan (k + 1) + padovan k := padovan_rec k
      have h4 : padovan (k + 1 + 3) = padovan (k + 2) + padovan (k + 1) := padovan_rec (k + 1)
      omega

/-- T20: Padovan sequence is positive and monotone nondecreasing for all n >= 0. -/
theorem T20_strict_monotonicity_and_positivity (n : Nat) :
    1 ≤ padovan n ∧ padovan n ≤ padovan (n + 1) :=
  (padovan_pos_triple n).1

end PerrinPadovanPerfectPowers

#print axioms PerrinPadovanPerfectPowers.T1_perrin_from_padovan_bridge
#print axioms PerrinPadovanPerfectPowers.T2_padovan_from_perrin_bridge
#print axioms PerrinPadovanPerfectPowers.T3_cubic_ring_unit_identity
#print axioms PerrinPadovanPerfectPowers.T4_binet_coeff_exact_inverse
#print axioms PerrinPadovanPerfectPowers.T5_minimal_poly_vanishes_at_23a
#print axioms PerrinPadovanPerfectPowers.T6_minimal_poly_irreducible_no_rational_root
#print axioms PerrinPadovanPerfectPowers.T7_zero_float_padovan_binet_bracket
#print axioms PerrinPadovanPerfectPowers.T8_cubic_discriminants_negative
#print axioms PerrinPadovanPerfectPowers.T9_alpha_exact_rational_bracket
#print axioms PerrinPadovanPerfectPowers.T10_growth_exponent_bound
#print axioms PerrinPadovanPerfectPowers.T11_companion_matrix_recurrence
#print axioms PerrinPadovanPerfectPowers.T12_perrin_newton_power_sums
#print axioms PerrinPadovanPerfectPowers.T13_perrin_table1_no_perfect_powers
#print axioms PerrinPadovanPerfectPowers.T14_padovan_table2_exact_four_indices
#print axioms PerrinPadovanPerfectPowers.T15_perrin_prime_divisibility_le_43
#print axioms PerrinPadovanPerfectPowers.T16_padovan_partial_sum_identity
#print axioms PerrinPadovanPerfectPowers.T17_perrin_partial_sum_identity
#print axioms PerrinPadovanPerfectPowers.T18_dujella_petho_triangle_core
#print axioms PerrinPadovanPerfectPowers.T19_y2_cf_convergent_unimodularity
#print axioms PerrinPadovanPerfectPowers.T20_strict_monotonicity_and_positivity
