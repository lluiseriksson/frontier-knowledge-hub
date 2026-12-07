namespace EulerLieAlgebrasSectionRings

def eulerBracketCoeff (m n : Int) : Int :=
  n - m

def jacobiScalar (a b c : Int) : Int :=
  (b - a) * (c - (a + b)) + (c - b) * (a - (b + c)) + (a - c) * (b - (c + a))

def veroneseDegree (d m : Nat) : Nat :=
  d * m

def equalDegreeWitness (m : Nat) : Nat :=
  3 * m

def eulerDegreeEigenvalue (m : Nat) : Int :=
  eulerBracketCoeff 0 (m : Int)

theorem euler_coeff_diag_zero (m : Int) :
    eulerBracketCoeff m m = 0 := by
  unfold eulerBracketCoeff
  exact Int.sub_self m

theorem euler_coeff_antisymm (m n : Int) :
    eulerBracketCoeff m n + eulerBracketCoeff n m = 0 := by
  unfold eulerBracketCoeff
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [← Int.add_assoc (n + -m) m (-n), Int.add_assoc n (-m) m,
      Int.add_left_neg, Int.add_zero, Int.add_right_neg]

theorem euler_degree_eigenvalue_exact (m : Nat) :
    eulerDegreeEigenvalue m = (m : Int) := by
  unfold eulerDegreeEigenvalue eulerBracketCoeff
  exact Int.sub_zero (m : Int)

theorem veronese_degree_add (d m n : Nat) :
    veroneseDegree d (m + n) = veroneseDegree d m + veroneseDegree d n := by
  unfold veroneseDegree
  exact Nat.mul_add d m n

theorem veronese_degree_compose (d1 d2 m : Nat) :
    veroneseDegree d1 (veroneseDegree d2 m) = veroneseDegree (d1 * d2) m := by
  unfold veroneseDegree
  exact (Nat.mul_assoc d1 d2 m).symm

theorem veronese_bracket_coeff_scale (d : Int) (m n : Int) :
    eulerBracketCoeff (d * m) (d * n) = d * eulerBracketCoeff m n := by
  unfold eulerBracketCoeff
  exact (Int.mul_sub d n m).symm

theorem veronese_one_identity (m : Nat) :
    veroneseDegree 1 m = m := by
  unfold veroneseDegree
  exact Nat.one_mul m

theorem veronese_positive_monotone (d m n : Nat) (h : m <= n) :
    veroneseDegree d m <= veroneseDegree d n := by
  unfold veroneseDegree
  exact Nat.mul_le_mul_left d h

theorem equal_degree_aux_sum (m : Nat) :
    m + equalDegreeWitness m = 4 * m := by
  unfold equalDegreeWitness
  change m + 3 * m = 4 * m
  have h1 : 1 * m + 3 * m = (1 + 3) * m := (Nat.add_mul 1 3 m).symm
  rw [Nat.one_mul] at h1
  exact h1

theorem equal_degree_bracket_nonzero (m : Nat) (hm : 1 <= m) :
    2 <= (equalDegreeWitness m - m : Nat) := by
  unfold equalDegreeWitness
  have hsub : 3 * m - m = 2 * m := by
    have h1 : 3 * m = 2 * m + 1 * m := Nat.add_mul 2 1 m
    rw [Nat.one_mul] at h1
    rw [h1, Nat.add_sub_cancel]
  rw [hsub]
  exact Nat.mul_le_mul_left 2 hm

theorem jacobi_scalar_witness_012 :
    jacobiScalar 0 1 2 = 0 := by decide

theorem jacobi_scalar_witness_123 :
    jacobiScalar 1 2 3 = 0 := by decide

theorem jacobi_scalar_witness_235 :
    jacobiScalar 2 3 5 = 0 := by decide

theorem jacobi_scalar_witness_neg :
    jacobiScalar (-1) 2 4 = 0 := by decide

theorem diff_mul_sum_squares (x y : Int) :
    (x - y) * (y + x) = x * x - y * y := by
  rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm x y]
  rw [Int.sub_eq_add_neg, Int.neg_add, ← Int.add_assoc (y * x + x * x) (-(y * y)) (-(y * x))]
  rw [Int.add_comm (y * x) (x * x), Int.add_assoc (x * x) (y * x) (-(y * y)),
      Int.add_comm (x * x + (y * x + -(y * y))) (-(y * x))]
  rw [← Int.add_assoc (-(y * x)) (x * x) (y * x + -(y * y)),
      Int.add_comm (-(y * x)) (x * x),
      Int.add_assoc (x * x) (-(y * x)) (y * x + -(y * y)),
      ← Int.add_assoc (-(y * x)) (y * x) (-(y * y)),
      Int.add_left_neg, Int.zero_add, Int.sub_eq_add_neg]

theorem cyclic_diff_sum_zero (u v w : Int) :
    (u - v) + (v - w) + (w - u) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [← Int.add_assoc (u + -v) v (-w), Int.add_assoc u (-v) v, Int.add_left_neg, Int.add_zero]
  rw [Int.add_assoc u (-w) (w + -u), ← Int.add_assoc (-w) w (-u), Int.add_left_neg, Int.zero_add]
  exact Int.add_right_neg u

theorem hilbert_ci_deg_sum :
    1 + 2 + 2 + 1 = 6 := by decide

theorem hom_twist_degree_invariant (d : Nat) :
    eulerBracketCoeff (d : Int) (d : Int) = 0 :=
  euler_coeff_diag_zero (d : Int)

theorem scroll_quadric_degree_double (a : Nat) :
    2 * a = a + a := by
  have h : 2 * a = (1 + 1) * a := rfl
  rw [h, Nat.add_mul, Nat.one_mul]

theorem scroll_quartic_degree_four (a : Nat) :
    4 * a = 2 * (2 * a) := by
  rw [← Nat.mul_assoc]

end EulerLieAlgebrasSectionRings
