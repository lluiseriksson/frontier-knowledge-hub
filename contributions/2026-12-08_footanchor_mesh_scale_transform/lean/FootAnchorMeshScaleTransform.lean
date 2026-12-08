/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11369
  Wang, Yu & Mathis — FootAnchor 3D Rigid Camera-World Mesh Isometry
  (20 theorems, Init-only).
-/

namespace FootAnchorMeshScaleTransform

def rotDiff2 (ca sa x y : Int) : Int :=
  (ca * x - sa * y) * (ca * x - sa * y) + (sa * x + ca * y) * (sa * x + ca * y)

def camCoord (smpl trans cam : Int) : Int := (smpl + trans) + cam

def partQuery (ep m theta : Int) : Int := ep + m * theta

theorem fa_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem camCoord_diff_cancel (s1 s2 trans cam : Int) :
    camCoord s1 trans cam - camCoord s2 trans cam = s1 - s2 := by
  unfold camCoord
  rw [Int.add_sub_add_right (s1 + trans) cam (s2 + trans), Int.add_sub_add_right s1 trans s2]

theorem camCoord_zero_offsets (smpl : Int) : camCoord smpl 0 0 = smpl := by
  unfold camCoord
  rw [Int.add_zero, Int.add_zero]

theorem camCoord_assoc (smpl trans cam : Int) :
    camCoord smpl trans cam = smpl + (trans + cam) :=
  Int.add_assoc smpl trans cam

theorem camCoord_mono_smpl {s1 s2 trans cam : Int} (h : s1 <= s2) :
    camCoord s1 trans cam <= camCoord s2 trans cam :=
  Int.add_le_add_right (Int.add_le_add_right h trans) cam

theorem camCoord_mono_trans {smpl t1 t2 cam : Int} (h : t1 <= t2) :
    camCoord smpl t1 cam <= camCoord smpl t2 cam :=
  Int.add_le_add_right (Int.add_le_add_left h smpl) cam

theorem camCoord_mono_cam {smpl trans c1 c2 : Int} (h : c1 <= c2) :
    camCoord smpl trans c1 <= camCoord smpl trans c2 :=
  Int.add_le_add_left h (smpl + trans)

theorem rotDiff2_nonneg (ca sa x y : Int) : 0 <= rotDiff2 ca sa x y :=
  Int.add_nonneg (fa_sq_nonneg _) (fa_sq_nonneg _)

theorem rotDiff2_zero_vec (ca sa : Int) : rotDiff2 ca sa 0 0 = 0 := by
  unfold rotDiff2
  rw [Int.mul_zero ca, Int.mul_zero sa, Int.sub_self, Int.add_zero, Int.mul_zero]
  rfl

theorem rotDiff2_identity (x y : Int) : rotDiff2 1 0 x y = x * x + y * y := by
  unfold rotDiff2
  rw [Int.one_mul x, Int.zero_mul y, Int.sub_zero, Int.zero_mul x, Int.one_mul y, Int.zero_add]

theorem rotDiff2_quarter_turn (x y : Int) : rotDiff2 0 1 x y = y * y + x * x := by
  unfold rotDiff2
  rw [Int.zero_mul x, Int.one_mul y, Int.zero_sub, Int.one_mul x, Int.zero_mul y, Int.add_zero, Int.neg_mul_neg]

theorem rotDiff2_even_vec (ca sa x y : Int) :
    rotDiff2 ca sa (-x) (-y) = rotDiff2 ca sa x y := by
  unfold rotDiff2
  have h1 : ca * -x - sa * -y = -(ca * x - sa * y) := by
    rw [Int.mul_neg ca x, Int.mul_neg sa y, @Int.neg_sub (ca * x) (sa * y)]
    rw [@Int.sub_eq_add_neg (-(ca * x)) (-(sa * y)), Int.neg_neg]
    rw [@Int.sub_eq_add_neg (sa * y) (ca * x), Int.add_comm (sa * y) (-(ca * x))]
  have h2 : sa * -x + ca * -y = -(sa * x + ca * y) := by
    rw [Int.mul_neg sa x, Int.mul_neg ca y, <- @Int.neg_add (sa * x) (ca * y)]
  rw [h1, h2, Int.neg_mul_neg (ca * x - sa * y), Int.neg_mul_neg (sa * x + ca * y)]

theorem partQuery_unmasked (ep theta : Int) : partQuery ep 1 theta = ep + theta := by
  unfold partQuery
  rw [Int.one_mul]

theorem partQuery_masked (ep theta : Int) : partQuery ep 0 theta = ep := by
  unfold partQuery
  rw [Int.zero_mul, Int.add_zero]

theorem partQuery_mono_ep {e1 e2 m theta : Int} (h : e1 <= e2) :
    partQuery e1 m theta <= partQuery e2 m theta :=
  Int.add_le_add_right h (m * theta)

theorem partQuery_mono_theta {ep m t1 t2 : Int} (hm : 0 <= m) (ht : t1 <= t2) :
    partQuery ep m t1 <= partQuery ep m t2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left ht hm) ep

theorem camCoord_sample : camCoord 10 2 5 = 17 := rfl

theorem rotDiff2_sample_id : rotDiff2 1 0 3 4 = 25 := rfl

theorem rotDiff2_sample_rot : rotDiff2 3 4 1 2 = 125 := rfl

theorem partQuery_sample : partQuery 3 1 7 = 10 := rfl

end FootAnchorMeshScaleTransform
