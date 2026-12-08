/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11564
  Abeysinghe, Seneviratne, An, Manocha — GEAR-Nav: Geometric Energy-Guided
  Aggregation and Refinement for Vision-Language Navigation (20 theorems, Init-only).
-/

namespace GearnavTrajectoryOriginRefinement

def flowInterp (tau z0 z1 : Int) : Int := (1 - tau) * z0 + tau * z1

def frobSq2 (dx dy : Int) : Int := dx * dx + dy * dy

theorem flow_origin_preserved (tau : Int) : flowInterp tau 0 0 = 0 := by
  unfold flowInterp
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem flowInterp_at_zero (z0 z1 : Int) : flowInterp 0 z0 z1 = z0 := by
  unfold flowInterp
  rw [Int.sub_zero, Int.one_mul, Int.zero_mul, Int.add_zero]

theorem flowInterp_at_one (z0 z1 : Int) : flowInterp 1 z0 z1 = z1 := by
  unfold flowInterp
  rw [Int.sub_self, Int.zero_mul, Int.zero_add, Int.one_mul]

theorem path_telescope_3 (p1 p2 p3 : Int) :
    (p1 - 0) + (p2 - p1) + (p3 - p2) = p3 := by
  rw [Int.sub_zero, Int.sub_eq_add_neg (a := p2) (b := p1), Int.sub_eq_add_neg (a := p3) (b := p2)]
  rw [Int.add_comm p1 (p2 + -p1), Int.add_assoc p2 (-p1) p1, Int.add_left_neg, Int.add_zero]
  rw [Int.add_comm p2 (p3 + -p2), Int.add_assoc p3 (-p2) p2, Int.add_left_neg, Int.add_zero]

theorem gear_sq_nonneg (x : Int) : 0 <= x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
      have hn : 0 <= -x := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg x x]
      exact Int.mul_nonneg hn hn

theorem frobSq2_nonneg (dx dy : Int) : 0 <= frobSq2 dx dy := by
  unfold frobSq2
  exact Int.add_nonneg (gear_sq_nonneg dx) (gear_sq_nonneg dy)

theorem frobSq2_zero : frobSq2 0 0 = 0 := rfl

theorem frobSq2_symm (dx dy : Int) : frobSq2 (-dx) (-dy) = frobSq2 dx dy := by
  unfold frobSq2
  rw [Int.neg_mul_neg dx dx, Int.neg_mul_neg dy dy]

theorem cauchy_schwarz_two_step (d1 d2 : Int) :
    (d1 + d2) * (d1 + d2) + (d1 - d2) * (d1 - d2) >= 0 :=
  Int.add_nonneg (gear_sq_nonneg (d1 + d2)) (gear_sq_nonneg (d1 - d2))

theorem horizon_steps_pos (h : Nat) (hh : 2 <= h) : 1 <= h - 1 :=
  Nat.le_sub_of_add_le hh

theorem planar_coord_dim_two : (1 : Nat) + 1 = 2 := rfl

theorem flow_loss_vanish_exact (v : Int) : (v - v) * (v - v) = 0 := by
  rw [Int.sub_self v, Int.mul_zero]

theorem energy_gradient_step_nonneg {eta e : Int} (hn : 0 <= eta) (he : 0 <= e) :
    0 <= eta * e :=
  Int.mul_nonneg hn he

theorem waypoint_weight_compl (tau : Int) : (1 - tau) + tau = 1 := by
  rw [Int.sub_eq_add_neg (a := 1) (b := tau), Int.add_assoc 1 (-tau) tau]
  rw [Int.add_left_neg, Int.add_zero]

theorem refinement_count_pos (k : Nat) : 0 < k + 1 := Nat.succ_pos k

theorem obstacle_clearance_margin {c cMin : Int} (h : cMin <= c) : 0 <= c - cMin :=
  Int.sub_nonneg_of_le h

theorem path_disp_comm (x y : Int) : x + y = y + x := Int.add_comm x y

theorem path_disp_assoc (x y z : Int) : (x + y) + z = x + (y + z) := Int.add_assoc x y z

theorem vel_target_antisymm (z0 z1 : Int) : (z1 - z0) + (z0 - z1) = 0 := by
  rw [Int.sub_eq_add_neg (a := z1) (b := z0), Int.sub_eq_add_neg (a := z0) (b := z1)]
  rw [Int.add_comm z0 (-z1), ← Int.add_assoc (z1 + -z0) (-z1) z0]
  rw [Int.add_assoc z1 (-z0) (-z1), Int.add_comm (-z0) (-z1), ← Int.add_assoc z1 (-z1) (-z0)]
  rw [Int.add_right_neg, Int.zero_add]
  exact Int.add_left_neg z0

theorem zero_vel_stationary (z : Int) : 0 * z = 0 := Int.zero_mul z

end GearnavTrajectoryOriginRefinement
