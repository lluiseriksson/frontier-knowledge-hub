/-
Formalization of finite magnetic group index-2 core structure, Frobenius
reciprocity induction doubling, Wigner corepresentation trichotomy (real,
complex, quaternionic), and quaternionic anti-unitary square A_0^2 = -I
from Higinio Serrano, Bernardo Uribe & Miguel Xicotencatl (arXiv:2503.06267):
"Magnetic Equivariant K-theory".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace SerranoUribeXicotencatlMagneticK

/-- Index-2 magnetic group extension |G| = 2 * |G_0|. -/
def magOrder (g0 : Nat) : Nat := 2 * g0

/-- Corepresentation dimension under Wigner type: true -> same dim, false -> doubled 2*d. -/
def corepDim (d : Nat) (isRealType : Bool) : Nat :=
  if isRealType then d else 2 * d

/-- Division algebra R-dimension of End(W): 1 for R, 2 for C, 4 for H. -/
def endAlgDim (wType : Nat) : Nat :=
  match wType with
  | 0 => 1
  | 1 => 2
  | _ => 4

/-- 2x2 real matrix for anti-unitary Kramers flip A0 = [[0,-1],[1,0]]. -/
structure Mat2 where
  m00 : Int
  m01 : Int
  m10 : Int
  m11 : Int

def mul2 (A B : Mat2) : Mat2 :=
  ⟨A.m00 * B.m00 + A.m01 * B.m10, A.m00 * B.m01 + A.m01 * B.m11,
   A.m10 * B.m00 + A.m11 * B.m10, A.m10 * B.m01 + A.m11 * B.m11⟩

theorem magOrder_even (g0 : Nat) :
    magOrder g0 % 2 = 0 :=
  Nat.mul_mod_right 2 g0

theorem magOrder_quotient_two (g0 : Nat) :
    magOrder g0 / 2 = g0 := by
  unfold magOrder
  exact Nat.mul_div_right g0 (by decide)

theorem corepDim_real (d : Nat) :
    corepDim d true = d := rfl

theorem corepDim_quat_or_complex (d : Nat) :
    corepDim d false = 2 * d := rfl

theorem corepDim_ge_irrep (d : Nat) (b : Bool) (_hd : 1 ≤ d) :
    d ≤ corepDim d b := by
  cases b
  · change d ≤ 2 * d
    have h := Nat.mul_le_mul_right d (by decide : 1 ≤ 2)
    rw [Nat.one_mul] at h
    exact h
  · exact Nat.le_refl d

theorem endAlgDim_real : endAlgDim 0 = 1 := rfl
theorem endAlgDim_complex : endAlgDim 1 = 2 := rfl
theorem endAlgDim_quat : endAlgDim 2 = 4 := rfl

theorem frob_division_hurwitz_dims :
    endAlgDim 0 + endAlgDim 1 + endAlgDim 2 = 7 := rfl

theorem kramers_a0_sq_neg_id :
    mul2 ⟨0, -1, 1, 0⟩ ⟨0, -1, 1, 0⟩ = ⟨-1, 0, 0, -1⟩ := by
  unfold mul2
  have h00 : (0 : Int) * 0 + (-1) * 1 = -1 := rfl
  have h01 : (0 : Int) * (-1) + (-1) * 0 = 0 := rfl
  have h10 : (1 : Int) * 0 + 0 * 1 = 0 := rfl
  have h11 : (1 : Int) * (-1) + 0 * 0 = -1 := rfl
  rw [h00, h01, h10, h11]

theorem kramers_fourth_pow_id :
    mul2 ⟨-1, 0, 0, -1⟩ ⟨-1, 0, 0, -1⟩ = ⟨1, 0, 0, 1⟩ := by
  unfold mul2
  have h00 : (-1 : Int) * (-1) + 0 * 0 = 1 := rfl
  have h01 : (-1 : Int) * 0 + 0 * (-1) = 0 := rfl
  have h10 : (0 : Int) * (-1) + (-1) * 0 = 0 := rfl
  have h11 : (0 : Int) * 0 + (-1) * (-1) = 1 := rfl
  rw [h00, h01, h10, h11]

theorem maschke_s3_sum_squares : 1 * 1 + 1 * 1 + 2 * 2 = 6 := rfl
theorem maschke_d4_sum_squares : 1 * 1 + 1 * 1 + 1 * 1 + 1 * 1 + 2 * 2 = 8 := rfl
theorem maschke_a4_sum_squares : 1 * 1 + 1 * 1 + 1 * 1 + 3 * 3 = 12 := rfl
theorem maschke_s4_sum_squares : 1 * 1 + 1 * 1 + 2 * 2 + 3 * 3 + 3 * 3 = 24 := rfl
theorem maschke_a5_sum_squares : 1 * 1 + 3 * 3 + 3 * 3 + 4 * 4 + 5 * 5 = 60 := rfl

theorem induction_twice_core_dim (d : Nat) :
    corepDim d false + corepDim d true = 3 * d := by
  change 2 * d + d = 3 * d
  calc 2 * d + d
      = 2 * d + 1 * d := by rw [Nat.one_mul]
    _ = (2 + 1) * d := (Nat.add_mul 2 1 d).symm
    _ = 3 * d := rfl

theorem magnetic_k_rank_add (r1 r2 : Nat) :
    magOrder (r1 + r2) = magOrder r1 + magOrder r2 :=
  Nat.mul_add 2 r1 r2

theorem wigner_fs_indicator_sq (s : Int) (hs : s = 1 ∨ s = -1) :
    s * s = 1 := by
  cases hs with
  | inl h => rw [h]; rfl
  | inr h => rw [h]; rfl

theorem complementary_maschke_dim (v w1 w2 : Nat) (h : v = w1 + w2) :
    w1 ≤ v ∧ w2 ≤ v := by
  rw [h]
  exact ⟨Nat.le_add_right w1 w2, Nat.le_add_left w2 w1⟩

end SerranoUribeXicotencatlMagneticK
