/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11178
  He, Ding & Hu — C3-LoRM Planar Velocity Tracking MSE & Triangle Quadratic Bounds
  (20 theorems, Init-only).
-/

namespace WheelLeggedVelocityTrackingMse

def trackErr2 (vx vy cx cy : Int) : Int := (vx - cx) * (vx - cx) + (vy - cy) * (vy - cy)

theorem vel_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem trackErr2_nonneg (vx vy cx cy : Int) : 0 <= trackErr2 vx vy cx cy :=
  Int.add_nonneg (vel_sq_nonneg (vx - cx)) (vel_sq_nonneg (vy - cy))

theorem trackErr2_exact (cx cy : Int) : trackErr2 cx cy cx cy = 0 := by
  unfold trackErr2
  rw [Int.sub_self cx, Int.sub_self cy, Int.mul_zero 0, Int.add_zero]

theorem trackErr2_symm (vx vy cx cy : Int) : trackErr2 vx vy cx cy = trackErr2 cx cy vx vy := by
  unfold trackErr2
  rw [<- Int.neg_sub cx vx, Int.neg_mul_neg, <- Int.neg_sub cy vy, Int.neg_mul_neg]

theorem trackErr2_swap_axes (vx vy cx cy : Int) : trackErr2 vx vy cx cy = trackErr2 vy vx cy cx := by
  unfold trackErr2
  rw [Int.add_comm ((vx - cx) * (vx - cx)) ((vy - cy) * (vy - cy))]

theorem trackErr2_shift (vx vy cx cy sx sy : Int) :
    trackErr2 (vx + sx) (vy + sy) (cx + sx) (cy + sy) = trackErr2 vx vy cx cy := by
  unfold trackErr2
  rw [Int.add_sub_add_right, Int.add_sub_add_right]

theorem trackErr2_neg (vx vy cx cy : Int) :
    trackErr2 (-vx) (-vy) (-cx) (-cy) = trackErr2 vx vy cx cy := by
  unfold trackErr2
  rw [@Int.sub_eq_add_neg (-vx) (-cx), <- @Int.neg_add vx (-cx), Int.neg_mul_neg, <- @Int.sub_eq_add_neg vx cx]
  rw [@Int.sub_eq_add_neg (-vy) (-cy), <- @Int.neg_add vy (-cy), Int.neg_mul_neg, <- @Int.sub_eq_add_neg vy cy]

theorem trackErr2_scale (k vx vy cx cy : Int) :
    trackErr2 (k * vx) (k * vy) (k * cx) (k * cy) = k * k * trackErr2 vx vy cx cy := by
  unfold trackErr2
  rw [<- Int.mul_sub k vx cx, <- Int.mul_sub k vy cy]
  have hx : k * (vx - cx) * (k * (vx - cx)) = k * k * ((vx - cx) * (vx - cx)) := by
    rw [Int.mul_assoc k (vx - cx) (k * (vx - cx)), Int.mul_comm (vx - cx) (k * (vx - cx))]
    rw [Int.mul_assoc k (vx - cx) (vx - cx), <- Int.mul_assoc k k ((vx - cx) * (vx - cx))]
  have hy : k * (vy - cy) * (k * (vy - cy)) = k * k * ((vy - cy) * (vy - cy)) := by
    rw [Int.mul_assoc k (vy - cy) (k * (vy - cy)), Int.mul_comm (vy - cy) (k * (vy - cy))]
    rw [Int.mul_assoc k (vy - cy) (vy - cy), <- Int.mul_assoc k k ((vy - cy) * (vy - cy))]
  rw [hx, hy, <- Int.mul_add (k * k)]

theorem trackErr2_zero_cmd (vx vy : Int) : trackErr2 vx vy 0 0 = vx * vx + vy * vy := by
  unfold trackErr2
  rw [Int.sub_zero, Int.sub_zero]

theorem trackErr2_ge_x (vx vy cx cy : Int) : (vx - cx) * (vx - cx) <= trackErr2 vx vy cx cy := by
  unfold trackErr2
  have h1 := Int.add_le_add_left (vel_sq_nonneg (vy - cy)) ((vx - cx) * (vx - cx))
  rw [Int.add_zero] at h1
  exact h1

theorem trackErr2_ge_y (vx vy cx cy : Int) : (vy - cy) * (vy - cy) <= trackErr2 vx vy cx cy := by
  unfold trackErr2
  have h1 := Int.add_le_add_right (vel_sq_nonneg (vx - cx)) ((vy - cy) * (vy - cy))
  rw [Int.zero_add] at h1
  exact h1

theorem sum_sq_bound_2 (a b : Int) : (a + b) * (a + b) <= 2 * (a * a + b * b) := by
  have hdiff : 2 * (a * a + b * b) - (a + b) * (a + b) = (a - b) * (a - b) := by
    rw [Int.mul_add 2 (a * a) (b * b), Int.two_mul (a * a), Int.two_mul (b * b)]
    rw [Int.add_mul a b (a + b), Int.mul_add a a b, Int.mul_add b a b, Int.mul_comm b a]
    rw [Int.sub_mul a b (a - b), Int.mul_sub a a b, Int.mul_sub b a b, Int.mul_comm b a]
    rw [@Int.sub_eq_add_neg (a * a - a * b) (a * b - b * b), @Int.neg_sub (a * b) (b * b)]
    rw [@Int.sub_eq_add_neg (a * a) (a * b), @Int.sub_eq_add_neg (b * b) (a * b)]
    rw [Int.add_assoc (a * a) (-(a * b)) (b * b + -(a * b))]
    rw [Int.add_comm (-(a * b)) (b * b + -(a * b)), Int.add_assoc (b * b) (-(a * b)) (-(a * b))]
    rw [<- Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]
    rw [<- @Int.neg_add (a * b) (a * b), <- Int.two_mul (a * b)]
    rw [@Int.sub_eq_add_neg ((a * a + a * a) + (b * b + b * b)) ((a * a + a * b) + (a * b + b * b))]
    rw [@Int.neg_add (a * a + a * b) (a * b + b * b), @Int.neg_add (a * a) (a * b), @Int.neg_add (a * b) (b * b)]
    have hL : (a * a + a * a) + (b * b + b * b) + (-(a * a) + -(a * b) + (-(a * b) + -(b * b))) =
        (a * a + b * b) + -(2 * (a * b)) := by
      rw [Int.add_comm (-(a * a)) (-(a * b))]
      rw [Int.add_assoc (-(a * b)) (-(a * a)) (-(a * b) + -(b * b))]
      rw [Int.add_comm (-(a * a)) (-(a * b) + -(b * b))]
      rw [<- Int.add_assoc (-(a * b)) (-(a * b) + -(b * b)) (-(a * a))]
      rw [<- Int.add_assoc (-(a * b)) (-(a * b)) (-(b * b)), Int.add_comm (-(a * b) + -(a * b)) (-(b * b))]
      rw [<- @Int.neg_add (a * b) (a * b), <- Int.two_mul (a * b)]
      rw [Int.add_assoc (-(b * b)) (-(2 * (a * b))) (-(a * a))]
      rw [Int.add_comm (-(2 * (a * b))) (-(a * a)), <- Int.add_assoc (-(b * b)) (-(a * a)) (-(2 * (a * b)))]
      rw [Int.add_assoc (a * a + a * a) (b * b + b * b) (-(b * b) + -(a * a) + -(2 * (a * b)))]
      rw [<- Int.add_assoc (b * b + b * b) (-(b * b) + -(a * a)) (-(2 * (a * b)))]
      rw [<- Int.add_assoc (b * b + b * b) (-(b * b)) (-(a * a))]
      rw [Int.add_assoc (b * b) (b * b) (-(b * b)), Int.add_right_neg, Int.add_zero]
      rw [<- Int.add_assoc (a * a + a * a) (b * b + -(a * a)) (-(2 * (a * b)))]
      rw [Int.add_comm (b * b) (-(a * a)), <- Int.add_assoc (a * a + a * a) (-(a * a)) (b * b)]
      rw [Int.add_assoc (a * a) (a * a) (-(a * a)), Int.add_right_neg, Int.add_zero]
    rw [hL]
  exact Int.le_of_sub_nonneg (by rw [hdiff]; exact vel_sq_nonneg (a - b))

theorem trackErr2_triangle (vx vy mx my cx cy : Int) :
    trackErr2 vx vy cx cy <= 2 * (trackErr2 vx vy mx my + trackErr2 mx my cx cy) := by
  unfold trackErr2
  have hx : vx - cx = (vx - mx) + (mx - cx) := by
    rw [@Int.sub_eq_add_neg vx mx, @Int.sub_eq_add_neg mx cx]
    rw [<- Int.add_assoc (vx + -mx) mx (-cx), Int.add_assoc vx (-mx) mx, Int.add_left_neg, Int.add_zero]
    rw [<- @Int.sub_eq_add_neg vx cx]
  have hy : vy - cy = (vy - my) + (my - cy) := by
    rw [@Int.sub_eq_add_neg vy my, @Int.sub_eq_add_neg my cy]
    rw [<- Int.add_assoc (vy + -my) my (-cy), Int.add_assoc vy (-my) my, Int.add_left_neg, Int.add_zero]
    rw [<- @Int.sub_eq_add_neg vy cy]
  rw [hx, hy]
  have h1 := sum_sq_bound_2 (vx - mx) (mx - cx)
  have h2 := sum_sq_bound_2 (vy - my) (my - cy)
  have hsum := Int.add_le_add h1 h2
  rw [<- Int.mul_add 2 ((vx - mx) * (vx - mx) + (mx - cx) * (mx - cx)) ((vy - my) * (vy - my) + (my - cy) * (my - cy))] at hsum
  have hgrp : ((vx - mx) * (vx - mx) + (mx - cx) * (mx - cx)) + ((vy - my) * (vy - my) + (my - cy) * (my - cy)) =
      ((vx - mx) * (vx - mx) + (vy - my) * (vy - my)) + ((mx - cx) * (mx - cx) + (my - cy) * (my - cy)) := by
    rw [Int.add_assoc ((vx - mx) * (vx - mx)) ((mx - cx) * (mx - cx)) ((vy - my) * (vy - my) + (my - cy) * (my - cy))]
    rw [<- Int.add_assoc ((mx - cx) * (mx - cx)) ((vy - my) * (vy - my)) ((my - cy) * (my - cy))]
    rw [Int.add_comm ((mx - cx) * (mx - cx)) ((vy - my) * (vy - my))]
    rw [Int.add_assoc ((vy - my) * (vy - my)) ((mx - cx) * (mx - cx)) ((my - cy) * (my - cy))]
    rw [<- Int.add_assoc ((vx - mx) * (vx - mx)) ((vy - my) * (vy - my)) ((mx - cx) * (mx - cx) + (my - cy) * (my - cy))]
  rw [hgrp] at hsum
  exact hsum

theorem trackErr2_mono_dx {dx1 dx2 dy : Int} (hd0 : 0 <= dx1) (hd : dx1 <= dx2) :
    trackErr2 dx1 dy 0 0 <= trackErr2 dx2 dy 0 0 := by
  rw [trackErr2_zero_cmd, trackErr2_zero_cmd]
  exact Int.add_le_add_right (Int.mul_le_mul hd hd hd0 (Int.le_trans hd0 hd)) (dy * dy)

theorem trackErr2_mono_dy {dx dy1 dy2 : Int} (hd0 : 0 <= dy1) (hd : dy1 <= dy2) :
    trackErr2 dx dy1 0 0 <= trackErr2 dx dy2 0 0 := by
  rw [trackErr2_zero_cmd, trackErr2_zero_cmd]
  exact Int.add_le_add_left (Int.mul_le_mul hd hd hd0 (Int.le_trans hd0 hd)) (dx * dx)

theorem trackErr2_add_shift_cmd (vx vy cx cy d : Int) :
    trackErr2 (vx + d) vy (cx + d) cy = trackErr2 vx vy cx cy := by
  unfold trackErr2
  rw [Int.add_sub_add_right]

theorem trackErr2_sample : trackErr2 3 4 0 0 = 25 := rfl

theorem trackErr2_diff_sample : trackErr2 5 2 2 6 = 25 := rfl

theorem trackErr2_zero_sample : trackErr2 3 (-1) 3 (-1) = 0 := rfl

theorem trackErr2_axis_sample : trackErr2 4 0 1 0 = 9 := rfl

end WheelLeggedVelocityTrackingMse
