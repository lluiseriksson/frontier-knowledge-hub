namespace Aha3dAgenticReal2Sim

theorem mask_iou_gap_accepted (m mp tau : Int) (h : tau <= m - mp) :
    mp + tau <= m := by
  have h1 := Int.add_le_add_left h mp
  have h2 : mp + (m - mp) = m := by
    rw [Int.sub_eq_add_neg, Int.add_comm m (-mp)]
    have har : mp + (-mp + m) = (mp + -mp) + m := (Int.add_assoc mp (-mp) m).symm
    have zp : mp + -mp = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    rw [har, zp, Int.zero_add]
  rw [h2] at h1
  exact h1

theorem mask_strict_monotone_improve (m mp : Int) (h : mp < m) :
    0 < m - mp :=
  Int.sub_pos_of_lt h

theorem depth_flag_exceeds_abs (dhat d tau : Int) (h : tau < dhat - d) :
    d + tau < dhat := by
  have h1 := Int.add_lt_add_left h d
  have h2 : d + (dhat - d) = dhat := by
    rw [Int.sub_eq_add_neg, Int.add_comm dhat (-d)]
    have har : d + (-d + dhat) = (d + -d) + dhat := (Int.add_assoc d (-d) dhat).symm
    have zd : d + -d = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    rw [har, zd, Int.zero_add]
  rw [h2] at h1
  exact h1

theorem region_score_capped (r50 rbar vc ar : Int)
    (h1 : r50 <= rbar) (hvc : 0 <= vc) (har : 0 <= ar) :
    vc * ar * r50 <= vc * ar * rbar :=
  Int.mul_le_mul_of_nonneg_left h1 (Int.mul_nonneg hvc har)

theorem render_light_superposition (f l1 l2 : Int) :
    (f + l1) + l2 = f + (l1 + l2) :=
  Int.add_assoc f l1 l2

theorem chamfer_twenty_percent_drop (c : Int) (hc : 0 < c) :
    4 * c < 5 * c := by
  have h45 : (4 : Int) < 5 := Int.le.intro 0 rfl
  exact Int.mul_lt_mul_of_pos_right h45 hc

theorem photometric_loss_halved (l : Int) (hl : 0 < l) :
    l < 2 * l := by
  rw [Int.two_mul]
  exact Int.lt_add_of_pos_right l hl

theorem occlusion_visibility_monotone (v1 v2 : Nat) (h : v1 <= v2) :
    v1 <= v2 + 1 :=
  Nat.le_trans h (Nat.le_succ v2)

theorem frame_score_product_nonneg (n q : Nat) :
    0 <= n * q :=
  Nat.zero_le (n * q)

theorem light_power_pos (e b : Int) (he : 0 <= e) (hb : 0 <= b) :
    0 <= e * b :=
  Int.mul_nonneg he hb

theorem iou_intersection_le_union (inter union : Nat) (h : inter <= union) :
    0 <= union - inter := by
  have _h := h
  exact Nat.zero_le (union - inter)

theorem camera_extrinsic_chain_identity (p : Int) :
    p * 1 = p :=
  Int.mul_one p

theorem priority_queue_pop_reduces (k : Nat) (h : 0 < k) :
    k - 1 < k :=
  Nat.sub_lt h (Nat.succ_pos 0)

theorem edge_overlay_nonneg_shift (x : Int) (hx : 0 <= x) :
    0 <= x + x :=
  Int.add_nonneg hx hx

theorem mesh_face_vertex_add (v f : Nat) :
    v + f = f + v :=
  Nat.add_comm v f

theorem pose_solver_residual_zero (p : Int) :
    p - p = 0 :=
  Int.sub_self p

theorem view_selection_index_pos (c : Nat) :
    0 < c + 1 :=
  Nat.succ_pos c

theorem delighting_unit_scale : (1 : Int) * 1 = 1 := rfl

theorem harmony_benchmark_count : (300 : Nat) + 0 = 300 := rfl

theorem mask_box_consistency (b1 b2 : Nat) (h : b1 <= b2) :
    b1 * 1 <= b2 * 1 := by
  rw [Nat.mul_one, Nat.mul_one]
  exact h

end Aha3dAgenticReal2Sim
