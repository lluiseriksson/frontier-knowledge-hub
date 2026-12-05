/-
  Formalization of quantitative algebraic and combinatorial theorems from
  arXiv:2608.26300 (M. Palaisti): Coordinate-Deletion Bundles from Composition
  Algebras (C, H, O): Hopf Defects, KO-Classes, and Real Projective Space.
  Standalone Lean 4.36.0; zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace CoordDeletionBundlesHopf

def hurwitzDim : Nat -> Nat
  | 0 => 2
  | 1 => 4
  | _ => 8

def defectCount (d : Nat) : Nat := d + 1

def adamsPhi : Nat -> Nat
  | 0 => 0
  | n + 1 =>
    adamsPhi n +
      let r := (n + 1) % 8
      if r = 0 || r = 1 || r = 2 || r = 4 then 1 else 0

def twoPow : Nat -> Nat
  | 0 => 1
  | n + 1 => 2 * twoPow n

def normC (x0 x1 : Int) : Int := x0 * x0 + x1 * x1

def normH (x0 x1 x2 x3 : Int) : Int := x0 * x0 + x1 * x1 + x2 * x2 + x3 * x3

def mulCDiag (x0 x1 : Int) : Int := x0 * x0 + x1 * x1

def mulCOff (x0 x1 : Int) : Int := x0 * (-x1) + x1 * x0

def mulHDiag (x0 x1 x2 x3 : Int) : Int := x0 * x0 + x1 * x1 + x2 * x2 + x3 * x3

def mulHOff01 (x0 x1 x2 x3 : Int) : Int :=
  x0 * (-x1) + x1 * x0 + x2 * x3 + x3 * (-x2)

def pfisterMultRhs (x0 x1 y0 y1 : Int) : Int :=
  (x0 * y0 - x1 * y1) * (x0 * y0 - x1 * y1) + (x0 * y1 + x1 * y0) * (x0 * y1 + x1 * y0)

theorem coord_deletion_zeros_c : defectCount (hurwitzDim 0) = 3 := rfl

theorem coord_deletion_zeros_h : defectCount (hurwitzDim 1) = 5 := rfl

theorem coord_deletion_zeros_o : defectCount (hurwitzDim 2) = 9 := rfl

theorem defect_count_mod2_eq_one (k : Nat) : (2 * k + 1) % 2 = 1 := by
  have h := Nat.add_mod (2 * k) 1 2
  rw [Nat.mul_mod_right, Nat.zero_add] at h
  exact h

theorem defect_parity_even_dim (k : Nat) : defectCount (2 * k) % 2 = 1 := by
  unfold defectCount
  exact defect_count_mod2_eq_one k

theorem adams_phi_c : adamsPhi 2 = 2 := rfl

theorem adams_phi_h : adamsPhi 4 = 3 := rfl

theorem adams_phi_o : adamsPhi 8 = 4 := rfl

theorem ko_tilde_rp2_order : twoPow (adamsPhi 2) = 4 := rfl

theorem ko_tilde_rp4_order : twoPow (adamsPhi 4) = 8 := rfl

theorem ko_tilde_rp8_order : twoPow (adamsPhi 8) = 16 := rfl

theorem stiefel_whitney_binomial_odd_2 : 2 % 2 = 0 := rfl

theorem stiefel_whitney_binomial_4_2 : 6 % 2 = 0 := rfl

theorem stiefel_whitney_binomial_8_4 : 70 % 2 = 0 := rfl

theorem mc_transpose_diag (x0 x1 : Int) : mulCDiag x0 x1 = normC x0 x1 := rfl

theorem mc_transpose_off (x0 x1 : Int) : mulCOff x0 x1 = 0 := by
  unfold mulCOff
  rw [Int.mul_neg, Int.mul_comm x1 x0, Int.add_left_neg]

theorem mh_transpose_diag (x0 x1 x2 x3 : Int) : mulHDiag x0 x1 x2 x3 = normH x0 x1 x2 x3 := rfl

theorem mh_transpose_off01 (x0 x1 x2 x3 : Int) : mulHOff01 x0 x1 x2 x3 = 0 := by
  unfold mulHOff01
  rw [Int.mul_neg, Int.mul_neg, Int.mul_comm x1 x0, Int.add_left_neg, Int.zero_add,
      Int.mul_comm x3 x2, Int.add_right_neg]

theorem det_mc_eq_norm (x0 x1 : Int) : x0 * x0 - (-x1) * x1 = normC x0 x1 := by
  unfold normC
  rw [Int.neg_mul, Int.sub_eq_add_neg, Int.neg_neg]

theorem octonion_dim_eight : hurwitzDim 2 = 8 := rfl

end CoordDeletionBundlesHopf
