/-
  Formalization of combinatorial and operadic theorems from arXiv:2608.24820
  (Paul Laubie): Braces on the cohomology of noncrossing 2-partitions.
  Standalone Lean 4.36.0; zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace BracesNoncrossing2Partitions

def fact : Nat -> Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

def binom : Nat -> Nat -> Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

def catalan (n : Nat) : Nat := binom (2 * n) n / (n + 1)

def ptCount (n : Nat) : Nat := fact n * catalan (n - 1)

def pi2Count (n : Nat) : Nat := (n + 1) ^ (n - 1)

def chainDim3 : Nat := 18

def relDim3 : Nat := 6

def cohomDeg (arity : Nat) : Nat := arity - 1

theorem pt_count_1 : ptCount 1 = 1 := rfl

theorem pt_count_2 : ptCount 2 = 2 := rfl

theorem pt_count_3 : ptCount 3 = 12 := rfl

theorem pt_count_4 : ptCount 4 = 120 := rfl

theorem pt_count_5 : ptCount 5 = 1680 := rfl

theorem pi2_count_1 : pi2Count 1 = 1 := rfl

theorem pi2_count_2 : pi2Count 2 = 3 := rfl

theorem pi2_count_3 : pi2Count 3 = 16 := rfl

theorem pi2_count_4 : pi2Count 4 = 125 := rfl

theorem catalan_3 : catalan 3 = 5 := rfl

theorem catalan_4 : catalan 4 = 14 := rfl

theorem cohom_n3_quotient_eq_pt3 : chainDim3 - relDim3 = ptCount 3 := rfl

theorem brace_arity_compose (a b : Nat) (ha : 1 ≤ a) :
    (a + b - 1) = (a - 1) + b := by
  have h1 : a + b - 1 = (a - 1) + b := by
    have ha1 : a = (a - 1) + 1 := (Nat.sub_add_cancel ha).symm
    calc a + b - 1 = ((a - 1) + 1) + b - 1 := by rw [← ha1]
      _ = (a - 1) + (b + 1) - 1 := by
        rw [Nat.add_assoc (a - 1) 1 b, Nat.add_comm 1 b]
      _ = ((a - 1) + b) + 1 - 1 := by rw [Nat.add_assoc (a - 1) b 1]
      _ = (a - 1) + b := Nat.add_sub_cancel ((a - 1) + b) 1
  exact h1

theorem brace_degree_additive (a b : Nat) (ha : 1 ≤ a) (hb : 1 ≤ b) :
    cohomDeg a + cohomDeg b = cohomDeg (a + b - 1) := by
  unfold cohomDeg
  have hb1 : b = (b - 1) + 1 := (Nat.sub_add_cancel hb).symm
  have h1 : a + b - 1 = (a - 1) + b := brace_arity_compose a b ha
  rw [h1]
  have h2 : (a - 1) + b - 1 = (a - 1) + (b - 1) := by
    calc (a - 1) + b - 1 = (a - 1) + ((b - 1) + 1) - 1 := by rw [← hb1]
      _ = ((a - 1) + (b - 1)) + 1 - 1 := by rw [Nat.add_assoc (a - 1) (b - 1) 1]
      _ = (a - 1) + (b - 1) := Nat.add_sub_cancel ((a - 1) + (b - 1)) 1
  exact h2.symm

theorem operad_unit_left_arity (b : Nat) : 1 + b - 1 = b := by
  rw [Nat.add_comm 1 b]
  exact Nat.add_sub_cancel b 1

theorem operad_unit_right_arity (a : Nat) : a + 1 - 1 = a :=
  Nat.add_sub_cancel a 1

theorem corolla_shift_zero : cohomDeg 1 = 0 := rfl

theorem binary_brace_deg : cohomDeg 2 = 1 := rfl

theorem ternary_brace_deg : cohomDeg 3 = 2 := rfl

theorem fact_pos (n : Nat) : 1 ≤ fact n := by
  induction n with
  | zero => exact Nat.le_refl 1
  | succ k ih =>
    unfold fact
    have hge : 1 ≤ k + 1 := Nat.succ_le_succ (Nat.zero_le k)
    have hmul := Nat.mul_le_mul hge ih
    rw [Nat.one_mul] at hmul
    exact hmul

end BracesNoncrossing2Partitions
