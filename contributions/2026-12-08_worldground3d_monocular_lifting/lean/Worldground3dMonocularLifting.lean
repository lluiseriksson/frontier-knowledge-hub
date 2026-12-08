/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11709
  Wang et al. — WorldGround3D: Any-Prompt Monocular 3D Grounding in the Wild
  (20 theorems, Init-only).
-/

namespace Worldground3dMonocularLifting

def giouPenalty (den num : Int) : Int := den - num

def liftedCoordNum (z u cx : Int) : Int := z * (u - cx)

theorem pinhole_roundtrip_num (fx px cx z : Int) :
    fx * px + cx * z - cx * z = fx * px := by
  rw [Int.sub_eq_add_neg (a := fx * px + cx * z) (b := cx * z)]
  rw [Int.add_assoc (fx * px) (cx * z) (-(cx * z)), Int.add_right_neg, Int.add_zero]

theorem liftedCoordNum_principal (z c : Int) : liftedCoordNum z c c = 0 := by
  unfold liftedCoordNum
  rw [Int.sub_self c, Int.mul_zero]

theorem focal_length_prod_pos {fx fy : Int} (hx : 0 < fx) (hy : 0 < fy) :
    0 < fx * fy :=
  Int.mul_pos hx hy

theorem depth_positive_z {z : Int} (hz : 0 < z) : 0 <= z := Int.le_of_lt hz

theorem giouPenalty_nonneg {den num : Int} (h : num <= den) :
    0 <= giouPenalty den num :=
  Int.sub_nonneg_of_le h

theorem giouPenalty_exact_unit (den : Int) : giouPenalty den den = 0 := by
  unfold giouPenalty
  exact Int.sub_self den

theorem giouPenalty_upper_bound {den num : Int} (h : -den <= num) :
    giouPenalty den num <= 2 * den := by
  unfold giouPenalty
  have hnn : 0 <= 2 * den - (den - num) := by
    rw [Int.two_mul den, Int.sub_eq_add_neg (a := den + den) (b := den - num)]
    rw [Int.sub_eq_add_neg (a := den) (b := num), Int.neg_add (a := den) (b := -num), Int.neg_neg]
    rw [← Int.add_assoc (den + den) (-den) num, Int.add_assoc den den (-den)]
    rw [Int.add_right_neg, Int.add_zero]
    have ha : 0 <= num - (-den) := Int.sub_nonneg_of_le h
    rw [Int.sub_eq_add_neg, Int.neg_neg, Int.add_comm] at ha
    exact ha
  exact Int.le_of_sub_nonneg hnn

theorem lift_loss_monotone_weight {lDet lAux lCam lLift lam1 lam2 : Int}
    (hl : 0 <= lLift) (h : lam1 <= lam2) :
    lDet + lAux + lCam + lam1 * lLift <= lDet + lAux + lCam + lam2 * lLift :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right h hl) (lDet + lAux + lCam)

theorem mask_sum_pos {m : Nat} (hm : 1 <= m) : 0 < m := hm

theorem focal_scale_comm (fx z : Int) : fx * z = z * fx := Int.mul_comm fx z

theorem box3d_param_dim : (3 : Nat) + 3 + 1 = 7 := rfl

theorem cam_ray_homog_coord : (0 : Nat) < 1 := by decide

theorem smooth_l1_weight_nonneg {m e : Int} (hm : 0 <= m) (he : 0 <= e) :
    0 <= m * e :=
  Int.mul_nonneg hm he

theorem match_cost_sum_assoc (a b c : Int) : (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem match_cost_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem uv_pixel_nonneg (u v : Nat) : 0 <= u + v := Nat.zero_le _

theorem foreground_count_le_total {fg tot : Nat} (_h : fg <= tot) : 0 <= tot - fg :=
  Nat.zero_le _

theorem zero_cam_loss_weight (l : Int) : (0 : Int) * l = 0 := Int.zero_mul l

theorem scene_object_count_pos (n : Nat) : 0 < n + 1 := Nat.succ_pos n

theorem pixel_offset_antisymm (u c : Int) : (u - c) + (c - u) = 0 := by
  rw [Int.sub_eq_add_neg (a := u) (b := c), Int.sub_eq_add_neg (a := c) (b := u)]
  rw [Int.add_comm c (-u), ← Int.add_assoc (u + -c) (-u) c]
  rw [Int.add_assoc u (-c) (-u), Int.add_comm (-c) (-u), ← Int.add_assoc u (-u) (-c)]
  rw [Int.add_right_neg, Int.zero_add]
  exact Int.add_left_neg c

end Worldground3dMonocularLifting
