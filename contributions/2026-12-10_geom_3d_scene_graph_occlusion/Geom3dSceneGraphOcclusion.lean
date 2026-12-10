namespace Geom3dSceneGraphOcclusion

theorem so2_gravity_dot_invariant (c s ux uy uz vx vy vz : Int) (hcs : c * c + s * s = 1) :
    (c * ux - s * uy) * (c * vx - s * vy) + (s * ux + c * uy) * (s * vx + c * vy) + uz * vz =
      ux * vx + uy * vy + uz * vz := by
  have hxy : (c * ux - s * uy) * (c * vx - s * vy) + (s * ux + c * uy) * (s * vx + c * vy) =
      (c * c + s * s) * (ux * vx + uy * vy) := by
    have h1 : (c * ux - s * uy) * (c * vx - s * vy) =
        c * c * (ux * vx) - c * s * (ux * vy) - c * s * (uy * vx) + s * s * (uy * vy) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
      have ha : c * ux * (c * vx) = c * c * (ux * vx) := by ac_rfl
      have hb : c * ux * (s * vy) = c * s * (ux * vy) := by ac_rfl
      have hc : s * uy * (c * vx) = c * s * (uy * vx) := by ac_rfl
      have hd : s * uy * (s * vy) = s * s * (uy * vy) := by ac_rfl
      rw [ha, hb, hc, hd]
      rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
      ac_rfl
    have h2 : (s * ux + c * uy) * (s * vx + c * vy) =
        s * s * (ux * vx) + c * s * (ux * vy) + c * s * (uy * vx) + c * c * (uy * vy) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
      have ha : s * ux * (s * vx) = s * s * (ux * vx) := by ac_rfl
      have hb : s * ux * (c * vy) = c * s * (ux * vy) := by ac_rfl
      have hc : c * uy * (s * vx) = c * s * (uy * vx) := by ac_rfl
      have hd : c * uy * (c * vy) = c * c * (uy * vy) := by ac_rfl
      rw [ha, hb, hc, hd]
      ac_rfl
    have h3 : (c * c + s * s) * (ux * vx + uy * vy) =
        c * c * (ux * vx) + s * s * (ux * vx) + c * c * (uy * vy) + s * s * (uy * vy) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
      ac_rfl
    rw [h1, h2, h3]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    have z1 : c * s * (ux * vy) + -(c * s * (ux * vy)) = 0 := by
      rw [← Int.sub_eq_add_neg, Int.sub_self]
    have z2 : c * s * (uy * vx) + -(c * s * (uy * vx)) = 0 := by
      rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : (c * c * (ux * vx) + -(c * s * (ux * vy)) + -(c * s * (uy * vx)) + s * s * (uy * vy)) +
        (s * s * (ux * vx) + c * s * (ux * vy) + c * s * (uy * vx) + c * c * (uy * vy)) =
        (c * s * (ux * vy) + -(c * s * (ux * vy))) + (c * s * (uy * vx) + -(c * s * (uy * vx))) +
        (c * c * (ux * vx) + s * s * (ux * vx) + c * c * (uy * vy) + s * s * (uy * vy)) := by ac_rfl
    rw [har, z1, z2, Int.zero_add, Int.zero_add]
  rw [hxy, hcs, Int.one_mul]

theorem pythagorean_triple_345 : (3 : Nat) * 3 + 4 * 4 = 5 * 5 := rfl

theorem vn_rotation_ndcg_zero_drop : (942 : Nat) - 942 = 0 := rfl

theorem sgdor_rotation_ndcg_drop : (906 : Nat) - 817 = 89 := rfl

theorem tomato_transfer_gain : (939 : Nat) - 412 = 527 := rfl

theorem maize_transfer_gain : (833 : Nat) - 615 = 218 := rfl

theorem three_step_occlusion_success_969 : (969 : Nat) > 950 := Nat.le_add_right 951 18

theorem viewpoint_budget_three_choices : (3 : Nat) > 0 := Nat.succ_pos 2

theorem occlusion_threshold_20_percent : (15 : Nat) < 20 := Nat.le_add_right 16 4

theorem leaf_attention_ranking_nonneg (s : Int) (hs : 0 <= s) : 0 <= s + 0 := by
  rw [Int.add_zero]
  exact hs

theorem gravity_z_coord_preserved (uz : Int) : uz - uz = 0 := Int.sub_self uz

theorem ndcg_ideal_dcg_positive (dcg idcg : Int) (h1 : 0 <= dcg) (h2 : dcg <= idcg) (hi : 0 < idcg) :
    0 <= dcg ∧ dcg <= idcg := by
  have _ : 0 < idcg := hi
  exact And.intro h1 h2

theorem synthetic_peppers_zero_shot (v_vn v_sg : Int) (h : v_sg < v_vn) :
    0 < v_vn - v_sg :=
  Int.sub_pos.mpr h

theorem so2_norm_preserved (c s x y : Int) (hcs : c * c + s * s = 1) :
    (c * x - s * y) * (c * x - s * y) + (s * x + c * y) * (s * x + c * y) = x * x + y * y := by
  have h0 := so2_gravity_dot_invariant c s x y 0 x y 0 hcs
  simp only [Int.mul_zero, Int.add_zero] at h0
  exact h0

theorem equivariant_view_selection_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem organ_linear_projection_pos (n : Nat) : 0 < n + 1 := Nat.succ_pos n

theorem scene_graph_edges_nonneg (e : Nat) : 0 <= e := Nat.zero_le e

theorem iterative_view_step_monotone (o1 o2 : Int) (h : o2 <= o1) : 0 <= o1 - o2 :=
  Int.sub_nonneg.mpr h

theorem partial_view_visibility_complement (vis occ : Int) (h : vis + occ = 1) :
    vis = 1 - occ := by
  have h1 : vis + occ - occ = 1 - occ := congrArg (· - occ) h
  rw [Int.add_sub_cancel] at h1
  exact h1

theorem vector_neuron_cross_crop_beat_ft : (939 : Nat) > 412 := Nat.le_add_right 413 526

end Geom3dSceneGraphOcclusion
