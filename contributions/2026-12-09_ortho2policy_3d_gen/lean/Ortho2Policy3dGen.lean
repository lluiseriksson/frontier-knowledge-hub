/-
  arXiv:2612.10646 — Ortho2Policy: Two-Step 3D Manipulation via Orthogonal Coarse-to-Fine Generation
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace Ortho2Policy3dGen

def vecDot2 (a1 a2 b1 b2 : Int) : Int := a1 * b1 + a2 * b2
def sqNorm2 (a1 a2 : Int) : Int := a1 * a1 + a2 * a2
def twoStepAct (c r : Int) : Int := c + r

private theorem swap_mid (p q r t : Int) : (p + q) + (r + t) = (p + r) + (q + t) := by
  rw [Int.add_assoc p q (r + t), Int.add_comm q (r + t), Int.add_assoc r t q, Int.add_comm t q, ← Int.add_assoc p r (q + t)]

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem sq_norm2_nonneg (a1 a2 : Int) : 0 <= sqNorm2 a1 a2 :=
  Int.add_nonneg (sq_nonneg a1) (sq_nonneg a2)

theorem sq_norm2_add_expand (c1 c2 r1 r2 : Int) :
    sqNorm2 (c1 + r1) (c2 + r2) = sqNorm2 c1 c2 + sqNorm2 r1 r2 + 2 * vecDot2 c1 c2 r1 r2 := by
  unfold sqNorm2 vecDot2
  have h11 : (2 : Int) = 1 + 1 := rfl
  have hexp (u v : Int) : (u + v) * (u + v) = (u * u + v * v) + 2 * (u * v) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_comm (v * u) (v * v), swap_mid, Int.mul_comm v u]
    rw [h11, Int.add_mul, Int.one_mul]
  rw [hexp c1 r1, hexp c2 r2, swap_mid (c1 * c1 + r1 * r1) _ (c2 * c2 + r2 * r2) _]
  rw [swap_mid (c1 * c1) (r1 * r1) (c2 * c2) (r2 * r2), ← Int.mul_add 2 (c1 * r1) (c2 * r2)]

theorem ortho_pythagorean (c1 c2 r1 r2 : Int) (h : vecDot2 c1 c2 r1 r2 = 0) :
    sqNorm2 (c1 + r1) (c2 + r2) = sqNorm2 c1 c2 + sqNorm2 r1 r2 := by
  rw [sq_norm2_add_expand, h, Int.mul_zero, Int.add_zero]

theorem ortho_norm_ge_coarse {c1 c2 r1 r2 : Int} (h : vecDot2 c1 c2 r1 r2 = 0) :
    sqNorm2 c1 c2 <= sqNorm2 (c1 + r1) (c2 + r2) := by
  rw [ortho_pythagorean c1 c2 r1 r2 h]
  exact Int.le_add_of_nonneg_right (sq_norm2_nonneg r1 r2)

theorem ortho_norm_ge_fine {c1 c2 r1 r2 : Int} (h : vecDot2 c1 c2 r1 r2 = 0) :
    sqNorm2 r1 r2 <= sqNorm2 (c1 + r1) (c2 + r2) := by
  rw [ortho_pythagorean c1 c2 r1 r2 h]
  exact Int.le_add_of_nonneg_left (sq_norm2_nonneg c1 c2)

theorem vec_dot2_symm (a1 a2 b1 b2 : Int) : vecDot2 a1 a2 b1 b2 = vecDot2 b1 b2 a1 a2 := by
  unfold vecDot2
  rw [Int.mul_comm a1 b1, Int.mul_comm a2 b2]

theorem vec_dot2_zero_left (b1 b2 : Int) : vecDot2 0 0 b1 b2 = 0 := by
  unfold vecDot2
  rw [Int.zero_mul b1, Int.zero_mul b2, Int.add_zero]

theorem two_step_act_zero_fine (c : Int) : twoStepAct c 0 = c := Int.add_zero c

theorem two_step_act_monotone_r {c r1 r2 : Int} (h : r1 <= r2) :
    twoStepAct c r1 <= twoStepAct c r2 := Int.add_le_add_left h c

theorem proj_residual_dot_vanish (uu vu : Int) : vu * uu - vu * uu = 0 := Int.sub_self _

theorem coarse_refinement_gap_nonneg {e delta : Int} (h : delta <= e) :
    0 <= e - delta := Int.sub_nonneg.mpr h

theorem voxel_horizon_pos {h : Int} (hh : 1 <= h) : 0 < h :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hh

theorem se3_translation_shift (p1 p2 t : Int) : (p1 + t) - (p2 + t) = p1 - p2 := by
  have ha : (p1 + t) - (p2 + t) = (p1 + t) + -(p2 + t) := Int.sub_eq_add_neg
  have hb : p1 - p2 = p1 + -p2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc p1 t (-p2 + -t)]
  rw [Int.add_comm (-p2) (-t), ← Int.add_assoc t (-t) (-p2), Int.add_right_neg, Int.zero_add]

theorem rotation_orthog_unit_sum (a b : Int) (h : a * a + b * b = 1) : 0 < a * a + b * b := by
  rw [h]
  decide

theorem fine_clamp_zero_nonneg (x : Int) : 0 <= max 0 x := Int.le_max_left 0 x

theorem fine_clamp_monotone {x y : Int} (h : x <= y) : max 0 x <= max 0 y :=
  Int.max_le.mpr ⟨Int.le_max_left 0 y, Int.le_trans h (Int.le_max_right 0 y)⟩

theorem action_horizon_split (h1 h2 tot : Int) (h : h1 + h2 = tot) (h2p : 0 <= h2) :
    h1 <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right h2p

theorem policy_scale_nonneg {w norm : Int} (hw : 0 <= w) (hn : 0 <= norm) :
    0 <= w * norm := Int.mul_nonneg hw hn

theorem point_cloud_radius_sq_even (r : Int) : (-r) * (-r) = r * r := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem ortho2policy_chain {l1 l2 cap : Int} (h1 : l1 <= l2) (h2 : l2 <= cap) :
    l1 <= cap := Int.le_trans h1 h2

end Ortho2Policy3dGen
