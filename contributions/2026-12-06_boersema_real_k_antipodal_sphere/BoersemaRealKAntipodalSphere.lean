/-
  Formalization of algebraic & K-theoretic structures from Jeffrey L. Boersema,
  "The real K-Theory of the Sphere with the Antipodal Involution" (arXiv:2506.16612).
  Zero external imports, zero sorry, zero non-constructive axioms.
-/

namespace BoersemaRealKAntipodalSphere

/-- 2x2 matrix over Int used for symplectic unitary translation w = [[0,1],[-1,0]]. -/
structure M2 where
  a : Int
  b : Int
  c : Int
  d : Int
  deriving DecidableEq

def mMul (x y : M2) : M2 :=
  ⟨x.a * y.a + x.b * y.c, x.a * y.b + x.b * y.d,
   x.c * y.a + x.d * y.c, x.c * y.b + x.d * y.d⟩

def mTr (x : M2) : M2 := ⟨x.a, x.c, x.b, x.d⟩
def mNeg (x : M2) : M2 := ⟨-x.a, -x.b, -x.c, -x.d⟩
def mI2 : M2 := ⟨1, 0, 0, 1⟩
def wSymp : M2 := ⟨0, 1, -1, 0⟩

/-- Symplectic involution x^# = w^T x^Tr w on M_2. -/
def mSharp (x : M2) : M2 := mMul (mMul (mTr wSymp) (mTr x)) wSymp

/-- KO_n(R) Betti / Z_2-torsion pair modulo 8. -/
def koR (n : Nat) : Nat × Nat :=
  match n % 8 with
  | 0 => (1, 0)
  | 1 => (0, 1)
  | 2 => (0, 1)
  | 4 => (1, 0)
  | _ => (0, 0)

/-- Theorem fS^d (d >= 2): KO_n(S^d_a) = KO_n(R) (+) KO_{n + d + 2}(R). -/
def koAntipodal (d n : Nat) : Nat × Nat :=
  let (z1, t1) := koR n
  let (z2, t2) := koR (n + d + 2)
  (z1 + z2, t1 + t2)

theorem w_sq_neg_id : mMul wSymp wSymp = mNeg mI2 := by decide

theorem w_tr_neg_w : mTr wSymp = mNeg wSymp := by decide

theorem w_sharp_neg_w : mSharp wSymp = mNeg wSymp := by decide

theorem m_sharp_formula (x : M2) :
    mSharp x = ⟨x.d, -x.b, -x.c, x.a⟩ := by
  cases x
  simp only [mSharp, mTr, wSymp, mMul]
  simp only [Int.zero_mul, Int.mul_zero, Int.zero_add, Int.add_zero,
             Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem m_sharp_invol (x : M2) : mSharp (mSharp x) = x := by
  cases x
  rw [m_sharp_formula, m_sharp_formula]
  simp [Int.neg_neg]

theorem m_sharp_eq_w_tr_wstar (x : M2) :
    mSharp x = mMul (mMul wSymp (mTr x)) (mTr wSymp) := by
  cases x
  rw [m_sharp_formula]
  simp only [mMul, mTr, wSymp, Int.zero_mul, Int.mul_zero, Int.zero_add,
             Int.add_zero, Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem m_tr_from_sharp_1 (x : M2) :
    mTr x = mMul (mMul wSymp (mSharp x)) (mTr wSymp) := by
  cases x
  rw [m_sharp_formula]
  simp only [mMul, mTr, wSymp, Int.zero_mul, Int.mul_zero, Int.neg_zero,
             Int.zero_add, Int.add_zero, Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem m_tr_from_sharp_2 (x : M2) :
    mTr x = mMul (mMul (mTr wSymp) (mSharp x)) wSymp := by
  cases x
  rw [m_sharp_formula]
  simp only [mMul, mTr, wSymp, Int.zero_mul, Int.mul_zero, Int.neg_zero,
             Int.zero_add, Int.add_zero, Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem m_sharp_antimul (x y : M2) :
    mSharp (mMul x y) = mMul (mSharp y) (mSharp x) := by
  cases x with | mk a1 b1 c1 d1 =>
  cases y with | mk a2 b2 c2 d2 =>
  rw [m_sharp_formula, m_sharp_formula, m_sharp_formula]
  simp only [mMul]
  have ha : c1 * b2 + d1 * d2 = d2 * d1 + -b2 * -c1 := by
    rw [Int.neg_mul_neg, Int.add_comm (d2 * d1) (b2 * c1), Int.mul_comm c1 b2, Int.mul_comm d1 d2]
  have hb : -(a1 * b2 + b1 * d2) = d2 * -b1 + -b2 * a1 := by
    rw [Int.neg_add, Int.mul_neg, Int.neg_mul, Int.add_comm (-(a1 * b2)) (-(b1 * d2))]
    rw [Int.mul_comm d2 b1, Int.mul_comm b2 a1]
  have hc : -(c1 * a2 + d1 * c2) = -c2 * d1 + a2 * -c1 := by
    rw [Int.neg_add, Int.neg_mul, Int.mul_neg, Int.add_comm (-(c1 * a2)) (-(d1 * c2))]
    rw [Int.mul_comm c2 d1, Int.mul_comm a2 c1]
  have hd : a1 * a2 + b1 * c2 = -c2 * -b1 + a2 * a1 := by
    rw [Int.neg_mul_neg, Int.add_comm (c2 * b1) (a2 * a1), Int.mul_comm a1 a2, Int.mul_comm b1 c2]
  rw [ha, hb, hc, hd]

theorem m_tr_invol (x : M2) : mTr (mTr x) = x := by
  cases x; rfl

theorem ko_r_period8 (n : Nat) : koR (n + 8) = koR n := by
  simp [koR, Nat.add_mod_right]

theorem ko_antipodal_period8 (d n : Nat) :
    koAntipodal d (n + 8) = koAntipodal d n := by
  simp only [koAntipodal, ko_r_period8]
  have hm : n + 8 + d + 2 = (n + d + 2) + 8 := by
    rw [Nat.add_right_comm n 8 d, Nat.add_right_comm (n + d) 8 2]
  rw [hm, ko_r_period8]

theorem ko_antipodal_d2_n0 : koAntipodal 2 0 = (2, 0) := by decide
theorem ko_antipodal_d2_n1 : koAntipodal 2 1 = (0, 1) := by decide
theorem ko_antipodal_d2_n4 : koAntipodal 2 4 = (2, 0) := by decide
theorem ko_antipodal_d2_n6 : koAntipodal 2 6 = (0, 1) := by decide
theorem ko_antipodal_d3_n0 : koAntipodal 3 0 = (1, 0) := by decide
theorem ko_antipodal_d3_n3 : koAntipodal 3 3 = (1, 0) := by decide
theorem ko_antipodal_d4_n0 : koAntipodal 4 0 = (1, 0) := by decide
theorem ko_antipodal_d4_n2 : koAntipodal 4 2 = (1, 1) := by decide

end BoersemaRealKAntipodalSphere
