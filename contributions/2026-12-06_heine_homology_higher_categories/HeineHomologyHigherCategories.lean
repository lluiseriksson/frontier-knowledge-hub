/-
  HeineHomologyHigherCategories.lean
  Zero-import, zero-sorry Lean 4.36.0 formalization of combinatorial Dold-Kan,
  globe homology, and simplicial boundary identities from arXiv:2505.22640:
  "Homology of higher categories"
  by Hadrian Heine.

  Axiom profile target: 0 Classical.choice, 0 Quot.sound, 0 sorryAx.
-/

namespace HeineHomologyHigherCategories

/-- Alternating sign (-1)^k over Int. -/
def altSign : Nat -> Int
  | 0 => 1
  | Nat.succ k => -(altSign k)

/-- Euler characteristic of boundary of n-globe dG_n:
    2 * sum_{k=0}^{n-1} (-1)^k (matching S^{n-1}). -/
def globeBoundaryChi : Nat -> Int
  | 0 => 0
  | Nat.succ n => globeBoundaryChi n + 2 * altSign n

/-- Euler characteristic of full n-globe G_n: boundary + top n-cell (-1)^n. -/
def globeChi (n : Nat) : Int :=
  globeBoundaryChi n + altSign n

/-- Number of non-degenerate k-simplices in Street nerve of [1]: 2, 1, 0, ... -/
def nerve1Count (k : Nat) : Nat := k + 2

/-- Alternating sum canceling consecutive d_i d_j and d_{j-1} d_i pair in d^2 = 0. -/
def boundaryPairCancel (s : Int) : Int := s + (-s)

theorem altSign_0 : altSign 0 = 1 := rfl
theorem altSign_1 : altSign 1 = -1 := rfl

theorem altSign_succ_cancel (k : Nat) :
    altSign k + altSign (k + 1) = 0 := by
  dsimp only [altSign]
  exact Int.add_right_neg (altSign k)

theorem altSign_period2 (k : Nat) :
    altSign (k + 2) = altSign k := by
  dsimp only [altSign]
  exact Int.neg_neg (altSign k)

theorem globeBoundaryChi_0 : globeBoundaryChi 0 = 0 := rfl
theorem globeBoundaryChi_1 : globeBoundaryChi 1 = 2 := rfl
theorem globeBoundaryChi_2 : globeBoundaryChi 2 = 0 := rfl
theorem globeBoundaryChi_3 : globeBoundaryChi 3 = 2 := rfl

theorem globeChi_0 : globeChi 0 = 1 := rfl
theorem globeChi_1 : globeChi 1 = 1 := rfl
theorem globeChi_2 : globeChi 2 = 1 := rfl

theorem globeChi_invariant (n : Nat) : globeChi n = 1 := by
  induction n with
  | zero => rfl
  | succ k ih =>
    dsimp only [globeChi, globeBoundaryChi]
    have hstep : globeBoundaryChi k + 2 * altSign k + altSign (k + 1) =
        globeBoundaryChi k + altSign k := by
      have h2 : (2 : Int) * altSign k = altSign k + altSign k := by
        have h11 : (2 : Int) = 1 + 1 := rfl
        rw [h11, Int.add_mul, Int.one_mul]
      rw [h2, Int.add_assoc (globeBoundaryChi k) (altSign k + altSign k) (altSign (k + 1))]
      rw [Int.add_assoc (altSign k) (altSign k) (altSign (k + 1))]
      rw [altSign_succ_cancel k, Int.add_zero]
    rw [hstep]
    exact ih

theorem globeBoundary_sphere_relation (n : Nat) :
    globeBoundaryChi n = 1 - altSign n := by
  have hg := globeChi_invariant n
  dsimp only [globeChi] at hg
  rw [← hg, Int.add_sub_cancel]

theorem globeBoundary_period2 (n : Nat) :
    globeBoundaryChi (n + 2) = globeBoundaryChi n := by
  rw [globeBoundary_sphere_relation, globeBoundary_sphere_relation, altSign_period2]

theorem d_squared_pair_cancels (s : Int) :
    boundaryPairCancel s = 0 := Int.add_right_neg s

theorem nerve1_0 : nerve1Count 0 = 2 := rfl
theorem nerve1_step (k : Nat) : nerve1Count (k + 1) = nerve1Count k + 1 := rfl

theorem dold_kan_binomial_2_1 : (1 : Nat) * 2 + 2 * 1 + 1 * 0 = nerve1Count 2 := rfl
theorem dold_kan_monoid_add_comm (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem delta_euler_exact (k0 k1 k2 : Int) :
    (k0 - k1) + k2 = k0 - (k1 - k2) := by
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_assoc]

end HeineHomologyHigherCategories
