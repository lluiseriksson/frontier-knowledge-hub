namespace ReedsSheppConstrainedMarchingGrid

def pivotArcAngleTwo (th1 a1 th2 : Int) : Int :=
  th1 - a1 - th2

def rightCircleX (x r sTh : Int) : Int :=
  x + r * sTh

def rightCircleY (y r cTh : Int) : Int :=
  y - r * cTh

def leftCircleX (x r sTh : Int) : Int :=
  x - r * sTh

def leftCircleY (y r cTh : Int) : Int :=
  y + r * cTh

def flipTurn (b : Bool) : Bool := !b

def tangencyDistSq (h2Sq rSq : Nat) : Nat :=
  h2Sq - rSq

theorem pivot_arc_sum_conservation (th1 a1 th2 : Int) :
    a1 + pivotArcAngleTwo th1 a1 th2 + th2 = th1 := by
  unfold pivotArcAngleTwo
  have h1 : th1 - a1 - th2 + th2 = th1 - a1 := Int.sub_add_cancel (th1 - a1) th2
  rw [Int.add_assoc a1 (th1 - a1 - th2) th2, h1, Int.add_comm a1 (th1 - a1),
      Int.sub_add_cancel th1 a1]

theorem turning_center_x_midpoint (x r sTh : Int) :
    rightCircleX x r sTh + leftCircleX x r sTh = 2 * x := by
  unfold rightCircleX leftCircleX
  rw [Int.sub_eq_add_neg, Int.add_assoc x (r * sTh) (x + -(r * sTh)),
      Int.add_comm x (-(r * sTh)), ← Int.add_assoc (r * sTh) (-(r * sTh)) x,
      Int.add_right_neg, Int.zero_add]
  have ha : (2 : Int) * x = (1 + 1) * x := rfl
  rw [ha, Int.add_mul, Int.one_mul]

theorem turning_center_y_midpoint (y r cTh : Int) :
    rightCircleY y r cTh + leftCircleY y r cTh = 2 * y := by
  unfold rightCircleY leftCircleY
  rw [Int.sub_eq_add_neg, Int.add_assoc y (-(r * cTh)) (y + r * cTh),
      Int.add_comm y (r * cTh), ← Int.add_assoc (-(r * cTh)) (r * cTh) y,
      Int.add_left_neg, Int.zero_add]
  have ha : (2 : Int) * y = (1 + 1) * y := rfl
  rw [ha, Int.add_mul, Int.one_mul]

theorem tangency_pythagoras_exact (h2Sq rSq : Nat) (h : rSq <= h2Sq) :
    tangencyDistSq h2Sq rSq + rSq = h2Sq :=
  Nat.sub_add_cancel h

theorem tangency_dist_monotone_h2 (h1 h2 rSq : Nat) (hle : h1 <= h2) :
    tangencyDistSq h1 rSq <= tangencyDistSq h2 rSq := by
  unfold tangencyDistSq
  exact Nat.sub_le_sub_right hle rSq

theorem tangency_dist_antitone_r (hSq r1 r2 : Nat) (hle : r1 <= r2) :
    tangencyDistSq hSq r2 <= tangencyDistSq hSq r1 := by
  unfold tangencyDistSq
  exact Nat.sub_le_sub_left hle hSq

theorem flip_turn_involution (b : Bool) :
    flipTurn (flipTurn b) = b := by
  cases b <;> rfl

theorem pythagorean_param_t0 :
    (1 - 0 * 0) * (1 - 0 * 0) + (2 * 0) * (2 * 0) = (1 + 0 * 0) * (1 + 0 * 0) := by decide

theorem pythagorean_param_t1 :
    (1 - 1 * 1) * (1 - 1 * 1) + (2 * 1) * (2 * 1) = (1 + 1 * 1) * (1 + 1 * 1) := by decide

theorem pythagorean_param_t2 :
    ((1 - 2 * 2) * (1 - 2 * 2) + (2 * 2) * (2 * 2) : Int) = (1 + 2 * 2) * (1 + 2 * 2) := by decide

theorem pythagorean_param_t3 :
    ((1 - 3 * 3) * (1 - 3 * 3) + (2 * 3) * (2 * 3) : Int) = (1 + 3 * 3) * (1 + 3 * 3) := by decide

theorem pythagorean_triple_3_4_5 : 3 * 3 + 4 * 4 = 5 * 5 := by decide

theorem pythagorean_triple_5_12_13 : 5 * 5 + 12 * 12 = 13 * 13 := by decide

theorem pivot_maneuver_family_count : 2 * 2 * 2 = 8 := by decide

theorem cfl_upwind_unit_box (c : Nat) (h : c <= 1) : c * 1 <= 1 := by
  rwa [Nat.mul_one]

theorem cfl_half_step_l1_two (ux uy : Nat) (h1 : ux <= 1) (h2 : uy <= 1) :
    ux + uy <= 2 :=
  Nat.add_le_add h1 h2

theorem arc_length_total_pos (d1 d2 a r : Nat) :
    d1 + d2 <= d1 + d2 + r * a :=
  Nat.le_add_right (d1 + d2) (r * a)

theorem right_circle_zero_radius_x (x sTh : Int) :
    rightCircleX x 0 sTh = x := by
  unfold rightCircleX
  rw [Int.zero_mul, Int.add_zero]

theorem right_circle_zero_radius_y (y cTh : Int) :
    rightCircleY y 0 cTh = y := by
  unfold rightCircleY
  rw [Int.zero_mul, Int.sub_zero]

theorem pivot_arc_zero_turns (th : Int) :
    pivotArcAngleTwo th 0 0 = th := by
  unfold pivotArcAngleTwo
  rw [Int.sub_zero, Int.sub_zero]

end ReedsSheppConstrainedMarchingGrid
