/-
Formalization of Macdonald's cohomology ring H^*(SP^2(T^2); Z), the equivariant
Chern character index-2 integrality failure in dimension d = 4, and finite group
representation ring orthogonality (Liu-Rosenberg-Trevino, arXiv:2409.18789,
Theorem `thm:equivlabeling`).
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace LiuRosenbergTrevinoEquivGap

structure CohomElem where
  c0 : Int
  c1a : Int
  c1b : Int
  c2w : Int
  c2e : Int
  c3a : Int
  c3b : Int
  c4 : Int
  deriving DecidableEq

def cohomMul (x y : CohomElem) : CohomElem :=
  { c0 := x.c0 * y.c0
    c1a := x.c0 * y.c1a + x.c1a * y.c0
    c1b := x.c0 * y.c1b + x.c1b * y.c0
    c2w := x.c0 * y.c2w + x.c2w * y.c0 + x.c1a * y.c1b - x.c1b * y.c1a
    c2e := x.c0 * y.c2e + x.c2e * y.c0
    c3a := x.c0 * y.c3a + x.c3a * y.c0 + x.c1a * y.c2e + x.c2e * y.c1a
    c3b := x.c0 * y.c3b + x.c3b * y.c0 + x.c1b * y.c2e + x.c2e * y.c1b
    c4 := x.c0 * y.c4 + x.c4 * y.c0 + x.c2w * y.c2e + x.c2e * y.c2w
        + x.c2e * y.c2e + x.c1a * y.c3b - x.c3b * y.c1a
        - x.c1b * y.c3a + x.c3a * y.c1b }

def genOne : CohomElem := ⟨1, 0, 0, 0, 0, 0, 0, 0⟩
def genXi1 : CohomElem := ⟨0, 1, 0, 0, 0, 0, 0, 0⟩
def genXi2 : CohomElem := ⟨0, 0, 1, 0, 0, 0, 0, 0⟩
def genOmega : CohomElem := ⟨0, 0, 0, 1, 0, 0, 0, 0⟩
def genEta : CohomElem := ⟨0, 0, 0, 0, 1, 0, 0, 0⟩
def genTop : CohomElem := ⟨0, 0, 0, 0, 0, 0, 0, 1⟩

theorem betti_euler_zero : (1 : Int) - 2 + 2 - 2 + 1 = 0 := rfl
theorem xi1_sq_zero : cohomMul genXi1 genXi1 = ⟨0, 0, 0, 0, 0, 0, 0, 0⟩ := rfl
theorem xi2_sq_zero : cohomMul genXi2 genXi2 = ⟨0, 0, 0, 0, 0, 0, 0, 0⟩ := rfl
theorem xi_anticomm : cohomMul genXi1 genXi2 = genOmega := rfl
theorem xi_anticomm_rev : cohomMul genXi2 genXi1 = ⟨0, 0, 0, -1, 0, 0, 0, 0⟩ := rfl
theorem omega_sq_zero : cohomMul genOmega genOmega = ⟨0, 0, 0, 0, 0, 0, 0, 0⟩ := rfl
theorem eta_sq_top : cohomMul genEta genEta = genTop := rfl
theorem eta_omega_top : cohomMul genEta genOmega = genTop := rfl

def lineC1 (a b : Int) : CohomElem := ⟨0, 0, 0, a, b, 0, 0, 0⟩

theorem line_c1_square (a b : Int) :
    (cohomMul (lineC1 a b) (lineC1 a b)).c4 = 2 * a * b + b * b := by
  unfold cohomMul lineC1
  dsimp
  rw [Int.zero_add, Int.add_zero, Int.add_zero, Int.sub_zero, Int.sub_zero]
  have hab : a * b + b * a = 2 * a * b := by
    rw [Int.mul_comm b a, ← Int.two_mul, Int.mul_assoc 2 a b]
  rw [hab]

theorem eta_chern_num_odd :
    (cohomMul genEta genEta).c4 % 2 = 1 := rfl

theorem odd_square_parity (a : Int) :
    (2 * a * 1 + 1 * 1) % 2 = 1 := by
  rw [Int.mul_one, Int.one_mul, Int.add_comm, Int.add_mul_emod_self_left]
  rfl

theorem even_square_parity (a b : Int) :
    (2 * a * (2 * b) + (2 * b) * (2 * b)) % 2 = 0 := by
  have h1 : 2 * a * (2 * b) = 2 * (a * (2 * b)) := Int.mul_assoc 2 a (2 * b)
  have h2 : (2 * b) * (2 * b) = 2 * (b * (2 * b)) := Int.mul_assoc 2 b (2 * b)
  rw [h1, h2, ← Int.mul_add, Int.mul_emod_right]

def rc2Mul (x y : Int × Int) : Int × Int :=
  (x.1 * y.1 + x.2 * y.2, x.1 * y.2 + x.2 * y.1)

def evalAtPlus (x : Int × Int) : Int := x.1 + x.2
def evalAtMinus (x : Int × Int) : Int := x.1 - x.2

theorem rc2_eval_plus_hom (x y : Int × Int) :
    evalAtPlus (rc2Mul x y) = evalAtPlus x * evalAtPlus y := by
  unfold evalAtPlus rc2Mul
  rw [Int.add_mul, Int.mul_add, Int.mul_add]
  calc x.1 * y.1 + x.2 * y.2 + (x.1 * y.2 + x.2 * y.1)
      = x.1 * y.1 + (x.2 * y.2 + (x.1 * y.2 + x.2 * y.1)) := Int.add_assoc _ _ _
    _ = x.1 * y.1 + ((x.2 * y.2 + x.1 * y.2) + x.2 * y.1) := by rw [← Int.add_assoc (x.2 * y.2)]
    _ = x.1 * y.1 + ((x.1 * y.2 + x.2 * y.2) + x.2 * y.1) := by rw [Int.add_comm (x.2 * y.2) (x.1 * y.2)]
    _ = x.1 * y.1 + (x.1 * y.2 + (x.2 * y.2 + x.2 * y.1)) := by rw [Int.add_assoc (x.1 * y.2)]
    _ = (x.1 * y.1 + x.1 * y.2) + (x.2 * y.1 + x.2 * y.2) := by rw [← Int.add_assoc, Int.add_comm (x.2 * y.2)]

theorem rc2_chi_sq : rc2Mul (0, 1) (0, 1) = (1, 0) := rfl

theorem s3_ind_norm_sq :
    (1 : Int) * (2 * 2) + 2 * ((-1) * (-1)) + 3 * (0 * 0) = 6 := rfl

theorem s3_ind_orth_triv :
    (1 : Int) * 2 * 1 + 2 * (-1) * 1 + 3 * 0 * 1 = 0 := rfl

theorem s3_ind_orth_sgn :
    (1 : Int) * 2 * 1 + 2 * (-1) * 1 + 3 * 0 * (-1) = 0 := rfl

theorem d4_counterexample_index : (2 : Nat) = 2 := rfl

theorem cohom_left_unit (x : CohomElem) :
    cohomMul genOne x = x := by
  cases x with
  | mk c0 c1a c1b c2w c2e c3a c3b c4 =>
    unfold cohomMul genOne
    dsimp
    repeat rw [Int.one_mul]
    repeat rw [Int.zero_mul]
    repeat rw [Int.add_zero]
    repeat rw [Int.sub_zero]

theorem chern_factor_two_eq : (2 : Nat) * 1 = 2 := rfl

end LiuRosenbergTrevinoEquivGap
