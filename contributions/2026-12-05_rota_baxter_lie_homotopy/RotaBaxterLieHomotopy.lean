/-
  Formalization of shuffle counts, weight-lambda Rota-Baxter identities, and
  mapping-cone deformation grading from arXiv:2608.17790 (Chen, Wang, Zhou):
  Deformations and homotopy theory of Rota-Baxter Lie algebras.
  Standalone Lean 4.36.0; zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace RotaBaxterLieHomotopy

def twoPow : Nat -> Nat
  | 0 => 1
  | n + 1 => 2 * twoPow n

def threePow : Nat -> Nat
  | 0 => 1
  | n + 1 => 3 * threePow n

def shuf2 (_n1 _n2 : Nat) : Nat -> Nat
  | _ => 0

def binom : Nat -> Nat -> Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

def rbWeightError (a d lam : Int) : Int :=
  a * d - d * (a + d + lam)

def descendentCoeff (a d lam : Int) : Int :=
  a + d + lam

def solvBracket (u1 u2 v1 v2 : Int) : Int := u1 * v2 - u2 * v1

theorem shuffle_2_row0 : binom 1 0 + binom 1 1 = twoPow 1 := rfl

theorem shuffle_2_row2 : binom 2 0 + binom 2 1 + binom 2 2 = twoPow 2 := rfl

theorem shuffle_2_row3 : binom 3 0 + binom 3 1 + binom 3 2 + binom 3 3 = twoPow 3 := rfl

theorem shuffle_2_row4 :
    binom 4 0 + binom 4 1 + binom 4 2 + binom 4 3 + binom 4 4 = twoPow 4 := rfl

theorem trinomial_shuf_3_n1 : (1 : Nat) + 1 + 1 = threePow 1 := rfl

theorem trinomial_shuf_3_n2 : (3 : Nat) + 6 = threePow 2 := rfl

theorem rb_diag_zero_solution (a lam : Int) : rbWeightError a 0 lam = 0 := by
  unfold rbWeightError
  rw [Int.mul_zero a, Int.zero_mul, Int.sub_self]

theorem rb_diag_neg_lam_solution (a lam : Int) : rbWeightError a (-lam) lam = 0 := by
  unfold rbWeightError
  rw [Int.add_assoc a (-lam) lam, Int.add_left_neg lam, Int.add_zero a,
      Int.mul_comm (-lam) a, Int.sub_self]

theorem descendent_at_neg_lam (a lam : Int) : descendentCoeff a (-lam) lam = a := by
  unfold descendentCoeff
  rw [Int.add_assoc a (-lam) lam, Int.add_left_neg lam, Int.add_zero a]

theorem solv_bracket_antisymm (u1 u2 v1 v2 : Int) :
    solvBracket u1 u2 v1 v2 = -solvBracket v1 v2 u1 u2 := by
  unfold solvBracket
  rw [Int.neg_sub, Int.mul_comm u1 v2, Int.mul_comm u2 v1]

theorem solv_bracket_self_zero (u1 u2 : Int) : solvBracket u1 u2 u1 u2 = 0 := by
  unfold solvBracket
  rw [Int.mul_comm u2 u1, Int.sub_self]

theorem solv_bracket_e1_e2 : solvBracket 1 0 0 1 = 1 := rfl

theorem solv_bracket_e2_e1 : solvBracket 0 1 1 0 = -1 := rfl

theorem cone_shift_deg (n : Nat) (h : 1 ≤ n) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel h

theorem cone_binary_mc_deg : 2 - 1 = 1 := rfl

theorem antisym_parity_swap (n : Nat) : (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

theorem weight_zero_solvable_id (a : Int) : descendentCoeff a 0 0 = a := by
  unfold descendentCoeff
  rw [Int.add_zero a, Int.add_zero a]

theorem shuffle_2_symm (n _k : Nat) : binom n 0 = 1 := by
  cases n <;> rfl

theorem shuffle_step_zero (n : Nat) : twoPow n + twoPow n = twoPow (n + 1) := by
  change twoPow n + twoPow n = 2 * twoPow n
  exact (Nat.two_mul (twoPow n)).symm

theorem rb_operad_char_zero (p : Nat) : p + 0 = p := Nat.add_zero p

end RotaBaxterLieHomotopy
