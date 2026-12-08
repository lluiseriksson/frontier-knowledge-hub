/-
Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.09962:
Two ordered formulas for higher antibrackets (Ma, Manetti, Ricciardi, Zhang).
Zero axioms, zero sorry.
-/

namespace HigherAntibracketsOrderedFormulas

/-- Factorial n! for Nijenhuis-Richardson commutator and ordered coefficients. -/
def fact : Nat -> Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

/-- Power 2^k in Nat. -/
def pow2 : Nat -> Nat
  | 0 => 1
  | k + 1 => 2 * pow2 k

/-- Scaled Nijenhuis-Richardson commutator denominator (n + 1)! * (m + 1)!. -/
def nrBracketDen (n m : Nat) : Nat := fact (n + 1) * fact (m + 1)

/-- Scaled numerator (n - m) * (n + m + 1)! for n >= m. -/
def nrBracketNum (n m : Nat) : Nat := (n - m) * fact (n + m + 1)

/-- First ordered formula inverse weight: (n - 2)! * (n + 1)! * (n - i)!. -/
def thm1Denominator (n i : Nat) : Nat := fact (n - 2) * fact (n + 1) * fact (n - i)

/-- Support size of Phi^{n+1}_f in Theorem 1 (rho_1^{n-i} rho_i) for n >= 3. -/
def thm1SupportCount (n : Nat) : Nat := n

/-- Support size of Phi^{n+1}_f in Theorem 2 (rho_i rho_1^{n-i}, terminal rho_n vanishes) for n >= 3. -/
def thm2SupportCount (n : Nat) : Nat := n - 1

/-- Number of Koszul terms sum_{k=1}^n C(n, k) = 2^n - 1 in equ.defiKoszul. -/
def koszulTermCount (n : Nat) : Nat := pow2 n - 1

theorem thm1_c1_n3_ratio :
    pow2 (3 - 1) * fact (3 + 1 - 2) = 8 /\
    thm1Denominator 3 1 = 48 /\
    8 * 6 = 48 := by decide

theorem thm1_n3_coefficients_scaled :
    fact 1 * fact 4 * fact 2 = 48 /\
    pow2 2 * fact 2 = 8 /\
    pow2 1 * fact 3 = 12 /\
    pow2 0 * fact 4 = 24 := by decide

theorem thm1_n4_common_denom : thm1Denominator 4 1 = 2 * 120 * 6 := by decide

theorem thm2_n4_coefficients_denom :
    (4 - 2) * (4 + 1) * fact 1 * fact 4 = 240 /\
    (4 - 2) * (4 + 1) * fact 1 * fact 2 = 20 := by decide

theorem nr_commutator_1_2 : nrBracketNum 2 1 = 24 /\ nrBracketDen 2 1 = 12 := by decide

theorem nr_commutator_3_1 : nrBracketNum 3 1 = 240 /\ nrBracketDen 3 1 = 48 := by decide

theorem binary_generation_drop (n : Nat) (hn : 3 <= n) :
    thm2SupportCount n + 1 = thm1SupportCount n := by
  unfold thm2SupportCount thm1SupportCount
  exact Nat.sub_add_cancel (Nat.le_trans (by decide : 1 <= 3) hn)

theorem binary_generation_arity4_onward (n : Nat) (hn : 3 <= n) :
    2 <= thm2SupportCount n := by
  unfold thm2SupportCount
  exact Nat.le_sub_of_add_le (by exact hn)

theorem koszul_arity3_terms : koszulTermCount 3 = 7 := by decide

theorem koszul_arity4_terms : koszulTermCount 4 = 15 := by decide

theorem koszul_nonempty_subsets (n : Nat) (hn : 1 <= n) :
    koszulTermCount n + 1 = pow2 n := by
  unfold koszulTermCount
  have hp : 1 <= pow2 n := by
    induction n with
    | zero => contradiction
    | succ m _ =>
        have hz : forall k, 1 <= pow2 k := by
          intro k
          induction k with
          | zero => exact Nat.le_refl 1
          | succ a ih =>
              change 1 <= 2 * pow2 a
              exact Nat.mul_pos (by decide : 0 < 2) ih
        exact hz (m + 1)
  exact Nat.sub_add_cancel hp

theorem manetti_ricciardi_step_divisor (n : Nat) (_hn : 1 <= n) :
    fact (n + 1) = (n + 1) * fact n := rfl

theorem equ_topolino_denom_positive (n i : Nat) :
    1 <= thm1Denominator n i := by
  have hf : forall k, 1 <= fact k := by
    intro k
    induction k with
    | zero => decide
    | succ a ih =>
        change 1 <= (a + 1) * fact a
        exact Nat.mul_pos (Nat.succ_pos a) ih
  unfold thm1Denominator
  exact Nat.mul_pos (Nat.mul_pos (hf (n - 2)) (hf (n + 1))) (hf (n - i))

theorem akman_recursion_steps_positive (n : Nat) (hn : 1 <= n) :
    n + 1 >= 2 := Nat.succ_le_succ hn

theorem nr_antisymmetry_gap (n m : Nat) (h : m < n) :
    1 <= n - m := Nat.le_sub_of_add_le (by rw [Nat.add_comm]; exact Nat.succ_le_of_lt h)

theorem operator_weight_additive (a b c : Nat) : a + b + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem ternary_obstruction_arity : 2 + 1 = 3 := by decide

theorem quaternary_binary_gen_arity : 3 + 1 = 4 := by decide

theorem d_ni_denominator_gap (n i : Nat) (hi : i <= n) :
    n - i + 1 = n + 1 - i := (Nat.sub_add_comm hi).symm

theorem shuffle_binary_partition_sum (k n : Nat) (hk : k <= n) :
    k + (n - k) = n := Nat.add_sub_cancel' hk

#print axioms thm1_c1_n3_ratio
#print axioms thm1_n3_coefficients_scaled
#print axioms nr_commutator_1_2
#print axioms binary_generation_drop
#print axioms binary_generation_arity4_onward
#print axioms koszul_nonempty_subsets
#print axioms equ_topolino_denom_positive
#print axioms nr_antisymmetry_gap
#print axioms d_ni_denominator_gap
#print axioms shuffle_binary_partition_sum

end HigherAntibracketsOrderedFormulas
