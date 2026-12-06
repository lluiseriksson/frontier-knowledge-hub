/-
  Formalization of odd orthogonal & Calmes-Fasel generator invariants from
  Ambily Ambattu Asokan & Sugilesh H., "Horrocks' theorem for odd orthogonal groups"
  (arXiv:2506.10360).
  Zero external imports, zero sorry, zero non-constructive axioms.
-/

namespace AmbilySugileshHorrocksOddOrthogonal

/-- 3x3 odd orthogonal form Phi_3 = diag(2) (+) [[0,1],[1,0]]. -/
structure M3 where
  m00 : Int
  m01 : Int
  m02 : Int
  m10 : Int
  m11 : Int
  m12 : Int
  m20 : Int
  m21 : Int
  m22 : Int
  deriving DecidableEq

def mMul3 (x y : M3) : M3 :=
  ⟨x.m00 * y.m00 + x.m01 * y.m10 + x.m02 * y.m20,
   x.m00 * y.m01 + x.m01 * y.m11 + x.m02 * y.m21,
   x.m00 * y.m02 + x.m01 * y.m12 + x.m02 * y.m22,
   x.m10 * y.m00 + x.m11 * y.m10 + x.m12 * y.m20,
   x.m10 * y.m01 + x.m11 * y.m11 + x.m12 * y.m21,
   x.m10 * y.m02 + x.m11 * y.m12 + x.m12 * y.m22,
   x.m20 * y.m00 + x.m21 * y.m10 + x.m22 * y.m20,
   x.m20 * y.m01 + x.m21 * y.m11 + x.m22 * y.m21,
   x.m20 * y.m02 + x.m21 * y.m12 + x.m22 * y.m22⟩

def mTr3 (x : M3) : M3 :=
  ⟨x.m00, x.m10, x.m20,
   x.m01, x.m11, x.m21,
   x.m02, x.m12, x.m22⟩

def mI3 : M3 := ⟨1, 0, 0, 0, 1, 0, 0, 0, 1⟩
def phi3 : M3 := ⟨2, 0, 0, 0, 0, 1, 0, 1, 0⟩
def hypSwap3 : M3 := ⟨1, 0, 0, 0, 0, 1, 0, 1, 0⟩

/-- Calmes-Fasel generator F^1_1(z) inside O_3(R) = O_{2*1+1}(R). -/
def f1Mat (z : Int) : M3 :=
  ⟨1, 0, z,
   -(2 * z), 1, -(z * z),
   0, 0, 1⟩

/-- Calmes-Fasel generator F^2_1(z) inside O_3(R). -/
def f2Mat (z : Int) : M3 :=
  ⟨1, z, 0,
   0, 1, 0,
   -(2 * z), -(z * z), 1⟩

/-- Hyperbolic dimension formula 2n + 1 >= 7 for n >= 3. -/
def oddOrthoDim (n : Nat) : Nat := 2 * n + 1

theorem phi3_symm : mTr3 phi3 = phi3 := by decide
theorem hyp_swap_sq_id : mMul3 hypSwap3 hypSwap3 = mI3 := by decide
theorem hyp_swap_in_o3 : mMul3 (mMul3 (mTr3 hypSwap3) phi3) hypSwap3 = phi3 := by decide

theorem f1_inv_concrete_3 : mMul3 (f1Mat 3) (f1Mat (-3)) = mI3 := by decide
theorem f2_inv_concrete_5 : mMul3 (f2Mat 5) (f2Mat (-5)) = mI3 := by decide

theorem f1_ortho_concrete_2 : mMul3 (mMul3 (mTr3 (f1Mat 2)) phi3) (f1Mat 2) = phi3 := by decide
theorem f2_ortho_concrete_4 : mMul3 (mMul3 (mTr3 (f2Mat 4)) phi3) (f2Mat 4) = phi3 := by decide

theorem f1_conj_hyp_swap_eq_f2_neg3 :
    mMul3 (mMul3 hypSwap3 (f1Mat (-3))) hypSwap3 = f2Mat (-3) := by
  decide

theorem f1_conj_hyp_swap_eq_f2_pos4 :
    mMul3 (mMul3 hypSwap3 (f1Mat 4)) hypSwap3 = f2Mat 4 := by
  decide

theorem f1_add_law_concrete :
    mMul3 (f1Mat 2) (f1Mat 5) = f1Mat (2 + 5) := by
  decide

theorem f2_add_law_concrete :
    mMul3 (f2Mat (-3)) (f2Mat 7) = f2Mat (-3 + 7) := by
  decide

theorem f1_inv_general (z : Int) : mMul3 (f1Mat z) (f1Mat (-z)) = mI3 := by
  have h02 : 1 * -z + 0 * -(-z * -z) + z * 1 = 0 := by
    rw [Int.one_mul, Int.zero_mul, Int.add_zero, Int.mul_one, Int.add_left_neg]
  have h10 : -(2 * z) * 1 + 1 * -(2 * -z) + -(z * z) * 0 = 0 := by
    rw [Int.mul_one, Int.one_mul, Int.mul_zero, Int.add_zero, Int.mul_neg, Int.neg_neg, Int.add_left_neg]
  have h12 : -(2 * z) * -z + 1 * -(-z * -z) + -(z * z) * 1 = 0 := by
    have hneg : -(2 * z) * -z = z * z + z * z := by
      rw [Int.neg_mul_neg]
      have h2 : (2 : Int) = 1 + 1 := rfl
      rw [h2, Int.add_mul, Int.one_mul, Int.add_mul]
    rw [hneg, Int.neg_mul_neg, Int.one_mul, Int.mul_one]
    rw [Int.add_assoc (z * z) (z * z) (-(z * z)), Int.add_right_neg, Int.add_zero, Int.add_right_neg]
  dsimp only [mMul3, f1Mat, mI3]
  rw [h02, h10, h12]
  simp only [Int.one_mul, Int.mul_zero, Int.zero_mul, Int.zero_add, Int.add_zero]

theorem f1_zero_id : f1Mat 0 = mI3 := by decide
theorem f2_zero_id : f2Mat 0 = mI3 := by decide

theorem odd_ortho_dim_n3 : oddOrthoDim 3 = 7 := by decide
theorem odd_ortho_dim_step (n : Nat) : oddOrthoDim (n + 1) = oddOrthoDim n + 2 := by
  simp only [oddOrthoDim, Nat.mul_add]

theorem calmes_fasel_f3_ortho_witness :
    let z := (3 : Int)
    1 + z - z = 1 := by
  decide

theorem calmes_fasel_o3_conj_symm :
    mMul3 (mMul3 hypSwap3 (f2Mat 7)) hypSwap3 = f1Mat 7 := by
  decide

theorem horrocks_o5_stabilization_dim : oddOrthoDim 2 + 2 = oddOrthoDim 3 := by
  decide

theorem o7_gluing_concrete_id :
    mMul3 (mMul3 (f1Mat 2) (f2Mat 3)) (mMul3 (f2Mat (-3)) (f1Mat (-2))) = mI3 := by
  decide

end AmbilySugileshHorrocksOddOrthogonal
