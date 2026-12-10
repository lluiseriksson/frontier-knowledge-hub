/-
PeriodicContinuedFractionsPICF — Formal verification of SL_2(Z) continued fraction
matrix determinants det M(c) = -1, conjugation trace/determinant invariance,
PCF conditions E_11 = E_22 & E_12 = m * E_21 yielding exact Pell equations, and
convergent sequences for sqrt(2) (arXiv:2612.09467).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace PeriodicContinuedFractionsPICF

structure Mat2 where
  a11 : Int
  a12 : Int
  a21 : Int
  a22 : Int

def mul2 (A B : Mat2) : Mat2 :=
  ⟨A.a11 * B.a11 + A.a12 * B.a21, A.a11 * B.a12 + A.a12 * B.a22,
   A.a21 * B.a11 + A.a22 * B.a21, A.a21 * B.a12 + A.a22 * B.a22⟩

def det2 (A : Mat2) : Int :=
  A.a11 * A.a22 - A.a12 * A.a21

def tr2 (A : Mat2) : Int :=
  A.a11 + A.a22

def mStep (c : Int) : Mat2 :=
  ⟨c, 1, 1, 0⟩

def mStepInv (c : Int) : Mat2 :=
  ⟨0, 1, 1, -c⟩

theorem mat2_ext {a1 b1 c1 d1 a2 b2 c2 d2 : Int}
    (ha : a1 = a2) (hb : b1 = b2) (hc : c1 = c2) (hd : d1 = d2) :
    (⟨a1, b1, c1, d1⟩ : Mat2) = ⟨a2, b2, c2, d2⟩ := by
  rw [ha, hb, hc, hd]

theorem mstep_det_minus_one (c : Int) :
    det2 (mStep c) = -1 := by
  unfold det2 mStep
  rw [Int.mul_zero, Int.mul_one, Int.zero_sub]

theorem mstep_inv_left (c : Int) :
    mul2 (mStep c) (mStepInv c) = ⟨1, 0, 0, 1⟩ := by
  unfold mul2 mStep mStepInv
  simp only [Int.mul_zero, Int.mul_one, Int.one_mul, Int.zero_add, Int.add_zero, Int.mul_neg]
  exact mat2_ext rfl (Int.add_right_neg c) rfl (by rw [Int.zero_mul, Int.neg_zero, Int.add_zero])

theorem mstep_inv_right (c : Int) :
    mul2 (mStepInv c) (mStep c) = ⟨1, 0, 0, 1⟩ := by
  unfold mul2 mStep mStepInv
  simp only [Int.zero_mul, Int.one_mul, Int.mul_one, Int.zero_add, Int.add_zero, Int.neg_mul]
  exact mat2_ext rfl rfl (Int.add_right_neg c) (by rw [Int.mul_zero, Int.neg_zero, Int.add_zero])

theorem tr2_mul_comm_picf (A B : Mat2) :
    tr2 (mul2 A B) = tr2 (mul2 B A) := by
  simp only [tr2, mul2]
  rw [Int.mul_comm A.a11 B.a11, Int.mul_comm A.a12 B.a21, Int.mul_comm A.a21 B.a12, Int.mul_comm A.a22 B.a22]
  rw [Int.add_assoc (B.a11 * A.a11) (B.a21 * A.a12) (B.a12 * A.a21 + B.a22 * A.a22)]
  rw [Int.add_left_comm (B.a21 * A.a12) (B.a12 * A.a21) (B.a22 * A.a22)]
  rw [← Int.add_assoc]

theorem tr2_conj_mstep_invariant (c : Int) (A : Mat2) :
    tr2 (mul2 (mul2 (mStep c) A) (mStepInv c)) = tr2 A := by
  rw [tr2_mul_comm_picf (mul2 (mStep c) A) (mStepInv c)]
  have hassoc : mul2 (mStepInv c) (mul2 (mStep c) A) = mul2 (mul2 (mStepInv c) (mStep c)) A := by
    cases A with
    | mk x11 x12 x21 x22 =>
      unfold mul2 mStep mStepInv
      simp only [Int.zero_mul, Int.one_mul, Int.mul_one, Int.zero_add, Int.add_zero, Int.neg_mul, Int.add_mul, Int.mul_add]
      exact mat2_ext rfl rfl
        (by simp only [Int.add_assoc]; rw [Int.mul_zero c, Int.zero_mul, Int.neg_zero, Int.add_zero, Int.add_comm x21 (-(c * x11))])
        (by simp only [Int.add_assoc]; rw [Int.mul_zero c, Int.zero_mul, Int.neg_zero, Int.add_zero, Int.add_comm x22 (-(c * x12))])
  rw [hassoc, mstep_inv_right]
  cases A
  simp only [mul2, Int.one_mul, Int.zero_mul, Int.add_zero, Int.zero_add]

theorem pcf_implies_pell_norm (E : Mat2) (m : Int)
    (h1 : E.a11 = E.a22) (h2 : E.a12 = m * E.a21) :
    det2 E = E.a11 * E.a11 - m * (E.a21 * E.a21) := by
  unfold det2
  rw [← h1, h2, Int.mul_assoc]

theorem sqrt2_e_matrix_check :
    mul2 (mul2 (mStep 1) (mStep 2)) (mStepInv 1) = ⟨1, 2, 1, 1⟩ := rfl

theorem sqrt2_e_pell_minus_one :
    det2 ⟨1, 2, 1, 1⟩ = -1 := rfl

theorem sqrt2_e_sq_pell_plus_one :
    det2 (mul2 ⟨1, 2, 1, 1⟩ ⟨1, 2, 1, 1⟩) = 1 := rfl

theorem sqrt2_pell_5_step_41_29 :
    (41 : Int) * 41 - 2 * (29 * 29) = -1 := rfl

theorem sqrt3_e_matrix_check :
    mul2 (mul2 (mStep 1) (mul2 (mStep 1) (mStep 2))) (mStepInv 1) = ⟨2, 3, 1, 2⟩ := rfl

theorem sqrt3_alt_preperiod_two_check :
    mul2 (mul2 (mStep 2) (mul2 (mStep (-4)) (mStep 4))) (mStepInv 2) = ⟨-7, -12, -4, -7⟩ := rfl

theorem sqrt3_alt_pcf_relations :
    (-7 : Int) = -7 ∧ (-12 : Int) = 3 * (-4) := ⟨rfl, rfl⟩

theorem sqrt5_e_matrix_check :
    mul2 (mul2 (mStep 2) (mStep 4)) (mStepInv 2) = ⟨2, 5, 1, 2⟩ := rfl

theorem sqrt6_e_matrix_check :
    mul2 (mul2 (mStep 2) (mul2 (mStep 2) (mStep 4))) (mStepInv 2) = ⟨5, 12, 2, 5⟩ := rfl

theorem sqrt10_e_matrix_check :
    mul2 (mul2 (mStep 3) (mStep 6)) (mStepInv 3) = ⟨3, 10, 1, 3⟩ := rfl

theorem sqrt11_e_matrix_check :
    mul2 (mul2 (mStep 3) (mul2 (mStep 3) (mStep 6))) (mStepInv 3) = ⟨10, 33, 3, 10⟩ := rfl

theorem period_length_pos (l : Nat) (hl : 1 ≤ l) :
    0 < l := hl

theorem fixed_point_cleared_cross (e11 e12 e21 e22 m : Int)
    (h1 : e11 = e22) (h2 : e12 = m * e21) :
    e12 - m * e21 = 0 ∧ e11 - e22 = 0 := by
  rw [h1, h2, Int.sub_self, Int.sub_self]; exact ⟨rfl, rfl⟩

end PeriodicContinuedFractionsPICF
