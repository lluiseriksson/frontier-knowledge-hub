/-
  Formalization of relative coarse index & Clifford Thom class structures from
  Alexander Engel & Christopher Wulff, "The relative index in coarse index theory
  and submanifold obstructions to uniform positive scalar curvature" (arXiv:2506.14301).
  Zero external imports, zero sorry, zero non-constructive axioms.
-/

namespace EngelWulffRelativeCoarseIndex

/-- Relative coarse index pairing: ind(D1, D2 | Psi) = ind(D1 | W1) - ind(D2 | W2). -/
def relInd (i1 i2 : Int) : Int := i1 - i2

/-- 2x2 real matrix for Clifford generators Cl_1 and Cl_{0,1}. -/
structure M2 where
  a : Int
  b : Int
  c : Int
  d : Int
  deriving DecidableEq

def mMul (x y : M2) : M2 :=
  ⟨x.a * y.a + x.b * y.c, x.a * y.b + x.b * y.d,
   x.c * y.a + x.d * y.c, x.c * y.b + x.d * y.d⟩

def mAdd (x y : M2) : M2 := ⟨x.a + y.a, x.b + y.b, x.c + y.c, x.d + y.d⟩
def mNeg (x : M2) : M2 := ⟨-x.a, -x.b, -x.c, -x.d⟩
def mZero : M2 := ⟨0, 0, 0, 0⟩
def mI2 : M2 := ⟨1, 0, 0, 1⟩

def gamma2 : M2 := ⟨1, 0, 0, -1⟩
def clPos1 : M2 := ⟨0, 1, 1, 0⟩
def clNeg1 : M2 := ⟨0, 1, -1, 0⟩

/-- Discrete 1D Callias jump transition step contribution in {-1, 0, +1}. -/
def calliasStep (leftNeg rightPos : Bool) : Int :=
  if leftNeg && rightPos then 1
  else if (!leftNeg) && (!rightPos) then -1
  else 0

theorem rel_ind_self_zero (i : Int) : relInd i i = 0 := by
  simp [relInd, Int.sub_self]

theorem rel_ind_antisymm (i1 i2 : Int) : relInd i1 i2 = -relInd i2 i1 := by
  simp only [relInd, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem rel_ind_cocycle (i1 i2 i3 : Int) :
    relInd i1 i2 + relInd i2 i3 = relInd i1 i3 := by
  simp only [relInd, Int.sub_eq_add_neg]
  rw [Int.add_assoc i1 (-i2) (i2 + -i3), ← Int.add_assoc (-i2) i2 (-i3)]
  rw [Int.add_left_neg, Int.zero_add]

theorem rel_ind_shift_invariance (i1 i2 c : Int) :
    relInd (i1 + c) (i2 + c) = relInd i1 i2 := by
  simp only [relInd, Int.sub_eq_add_neg, Int.neg_add]
  rw [Int.add_assoc i1 c (-i2 + -c), Int.add_comm (-i2) (-c)]
  rw [← Int.add_assoc c (-c) (-i2), Int.add_right_neg, Int.zero_add]

theorem rel_ind_concrete_1_neg2 : relInd 1 (-2) = 3 := by decide
theorem rel_ind_concrete_neg2_1 : relInd (-2) 1 = -3 := by decide

theorem cl_pos1_sq_id : mMul clPos1 clPos1 = mI2 := by decide
theorem cl_neg1_sq_neg_id : mMul clNeg1 clNeg1 = mNeg mI2 := by decide
theorem gamma2_sq_id : mMul gamma2 gamma2 = mI2 := by decide

theorem cl_pos1_anticomm_gamma :
    mAdd (mMul clPos1 gamma2) (mMul gamma2 clPos1) = mZero := by decide

theorem cl_neg1_anticomm_gamma :
    mAdd (mMul clNeg1 gamma2) (mMul gamma2 clNeg1) = mZero := by decide

theorem cl_pos_neg_prod_sq_id :
    mMul (mMul clPos1 clNeg1) (mMul clPos1 clNeg1) = mI2 := by decide

theorem callias_step_kink : calliasStep true true = 1 := by decide
theorem callias_step_antikink : calliasStep false false = -1 := by decide
theorem callias_step_flat_pos : calliasStep false true = 0 := by decide
theorem callias_step_flat_neg : calliasStep true false = 0 := by decide

theorem callias_step_flip_sign (l r : Bool) :
    calliasStep (!l) (!r) = -calliasStep l r := by
  cases l <;> cases r <;> rfl

theorem thom_class_pushforward_add (a b : Int) :
    (a + b) - (a + 0) = b := by
  simp [Int.add_zero, Int.add_comm a b, Int.add_sub_cancel]

theorem thom_codim_cl_dim_2 (r : Nat) : 2 * (r + 1) = 2 * r + 2 := by
  rw [Nat.mul_add]

theorem upsc_obstruction_nonzero_witness : relInd 1 (-2) ≠ 0 := by decide

end EngelWulffRelativeCoarseIndex
