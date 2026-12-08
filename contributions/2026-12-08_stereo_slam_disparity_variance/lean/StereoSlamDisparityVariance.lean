/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11133
  Mavlitov & Gladyshev — Stereo Projection Disparity Cancellation & TSDF Variance Floor
  (20 theorems, Init-only).
-/

namespace StereoSlamDisparityVariance

def uLeftNum (f x z cx : Int) : Int := f * x + cx * z

def uRightNum (f x b z cx : Int) : Int := f * (x - b) + cx * z

def tsdfVar (proj sz sFloor : Int) : Int := proj * proj * (sz * sz) + sFloor * sFloor

theorem st_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem disparity_num_eq (f x b z cx : Int) :
    uLeftNum f x z cx - uRightNum f x b z cx = f * b := by
  unfold uLeftNum uRightNum
  rw [Int.mul_sub f x b, @Int.sub_eq_add_neg (f * x + cx * z) (f * x - f * b + cx * z)]
  rw [@Int.neg_add (f * x - f * b) (cx * z)]
  rw [Int.add_assoc (f * x) (cx * z) (-(f * x - f * b) + -(cx * z))]
  rw [Int.add_comm (-(f * x - f * b)) (-(cx * z)), <- Int.add_assoc (cx * z) (-(cx * z)) (-(f * x - f * b))]
  rw [Int.add_right_neg, Int.zero_add]
  rw [@Int.neg_sub (f * x) (f * b), @Int.sub_eq_add_neg (f * b) (f * x), Int.add_comm (f * b) (-(f * x))]
  rw [<- Int.add_assoc (f * x) (-(f * x)) (f * b), Int.add_right_neg, Int.zero_add]

theorem disparity_nonneg {f x b z cx : Int} (hf : 0 <= f) (hb : 0 <= b) :
    0 <= uLeftNum f x z cx - uRightNum f x b z cx := by
  rw [disparity_num_eq]
  exact Int.mul_nonneg hf hb

theorem disparity_zero_base (f x z cx : Int) : uRightNum f x 0 z cx = uLeftNum f x z cx := by
  unfold uRightNum uLeftNum
  rw [Int.sub_zero]

theorem disparity_invar_x (f x1 x2 b z cx : Int) :
    uLeftNum f x1 z cx - uRightNum f x1 b z cx = uLeftNum f x2 z cx - uRightNum f x2 b z cx := by
  rw [disparity_num_eq, disparity_num_eq]

theorem disparity_invar_cx (f x b z cx1 cx2 : Int) :
    uLeftNum f x z cx1 - uRightNum f x b z cx1 = uLeftNum f x z cx2 - uRightNum f x b z cx2 := by
  rw [disparity_num_eq, disparity_num_eq]

theorem tsdfVar_nonneg (proj sz sFloor : Int) : 0 <= tsdfVar proj sz sFloor :=
  Int.add_nonneg (Int.mul_nonneg (st_sq_nonneg proj) (st_sq_nonneg sz)) (st_sq_nonneg sFloor)

theorem tsdfVar_ge_floor (proj sz sFloor : Int) : sFloor * sFloor <= tsdfVar proj sz sFloor := by
  unfold tsdfVar
  have h1 := Int.add_le_add_right (Int.mul_nonneg (st_sq_nonneg proj) (st_sq_nonneg sz)) (sFloor * sFloor)
  rw [Int.zero_add] at h1
  exact h1

theorem tsdfVar_at_orthog (sz sFloor : Int) : tsdfVar 0 sz sFloor = sFloor * sFloor := by
  unfold tsdfVar
  rw [Int.mul_zero 0, Int.zero_mul (sz * sz), Int.zero_add]

theorem tsdfVar_at_zero_sz (proj sFloor : Int) : tsdfVar proj 0 sFloor = sFloor * sFloor := by
  unfold tsdfVar
  rw [Int.mul_zero 0, Int.mul_zero (proj * proj), Int.zero_add]

theorem tsdfVar_even_proj (proj sz sFloor : Int) : tsdfVar (-proj) sz sFloor = tsdfVar proj sz sFloor := by
  unfold tsdfVar
  rw [Int.neg_mul_neg]

theorem tsdfVar_even_sz (proj sz sFloor : Int) : tsdfVar proj (-sz) sFloor = tsdfVar proj sz sFloor := by
  unfold tsdfVar
  rw [Int.neg_mul_neg]

theorem tsdfVar_even_floor (proj sz sFloor : Int) : tsdfVar proj sz (-sFloor) = tsdfVar proj sz sFloor := by
  unfold tsdfVar
  rw [Int.neg_mul_neg]

theorem tsdfVar_scale (k proj sz sFloor : Int) :
    tsdfVar (k * proj) sz (k * sFloor) = k * k * tsdfVar proj sz sFloor := by
  unfold tsdfVar
  have hp : k * proj * (k * proj) = k * k * (proj * proj) := by
    rw [Int.mul_assoc k proj (k * proj), Int.mul_comm proj (k * proj), Int.mul_assoc k proj proj, <- Int.mul_assoc k k (proj * proj)]
  have hf : k * sFloor * (k * sFloor) = k * k * (sFloor * sFloor) := by
    rw [Int.mul_assoc k sFloor (k * sFloor), Int.mul_comm sFloor (k * sFloor), Int.mul_assoc k sFloor sFloor, <- Int.mul_assoc k k (sFloor * sFloor)]
  rw [hp, hf, Int.mul_assoc (k * k) (proj * proj) (sz * sz), <- Int.mul_add (k * k)]

theorem tsdfVar_mono_sz {proj z1 z2 sFloor : Int} (hz0 : 0 <= z1) (hz : z1 <= z2) :
    tsdfVar proj z1 sFloor <= tsdfVar proj z2 sFloor := by
  unfold tsdfVar
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left (Int.mul_le_mul hz hz hz0 (Int.le_trans hz0 hz)) (st_sq_nonneg proj)) (sFloor * sFloor)

theorem tsdfVar_mono_floor {proj sz f1 f2 : Int} (hf0 : 0 <= f1) (hf : f1 <= f2) :
    tsdfVar proj sz f1 <= tsdfVar proj sz f2 := by
  unfold tsdfVar
  exact Int.add_le_add_left (Int.mul_le_mul hf hf hf0 (Int.le_trans hf0 hf)) (proj * proj * (sz * sz))

theorem uLeftNum_sample : uLeftNum 50 3 5 32 = 310 := rfl

theorem disparity_sample : uLeftNum 50 3 5 32 - uRightNum 50 3 2 5 32 = 100 := rfl

theorem tsdfVar_sample : tsdfVar 2 1 3 = 13 := rfl

theorem tsdfVar_floor_sample : tsdfVar 0 5 4 = 16 := rfl

end StereoSlamDisparityVariance
