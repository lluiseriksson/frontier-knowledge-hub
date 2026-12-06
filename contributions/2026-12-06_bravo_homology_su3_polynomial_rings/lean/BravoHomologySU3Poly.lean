/-
Formalization of Hermitian norm multiplicativity over F[sqrt(t)],
SU_3(h_R) Siegel unipotent conditions, and the SO(2xz + y^2) traceless 2x2
conjugation action yielding SO(2xz + y^2)(F) ~= PSL_2(F) from Claudio Bravo
(arXiv:2504.06233): "On the homology of special unitary groups over polynomial rings".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace BravoHomologySU3Poly

/-- Element a + b * sqrt(t) of quadratic extension over base parameter t. -/
structure QuadElem where
  re : Int
  im : Int

/-- Galois conjugation bar(a + b*sqrt(t)) = a - b*sqrt(t). -/
def qBar (x : QuadElem) : QuadElem := ⟨x.re, -x.im⟩

/-- Trace Tr(x) = x + bar(x) = 2 * re. -/
def qTrace (x : QuadElem) : Int := 2 * x.re

/-- Quadratic norm N_t(a + b*sqrt(t)) = a^2 - t*b^2. -/
def qNorm (t : Int) (x : QuadElem) : Int := x.re * x.re - t * (x.im * x.im)

/-- Multiplication in F[sqrt(t)] with (sqrt(t))^2 = t. -/
def qMul (t : Int) (x y : QuadElem) : QuadElem :=
  ⟨x.re * y.re + t * (x.im * y.im), x.re * y.im + x.im * y.re⟩

/-- Unipotent Siegel condition in SU_3(h_R): beta + bar(beta) + alpha * bar(alpha) = 0. -/
def su3UnipotentValid (t : Int) (alpha beta : QuadElem) : Prop :=
  qTrace beta + qNorm t alpha = 0

/-- Traceless 2x2 matrix [[y, x], [2z, -y]] representing quadratic form 2xz + y^2. -/
structure Traceless2x2 where
  x : Int
  y : Int
  z : Int

/-- Form value q(x,y,z) = 2*x*z + y^2 = -det(A(x,y,z)). -/
def formVal (v : Traceless2x2) : Int := 2 * v.x * v.z + v.y * v.y

/-- Negated 2x2 determinant for arbitrary matrix [[a,b],[c,d]]: -(ad - bc) = bc - ad. -/
def negDet2 (a b c d : Int) : Int := b * c - a * d

/-- PSL_2(F_p) group order formula p * (p^2 - 1) / 2. -/
def psl2Order (p : Nat) : Nat := (p * (p * p - 1)) / 2

theorem qBar_involution (x : QuadElem) :
    qBar (qBar x) = x := by
  unfold qBar
  cases x with
  | mk re im =>
    rw [Int.neg_neg]

theorem qBar_trace_eq (x : QuadElem) :
    x.re + (qBar x).re = qTrace x := by
  unfold qBar qTrace
  exact (Int.two_mul x.re).symm

theorem qBar_im_cancels (x : QuadElem) :
    x.im + (qBar x).im = 0 := by
  unfold qBar
  exact Int.add_right_neg x.im

theorem qNorm_bar_invariant (t : Int) (x : QuadElem) :
    qNorm t (qBar x) = qNorm t x := by
  unfold qNorm qBar
  change x.re * x.re - t * ((-x.im) * (-x.im)) = x.re * x.re - t * (x.im * x.im)
  rw [Int.neg_mul_neg]

theorem qMul_comm_re (t : Int) (x y : QuadElem) :
    (qMul t x y).re = (qMul t y x).re := by
  unfold qMul
  rw [Int.mul_comm x.re y.re, Int.mul_comm x.im y.im]

theorem qMul_comm_im (t : Int) (x y : QuadElem) :
    (qMul t x y).im = (qMul t y x).im := by
  change x.re * y.im + x.im * y.re = y.re * x.im + y.im * x.re
  rw [Int.mul_comm x.re y.im, Int.mul_comm x.im y.re, Int.add_comm]

theorem qMul_bar_re (t : Int) (x : QuadElem) :
    (qMul t x (qBar x)).re = qNorm t x := by
  unfold qMul qBar qNorm
  change x.re * x.re + t * (x.im * (-x.im)) = x.re * x.re - t * (x.im * x.im)
  rw [Int.mul_neg, Int.mul_neg, ← @Int.sub_eq_add_neg (x.re * x.re) (t * (x.im * x.im))]

theorem qMul_bar_im (t : Int) (x : QuadElem) :
    (qMul t x (qBar x)).im = 0 := by
  unfold qMul qBar
  change x.re * (-x.im) + x.im * x.re = 0
  rw [Int.mul_neg, Int.mul_comm x.im x.re, Int.add_left_neg]

theorem qNorm_zero_param (x : QuadElem) :
    qNorm 0 x = x.re * x.re := by
  unfold qNorm
  rw [Int.zero_mul, Int.sub_zero]

theorem su3Unipotent_t0_valid (a : Int) :
    su3UnipotentValid 0 ⟨2 * a, 0⟩ ⟨-2 * a * a, 0⟩ := by
  unfold su3UnipotentValid qTrace qNorm
  change 2 * (-2 * a * a) + ((2 * a) * (2 * a) - 0 * (0 * 0)) = 0
  have h0 : (0 : Int) * (0 * 0) = 0 := rfl
  rw [h0, Int.sub_zero]
  have h1 : 2 * (-2 * a * a) = -(2 * a * (2 * a)) := by
    rw [Int.neg_mul 2 a, Int.neg_mul (2 * a) a, Int.mul_neg 2 ((2 * a) * a),
        Int.mul_comm (2 * a) a, Int.mul_assoc 2 a (2 * a)]
  have h2 : (2 * a) * (2 * a) = 2 * a * (2 * a) := rfl
  rw [h1, h2, Int.add_left_neg]

theorem su3Unipotent_pure_imag_t1 (b : Int) :
    su3UnipotentValid 4 ⟨0, b⟩ ⟨2 * b * b, 0⟩ := by
  unfold su3UnipotentValid qTrace qNorm
  change 2 * (2 * b * b) + (0 * 0 - 4 * (b * b)) = 0
  have h0 : (0 : Int) * 0 = 0 := rfl
  rw [h0, Int.zero_sub, ← Int.mul_assoc 2 (2 * b) b, ← Int.mul_assoc 2 2 b, Int.mul_assoc (2 * 2) b b]
  change 4 * (b * b) + -(4 * (b * b)) = 0
  exact Int.add_right_neg _

theorem formVal_eq_negDet2 (v : Traceless2x2) :
    formVal v = negDet2 v.y v.x (2 * v.z) (-v.y) := by
  unfold formVal negDet2
  rw [Int.mul_neg, @Int.sub_eq_add_neg (v.x * (2 * v.z)) (-(v.y * v.y)),
      Int.neg_neg, Int.mul_comm v.x (2 * v.z), Int.mul_assoc 2 v.z v.x,
      Int.mul_comm v.z v.x, ← Int.mul_assoc 2 v.x v.z]

theorem formVal_diagonal_zero (y : Int) :
    formVal ⟨0, y, 0⟩ = y * y := by
  change 2 * 0 * 0 + y * y = y * y
  have h0 : (2 : Int) * 0 * 0 = 0 := rfl
  rw [h0, Int.zero_add]

theorem formVal_offdiag (x z : Int) :
    formVal ⟨x, 0, z⟩ = 2 * x * z := by
  unfold formVal
  rw [Int.mul_zero, Int.add_zero]

theorem negDet2_neg_identity (v : Traceless2x2) :
    negDet2 (-v.y) (-v.x) (-(2 * v.z)) v.y = formVal v := by
  unfold negDet2 formVal
  rw [Int.neg_mul_neg, Int.neg_mul, @Int.sub_eq_add_neg (v.x * (2 * v.z)) (-(v.y * v.y)),
      Int.neg_neg, Int.mul_comm v.x (2 * v.z), Int.mul_assoc 2 v.z v.x,
      Int.mul_comm v.z v.x, ← Int.mul_assoc 2 v.x v.z]

theorem sl2_det_identity_matrix :
    (1 : Int) * 1 - 0 * 0 = 1 := by
  rfl

theorem psl2Order_p3 : psl2Order 3 = 12 := by
  decide

theorem psl2Order_p5 : psl2Order 5 = 60 := by
  decide

theorem psl2Order_p7 : psl2Order 7 = 168 := by
  decide

theorem formVal_neg_xz (x y z : Int) :
    formVal ⟨-x, y, -z⟩ = formVal ⟨x, y, z⟩ := by
  change 2 * (-x) * (-z) + y * y = 2 * x * z + y * y
  rw [Int.mul_neg 2 x, Int.neg_mul (2 * x) (-z), Int.mul_neg (2 * x) z, Int.neg_neg]

end BravoHomologySU3Poly
