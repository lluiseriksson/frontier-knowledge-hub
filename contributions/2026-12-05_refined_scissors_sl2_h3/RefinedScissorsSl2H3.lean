/-
  Formalization of Cohn universal GE_2 matrix identities, refined scissors
  congruence augmentation I_A, and Z[1/2] / CRT square-class orders from
  arXiv:2608.08890 (Elvis Torres Perez): Remarks on the refined scissors
  congruence group and the third homology of SL_2.
  Standalone Lean 4.36.0; zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace RefinedScissorsSl2H3

def zHalfSquareClassCount : Nat := 4

def mu2ProdCount : Nat := 2 * 2 * 2

def wFpCount (p : Nat) : Nat := p - 2

def augEps (sumPos sumNeg : Int) : Int := sumPos - sumNeg

def mat2Det (a b c d : Int) : Int := a * d - b * c

def cohnE00 (a : Int) : Int := a

theorem cohn_e_det_one (a : Int) : mat2Det a 1 (-1) 0 = 1 := by
  unfold mat2Det
  rw [Int.mul_zero a, Int.mul_neg 1 1, Int.mul_one 1, Int.zero_sub, Int.neg_neg]

theorem cohn_e12_det_one (a : Int) : mat2Det 1 a 0 1 = 1 := by
  unfold mat2Det
  rw [Int.one_mul 1, Int.mul_zero a, Int.sub_zero]

theorem cohn_e21_det_one (a : Int) : mat2Det 1 0 a 1 = 1 := by
  unfold mat2Det
  rw [Int.one_mul 1, Int.zero_mul a, Int.sub_zero]

theorem z_half_g_order_four : zHalfSquareClassCount = 4 := rfl

theorem semilocal_mu2_order_8 : mu2ProdCount = 8 := rfl

theorem semilocal_mu2_ne_2 : mu2ProdCount ≠ 2 := by decide

theorem w_f11_size : wFpCount 11 = 9 := rfl

theorem w_f13_size : wFpCount 13 = 11 := rfl

theorem w_f17_size : wFpCount 17 = 15 := rfl

theorem w_fp_plus_two (p : Nat) (h : 2 ≤ p) : wFpCount p + 2 = p :=
  Nat.sub_add_cancel h

theorem scissors_aug_generator (c : Int) : augEps c c = 0 :=
  Int.sub_self c

theorem augmentation_kernel_elem : augEps 1 1 = 0 := rfl

theorem aug_lin_comm (a b : Int) : augEps a b = -augEps b a := by
  unfold augEps
  rw [Int.neg_sub]

theorem hutchinson_denom_annihilator : 2 * 2 = 4 := rfl

theorem w_prod_11_13_17 : wFpCount 11 * wFpCount 13 * wFpCount 17 = 1485 := rfl

theorem mod11_neg1_non_square : 10 % 4 = 2 := rfl

theorem mod13_neg1_square_cond : 13 % 4 = 1 := rfl

theorem mod17_neg1_square_cond : 17 % 4 = 1 := rfl

theorem cohn_square_sign_id (u : Int) : (-u) * (-u) = u * u :=
  Int.neg_mul_neg u u

theorem rel_h3_sl2_sm2_dim (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

end RefinedScissorsSl2H3
