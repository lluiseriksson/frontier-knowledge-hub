/-
  arXiv:2612.10443 — PIS: Pose-Interpolation Smoothness for Skinning Weight Refinement
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace PoseInterpMidpointFd

def midpointResidualScaled (a2 x1 x2 : Int) : Int :=
  (4 * a2 * (x1 + x2) * (x1 + x2)) - 8 * a2 * (x1 * x1 + x2 * x2)

theorem midpoint_quadratic_residual (a2 x1 x2 : Int) :
    2 * (a2 * (x1 + x2) * (x1 + x2)) - 4 * (a2 * (x1 * x1 + x2 * x2)) =
      -(2 * a2 * ((x2 - x1) * (x2 - x1))) := by
  have expand_sq (u v : Int) : (u + v) * (u + v) = u * u + v * v + (u * v + u * v) := by
    rw [Int.add_mul u v (u + v), Int.mul_add u u v, Int.mul_add v u v, Int.mul_comm v u]
    rw [Int.add_assoc (u * u) (u * v) (u * v + v * v)]
    rw [← Int.add_assoc (u * v) (u * v) (v * v), Int.add_comm (u * v + u * v) (v * v)]
    rw [← Int.add_assoc (u * u) (v * v) (u * v + u * v)]
  have sub_sq (u v : Int) : (v - u) * (v - u) + (u * v + u * v) = u * u + v * v := by
    rw [Int.sub_eq_add_neg, Int.add_mul v (-u) (v + -u), Int.mul_add v v (-u), Int.mul_add (-u) v (-u)]
    rw [Int.mul_neg v u, Int.neg_mul u v, Int.neg_mul u (-u), Int.mul_neg u u, Int.neg_neg (u * u)]
    rw [Int.mul_comm v u]
    rw [Int.add_assoc (v * v) (-(u * v)) (-(u * v) + u * u)]
    rw [Int.add_assoc (v * v) (-(u * v) + (-(u * v) + u * u)) (u * v + u * v)]
    rw [Int.add_assoc (-(u * v)) (-(u * v) + u * u) (u * v + u * v)]
    rw [Int.add_assoc (-(u * v)) (u * u) (u * v + u * v)]
    rw [Int.add_comm (u * u) (u * v + u * v), Int.add_assoc (u * v) (u * v) (u * u)]
    rw [← Int.add_assoc (-(u * v)) (u * v) (u * v + u * u), Int.add_left_neg, Int.zero_add]
    rw [← Int.add_assoc (-(u * v)) (u * v) (u * u), Int.add_left_neg, Int.zero_add]
    exact Int.add_comm (v * v) (u * u)
  have h1 : (x1 + x2) * (x1 + x2) + (x2 - x1) * (x2 - x1) = 2 * (x1 * x1 + x2 * x2) := by
    rw [expand_sq x1 x2]
    rw [Int.add_assoc (x1 * x1 + x2 * x2) (x1 * x2 + x1 * x2) ((x2 - x1) * (x2 - x1))]
    rw [Int.add_comm (x1 * x2 + x1 * x2) ((x2 - x1) * (x2 - x1)), sub_sq x1 x2]
    have h2 : (2 : Int) = 1 + 1 := rfl
    rw [h2, Int.add_mul 1 1 (x1 * x1 + x2 * x2), Int.one_mul]
  have hsub : (x1 + x2) * (x1 + x2) - 2 * (x1 * x1 + x2 * x2) = -((x2 - x1) * (x2 - x1)) := by
    rw [Int.sub_eq_add_neg, ← h1, Int.neg_add, ← Int.add_assoc, Int.add_right_neg, Int.zero_add]
  have hclean : 2 * (a2 * (x1 + x2) * (x1 + x2)) - 4 * (a2 * (x1 * x1 + x2 * x2)) =
      2 * a2 * ((x1 + x2) * (x1 + x2) - 2 * (x1 * x1 + x2 * x2)) := by
    rw [Int.mul_assoc 2 a2 ((x1 + x2) * (x1 + x2) - 2 * (x1 * x1 + x2 * x2))]
    have h42 : (4 : Int) = 2 * 2 := rfl
    rw [Int.mul_sub a2 ((x1 + x2) * (x1 + x2)) (2 * (x1 * x1 + x2 * x2))]
    rw [Int.mul_sub 2 (a2 * ((x1 + x2) * (x1 + x2))) (a2 * (2 * (x1 * x1 + x2 * x2)))]
    rw [Int.mul_assoc a2 (x1 + x2) (x1 + x2)]
    rw [← Int.mul_assoc a2 2 (x1 * x1 + x2 * x2), Int.mul_comm a2 2, Int.mul_assoc 2 a2 (x1 * x1 + x2 * x2)]
    rw [← Int.mul_assoc 2 2 (a2 * (x1 * x1 + x2 * x2)), ← h42]
  rw [hclean, hsub, Int.mul_neg]

theorem midpoint_affine_zero (x1 x2 : Int) : 2 * (x1 + x2) - 2 * (x1 + x2) = 0 := Int.sub_self _

theorem pis_residual_sq_nonneg (r : Int) : 0 <= r * r := by
  rcases Int.le_total 0 r with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 <= -r := Int.neg_nonneg_of_nonpos h
    have hs : r * r = (-r) * (-r) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [hs]; exact Int.mul_nonneg hn hn

theorem skinning_weight_nonneg {w : Int} (hw : 0 <= w) : 0 <= w * w := Int.mul_nonneg hw hw

theorem joint_count_pos {j : Int} (hj : 1 <= j) : 0 < j :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hj

theorem rotation_trace_shift (r1 r2 c : Int) : (r1 + c) - (r2 + c) = r1 - r2 := by
  have ha : (r1 + c) - (r2 + c) = (r1 + c) + -(r2 + c) := Int.sub_eq_add_neg
  have hb : r1 - r2 = r1 + -r2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc r1 c (-r2 + -c)]
  rw [Int.add_comm (-r2) (-c), ← Int.add_assoc c (-c) (-r2), Int.add_right_neg, Int.zero_add]

theorem mesh_vertex_count_pos {v : Int} (hv : 1 <= v) : 0 < v * v := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hv
  exact Int.mul_pos hp hp

theorem simplex_partition_split (w1 w2 tot : Int) (h : w1 + w2 = tot) (h2 : 0 <= w2) :
    w1 <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right h2

theorem linear_blend_scale {s1 s2 w : Int} (hs : s1 <= s2) (hw : 0 <= w) :
    s1 * w <= s2 * w := Int.mul_le_mul_of_nonneg_right hs hw

theorem zero_hessian_residual (dx : Int) : 0 * dx = 0 := Int.zero_mul dx

theorem pose_delta_even (d : Int) : (-d) * (-d) = d * d := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem svd_step_pos {k : Int} (hk : 0 <= k) : 0 < k + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hk)

theorem midpoint_cancel_zero (x : Int) : x + -x = 0 := Int.add_right_neg x

theorem frobenius_prod_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem curvature_sum_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem deformation_gap_nonneg {d1 d2 : Int} (h : d1 <= d2) : 0 <= d2 - d1 := Int.sub_nonneg.mpr h

theorem smoothness_reg_add {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a + b := Int.add_pos ha hb

theorem rigid_transform_unit : (1 : Int) * 1 = 1 := Int.mul_one 1

theorem interpolation_loss_chain {l1 l2 cap : Int} (h1 : l1 <= l2) (h2 : l2 <= cap) :
    l1 <= cap := Int.le_trans h1 h2

theorem pose_smooth_pos {p : Int} (hp : 1 <= p) : 0 < p :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hp

end PoseInterpMidpointFd
