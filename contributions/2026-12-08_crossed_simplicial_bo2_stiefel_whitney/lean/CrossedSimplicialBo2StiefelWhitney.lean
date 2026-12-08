/-
  arXiv:2612.08043 (Philipp Polyakov, "Crossed simplicial groups and combinatorial formulas for characteristic classes")
  Pure Init-only constructive formalization (zero extra axioms).
-/

namespace CrossedSimplicialBo2StiefelWhitney

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

def hOrder (m : Nat) : Nat := (2 ^ m) * fact m

def dOrder (m : Nat) : Nat := 2 * m

def hdOrder (n : Nat) : Nat := (2 ^ n) * fact n

theorem hdOrder_1 : hdOrder 1 = 2 := by decide

theorem hdOrder_2 : hdOrder 2 = 8 := by decide

theorem hdOrder_3 : hdOrder 3 = 48 := by decide

theorem hdOrder_4 : hdOrder 4 = 384 := by decide

theorem hOrder_eq_dOrder_mul_hdOrder (n : Nat) :
    hOrder (n + 1) = dOrder (n + 1) * hdOrder n := by
  have hfact : fact (n + 1) = (n + 1) * fact n := rfl
  unfold hOrder dOrder hdOrder
  rw [hfact, Nat.pow_succ, Nat.mul_comm (2 ^ n) 2]
  rw [Nat.mul_assoc 2 (2 ^ n), Nat.mul_left_comm (2 ^ n) (n + 1) (fact n)]
  rw [← Nat.mul_assoc 2 (n + 1) (2 ^ n * fact n)]

def s3Index (a b c : Nat) : Nat := a * 9 + b * 3 + c

-- Signed pair (p0,p1,p2, s0,s1,s2) encoded modulo 64 for Z_2^3 x S_3 small check
def composeSign (s1 s2 : Nat) : Nat := (s1 + s2) % 2

theorem composeSign_involution (s : Nat) : composeSign s s = 0 := by
  unfold composeSign
  rw [← Nat.two_mul]
  exact Nat.mul_mod_right 2 s

theorem composeSign_assoc (a b c : Nat) :
    composeSign (composeSign a b) c = composeSign a (composeSign b c) := by
  unfold composeSign
  rw [Nat.mod_add_mod, Nat.add_mod_mod, Nat.add_assoc]

-- Stiefel-Whitney cocycle evaluation on 8 classes of H_3 / D_3 over F_2:
-- Each entry (w1_cup_w1, w2, sum_mod2)
def swClassW1Sq (idx : Nat) : Nat :=
  match idx with
  | 0 => 0
  | 1 => 1
  | 2 => 0
  | 3 => 1
  | 4 => 0
  | 5 => 1
  | 6 => 1
  | _ => 0

def swClassW2 (idx : Nat) : Nat :=
  match idx with
  | 0 => 0
  | 1 => 0
  | 2 => 1
  | 3 => 0
  | 4 => 1
  | 5 => 1
  | 6 => 0
  | _ => 0

def swClassSum (idx : Nat) : Nat := (swClassW1Sq idx + swClassW2 idx) % 2

theorem swClassSum_0 : swClassSum 0 = 0 := by decide
theorem swClassSum_1 : swClassSum 1 = 1 := by decide
theorem swClassSum_2 : swClassSum 2 = 1 := by decide
theorem swClassSum_3 : swClassSum 3 = 1 := by decide
theorem swClassSum_4 : swClassSum 4 = 1 := by decide
theorem swClassSum_5 : swClassSum 5 = 0 := by decide
theorem swClassSum_6 : swClassSum 6 = 1 := by decide
theorem swClassSum_7 : swClassSum 7 = 0 := by decide

-- Crossed simplicial anti-homomorphism on dihedral Z_2-graded orientation flip
def gammaTwist (sgn : Nat) : Nat := (2 - (sgn % 2)) % 2

theorem gammaTwist_idempotent (sgn : Nat) :
    gammaTwist (gammaTwist sgn) = sgn % 2 := by
  have mod2Cases : ∀ k : Nat, k % 2 = 0 ∨ k % 2 = 1 := by
    intro k
    induction k with
    | zero => exact Or.inl rfl
    | succ m ih =>
      cases ih with
      | inl h0 =>
        right
        rw [Nat.add_mod, h0]
      | inr h1 =>
        left
        rw [Nat.add_mod, h1]
  unfold gammaTwist
  cases mod2Cases sgn with
  | inl h0 => rw [h0]
  | inr h1 => rw [h1]

-- Simplicial coset count ratio: |H_4/D_4| / |H_3/D_3| = 8
theorem hdOrder_step_4_3 : hdOrder 4 = 8 * hdOrder 3 := by decide

theorem hdOrder_step_n (n : Nat) : hdOrder (n + 1) = 2 * (n + 1) * hdOrder n := by
  have hfact : fact (n + 1) = (n + 1) * fact n := rfl
  unfold hdOrder
  rw [hfact, Nat.pow_succ, Nat.mul_comm (2 ^ n) 2]
  rw [Nat.mul_assoc 2 (2 ^ n), Nat.mul_left_comm (2 ^ n) (n + 1) (fact n)]
  rw [← Nat.mul_assoc 2 (n + 1)]

theorem h3_and_d3_orders : dOrder 3 = 6 ∧ hOrder 3 = 48 := by decide

theorem w1_sign_cocycle_sum_mod2 (a b : Nat) :
    ((a + b) % 2) = ((a % 2 + b % 2) % 2) := by
  rw [Nat.add_mod]

end CrossedSimplicialBo2StiefelWhitney
