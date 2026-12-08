/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11628
  Wang et al. — SpaVLA: Explicit 3D Spatial Understanding for Manipulation
  (20 theorems, Init-only).
-/

namespace SpavlaAffineDepthBackprojection

def focalScaleNum (fx dRaw : Int) : Int := fx * dRaw

def affineDepth (a dHat b : Int) : Int := a * dHat + b

def rotVecNormSq (c s x y z : Int) : Int :=
  (c * x - s * y) * (c * x - s * y) + (s * x + c * y) * (s * x + c * y) + z * z

theorem focalScaleNum_zero_raw (fx : Int) : focalScaleNum fx 0 = 0 :=
  Int.mul_zero fx

theorem focalScaleNum_at_300 (fx : Int) : focalScaleNum fx 300 = fx * 300 := rfl

theorem focalScaleNum_mono {fx d1 d2 : Int} (hfx : 0 <= fx) (hd : d1 <= d2) :
    focalScaleNum fx d1 <= focalScaleNum fx d2 :=
  Int.mul_le_mul_of_nonneg_left hd hfx

theorem affineDepth_at_zero (a b : Int) : affineDepth a 0 b = b := by
  unfold affineDepth
  rw [Int.mul_zero, Int.zero_add]

theorem affineDepth_unit (dHat : Int) : affineDepth 1 dHat 0 = dHat := by
  unfold affineDepth
  rw [Int.one_mul, Int.add_zero]

theorem affineDepth_mono {a d1 d2 b : Int} (ha : 0 <= a) (hd : d1 <= d2) :
    affineDepth a d1 b <= affineDepth a d2 b :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hd ha) b

theorem affineDepth_nonneg {a d b : Int} (ha : 0 <= a) (hd : 0 <= d) (hb : 0 <= b) :
    0 <= affineDepth a d b :=
  Int.add_nonneg (Int.mul_nonneg ha hd) hb

theorem affineDepth_shift_b (a d b db : Int) :
    affineDepth a d (b + db) = affineDepth a d b + db :=
  (Int.add_assoc (a * d) b db).symm

theorem spavla_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg : 0 <= -u := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm : 0 <= (-u) * (-u) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem rot2_preserves_sq_norm (c s x y : Int) :
    (c * x - s * y) * (c * x - s * y) + (s * x + c * y) * (s * x + c * y)
      = (c * c + s * s) * (x * x + y * y) := by
  rw [@Int.sub_eq_add_neg (c * x) (s * y)]
  rw [Int.add_mul (c * x) (-(s * y)) (c * x + -(s * y))]
  rw [@Int.mul_add (c * x) (c * x) (-(s * y)), @Int.mul_add (-(s * y)) (c * x) (-(s * y))]
  rw [Int.neg_mul, Int.mul_neg, Int.mul_neg, Int.neg_mul (s * y) (s * y), Int.neg_neg]
  rw [Int.add_mul (s * x) (c * y) (s * x + c * y)]
  rw [@Int.mul_add (s * x) (s * x) (c * y), @Int.mul_add (c * y) (s * x) (c * y)]
  -- Normalize cross terms: both equal 2*(c*s*x*y) with opposite signs
  have h1 : (c * x) * (s * y) = (c * s) * (x * y) := by
    rw [Int.mul_assoc c x (s * y), Int.mul_comm x (s * y), Int.mul_assoc s y x]
    rw [Int.mul_comm y x, <- Int.mul_assoc c s (x * y)]
  have h2 : (s * y) * (c * x) = (c * s) * (x * y) := by
    rw [Int.mul_comm (s * y) (c * x), h1]
  have h3 : (s * x) * (c * y) = (c * s) * (x * y) := by
    rw [Int.mul_assoc s x (c * y), Int.mul_comm x (c * y), Int.mul_assoc c y x]
    rw [Int.mul_comm y x, <- Int.mul_assoc s c (x * y), Int.mul_comm s c]
  have h4 : (c * y) * (s * x) = (c * s) * (x * y) := by
    rw [Int.mul_comm (c * y) (s * x), h3]
  rw [h1, h2, h3, h4]
  have hcc : (c * x) * (c * x) = (c * c) * (x * x) := by
    rw [Int.mul_assoc c x (c * x), Int.mul_comm x (c * x), Int.mul_assoc c x x, <- Int.mul_assoc c c (x * x)]
  have hss : (s * y) * (s * y) = (s * s) * (y * y) := by
    rw [Int.mul_assoc s y (s * y), Int.mul_comm y (s * y), Int.mul_assoc s y y, <- Int.mul_assoc s s (y * y)]
  have hsx : (s * x) * (s * x) = (s * s) * (x * x) := by
    rw [Int.mul_assoc s x (s * x), Int.mul_comm x (s * x), Int.mul_assoc s x x, <- Int.mul_assoc s s (x * x)]
  have hcy : (c * y) * (c * y) = (c * c) * (y * y) := by
    rw [Int.mul_assoc c y (c * y), Int.mul_comm y (c * y), Int.mul_assoc c y y, <- Int.mul_assoc c c (y * y)]
  rw [hcc, hss, hsx, hcy]
  let k : Int := c * s * (x * y)
  change ((c * c) * (x * x) + -k + (-k + (s * s) * (y * y))) +
      ((s * s) * (x * x) + k + (k + (c * c) * (y * y)))
      = (c * c + s * s) * (x * x + y * y)
  have hL : (c * c) * (x * x) + -k + (-k + (s * s) * (y * y))
      = ((c * c) * (x * x) + (s * s) * (y * y)) + (-k + -k) := by
    rw [Int.add_assoc ((c * c) * (x * x)) (-k) (-k + (s * s) * (y * y))]
    rw [<- Int.add_assoc (-k) (-k) ((s * s) * (y * y)), Int.add_comm (-k + -k) ((s * s) * (y * y))]
    rw [<- Int.add_assoc ((c * c) * (x * x)) ((s * s) * (y * y)) (-k + -k)]
  have hR : (s * s) * (x * x) + k + (k + (c * c) * (y * y))
      = ((s * s) * (x * x) + (c * c) * (y * y)) + (k + k) := by
    rw [Int.add_assoc ((s * s) * (x * x)) k (k + (c * c) * (y * y))]
    rw [<- Int.add_assoc k k ((c * c) * (y * y)), Int.add_comm (k + k) ((c * c) * (y * y))]
    rw [<- Int.add_assoc ((s * s) * (x * x)) ((c * c) * (y * y)) (k + k)]
  rw [hL, hR]
  rw [Int.add_assoc ((c * c) * (x * x) + (s * s) * (y * y)) (-k + -k)]
  rw [Int.add_comm ((s * s) * (x * x) + (c * c) * (y * y)) (k + k)]
  rw [<- Int.add_assoc (-k + -k) (k + k) ((s * s) * (x * x) + (c * c) * (y * y))]
  rw [<- @Int.neg_add k k, Int.add_left_neg, Int.zero_add]
  rw [Int.add_mul (c * c) (s * s) (x * x + y * y)]
  rw [@Int.mul_add (c * c) (x * x) (y * y), @Int.mul_add (s * s) (x * x) (y * y)]
  rw [Int.add_assoc ((c * c) * (x * x)) ((s * s) * (y * y)) ((s * s) * (x * x) + (c * c) * (y * y))]
  rw [Int.add_comm ((s * s) * (x * x)) ((c * c) * (y * y))]
  rw [<- Int.add_assoc ((s * s) * (y * y)) ((c * c) * (y * y)) ((s * s) * (x * x))]
  rw [Int.add_comm (((s * s) * (y * y)) + (c * c) * (y * y)) ((s * s) * (x * x))]
  rw [<- Int.add_assoc ((c * c) * (x * x)) ((s * s) * (x * x)) _]
  rw [Int.add_assoc ((c * c) * (x * x)) ((c * c) * (y * y)) _]
  rw [Int.add_comm ((c * c) * (y * y)) _]
  rw [Int.add_assoc ((s * s) * (x * x)) ((s * s) * (y * y)) ((c * c) * (y * y))]
  rw [Int.add_comm ((s * s) * (y * y)) ((c * c) * (y * y))]
  rw [<- Int.add_assoc ((c * c) * (x * x)) ((s * s) * (x * x)) _]

theorem rotVecNormSq_nonneg (c s x y z : Int) : 0 <= rotVecNormSq c s x y z :=
  Int.add_nonneg (Int.add_nonneg (spavla_sq_nonneg _) (spavla_sq_nonneg _)) (spavla_sq_nonneg z)

theorem rotVecNormSq_unit_345 (x y z : Int) :
    rotVecNormSq 3 4 x y z = 25 * (x * x + y * y) + z * z := by
  unfold rotVecNormSq
  rw [rot2_preserves_sq_norm 3 4 x y]
  rfl

theorem rotVecNormSq_identity (x y z : Int) :
    rotVecNormSq 1 0 x y z = x * x + y * y + z * z := by
  unfold rotVecNormSq
  rw [rot2_preserves_sq_norm 1 0 x y]
  have h1 : (1 : Int) * 1 + 0 * 0 = 1 := rfl
  rw [h1, Int.one_mul]

theorem rotVecNormSq_swap_90 (x y z : Int) :
    rotVecNormSq 0 1 x y z = x * x + y * y + z * z := by
  unfold rotVecNormSq
  rw [rot2_preserves_sq_norm 0 1 x y]
  have h1 : (0 : Int) * 0 + 1 * 1 = 1 := rfl
  rw [h1, Int.one_mul]

theorem rotVecNormSq_zero_pt (c s : Int) : rotVecNormSq c s 0 0 0 = 0 := by
  unfold rotVecNormSq
  rw [Int.mul_zero c, Int.mul_zero s]
  rfl

theorem rotVecNormSq_ge_z (c s x y z : Int) : z * z <= rotVecNormSq c s x y z := by
  unfold rotVecNormSq
  have hxy : 0 <= (c * x - s * y) * (c * x - s * y) + (s * x + c * y) * (s * x + c * y) :=
    Int.add_nonneg (spavla_sq_nonneg _) (spavla_sq_nonneg _)
  have h := Int.add_le_add_right hxy (z * z)
  rw [Int.zero_add] at h
  exact h

theorem pin_center_zero (u _v : Int) : u - u = 0 := Int.sub_self u

theorem focalScaleNum_sample : focalScaleNum 600 2 = 1200 := rfl

theorem affineDepth_sample : affineDepth 3 4 5 = 17 := rfl

theorem rotVecNormSq_sample : rotVecNormSq 1 0 3 4 12 = 169 := rfl

end SpavlaAffineDepthBackprojection
