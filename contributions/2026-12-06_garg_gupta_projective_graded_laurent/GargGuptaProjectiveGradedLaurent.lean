/-
  Formalization of algebraic structures from Diksha Garg & Anjan Gupta,
  "On Projective modules over graded R-subalgebras of R[X, 1/X]"
  (arXiv:2506.18826).
  Zero external imports, zero sorry, zero non-constructive axioms.
-/

namespace GargGuptaProjectiveGradedLaurent

/-- Rank stability thresholds from Theorems 1, 2, 3 of Garg-Gupta:
    Theorem 1: max(3, d + 2) for unimodular rows Um_n(A, I);
    Theorem 2: max(2, d + 1) for cancellation on A (+) P. -/
def unimodBound : Nat -> Nat
  | 0 => 3
  | d + 1 => d + 3

def cancelBound : Nat -> Nat
  | 0 => 2
  | d + 1 => d + 2

/-- Extended Rees grading admissibility: dx >= dt for positive dt; unconstrained for dt <= 0. -/
def inExtRees (dx dt : Int) : Bool :=
  if dt <= 0 then true else dx >= dt

/-- Positive Rees grading admissibility: dt >= 0 and dx >= dt. -/
def inPosRees (dx dt : Int) : Bool :=
  (dt >= 0) && (dx >= dt)

/-- Relative 2x2 matrix [[a, b], [c, d]]. -/
structure Mat2 where
  a : Int
  b : Int
  c : Int
  d : Int
  deriving DecidableEq

def det2 (M : Mat2) : Int := M.a * M.d - M.b * M.c
def trace2 (M : Mat2) : Int := M.a + M.d

def idMat2 : Mat2 := ⟨1, 0, 0, 1⟩
def elem12 (y : Int) : Mat2 := ⟨1, y, 0, 1⟩
def elem21 (y : Int) : Mat2 := ⟨1, 0, y, 1⟩
def conj2 (x y : Int) : Mat2 := ⟨1 - x * y, y, -(x * x * y), 1 + x * y⟩

theorem unimod_bound_dim0 : unimodBound 0 = 3 := by rfl
theorem unimod_bound_dim1 : unimodBound 1 = 3 := by rfl
theorem unimod_bound_dim2 : unimodBound 2 = 4 := by rfl
theorem unimod_bound_dim3 : unimodBound 3 = 5 := by rfl

theorem cancel_bound_dim0 : cancelBound 0 = 2 := by rfl
theorem cancel_bound_dim1 : cancelBound 1 = 2 := by rfl
theorem cancel_bound_dim2 : cancelBound 2 = 3 := by rfl

theorem unimod_ge_three (d : Nat) : unimodBound d >= 3 := by
  cases d with
  | zero => exact Nat.le_refl 3
  | succ k => exact Nat.le_add_left 3 k

theorem unimod_equals_cancel_plus_one (d : Nat) : unimodBound d = cancelBound d + 1 := by
  cases d <;> rfl

theorem id_det_one : det2 idMat2 = 1 := by decide
theorem elem12_det_one (y : Int) : det2 (elem12 y) = 1 := by simp [det2, elem12]
theorem elem21_det_one (y : Int) : det2 (elem21 y) = 1 := by simp [det2, elem21]
theorem elem12_trace_two : trace2 (elem12 5) = 2 := by decide

theorem conj2_trace_two (x y : Int) : trace2 (conj2 x y) = 2 := by
  simp [trace2, conj2, Int.sub_eq_add_neg, Int.add_assoc]
  rw [Int.add_comm (-(x * y)) (1 + x * y), Int.add_assoc 1 (x * y) (-(x * y))]
  rw [Int.add_right_neg, Int.add_zero]
  rfl

theorem conj2_det_concrete_pos : det2 (conj2 3 5) = 1 := by decide
theorem conj2_det_concrete_neg : det2 (conj2 (-2) 7) = 1 := by decide

theorem conj2_det_one (x y : Int) : det2 (conj2 x y) = 1 := by
  have h1 : (1 - x * y) * (1 + x * y) = 1 - (x * y) * (x * y) := by
    rw [Int.mul_add, Int.mul_one, Int.sub_mul, Int.one_mul]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.add_assoc 1 (-(x * y)) ((x * y) + -((x * y) * (x * y)))]
    rw [← Int.add_assoc (-(x * y)) (x * y) (-((x * y) * (x * y)))]
    rw [Int.add_left_neg, Int.zero_add]
  have h2 : y * -(x * x * y) = -((x * y) * (x * y)) := by
    rw [Int.mul_neg]
    have hm : y * (x * x * y) = (x * y) * (x * y) := by
      rw [Int.mul_comm y (x * x * y)]
      rw [Int.mul_assoc x x y, Int.mul_assoc x (x * y) y]
      rw [Int.mul_comm (x * y) y, ← Int.mul_assoc x y (x * y)]
    rw [hm]
  simp only [det2, conj2]
  rw [h1, h2]
  simp only [Int.sub_eq_add_neg, Int.neg_neg]
  rw [Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem pos_rees_identity : inPosRees 0 0 = true := by decide
theorem ext_rees_neg_t_concrete : inExtRees (-3) (-2) = true := by decide
theorem ext_rees_pos_t_bound : inExtRees 3 2 = true ∧ inExtRees 1 2 = false := by decide

end GargGuptaProjectiveGradedLaurent
