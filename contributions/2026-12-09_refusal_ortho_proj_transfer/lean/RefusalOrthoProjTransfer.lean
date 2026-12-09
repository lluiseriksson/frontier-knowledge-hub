/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11053
  Nguyen, Lin & Yan — Cross-Model Refusal Gram-Schmidt Projection & Norm Split
  (20 theorems, Init-only).
-/

namespace RefusalOrthoProjTransfer

def dot2 (v1 v2 r1 r2 : Int) : Int := v1 * r1 + v2 * r2

def perpCross (v1 v2 r1 r2 : Int) : Int := v1 * r2 - v2 * r1

def norm2Sq (x y : Int) : Int := x * x + y * y

def projResX (v1 v2 r1 r2 : Int) : Int := norm2Sq r1 r2 * v1 - dot2 v1 v2 r1 r2 * r1

def projResY (v1 v2 r1 r2 : Int) : Int := norm2Sq r1 r2 * v2 - dot2 v1 v2 r1 r2 * r2

theorem ref_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem projResX_eq_cross (v1 v2 r1 r2 : Int) :
    projResX v1 v2 r1 r2 = r2 * perpCross v1 v2 r1 r2 := by
  unfold projResX norm2Sq dot2 perpCross
  rw [Int.add_mul (r1 * r1) (r2 * r2) v1, Int.add_mul (v1 * r1) (v2 * r2) r1]
  rw [Int.mul_sub r2 (v1 * r2) (v2 * r1)]
  have ha : (r1 * r1) * v1 = (v1 * r1) * r1 := by
    rw [Int.mul_assoc r1 r1 v1, Int.mul_comm r1 (r1 * v1), Int.mul_comm r1 v1]
  have hb : (r2 * r2) * v1 = r2 * (v1 * r2) := by
    rw [Int.mul_assoc r2 r2 v1, Int.mul_comm r2 (r2 * v1), Int.mul_comm r2 v1, Int.mul_comm (v1 * r2) r2]
  have hc : (v2 * r2) * r1 = r2 * (v2 * r1) := by
    rw [Int.mul_assoc v2 r2 r1, Int.mul_comm v2 (r2 * r1), Int.mul_assoc r2 r1 v2, Int.mul_comm r1 v2]
  rw [ha, hb, hc]
  rw [@Int.sub_eq_add_neg ((v1 * r1) * r1 + r2 * (v1 * r2)) ((v1 * r1) * r1 + r2 * (v2 * r1))]
  rw [@Int.neg_add ((v1 * r1) * r1) (r2 * (v2 * r1))]
  rw [Int.add_comm ((v1 * r1) * r1) (r2 * (v1 * r2))]
  rw [Int.add_assoc (r2 * (v1 * r2)) ((v1 * r1) * r1) (-((v1 * r1) * r1) + -(r2 * (v2 * r1)))]
  rw [<- Int.add_assoc ((v1 * r1) * r1) (-((v1 * r1) * r1)) (-(r2 * (v2 * r1)))]
  rw [Int.add_right_neg, Int.zero_add, <- @Int.sub_eq_add_neg (r2 * (v1 * r2)) (r2 * (v2 * r1))]

theorem projResY_eq_cross (v1 v2 r1 r2 : Int) :
    projResY v1 v2 r1 r2 = -(r1 * perpCross v1 v2 r1 r2) := by
  unfold projResY norm2Sq dot2 perpCross
  rw [Int.add_mul (r1 * r1) (r2 * r2) v2, Int.add_mul (v1 * r1) (v2 * r2) r2]
  rw [Int.mul_sub r1 (v1 * r2) (v2 * r1), @Int.neg_sub (r1 * (v1 * r2)) (r1 * (v2 * r1))]
  have ha : (r2 * r2) * v2 = (v2 * r2) * r2 := by
    rw [Int.mul_assoc r2 r2 v2, Int.mul_comm r2 (r2 * v2), Int.mul_comm r2 v2]
  have hb : (r1 * r1) * v2 = r1 * (v2 * r1) := by
    rw [Int.mul_assoc r1 r1 v2, Int.mul_comm r1 (r1 * v2), Int.mul_comm r1 v2, Int.mul_comm (v2 * r1) r1]
  have hc : (v1 * r1) * r2 = r1 * (v1 * r2) := by
    rw [Int.mul_assoc v1 r1 r2, Int.mul_comm v1 (r1 * r2), Int.mul_assoc r1 r2 v1, Int.mul_comm r2 v1]
  rw [ha, hb, hc]
  rw [@Int.sub_eq_add_neg (r1 * (v2 * r1) + (v2 * r2) * r2) (r1 * (v1 * r2) + (v2 * r2) * r2)]
  rw [@Int.neg_add (r1 * (v1 * r2)) ((v2 * r2) * r2)]
  rw [Int.add_assoc (r1 * (v2 * r1)) ((v2 * r2) * r2) (-(r1 * (v1 * r2)) + -((v2 * r2) * r2))]
  rw [Int.add_comm (-(r1 * (v1 * r2))) (-((v2 * r2) * r2))]
  rw [<- Int.add_assoc ((v2 * r2) * r2) (-((v2 * r2) * r2)) (-(r1 * (v1 * r2)))]
  rw [Int.add_right_neg, Int.zero_add, <- @Int.sub_eq_add_neg (r1 * (v2 * r1)) (r1 * (v1 * r2))]

theorem projRes_ortho_r (v1 v2 r1 r2 : Int) :
    dot2 (projResX v1 v2 r1 r2) (projResY v1 v2 r1 r2) r1 r2 = 0 := by
  unfold dot2
  rw [projResX_eq_cross, projResY_eq_cross, Int.neg_mul]
  have h1 : (r2 * perpCross v1 v2 r1 r2) * r1 = perpCross v1 v2 r1 r2 * (r1 * r2) := by
    rw [Int.mul_assoc r2 (perpCross v1 v2 r1 r2) r1, Int.mul_comm r2 (perpCross v1 v2 r1 r2 * r1)]
    rw [Int.mul_assoc (perpCross v1 v2 r1 r2) r1 r2]
  have h2 : (r1 * perpCross v1 v2 r1 r2) * r2 = perpCross v1 v2 r1 r2 * (r1 * r2) := by
    rw [Int.mul_assoc r1 (perpCross v1 v2 r1 r2) r2, Int.mul_comm r1 (perpCross v1 v2 r1 r2 * r2)]
    rw [Int.mul_assoc (perpCross v1 v2 r1 r2) r2 r1, Int.mul_comm r2 r1]
  rw [h1, h2, Int.add_right_neg]

theorem projRes_norm_eq (v1 v2 r1 r2 : Int) :
    norm2Sq (projResX v1 v2 r1 r2) (projResY v1 v2 r1 r2) =
      norm2Sq r1 r2 * (perpCross v1 v2 r1 r2 * perpCross v1 v2 r1 r2) := by
  unfold norm2Sq
  rw [projResX_eq_cross, projResY_eq_cross, Int.neg_mul_neg]
  have hk : forall a x : Int, (a * x) * (a * x) = (a * a) * (x * x) := by
    intro a x
    rw [Int.mul_assoc a x (a * x), Int.mul_comm x (a * x), Int.mul_assoc a x x, <- Int.mul_assoc a a (x * x)]
  rw [hk r2 (perpCross v1 v2 r1 r2), hk r1 (perpCross v1 v2 r1 r2)]
  rw [Int.add_comm ((r2 * r2) * _) ((r1 * r1) * _), <- Int.add_mul (r1 * r1) (r2 * r2) _]

theorem projRes_self_zero (r1 r2 : Int) :
    projResX r1 r2 r1 r2 = 0 /\ projResY r1 r2 r1 r2 = 0 := by
  rw [projResX_eq_cross, projResY_eq_cross]
  have h0 : perpCross r1 r2 r1 r2 = 0 := by
    unfold perpCross
    rw [Int.mul_comm r2 r1]
    exact Int.sub_self (r1 * r2)
  rw [h0, Int.mul_zero, Int.mul_zero, Int.neg_zero]
  exact And.intro rfl rfl

theorem projRes_already_ortho {v1 v2 r1 r2 : Int} (hd : dot2 v1 v2 r1 r2 = 0) :
    projResX v1 v2 r1 r2 = norm2Sq r1 r2 * v1 /\ projResY v1 v2 r1 r2 = norm2Sq r1 r2 * v2 := by
  unfold projResX projResY
  rw [hd, Int.zero_mul, Int.sub_zero, Int.zero_mul, Int.sub_zero]
  exact And.intro rfl rfl

theorem dot2_symm (v1 v2 r1 r2 : Int) : dot2 r1 r2 v1 v2 = dot2 v1 v2 r1 r2 := by
  unfold dot2
  rw [Int.mul_comm r1 v1, Int.mul_comm r2 v2]

theorem dot2_diag (x y : Int) : dot2 x y x y = norm2Sq x y := rfl

theorem norm2Sq_nonneg (x y : Int) : 0 <= norm2Sq x y :=
  Int.add_nonneg (ref_sq_nonneg x) (ref_sq_nonneg y)

theorem perpCross_antisymm (v1 v2 r1 r2 : Int) :
    perpCross r1 r2 v1 v2 = -(perpCross v1 v2 r1 r2) := by
  unfold perpCross
  rw [Int.mul_comm r1 v2, Int.mul_comm r2 v1, @Int.neg_sub (v1 * r2) (v2 * r1)]

theorem perpCross_diag (x y : Int) : perpCross x y x y = 0 := by
  unfold perpCross
  rw [Int.mul_comm y x]
  exact Int.sub_self (x * y)

theorem dot2_scale_v (k v1 v2 r1 r2 : Int) :
    dot2 (k * v1) (k * v2) r1 r2 = k * dot2 v1 v2 r1 r2 := by
  unfold dot2
  rw [Int.mul_assoc k v1 r1, Int.mul_assoc k v2 r2, <- Int.mul_add k (v1 * r1) (v2 * r2)]

theorem perpCross_scale_v (k v1 v2 r1 r2 : Int) :
    perpCross (k * v1) (k * v2) r1 r2 = k * perpCross v1 v2 r1 r2 := by
  unfold perpCross
  rw [Int.mul_assoc k v1 r2, Int.mul_assoc k v2 r1, <- Int.mul_sub k (v1 * r2) (v2 * r1)]

theorem projResX_scale_v (k v1 v2 r1 r2 : Int) :
    projResX (k * v1) (k * v2) r1 r2 = k * projResX v1 v2 r1 r2 := by
  rw [projResX_eq_cross, projResX_eq_cross, perpCross_scale_v]
  rw [<- Int.mul_assoc r2 k _, Int.mul_comm r2 k, Int.mul_assoc k r2 _]

theorem projResY_scale_v (k v1 v2 r1 r2 : Int) :
    projResY (k * v1) (k * v2) r1 r2 = k * projResY v1 v2 r1 r2 := by
  rw [projResY_eq_cross, projResY_eq_cross, perpCross_scale_v]
  rw [<- Int.mul_assoc r1 k _, Int.mul_comm r1 k, Int.mul_assoc k r1 _, Int.mul_neg k _]

theorem projRes_norm_nonneg (v1 v2 r1 r2 : Int) :
    0 <= norm2Sq (projResX v1 v2 r1 r2) (projResY v1 v2 r1 r2) :=
  norm2Sq_nonneg _ _

theorem projRes_zero_v (r1 r2 : Int) :
    projResX 0 0 r1 r2 = 0 /\ projResY 0 0 r1 r2 = 0 := by
  unfold projResX projResY dot2
  rw [Int.mul_zero, Int.zero_mul, Int.zero_mul, Int.add_zero, Int.zero_mul, Int.sub_self, Int.zero_mul, Int.sub_self]
  exact And.intro rfl rfl

theorem norm2Sq_even (x y : Int) : norm2Sq (-x) (-y) = norm2Sq x y := by
  unfold norm2Sq
  rw [Int.neg_mul_neg x x, Int.neg_mul_neg y y]

theorem norm2Sq_scale (k x y : Int) : norm2Sq (k * x) (k * y) = k * k * norm2Sq x y := by
  unfold norm2Sq
  have hk : forall z : Int, (k * z) * (k * z) = k * k * (z * z) := by
    intro z
    rw [Int.mul_assoc k z (k * z), Int.mul_comm z (k * z), Int.mul_assoc k z z, <- Int.mul_assoc k k (z * z)]
  rw [hk x, hk y, <- Int.mul_add (k * k) (x * x) (y * y)]

end RefusalOrthoProjTransfer
