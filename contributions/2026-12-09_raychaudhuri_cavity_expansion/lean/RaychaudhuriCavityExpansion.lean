/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11093
  Lobos & Pantig — Raychaudhuri Expansion & Shear Scalar Decomposition
  (20 theorems, Init-only).
-/

namespace RaychaudhuriCavityExpansion

def rayTheta (lr lt : Int) : Int := lr + 2 * lt

def rayShearSq (lr lt : Int) : Int := (lr - lt) * (lr - lt)

def rayNormSq (lr lt : Int) : Int := lr * lr + 2 * (lt * lt)

theorem ray_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem ray_u_norm_id (e f : Int) : e * e - (e * e - f) = f := by
  rw [@Int.sub_eq_add_neg (e * e) (e * e - f), @Int.sub_eq_add_neg (e * e) f]
  rw [@Int.neg_add (e * e) (-f), Int.neg_neg, <- Int.add_assoc (e * e) (-(e * e)) f]
  rw [Int.add_right_neg, Int.zero_add]

theorem ray_theta_sq_expand (lr lt : Int) :
    rayTheta lr lt * rayTheta lr lt = (lr * lr + 4 * (lt * lt)) + 4 * (lr * lt) := by
  unfold rayTheta
  rw [Int.add_mul lr (2 * lt) (lr + 2 * lt), Int.mul_add lr lr (2 * lt), Int.mul_add (2 * lt) lr (2 * lt)]
  have h1 : lr * (2 * lt) = 2 * (lr * lt) := by
    rw [<- Int.mul_assoc lr 2 lt, Int.mul_comm lr 2, Int.mul_assoc 2 lr lt]
  have h2 : (2 * lt) * lr = 2 * (lr * lt) := by
    rw [Int.mul_assoc 2 lt lr, Int.mul_comm lt lr]
  have h3 : (2 * lt) * (2 * lt) = 4 * (lt * lt) := by
    rw [Int.mul_assoc 2 lt (2 * lt), Int.mul_comm lt (2 * lt), Int.mul_assoc 2 lt lt, <- Int.mul_assoc 2 2 (lt * lt)]
    rfl
  have h4 : 2 * (lr * lt) + 2 * (lr * lt) = 4 * (lr * lt) := by
    have ht : (2 : Int) + 2 = 4 := rfl
    rw [<- Int.add_mul 2 2 (lr * lt), ht]
  rw [h1, h2, h3]
  rw [Int.add_assoc (lr * lr) (2 * (lr * lt)) (2 * (lr * lt) + 4 * (lt * lt))]
  rw [<- Int.add_assoc (2 * (lr * lt)) (2 * (lr * lt)) (4 * (lt * lt)), h4]
  rw [Int.add_comm (4 * (lr * lt)) (4 * (lt * lt)), <- Int.add_assoc (lr * lr) (4 * (lt * lt)) (4 * (lr * lt))]

theorem ray_shear2_expand (lr lt : Int) :
    2 * rayShearSq lr lt = (2 * (lr * lr) + 2 * (lt * lt)) - 4 * (lr * lt) := by
  unfold rayShearSq
  rw [Int.sub_mul lr lt (lr - lt), Int.mul_sub lr lr lt, Int.mul_sub lt lr lt, Int.mul_comm lt lr]
  rw [@Int.sub_eq_add_neg (lr * lr) (lr * lt), @Int.sub_eq_add_neg (lr * lt) (lt * lt)]
  rw [@Int.sub_eq_add_neg (lr * lr + -(lr * lt)) (lr * lt + -(lt * lt)), @Int.neg_add (lr * lt) (-(lt * lt)), Int.neg_neg]
  rw [Int.add_assoc (lr * lr) (-(lr * lt)) (-(lr * lt) + lt * lt), <- Int.add_assoc (-(lr * lt)) (-(lr * lt)) (lt * lt)]
  rw [Int.add_comm (-(lr * lt) + -(lr * lt)) (lt * lt), <- Int.add_assoc (lr * lr) (lt * lt) (-(lr * lt) + -(lr * lt))]
  rw [<- @Int.neg_add (lr * lt) (lr * lt), <- Int.two_mul (lr * lt), <- @Int.sub_eq_add_neg (lr * lr + lt * lt) (2 * (lr * lt))]
  rw [Int.mul_sub 2 (lr * lr + lt * lt) (2 * (lr * lt)), Int.mul_add 2 (lr * lr) (lt * lt)]
  rw [<- Int.mul_assoc 2 2 (lr * lt)]
  rfl

theorem ray_shear_decomp (lr lt : Int) :
    rayTheta lr lt * rayTheta lr lt + 2 * rayShearSq lr lt = 3 * rayNormSq lr lt := by
  rw [ray_theta_sq_expand, ray_shear2_expand]
  rw [@Int.sub_eq_add_neg (2 * (lr * lr) + 2 * (lt * lt)) (4 * (lr * lt))]
  rw [Int.add_comm (2 * (lr * lr) + 2 * (lt * lt)) (-(4 * (lr * lt)))]
  rw [Int.add_assoc (lr * lr + 4 * (lt * lt)) (4 * (lr * lt)) (-(4 * (lr * lt)) + (2 * (lr * lr) + 2 * (lt * lt)))]
  rw [<- Int.add_assoc (4 * (lr * lt)) (-(4 * (lr * lt))) (2 * (lr * lr) + 2 * (lt * lt))]
  rw [Int.add_right_neg, Int.zero_add]
  rw [Int.add_assoc (lr * lr) (4 * (lt * lt)) (2 * (lr * lr) + 2 * (lt * lt))]
  rw [Int.add_comm (4 * (lt * lt)) (2 * (lr * lr) + 2 * (lt * lt))]
  rw [Int.add_assoc (2 * (lr * lr)) (2 * (lt * lt)) (4 * (lt * lt))]
  rw [<- Int.add_assoc (lr * lr) (2 * (lr * lr)) (2 * (lt * lt) + 4 * (lt * lt))]
  have h3a : lr * lr + 2 * (lr * lr) = 3 * (lr * lr) := by
    have ht : (3 : Int) = 1 + 2 := rfl
    rw [ht, Int.add_mul 1 2 (lr * lr), Int.one_mul]
  have h6b : 2 * (lt * lt) + 4 * (lt * lt) = 3 * (2 * (lt * lt)) := by
    have ht1 : (2 : Int) + 4 = 6 := rfl
    have ht2 : (3 : Int) * 2 = 6 := rfl
    rw [<- Int.add_mul 2 4 (lt * lt), ht1, <- Int.mul_assoc 3 2 (lt * lt), ht2]
  rw [h3a, h6b, <- Int.mul_add 3 (lr * lr) (2 * (lt * lt))]
  rfl

theorem ray_cauchy_bound (lr lt : Int) :
    rayTheta lr lt * rayTheta lr lt <= 3 * rayNormSq lr lt := by
  rw [<- ray_shear_decomp lr lt]
  have hs : 0 <= 2 * rayShearSq lr lt :=
    Int.mul_nonneg (by decide : (0 : Int) <= 2) (ray_sq_nonneg (lr - lt))
  have h := Int.add_le_add_left hs (rayTheta lr lt * rayTheta lr lt)
  rw [Int.add_zero] at h
  exact h

theorem ray_shear_nonneg (lr lt : Int) : 0 <= rayShearSq lr lt :=
  ray_sq_nonneg (lr - lt)

theorem ray_normSq_nonneg (lr lt : Int) : 0 <= rayNormSq lr lt :=
  Int.add_nonneg (ray_sq_nonneg lr) (Int.mul_nonneg (by decide : (0 : Int) <= 2) (ray_sq_nonneg lt))

theorem ray_isotropic_shear_zero (l : Int) : rayShearSq l l = 0 := by
  unfold rayShearSq
  rw [Int.sub_self, Int.mul_zero]

theorem ray_isotropic_theta (l : Int) : rayTheta l l = 3 * l := by
  unfold rayTheta
  have ht : (3 : Int) = 1 + 2 := rfl
  rw [ht, Int.add_mul 1 2 l, Int.one_mul]

theorem ray_isotropic_eq (l : Int) :
    rayTheta l l * rayTheta l l = 3 * rayNormSq l l := by
  have h := ray_shear_decomp l l
  rw [ray_isotropic_shear_zero l, Int.mul_zero, Int.add_zero] at h
  exact h

theorem rayTheta_neg (lr lt : Int) : rayTheta (-lr) (-lt) = -(rayTheta lr lt) := by
  unfold rayTheta
  rw [Int.mul_neg 2 lt, <- @Int.neg_add lr (2 * lt)]

theorem rayShearSq_neg (lr lt : Int) : rayShearSq (-lr) (-lt) = rayShearSq lr lt := by
  unfold rayShearSq
  rw [@Int.sub_eq_add_neg (-lr) (-lt), <- @Int.neg_add lr (-lt), Int.neg_mul_neg, <- @Int.sub_eq_add_neg lr lt]

theorem rayNormSq_neg (lr lt : Int) : rayNormSq (-lr) (-lt) = rayNormSq lr lt := by
  unfold rayNormSq
  rw [Int.neg_mul_neg lr lr, Int.neg_mul_neg lt lt]

theorem rayTheta_add (lr1 lt1 lr2 lt2 : Int) :
    rayTheta (lr1 + lr2) (lt1 + lt2) = rayTheta lr1 lt1 + rayTheta lr2 lt2 := by
  unfold rayTheta
  rw [Int.mul_add 2 lt1 lt2, Int.add_assoc lr1 lr2 (2 * lt1 + 2 * lt2), Int.add_comm lr2 (2 * lt1 + 2 * lt2)]
  rw [Int.add_assoc (2 * lt1) (2 * lt2) lr2, Int.add_comm (2 * lt2) lr2, <- Int.add_assoc lr1 (2 * lt1) (lr2 + 2 * lt2)]

theorem rayShearSq_scale (c lr lt : Int) :
    rayShearSq (c * lr) (c * lt) = c * c * rayShearSq lr lt := by
  unfold rayShearSq
  rw [<- Int.mul_sub c lr lt]
  rw [Int.mul_assoc c (lr - lt) (c * (lr - lt)), Int.mul_comm (lr - lt) (c * (lr - lt))]
  rw [Int.mul_assoc c (lr - lt) (lr - lt), <- Int.mul_assoc c c ((lr - lt) * (lr - lt))]

theorem rayTheta_scale (c lr lt : Int) : rayTheta (c * lr) (c * lt) = c * rayTheta lr lt := by
  unfold rayTheta
  rw [<- Int.mul_assoc 2 c lt, Int.mul_comm 2 c, Int.mul_assoc c 2 lt, <- Int.mul_add c lr (2 * lt)]

theorem rayNormSq_scale (c lr lt : Int) :
    rayNormSq (c * lr) (c * lt) = c * c * rayNormSq lr lt := by
  unfold rayNormSq
  have hk : forall z : Int, (c * z) * (c * z) = c * c * (z * z) := by
    intro z
    rw [Int.mul_assoc c z (c * z), Int.mul_comm z (c * z), Int.mul_assoc c z z, <- Int.mul_assoc c c (z * z)]
  rw [hk lr, hk lt, <- Int.mul_assoc 2 (c * c) (lt * lt), Int.mul_comm 2 (c * c), Int.mul_assoc (c * c) 2 (lt * lt)]
  rw [<- Int.mul_add (c * c) (lr * lr) (2 * (lt * lt))]

theorem ray_shear_gap_eq (lr lt : Int) :
    3 * rayNormSq lr lt - rayTheta lr lt * rayTheta lr lt = 2 * rayShearSq lr lt := by
  rw [<- ray_shear_decomp lr lt, Int.add_comm (rayTheta lr lt * rayTheta lr lt) (2 * rayShearSq lr lt)]
  exact Int.add_sub_cancel (2 * rayShearSq lr lt) (rayTheta lr lt * rayTheta lr lt)

theorem ray_mono_lt_nonneg {lr lt1 lt2 : Int} (h1 : 0 <= lt1) (h12 : lt1 <= lt2) :
    rayNormSq lr lt1 <= rayNormSq lr lt2 := by
  unfold rayNormSq
  have h2 : 0 <= lt2 := Int.le_trans h1 h12
  have hsq : lt1 * lt1 <= lt2 * lt2 := Int.mul_le_mul h12 h12 h1 h2
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hsq (by decide : (0 : Int) <= 2)) (lr * lr)

end RaychaudhuriCavityExpansion
